<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-031.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Todos los registros](PROGRESS.md) · 3001–3013

<a id="sdk-100を正式公開"></a>
## SDK 1.0.0 publicado

El mismo commit superó las pruebas de distribución y de nueve operaciones con las versiones mínimas de ejecución en Windows, Ubuntu y macOS. Se verificó la ABI C de Portable DSP y se cotejaron cinco descargas públicas con el paquete npm, la rueda de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. La especificación OSTF se mantiene en 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-1.0.0.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

<a id="sdk-100の正式公開候補を作成"></a>
## Preparar la versión candidata del SDK 1.0.0

Las pruebas aisladas de distribución de npm y wheel pasaron en Windows. Las API estables del SDK 0.15.0 no cambiaron y se añadieron dos API de repetición de OSTFP en TypeScript. La publicación requiere verificar el commit candidato en tres plataformas.

[Verificación y distribución](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="ostfpの反復apiをsdk-10の安定化候補に追加"></a>
## Candidatas para SDK 1.0 las API de repetición de OSTFP

Las dos API de repetición de OSTFP en TypeScript se verificaron como incorporaciones respecto al SDK 0.15.0 publicado. En Windows, nueve operaciones se ejecutaron con las versiones mínimas. Los ZIP candidatos de enrutamiento estático y revisión de grabaciones coincidieron con Python.

[Operaciones candidatas a estabilidad](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="sdk-0150を互換性検証の基準に採用"></a>
## SDK 0.15.0 como referencia de compatibilidad

Los paquetes npm y wheel publicados coincidieron con los hashes del registro. Se incorporó la importación de repeticiones en Core independiente al alcance de estabilidad propuesto. Las 16 entradas de TypeScript y 18 de Python de nueve operaciones conservaron sus declaraciones y formas de llamada. En Windows, la conversión de MusicXML pasó con las versiones mínimas y el cliente C de Portable DSP funcionó con la DLL candidata.

[Registro de publicación del SDK 0.15.0](../../../releases/receipts/SDK-0.15.0.json)

<a id="ostfpの反復プレビューで録音のフレームを確認"></a>
## Revisión de tramas de grabación en la vista previa de repeticiones OSTFP

TypeScript y JavaScript permiten revisar ventanas PCM WAVE nativas. El ejemplo compartido coincide con Python en las tramas de origen de cada Visit, el SHA-256 del recurso y el ZIP candidato. Rechaza revisiones modificadas y devuelve el ZIP original al reutilizar el plan guardado.

[Ejemplo de importación con revisión de grabación](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="typescriptとjavascriptでostfpにmusicxmlの反復を取り込む"></a>
## Importación de repeticiones de MusicXML en OSTFP desde TypeScript y JavaScript

Las instalaciones aisladas del paquete npm y la rueda de Python coincidieron en la vista previa y los bytes del candidato OSTFP con enrutamiento estático de Production. El caso verificó la conservación de recursos y el rechazo de archivos, mapas de compases o vistas previas modificados. La revisión de grabaciones sigue disponible en Python. No se ejecutó la CI alojada.

[Ejemplo de importación de repeticiones en OSTFP](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="sdk-0150を正式公開"></a>
## SDK 0.15.0 publicado

El mismo commit pasó las pruebas de distribución en Windows, Ubuntu y macOS. Se publicaron el paquete npm, la rueda de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. Las cinco descargas coincidieron byte por byte con los archivos verificados antes de publicar. La especificación es OSTF 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-0.15.0.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

<a id="sdk-0150の公開判定"></a>
## Evaluación del SDK 0.15.0

El SDK 0.15.0 incluye repeticiones finitas de MusicXML en Core independiente y ejemplos WAV de Portable DSP. Usa OSTF 6.0.0. Se comparan el commit candidato y sus paquetes en Windows, Ubuntu y macOS con el SDK 0.14.0.

<a id="typescriptとjavascriptで単体coreにmusicxmlの反復を取り込む"></a>
## Importación de repeticiones MusicXML a Core independiente desde TypeScript y JavaScript

La operación mapea los compases escritos de MusicXML al orden de reproducción de un Score Core 6.0.0 existente. Conversion en TypeScript y JavaScript ofrece API de vista previa y preparación. La vista previa y los bytes del candidato coincidieron con el ejemplo de Python. La propuesta de estabilidad mantiene sus nueve operaciones.

[Mapa de compases y ejemplo](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="sdk-10に向けて配布物と最低ランタイムを照合"></a>
## Preparación de paquetes y entornos mínimos para el SDK 1.0

El paquete npm y la rueda del SDK 0.14.0 construidos localmente pasaron nueve pruebas en Windows con Node.js 22.0.0 y Python 3.11.0. La verificación del ZIP de fuentes compara el alcance del SDK, el archivo de bloqueo npm y las versiones de los paquetes. El candidato formal requiere comprobar su commit exacto en tres plataformas.

[Evaluación de la versión candidata del SDK 1.0](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="sdk-10の安定化候補を言語別の対応表に掲載"></a>
## Operaciones candidatas del SDK 1.0 en la tabla por lenguaje

La tabla incluye las entradas y API públicas de nueve operaciones candidatas en TypeScript/JavaScript y Python. La comprobación compara las operaciones y los 32 enlaces a API en las cuatro ediciones con el alcance legible por máquina. La tabla recoge los resultados publicados del SDK 0.14.0 y las pruebas requeridas para los paquetes candidatos a 1.0.

[Operaciones candidatas a estabilidad en el SDK 1.0](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="安定api候補の差分を配布検証で確認"></a>
## La distribución comprueba los cambios en las API candidatas

Si cambia una declaración TypeScript o una forma de llamada de Python, se comprueban la operación, el nombre exportado, los hashes anterior y posterior y la justificación de compatibilidad. Las pruebas de la versión 0.14.0 y la comparación local pasaron sin cambios. Se rechazaron cambios sin revisar y registros duplicados u obsoletos.

<a id="sdk-0140を互換性検証の基準に採用"></a>
## SDK 0.14.0 como referencia de compatibilidad

El paquete npm y la rueda publicados del SDK 0.14.0 coincidieron con el registro y se compararon con paquetes recompilados en Windows. Las declaraciones TypeScript y las formas de llamada de Python coincidieron para las nueve operaciones candidatas. Un cliente C compilado del código publicado también produjo el mismo resultado con la biblioteca ABI 1 de trabajo.

[Informe de verificación publicado del SDK 0.14.0](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
