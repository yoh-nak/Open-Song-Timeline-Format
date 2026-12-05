"""Bind one reference parameter client to an OSTF Tools Project Sync attachment."""

from ostf_sdk import SdkError


class ParameterAttachment:
    """An attachment created by the trusted host dispatcher."""

    def __init__(self, sync, parameters, view_scope, allows):
        self._snapshot = sync.subscribe(view_scope)
        self._sync = sync
        self._parameters = parameters
        self._scope = parameters.open_typed_scope(allows, active=self._active)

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

    def catalog(self):
        return self._parameters.typed_catalog(caller_scope=self._scope)

    def proposal(self, source, confirmed=False, *, request_id=None):
        return self._parameters.typed_proposal(source, confirmed, request_id=request_id, caller_scope=self._scope)

    def disconnect(self):
        self._parameters.revoke_typed_scope(self._scope)
        self._sync.unsubscribe(self.snapshot.subscription_id)
