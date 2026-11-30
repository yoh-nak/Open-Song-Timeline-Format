<a id="ostf試作版の候補採用サンプル"></a>
# Adoptar una propuesta en el formato de borrador

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/draft-adoption.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/draft-adoption.md) [![Español](../../../../images/nav/lang-es.svg)](draft-adoption.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/draft-adoption.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/draft-adoption.md)



Construir SDK y luego ejecutar en la ruta de repositorios. El ejemplo de Node.js genera pares de OSTFP, contextos, requerimientos, documentos de resultados y bases de datos SQLite que se proban en un nuevo directorio.

```text
node examples/sdk/draft-adoption.mjs draft-adoption-output
python examples/sdk/draft_adoption_replay.py draft-adoption-output
```

El ejemplo de Node.js adopta un candidato que cambia de 60 a 62 la altura de una nota del Score. Comprueba los documentos de contexto, solicitud y resultado, y guarda juntos el ZIP candidato y el registro de adopción en SQLite. En la segunda llamada de adopción, `replayed: true` Confirmé el.

Python abre el mismo DB y reenvia el mismo ID de empleo utilizando el archivo original que se ha exportado. El registro de contratación se reutilizará y el ZIP completo dentro del DB. `candidate.ostfp` Asegúrese de estar de acuerdo.`request.json`、`outcome.json`Si cambia el vacío en JSON en el contexto, el identificador de bit completo cambia.

Este ejemplo se hace con el uso de un editor ZIP dentro del repositorio para crear un paquete de prueba. Para la contratación, se utilizan las API públicas de SDK. La modificación de la nota del ejemplo es una entrada escrita manualmente.
