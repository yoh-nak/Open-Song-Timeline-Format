<a id="再生停止ループのフレーム制御"></a>
# Control de marco para la reproducción, parada y bucle

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TRANSPORT.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TRANSPORT.ja.md) [![Español](../../../images/nav/lang-es.svg)](TRANSPORT.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TRANSPORT.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/TRANSPORT.ja.md)


DAW, OSTF Tool y procesamiento offline se pueden seleccionar para la misma sección de reproducción. `plan_transport_block` devuelve los intervalos para el siguiente bloque y la posición resultante. Los hosts de audio y scripts sin cabeza utilizan la misma API.

```mermaid
flowchart LR
  A["保存された反復・ジャンプ"] --> B["Performance Planで演奏順を解決"]
  B --> C["ホストがサンプルレートを決めて再生フレームへ変換"]
  C --> D["SDKが再生位置とループ区間から読み出し区間を計算"]
  D --> E["ホストが音源・DSP・音声出力を駆動"]
```

| operaciones | Especificación y resultado de SDK |
|---|---|
| Replay/Restart | Contáctanos `playing=True` Contáctenos Valor de retorno `spans` es leído secciones en orden |
| Cerca | `playing=False` mantener la posición y volver todos los bloques como silencio |
| Seek | Marco de reproducción especificado por host `position_frame` Entrega |
| Loops | No hay final para abrir el inicio `(start, end)` Póngase en contacto con nosotrosUna vez que llegue al final, vuelva al comienzo y divida los intervalos tantas veces como necesite. |
| Fin de la canción | para hacer que el resto suene,`playing=False` Devolveremos el. |

`spans` El elemento es `(開始フレーム, フレーム数)` . Sume las longitudes de intervalo anteriores para localizar la salida dentro del bloque. Cuando el bucle termina en el límite de bloques, la siguiente posición se envuelve al inicio del bucle.

3 a 7 marcos, rango de lazo, por ejemplo `[4, 8)` Si lee el cuadro 3 a 5 marcos y el marco 4 a 2 marcos, la siguiente posición es 6.

```python
from ostf_sdk.core import plan_transport_block

block = plan_transport_block(3, 20, 7, playing=True, loop=(4, 8), max_spans=4)
assert block.spans == ((3, 5), (4, 2))
assert (block.next_frame, block.silence_frames, block.playing) == (6, 0, True)
```

Esta API maneja los marcos de juego desplegados iterativamente.Para resolver las iteraciones y saltos guardados `inspect_score_performance_plan_route`Para obtener la posición de puntuación correspondiente al marco de reproducción en OSTFP `inspect_plan_source_ticks` . El host elige tempo y velocidad de muestra, produce audio y restaura notas de sonido y estado DSP. Parar y buscar eventos, uso de callback y sincronización externa DAW requieren verificación separada.

En la raíz del repositorio `python -B examples/sdk/check_transport_block.py sdk/python/src` Cuando se ejecuta, coincide con el modelo esperado que progresa un marco por uno.Puede comprobar si el resultado es el mismo incluso si cambia la división del bloque.

[API Referencia](API_REFERENCE.md#plan-a-playback-frame-block) · [Vencimiento de la fuerza en cuatro idiomas](../../../../sdk/features/maturity.es.md#scope-transport-frame-control) · [Código de reproducción](../../../../examples/sdk/check_transport_block.py)
