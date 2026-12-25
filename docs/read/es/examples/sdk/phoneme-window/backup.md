# offline-cast/1 · OSTFP 2.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/backup.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/backup.md) [![Español](../../../../../images/nav/lang-es.svg)](backup.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/backup.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/backup.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Cast](cast.md) · [Stems](stems.md) · [Host](../../../../../../examples/sdk/phoneme-window/cast_fallback.py) · [Receiver](../../../../../../examples/sdk/phoneme-window/read_cast.mjs) · [Test](../../../../../../examples/sdk/phoneme-window/check_cast_fallback.py) · [FileBank](../../../../../../examples/sdk/phoneme-window/cast_routes.py) · [Recovery](../../../../../../examples/sdk/phoneme-window/check_bank_recovery.py)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · built `sdk/typescript/dist/index.js`

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_cast_fallback.py build/cast-playback
python -B -X utf8 examples/sdk/phoneme-window/check_bank_recovery.py build/recover-bank
```

`registry["alto"] = FileBank(local_path, pinned_binding)` · `offline-singer/1` · `formant-bank/1`  
`mode="stored"` → `missingBanks: list[str]`, `unregistered: list[str]` (voice IDs)  
`deliver(path, source, saved, registry, **settings) -> str` · SHA-256  
`bounce(source, saved, registry, start, end, *, project, approved, **settings) -> dict`  
`settings` = `start_frame`, `boundaries`, `pitch_edit` · `mode` = `live` | `stored` · `startFrame`, `frameCount`, `mix` (bytes), `reason` (stored)

```text
score.ostf + assets/{cast.json,edits.json,clock.json,mix.wav}
48 kHz mono s16le · [12000,252480) · 240480 frames
12000 ─── 104000 ├── 108000 pitch ── 109200 /s/ → /i/ ──┤ 116000 ─── 252480
                  live == stored · 12000 frames · 24000 bytes
```

## en

For removable banks use FileBank with a trusted local path and independent binding. Each request checks the file again. Only a missing file at preflight allows stored playback. Changed contents and denied access stop the request. After restoration the live region matched all 12,000 stored frames. Five rejection cases passed, including simulated permission denial. Existing command tuples keep their behavior.

Keep the reviewed archive hash outside the project. The test simulates approval. With all routes and files available the host resynthesizes offline. A missing registration selects the entire stored mix without contacting an engine. The Node receiver checks the archive, original score and cast bytes, canonical edits, assets and frame range. A stale or damaged mix raises ValueError. A conflicting local pin or live identity stops the operation. Missing files behind registered commands do not trigger fallback. Seven negative cases, two identity conflicts and three edge slices passed. Limited to 4 MB, no listening, commercial DAW or realtime test.

## ja

取り外せる音源には、ホスト側のパスと独立に確認した識別情報を FileBank に登録します。要求ごとにファイルを再確認し、事前確認でファイルが見つからない場合だけ保存音声に切り替えます。内容の変更や読み取り拒否では処理を止めます。復帰後の再合成は保存音声と12,000フレームすべて一致しました。権限拒否の模擬を含む5件の拒否も確認しました。従来のコマンド指定は引き続き使えます。

確認したアーカイブのハッシュはプロジェクト外で管理します。試験では確認済みの状態を模擬しました。全声部の音源が揃えばオフライン再合成し、未登録の声部があればエンジンを呼ばず保存済みミックス全体から指定区間を返します。Node.js 側でアーカイブ、元スコアと声部指定のバイト列、正規化した編集内容、素材、フレーム範囲を照合します。古い音声や破損は ValueError になります。登録情報や実際の音源の不一致は処理を止めます。登録済みコマンドの参照ファイル消失は切り替え対象外です。拒否7件、識別情報の不一致2件、端点付近の3区間を確認しました。上限4 MB。聴感、市販DAW、リアルタイム動作は未検証です。

## es

Para bancos extraíbles use FileBank con una ruta local de confianza y una identidad verificada de forma independiente. Se comprueba el archivo en cada petición. Solo su ausencia al inicio permite reproducir la mezcla. Un cambio de contenido o un acceso denegado detienen la operación. Tras restaurarlo coincidieron los 12 000 cuadros. Se verificaron cinco rechazos, incluido un permiso denegado simulado. Los comandos anteriores conservan su comportamiento.

Guarde el hash aprobado fuera del proyecto. La prueba simula la aprobación. Con todas las rutas y archivos disponibles se vuelve a sintetizar sin conexión. Si falta una ruta se lee la mezcla guardada sin llamar al motor. Node verifica el archivo, los bytes de la partitura y el reparto, las ediciones normalizadas, los recursos y el intervalo. Una mezcla obsoleta o dañada produce ValueError. Una identidad en conflicto detiene la operación. La pérdida de archivos de un comando registrado no activa la alternativa. Se comprobaron siete rechazos, dos conflictos y tres intervalos de borde. Límite de 4 MB. Sin escucha, DAW comercial ni pruebas en tiempo real.

## zh

可移动音库使用 FileBank 注册宿主路径和独立核对的身份。每次请求重新检查文件。仅在预检时找不到文件才切换到保存的混音。内容变化或拒绝访问时停止。恢复文件后，重新合成的全部 12,000 帧与保存音频一致。验证了五种拒绝情况，包括模拟权限拒绝。原有命令注册方式保持不变。

将已确认的压缩包哈希保存在项目之外。测试模拟了确认过程。全部音源可用时离线重新合成。缺少注册项时，无需调用引擎即可从保存的完整混音读取区间。Node 核对压缩包、原始文件和声部指定的字节、规范化的编辑、素材与帧范围。过期或损坏的混音触发 ValueError。注册信息或实际音源身份冲突时停止。已注册命令引用的文件丢失不会触发替代播放。已验证七次拒绝、两次身份冲突和三个边界区间。上限 4 MB。未测试听感、商业 DAW 或实时运行。
