"""Control-process state for an external OSTF session."""

from collections.abc import Callable, Mapping

from . import ByteSequence, SdkError
from ._tool_project_sync import ProjectSyncHost, ProjectSyncSnapshot

Projector = Callable[[ByteSequence], Mapping[str, ByteSequence]]
Edit = Callable[[ByteSequence, ByteSequence], ByteSequence]
Replace = Callable[[ByteSequence, ByteSequence], bool]


class ExternalOstfSession:
    """Manage a single open external artifact. The caller serializes all calls."""

    def __init__(
        self, instance_id: str, original: ByteSequence, project: Projector,
        compare_and_replace: Replace | None = None,
    ) -> None:
        if not isinstance(original, ByteSequence):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an owned OSTF artifact.")
        self._project = project
        self._writer = compare_and_replace
        self._sync = ProjectSyncHost(instance_id, project(original))
        self._current = self._persisted = original
        self._saved_revision = 1
        self._grants: dict[str, dict[str, Edit]] = {}
        self._applied: set[str] = set()
        self._undo: list[ByteSequence] = []
        self._redo: list[ByteSequence] = []
        self._closed = self._busy = False

    @property
    def revision(self) -> int:
        return self._sync.project_revision

    @property
    def saved_revision(self) -> int:
        return self._saved_revision

    def join(self, scope: str, edits: Mapping[str, Edit] | None = None) -> ProjectSyncSnapshot:
        """Register only the scope and validated operation handlers authorized by the manager."""
        self._require_idle()
        handlers = dict(edits) if edits is not None else {}
        snapshot = self._sync.subscribe(scope)
        self._grants[snapshot.subscription_id] = handlers
        return snapshot

    def replace_subscription(
        self, subscription_id: str, scope: str, edits: Mapping[str, Edit] | None = None,
    ) -> ProjectSyncSnapshot:
        """Replace the read grant and edit handlers together, issuing a fresh subscription."""
        self._require_idle()
        handlers = dict(edits) if edits is not None else {}
        snapshot = self._sync.replace_subscription(subscription_id, scope)
        del self._grants[subscription_id]
        self._grants[snapshot.subscription_id] = handlers
        return snapshot

    def notice(self, subscription_id: str, after_revision: int) -> dict[str, str | int] | None:
        return self._sync.notice(subscription_id, after_revision)

    def read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot:
        return self._sync.read(subscription_id, minimum_revision)

    def leave(self, subscription_id: str) -> None:
        self._require_idle()
        self._sync.unsubscribe(subscription_id)
        self._grants.pop(subscription_id, None)

    def apply(
        self, subscription_id: str, revision: int, proposal_id: str, operation: str, payload: ByteSequence,
    ) -> int:
        """Apply an explicitly confirmed proposal through its authorized handler."""
        self._require_idle()
        self._sync.read(subscription_id, revision)
        if revision != self.revision:
            raise SdkError("SDK.STALE_ARTIFACT", "Project revision changed.")
        handler = self._grants[subscription_id].get(operation) if isinstance(operation, str) else None
        if not callable(handler) or not isinstance(proposal_id, str) or not proposal_id or not isinstance(payload, ByteSequence):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an authorized operation and a bound proposal.")
        if proposal_id in self._applied:
            raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Proposal was already applied.")
        self._busy = True
        try:
            previous = self._current
            candidate = handler(previous, payload)
            if not isinstance(candidate, ByteSequence) or candidate.copy_bytes() == previous.copy_bytes():
                raise SdkError("SDK.INVALID_ARGUMENT", "Expected a changed, verified complete artifact.")
            committed = self._publish(candidate)
            self._undo.append(previous)
            self._redo.clear()
            self._applied.add(proposal_id)
            return committed
        finally:
            self._busy = False

    def undo(self) -> int:
        """Restore the previous successful edit as a new revision. Manager only."""
        return self._restore(self._undo, self._redo, "undo")

    def redo(self) -> int:
        """Restore an undone edit as a new revision. Manager only."""
        return self._restore(self._redo, self._undo, "redo")

    def _restore(self, source: list[ByteSequence], target: list[ByteSequence], action: str) -> int:
        self._require_idle()
        if not source:
            raise SdkError("SDK.INVALID_ARGUMENT", f"No edit to {action}.")
        self._busy = True
        try:
            previous = self._current
            revision = self._publish(source[-1])
            source.pop()
            target.append(previous)
            return revision
        finally:
            self._busy = False

    def export_snapshot(self) -> tuple[int, ByteSequence]:
        """Return the complete current revision for explicit export. Manager only."""
        self._require_idle()
        return self.revision, self._current

    def save(self) -> int:
        """Save through the bound, atomic compare-and-replace adapter. Manager only."""
        self._require_idle()
        if self._writer is None:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "No conditional writer is bound. Export a copy instead.")
        self._busy = True
        try:
            if self._writer(self._persisted, self._current) is not True:
                raise SdkError("SDK.STALE_ARTIFACT", "Storage changed or the conditional write failed.")
            self._persisted = self._current
            self._saved_revision = self.revision
            return self._saved_revision
        finally:
            self._busy = False

    def reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int:
        """Load a verified saved artifact into a clean session at the expected revision. Manager only."""
        return self._reload(expected_revision, artifact, discard_unsaved=False)

    def discard_and_reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int:
        """After explicit confirmation, replace the reviewed revision with a verified saved artifact. Manager only."""
        return self._reload(expected_revision, artifact, discard_unsaved=True)

    def _reload(self, expected_revision: int, artifact: ByteSequence, *, discard_unsaved: bool) -> int:
        self._require_idle()
        unsaved = self.revision != self._saved_revision
        if (type(expected_revision) is not int or expected_revision != self.revision
                or (unsaved and not discard_unsaved)):
            raise SdkError("SDK.STALE_ARTIFACT", "Cannot reload a changed revision or unsaved session.")
        if not isinstance(artifact, ByteSequence):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an owned saved artifact.")
        if not unsaved and artifact == self._persisted:
            return self._saved_revision
        self._busy = True
        try:
            self._saved_revision = self._publish(artifact)
            self._persisted = artifact
            self._undo.clear()
            self._redo.clear()
            return self._saved_revision
        finally:
            self._busy = False

    def close(self) -> None:
        self._require_idle()
        self._sync.close()
        self._grants.clear()
        self._undo.clear()
        self._redo.clear()
        self._applied.clear()
        self._closed = True

    def _publish(self, candidate: ByteSequence) -> int:
        revision = self._sync.publish_committed(self.revision, self._project(candidate))
        self._current = candidate
        return revision

    def _require_idle(self) -> None:
        if self._closed or self._busy:
            raise SdkError("SDK.STALE_ARTIFACT", "Session is closed or already processing an operation.")
