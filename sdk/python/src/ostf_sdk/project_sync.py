# SPDX-License-Identifier: MIT
"""Preview in-memory Project Sync transactions on a serialized host control thread."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass

from . import ByteSequence, SdkError
from ._tool_project_sync import ProjectSyncHost, ProjectSyncSnapshot

__all__ = ("ProjectSession", "ProjectView", "Subscription")


@dataclass(frozen=True, slots=True)
class ProjectView:
    """One complete authorized view and the stable object IDs visible in it."""

    data: ByteSequence
    visible_ids: frozenset[str] = frozenset()

    def __post_init__(self):
        if (not isinstance(self.data, ByteSequence) or not isinstance(self.visible_ids, frozenset)
                or any(not isinstance(key, str) or not key for key in self.visible_ids)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected immutable view bytes and stable IDs.")


class Subscription:
    """Tool-facing read handle. A retired handle exposes no snapshot or selection."""

    __slots__ = ("_snapshot", "_selection")

    def __init__(self, snapshot: ProjectSyncSnapshot, selection: tuple[str, ...]):
        self._snapshot: ProjectSyncSnapshot | None = snapshot
        self._selection = selection

    @property
    def snapshot(self) -> ProjectSyncSnapshot | None:
        return self._snapshot

    @property
    def selection(self) -> tuple[str, ...]:
        return self._selection

    def _retire(self):
        self._snapshot = None
        self._selection = ()


def _retained(view: ProjectView, selection: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(key for key in selection if key in view.visible_ids)


class ProjectSession:
    """Host-owned project with complete views, one Undo level and one Redo level.

    Call only after host authorization. The projection function must be pure and
    return the same set of scope names for every state, including restored states.
    """

    def __init__(self, instance_id: str, project: ByteSequence,
                 project_views: Callable[[ByteSequence], Mapping[str, ProjectView]]):
        self._project_views = project_views
        self._views = self._capture(project)
        self._host = ProjectSyncHost(instance_id, {key: v.data for key, v in self._views.items()})
        self._project = project
        self._undo: ByteSequence | None = None
        self._redo: ByteSequence | None = None
        self._subscriptions: dict[Subscription, str] = {}

    def _capture(self, project: ByteSequence) -> dict[str, ProjectView]:
        if not isinstance(project, ByteSequence):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected immutable project bytes.")
        views = self._project_views(project)
        if not isinstance(views, Mapping):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected named project views.")
        result = dict(views)
        if not result or any(not isinstance(v, ProjectView) for v in result.values()):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected complete project views.")
        return result

    @property
    def project(self) -> ByteSequence:
        """Full project for the host. Never pass this property to a restricted Tool."""
        return self._project

    def subscribe(self, scope: str, selection: tuple[str, ...] = ()) -> Subscription:
        """Open an authorized read scope with an optional ordered selection."""
        if (not isinstance(selection, tuple) or any(not isinstance(k, str) or not k for k in selection)
                or len(set(selection)) != len(selection)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a tuple of distinct stable IDs.")
        initial = self._host.subscribe(scope)
        sub = Subscription(initial, _retained(self._views[scope], selection))
        self._subscriptions[sub] = scope
        return sub

    def _current(self, sub: Subscription) -> ProjectSyncSnapshot:
        if sub not in self._subscriptions or sub.snapshot is None:
            raise SdkError("SDK.STALE_ARTIFACT", "Subscription is no longer active.")
        return sub.snapshot

    def replace_grant(self, sub: Subscription, scope: str) -> Subscription:
        """Retire the old grant and issue a new handle, even at the same revision."""
        current = self._current(sub)
        initial = self._host.replace_subscription(current.subscription_id, scope)
        replacement = Subscription(initial, _retained(self._views[scope], sub.selection))
        del self._subscriptions[sub]
        sub._retire()
        self._subscriptions[replacement] = scope
        return replacement

    def revoke(self, sub: Subscription) -> None:
        """End a single subscription without changing the project revision."""
        current = self._current(sub)
        self._host.unsubscribe(current.subscription_id)
        del self._subscriptions[sub]
        sub._retire()

    def notice(self, sub: Subscription, after_revision: int) -> dict[str, str | int] | None:
        """Relay a coalesced notification to a remote cache of this subscription."""
        return self._host.notice(self._current(sub).subscription_id, after_revision)

    def commit(self, sub: Subscription, base: ProjectSyncSnapshot, project: ByteSequence) -> int:
        """Publish one confirmed host edit, retaining the previous bytes for Undo."""
        return self._change(sub, base, project, "commit")

    def undo(self, sub: Subscription, base: ProjectSyncSnapshot) -> int:
        """Restore the previous project under current grants at a new revision."""
        return self._change(sub, base, self._undo, "undo")

    def redo(self, sub: Subscription, base: ProjectSyncSnapshot) -> int:
        """Restore an undone project unless a new commit replaced that branch."""
        return self._change(sub, base, self._redo, "redo")

    def _change(self, sub, base, candidate, action):
        if self._current(sub) is not base:
            raise SdkError("SDK.STALE_ARTIFACT", "Review the current subscription snapshot.")
        if not isinstance(candidate, ByteSequence):
            raise SdkError("SDK.INVALID_ARGUMENT", "No project available for this change.")
        previous = self._project
        if candidate == previous:
            return base.project_revision

        # Prepare all projections before changing bytes, history or any reader.
        views = self._capture(candidate)
        if self._current(sub) is not base:
            raise SdkError("SDK.STALE_ARTIFACT", "Project or grant changed during projection.")
        revision = self._host.publish_committed(base.project_revision, {k: v.data for k, v in views.items()})
        self._project, self._views = candidate, views
        self._undo, self._redo = (None, previous) if action == "undo" else (previous, None)
        for reader, scope in self._subscriptions.items():
            reader._snapshot = self._host.read(self._current(reader).subscription_id, revision)
            reader._selection = _retained(views[scope], reader.selection)
        return revision

    def close(self) -> None:
        """Retire every handle and forget the history of this open instance."""
        self._host.close()
        for sub in self._subscriptions:
            sub._retire()
        self._subscriptions.clear()
        self._views.clear()
        self._undo = self._redo = None
