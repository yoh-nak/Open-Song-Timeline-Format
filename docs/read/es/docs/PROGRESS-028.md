<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-028.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-028.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-028.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-028.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Todos los registros](PROGRESS.md) · 2701–2703

<a id="ostfpのtool参照を格納する文書種別の互換性を比較"></a>
## Comparar descriptores de documentos OSTFP para referencias de herramientas

Los dos SDK actuales pueden abrir un paquete de prueba con referencias en una familia metadata desconocida. Rechazan un paquete que declara un nuevo rol. El borrador recoge como propuesta compatible un documento metadata opcional con una familia propia.

<a id="ostfpのtool参照をプロジェクトidと文書ハッシュで照合"></a>
## Verificar las referencias de OSTFP mediante el ID de proyecto y el resumen del documento

Los metadatos de prueba de OSTFP guardan el ID de proyecto. El paquete de prueba con un título de Score editado conserva el vínculo si mantiene ese ID. La prueba detectó una referencia copiada a otro proyecto y un resumen de documento incorrecto. El rol específico y el contrato de escritura siguen en borrador.

<a id="新規フォルダへのcoreとtool参照の書き出しを再開"></a>
## Reanudar la exportación de Core y su referencia a un directorio nuevo

Los dos archivos se exportan desde un único punto de control y se marcan como completos cuando ambos coinciden con los bytes previstos. El ejemplo reanuda la publicación si ya se escribió uno y conserva los archivos inesperados al informar de un conflicto.
