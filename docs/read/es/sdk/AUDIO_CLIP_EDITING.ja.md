<a id="ostfpのオーディオクリップ編集"></a>
# OSTFP Audio Clip Editing

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/AUDIO_CLIP_EDITING.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/AUDIO_CLIP_EDITING.ja.md) [![Español](../../../images/nav/lang-es.svg)](AUDIO_CLIP_EDITING.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/AUDIO_CLIP_EDITING.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/AUDIO_CLIP_EDITING.ja.md)


Los clips de audio en DAW se guardan como Región de audio en sesión de producción en OSTFP.El SDK de Python, TipoScript y JavaScript puede crear un candidato de ahorro que cambie el rango o la colocación del material de referencia al tiempo que retiene el PCM original WAV.

| DAWContact Nosotros | Cambios | Valores retener |
|---|---|---|
| Trim el rango de material | Original WAV Top `sourceStartFrame` y `sourceFrameCount` | Inicio y longitud, Canal, Fado existente, WAV |
| Mover Clip | Fuente Tick `startTick` | Longitud, rango de material, canal, fade existente, WAV |

El SDK coincide con el identificador del OSTFP revisado y el tema de la edición.El número de marcos, tasas de muestra, y el número de canales guardados en el PCM WAV se registran en el archivo real, y el candidato de ahorro no será devuelto si es diferente.El número del canal puede ser omitido por el encabezado WAV.El candidato actualizará la sesión de producción y el correspondiente digestión de referencia.

```mermaid
flowchart LR
  A["OSTFPと編集対象のリージョン"] --> B["SDKで配置・WAV・参照を照合"]
  B --> C["移動または素材範囲の候補"]
  C --> D["候補を開いて確認"]
  D --> E["ホストが改訂を照合して保存しUndoを記録"]
```

Se ha resuelto el PCM WAV y la sesión de producción es compatible con una garantía estable.Las actualizaciones de Expression y DSP acompañando documentos con listas de objetivos vacías, y las actualizaciones de evidencia guardada con revisión explícita también se pueden utilizar en condiciones descritas en la pantalla de formularios de onda API pública.DAW, identificación del usuario, generación cruzada, división del clip, estiramiento del tiempo, reproducción en tiempo real son operaciones individuales.

Después de la construcción de TipoScript de SDK desde la raíz del repositorio, puede igualar a los candidatos, guardar y cargar, Deshacer antes del cambio, y PCM de referencia de 48 kHz generado por Python y JavaScript.

```sh
python -B tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

[APIs abiertas](API_REFERENCE.md#stage-a-native-audio-region-crop) · [Mature by Function](../../../../sdk/features/maturity.es.md#scope-native-audio-region-edit) · [Cómo utilizar Python/JavaScript](../../../../tools/check_production_wave_binding.py)
