# OSTF 6.0.0 · OSTF SDK 0.1.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![Español](../../../../images/nav/lang-es.svg)](OSTF-6.0.0-SDK-0.1.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/OSTF-6.0.0-SDK-0.1.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/OSTF-6.0.0-SDK-0.1.0.md)



Open Song Timeline Format 6.0.0 pares Core 6.0.0 con OSTFP Manifest 2.0.0. Incluye las familias de 19 formatos de la especificación escrita 5.4.0. Los SDKs de TypeScript/JavaScript y Python independientes del producto se versan por separado. Ambos proporcionan lectura despojada, conservación de byte, resolución de activos, edición, validación y conversión para los documentos apoyados.

Emite el estándar de OSTF 6.0.0 y SDK 0.1.0 versátil. El alcance de respuesta para la conservación, resolución, edición y conversión del activo original se puede ver en cada operación. C++ y Rust son una previsión de la fuente. El procesamiento adicional de DSP, la edición de audio avanzada, la coordinación de los motores externos y la interoperabilidad de cualquier OSTF Tools entre los productos reales están sujetos a desarrollo continuo.

<a id="download-and-use--配布物の使い方"></a>
## Download and use · Descargar y utilizar el material

| Recurso | Contenidos y puntos de entrada |
|---|---|
| `OSTF-6.0.0-specification.zip` | Especificaciones offline, 18 esquemas, referencias de campo y línea de base pendiente. Extraer el ZIP y abrir `reference/index.html`. El catálogo identifica cada esquema por URI y SHA-256. |
| `Open-Song-Timeline-Format-6.0.0-source-d64393976ac7.zip` | Manuales, ejemplos, fuente completa, pruebas y previstas de C++/Rust en `sdk/cpp/` y `sdk/rust/`. abierto `FILE_INDEX.md`. correr `python tools/bootstrap_baseline.py` para ampliar las referencias incorporadas 5.4. |
| `ostf-sdk-development-0.1.0.tgz` | SDK de TypeScript/JavaScript para Node.js 22 o posterior. Instala el archivo descargado desde el directorio de tu aplicación. |
| `ostf_sdk_development-0.1.0-py3-none-any.whl` | Python SDK para Python 3.11 o posterior. Instalar desde el archivo descargado en un entorno virtual. |
| `SHA256SUMS.txt` | SHA-256 hashes para los cuatro archivos mencionados anteriormente. Con los archivos en un directorio, el `sha256sum -c SHA256SUMS.txt`. En PowerShell, el uso `Get-FileHash -Algorithm SHA256 <file>` y comparar el hash para ese filename. |

```sh
npm install --offline ./ostf-sdk-development-0.1.0.tgz
python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
```

Los activos de publicación de GitHub son el canal de distribución para esta edición. npm y la publicación del registro de PyPI es un paso separado. GitHub también genera un archivo de fuente de la etiqueta. El manifiesto de los checksum cubre los cuatro archivos denominados de publicación.

<a id="provenance--検証範囲"></a>
## Provenance · Rango de verificación

Versión tags `ostf-v6.0.0` y `sdk-v0.1.0` Identificar la fuente verificada `d64393976ac76e5874f2ac4789f5e077de8994b3`. Esta publicación emite la especificación y el esquema de los vínculos de ese compromiso. Las etiquetas de preparación dentro de las fuentes archivadas registran su estado en la verificación. Los paquetes de SDK publicados y la fuente ZIP conservan los bajos exactos del registro de preparación. La especificación ZIP paquete el catálogo offline verificado y sus archivos.

Los suites de fuente pasaron 76 pruebas TypeScript y 66 pruebas Python. Instalaciones de npm y ruedas aisladas pasaron en Windows Server 2022, Ubuntu 24.04 y macOS 15. C++ y Rust previews pasaron sus verificaciones en Ubuntu y macOS. El alcance del SDK registra las operaciones y límites apoyadas. [Los resultados](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220) · [Fuente verificada](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/d64393976ac76e5874f2ac4789f5e077de8994b3) · [API de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d64393976ac76e5874f2ac4789f5e077de8994b3/sdk/API_REFERENCE.md) · [SDK alcance](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d64393976ac76e5874f2ac4789f5e077de8994b3/sdk/SCOPE.json)
