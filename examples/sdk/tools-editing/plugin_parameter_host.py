"""Reference host for one synchronous plug-in parameter edit."""

from copy import deepcopy
from dataclasses import dataclass
from functools import partial
from hashlib import sha256
import json
from math import isfinite
from threading import RLock
from uuid import uuid4

from ostf_sdk import (
    MAX_SAFE_INTEGER, ProjectSyncHost, SdkError, check_draft_tool_parameter_proposal, parse_draft_tool_parameter_catalog,
    parse_draft_tool_proposal_request,
    preview_draft_global_mix_batch,
)
from effect_chain_insert import StagedEffect, insert_effect_layout, preview_effect_insert, public_effect_candidates, read_effect_insert
from effect_chain_remove import read_effect_removal, remove_effect_layout
from effect_chain_reorder import (
    EffectLayoutGuardRejected, apply_effect_chain_reorder, apply_effect_layout, guarded_layout_replace,
    preview_effect_chain_reorder, read_effect_chain_reorder,
)
from global_mix_inventory import build_global_plugin_inventory
from global_mix_transaction import MixBatchState, apply_mix_batch, undo_mix_batch
from timed_audio_result import AUDIO_RESULT_BYTES, TimedAudioResult

OPERATION = "set-plugin-parameter"
TYPED_OPERATION = "set-typed-plugin-parameter"
TARGET = "plugin-parameter"
TEXT_FIELDS = ("projectId", "instanceId", "parameterId", "unit")
REVISION_FIELDS = ("baseRevision", "catalogRevision")
VALUE_FIELDS = ("before", "after")
INPUT_FIELDS = {*TEXT_FIELDS, *REVISION_FIELDS, *VALUE_FIELDS}


def _number(value):
    return type(value) in (int, float) and isfinite(value)


def _revision(value):
    return _number(value) and 0 < value <= MAX_SAFE_INTEGER and int(value) == value


def _matches_parameter_type(parameter, value):
    match parameter["type"]:
        case "number":
            return _number(value)
        case "boolean":
            return type(value) is bool
        case "choice":
            return isinstance(value, str) and any(choice["id"] == value for choice in parameter["choices"])
    return False


def _undo_source(revision):
    return ("undo", revision) if type(revision) is int and 0 < revision <= MAX_SAFE_INTEGER else None


class _ControlLock:
    """Allow nested queries, but never detach a backend from inside its own callback."""

    def __init__(self):
        self._lock = RLock()
        self._depth = 0

    def __enter__(self):
        self._lock.acquire()
        self._depth += 1
        return self._depth == 1

    def __exit__(self, *exc):
        self._depth -= 1
        self._lock.release()


class _ProjectState:
    def __init__(self):
        self.revision = 1
        self.reopen_required = False
        self.lock = _ControlLock()


class _WriteAccessRevoked(Exception):
    """Abort a staged native edit before it becomes a saved project change."""


@dataclass(frozen=True)
class _MixBatchReceipt:
    request: tuple[str, bytes | int]
    targets: frozenset[tuple[str, str, str]]
    revision: int
    changed: int


@dataclass(frozen=True)
class _EffectReorderReceipt:
    request: tuple[str, bytes | int]
    track_id: str
    instances: frozenset[str]
    revision: int


@dataclass(frozen=True)
class _EffectInsertUndo:
    owner: object
    revision: int
    track_id: str
    instance_id: str
    original_layout: dict
    inserted_layout: dict
    staged: StagedEffect


@dataclass(frozen=True)
class _EffectRemoveUndo:
    owner: object
    revision: int
    track_id: str
    instance_id: str
    original_layout: dict
    removed_layout: dict
    instance: tuple


@dataclass(frozen=True)
class _EffectRemoveReceipt:
    identity: tuple[str, bytes | int]
    track_id: str
    instance_id: str
    revision: int


@dataclass(frozen=True)
class _EffectInsertReceipt:
    identity: tuple[str, bytes | int]
    track_id: str
    instance_id: str
    plugin: tuple[str, str]
    revision: int

    def result(self):
        reply = {"status": "applied", "revision": self.revision}
        if self.identity[0] == "insert":
            reply["instanceId"] = self.instance_id
        return reply


class ReferenceParameterHost:
    """Bind one open project and plug-in to an atomic parameter backend."""

    def __init__(self, project_id, instance_id, backend, allows, *, project_state=None):
        self._project_id = project_id
        self._instance_id = instance_id
        self._backend = backend
        self._allows = allows
        self._project_state = project_state if project_state is not None else _ProjectState()
        self._undo = None
        self._typed_scopes = {None: (allows, {}, None)}
        self._lock = self._project_state.lock

    @property
    def _revision(self):
        return self._project_state.revision

    @_revision.setter
    def _revision(self, revision):
        self._project_state.revision = revision

    @property
    def _requires_reopen(self):
        return self._project_state.reopen_required or getattr(self._backend, "requires_reopen", False)

    def open_typed_scope(self, allows, *, active=None):
        """Register a trusted host callback and return the local caller's handle."""
        def effective(access, parameter_id):
            return (self._typed_scope(scope) is not None
                    and self._allows(access, parameter_id) and allows(access, parameter_id))

        scope = object()
        with self._lock:
            self._typed_scopes[scope] = (effective, {}, active)
        return scope

    def revoke_typed_scope(self, scope):
        if type(scope) is object:
            with self._lock:
                self._typed_scopes.pop(scope, None)

    def _typed_scope(self, scope):
        if scope is not None and type(scope) is not object:
            return None
        entry = self._typed_scopes.get(scope)
        if entry is not None and entry[2] is not None and not entry[2]():
            self._typed_scopes.pop(scope, None)
            return None
        return self._typed_scopes.get(scope)

    def catalog(self):
        with self._lock:
            return self._catalog(self._allows)

    def _catalog(self, allows):
        snapshot = self._backend.snapshot()
        return {
            "projectId": self._project_id, "instanceId": self._instance_id,
            "revision": self._revision, "catalogRevision": snapshot["catalogRevision"],
            "parameters": [p for p in snapshot["parameters"] if allows("read", p["id"])],
        }

    def typed_catalog(self, *, caller_scope=None):
        with self._lock:
            scope = self._typed_scope(caller_scope)
            if scope is None:
                return None
            catalog = self._typed_catalog(scope[0])
            return catalog if self._typed_scope(caller_scope) is scope else None

    def _validate_backend_catalog(self):
        catalog = self._typed_catalog(lambda *_: True)
        parse_draft_tool_parameter_catalog(json.dumps(catalog, allow_nan=False).encode())

    def _typed_catalog(self, allows):
        snapshot = self._catalog(allows)
        parameters = []
        for item in snapshot["parameters"]:
            kind = item["type"]
            if kind not in ("number", "boolean", "choice"):
                continue
            parameter = {key: item[key] for key in ("id", "name", "type", "value")}
            if kind == "number":
                parameter.update({key: item[key] for key in ("unit", "minimum", "maximum")})
                if "conversion" in item:
                    parameter["conversion"] = item["conversion"].copy()
            elif kind == "choice":
                parameter["choices"] = deepcopy(item["choices"])
            if "description" in item:
                parameter["description"] = item["description"]
            if "semantic" in item:
                parameter["semantic"] = item["semantic"].copy()
            parameter["access"] = {
                "read": True, "write": item["writable"] and allows("write", item["id"]),
                "automate": False, "modulate": False,
            }
            parameters.append(parameter)
        return {
            "revision": 1, "projectId": self._project_id, "instanceId": self._instance_id,
            "projectRevision": snapshot["revision"], "catalogRevision": snapshot["catalogRevision"],
            "plugin": {"format": self._backend.format, "pluginId": self._backend.plugin_id},
            "parameters": parameters,
        }

    def _write(self, edit, confirmed, allows, *, undo=False, before_write=None):
        if edit["projectId"] != self._project_id or edit["instanceId"] != self._instance_id:
            return {"status": "wrong-target"}
        parameter_id = edit["parameterId"]
        if not allows("read", parameter_id) or not allows("write", parameter_id):
            return {"status": "denied"}
        if edit["baseRevision"] != self._revision:
            return {"status": "stale"}

        snapshot = self._backend.snapshot()
        if not allows("read", parameter_id) or not allows("write", parameter_id):
            return {"status": "denied"}
        catalog_revision = snapshot["catalogRevision"]
        if edit["catalogRevision"] != catalog_revision:
            return {"status": "catalog-changed"}
        parameter = next((p for p in snapshot["parameters"] if p["id"] == parameter_id), None)
        if parameter is None or not parameter["writable"]:
            return {"status": "unsupported"}

        before, after = edit["before"], edit["after"]
        if not _matches_parameter_type(parameter, before) or not _matches_parameter_type(parameter, after):
            return {"status": "invalid-value"}
        numeric = parameter["type"] == "number"
        if numeric:
            if (edit.get("unit") != parameter["unit"]
                    or not parameter["minimum"] <= after <= parameter["maximum"]):
                return {"status": "invalid-value"}
        elif "unit" in edit:
            return {"status": "invalid-value"}
        if not _matches_parameter_type(parameter, parameter["value"]) or parameter["value"] != before:
            return {"status": "stale"}
        if before == after:
            return {"status": "unchanged"}
        if self._requires_reopen:
            return {"status": "reopen-required"}
        if confirmed is not True:
            result = {"status": "checked", "before": before, "after": after}
            if numeric:
                result["unit"] = edit["unit"]
            return result
        if self._revision == MAX_SAFE_INTEGER:
            return {"status": "revision-exhausted"}

        write = self._backend.compare_and_set
        if undo:
            write = getattr(self._backend, "undo_compare_and_set", write)
        def guard_write():
            if before_write is not None:
                before_write()
            if not allows("read", parameter_id) or not allows("write", parameter_id):
                raise _WriteAccessRevoked

        guarded_write = getattr(self._backend, "write_with_commit_guard", None)
        try:
            guard_write()
            if guarded_write is not None:
                result = guarded_write(catalog_revision, parameter_id, before, after, undo=undo, before_commit=guard_write)
            else:
                result = write(catalog_revision, parameter_id, before, after)
        except _WriteAccessRevoked:
            return {"status": "denied"}
        # A native write may already have happened. Never publish an unverified
        # revision or attempt a compensating write against an unknown value.
        if (not isinstance(result, dict) or not isinstance(result.get("status"), str)
                or (result["status"] == "applied" and
                    (result.get("value") != after or not _matches_parameter_type(parameter, result["value"])))):
            self._project_state.reopen_required = True
            return {"status": "reopen-required", "sessionClosed": True}
        if result["status"] == "reopen-required":
            self._project_state.reopen_required = True
        if result["status"] != "applied":
            return result
        self._revision += 1
        return {"status": "applied", "revision": self._revision, "value": result["value"]}

    def proposal(self, source, confirmed=False):
        request = parse_draft_tool_proposal_request(source)
        edit = request["input"]
        if (request["revision"] != 1 or request["operation"] != OPERATION or request["target"] != TARGET
                or not isinstance(edit, dict) or edit.keys() != INPUT_FIELDS
                or not all(isinstance(edit[k], str) and edit[k] for k in TEXT_FIELDS)
                or not all(_revision(edit[k]) for k in REVISION_FIELDS)
                or not all(_number(edit[k]) for k in VALUE_FIELDS)):
            return {"status": "invalid-proposal"}
        with self._lock:
            return self._apply(edit, confirmed, self._allows)

    def typed_proposal(self, source, confirmed=False, *, request_id=None, caller_scope=None, before_apply=None,
                       before_write=None):
        """A confirmed request ID can recover its Apply result in this host session."""
        if not isinstance(source, (bytes, bytearray)):
            return {"status": "invalid-proposal"}
        source = bytes(source)
        request = parse_draft_tool_proposal_request(source)
        if request["operation"] != TYPED_OPERATION:
            return {"status": "invalid-proposal"}
        if request_id is not None and (not isinstance(request_id, str) or not request_id):
            return {"status": "invalid-request-id"}
        with self._lock:
            scope = self._typed_scope(caller_scope)
            if scope is None:
                return {"status": "denied"}
            allows, receipts, _ = scope
            return self._dispatch_typed(request, source, confirmed, request_id, allows, receipts, caller_scope,
                                        before_apply, before_write)

    def _dispatch_typed(self, request, source, confirmed, request_id, allows, receipts, caller_scope, before_apply,
                        before_write):
        catalog = self._typed_catalog(allows)
        if self._typed_scope(caller_scope) is None:
            return {"status": "denied"}
        status = check_draft_tool_parameter_proposal(catalog, request)
        if confirmed is True and request_id is not None and status not in {"invalid-proposal", "wrong-target", "denied"}:
            receipt = receipts.get(request_id)
            if receipt is not None:
                return self._receipt_result(receipt, catalog, source)

        if status == "checked" and self._requires_reopen:
            return {"status": "reopen-required"}
        if status != "checked" or confirmed is not True:
            return {"status": status}
        if before_apply is not None and (blocked := before_apply()) is not None:
            return blocked
        edit = dict(request["input"])
        edit["baseRevision"] = edit.pop("projectRevision")
        result = self._apply(edit, confirmed, allows, caller_scope=caller_scope, before_write=before_write)
        if request_id is not None and result["status"] == "applied":
            receipts[request_id] = (edit["parameterId"], source, result.copy())
        return result

    @staticmethod
    def _receipt_result(receipt, catalog, source):
        parameter_id, original_source, result = receipt
        if not any(item["id"] == parameter_id and item["access"]["write"] for item in catalog["parameters"]):
            return {"status": "denied"}
        if source is not None and source != original_source:
            return {"status": "request-id-conflict"}
        return result.copy()

    def typed_receipt(self, request_id, *, caller_scope, source=None):
        if not isinstance(request_id, str) or not request_id:
            return {"status": "invalid-request-id"}
        with self._lock:
            scope = self._typed_scope(caller_scope)
            if scope is None:
                return {"status": "denied"}
            allows, receipts, _ = scope
            receipt = receipts.get(request_id)
            if receipt is None:
                return {"status": "not-found"}
            catalog = self._typed_catalog(allows)
            if self._typed_scope(caller_scope) is not scope:
                return {"status": "denied"}
            return self._receipt_result(receipt, catalog, source)

    def _apply(self, edit, confirmed, allows, *, caller_scope=None, before_write=None):
        result = self._write(edit, confirmed, allows, before_write=before_write)
        if result["status"] == "applied":
            self._undo = (caller_scope, {
                **edit, "baseRevision": result["revision"], "before": result["value"], "after": edit["before"],
            })
        return result

    def reconcile_saved_checkpoint(self):
        """Reload a checkpoint after an external save on a persistence-aware backend."""
        with self._lock:
            reconcile = getattr(self._backend, "reconcile_checkpoint", None)
            if reconcile is None:
                return {"status": "unsupported"}
            result = reconcile(self._revision)
            if result["status"] == "reconciled":
                self._revision = result["revision"]
                self._undo = None
            return result

    def undo(self, confirmed=False, *, caller_scope=None, before_write=None, receipt_key=None):
        with self._lock:
            scope = self._typed_scope(caller_scope)
            if scope is None:
                return {"status": "denied"}
            if self._undo is None:
                return {"status": "no-undo"}
            owner, edit = self._undo
            if caller_scope is not None and caller_scope is not owner:
                return {"status": "no-undo"}
            result = self._write(edit, confirmed, scope[0], undo=True, before_write=before_write)
            if result["status"] == "applied":
                self._undo = None
                if receipt_key is not None:
                    request_id, source = receipt_key
                    scope[1][request_id] = (edit["parameterId"], source, result.copy())
            return result


class ReferencePluginSession:
    """Route authorized clients across the loaded instances of an open project."""

    def __init__(self, project_id, backends, allows_instance, allows_parameter, *, reconcile_checkpoint=None,
                 capture_inventory_layout=None, enable_global_mix_transactions=False, commit_global_mix=None,
                 replace_effect_layout=None, commit_effect_layout=None, capture_effect_insert_candidates=None,
                 stage_effect_insert=None, commit_effect_insertion=None, inspect_effect_removal=None,
                 commit_effect_removal=None, restore_effect_removal=None):
        if replace_effect_layout is not None and commit_effect_layout is not None:
            raise ValueError("Select one effect layout writer")
        if (replace_effect_layout is not None or commit_effect_layout is not None) and (
            capture_inventory_layout is None or commit_global_mix is not None or reconcile_checkpoint is not None
        ):
            raise ValueError("Effect layout replacement requires a live inventory without independent checkpoint writers")
        if commit_effect_insertion is not None and (commit_effect_layout is None or stage_effect_insert is None):
            raise ValueError("Saved insertion requires a staged factory and guarded layout writer for Undo")
        if stage_effect_insert is not None and (
            (replace_effect_layout is None and commit_effect_insertion is None) or capture_effect_insert_candidates is None
        ):
            raise ValueError("Effect insertion requires a layout writer and a host candidate catalog")
        if commit_effect_removal is not None or restore_effect_removal is not None:
            if (commit_effect_removal is None or restore_effect_removal is None or inspect_effect_removal is None
                    or capture_inventory_layout is None or commit_global_mix is not None or reconcile_checkpoint is not None):
                raise ValueError("Effect removal requires inspection, paired writers and one checkpoint owner")
        self._project_id = project_id
        self._state = _ProjectState()
        self._allows_instance = allows_instance
        self._allows_parameter = allows_parameter
        self._reconcile_checkpoint = reconcile_checkpoint
        self._capture_inventory_layout = capture_inventory_layout
        self._capture_effect_insert_candidates = capture_effect_insert_candidates
        self._stage_effect_insert = stage_effect_insert
        self._commit_effect_insertion = commit_effect_insertion
        self._inspect_effect_removal = inspect_effect_removal
        self._commit_effect_removal = commit_effect_removal
        self._restore_effect_removal = restore_effect_removal
        self._global_mix_transactions = enable_global_mix_transactions
        self._commit_global_mix = commit_global_mix
        self._replace_effect_layout = (guarded_layout_replace(replace_effect_layout)
                                       if replace_effect_layout is not None else commit_effect_layout)
        self._effect_reorder_undo = None
        self._effect_insert_undo = None
        self._effect_remove_undo = None
        self._effect_insert_receipts = {}
        self._effect_remove_receipts = {}
        self._effect_reorder_receipts = {}
        self._mix_batch_undo = None
        self._mix_batch_receipts = {}
        self._closed = False
        self._sync = None
        self._published_revision = 1

        self._instances = {key: self._build_instance(key, backend) for key, backend in backends.items()}
        self._clients = {None: (allows_instance, dict.fromkeys(self._instances), None, {}, lambda *_: None)}

    def replace_live_instance(self, instance_id, expected_backend, replacement, *, expected_revision):
        """Trusted control thread only. The caller owns both devices and their lifetimes."""
        with self._state.lock as outermost:
            if not outermost:
                return {"status": "busy"}
            if self._closed or self._state.reopen_required:
                return {"status": "reopen-required"}
            if (self._sync is not None or self._capture_inventory_layout is not None
                    or self._reconcile_checkpoint is not None or self._commit_global_mix is not None
                    or self._global_mix_transactions):
                return {"status": "unsupported"}
            current = self._instances.get(instance_id) if isinstance(instance_id, str) else None
            if (not current or current[1]._backend is not expected_backend
                    or type(expected_revision) is not int or expected_revision != self._state.revision):
                return {"status": "stale"}
            if expected_revision >= MAX_SAFE_INTEGER:
                return {"status": "revision-exhausted"}
            if any(host._backend is replacement for _, host in self._instances.values()):
                return {"status": "already-attached"}
            try:
                if (not callable(getattr(replacement, "compare_and_set", None))
                        or getattr(replacement, "requires_reopen", False)):
                    return {"status": "unavailable"}
                candidate = self._build_instance(instance_id, replacement)
                candidate[1]._validate_backend_catalog()
            except (OSError, RuntimeError, ValueError, KeyError, AttributeError, TypeError):
                return {"status": "unavailable"}

            # Snapshotting may call into the host. Never publish across a concurrent edit.
            if (self._closed or self._state.reopen_required or self._sync is not None
                    or self._state.revision != expected_revision or self._instances.get(instance_id) is not current):
                return {"status": "stale"}
            # Preserve each client's previous poll snapshot so it observes the removal.
            # A new host grant is required even for an identical product in the same slot.
            for client, (_, scopes, _, _, _) in self._clients.items():
                if client is not None:
                    scopes.pop(instance_id, None)
            current[1]._typed_scopes.clear()
            current[1]._undo = None
            self._instances[instance_id] = candidate
            self._state.revision += 1
            return {"status": "replaced", "revision": self._state.revision}

    def _build_instance(self, instance_id, backend):
        def allows(access, parameter_id):
            return self._allows_instance(instance_id) and self._allows_parameter(instance_id, access, parameter_id)

        host = ReferenceParameterHost(self._project_id, instance_id, backend, allows, project_state=self._state)
        return {"format": backend.format, "pluginId": backend.plugin_id}, host

    def reconcile_saved_checkpoint(self):
        """Reload an external checkpoint on the trusted host control path."""
        with self._state.lock:
            if self._closed:
                return {"status": "reopen-required", "sessionClosed": True}
            if self._reconcile_checkpoint is None:
                return {"status": "unsupported"}
            blocked = self._pending_edit()
            if blocked is not None:
                return blocked
            result = self._reconcile_checkpoint(self._state.revision)
            if result.get("sessionClosed"):
                self._invalidate_session()
            elif result["status"] == "reconciled":
                self._state.revision = result["revision"]
                self._mix_batch_undo = None
                for _, host in self._instances.values():
                    host._undo = None
                if not self.flush_project_sync():
                    return {**result, "sync": "pending"}
            return result

    def _invalidate_session(self):
        self._closed = True
        if self._sync is not None:
            self._sync.close()
        self._effect_reorder_undo = None
        self._effect_insert_undo = None
        self._effect_remove_undo = None
        self._effect_insert_receipts.clear()
        self._effect_remove_receipts.clear()
        self._effect_reorder_receipts.clear()
        self._mix_batch_undo = None
        self._mix_batch_receipts.clear()
        self._clients.clear()
        for _, host in self._instances.values():
            host._typed_scopes.clear()
            host._undo = None

    def enable_project_sync(self, capture_views):
        """Create the local publication channel before the first project edit."""
        with self._state.lock:
            if self._closed or self._sync is not None or self._state.revision != 1:
                raise ValueError("Project Sync must be enabled once at project open")
            self._sync = ProjectSyncHost(self._project_id, capture_views())
            self._capture_views = capture_views
            return self._sync

    def flush_project_sync(self):
        """Retry an unpublished live commit on the host control path."""
        with self._state.lock:
            if self._closed:
                return False
            revision = self._state.revision
            if self._sync is None or revision == self._published_revision:
                return True
            try:
                published = self._sync.publish_committed(self._published_revision, self._capture_views())
            except (OSError, SdkError):
                return False
            self._published_revision = published
            return True

    def _pending_edit(self):
        if self._sync is not None and self._published_revision != self._state.revision:
            return {"status": "sync-pending", "revision": self._state.revision}

    def _dispatch(self, operation):
        revision = self._state.revision
        result = operation()
        if result.get("sessionClosed"):
            self._invalidate_session()
            return {"status": result["status"]}
        if self._state.revision != revision:
            self.flush_project_sync()
        return self._with_sync_status(result)

    def _with_sync_status(self, result):
        if (self._sync is not None and result["status"] == "applied"
                and result["revision"] > self._published_revision):
            return {**result, "sync": "pending"}
        return result

    def open_client(self, allows_instance, allows_parameter, *, active=None):
        """Create a host-owned handle for a local client's discovery and edits."""
        def visible(instance_id):
            return self._allows_instance(instance_id) and allows_instance(instance_id)

        def bind(instance_id, host):
            def allows(access, parameter_id):
                return visible(instance_id) and allows_parameter(instance_id, access, parameter_id)

            return host.open_typed_scope(allows, active=active)

        client = object()
        with self._state.lock:
            if self._closed:
                raise SdkError("SDK.STALE_ARTIFACT", "The saved plug-in session must be reopened.")
            self._clients[client] = (visible, {
                instance_id: bind(instance_id, host) for instance_id, (_, host) in self._instances.items()
            }, active, {}, bind)
        return client

    def close_client(self, client):
        if type(client) is object:
            with self._state.lock:
                entry = self._clients.pop(client, None)
                if entry is not None:
                    self._mix_batch_receipts.pop(client, None)
                    self._effect_reorder_receipts.pop(client, None)
                    self._effect_insert_receipts.pop(client, None)
                    self._effect_remove_receipts.pop(client, None)
                    for instance_id, scope in entry[1].items():
                        self._instances[instance_id][1].revoke_typed_scope(scope)
                    if self._mix_batch_undo is not None and self._mix_batch_undo[0] is client:
                        self._mix_batch_undo = None
                    if self._effect_reorder_undo is not None and self._effect_reorder_undo[0] is client:
                        self._effect_reorder_undo = None
                    if self._effect_insert_undo is not None and self._effect_insert_undo.owner is client:
                        self._effect_insert_undo = None
                    if self._effect_remove_undo is not None and self._effect_remove_undo.owner is client:
                        self._effect_remove_undo = None

    def _client(self, caller_scope):
        if caller_scope is not None and type(caller_scope) is not object:
            return None
        entry = self._clients.get(caller_scope)
        if entry is not None and entry[2] is not None and not entry[2]():
            self.close_client(caller_scope)
            return None
        return entry

    def _route(self, instance_id, caller_scope):
        entry = self._client(caller_scope)
        if (entry and isinstance(instance_id, str) and instance_id in self._instances
                and instance_id in entry[1] and entry[0](instance_id)):
            return self._instances[instance_id][1], entry[1][instance_id]
        return None, None

    def list_instances(self, *, caller_scope=None):
        with self._state.lock:
            entry = self._client(caller_scope)
            if entry is None:
                return []
            return [{"instanceId": instance_id, "plugin": plugin.copy()}
                    for instance_id, (plugin, _) in self._instances.items()
                    if instance_id in entry[1] and entry[0](instance_id)]

    def catalog(self, instance_id, *, caller_scope=None):
        with self._state.lock:
            host, scope = self._route(instance_id, caller_scope)
            return host.typed_catalog(caller_scope=scope) if host else None

    @property
    def supports_global_inventory(self):
        return self._capture_inventory_layout is not None

    @property
    def supports_effect_reorder(self):
        return self._replace_effect_layout is not None

    @property
    def supports_effect_insert_preview(self):
        return self._capture_effect_insert_candidates is not None and self.supports_global_inventory

    @property
    def supports_effect_insert_transactions(self):
        return self._stage_effect_insert is not None

    def read_global_inventory(self, allows_track, *, caller_scope, allows_endpoint=None, complete_effect_track=None,
                              layout=None):
        """Capture layout and the connection's parameter grants under the project lock."""
        if not self.supports_global_inventory or allows_track is None:
            return {"status": "unsupported"}
        with self._state.lock:
            grant = self._client(caller_scope)
            if caller_scope is None or grant is None:
                return {"status": "denied"}
            if self._state.reopen_required:
                return {"status": "inventory-unavailable"}
            revision = self._state.revision
            try:
                if layout is None:
                    layout = self._capture_inventory_layout()
            except OSError:
                return {"status": "inventory-unavailable"}
            if self._client(caller_scope) is not grant:
                return {"status": "denied"}
            visible_tracks = {track["trackId"] for track in layout["tracks"] if allows_track(track["trackId"])}
            endpoints = layout.get("externalEndpoints", [])
            visible_endpoints = ({row["endpointId"] for row in endpoints if allows_endpoint(row["endpointId"])}
                                 if allows_endpoint is not None else set())
            placements = layout["instances"]
            if {row["instanceId"] for row in placements} != self._instances.keys():
                return {"status": "inventory-unavailable"}
            instances = [{**row, **self._instances[row["instanceId"]][0]} for row in placements]
            visible_instances = {
                row["instanceId"] for row in instances if row["trackId"] in visible_tracks and grant[0](row["instanceId"])
            }
            if complete_effect_track is not None and (
                complete_effect_track not in visible_tracks or any(
                    row["trackId"] == complete_effect_track and row.get("kind") == "effect"
                    and row["instanceId"] not in visible_instances for row in instances
                )
            ):
                return {"status": "denied"}
            catalogs = [self.catalog(instance_id, caller_scope=caller_scope) for instance_id in visible_instances]
            if self._client(caller_scope) is not grant:
                return {"status": "denied"}
            if (self._state.revision != revision or self._state.reopen_required
                    or any(catalog is None for catalog in catalogs)):
                return {"status": "inventory-unavailable"}
            try:
                inventory = build_global_plugin_inventory({
                    "projectId": self._project_id, "projectRevision": revision,
                    "tracks": layout["tracks"], "connections": layout["connections"],
                    "instances": instances, "catalogs": catalogs, "externalEndpoints": endpoints,
                }, visible_tracks=visible_tracks, visible_instances=visible_instances, visible_endpoints=visible_endpoints)
            except ValueError:
                return {"status": "inventory-unavailable"}
            return {"status": "ok", "inventory": inventory}

    def read_effect_chain(self, track_id, revision, allows_track, *, caller_scope, allows_reorder=None, allows_insert=None):
        """Read ordered, visible effects at the requested project revision."""
        captured = self.read_global_inventory(allows_track, caller_scope=caller_scope)
        if captured["status"] != "ok":
            return captured
        inventory = captured["inventory"]
        track = next((track for track in inventory["tracks"] if track["trackId"] == track_id), None)
        if track is None:
            return {"status": "denied"}
        if type(revision) is not int or inventory["projectRevision"] != revision:
            return {"status": "stale"}
        chain = self._effect_chain_view(inventory, track)
        if self.supports_effect_reorder and allows_reorder is not None and allows_reorder(track_id):
            complete = self.read_global_inventory(allows_track, caller_scope=caller_scope, complete_effect_track=track_id)
            if (complete["status"] == "ok" and complete["inventory"]["projectRevision"] == revision
                    and allows_reorder(track_id)):
                chain["supportedOperations"] = ["reorder"]
            if self._client(caller_scope) is None:
                return {"status": "denied"}
        if self.supports_effect_insert_transactions and allows_insert is not None:
            offer = self.list_effect_insert_candidates(track_id, revision, allows_track, allows_insert,
                                                       caller_scope=caller_scope)
            if offer["status"] == "ok" and offer["effects"]:
                chain["supportedOperations"].append("insert")
            if self._client(caller_scope) is None:
                return {"status": "denied"}
        return {"status": "ok", "chain": chain}

    @staticmethod
    def _effect_chain_view(inventory, track):
        effects = [
            {key: plugin[key] for key in ("instanceId", "format", "pluginId", "bypass")}
            for plugin in track["plugins"] if plugin["kind"] == "effect"
        ]
        return {
            "projectId": inventory["projectId"], "projectRevision": inventory["projectRevision"], "trackId": track["trackId"],
            "visibility": "authorized", "effects": effects, "supportedOperations": [],
        }

    def preview_effect_chain(self, source, allows_track, *, caller_scope):
        request = read_effect_chain_reorder(source)
        if request is None:
            return {"status": "invalid-proposal"}
        return self._preview_effect_chain(request, allows_track, caller_scope)

    def _preview_effect_chain(self, request, allows_track, caller_scope, *, layout=None):
        captured = self.read_global_inventory(allows_track, caller_scope=caller_scope,
                                              complete_effect_track=request["trackId"], layout=layout)
        if captured["status"] != "ok":
            return captured
        inventory = captured["inventory"]
        track = next(track for track in inventory["tracks"] if track["trackId"] == request["trackId"])
        return preview_effect_chain_reorder(self._effect_chain_view(inventory, track), request)

    @property
    def supports_effect_removal_preview(self):
        return self.supports_global_inventory and self._inspect_effect_removal is not None

    def preview_effect_removal(self, source, allows_track, allows_remove, *, caller_scope):
        if self._inspect_effect_removal is None or allows_remove is None:
            return {"status": "unsupported"}
        request = read_effect_removal(source)
        if request is None:
            return {"status": "invalid-proposal"}
        track_id, instance_id = request["trackId"], request["instanceId"]
        with self._state.lock:
            grant = self._client(caller_scope)
            if grant is None or not allows_remove(track_id, instance_id):
                return {"status": "denied"}
            captured = self.read_global_inventory(allows_track, caller_scope=caller_scope, complete_effect_track=track_id)
            if captured["status"] != "ok":
                return captured
            inventory = captured["inventory"]
            if inventory["projectId"] != request["projectId"]:
                return {"status": "wrong-target"}
            track = next(track for track in inventory["tracks"] if track["trackId"] == track_id)
            chain = self._effect_chain_view(inventory, track)
            before = [row["instanceId"] for row in chain["effects"]]
            if chain["projectRevision"] != request["projectRevision"] or request["before"] != before:
                return {"status": "stale"}
            decision = self._inspect_effect_removal(track_id, before, instance_id)
            if (self._client(caller_scope) is not grant or not allows_track(track_id)
                    or not allows_remove(track_id, instance_id) or not all(grant[0](key) for key in before)):
                return {"status": "denied"}
            if chain["projectRevision"] != self._state.revision or self._state.reopen_required:
                return {"status": "stale"}
            if decision["status"] != "checked":
                return decision
            return {"status": "checked", "projectRevision": chain["projectRevision"], "trackId": track_id,
                    "instanceId": instance_id, "before": before, "after": [key for key in before if key != instance_id]}

    @property
    def supports_effect_removal_transactions(self):
        return self.supports_effect_removal_preview and self._commit_effect_removal is not None

    def read_effect_removal_receipt(self, request_id, allows_track, allows_remove, *, caller_scope, identity=None):
        if not self.supports_effect_removal_transactions or allows_track is None or allows_remove is None:
            return {"status": "unsupported"}
        if not isinstance(request_id, str) or not request_id:
            return {"status": "invalid-request-id"}
        with self._state.lock:
            grant = self._client(caller_scope)
            if caller_scope is None or grant is None:
                return {"status": "denied"}
            receipt = self._effect_remove_receipts.get(caller_scope, {}).get(request_id)
            if receipt is None:
                return {"status": "not-found"}
            if (not allows_track(receipt.track_id) or not grant[0](receipt.instance_id)
                    or not allows_remove(receipt.track_id, receipt.instance_id) or self._client(caller_scope) is not grant):
                return {"status": "denied"}
            if identity is not None and receipt.identity != identity:
                return {"status": "request-id-conflict"}
            result = {"status": "applied", "revision": receipt.revision}
            if receipt.identity[0] == "remove":
                result["instanceId"] = receipt.instance_id
            return self._with_sync_status(result)

    def _remember_effect_removal(self, caller_scope, request_id, identity, track_id, key):
        if request_id is not None:
            self._effect_remove_receipts.setdefault(caller_scope, {})[request_id] = _EffectRemoveReceipt(
                identity, track_id, key, self._state.revision,
            )

    def apply_effect_removal(self, source, allows_track, allows_remove, *, caller_scope, confirmed=False,
                             request_id=None, before_write=None):
        if not self.supports_effect_removal_transactions or caller_scope is None:
            return {"status": "unsupported"}
        if not isinstance(source, bytes):
            return {"status": "invalid-proposal"}
        preview = partial(self.preview_effect_removal, source, allows_track, allows_remove, caller_scope=caller_scope)
        with self._state.lock:
            identity = ("remove", sha256(source).digest())
            if request_id is not None:
                receipt = self.read_effect_removal_receipt(request_id, allows_track, allows_remove,
                                                           caller_scope=caller_scope, identity=identity)
                if receipt["status"] != "not-found":
                    return receipt
            review = preview()
            if review["status"] != "checked" or not confirmed:
                return review
            if (blocked := self._mix_transaction_blocked()) is not None:
                return blocked
            try:
                original = deepcopy(self._capture_inventory_layout())
            except OSError:
                return {"status": "inventory-unavailable"}
            track_id, key = review["trackId"], review["instanceId"]
            candidate = remove_effect_layout(original, track_id, key)
            if candidate is None:
                return {"status": "stale"}
            result = self._write_effect_removal(original, candidate, key, review, preview, before_write, undo=False)
            if result["status"] != "applied":
                return result
            instance = self._instances.pop(key)
            for _, scopes, _, _, _ in self._clients.values():
                instance[1].revoke_typed_scope(scopes.pop(key))
            self._state.revision += 1
            self._effect_remove_undo = _EffectRemoveUndo(
                caller_scope, self._state.revision, track_id, key, original, candidate, instance,
            )
            self._remember_effect_removal(caller_scope, request_id, identity, track_id, key)
            self.flush_project_sync()
            return self._with_sync_status({"status": "applied", "revision": self._state.revision, "instanceId": key})

    def _write_effect_removal(self, original, candidate, key, review, preview, before_write, *, undo):
        forward, reverse = self._commit_effect_removal, self._restore_effect_removal
        if undo:
            forward, reverse = reverse, forward

        def guard():
            if before_write is not None:
                before_write()
            current = preview()
            if current != review:
                raise EffectLayoutGuardRejected("stale" if current["status"] == "checked" else current["status"])

        def write(expected, updated, before_commit):
            writer = forward if updated == candidate else reverse
            return writer(expected, updated, before_commit, key)

        return self._mix_failed(apply_effect_layout(self._capture_inventory_layout, write, original, candidate, guard))

    def undo_effect_removal(self, revision, allows_track, allows_remove, *, caller_scope, confirmed=False,
                            request_id=None, before_write=None):
        if self._restore_effect_removal is None or allows_track is None or allows_remove is None:
            return {"status": "unsupported"}
        identity = _undo_source(revision)
        if identity is None:
            return {"status": "invalid-revision"}
        with self._state.lock:
            if request_id is not None:
                receipt = self.read_effect_removal_receipt(request_id, allows_track, allows_remove,
                                                           caller_scope=caller_scope, identity=identity)
                if receipt["status"] != "not-found":
                    return receipt

            def preview():
                grant = self._client(caller_scope)
                if caller_scope is None or grant is None:
                    return {"status": "denied"}
                undo = self._effect_remove_undo
                if undo is None or undo.owner is not caller_scope:
                    return {"status": "no-undo"}
                if revision != undo.revision or revision != self._state.revision:
                    return {"status": "stale"}
                if not allows_remove(undo.track_id, undo.instance_id) or not grant[0](undo.instance_id):
                    return {"status": "denied"}
                try:
                    layout = self._capture_inventory_layout()
                except OSError:
                    return {"status": "inventory-unavailable"}
                if layout != undo.removed_layout:
                    return {"status": "stale"}
                captured = self.read_global_inventory(allows_track, caller_scope=caller_scope,
                                                      complete_effect_track=undo.track_id, layout=layout)
                if captured["status"] != "ok":
                    return captured
                if (self._client(caller_scope) is not grant or not allows_track(undo.track_id)
                        or not grant[0](undo.instance_id) or not allows_remove(undo.track_id, undo.instance_id)):
                    return {"status": "denied"}
                return {"status": "checked", "trackId": undo.track_id, "instanceId": undo.instance_id}

            review = preview()
            if review["status"] != "checked" or not confirmed:
                return review
            if (blocked := self._mix_transaction_blocked()) is not None:
                return blocked
            undo = self._effect_remove_undo
            key = undo.instance_id
            result = self._write_effect_removal(
                undo.removed_layout, undo.original_layout, key, review, preview, before_write, undo=True,
            )
            if result["status"] != "applied":
                return result
            self._instances[key] = undo.instance
            for entry in self._clients.values():
                entry[1][key] = entry[4](key, undo.instance[1])
            self._effect_remove_undo = None
            self._state.revision += 1
            self._remember_effect_removal(caller_scope, request_id, identity, undo.track_id, key)
            self.flush_project_sync()
            return self._with_sync_status({"status": "applied", "revision": self._state.revision})

    def _effect_insert_context(self, track_id, revision, allows_track, allows_insert, caller_scope, *, layout=None):
        if not self.supports_effect_insert_preview or allows_insert is None:
            return {"status": "unsupported"}, None
        captured = self.read_global_inventory(allows_track, caller_scope=caller_scope, complete_effect_track=track_id,
                                              layout=layout)
        if captured["status"] != "ok":
            return captured, None
        inventory = captured["inventory"]
        if type(revision) is not int or inventory["projectRevision"] != revision:
            return {"status": "stale"}, None
        try:
            offer = public_effect_candidates(self._capture_effect_insert_candidates(track_id))
        except (OSError, ValueError):
            offer = None
        if offer is None:
            return {"status": "catalog-unavailable"}, None
        offer["effects"] = [row for row in offer["effects"] if allows_insert(track_id, row["format"], row["pluginId"])]
        track = next(track for track in inventory["tracks"] if track["trackId"] == track_id)
        grant = self._client(caller_scope)
        if (grant is None or not allows_track(track_id)
                or not all(grant[0](row["instanceId"]) for row in track["plugins"] if row["kind"] == "effect")
                or self._client(caller_scope) is not grant):
            return {"status": "denied"}, None
        if self._state.revision != revision:
            return {"status": "stale"}, None
        return {"status": "ok", "trackId": track_id, "projectRevision": revision, **offer}, self._effect_chain_view(inventory, track)

    def list_effect_insert_candidates(self, track_id, revision, allows_track, allows_insert, *, caller_scope):
        with self._state.lock:
            result, _ = self._effect_insert_context(track_id, revision, allows_track, allows_insert, caller_scope)
            return result

    def preview_effect_insertion(self, source, allows_track, allows_insert, *, caller_scope):
        request = read_effect_insert(source)
        if request is None:
            return {"status": "invalid-proposal"}
        with self._state.lock:
            return self._preview_effect_insert(request, allows_track, allows_insert, caller_scope)

    def _preview_effect_insert(self, request, allows_track, allows_insert, caller_scope, *, layout=None):
        offer, chain = self._effect_insert_context(request["trackId"], request["projectRevision"], allows_track,
                                                   allows_insert, caller_scope, layout=layout)
        return offer if chain is None else preview_effect_insert(chain, offer, request)

    def read_effect_insert_receipt(self, request_id, allows_track, allows_insert, *, caller_scope, identity=None):
        if not self.supports_effect_insert_transactions or allows_track is None or allows_insert is None:
            return {"status": "unsupported"}
        if not isinstance(request_id, str) or not request_id:
            return {"status": "invalid-request-id"}
        with self._state.lock:
            grant = self._client(caller_scope)
            if caller_scope is None or grant is None:
                return {"status": "denied"}
            receipt = self._effect_insert_receipts.get(caller_scope, {}).get(request_id)
            if receipt is None:
                return {"status": "not-found"}
            if (not allows_track(receipt.track_id) or not allows_insert(receipt.track_id, *receipt.plugin)
                    or not grant[0](receipt.instance_id) or self._client(caller_scope) is not grant):
                return {"status": "denied"}
            if identity is not None and identity != receipt.identity:
                return {"status": "request-id-conflict"}
            return self._with_sync_status(receipt.result())

    def _remember_effect_insert_result(self, request_id, identity, caller_scope, track_id, instance_id, plugin):
        if request_id is not None:
            self._effect_insert_receipts.setdefault(caller_scope, {})[request_id] = _EffectInsertReceipt(
                identity, track_id, instance_id, (plugin["format"], plugin["pluginId"]), self._state.revision,
            )

    def apply_effect_insertion(self, source, allows_track, allows_insert, *, caller_scope, confirmed=False,
                               before_write=None, request_id=None):
        if self._stage_effect_insert is None:
            return {"status": "unsupported"}
        with self._state.lock:
            identity = ("insert", sha256(source).digest()) if request_id is not None else None
            if request_id is not None:
                prior = self.read_effect_insert_receipt(request_id, allows_track, allows_insert,
                                                        caller_scope=caller_scope, identity=identity)
                if prior["status"] != "not-found":
                    return prior
            request = read_effect_insert(source)
            if request is None:
                return {"status": "invalid-proposal"}
            try:
                layout = deepcopy(self._capture_inventory_layout())
            except OSError:
                return {"status": "inventory-unavailable"}
            preview = self._preview_effect_insert(request, allows_track, allows_insert, caller_scope, layout=layout)
            if preview["status"] != "checked" or not confirmed:
                return preview
            if (blocked := self._mix_transaction_blocked()) is not None:
                return blocked
            instance_id = "effect." + uuid4().hex
            if instance_id in self._instances:
                return {"status": "factory-unavailable"}
            grant = self._client(caller_scope)
            if grant is None or not grant[0](instance_id):
                return {"status": "denied"}
            candidate = insert_effect_layout(layout, preview, instance_id)
            if candidate is None:
                return {"status": "unsupported"}
            return self._insert_staged_effect(request, preview, layout, candidate, instance_id,
                                              allows_track, allows_insert, caller_scope, before_write, request_id, identity)

    def _insert_staged_effect(self, request, preview, layout, candidate, instance_id,
                              allows_track, allows_insert, caller_scope, before_write, request_id, identity):
        def guard():
            if before_write is not None:
                before_write()
            current = self._preview_effect_insert(request, allows_track, allows_insert, caller_scope)
            if current != preview:
                raise EffectLayoutGuardRejected(current["status"] if current["status"] != "checked" else "stale")
            grant = self._client(caller_scope)
            if grant is None or not grant[0](instance_id):
                raise EffectLayoutGuardRejected("denied")

        if before_write is not None:
            before_write()
        try:
            staged = self._stage_effect_insert(instance_id, deepcopy(preview))
        except (OSError, RuntimeError, ValueError):
            return {"status": "factory-unavailable"}
        if staged is None:
            return {"status": "factory-unavailable"}
        if not isinstance(staged, StagedEffect) or not callable(staged.discard):
            return self._mix_failed({"status": "rollback-incomplete"})
        try:
            result = self._commit_staged_effect(staged.backend, preview["plugin"], layout, candidate, instance_id, guard)
        except BaseException:
            try:
                unchanged = self._capture_inventory_layout() == layout
            except (OSError, RuntimeError, ValueError):
                unchanged = False
            if unchanged:
                self._discard_staged_effect(staged)
            else:
                self._mix_failed({"status": "rollback-incomplete"})
            raise
        if result["status"] not in {"applied", "rollback-incomplete"} and not self._discard_staged_effect(staged):
            return {"status": "rollback-incomplete"}
        if result["status"] != "applied":
            return self._mix_failed(result)
        self._effect_insert_undo = _EffectInsertUndo(
            caller_scope, result["revision"], preview["trackId"], instance_id, layout, candidate, staged,
        )
        self._remember_effect_insert_result(request_id, identity, caller_scope,
                                            preview["trackId"], instance_id, preview["plugin"])
        self.flush_project_sync()
        return self._with_sync_status(result)

    def _discard_staged_effect(self, staged):
        try:
            staged.discard()
        except (OSError, RuntimeError, ValueError):
            self._mix_failed({"status": "rollback-incomplete"})
            return False
        return True

    def _commit_staged_effect(self, backend, plugin, layout, candidate, instance_id, guard):
        if (getattr(backend, "format", None), getattr(backend, "plugin_id", None)) != (plugin["format"], plugin["pluginId"]):
            return {"status": "factory-unavailable"}
        try:
            instance = self._build_instance(instance_id, backend)
            catalog = instance[1]._typed_catalog(lambda *_: True)
            parse_draft_tool_parameter_catalog(json.dumps(catalog, allow_nan=False).encode())
        except (OSError, RuntimeError, ValueError, KeyError, AttributeError, TypeError):
            return {"status": "factory-unavailable"}
        def write(expected, updated, before_commit):
            if self._commit_effect_insertion is not None and updated == candidate:
                return self._commit_effect_insertion(expected, updated, before_commit, instance_id, plugin, backend)
            return self._replace_effect_layout(expected, updated, before_commit)

        result = apply_effect_layout(self._capture_inventory_layout, write, layout, candidate, guard)
        if result["status"] != "applied":
            return result
        self._instances[instance_id] = instance
        for entry in self._clients.values():
            entry[1][instance_id] = entry[4](instance_id, instance[1])
        self._state.revision += 1
        return {"status": "applied", "revision": self._state.revision, "instanceId": instance_id}

    def undo_effect_insertion(self, revision, allows_track, allows_insert, *, caller_scope, confirmed=False,
                              before_write=None, request_id=None):
        if self._stage_effect_insert is None or allows_insert is None:
            return {"status": "unsupported"}
        identity = _undo_source(revision)
        if identity is None:
            return {"status": "invalid-revision"}
        with self._state.lock:
            if caller_scope is None or self._client(caller_scope) is None:
                return {"status": "denied"}
            if request_id is not None:
                prior = self.read_effect_insert_receipt(request_id, allows_track, allows_insert,
                                                        caller_scope=caller_scope, identity=identity)
                if prior["status"] != "not-found":
                    return prior
            undo = self._effect_insert_undo
            if undo is None or undo.owner is not caller_scope:
                return {"status": "no-undo"}
            if revision != self._state.revision or revision != undo.revision:
                return {"status": "stale"}
            preview = self._preview_insert_undo(undo, allows_track, allows_insert)
            if preview["status"] != "checked" or not confirmed:
                return preview
            if (blocked := self._mix_transaction_blocked()) is not None:
                return blocked

            def guard():
                if before_write is not None:
                    before_write()
                current = self._preview_insert_undo(undo, allows_track, allows_insert)
                if current["status"] != "checked":
                    raise EffectLayoutGuardRejected(current["status"])

            result = apply_effect_layout(self._capture_inventory_layout, self._replace_effect_layout,
                                         undo.inserted_layout, undo.original_layout, guard)
            if result["status"] != "applied":
                return self._mix_failed(result)
            instance = self._instances.pop(undo.instance_id)
            for _, scopes, _, _, _ in self._clients.values():
                instance[1].revoke_typed_scope(scopes.pop(undo.instance_id))
            self._effect_insert_undo = None
            if not self._discard_staged_effect(undo.staged):
                return {"status": "rollback-incomplete"}
            self._state.revision += 1
            self._remember_effect_insert_result(request_id, identity, caller_scope, undo.track_id,
                                                undo.instance_id, instance[0])
            self.flush_project_sync()
            return self._with_sync_status({"status": "applied", "revision": self._state.revision})

    def _preview_insert_undo(self, undo, allows_track, allows_insert):
        captured = self.read_global_inventory(allows_track, caller_scope=undo.owner, complete_effect_track=undo.track_id)
        if captured["status"] != "ok":
            return captured
        plugin = self._instances[undo.instance_id][0]
        if not allows_insert(undo.track_id, plugin["format"], plugin["pluginId"]) or self._client(undo.owner) is None:
            return {"status": "denied"}
        try:
            layout = self._capture_inventory_layout()
        except OSError:
            return {"status": "inventory-unavailable"}
        if self._client(undo.owner) is None:
            return {"status": "denied"}
        if self._state.revision != undo.revision or layout != undo.inserted_layout:
            return {"status": "stale"}
        return {"status": "checked", "revision": undo.revision, "trackId": undo.track_id, "instanceId": undo.instance_id}

    def read_effect_chain_receipt(self, request_id, allows_track, allows_reorder, *, caller_scope, identity=None):
        if self._replace_effect_layout is None or allows_reorder is None:
            return {"status": "unsupported"}
        if not isinstance(request_id, str) or not request_id:
            return {"status": "invalid-request-id"}
        with self._state.lock:
            if caller_scope is None or self._client(caller_scope) is None:
                return {"status": "denied"}
            receipt = self._effect_reorder_receipts.get(caller_scope, {}).get(request_id)
            if receipt is None:
                return {"status": "not-found"}
            if not allows_reorder(receipt.track_id):
                return {"status": "denied"}
            captured = self.read_global_inventory(allows_track, caller_scope=caller_scope,
                                                  complete_effect_track=receipt.track_id)
            if captured["status"] != "ok":
                return captured
            track = next(track for track in captured["inventory"]["tracks"] if track["trackId"] == receipt.track_id)
            visible = {plugin["instanceId"] for plugin in track["plugins"] if plugin["kind"] == "effect"}
            if not receipt.instances <= visible or not allows_reorder(receipt.track_id) or self._client(caller_scope) is None:
                return {"status": "denied"}
            if identity is not None and identity != receipt.request:
                return {"status": "request-id-conflict"}
            return self._with_sync_status({"status": "applied", "revision": receipt.revision})

    def apply_effect_chain(self, source, allows_track, allows_reorder, *, caller_scope, confirmed=False, request_id=None,
                           before_write=None):
        identity = ("reorder", sha256(source).digest()) if request_id is not None else None
        with self._state.lock:
            if request_id is not None:
                prior = self.read_effect_chain_receipt(request_id, allows_track, allows_reorder,
                                                       caller_scope=caller_scope, identity=identity)
                if prior["status"] != "not-found":
                    return prior
            request = read_effect_chain_reorder(source)
            if request is None:
                return {"status": "invalid-proposal"}
            return self._reorder_effect_chain(request, allows_track, allows_reorder, caller_scope,
                                              confirmed=confirmed, undo=False, request_id=request_id,
                                              identity=identity, before_write=before_write)

    def undo_effect_chain(self, revision, allows_track, allows_reorder, *, caller_scope, confirmed=False, request_id=None,
                          before_write=None):
        source = _undo_source(revision)
        if source is None:
            return {"status": "invalid-revision"}
        with self._state.lock:
            if self._client(caller_scope) is None or caller_scope is None:
                return {"status": "denied"}
            if request_id is not None:
                prior = self.read_effect_chain_receipt(request_id, allows_track, allows_reorder,
                                                       caller_scope=caller_scope, identity=source)
                if prior["status"] != "not-found":
                    return prior
            entry = self._effect_reorder_undo
            if entry is None or entry[0] is not caller_scope:
                return {"status": "no-undo"}
            _, request = entry
            if revision != self._state.revision or revision != request["projectRevision"]:
                return {"status": "stale"}
            return self._reorder_effect_chain(request, allows_track, allows_reorder, caller_scope,
                                              confirmed=confirmed, undo=True, request_id=request_id,
                                              identity=source, before_write=before_write)

    def _reorder_effect_chain(self, request, allows_track, allows_reorder, caller_scope, *,
                              confirmed, undo, request_id, identity, before_write):
        if self._replace_effect_layout is None or allows_reorder is None:
            return {"status": "unsupported"}
        track_id = request["trackId"]
        if caller_scope is None or self._client(caller_scope) is None or not allows_reorder(track_id):
            return {"status": "denied"}
        try:
            layout = deepcopy(self._capture_inventory_layout())
        except OSError:
            return {"status": "inventory-unavailable"}
        preview = self._preview_effect_chain(request, allows_track, caller_scope, layout=layout)
        if preview["status"] != "checked" or not confirmed:
            return preview
        if (blocked := self._mix_transaction_blocked()) is not None:
            return blocked

        def before_commit():
            if before_write is not None:
                before_write()
            grant = self._client(caller_scope)
            if (grant is None or not allows_track(track_id) or not allows_reorder(track_id)
                    or not all(grant[0](key) for key in request["before"]) or self._client(caller_scope) is not grant):
                raise EffectLayoutGuardRejected("denied")
            if self._state.revision != request["projectRevision"]:
                raise EffectLayoutGuardRejected("stale")

        result = apply_effect_chain_reorder(self._capture_inventory_layout, self._replace_effect_layout,
                                           layout, preview, before_commit)
        if result["status"] != "applied":
            return self._mix_failed(result)
        self._state.revision += 1
        self._effect_reorder_undo = None if undo else (caller_scope, {
            **request, "projectRevision": self._state.revision, "before": request["after"], "after": request["before"],
        })
        if request_id is not None:
            self._effect_reorder_receipts.setdefault(caller_scope, {})[request_id] = _EffectReorderReceipt(
                identity, track_id, frozenset(request["before"]), self._state.revision,
            )
        self.flush_project_sync()
        return self._with_sync_status({"status": "applied", "revision": self._state.revision})

    def preview_global_mix_batch(self, source, allows_track, *, caller_scope, allows_endpoint=None):
        request = parse_draft_tool_proposal_request(source)
        return self._preview_global_mix_request(request, allows_track, caller_scope=caller_scope, allows_endpoint=allows_endpoint)

    def _preview_global_mix_request(self, request, allows_track, *, caller_scope, allows_endpoint):
        with self._state.lock:
            captured = self.read_global_inventory(allows_track, caller_scope=caller_scope, allows_endpoint=allows_endpoint)
            if captured["status"] != "ok":
                return captured
            return preview_draft_global_mix_batch(captured["inventory"], request)

    @property
    def supports_global_mix_transactions(self):
        return self._global_mix_transactions and self.supports_global_inventory

    def _mix_backends(self, changes, *, expected_changes=None):
        backends = {row["instanceId"]: self._instances[row["instanceId"]][1]._backend
                    for row in (changes if expected_changes is None else expected_changes)}
        if any(not callable(getattr(backends[instance_id], method, None))
               for instance_id in {row["instanceId"] for row in changes}
               for method in ("capture_state", "restore_state", "compare_and_set")):
            return None
        return backends

    def _mix_write_guard(self, changes, allows_track, caller_scope, before_write):
        revision = self._state.revision

        def guard():
            if before_write is not None:
                before_write()
            if self._state.reopen_required or self._state.revision != revision:
                return False
            for change in changes:
                host, scope = self._route(change["instanceId"], caller_scope)
                grant = host._typed_scope(scope) if host else None
                parameter = change["parameterId"]
                if (not allows_track(change["trackId"]) or grant is None
                        or not grant[0]("read", parameter) or not grant[0]("write", parameter)):
                    return False
            return self._client(caller_scope) is not None

        return guard

    def _mix_transaction_blocked(self):
        if self._state.revision == MAX_SAFE_INTEGER:
            return {"status": "revision-exhausted"}
        return self._pending_edit()

    def _mix_failed(self, result):
        if result["status"] == "rollback-incomplete" or result.get("cause") == "save-unresolved":
            self._state.reopen_required = True
            self._invalidate_session()
        return result

    def _mix_commit(self, action):
        if self._commit_global_mix is not None:
            return partial(self._commit_global_mix, action, self._state.revision)
        return None

    def read_global_mix_batch_receipt(self, request_id, allows_track, *, caller_scope, request=None):
        if not self.supports_global_mix_transactions or allows_track is None:
            return {"status": "unsupported"}
        if not isinstance(request_id, str) or not request_id:
            return {"status": "invalid-request-id"}
        with self._state.lock:
            if caller_scope is None or self._client(caller_scope) is None:
                return {"status": "denied"}
            receipt = self._mix_batch_receipts.get(caller_scope, {}).get(request_id)
            if receipt is None:
                return {"status": "not-found"}
            captured = self.read_global_inventory(allows_track, caller_scope=caller_scope)
            if captured["status"] != "ok":
                return captured
            writable = {
                (track["trackId"], plugin["instanceId"], parameter["id"])
                for track in captured["inventory"]["tracks"] for plugin in track["plugins"] if plugin["catalog"]
                for parameter in plugin["catalog"]["parameters"]
                if parameter["access"]["read"] and parameter["access"]["write"]
            }
            if not receipt.targets <= writable:
                return {"status": "denied"}
            if request is not None and request != receipt.request:
                return {"status": "request-id-conflict"}
            return self._with_sync_status({"status": "applied", "revision": receipt.revision, "changed": receipt.changed})

    def _publish_mix_result(self, caller_scope, request_id, request, changes, changed_count):
        revision = self._state.revision
        if request_id is not None:
            targets = frozenset((row["trackId"], row["instanceId"], row["parameterId"]) for row in changes)
            self._mix_batch_receipts.setdefault(caller_scope, {})[request_id] = _MixBatchReceipt(
                request, targets, revision, changed_count,
            )
        self.flush_project_sync()
        return self._with_sync_status({"status": "applied", "revision": revision, "changed": changed_count})

    def apply_global_mix_batch(self, source, allows_track, *, caller_scope, allows_endpoint=None,
                               confirmed=False, before_write=None, request_id=None):
        if not self.supports_global_mix_transactions or allows_track is None:
            return {"status": "unsupported"}
        with self._state.lock:
            identity = ("apply", sha256(source).digest()) if request_id is not None else None
            if request_id is not None:
                prior = self.read_global_mix_batch_receipt(request_id, allows_track, caller_scope=caller_scope, request=identity)
                if prior["status"] != "not-found":
                    return prior
            request = parse_draft_tool_proposal_request(source)
            preview = self._preview_global_mix_request(request, allows_track, caller_scope=caller_scope,
                                                       allows_endpoint=allows_endpoint)
            if preview["status"] != "checked" or not confirmed:
                return preview
            if (blocked := self._mix_transaction_blocked()) is not None:
                return blocked
            expected_changes = request["input"]["changes"]
            changes = [change for change, row in zip(expected_changes, preview["targets"], strict=True)
                       if row["status"] == "checked"]
            backends = self._mix_backends(changes, expected_changes=expected_changes)
            if backends is None:
                return {"status": "unsupported"}
            guard = self._mix_write_guard(expected_changes, allows_track, caller_scope, before_write)
            result = apply_mix_batch(backends, changes, guard, expected_changes=expected_changes,
                                     commit=self._mix_commit("apply"))
            if not isinstance(result, MixBatchState):
                return self._mix_failed(result)
            self._state.revision += 1
            inverse = {**request, "input": {**request["input"], "projectRevision": self._state.revision, "changes": [
                {**row, "before": row["after"], "after": row["before"]} for row in changes
            ]}}
            self._mix_batch_undo = (caller_scope, self._state.revision, result, inverse)
            return self._publish_mix_result(caller_scope, request_id, identity, expected_changes, len(changes))

    def undo_global_mix_batch(self, expected_revision, allows_track, *, caller_scope, allows_endpoint=None,
                              confirmed=False, before_write=None, request_id=None):
        if not self.supports_global_mix_transactions or allows_track is None:
            return {"status": "unsupported"}
        with self._state.lock:
            if caller_scope is None or self._client(caller_scope) is None:
                return {"status": "denied"}
            identity = ("undo", expected_revision) if request_id is not None else None
            if request_id is not None:
                prior = self.read_global_mix_batch_receipt(request_id, allows_track, caller_scope=caller_scope, request=identity)
                if prior["status"] != "not-found":
                    return prior
            entry = self._mix_batch_undo
            if entry is None or entry[0] is not caller_scope:
                return {"status": "no-undo"}
            _, revision, state, inverse = entry
            if expected_revision != self._state.revision or revision != self._state.revision:
                return {"status": "stale"}
            preview = self._preview_global_mix_request(inverse, allows_track, caller_scope=caller_scope,
                                                       allows_endpoint=allows_endpoint)
            if preview["status"] != "checked" or not confirmed:
                return preview
            if (blocked := self._mix_transaction_blocked()) is not None:
                return blocked
            changes = inverse["input"]["changes"]
            backends = self._mix_backends(changes)
            if backends is None:
                return {"status": "unsupported"}
            guard = self._mix_write_guard(changes, allows_track, caller_scope, before_write)
            result = undo_mix_batch(backends, state, changes, guard, commit=self._mix_commit("undo"))
            if not isinstance(result, MixBatchState):
                return self._mix_failed(result)
            self._mix_batch_undo = None
            self._state.revision += 1
            return self._publish_mix_result(caller_scope, request_id, identity, changes, len(changes))

    def describe_timed_offer(self, instance_id, find_offer, *, caller_scope):
        with self._state.lock:
            host, scope = self._route(instance_id, caller_scope)
            if host is None or caller_scope is None:
                return None
            grant = host._typed_scope(scope)
            if grant is None:
                return None
            offer = find_offer(instance_id)
            if offer is None:
                return None
            description = offer.describe(self._project_id, instance_id, grant[0])
            if description is None or host._typed_scope(scope) is not grant:
                return None
            return description if offer.bind_discovery(caller_scope) else None

    def propose_timed_render(self, instance_id, source, find_offer, *, caller_scope,
                             confirmed_offer=None, before_render=None):
        """Return the decision and the exact offer that was evaluated."""
        with self._state.lock:
            host, scope = self._route(instance_id, caller_scope)
            if host is None or caller_scope is None or (grant := host._typed_scope(scope)) is None:
                return {"status": "denied"}, None
            offer = find_offer(instance_id)
            if offer is None or (confirmed_offer is not None and offer is not confirmed_offer):
                return {"status": "stale-block"}, None
            if not offer.has_pcm_format:
                return {"status": "unsupported"}, None
            if not offer.issued_for(caller_scope):
                return {"status": "denied"}, None
            audio_bytes = offer.pcm_byte_length
            if audio_bytes is not None and audio_bytes > AUDIO_RESULT_BYTES:
                return {"status": "response-too-large"}, None

            def authorized(fields):
                key = fields.get("parameterId")
                return (fields.get("projectId") == self._project_id and fields.get("instanceId") == instance_id
                        and isinstance(key, str) and grant[0]("read", key) is True
                        and grant[0]("automate", key) is True
                        and self._route(instance_id, caller_scope) == (host, scope)
                        and host._typed_scope(scope) is grant)

            confirm = (lambda: True) if confirmed_offer is not None else None
            return offer.submit(source, confirm=confirm, authorize=authorized, before_render=before_render,
                                is_current=lambda: find_offer(instance_id) is offer), offer

    def allows_timed_audio(self, instance_id, parameter_id, *, caller_scope):
        with self._state.lock:
            host, scope = self._route(instance_id, caller_scope)
            if host is None or caller_scope is None or (grant := host._typed_scope(scope)) is None:
                return False
            return grant[0]("read", parameter_id) and grant[0]("automate", parameter_id)

    def poll_catalog_changes(self, *, caller_scope):
        """Observe changes to this client's readable parameters on the host control path."""
        with self._state.lock:
            entry = self._client(caller_scope)
            if entry is None or caller_scope is None:
                return {"status": "closed"}
            visible, scopes, _, previous, _ = entry
            current = {}
            updated = []
            for instance_id, scope in scopes.items():
                if not visible(instance_id):
                    continue
                try:
                    catalog = self._instances[instance_id][1].typed_catalog(caller_scope=scope)
                except OSError:
                    return {"status": "unavailable" if self._client(caller_scope) is entry else "closed"}
                if catalog is None or not catalog["parameters"]:
                    continue
                current[instance_id] = catalog["parameters"]
                if current[instance_id] != previous.get(instance_id):
                    updated.append(catalog)
            if self._client(caller_scope) is not entry:
                return {"status": "closed"}
            removed = [instance_id for instance_id in previous if instance_id not in current]
            captured = deepcopy(current)
            previous.clear()
            previous.update(captured)
            return {"status": "active", "updated": updated, "removed": removed}

    def propose(self, instance_id, source, *, confirmed=False, request_id=None, caller_scope=None, before_write=None):
        with self._state.lock:
            host, scope = self._route(instance_id, caller_scope)
            if host is None:
                return {"status": "denied"}
            if self._commit_global_mix is not None:
                return {"status": "unsupported"}
            return self._dispatch(lambda: host.typed_proposal(
                source, confirmed, request_id=request_id, caller_scope=scope, before_apply=self._pending_edit,
                before_write=before_write,
            ))

    def read_receipt(self, instance_id, request_id, *, caller_scope, source=None):
        with self._state.lock:
            host, scope = self._route(instance_id, caller_scope)
            if host is None:
                return {"status": "denied"}
            return self._with_sync_status(host.typed_receipt(request_id, caller_scope=scope, source=source))

    def undo(self, instance_id, *, confirmed=False, caller_scope=None, expected_revision=None, before_write=None,
             request_id=None):
        with self._state.lock:
            host, scope = self._route(instance_id, caller_scope)
            if host is None:
                return {"status": "denied"}
            if self._commit_global_mix is not None:
                return {"status": "unsupported"}
            receipt_key = None
            if request_id is not None and confirmed is True:
                source = _undo_source(expected_revision)
                if source is None:
                    return {"status": "invalid-revision"}
                prior = host.typed_receipt(request_id, caller_scope=scope, source=source)
                if prior["status"] != "not-found":
                    return self._with_sync_status(prior)
                receipt_key = (request_id, source)
            if expected_revision is not None and expected_revision != self._state.revision:
                return {"status": "stale"}
            if confirmed is True and (blocked := self._pending_edit()) is not None:
                return blocked
            return self._dispatch(lambda: host.undo(confirmed, caller_scope=scope, before_write=before_write,
                                                    receipt_key=receipt_key))


class ReferenceParameterClient:
    """Bind a local caller to one host grant and a host-owned confirmation prompt."""

    def __init__(self, session, allows_instance, allows_parameter, confirm, *, active=None, find_timed_offer=None,
                 allows_inventory_track=None, allows_inventory_endpoint=None, allows_effect_reorder=None,
                 allows_effect_insert=None, allows_effect_remove=None):
        self._session = session
        self._confirm = confirm
        self._scope = session.open_client(allows_instance, allows_parameter, active=active)
        self._find_timed_offer = find_timed_offer
        self._allows_inventory_track = allows_inventory_track
        self._allows_inventory_endpoint = allows_inventory_endpoint
        self._allows_effect_reorder = allows_effect_reorder
        self._allows_effect_insert = allows_effect_insert
        self._allows_effect_remove = allows_effect_remove
        self._timed_audio = TimedAudioResult()

    @property
    def supports_timed_discovery(self):
        return self._find_timed_offer is not None

    def read_timed_offer(self, instance_id):
        if not self.supports_timed_discovery:
            return None
        return self._session.describe_timed_offer(instance_id, self._find_timed_offer, caller_scope=self._scope)

    def preview_timed_render(self, instance_id, source):
        if not self.supports_timed_discovery:
            return {"status": "unsupported"}
        result, _ = self._session.propose_timed_render(
            instance_id, source, self._find_timed_offer, caller_scope=self._scope,
        )
        return result

    def render_timed(self, instance_id, source, *, before_render=None):
        if not self.supports_timed_discovery:
            return {"status": "unsupported"}
        if not isinstance(source, (bytes, bytearray)):
            return {"status": "invalid-proposal"}
        source = bytes(source)
        preview, offer = self._session.propose_timed_render(
            instance_id, source, self._find_timed_offer, caller_scope=self._scope,
        )
        if preview["status"] != "checked":
            return preview
        if self._confirm("render-timed", instance_id, source) is not True:
            return {"status": "confirmation-declined"}
        result, _ = self._session.propose_timed_render(
            instance_id, source, self._find_timed_offer, caller_scope=self._scope,
            confirmed_offer=offer, before_render=before_render,
        )
        return result

    def close(self):
        self._session.close_client(self._scope)
        self._timed_audio.clear()

    def _allows_timed_audio(self, instance_id, parameter_id):
        return self._session.allows_timed_audio(instance_id, parameter_id, caller_scope=self._scope)

    def retain_timed_audio(self, instance_id, source, result):
        fields = parse_draft_tool_proposal_request(source)["input"]
        if not self._allows_timed_audio(instance_id, fields["parameterId"]):
            return {"status": "denied"}
        return self._timed_audio.capture(instance_id, fields["parameterId"], fields["blockId"], result)

    def read_timed_audio(self, instance_id, artifact_id, byte_offset, byte_length):
        return self._timed_audio.read(instance_id, artifact_id, byte_offset, byte_length, self._allows_timed_audio)

    def describe_timed_audio(self, instance_id, block_id):
        return self._timed_audio.describe(instance_id, block_id, self._allows_timed_audio)

    def list_instances(self):
        return self._session.list_instances(caller_scope=self._scope)

    def read_catalog(self, instance_id):
        return self._session.catalog(instance_id, caller_scope=self._scope)

    @property
    def supports_global_inventory(self):
        return self._allows_inventory_track is not None and self._session.supports_global_inventory

    @property
    def supports_effect_reorder(self):
        return (self.supports_global_inventory and self._allows_effect_reorder is not None
                and self._session.supports_effect_reorder)

    @property
    def supports_effect_insert_preview(self):
        return (self.supports_global_inventory and self._allows_effect_insert is not None
                and self._session.supports_effect_insert_preview)

    @property
    def supports_effect_insert_transactions(self):
        return self.supports_effect_insert_preview and self._session.supports_effect_insert_transactions

    def read_effect_insert_receipt(self, request_id):
        return self._session.read_effect_insert_receipt(
            request_id, self._allows_inventory_track, self._allows_effect_insert, caller_scope=self._scope,
        )

    def list_effect_insert_candidates(self, track_id, revision):
        return self._session.list_effect_insert_candidates(track_id, revision, self._allows_inventory_track,
                                                            self._allows_effect_insert, caller_scope=self._scope)

    def preview_effect_insertion(self, source):
        return self._session.preview_effect_insertion(source, self._allows_inventory_track, self._allows_effect_insert,
                                                      caller_scope=self._scope)

    @property
    def supports_effect_removal_preview(self):
        return (self._allows_effect_remove is not None and self.supports_global_inventory
                and self._session.supports_effect_removal_preview)

    def preview_effect_removal(self, source):
        return self._session.preview_effect_removal(source, self._allows_inventory_track, self._allows_effect_remove,
                                                    caller_scope=self._scope)

    @property
    def supports_effect_removal_transactions(self):
        return self.supports_effect_removal_preview and self._session.supports_effect_removal_transactions

    def read_effect_removal_receipt(self, request_id):
        return self._session.read_effect_removal_receipt(
            request_id, self._allows_inventory_track, self._allows_effect_remove, caller_scope=self._scope,
        )

    def apply_effect_removal(self, source, *, request_id=None, before_write=None):
        args = (source, self._allows_inventory_track, self._allows_effect_remove)
        options = {"caller_scope": self._scope, "request_id": request_id}
        preview = self._session.apply_effect_removal(*args, **options)
        if preview["status"] != "checked":
            return preview
        if self._confirm("remove-effect", preview["trackId"], preview) is not True:
            return {"status": "confirmation-declined"}
        return self._session.apply_effect_removal(*args, **options, confirmed=True, before_write=before_write)

    def undo_effect_removal(self, revision, *, request_id=None, before_write=None):
        args = (revision, self._allows_inventory_track, self._allows_effect_remove)
        options = {"caller_scope": self._scope, "request_id": request_id}
        preview = self._session.undo_effect_removal(*args, **options)
        if preview["status"] != "checked":
            return preview
        if self._confirm("undo-effect-remove", preview["trackId"], preview) is not True:
            return {"status": "confirmation-declined"}
        return self._session.undo_effect_removal(*args, **options, confirmed=True, before_write=before_write)

    def apply_effect_insertion(self, source, *, before_write=None, request_id=None):
        args = (source, self._allows_inventory_track, self._allows_effect_insert)
        options = {"caller_scope": self._scope, "request_id": request_id}
        preview = self._session.apply_effect_insertion(*args, **options)
        if preview["status"] != "checked":
            return preview
        if self._confirm("insert-effect", preview["trackId"], preview) is not True:
            return {"status": "confirmation-declined"}
        return self._session.apply_effect_insertion(*args, **options, confirmed=True, before_write=before_write)

    def undo_effect_insertion(self, revision, *, before_write=None, request_id=None):
        args = (revision, self._allows_inventory_track, self._allows_effect_insert)
        options = {"caller_scope": self._scope, "request_id": request_id}
        preview = self._session.undo_effect_insertion(*args, **options)
        if preview["status"] != "checked":
            return preview
        if self._confirm("undo-effect-insert", preview["trackId"], preview) is not True:
            return {"status": "confirmation-declined"}
        return self._session.undo_effect_insertion(*args, **options, confirmed=True, before_write=before_write)

    @property
    def supports_global_mix_transactions(self):
        return self.supports_global_inventory and self._session.supports_global_mix_transactions

    def read_global_inventory(self):
        return self._session.read_global_inventory(self._allows_inventory_track, caller_scope=self._scope,
                                                   allows_endpoint=self._allows_inventory_endpoint)

    def read_effect_chain(self, track_id, revision):
        return self._session.read_effect_chain(track_id, revision, self._allows_inventory_track, caller_scope=self._scope,
                                               allows_reorder=self._allows_effect_reorder,
                                               allows_insert=self._allows_effect_insert)

    def preview_effect_chain(self, source):
        return self._session.preview_effect_chain(source, self._allows_inventory_track, caller_scope=self._scope)

    def read_effect_chain_receipt(self, request_id):
        return self._session.read_effect_chain_receipt(
            request_id, self._allows_inventory_track, self._allows_effect_reorder, caller_scope=self._scope,
        )

    def apply_effect_chain(self, source, *, request_id=None, before_write=None):
        args = (source, self._allows_inventory_track, self._allows_effect_reorder)
        options = {"caller_scope": self._scope, "request_id": request_id}
        before = self._session.apply_effect_chain(*args, **options)
        if before["status"] != "checked":
            return before
        if self._confirm("reorder-effect-chain", before["trackId"], before) is not True:
            return {"status": "confirmation-declined"}
        return self._session.apply_effect_chain(*args, **options, confirmed=True, before_write=before_write)

    def undo_effect_chain(self, revision, *, request_id=None, before_write=None):
        args = (revision, self._allows_inventory_track, self._allows_effect_reorder)
        options = {"caller_scope": self._scope, "request_id": request_id}
        before = self._session.undo_effect_chain(*args, **options)
        if before["status"] != "checked":
            return before
        if self._confirm("undo-effect-chain", before["trackId"], before) is not True:
            return {"status": "confirmation-declined"}
        return self._session.undo_effect_chain(*args, **options, confirmed=True, before_write=before_write)

    def preview_global_mix_batch(self, source):
        return self._session.preview_global_mix_batch(source, self._allows_inventory_track, caller_scope=self._scope,
                                                       allows_endpoint=self._allows_inventory_endpoint)

    def read_global_mix_batch_receipt(self, request_id):
        return self._session.read_global_mix_batch_receipt(request_id, self._allows_inventory_track, caller_scope=self._scope)

    def apply_global_mix_batch(self, source, *, before_write=None, request_id=None):
        if not self.supports_global_mix_transactions:
            return {"status": "unsupported"}
        if not isinstance(source, (bytes, bytearray)):
            return {"status": "invalid-proposal"}
        source = bytes(source)
        if request_id is not None:
            prior = self._session.read_global_mix_batch_receipt(
                request_id, self._allows_inventory_track, caller_scope=self._scope, request=("apply", sha256(source).digest()),
            )
            if prior["status"] != "not-found":
                return prior
        preview = self.preview_global_mix_batch(source)
        if preview["status"] != "checked":
            return preview
        if self._confirm("apply-global-mix-batch", "global-mix", source) is not True:
            return {"status": "confirmation-declined"}
        return self._session.apply_global_mix_batch(
            source, self._allows_inventory_track, caller_scope=self._scope,
            allows_endpoint=self._allows_inventory_endpoint, confirmed=True, before_write=before_write, request_id=request_id,
        )

    def undo_global_mix_batch(self, project_revision, *, before_write=None, request_id=None):
        if type(project_revision) is not int or not _revision(project_revision):
            return {"status": "invalid-revision"}
        options = {"caller_scope": self._scope, "allows_endpoint": self._allows_inventory_endpoint, "request_id": request_id}
        preview = self._session.undo_global_mix_batch(project_revision, self._allows_inventory_track, **options)
        if preview["status"] != "checked":
            return preview
        if self._confirm("undo-global-mix-batch", "global-mix", preview) is not True:
            return {"status": "confirmation-declined"}
        return self._session.undo_global_mix_batch(project_revision, self._allows_inventory_track,
                                                    confirmed=True, before_write=before_write, **options)

    def preview_change(self, instance_id, source):
        return self._session.propose(instance_id, source, caller_scope=self._scope)

    def read_change_receipt(self, instance_id, request_id):
        return self._session.read_receipt(instance_id, request_id, caller_scope=self._scope)

    def apply_change(self, instance_id, source, *, request_id=None, before_write=None):
        if not isinstance(source, (bytes, bytearray)):
            return {"status": "invalid-proposal"}
        source = bytes(source)
        if request_id is not None:
            prior = self._session.read_receipt(instance_id, request_id, caller_scope=self._scope, source=source)
            if prior["status"] != "not-found":
                return prior
        preview = self.preview_change(instance_id, source)
        if preview["status"] != "checked":
            return preview
        if self._confirm("apply", instance_id, source) is not True:
            return {"status": "confirmation-declined"}
        return self._session.propose(instance_id, source, confirmed=True, request_id=request_id,
                                     caller_scope=self._scope, before_write=before_write)

    def undo_change(self, instance_id, *, request_id=None, expected_revision=None, before_write=None):
        if request_id is not None:
            source = _undo_source(expected_revision)
            if source is None:
                return {"status": "invalid-revision"}
            prior = self._session.read_receipt(instance_id, request_id, caller_scope=self._scope, source=source)
            if prior["status"] != "not-found":
                return prior
        catalog = self.read_catalog(instance_id)
        if catalog is None:
            return {"status": "denied"}
        revision = catalog["projectRevision"]
        if expected_revision is not None and expected_revision != revision:
            return {"status": "stale"}
        preview = self._session.undo(instance_id, caller_scope=self._scope, expected_revision=revision)
        if preview["status"] != "checked":
            return preview
        if self._confirm("undo", instance_id, preview) is not True:
            return {"status": "confirmation-declined"}
        return self._session.undo(instance_id, confirmed=True, caller_scope=self._scope, expected_revision=revision,
                                  before_write=before_write, request_id=request_id)
