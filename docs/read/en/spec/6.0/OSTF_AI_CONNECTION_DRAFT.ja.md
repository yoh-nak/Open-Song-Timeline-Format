# OSTF AI connection and disconnection draft

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

OSTF-aware DAWs, OSTF Tools, OSTF-aware plug-ins in other DAWs, and external apps can share the same lifecycle. The connection manager checks provider, authorization, and capabilities before submitting scoped music data. Sign-in or a managed connection can avoid manual key entry when supported by the provider. A DAW or external session manager retains authority to adopt candidates and save the song.

<a id="ai-connection-diagram"></a>

![One AI connection contract for DAWs and plug-ins](../../../../images/ai-connection/en.svg)

Disconnect stops new requests and invalidates late replies. A job may still be running. Cancellation requires provider confirmation, and reconnection checks the same authorized job before sending again.

[Full Japanese draft](../../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

The TypeScript/JavaScript and Python SDKs provide an in-process manager verified with a mock provider. [API and supported behavior](../../../../../sdk/API_REFERENCE.md#manage-a-shared-ai-connection)

Both SDKs also exercise Generation Exchange 1.1 messages through a local reference provider, including reply correlation and confirmed cancellation after reconnecting. [Wire diagram and examples](../../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

When an accepted Submit reply is lost, the adapters can recover the same job through a read-only lookup bound to the requester and exact Submit bytes.

After a client restart, both SDKs can recover the same job using an attempt recorded before submission, the original approved bytes and a fresh grant. [Restart example](../../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

The provider derives the requester from the authenticated grant and checks that the grant is active before reading its checkpoint and before returning the receipt. The JavaScript loopback HTTP example verifies revocation during lookup. [Authenticated recovery diagram](../../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

If the cancellation reply is lost, reconnect and check the same job. The flag `cancellationRequested` reports a recorded cancellation request. The job state `cancelled` confirms cancellation. Both SDKs expose these values on the recovered snapshot. [Diagram and examples](../../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)
