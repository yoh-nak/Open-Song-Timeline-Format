# Offline singing 0.2 · Three voices

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/trio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/trio.md) [![Español](../../../../../images/nav/lang-es.svg)](trio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/trio.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/trio.md)

[Español](#es)


[WAV開始位置の固定 / Fixed WAV start / Inicio fijo / 固定起点](origin.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example and tests](../../../../../../examples/sdk/offline-singing/check_trio.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Receipts](../../../../../../examples/sdk/offline-singing/reuse.py) · [Base score](../../../../../../examples/sdk/offline-singing/held-duet.ostf) · [IPA](../../../../../../examples/sdk/offline-singing/duet.json) · [Mix](held-duet.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

二声の途中から入る中声を加え、三声の並びを反転してから、下声だけを別のエンジンに切り替えます。実験用ホストの `--reuse` は前回の合成結果を voiceId で照合します。番号は各出力フォルダー内の順序です。DAWで各声部を追跡するには mix.json の stems[].voiceId と file を使います。

新しい声部は全体を合成し、削除した声部はミックスから外します。既存の声部もエンジンの識別子や共通の時間範囲が変われば再合成します。下の実測例では、下声を戻すと元の三声とWAVが完全一致しました。中声の音程編集は別の比較です。

<a id="en"></a>
## English

Add a later middle entrance, reverse the three voices, then change only the lower engine. The experimental host matches `--reuse` by voiceId. File numbers reflect the current output order. Follow stems[].voiceId and file in mix.json. New voices render fully. Removed voices leave the mix. Existing voices still require compatible engine identity and a matching body clock. Switching back restored the original WAV byte for byte. The middle pitch edit is a separate comparison.

<a id="es"></a>
## Español

Añada una voz intermedia con entrada tardía, invierta el orden y cambie solo el motor de la voz grave. El anfitrión experimental asocia `--reuse` mediante voiceId. Los números dependen del orden de salida. Consulte stems[].voiceId y file en mix.json. Las voces nuevas se sintetizan completas y las eliminadas salen de la mezcla. Cambiar el motor o la ventana temporal exige volver a sintetizar. Al restaurar el motor se recuperó el WAV original byte por byte. La edición de tono es una prueba aparte.

<a id="zh"></a>
## 简体中文

加入稍后进入的中声部，反转三个声部的顺序，再单独更换低声部引擎。实验宿主通过 voiceId 匹配 `--reuse`。文件编号只表示本次输出顺序，请按 mix.json 中的 stems[].voiceId 和 file 追踪声部。新增声部完整合成，已删除声部退出混音。引擎或共同时间范围变化时重新合成。切回后 WAV 逐字节一致。中声部音高编辑单独验证。

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/offline-singing/check_trio.py trio-demo
```

Use a new directory. Compare added/mix.wav, changed/mix.wav and back/mix.wav. Each three-voice folder includes its input score.ostf. In this run the lead used extended, the middle used compact and the lower switched from harmonic to extended and back.

| Output | 0.wav | 1.wav | 2.wav | Mix frames |
|---|---|---|---|---:|
| added | middle · full | lead · reused | lower · reused | 135960 |
| reverse | lower · reused | lead · reused | middle · reused | 135960 |
| changed | lower · full | lead · reused | middle · reused | 135480 |
| back | lower · full | lead · reused | middle · reused | 135960 |
| edited | lower · reused | lead · reused | middle · partial | 135960 |

### 中声の編集 / Middle edit / Edición intermedia / 中声部编辑

```text
48 kHz song frame
36000       66000           94560 96000        126000      156000 156480
| MIDI 57   | 60                | 62 → 63      | 64        | tail  |
            | verify 28560  | replace through tail                 |
```

The compact engine looks ahead 1440 frames. It resumes at 66000, verifies the preceding overlap and replaces [94560, 156480). The incremental stems, checkpoints and mix matched the fresh render.

### --reuse

Supply one trusted local render directory. Keep 1–8 complete numbered sets starting at zero, each with N.request.json, N.report.json and N.wav. A mix file is optional. Duplicate IDs, incomplete sets, mixed source hashes or body clocks, inconsistent report identities and corrupt PCM fail before rendering. The previous render's source hash can differ from the new score. Existing compatibility and change detection still apply. The engine must identify changes affecting output through its advertised identity and capabilities. The score, engine protocol and public SDK declarations are unchanged.

3声の合成例で検証。4声以上、実際のDAW、歌唱品質、リアルタイム性能は未検証です。

Three synthetic voices tested. Four or more voices, DAW integration, singing quality and real-time performance remain untested.

Se probaron tres voces sintéticas. No se evaluaron cuatro o más voces, integración con DAW, calidad vocal ni tiempo real.

已测试三个合成声部。四声部及以上、实际 DAW 集成、演唱质量及实时性能尚未验证。
