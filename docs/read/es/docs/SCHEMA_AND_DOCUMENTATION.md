<a id="schema-and-documentation-development-contract"></a>
# Mantenimiento de esquemas y documentación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SCHEMA_AND_DOCUMENTATION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SCHEMA_AND_DOCUMENTATION.md) [![Español](../../../images/nav/lang-es.svg)](SCHEMA_AND_DOCUMENTATION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SCHEMA_AND_DOCUMENTATION.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../SCHEMA_AND_DOCUMENTATION.md)



<a id="preserve-the-exact-baseline"></a>
## Preserva la base exacta

El archivo 5.4 contiene 44 esquemas, 19 de los cuales forman el conjunto de referencia actual. `baseline.lock.json` Pine los archivos reales. Sus identificadores y combinaciones declaradas permanecen la autoridad para la ejecución de 5.4. Decisión D6-101 adopta los identificadores para la edición 6.0.

<a id="sdk-api-declarations"></a>
## Declaraciones de API SDK

El [El índice de API](../sdk/PUBLIC_API_INDEX.md) Enlaces a cada exportación de TypeScript de raíz, la subpárea SQLite y cada Python `__all__` Entrada a su declaración. Para actualizar, corriendo `node tools/check_public_api_index.mjs PATH_TO_TYPESCRIPT_JS PYTHON --write` con el compilador TypeScript del repositorio. Ejecutar el mando sin `--write` Comparar el índice publicado con la fuente. [Semánticos de operación y ejemplos](../sdk/API_REFERENCE.md)

<a id="offline-field-reference"></a>
## Referencia de campo offline

Para la edición completa de la fuente, Run `python tools/package_source.py --edition` En el Git Checkout. El ZIP contiene la especificación, fuentes de SDK, guías de API, ejemplos, pruebas, notificaciones de licencia y archivo de 5.4 pinced de un comité. abierto `FILE_INDEX.md` en el directorio extraído. correr `python tools/bootstrap_baseline.py` Aquí puedes leer los enlaces a los manuales y ejemplos originales 5.4.

Desde la raíz del repositorio, ejecuta los siguientes comandos con Python 3.11+ y Node.js 22+. Utilice un nuevo directorio de salida.

```sh
python tools/bootstrap_baseline.py
node tools/build_native_draft_schemas.mjs ostf-edition --candidate-public-layout
```

Abrir `ostf-edition/reference/index.html` en un navegador. Seleccione un esquema, luego busque un nombre de campo o un Pointer JSON. Por ejemplo, abrir el Manifiesto OSTFP y encontrar `/$defs/score/properties/version` Para ver la versión Score restring. Siguiente A `$ref` Enlace para leer la definición referida offline. Los objetos parentescos listan sus campos necesarios. Las ramas condicionales tienen sus propias entradas. El catálogo identifica cada página por longitud de byte y SHA-256. La edición incluye el archivo de lanzamiento 5.4 para familias heredadas en su formato original.

Si se usa en japonés, se abre el mismo índice. Seleccione el esquema del objeto, la limitación del objeto, los padres `required`Por favor, vea las condiciones de referencia. El reloj, la unidad y los propietarios de la referencia y el significado de la transición.[Normas del texto](../spec/6.0/SPECIFICATION.md)Puedes comprobarlo.

La especificación de los maestros adoptados es `reference/ostf-5.4.0/docs/SPECIFICATION.md`Su manual completo contiene órganos normativos adoptados anteriormente. El manual japonés es una guía de implementación. Los ejemplos ilustran un contrato; no pueden exceder su horario normativo, propiedad, alcance o reglas estatales.

<a id="when-selecting-a-60-change"></a>
## Cuando selecciona un cambio de 6.0

Recordar la regla exacta 5.4, la entrada motivadora y la diferencia prevista en `spec/6.0/DECISIONS.md`. Identificar si el cambio es una clarificación, extensión opcional, corrección de errores o cambio de representación incompatible. Asignar versiones familiares nativas sólo después de que esta distinción sea clara. No publiques URLs de esquema supuestos como un registro de trabajo.

Para un cambio adoptado, actualizar la regla normativa, las restricciones estructurales pertinentes, la semántica transdocumental, el comportamiento SDK, la descripción de la conversión / pérdida, la demanda de capacidad y el ejemplo juntos. Mantener los algoritmos o las pruebas necesarias para realizar audio distinto de las representaciones que simplemente las describen.

<a id="offline-resolution"></a>
## Resolución Offline

El esquema de implementación que se carga a través de un registro de versión-a-locacional explícito. El esquema `$id` y `$ref` Las líneas son identidades; no son autorización para capturar un recurso de red. Preserva la base de URI y semánticas de resolución de fragmentos y evita reemplazar las referencias desconocidas con un esquema vacío de aceptación. Sólo resolver las entradas pinadas disponibles o devolver un diagnóstico explícito.

Las claves JSON duplicadas, los valores infinitos, los límites numéricos, el timing racional y la identidad de los valores bytes-versus requieren un manejo explícito de SDK. La validación del esquema JSON cubre las limitaciones estructurales; el cierre de los paquetes, los objetivos de referencia, los relojes, los cambios protegidos y la frescura requieren controles semánticos. Un validador completo no debe implicar el éxito para los controles semánticos no implementados.

<a id="generating-references"></a>
## Generar referencias

La base proporciona `tools/build_reference.py` y `tools/build_manual.py`. Ellos están dirigidos a los archivos de ese lanzamiento y el mapa de la sección. Lea antes de adaptar su lógica. Ejecutar un viejo generador en un nuevo directorio no es una migración de referencia 6.0; no escriba sobre el árbol de referencia fijo o cambia el texto histórico para corresponder a la implementación actual.

Un nuevo generador debe tomar un registro de la familia actual y un mapa de documentos explícito, producir anchores estables, vincular cada definición pública/campo/constrato a una fuente, y mantener el texto de fuente normativo separado de los resumos generados. El archivo generado cuenta la cobertura de las declaraciones, no la corrección o la capacidad de tiempo de trabajo. Mark generó la producción con sus identidades de entrada y se regenera de esas entradas.

<a id="documentation-layers"></a>
## Documentación de la capa

| Capa | Responsabilidad |
|---|---|
| Especificaciones normativas | Significado exacto observable, relojes, propiedad, fracaso y compatibilidad |
| Referencias estructurales | Definiciones completas, campos, restricciones y referencias para las versiones de esquema seleccionadas |
| Título: SDK API | APIs públicos actuales implementados, entrada/output/errores y alcance de versión |
| Manual japonés / inglés | Tareas, caminos de integración, ejemplos, limitaciones y explicaciones de la migración |
| Ejemplos | Fiestas de entrada y salida autorizadas y resultados de ejecución efectivos identificados por separado |
| Proyecto / Estatuto | Lo que se llevó a cabo, el entorno exacto, los resultados y el alcance no probado |

La primera referencia de API útil debe documentar la superficie real de un pequeño SDK. No genera páginas que sugieren que se implementan todas las operaciones de SDK conceptual 17. Añade la documentación de API detallada con cada implementación real.

<a id="source-licensing"></a>
## Fuente de licencia

La base fija local permanece bajo sus licencias incluidas. Enlace a los estándares externos y la documentación de la cadena de herramientas oficial; no copiar manuales externos enteros en este repositorio. Nueva especificación prosa y nuevo código sigue `LICENSE-POLICY.md`.

<a id="comprehensive-inherited-materials"></a>
## Materiales hereditarios completos

Después de la preparación de la base local, la liberación pendiente proporciona el [Parámetros de referencia completos](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PARAMETER_REFERENCE.md)Y el [Manual integrado completo](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.md)Y el [Manual japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.ja.md), y el [Guía de muestra](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLES_GUIDE.md) Con su [El catálogo de la máquina](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLE_CATALOG.json). Conserva estas como las referencias heredadas 5.4. Siga los cambios del proyecto en el registro 6.0 y el log de decisiones, y coloca nuevos ejemplos de uso en el árbol de ejemplos propiedad del proyecto. Actualizar las referencias, los manuales y los ejemplos juntos cuando una regla o operación apoyada cambia.

<a id="github-reader-editions"></a>
## Ediciones de lectura en GitHub

El mapa, la referencia de la API y el directorio se pueden leer en inglés, japonés, español y chino simplificado. La especificación publicada y las pruebas de publicación son las fuentes de autoridad. Los bloques de código, identificadores, nombres de archivo y códigos de diagnóstico conservan su grafía.

Edita por idioma el mapa y la portada de la API. Para las páginas derivadas, actualiza las expresiones revisadas en `tools/reader_text.json` y sus traducciones en `tools/reader_catalog/`. Enumera los segmentos pendientes con `python tools/render_reader_editions.py collect tools/reader_catalog --pending artifacts/reader-pending.json`, genera las páginas con `python tools/render_reader_editions.py write tools/reader_catalog`, detecta ediciones desactualizadas con `python tools/render_reader_editions.py check tools/reader_catalog` y comprueba la navegación, el código y las entradas con `python tools/check_reader_editions.py`. Si cambia el SDK, regenera primero el índice público de la API.

El mapa, los usos y resultados de las API y la entrada de la especificación tienen traducciones editoriales. El borrador inicial de textos largos e históricos utilizó M2M100 418M, conversión CTranslate2 `michaelfeil/ct2fast-m2m100_418M`, revisión `06bd83294674f3737eb929e501aa5beafaa229d8`. Basta Python y los diccionarios del repositorio para generar las ediciones sin conexión. Contrasta con el original las cantidades, los términos musicales y los requisitos normativos antes de aceptar cambios de traducción.
