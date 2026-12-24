# SPDX-License-Identifier: MIT
"""Preview Project Sync transactions on a serialized host control thread."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass

from . import ByteSequence, EfficientCheckpointRecord, SdkError, SqliteEfficientCheckpointStorage
from ._tool_project_sync import ProjectSyncHost, ProjectSyncSnapshot

__all__ = ("ProjectSession", "ProjectView", "Subscription", "StoredProjectSession")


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
        return self._publish(base, candidate, views, action)

    def _publish(self, base, candidate, views, action):
        previous = self._project
        revision = self._host.publish_committed(base.project_revision, {k: v.data for k, v in views.items()})
        self._project, self._views = candidate, views
        if action == "reload":
            self._undo = self._redo = None
        else:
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


class StoredProjectSession(ProjectSession):
    """Host session over an existing, caller-owned SQLite checkpoint namespace."""

    def __init__(self, instance_id: str, storage: SqliteEfficientCheckpointStorage, namespace: str,
                 project_views: Callable[[ByteSequence], Mapping[str, ProjectView]]):
        if not isinstance(namespace, str) or not namespace:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a project namespace.")
        self._storage = storage
        self._namespace = namespace
        self._checkpoint = self._read()
        super().__init__(instance_id, self._checkpoint.bytes, project_views)
        self._saved_revision = self._host.project_revision

    def _read(self) -> EfficientCheckpointRecord:
        record = self._storage.read(self._namespace)
        if record is None:
            raise SdkError("SDK.STALE_ARTIFACT", "Project checkpoint is missing.")
        return record

    @property
    def storage_revision(self) -> str:
        """Conditional write base. This is distinct from the session revision."""
        return self._checkpoint.revision

    @property
    def saved_revision(self) -> int:
        """Last project revision adopted from or saved to storage."""
        return self._saved_revision

    def save(self, sub: Subscription, base: ProjectSyncSnapshot, operation_id: str) -> str:
        """Conditionally persist the reviewed project without a new Tool notice."""
        if not isinstance(operation_id, str) or not operation_id:
            raise SdkError("SDK.INVALID_ARGUMENT", "A save requires an operation ID.")
        if self._current(sub) is not base:
            raise SdkError("SDK.STALE_ARTIFACT", "Review the current project before saving.")
        data = self.project
        result = self._storage.replace(self._namespace, self.storage_revision, data, operation_id)
        if result.state != "saved" or result.revision is None:
            raise SdkError("SDK.STALE_ARTIFACT", "Another writer changed the checkpoint.")
        # A replay may return a genuine historical receipt after a later write.
        record = EfficientCheckpointRecord(result.revision, data)
        if self._read() != record or self._current(sub) is not base:
            raise SdkError("SDK.STALE_ARTIFACT", "Check the save receipt and review the current checkpoint.")
        self._checkpoint = record
        self._saved_revision = base.project_revision
        return result.revision

    def reload(self, sub: Subscription, base: ProjectSyncSnapshot, reviewed: EfficientCheckpointRecord,
               *, discard_unsaved: bool = False) -> int:
        """Adopt a reviewed checkpoint only while both the local and stored bases still match."""
        if self._current(sub) is not base or (base.project_revision != self.saved_revision
                                              and discard_unsaved is not True):
            raise SdkError("SDK.STALE_ARTIFACT", "Review the local revision and confirm discard of unsaved changes.")
        if not isinstance(reviewed, EfficientCheckpointRecord) or self._read() != reviewed:
            raise SdkError("SDK.STALE_ARTIFACT", "Review the latest stored project.")
        if reviewed == self._checkpoint and base.project_revision == self.saved_revision:
            return self.saved_revision
        views = self._capture(reviewed.bytes)
        if self._current(sub) is not base or self._read() != reviewed:
            raise SdkError("SDK.STALE_ARTIFACT", "Project changed during reload.")
        revision = self._publish(base, reviewed.bytes, views, "reload")
        self._checkpoint = reviewed
        self._saved_revision = revision
        return revision
