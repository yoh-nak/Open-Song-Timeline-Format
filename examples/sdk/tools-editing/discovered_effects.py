# SPDX-License-Identifier: MIT
"""Resolve saved effect identities against host-authorized worker factories only."""
from contextlib import ExitStack, contextmanager
from uuid import uuid4

from native_plugin_state_package import read_bound_states
from native_state_checkpoint import PROJECT, require
from saved_parameter_backend import _matches_checkpoint, open_saved_plugin_session


class EffectInventory:
    """One control-thread scan. A factory must open a separate worker per call."""

    def __init__(self, factories):
        self._matches = {}
        self.failures = {}
        for label, factory in factories.items():
            try:
                with factory() as worker:
                    identity = worker.format, worker.plugin_id
                    if not all(isinstance(x, str) and x.strip() for x in identity):
                        raise ValueError("invalid product identity")
            except (OSError, RuntimeError, ValueError, TimeoutError) as error:
                self.failures[label] = type(error).__name__
                continue
            self._matches.setdefault(identity, []).append(factory)

    def _resolve(self, identity, stack):
        matches = self._matches.get(identity, ())
        if not matches:
            return None, "not-found"
        if len(matches) != 1:
            return None, "ambiguous"
        with ExitStack() as staged:
            try:
                worker = staged.enter_context(matches[0]())
            except (OSError, RuntimeError, ValueError, TimeoutError):
                return None, "load-failed"
            if (worker.format, worker.plugin_id) != identity:
                return None, "identity-changed"
            stack.enter_context(staged.pop_all())
            return worker, "loaded"


class DiscoveredSession:
    def __init__(self, stack, session, sync, workers, unresolved):
        self._stack = stack
        self.session = session
        self.sync = sync
        self.workers = workers
        self.unresolved = unresolved

    def recover(self, instance_id, inventory, *, expected_revision):
        """Recover one missing slot, retaining ownership of its worker until context exit."""
        report = next((row for row in self.session.unavailable_effects if row.instance_id == instance_id), None)
        require(report is not None, "not an unavailable effect")
        with ExitStack() as staged:
            worker, status = inventory._resolve((report.format, report.plugin_id), staged)
            if worker is None:
                self.unresolved[instance_id] = status
                return status
            session, sync = self.session.replace_saved_instance(
                instance_id, None, worker, expected_revision=expected_revision)
            self._stack.enter_context(staged.pop_all())
            self.session, self.sync = session, sync
            self.workers[instance_id] = worker
            del self.unresolved[instance_id]
            return "recovered"


@contextmanager
def open_discovered_session(store, bindings, inventory, capture_views, allows_instance, allows_parameter):
    """Keep missing and ambiguous slots offline. Never use a module path from the archive."""
    checkpoint = store.read(PROJECT)
    require(checkpoint is not None, "missing saved project")
    bindings = dict(bindings)
    states = read_bound_states(checkpoint.bytes.copy_bytes(), bindings)
    with ExitStack() as stack:
        workers, unresolved = {}, {}
        for key, state in states.items():
            worker, status = inventory._resolve((state.format, state.plugin_id), stack)
            workers[key] = worker
            if worker is None:
                unresolved[key] = status
        require(_matches_checkpoint(store.read(PROJECT), checkpoint), "checkpoint changed during discovery")
        session, sync = open_saved_plugin_session("discovered-" + uuid4().hex, workers, store, capture_views,
                                                   allows_instance, allows_parameter, bindings=bindings)
        host = DiscoveredSession(stack, session, sync, workers, unresolved)
        try:
            require(_matches_checkpoint(store.read(PROJECT), checkpoint), "checkpoint changed during open")
            yield host
        finally:
            with host.session._state.lock:
                host.session._invalidate_session()
                host.sync.close()
