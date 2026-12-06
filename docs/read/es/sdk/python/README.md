<a id="open-song-timeline-format-sdk-for-python"></a>
# SDK de OSTF para Python

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/python/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/python/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/python/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/python/README.md)



[Leer puntos de control MIDI guardados](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [Tiempos de los fonemas](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[Leer la letra de un pasaje vocal](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.12.0/docs/guides/en/score.md#lyric-window)

[El lenguaje ilustrado de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.12.0/sdk/reference/python/README.md)

El Python SDK **0.12.0** Está disponible como una rueda en GitHub Releases. Lea los paquetes Core Scores y OSTFP, mantiene los bytes originales y proporciona la edición, validación y conversión. Las operaciones de tiempo real utilizan la biblioteca estándar de Python. [Descargar el SDK 0.12.0](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.12.0) · [Especificaciones y alcance de SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.12.0)

Para mostrar barras repetidas en orden de rendimiento, llame `read_core_visit_note_window`. Cada resultado mantiene su nota de fuente y la puerta se escucha en ese paso. [El ejemplo trabajado](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.12.0/examples/sdk/visit-note-window) Una pista ahora puede descansar explícitamente en sólo un paso. [Exemplos de Per-track](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.12.0/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-wheel"></a>
## Instalar y inspeccionar la rueda local

Utilice un entorno virtual de proyecto con Python 3.11 o más reciente. Instalar la rueda descargada.

```sh
python -m pip install --no-index ./ostf_sdk_development-0.12.0-py3-none-any.whl
```

Para probar un paquete construido desde develop, usa su nombre real en el comando de instalación. Consulta la versión y las capacidades del SDK instalado con el ejemplo siguiente. El enlace de descarga anterior abre la versión publicada.

El siguiente ejemplo lista las ofertas declaradas por la vinculación instalada.

```python
import json
from ostf_sdk import SDK_VERSION, describe_capabilities

profile = json.loads(describe_capabilities())
print(SDK_VERSION, [offer["id"] for offer in profile["offers"]])
```

Uso `ostf-validate --auto-core song.ostf` para validar una puntuación standalone. El informe JSON identifica los controles ejecutados. El SDK también proporciona `ostf-convert` y `ostf-lite`. Cada operación tiene sus propios ingresos, presupuestos y diagnósticos apoyados. [API de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="lite変換"></a>
### Un poco de conversión

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

Para la conversión y el informe se especifica un nuevo nombre de archivo. Si no se puede ejecutar una reducción estricta, se puede ver los elementos rechazados en el informe. El límite de uso que se debe dar. `--max-input-bytes`、`--max-output-bytes`、`--max-events` Y es.

<a id="develop-from-source"></a>
## Desarrollarse de la fuente

En el repositorio root run `python tools/bootstrap_baseline.py`Entonces `python -m unittest discover -s sdk/python/tests`. Para utilizar el enlace de fuente en un entorno virtual, `python -m pip install -e sdk/python`. El backend de la construcción está encendido a las herramientas de configuración 77.0.3.

El SDK está bajo la licencia MIT. Ver `LICENSE` y `UNICODE-LICENSE` para las notificaciones incluidas.

[SDK 0.2.0 ejemplo de ventana de nota y piano roll](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.12.0/docs/guides/en/score.md#note-window)
