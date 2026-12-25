# offline-cast/1 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/cast.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/cast.md) [![Español](../../../../../images/nav/lang-es.svg)](cast.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/cast.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/cast.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/cast_routes.py) · [OSTFP · FileBank](backup.md) · [Test](../../../../../../examples/sdk/phoneme-window/check_cast_routes.py) · [formant-bank/1](formant-bank.md) · [offline-singer/1](bound-singer.md) · [3–12 ms](tiny-s.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz s16le

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_cast_routes.py build/cast-demo
```

```text
source.ostf + cast.json                 host registry
voice.lead   → alto  + offline-singer/1 → relocated.json → full
voice.lower  → full  + offline-singer/1 → extended       → reused
104000 ├── 108000 pitch ── 109200 /s/ → /i/ ──┤ 116000
```

`resolve_cast(source: bytes, saved: bytes, registry: dict) -> dict`  
`registry[route] = (argv, binding)`  
`render(source, dest, **resolve_cast(source, saved, registry))`  
`render_score_region(source, start=104000, end=116000, **resolve_cast(source, saved, registry))`

`cast.json` · UTF-8 ≤ 1 MiB · `source.ostf` SHA-256

```json
{
  "format": "offline-cast/1",
  "sourceSha256": "c826d61f1960ebbd5a219b96792907c456c8cf2bbbe10e2feec7d79e24e08a8d",
  "voices": {
    "voice.lead": {
      "route": "alto",
      "binding": {
        "format": "offline-singer/1",
        "singer": {
          "id": "alto.demo",
          "version": "1",
          "sha256": "5db0346feb0688c12825b16ef7757e7809764e91e41c1f13b71a546fcd2ae7b9"
        },
        "model": null,
        "voicebank": {
          "id": "local.formants.alto",
          "version": "1",
          "sha256": "9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1"
        }
      }
    },
    "voice.lower": {
      "route": "full",
      "binding": {
        "format": "offline-singer/1",
        "singer": {
          "id": "extended",
          "version": "1",
          "sha256": "ca44c7be0f98f5e976bee2d0634bf1cc36b5cefedc0f874b605520853c507ba5"
        },
        "model": null,
        "voicebank": null
      }
    }
  }
}
```

## en

FileBank resolves each alias once per partition pass. Every voice still checks its singer binding and gets an independent command list. A subsequent pass reads the file again. See [shared-bank recovery](../offline-singing/cast-recall.md#en).

A readable bank whose bytes differ from the registered SHA-256 raises BankDigestMismatch (ValueError). The worker reports the saved voice IDs using the affected route. [offline-cast-worker/1](../offline-singing/cast-worker.md#en)

This experimental sidecar keeps each voice assignment outside the score. Only the host supplies commands, file paths and independent pins. Resolve against the exact input bytes, then pass all three returned arguments together. Invalid or stale selections raise ValueError. The host checks every voice and live binding before synthesis. Six invalid selections and a wrong live singer were rejected. Moving the bank and switching the lead preserved the chorus. The 12,000-frame region matched the edited full mix exactly. No neural model, commercial DAW, listening or realtime test.

## ja

FileBank は音源の割り当てを照合するたびに、登録名ごとに1回ファイルを確認します。歌手の指定は声部ごとに照合し、起動引数も声部ごとに分けます。次の照合時にはファイルを読み直します。[共有音源の復旧](../offline-singing/cast-recall.md#ja)

読み取った音源の内容が登録済み SHA-256 と異なると BankDigestMismatch（ValueError）が発生します。ワーカーは該当する音源の割り当てを使う保存声部IDを返します。 [offline-cast-worker/1](../offline-singing/cast-worker.md#ja)

試験用の別ファイルに声部別の指定を保存します。コマンド、パス、照合用の識別情報はホストが独自に登録します。元のスコアのバイト列と照合し、戻り値の3引数をまとめて渡します。不正な指定やスコアの変更は ValueError で通知します。合成前にホストが全声部と実際の音源を照合します。指定不備6件と実際のシンガーの不一致1件を拒否しました。声フォントの移動後に主旋律を切り替えてもコーラスは同一で、12,000フレームの区間は編集後の全体ミックスと完全に一致しました。ニューラルモデル、市販DAW、聴感、リアルタイム動作は未検証です。

## es

FileBank comprueba cada registro una vez por pasada. Cada voz verifica su cantante y recibe argumentos independientes. La siguiente pasada vuelve a leer el archivo. [Recuperación](../offline-singing/cast-recall.md#es)

Si los bytes del banco leído difieren del SHA-256 registrado se lanza BankDigestMismatch (ValueError). El motor indica las voces guardadas de esa ruta. [offline-cast-worker/1](../offline-singing/cast-worker.md#es)

Este archivo experimental guarda la selección por voz fuera de la partitura. Solo el anfitrión registra comandos, rutas e identidades independientes. Use los bytes originales y pase los tres argumentos devueltos juntos. Una selección inválida o desactualizada produce ValueError. Antes de sintetizar se comprueban las voces y sus identidades activas. Se rechazaron seis selecciones y un cantante activo incorrecto. Tras mover el banco y cambiar la voz principal se conservó el coro. La región de 12 000 cuadros coincidió con la mezcla editada. Sin pruebas de modelos neuronales, DAW comercial, escucha ni tiempo real.

## zh

FileBank 每轮按注册名读取一次文件。每个声部分别核对歌手绑定并使用独立的启动参数。下一轮重新读取文件。[共享音库恢复](../offline-singing/cast-recall.md#zh)

当读取的音源内容与注册的 SHA-256 不符时抛出 BankDigestMismatch（ValueError）。工作进程报告使用该路由的已保存声部 ID。 [offline-cast-worker/1](../offline-singing/cast-worker.md#zh)

此实验性独立文件按声部保存选择。命令、路径和独立核验的身份信息由宿主注册。用原始文件字节核对，并一起传入返回的三个参数。无效或过期的选择会触发 ValueError。合成前宿主检查所有声部和实际音源。已拒绝六个无效选择和一个实际歌手不匹配的情况。移动音库并切换主唱后，和声保持不变。12,000 帧区间与编辑后的完整混音完全一致。未测试神经模型、商业 DAW、听感或实时运行。
