"""Bind reference parameter clients to OSTF Tools Project Sync subscriptions."""

from ostf_sdk import SdkError


class _SyncAttachment:
    def __init__(self, sync, view_scope, open_scope, close_scope):
        self._sync = sync
        self._snapshot = sync.subscribe(view_scope)
        self._close_scope = close_scope
        try:
            self._scope = open_scope(self._active)
        except Exception:
            sync.unsubscribe(self.snapshot.subscription_id)
            raise

    @property
    def snapshot(self):
        return self._snapshot

    def _active(self):
        try:
            self._sync.notice(self.snapshot.subscription_id, self.snapshot.project_revision)
        except SdkError as error:
            if error.diagnostic.code == "SDK.STALE_ARTIFACT":
                return False
            raise
        return True

    def disconnect(self):
        self._close_scope(self._scope)
        self._sync.unsubscribe(self.snapshot.subscription_id)


class ParameterAttachment(_SyncAttachment):
    """A single-instance attachment created by the trusted host dispatcher."""

    def __init__(self, sync, parameters, view_scope, allows):
        super().__init__(sync, view_scope, lambda active: parameters.open_typed_scope(allows, active=active),
                         parameters.revoke_typed_scope)
        self._parameters = parameters

    def catalog(self):
        return self._parameters.typed_catalog(caller_scope=self._scope)

    def proposal(self, source, confirmed=False, *, request_id=None):
        return self._parameters.typed_proposal(source, confirmed, request_id=request_id, caller_scope=self._scope)


class PluginSessionAttachment(_SyncAttachment):
    """Tie multi-instance discovery and edit access to one authorized subscription."""

    def __init__(self, sync, session, view_scope, allows_instance, allows_parameter):
        super().__init__(sync, view_scope,
                         lambda active: session.open_client(allows_instance, allows_parameter, active=active),
                         session.close_client)
        self._session = session

    def list_instances(self):
        return self._session.list_instances(caller_scope=self._scope)

    def catalog(self, instance_id):
        return self._session.catalog(instance_id, caller_scope=self._scope)

    def poll_catalog_changes(self):
        return self._session.poll_catalog_changes(caller_scope=self._scope)

    def propose(self, instance_id, source, *, confirmed=False, request_id=None):
        return self._session.propose(instance_id, source, confirmed=confirmed, request_id=request_id,
                                     caller_scope=self._scope)

    def undo(self, instance_id, *, confirmed=False):
        return self._session.undo(instance_id, confirmed=confirmed, caller_scope=self._scope)
