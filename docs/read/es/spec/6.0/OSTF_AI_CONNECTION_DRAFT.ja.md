# Borrador de conexión y desconexión de IA en OSTF

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

Los DAW compatibles con OSTF, OSTF Tools, los plugins en otros DAW y las aplicaciones externas comparten el ciclo de conexión. El gestor comprueba el proveedor, la autorización y las capacidades antes de enviar datos musicales delimitados. Si el proveedor lo permite, el inicio de sesión o una conexión administrada evitan introducir una clave manualmente. El DAW o el gestor de sesión externo decide si incorpora una propuesta y guarda la canción.

<a id="ai-connection-diagram"></a>

![Conectar DAW y plugins a un proveedor de IA](../../../../images/ai-connection/es.svg)

La desconexión detiene nuevos envíos y descarta respuestas tardías. Un trabajo puede seguir activo. La cancelación requiere confirmación del proveedor. Al volver a conectar se comprueba el mismo trabajo autorizado.

[Borrador completo en japonés](../../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

Los SDK de TypeScript/JavaScript y Python incluyen un gestor dentro de un proceso, verificado con un proveedor simulado. [API y funciones disponibles](../../../../../sdk/API_REFERENCE.md#manage-a-shared-ai-connection)

Ambos SDK prueban mensajes de Generation Exchange 1.1 con un proveedor local, incluida la correlación de respuestas y la confirmación de la cancelación tras reconectar. [Diagrama y ejemplos](../../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

Si se pierde la respuesta de aceptación, los adaptadores pueden recuperar el mismo trabajo mediante una consulta de solo lectura que coteja el solicitante y los bytes exactos de Submit.

Tras reiniciar el cliente, ambos SDK pueden recuperar el mismo trabajo con un intento registrado antes del envío, los bytes originales aprobados y una autorización nueva. [Ejemplo de reinicio](../../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

El proveedor identifica al solicitante a partir de la autorización autenticada y comprueba su vigencia antes de leer el registro guardado y antes de devolver la confirmación. El ejemplo JavaScript con HTTP local verifica la revocación durante la consulta. [Diagrama de recuperación autenticada](../../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

Si se pierde la respuesta a la solicitud de cancelación, vuelve a conectarte y consulta el mismo trabajo. El indicador `cancellationRequested` señala que el proveedor registró la solicitud. El estado `cancelled` confirma la cancelación. Ambos SDK exponen esos valores en el estado recuperado. [Diagrama y ejemplos](../../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)
