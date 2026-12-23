"""Serialized, in-process OSTF Tools Project Sync."""

from collections.abc import Mapping
from dataclasses import dataclass

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError


@dataclass(frozen=True, slots=True)
class ProjectSyncSnapshot:
    subscription_id: str
    project_revision: int
    view: ByteSequence


class ProjectSyncHost:
    """Serve immutable, host-authorized views of one uniquely identified open project."""

    def __init__(self, instance_id: str, views: Mapping[str, ByteSequence]):
        if not isinstance(instance_id, str) or not instance_id:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a unique open project instance ID.")
        self._instance_id = instance_id
        self._views = self._capture(views)
        self._revision = 1
        self._serial = 0
        self._closed = False
        self._subscriptions: dict[str, str] = {}

    @property
    def project_revision(self) -> int:
        return self._revision

    def subscribe(self, scope: str) -> ProjectSyncSnapshot:
        """Register a host-authorized scope and capture its initial view."""
        self._require_open()
        if not isinstance(scope, str) or scope not in self._views:
            raise SdkError("SDK.INVALID_ARGUMENT", "Unrecognized read scope.")
        if self._serial == MAX_SAFE_INTEGER:
            raise SdkError("SDK.RESOURCE_LIMIT", "Subscription IDs exhausted.")
        self._serial += 1
        identifier = f"{self._instance_id}:{self._serial}"
        self._subscriptions[identifier] = scope
        return ProjectSyncSnapshot(identifier, self._revision, self._views[scope])

    def replace_subscription(self, subscription_id: str, scope: str) -> ProjectSyncSnapshot:
        """Replace an active subscription and return only the newly authorized view at the current revision."""
        self._scope(subscription_id)
        replacement = self.subscribe(scope)
        self.unsubscribe(subscription_id)
        return replacement

    def notice(self, subscription_id: str, after_revision: int) -> dict[str, str | int] | None:
        """Return the latest coalesced wire notice without consuming it."""
        self._scope(subscription_id)
        self._check_revision(after_revision)
        if after_revision == self._revision:
            return None
        return {"subscriptionId": subscription_id, "projectRevision": self._revision}

    def read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot:
        """Read the complete authorized view at the current revision."""
        scope = self._scope(subscription_id)
        self._check_revision(minimum_revision)
        return ProjectSyncSnapshot(subscription_id, self._revision, self._views[scope])

    def publish_committed(self, expected_revision: int, views: Mapping[str, ByteSequence]) -> int:
        """Publish all projections of an already committed edit or Undo."""
        self._require_open()
        if type(expected_revision) is not int or expected_revision != self._revision:
            raise SdkError("SDK.STALE_ARTIFACT", "Project revision changed.")
        if self._revision == MAX_SAFE_INTEGER:
            raise SdkError("SDK.RESOURCE_LIMIT", "Project revisions exhausted.")
        next_views = self._capture(views)
        # A caller-provided mapping may publish or close while being copied.
        self._require_open()
        if expected_revision != self._revision:
            raise SdkError("SDK.STALE_ARTIFACT", "Project revision changed.")
        if next_views.keys() != self._views.keys():
            raise SdkError("SDK.INVALID_ARGUMENT", "Published views must cover the existing read scopes.")
        self._views = next_views
        self._revision += 1
        return self._revision

    def unsubscribe(self, subscription_id: str) -> None:
        """Revoke a subscription and discard its pending notice."""
        self._subscriptions.pop(subscription_id, None)

    def close(self) -> None:
        """End all subscriptions and reject subsequent reads."""
        self._closed = True
        self._subscriptions.clear()
        self._views.clear()

    def _require_open(self) -> None:
        if self._closed:
            raise SdkError("SDK.STALE_ARTIFACT", "Project is closed.")

    def _scope(self, identifier: str) -> str:
        self._require_open()
        scope = self._subscriptions.get(identifier)
        if scope is None:
            raise SdkError("SDK.STALE_ARTIFACT", "Subscription is not active.")
        return scope

    def _check_revision(self, revision: int) -> None:
        if type(revision) is not int or not 1 <= revision <= self._revision:
            raise SdkError("SDK.INVALID_ARGUMENT", "Revision is outside the current project history.")

    @staticmethod
    def _capture(views: Mapping[str, ByteSequence]) -> dict[str, ByteSequence]:
        if not isinstance(views, Mapping):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected named immutable project views.")
        copy = dict(views)
        if not copy or any(not isinstance(scope, str) or not scope or not isinstance(view, ByteSequence)
                           for scope, view in copy.items()):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected named immutable project views.")
        return copy


class ProjectSyncClient:
    """Track the latest readable view of one Tool subscription."""

    def __init__(self, initial: ProjectSyncSnapshot):
        if (not isinstance(initial, ProjectSyncSnapshot) or not isinstance(initial.subscription_id, str)
                or not initial.subscription_id):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an initial subscription snapshot.")
        self._subscription_id = initial.subscription_id
        self._snapshot: ProjectSyncSnapshot | None = self._capture(initial)
        self._minimum_revision = initial.project_revision
        self._connected = True

    @property
    def snapshot(self) -> ProjectSyncSnapshot | None:
        """Return a fresh view, or None during refresh and after disconnect."""
        return self._snapshot

    def notify(self, notice: Mapping[str, object]) -> bool:
        """Invalidate the view on a newer notice for this subscription."""
        if not self._connected:
            return False
        identifier = notice.get("subscriptionId") if isinstance(notice, Mapping) else None
        if not isinstance(identifier, str) or not identifier:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a project update notice with a subscription ID.")
        if identifier != self._subscription_id:
            return False
        revision = self._check_revision(notice.get("projectRevision"))
        if not self._connected or revision <= self._minimum_revision:
            return False
        self._minimum_revision = revision
        self._snapshot = None
        return True

    def read_request(self) -> dict[str, str | int] | None:
        """Return the subscription and minimum revision for the host snapshot reader."""
        if not self._connected or self._snapshot is not None:
            return None
        return {"subscriptionId": self._subscription_id, "projectRevision": self._minimum_revision}

    def accept(self, snapshot: ProjectSyncSnapshot) -> bool:
        """Accept only a complete reply satisfying the latest outstanding refresh."""
        if not self._connected or self._snapshot is not None:
            return False
        if (not isinstance(snapshot, ProjectSyncSnapshot) or not isinstance(snapshot.subscription_id, str)
                or not snapshot.subscription_id):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a project snapshot with a subscription ID.")
        if snapshot.subscription_id != self._subscription_id:
            return False
        self._check_revision(snapshot.project_revision)
        if snapshot.project_revision < self._minimum_revision:
            return False
        self._snapshot = self._capture(snapshot)
        self._minimum_revision = snapshot.project_revision
        return True

    def disconnect(self) -> None:
        """Hide the view and ignore all late replies; reconnect with a new client."""
        self._connected = False
        self._snapshot = None

    @staticmethod
    def _check_revision(revision: object) -> int:
        if type(revision) is not int or not 1 <= revision <= MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive safe project revision.")
        return revision

    def _capture(self, snapshot: ProjectSyncSnapshot) -> ProjectSyncSnapshot:
        self._check_revision(snapshot.project_revision)
        if not isinstance(snapshot.view, ByteSequence):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an immutable project view.")
        return ProjectSyncSnapshot(self._subscription_id, snapshot.project_revision, snapshot.view)
