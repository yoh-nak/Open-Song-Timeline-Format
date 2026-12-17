"""State-based transactions for reference backends that explicitly support batch edits."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MixBatchState:
    before: dict[str, bytes]
    after: dict[str, bytes]


class _BatchFailure(Exception):
    def __init__(self, cause, instance_id=None):
        super().__init__(cause)
        self.cause = cause
        self.instance_id = instance_id


class MixBatchSaveFailure(_BatchFailure):
    """The host rejected the save or could not verify its durable outcome."""


def _capture(backends, instances):
    states = {}
    for instance_id in instances:
        state = backends[instance_id].capture_state()
        if not isinstance(state, bytes):
            raise _BatchFailure("device-state-unavailable", instance_id)
        states[instance_id] = state
    return states


def _restore(backend, state):
    return backend.restore_state(state) is True and backend.capture_state() == state


def _rollback(backends, original, attempted):
    failed = []
    for instance_id in reversed(attempted):
        try:
            restored = _restore(backends[instance_id], original[instance_id])
        except (OSError, RuntimeError, ValueError):
            restored = False
        if not restored:
            failed.append(instance_id)
    # A later restore may invalidate a device that already passed its immediate check.
    # Check the entire captured set without overwriting unattempted devices.
    for instance_id, expected in original.items():
        if instance_id in failed:
            continue
        try:
            state = backends[instance_id].capture_state()
            matches = isinstance(state, bytes) and state == expected
        except (OSError, RuntimeError, ValueError):
            matches = False
        if not matches:
            failed.append(instance_id)
    return failed


def _transact(backends, original, steps, guard, verify, commit):
    attempted = {}
    instance_id = None
    try:
        for instance_id, step in steps:
            if not guard():
                raise _BatchFailure("denied", instance_id)
            attempted.pop(instance_id, None)
            attempted[instance_id] = None
            if not step():
                raise _BatchFailure("device-write-failed", instance_id)
        result = verify()
        if not guard():
            raise _BatchFailure("denied")
        if commit is not None:
            commit(result, guard)
        return result
    except BaseException as error:
        unrecovered = _rollback(backends, original, attempted) if attempted else []
        if unrecovered:
            return {"status": "rollback-incomplete", "unrestoredInstances": unrecovered}
        if isinstance(error, _BatchFailure):
            result = {"status": "rolled-back", "cause": error.cause} if attempted else {"status": error.cause}
            if error.instance_id is not None:
                result["instanceId"] = error.instance_id
            return result
        if isinstance(error, (OSError, RuntimeError, ValueError)):
            result = {"status": "rolled-back", "cause": "device-error"} if attempted else {"status": "device-error"}
            return {**result, "instanceId": instance_id} if instance_id is not None else result
        raise


def _write(backend, change):
    result = backend.compare_and_set(change["catalogRevision"], change["parameterId"], change["before"], change["after"])
    return isinstance(result, dict) and result.get("status") == "applied" and _same_value(result.get("value"), change["after"])


def _same_value(actual, expected):
    return (type(actual) is bool) == (type(expected) is bool) and actual == expected


def _verify_values(backends, changes):
    for change in changes:
        instance_id = change["instanceId"]
        snapshot = backends[instance_id].snapshot()
        parameter = next((row for row in snapshot["parameters"] if row["id"] == change["parameterId"]), None)
        if (snapshot["catalogRevision"] != change["catalogRevision"] or parameter is None
                or not _same_value(parameter["value"], change["after"])):
            raise _BatchFailure("readback-mismatch", instance_id)


def apply_mix_batch(backends, changes, guard, *, expected_changes, commit=None):
    instances = dict.fromkeys(change["instanceId"] for change in changes)
    try:
        before = _capture(backends, instances)
    except (_BatchFailure, OSError, RuntimeError, ValueError):
        return {"status": "device-state-unavailable"}
    steps = [(change["instanceId"], lambda change=change: _write(backends[change["instanceId"]], change))
             for change in changes]

    def verify():
        _verify_values(backends, expected_changes)
        return MixBatchState(before=before, after=_capture(backends, instances))

    return _transact(backends, before, steps, guard, verify, commit)


def undo_mix_batch(backends, state, inverse_changes, guard, *, commit=None):
    try:
        current = _capture(backends, state.after)
    except (_BatchFailure, OSError, RuntimeError, ValueError):
        return {"status": "device-state-unavailable"}
    if current != state.after:
        return {"status": "stale"}
    steps = [(key, lambda key=key: _restore(backends[key], state.before[key])) for key in reversed(state.before)]

    def verify():
        _verify_values(backends, inverse_changes)
        if _capture(backends, state.before) != state.before:
            raise _BatchFailure("readback-mismatch")
        return MixBatchState(before=current, after=state.before)

    return _transact(backends, current, steps, guard, verify, commit)


def restore_mix_checkpoint(backends, target, is_current):
    """Restore and verify the device set before accepting a saved checkpoint."""
    try:
        original = _capture(backends, target)
    except (_BatchFailure, OSError, RuntimeError, ValueError):
        return {"status": "device-state-unavailable"}
    steps = [(key, lambda key=key: _restore(backends[key], target[key]))
             for key in target if original[key] != target[key]]

    def verify():
        if _capture(backends, target) != target:
            raise _BatchFailure("readback-mismatch")
        if not is_current():
            raise _BatchFailure("stale")
        return {"status": "reconciled"}

    return _transact(backends, original, steps, lambda: True, verify, None)
