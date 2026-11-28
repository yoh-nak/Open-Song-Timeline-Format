"""In-memory reference transaction host for OSTFP Scale additions."""

from dataclasses import dataclass
from threading import RLock
from weakref import WeakKeyDictionary, WeakSet

from . import ByteSequence, SdkError
from ._package import inspect_native_ostfp_candidate, inspect_ostfp, write_ostfp_scale_additions
from ._tool_scale import DraftScaleContext, read_draft_scale_context
from ._zip import OstfpLimits


@dataclass(frozen=True, slots=True)
class DraftOstfpScaleSnapshot:
    revision: int
    archive: ByteSequence


@dataclass(frozen=True, eq=False, slots=True, weakref_slot=True)
class DraftOstfpScaleSelection:
    revision: int
    context: DraftScaleContext


class _Transaction:
    __slots__ = ("__weakref__",)


class DraftOstfpScaleHost:
    """Own one project's edit state. The caller owns durable storage."""

    def __init__(self, source: bytes, limits: OstfpLimits, *, candidate: bool = False):
        self._candidate = candidate
        self._lock = RLock()
        self._limits = limits
        self._current = DraftOstfpScaleSnapshot(0, ByteSequence.capture(source, limits.max_archive_bytes))
        self._selections: WeakSet[DraftOstfpScaleSelection] = WeakSet()
        self._staged: WeakKeyDictionary[_Transaction, DraftOstfpScaleSnapshot] = WeakKeyDictionary()
        self._undo: list[ByteSequence] = []

    def snapshot(self) -> DraftOstfpScaleSnapshot:
        with self._lock:
            return self._current

    def select(self, start_tick: int, end_tick: int) -> DraftOstfpScaleSelection:
        base = self.snapshot()
        inspect = inspect_native_ostfp_candidate if self._candidate else inspect_ostfp
        project = inspect(base.archive.copy_bytes(), self._limits)
        context = read_draft_scale_context(project.score.original.copy_bytes(), self._limits.max_expanded_bytes,
                                           start_tick, end_tick)
        selection = DraftOstfpScaleSelection(base.revision, context)
        with self._lock:
            self._require_revision(base.revision)
            self._selections.add(selection)
        return selection

    def stage(self, selection: DraftOstfpScaleSelection, proposal: bytes) -> _Transaction:
        with self._lock:
            if selection not in self._selections:
                raise SdkError("SDK.INVALID_ARGUMENT", "Selection belongs to another host.")
            self._require_revision(selection.revision)
            source = self._current.archive
        payload = ByteSequence.capture(proposal, 65536)
        archive = write_ostfp_scale_additions(source.copy_bytes(), source.identify(), self._limits,
                                              selection.context.start_tick, selection.context.end_tick,
                                              payload.copy_bytes(), candidate=self._candidate)
        transaction = _Transaction()
        with self._lock:
            self._require_revision(selection.revision)
            self._staged[transaction] = DraftOstfpScaleSnapshot(selection.revision, archive)
        return transaction

    def commit(self, transaction: object) -> DraftOstfpScaleSnapshot:
        with self._lock:
            staged = self._staged.pop(transaction, None) if isinstance(transaction, _Transaction) else None
            if staged is None:
                raise SdkError("SDK.INVALID_ARGUMENT", "Unknown or already consumed transaction.")
            self._require_revision(staged.revision)
            self._undo.append(self._current.archive)
            self._current = DraftOstfpScaleSnapshot(staged.revision + 1, staged.archive)
            return self._current

    def discard(self, transaction: object) -> bool:
        with self._lock:
            return isinstance(transaction, _Transaction) and self._staged.pop(transaction, None) is not None

    def undo(self) -> DraftOstfpScaleSnapshot:
        with self._lock:
            if not self._undo:
                raise SdkError("SDK.INVALID_ARGUMENT", "No committed edit to undo.")
            self._current = DraftOstfpScaleSnapshot(self._current.revision + 1, self._undo.pop())
            return self._current

    def _require_revision(self, revision: int) -> None:
        if revision != self._current.revision:
            raise SdkError("SDK.STALE_ARTIFACT", "Scale edit base revision has changed.")
