# singing-transfer/2 · OSTFP 2.0.0 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/variants-transfer.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/variants-transfer.md) [![Español](../../../../../images/nav/lang-es.svg)](variants-transfer.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/variants-transfer.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/variants-transfer.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Single engine](transfer.md) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Sender](../../../../../../examples/sdk/offline-singing/make_transfer.py) · [Render variants](../../../../../../examples/sdk/offline-singing/singer_variants.py) · [Receiver](../../../../../../examples/sdk/offline-singing/receive_variants.mjs) · [IPA rules](../../../../../../examples/sdk/offline-singing/compact.json) · [Preview](../../../../../../examples/sdk/offline-singing/preview_variants.py) · [ZIP tests](../../../../../../examples/sdk/offline-singing/check_variants.py) · [Receiver tests](../../../../../../examples/sdk/offline-singing/check_variants.mjs)

[編集と差分合成 · Incremental editing · Edición incremental · 增量编辑](../../../../../../examples/sdk/offline-singing/edit_variants.py) · [Regression](../../../../../../examples/sdk/offline-singing/check_variant_edits.py)

[先行子音の試験 · Onset checks · Pruebas de consonantes · 先行辅音测试](../../../../../../examples/sdk/offline-singing/check_syllable_edits.py)

[変速点の試験 · Tempo crossing · Cambio de tempo · 变速点测试](../../../../../../examples/sdk/offline-singing/check_tempo_onset.py)

```powershell
npm --prefix sdk/typescript run build
$env:PYTHONPATH="sdk/python/src"
$python = (Get-Command python).Source
$d = "examples/sdk/offline-singing"
& $python "$d/check_variants.py"
$pin = & $python "$d/make_transfer.py" mixed.ostfp --mixed
node "$d/receive_variants.mjs" mixed.ostfp $pin stored- extended extended exact
node "$d/receive_variants.mjs" mixed.ostfp $pin fresh- compact extended allow-approximation $python
node "$d/receive_variants.mjs" mixed.ostfp $pin part- extended compact allow-approximation --frames 193001 214111 $python
node "$d/receive_variants.mjs" mixed.ostfp $pin saved-part- extended compact allow-approximation --frames 193001 214111
& $python "$d/preview_variants.py" mixed.ostfp $pin compare.wav
$p = & $python "$d/edit_variants.py" mixed.ostfp $pin pitch.ostfp --pitch lead.3 74 | ConvertFrom-Json
$v = & $python "$d/edit_variants.py" pitch.ostfp $p.sha256 vowel.ostfp --vowel u.4 eau o o | ConvertFrom-Json
& $python "$d/preview_variants.py" mixed.ostfp $pin edits.wav --against vowel.ostfp $v.sha256
& $python "$d/check_variant_edits.py" mixed.ostfp $pin
$su = & $python "$d/edit_variants.py" mixed.ostfp $pin su.ostfp --syllable u.2 su su s u | ConvertFrom-Json
$short = & $python "$d/edit_variants.py" su.ostfp $su.sha256 short.ostfp --syllable u.2 su su s u --advance-ticks 96 | ConvertFrom-Json
& $python "$d/preview_variants.py" mixed.ostfp $pin syllable.wav --against su.ostfp $su.sha256
& $python "$d/preview_variants.py" su.ostfp $su.sha256 onset.wav --against short.ostfp $short.sha256
& $python "$d/check_syllable_edits.py" mixed.ostfp $pin
```

### --ppq · 480 / 960 / 1920

[解像度の試験 · Resolution checks · Pruebas de resolución · 分辨率测试](../../../../../../examples/sdk/offline-singing/check_singing_ppq.py)

[換算前の診断 · PPQ preflight · Diagnóstico de PPQ · 换算前检查](../../../../../../examples/sdk/offline-singing/inspect_ppq.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_ppq_preflight.py)

[音声の配置 · PCM placement · Posición del audio · 音频定位](../../../../../../examples/sdk/offline-singing/place_variants.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_placement.py)

[再生順 · Transport · Orden de reproducción · 播放顺序](../../../../../../examples/sdk/offline-singing/transport.mjs) · [Plan JSON](../../../../../../examples/sdk/offline-singing/transport.json) · [Test](../../../../../../examples/sdk/offline-singing/check_transport.py)

```powershell
$pin480 = & $python "$d/make_transfer.py" mixed480.ostfp --mixed --tempo-onset --ppq 480
$edit480 = & $python "$d/edit_variants.py" mixed480.ostfp $pin480 edited480.ostfp --syllable u.2 sí sí s i --advance-ms 125 | ConvertFrom-Json
$edit480.onsets
& $python "$d/check_singing_ppq.py"
$base = & $python "$d/make_transfer.py" source960.ostfp --mixed --tempo-onset
$odd = & $python "$d/edit_variants.py" source960.ostfp $base odd.ostfp --syllable u.2 sí sí s i --advance-ms 101.5 | ConvertFrom-Json
node "$d/inspect_ppq.mjs" odd.ostfp $odd.sha256 480
node "$d/place_variants.mjs" odd.ostfp $odd.sha256 placed 480 1237 0 192000 extended compact allow-approximation
node "$d/place_variants.mjs" odd.ostfp $odd.sha256 excerpt 480 1237 103188 111003 extended compact allow-approximation $python
& $python "$d/check_ppq_preflight.py" source960.ostfp $base
node "$d/transport.mjs" odd.ostfp $odd.sha256 "$d/transport.json" raw-loop extended compact allow-approximation 0
node "$d/transport.mjs" odd.ostfp $odd.sha256 "$d/transport.json" smooth-loop extended compact allow-approximation 96 $python
node "$d/transport.mjs" odd.ostfp $odd.sha256 "$d/transport.json" adaptive-loop extended compact allow-approximation 96 --adaptive
node "$d/transport.mjs" odd.ostfp $odd.sha256 "$d/transport.json" curvature-loop extended compact allow-approximation 96 --adaptive-curvature
node "$d/transport.mjs" odd.ostfp $odd.sha256 "$d/transport.json" split-loop extended compact allow-approximation 96 --adaptive-split
node "$d/check_jump_fade.mjs"
& $python "$d/check_transport.py" odd.ostfp $odd.sha256
```

### singing-transport/1 · 48 kHz mono PCM16

`transport.mjs PACKAGE SHA256 PLAN NEW_DIRECTORY LEAD LOWER POLICY FADE_FRAMES [--adaptive|--adaptive-curvature|--adaptive-split] [PYTHON]`

[PCM test](../../../../../../examples/sdk/offline-singing/check_adaptive.py) · extended / compact · SHA-256 `e9b231d49a4bed7e43121410502a8b77b59a42e22e65b765c5305b3b7970e164` · 48 kHz · lead RMS Δ dB (240 frames, dry = 0 dB)

| Output frame | IPA | Fixed 96 | Adaptive 36 | Adaptive-curvature (frames) | Adaptive-split (out/in) |
|---:|---|---:|---:|---:|---:|
| 109800 | /s/ | −3.26 | −0.70 | −1.31 (48) | −0.86 (27/39) |
| 138649 | /i/ | −1.52 | −0.62 | −0.62 (36) | −0.58 (27/33) |

[PCM16](../../../../../../examples/sdk/offline-singing/jump_fade.mjs) · [55 / 82.41 / 110 / 146.83 / 220 Hz](../../../../../../examples/sdk/offline-singing/check_jump_fade.mjs) · max |x[n+1] − 2x[n] + x[n−1]|

| Phase Δ | Cases | Adaptive > bound | Adaptive-curvature > bound | Adaptive-curvature < 96 frames |
|---:|---:|---:|---:|---:|
| 0° | 180 | 96 | 0 | 8 |
| 178° | 180 | 32 | 0 | 3 |
| 180° | 180 | 96 | 0 | 8 |

| Visit | Host [start, end) | Output start | Jump |
|---:|---|---:|---|
| 1 | [22237, 37287) | 0 | — |
| 2 | [37287, 103188) | 15050 | — |
| 3 | [103188, 132037) | 80951 | — |
| 4 | [103188, 132037) | 109800 | ↶ |
| 5 | [112823, 125000) | 138649 | ↶ |
| 6 | [180517, 185317) | 150826 | ↷ |
| 7 | [180037, 180517) | 155626 | ↶ |
| 8 | [22237, 61237) | 156106 | ↶ |

### singing-placement/1 · 48 kHz mono PCM16

`place_variants.mjs PACKAGE SHA256 NEW_DIRECTORY HOST_PPQ ORIGIN START END LEAD LOWER POLICY [PYTHON]`

| check_placement.py · host PPQ 480 | Source frame | Host frame |
|---|---:|---:|
| Score origin | 0 | 1237 |
| First PCM | 21000 | 22237 |
| Lower pitch step · additional test | 36050 | 37287 |
| Lead /s/ | 101950 | 103187 |
| Both /i/ | 106800 | 108037 |
| Tail end (exclusive) | 179280 | 180517 |

| check_ppq_preflight.py | 960 PPQ | 480 PPQ |
|---|---:|---:|
| a.lead.1 · duration | 839 | 839/2 |
| s.lead.2 · start | 1799 | 1799/2 |
| s.lead.2 · duration | 121 | 121/2 |
| curve.lower · points/1/at (additional test) | 481 | 481/2 |

| PPQ | 125 ms · ticks | 125 ms · frames | 101.5 ms · ticks | 101.5 ms · frames |
|---:|---:|---:|---:|---:|
| 480 | 72 | 6000 | 61 | 4900 |
| 960 | 144 | 6000 | 121 | 4850 |
| 1920 | 288 | 6000 | 243 | 4875 |

### --tempo-onset · 120 → 60 → 120 BPM

```powershell
$t = & $python "$d/make_transfer.py" tempo.ostfp --mixed --tempo-onset
$m = & $python "$d/edit_variants.py" tempo.ostfp $t longer.ostfp --syllable u.2 sí sí s i --advance-ms 125 | ConvertFrom-Json
$m.onsets
node "$d/receive_variants.mjs" longer.ostfp $m.sha256 crossing- extended compact allow-approximation --frames 101001 110001 $python
& $python "$d/preview_variants.py" tempo.ostfp $t tempo-ab.wav --against longer.ostfp $m.sha256
& $python "$d/check_tempo_onset.py" tempo.ostfp $t
```

| tempo-ab.wav | /s/ tick | /s/ frame | 60 BPM | 120 BPM | /i/ frame |
|---|---:|---:|---:|---:|---:|
| A · 100 ms | 2760 | 102000 | 75 ms | 25 ms | 106800 |
| B · 125 ms | 2736 | 100800 | 100 ms | 25 ms | 106800 |

### --fractional · 128 → 97.5 → 83.25 → 123.456 → 101.1 BPM

[端数の試験 · Fractional clock checks · Reloj fraccionario · 小数时钟测试](../../../../../../examples/sdk/offline-singing/check_fractional_clock.py)

```powershell
$f = & $python "$d/make_transfer.py" fractional.ostfp --mixed --fractional
$r = & $python "$d/edit_variants.py" fractional.ostfp $f adjusted.ostfp --syllable u.2 sí sí s i --advance-ms 125 | ConvertFrom-Json
$r.onsets
& $python "$d/preview_variants.py" fractional.ostfp $f fractional.wav --against adjusted.ostfp $r.sha256
& $python "$d/check_fractional_clock.py" fractional.ostfp $f
```

| 48 kHz | /s/ start | BPM change | /i/ start | /s/ frames |
|---|---:|---:|---:|---:|
| A · 120 ticks | 83730 | 86324 | 87491 | 3761 |
| B · 182 ticks | 81495 | 86324 | 87491 | 5996 |

### mixed.ostfp · 120 → 60 BPM

| 48 kHz mono | voice.lead | voice.lower | RMS dBFS |
|---|---|---|---|
| A · 0–4.8225 s | extended | compact | −14.446 |
| B · 5.3225–10.145 s | compact | extended | −14.446 |

| Language | ja | en | es | zh | fr |
|---|---|---|---|---|---|
| Text | す | ah | sí | 雨 | est |
| IPA vowel · extended | ɯ | ɑ | i | y | ɛ |
| IPA vowel · compact | u | a | i | i | e |

| Absolute frames · 48 kHz | Start | End (exclusive) | Frames |
|---|---:|---:|---:|
| Full body | 21000 | 252000 | 231000 |
| Render context · tempo change | 24000 | 60000 | 36000 |
| Output · tempo change | 33999 | 41001 | 7002 |
| Render context · rest | 156000 | 252000 | 96000 |
| Output · rest | 193001 | 214111 | 21110 |
| Tail | 252000 | 252480 | 480 |

| Edit | Resume | Verified overlap | Replaced frames | Stems |
|---|---:|---:|---|---|
| lead.3 · MIDI 71 → 74 | 108000 | 46560 | [154560, 252480) | 2 lead |
| u.4 · est /ɛ/ → eau /o/ | 156000 | 46560 | [202560, 252480) | 4 |

## ja

起音と直前の余韻を個別に残すには、正の上限と `--adaptive-split` を使う。ジャンプの前後でそれぞれ、共通上限の8/32〜32/32を1/32刻みで切り上げ、1階・2階差分の両条件を満たす最短候補を選ぶ。両声部は同じゲインを使う。短い区間の制限は `--adaptive-curvature` と同じ。出力の `fadeMode` が `adaptive-split` のとき、各ジャンプは `fadeFramesPerSide` に代えて直前の `fadeOutFrames` と直後の `fadeInFrames` を記録する。正弦波540件で基準超過はなく、123件で少なくとも片側が従来の曲率制限付きフェードより短くなった。

低音で波形の傾きが急変するときは、正の上限と `--adaptive-curvature` を指定する。従来の振幅差に加え、傾きの変化量（2階差分）の絶対値の最大値も、原音と固定幅の大きい方以下に制限する。未処理の2サンプルを確保できない場合は固定幅を保つ。出力の `fadeMode` は `adaptive-curvature`。上表の位相試験は正弦波を使用。逆位相による相殺は維持する。起音が弱まる場合もあるため、従来の指定も使える。

ジャンプ直後の子音や母音を残すには、正の上限に `--adaptive` を付ける。両声部とミックスについて境界の左右別に、隣接サンプルの最大振幅差が原音と固定幅の大きい方を超えない最短候補を選ぶ。候補は上限の2/8〜8/8を1/8刻みで切り上げる。窓が接し得る短い区間は固定幅を使う。出力の `fadeMode` は adaptive、各ジャンプの `fadeFramesPerSide` は左右・両声部共通の実測幅。表は再開後5ミリ秒の主旋律の音量差で、自然さの評価は含まない。

**ループとジャンプ**　入力の transport.json の spans は再生順に並べたホスト上の区間で、同じ区間を繰り返せる。各区間は開始を含み終了を含まない。1〜32区間、合計30秒以内。上表の3回目と4回目は /s/ の途中から同じ区間を再生する。出力の transport.json は各区間の位置、再合成・保存音声・無音の別、出力ファイルのハッシュを記録する。音源を指定しても保存音声に切り替わる場合があるため route を確認する。

FADE_FRAMES は片側0〜480フレーム。0では原音をそのまま連結する。96ではジャンプの前後各2ミリ秒を余弦曲線で無音まで下げて戻す。連続区間の半分を上限とし、1フレームの区間では0になる。重ね合わせや時間の短縮はない。連続したブロックの境界では音量を変えない。オフラインの検証例であり、実DAWのループ動作や聴感は未評価。

**ホスト上の配置**　ORIGIN はスコアの先頭を置くホストの絶対フレームで、負の値も指定できる。START 以上 END 未満の範囲を指定する。START は0以上、長さは最長30秒。空でない有効な区間を選び、新しい出力先を指定する。例の placed は4秒間、excerpt は子音の途中から始まる7815フレーム。音声がない部分は無音で埋める。

lead.wav、lower.wav、mix.wav の先頭は全て START に置く。mix.wav は二声の和を2で割り、負の方向へ切り下げたもの。placement.json の output は出力全体、overlap は実際にコピーした区間を示す。重ならない場合は null。音素とピッチの位置は抜粋の外も含むホスト上の絶対値。元のスコアのテンポを維持し、ホスト側のPPQは換算可否の診断だけに使う。実DAWのテンポ追従やサンプルレート変換は対象外。

**読み取り専用の診断**　`inspect_ppq.mjs PACKAGE SHA256 TARGET_PPQ` に確認済みの原本のハッシュを渡す。odd.ostfp は上表の先頭3件、下声のピッチ点も動かした試験では4件を報告する。exactFixtureTicks が false の場合、issues でスコア内のパス、元のティック数、換算後の分数、歌唱イベントのIDを確認できる。既存の相対位置はそのまま扱う。requiredPpqMultiple は調べた時刻を全て整数で表すための最小の刻みで、この例では960の倍数を選ぶ。verifiedStoredStems は元の時間軸で検証できた保存音声を示す。診断だけでは変換や再合成を行わない。

**異なるPPQでの受け渡し**　混在言語の参照スコアを生成するときに、四分音符あたりのティック数を指定できる。既定は960。元の時刻を整数ティックで表現できない場合は項目のパスを表示し、出力しない。例えば --fractional の1111ティックの変速点は480 PPQに収まらない。任意のスコアを変換する機能は含まない。

上表の125ミリ秒では、主旋律の /s/ は絶対フレーム100800、両声部の母音は106800から始まる。3解像度で各4本のWAVと再開状態が一致し、途中再合成12件も一致した。101.5ミリ秒の列は編集時の最寄りティックへの換算結果。指定が同じでも、整数ティックの刻みで発音時刻が変わる。

**端数フレーム**　fractional.wav の前半は元の子音、後半は125ミリ秒を指定した結果。音素の開始位置は整数ティックに限るため、最も近い長さは5996フレーム（約124.917ミリ秒）になる。両声部の母音は87491フレームから始まる。出力範囲は余韻込みで [19688, 168272)。各区間の長さを分数で加算し、絶対位置をフレームに換算するときに一度だけ丸める。ちょうど半分なら偶数を選ぶ。256区間の試験では区間ごとの丸めによる23フレームのずれを回避した。連続的なテンポ変化は対象外。

**変速点をまたぐ子音**　上の tempo-ab.wav では「sí」の /s/ の長さを100ミリ秒から125ミリ秒へ変えた。変速点は2832ティック、105600フレーム。母音の開始は両声部とも106800フレーム。下声のWAVは不変。変速例の出力範囲は [21000, 179280) で、最後の480フレームは余韻。ほかの表の時刻は通常の mixed.ostfp に対応する。

`--advance-ms` は正の十進数で指定し、`--advance-ticks` と併用しない。母音の開始から逆算し、指定した長さに最も近いフレーム位置の整数ティックを選ぶ。同じ差なら短い子音を選ぶ。0ティックへの丸め、直前の母音を消す指定は拒否する。onsets に実際の開始・終了フレーム、ティック数、フレーム数を返す。受け側は960 PPQの段階的なテンポ変更に対応する。

**子音を先行させる歌詞**　上の syllable.wav は「sí」と「su」、onset.wav は同じ「su」の /s/ が125ミリ秒と100ミリ秒の例を比較する。主旋律は /s/ と母音、下声は母音だけを発音する。両声部とも母音の開始は絶対フレーム108000。試験では主旋律の子音が102000から103200へ移動し、下声のPCMは両シンガーとも不変だった。

`--syllable` には共有ユニットID、表記、読み、s、母音の順で指定する。既存の /s/ を使い、下声に子音を追加しない。`--advance-ticks` は母音に何ティック先行するかを正の整数で指定する。省略時は元の時刻を保つ。長さを変える場合は直前に接する母音との境界だけを移し、前の母音が残らない指定は拒否する。時刻を変えた声部は全体を再合成する。

**編集後の差分合成**　この例で生成した混在言語のOSTFPから別名の候補を作る。最初に主旋律の4音目を上げ、次に両声部の末尾のフランス語を変更する。edits.wav は主旋律 extended、下声 compact のまま、編集前、0.5秒の無音、両編集後の順。全体の実効値をそろえている。

音程はノートIDとMIDI番号で指定する。母音の変更には共有ユニットID、表記、読み、IPAを明記する。言語と音素時刻は維持する。各声部に同じ単独母音が一つある場合に限り、置換先は a、i、u、e、o。両シンガーの音源が必要。変更音素の1440フレーム前から余韻までを置き換え、再開から置換開始までの一致を確認する。編集後に以前の保存音声を代用しない。編集の各段階で、全体合成とパッケージ内の8ファイルが一致した。

**途中からの合成**　`--frames START END` は曲頭からの絶対フレームで終端を含まない。例の part-0.wav と part-1.wav は193001に配置する。音源を指定しない場合は保存音声の同じ区間を返す。上表のとおり、休符中の開始位置から再開するには156000の音素直前の状態を復元し、余分に計算した部分を除く。音素の途中で状態を初期化しない。2配役、2声部、8区間の全32件で全体合成と一致した。

応答の contextPcm は合成した範囲、resumedAt は復元位置を示す。従来のファイルに resumeIndex がない場合は全体を合成して切り出す。別のシンガーの状態が混入した場合は、その声部だけ確認済みの保存音声に切り替える。編集後は新しい候補に結び直した状態を使う。

同じスコアの主旋律と下声で別々のシンガーを選ぶ参照例。比較用 WAV は上表の A、0.5秒の無音、B の順。両方のミックスで全体の実効値をそろえた。元のスコアに240ティックの休符を設け、120→60 BPM、先行子音、線形と段階式のピッチを維持した。各声部は絶対フレーム21000から231000フレームと余韻480フレーム。二つの配役で4本の再合成と保存PCMが一致した。

別経路で確認したパッケージの SHA-256 を渡す。出力名は未使用のものを選ぶ。exact は近似を拒否する。allow-approximation と比較用スクリプトは表の4件を許可し、元の記号、置換先、言語、発音区間を報告する。原文と時刻は維持する。音源がない場合や再合成に失敗した場合は選んだ声部とシンガーの保存音声だけを使う。未登録のシンガーは拒否する。判定は各声部の route と reason に出る。

## en

For separate release and onset control, use a positive cap with `--adaptive-split`. Each side takes the shortest candidate passing both difference bounds, testing 8/32 through 32/32 of the shared cap in steps of 1/32 rounded up. Both voices share the gain. Short runs follow the curvature rule. With `fadeMode` set to `adaptive-split`, read `fadeOutFrames` before the jump and `fadeInFrames` after it in place of `fadeFramesPerSide`. All 540 sine cases passed. In 123 cases at least one side was shorter than with adaptive-curvature.

For sharp slope changes on low notes, use a positive cap with `--adaptive-curvature`. Also bound the peak absolute second difference by the larger dry or fixed value. Keep the fixed width if two untouched samples cannot fit. The report sets `fadeMode` to `adaptive-curvature`. The phase table uses sine waves. Opposite phases still cancel. The longer fade may soften attacks, so existing modes remain available.

To retain more of an onset, add `--adaptive` with a positive cap. Try 2/8 through 8/8 of the capped width in eighths, rounded up. On each side, each stem and the mix must stay within the larger dry or fixed peak absolute first difference, including the first untouched sample. Use the shortest passing width, keeping fixed fades where windows could touch. With `fadeMode` adaptive, each jump reports the shared width in `fadeFramesPerSide`. The table measures the first 5 ms of the lead after resuming. Perceived naturalness remains untested.

**Loops and jumps.** The input transport.json lists 1–32 nonempty half-open host spans in playback order, up to 30 seconds total. Use 48000 Hz, the host targetPpq and signed score origin. Visits 3 and 4 replay the same passage from inside /s/. Each visit uses its own source range. The output transport.json records visit offsets, source routes and output hashes. Inspect route for stored fallback. The output starts at frame zero and spans 195106 frames in this plan.

FADE_FRAMES is 0–480 per side. Zero concatenates exact PCM. At a discontinuity the optional envelope uses gain (1 − cos(π i / N)) / 2 for i = 0 … N−1, measured away from each side of the cut. N is limited to half of each adjacent continuous run, rounded down. A one-frame run disables the fade. No overlap or time compression occurs. Splitting contiguous blocks does not change the result. Offline only, with no listening or DAW claim.

**Host placement.** ORIGIN is the signed host frame of score tick zero. Render the nonempty interval [START, END), with START ≥ 0 and at most 30 seconds. Use a new directory. HOST_PPQ controls only the editability report. Host positions are source frames plus ORIGIN, preserving the source tempo. No host tempo following or sample-rate conversion. The placed example spans four seconds. The excerpt starts inside /s/ and spans 7815 frames.

Place lead.wav, lower.wav and mix.wav at START. The mix is floor((lead + lower)/2). placement.json records hashes, output, overlap and each route. overlap.outputOffsetFrames is relative to the output file. Source ranges and checkpoint positions use the original clock. Phoneme and pitch host frames cover the whole score even for excerpts. Outside the stems the output is zero. An empty intersection has null overlap and route silence. With Python the receiver attempts verified synthesis for the overlap, otherwise it uses confirmed audio. Inspect each route for fallback. Use exact or allow-approximation as for the original receiver.

**Read-only preflight.** Run `inspect_ppq.mjs PACKAGE SHA256 TARGET_PPQ` with an independently trusted archive digest. A successful inspection returns JSON even when exactFixtureTicks is false. Check issues for the score path, sourceTicks, reduced signed targetTicks and applicable voice, event, unit, curve or note IDs. Values retain their authored origins. The first three rows occur in odd.ostfp. The fourth is added by the pitch test. Choose a multiple of requiredPpqMultiple within the supported PPQ bounds to represent the inspected fields exactly. verifiedStoredStems describes verified source audio only. Invalid pins and invalid targets fail without a report. No conversion or synthesis runs during inspection. Coverage is limited to the mixed fixture's authored fields.

**PPQ.** The mixed fixture generator accepts --ppq with an integer from 1 to 960000 (default 960). It scales the fixture's timeline, harmony, clips, notes, phoneme offsets including negative starts, and curve points before rendering. Nonintegral positions fail with a field path before writing. For example, the fractional fixture's tempo change at tick 1111 cannot be represented at 480 PPQ. This is a fixture generator only. The older transfer/1 probe stays at 960 PPQ.

At 125 ms, all three resolutions placed /s/ at frame 100800 and both vowels at 106800. All four WAVs and checkpoint sequences matched across resolutions before and after editing. Twelve resumed slices matched. The 101.5 ms columns show nearest-tick calculations only. Exact rescaling of authored ticks and quantization of a new millisecond edit are separate operations.

**Fractional frames.** For singing-transfer/2 at 960 PPQ, use 1–256 ordered steps at 1–1000 BPM. The receiver uses the decimal representation of each parsed BPM, accumulates rational frame offsets with BigInt and rounds absolute positions to nearest with ties to even. No tempo ramps. The 256-step test ended at frame 119831. Rounding individual durations would give 119808. Python and Node agreed at 12034 queried ticks across both fixtures.

In fractional.wav the first half uses the original /s/. The second requests 125 ms. Integer tick placement yields 5996 frames (124.917 ms) rather than 6000. Both vowels begin at frame 87491. This fixture spans [19688,168272) including the tail. Twelve resumed slices matched full renders across the pitch curve, consonant and tail.

**Tempo crossing.** In tempo-ab.wav the /s/ in sí lasts 100 then 125 ms. Tempo changes at tick 2832 (frame 105600). The vowel stays at frame 106800 in both voices. Both harmony WAVs remain unchanged. Only the tempo fixture uses [21000,179280) including 480 tail frames. The original mixed.ostfp bounds apply elsewhere.

Use a positive decimal `--advance-ms` instead of a simultaneous tick argument. Invert the absolute frame clock from the vowel onset. Choose the nearest integer tick by frame distance, preferring a shorter consonant on a tie. Reject zero-tick results and loss of the previous vowel. The onsets array reports actual startFrame, exclusive endFrame, ticks and frames per timed consonant. The independent receiver accepts step tempos at 960 PPQ. It derives shared PCM bounds from the note and phoneme gates.

**Consonant before the note.** Use `--syllable UNIT_ID TEXT READING s VOWEL` with an existing /s/ plus one vowel, keeping the language, note links and each part's authored consonant presence. A vowel-only part stays vowel-only. Optional `--advance-ticks N` sets the total positive lead in ticks. Moving the boundary requires a contiguous previous vowel with positive remaining duration. Timing changes require a full render of that part. With unchanged timing, the sender replaces the lead from frame 100560 and the lower part from 106560 for the sí → su edit.

syllable.wav compares sí and su. onset.wav compares 120 and 96 ticks of /s/ in su (125 and 100 ms at 60 BPM). The onset moved from frame 102000 to 103200. Both vowels still begin at 108000. Both lower WAVs stayed identical. All eight members matched fresh rendering at both stages, with eight resumed windows across two casts. These are timing and identity checks only.

**Editing.** The sender creates a separate candidate from this example's mixed package. Use a trusted input pin and a new output path. This bounded re-export builds a new manifest for the reference assets and does not preserve arbitrary package metadata. Both local singers are required. The note operation takes a note ID and MIDI pitch. The vowel operation takes a shared unit ID, text, reading and one replacement IPA vowel (a, i, u, e or o). Both voices must have one matching vowel event. Language and timing stay fixed. The phrase uses space-separated units.

The sender reprojects the prior score, checks dependencies, decisions, WAV, PCM and state bindings, then finds affected events. It resumes before the 1440-frame influence interval, checks the old prefix overlap and replaces the affected suffix including the tail. Unchanged stems can be reused. Missing indexes require fresh rendering. Invalid evidence or synthesis errors abort the edit. A new score digest and new state bindings accompany the result. All eight members matched independent full rendering at each step. With --against, edits.wav plays the original then both edits with the same extended/compact cast and a half-second gap.

**Range rendering.** Pass absolute integer frames as `--frames START END` with 21000 ≤ START < END ≤ 252480. Place the first output sample at START. END is exclusive. Invalid ranges fail before output. Without Python the receiver slices verified audio. With Python it restores the latest event checkpoint at or before START, or starts at the original origin before the first event. It includes 1440 frames of lookahead, limited by the body end, and keeps complete intersecting phones. It checks the echoed state and compares the returned crop with stored PCM. The table shows body context excluding the engine tail. The report gives contextPcm and resumedAt (null for a fresh start). All 32 windows matched full rendering across two casts, two voices and eight intervals.

Each render may include resumeIndex.points with eventId, frame and opaque base64 state. resumeIndex.sha256 covers the UTF-8 compact JSON array `[scoreSha256, engine.sha256, assetId, pcmSha256, capabilities.engineId, capabilities.range.stateFormat, [[eventId,frame,state],…]]` in event order. The trusted archive digest still applies. An absent index uses full rendering and cropping. A mismatched index selects verified stored audio for that voice only. The receiver uses only the index bound to the current score. The editor rebuilds that binding.

The example adds a 240-tick rest to the input. The preview plays A, 500 ms silence, then B at matched whole-mix RMS. Both casts reproduced all four saved stems exactly. Place each stem at frame 21000, with 231000 body frames and a 480-frame tail. Supply an independently trusted archive SHA-256 and unused output names.

The other asset assets/transfer.json holds the embedded engine identity, null bank and model, and one source request per voice. The original 0.1 projection preserves text, pronunciation, note links, timed IPA and pitch. Each renders entry holds singer, 0.2 capabilities, event decisions, assetId, WAV and PCM digests and diagnostics. The receiver derives the 0.2 render request from the projection and checked decisions. The asset key joins voice ID and singer with a dot. The two versions use separate readers. No in-place migration.

Use exact to reject substitutions. The preview and allow-approximation accept only the local table above. Each report lists event, language, original and requested IPA and frames. Check route and reason per voice. A failed reproduction or missing engine selects only the confirmed matching cast. An unknown singer is rejected.

## es

Para separar el final de una frase del ataque siguiente, use un límite positivo con `--adaptive-split`. Cada lado toma la menor duración que cumple ambos límites de diferencias, de 8/32 a 32/32 del máximo común en pasos de 1/32 redondeados hacia arriba. Las dos voces comparten la ganancia. Se mantiene la regla de curvatura para tramos cortos. Con `fadeMode` igual a `adaptive-split`, cada salto indica `fadeOutFrames` antes y `fadeInFrames` después en lugar de `fadeFramesPerSide`. Pasaron los 540 casos sinusoidales y en 123 se acortó al menos un lado respecto a adaptive-curvature.

Para limitar cambios bruscos de pendiente en graves, use un límite positivo con `--adaptive-curvature`. El máximo absoluto de la segunda diferencia tampoco debe superar el mayor valor entre la señal original y el fundido fijo. Se conserva la duración fija si no caben dos muestras intactas. El informe indica `adaptive-curvature` en `fadeMode`. La tabla de fases usa ondas sinusoidales. Se conserva la cancelación en oposición de fase. El ataque puede atenuarse más y los modos anteriores siguen disponibles.

Para conservar el ataque, use `--adaptive` con un límite positivo. Se prueban de 2/8 a 8/8 del límite en octavos, redondeando hacia arriba. En cada lado, para cada voz y la mezcla, la diferencia máxima absoluta entre muestras consecutivas no debe superar el mayor valor del original y del fundido fijo. Se elige la menor duración válida y se mantiene la fija si las ventanas pueden tocarse. Con `fadeMode` adaptive, `fadeFramesPerSide` indica la duración común en fotogramas. La tabla mide los primeros 5 ms de la voz principal tras el salto. No se evaluó la naturalidad.

**Bucles y saltos.** La entrada transport.json contiene de 1 a 32 intervalos del anfitrión en orden de reproducción, sin incluir el extremo final y con hasta 30 segundos en total. Las visitas 3 y 4 repiten el mismo pasaje desde la /s/. La salida transport.json registra posiciones, rutas y resúmenes. Consulte route para identificar audio guardado. FADE_FRAMES acepta de 0 a 480 fotogramas por lado. Con 0 se conserva el PCM. Con 96 se atenúan 2 ms a cada lado del salto mediante una curva de coseno, hasta la mitad de cada tramo continuo. No se acorta el audio ni se alteran las divisiones continuas. Prueba sin conexión, sin evaluación auditiva.

**Posición del audio.** ORIGIN indica el fotograma del anfitrión que corresponde al inicio del archivo y puede ser negativo. Seleccione un intervalo no vacío [START, END), desde cero o después y de hasta 30 segundos, y un directorio nuevo. Coloque lead.wav, lower.wav y mix.wav en START. El promedio se redondea hacia abajo. placement.json indica la intersección, la ruta y los tiempos absolutos del anfitrión. Fuera del audio se añade silencio. HOST_PPQ solo sirve para el diagnóstico. Se conserva el tempo original sin conversión de frecuencia de muestreo.

**Diagnóstico de solo lectura.** Ejecute `inspect_ppq.mjs PACKAGE SHA256 TARGET_PPQ` con el resumen verificado del archivo. Si exactFixtureTicks es falso, issues indica las rutas, los valores originales, las fracciones de destino y los identificadores. odd.ostfp presenta tres incidencias. La prueba de tono añade la cuarta. Elija un múltiplo de requiredPpqMultiple. verifiedStoredStems describe el audio original verificado. El diagnóstico no convierte ni sintetiza.

**Resolución.** --ppq especifica los pulsos por negra del ejemplo multilingüe. El valor predeterminado es 960. Si una posición original no cabe en pulsos enteros se indica la ruta y no se genera el archivo. Con 125 ms, la /s/ empieza en 100800 y las dos vocales en 106800. Coincidieron los cuatro WAV, los estados y doce tramos reanudados. La columna de 101,5 ms muestra solo el cálculo del pulso más cercano para una edición nueva.

**Fotogramas fraccionarios.** En fractional.wav se compara la /s/ original con una solicitud de 125 ms. El pulso entero más cercano da 5996 fotogramas (124,917 ms). Ambas vocales empiezan en 87491. El intervalo con cola es [19688,168272). Se acumulan fracciones y solo se redondea la posición absoluta, al entero par en caso de empate. En 256 tramos se evitó un desfase de 23 fotogramas. No se admiten rampas de tempo.

**Cambio de tempo.** tempo-ab.wav compara 100 y 125 ms de /s/ en «sí». El tempo cambia en el fotograma 105600 y ambas vocales empiezan en 106800. El intervalo de este ejemplo es [21000,179280), con 480 fotogramas de cola. Use un decimal positivo en `--advance-ms` sin `--advance-ticks`. Se elige el pulso entero más cercano en fotogramas y, en caso de empate, la consonante más corta. Se rechaza una duración nula o la eliminación de la vocal anterior. onsets informa de los tiempos efectivos. El receptor admite cambios escalonados de tempo a 960 PPQ.

**Consonante anticipada.** syllable.wav compara «sí» y «su». onset.wav compara 125 y 100 ms de /s/. Con `--syllable` indique ID, texto, lectura, s y vocal. La voz inferior conserva solo la vocal. El parámetro opcional `--advance-ticks` fija la anticipación total en pulsos de reloj positivos. Se desplaza el límite con la vocal anterior contigua sin eliminarla. La consonante pasó del fotograma 102000 al 103200. Ambas vocales siguen en 108000. Solo la voz con tiempos modificados se sintetiza por completo. Los dos WAV inferiores se conservaron.

**Edición.** Cree otro OSTFP a partir del ejemplo con ambos cantantes disponibles. Indique el ID de nota y el tono MIDI, o el ID compartido, texto, lectura y vocal IPA (a, i, u, e, o). Cada voz debe tener un único evento de esa vocal. Se conservan el idioma y los tiempos. Se comprueba el solapamiento y se sustituye desde 1440 fotogramas antes del cambio hasta la cola. Si falla la síntesis no se sustituye por audio anterior. Los ocho archivos coincidieron con la síntesis completa en cada paso. edits.wav compara antes y después con el mismo reparto.

**Síntesis parcial.** `--frames START END` usa fotogramas absolutos y excluye END. Coloque los dos WAV en START. El receptor recupera el estado anterior al fonema, incluye hasta 1440 fotogramas de anticipación y entrega solo el intervalo solicitado. contextPcm indica el tramo calculado y resumedAt el punto de reanudación. Sin índice se sintetiza todo y se recorta. Si el estado pertenece a otro cantante, solo esa voz usa el audio guardado. Sin motor se recortan las pistas verificadas. Los 32 intervalos coincidieron con la síntesis completa. Tras la edición se usa el índice vinculado al nuevo archivo.

El ejemplo añade un silencio de 240 ticks. La comparación reproduce A, 500 ms de silencio y B con el mismo nivel RMS. Las cuatro pistas coincidieron con la resíntesis. Cada pista comienza en el fotograma 21000 y contiene 231000 fotogramas más 480 de cola. Use un SHA-256 confirmado por separado y nombres nuevos.

exact rechaza sustituciones. La comparación y allow-approximation aceptan las cuatro aproximaciones de la tabla e indican evento, idioma, símbolos y tiempos. Se conservan la letra y los tiempos originales. Si falta el motor o falla la reproducción exacta, solo se utiliza el WAV verificado de esa voz y cantante. Un cantante desconocido se rechaza. Consulte route y reason por voz.

## zh

要分别保留尾音与起音，可在正数上限后加 `--adaptive-split`。跳转两侧分别从共同上限的 8/32 到 32/32，以 1/32 为步长向上取整，选择满足一阶和二阶差分限制的最短长度。两个声部共用增益。短区间遵循曲率模式的规则。当 `fadeMode` 为 `adaptive-split` 时，每次跳转记录跳转前的 `fadeOutFrames` 和跳转后的 `fadeInFrames`，取代 `fadeFramesPerSide`。540 个正弦波用例全部通过，其中 123 个用例至少一侧短于 adaptive-curvature。

低音波形斜率突变时，可在正数上限后加 `--adaptive-curvature`。二阶差分绝对值的峰值也不能超过原音与固定淡化两者中的较大值。无法留出两个未处理的采样点时保留固定长度。报告的 `fadeMode` 为 `adaptive-curvature`。相位表使用正弦波，保留反相抵消。起音可能减弱，仍可使用原有模式。

为保留起音，可在正数上限后加 `--adaptive`。从上限的 2/8 到 8/8，以 1/8 为步长向上取整。分别检查跳转两侧的两个声部及混音，相邻采样值之差的绝对值峰值不能超过原音和固定淡化两者中的较大值。选择符合条件的最短长度，窗口可能相接时保留固定长度。`fadeMode` 为 adaptive 时，`fadeFramesPerSide` 表示两侧及两声部共用的帧数。表中测量的是跳转后主唱前 5 毫秒的音量变化，尚未评估听感自然度。

**循环与跳转**　输入 transport.json 按播放顺序列出1至32个左闭右开的宿主区间，总长最多30秒。第3、4段都从 /s/ 中间开始播放同一片段。输出 transport.json 记录位置、音频来源和文件摘要。请查看 route 确认是否使用保存音频。FADE_FRAMES 每侧可取0至480帧。0保留原始 PCM，96表示在跳转前后各用2毫秒的余弦曲线淡出和淡入，上限为相邻连续区段各自长度的一半。不缩短时长，不改变连续分块边界。只验证了离线处理，未进行听感评估。

**音频定位**　ORIGIN 是源文件起点对应的宿主帧号，可为负数。请指定新目录及非空区间 [START, END)，START 不小于零，时长不超过30秒。将 lead.wav、lower.wav 和 mix.wav 均放在 START。混音取两声部的平均值并向下取整。placement.json 记录重叠区间、音频来源和宿主绝对帧号。超出音频范围的部分填充静音。HOST_PPQ 仅用于诊断，保留原始速度，不转换采样率。

**只读检查**　运行 `inspect_ppq.mjs PACKAGE SHA256 TARGET_PPQ`，传入单独确认的文件摘要。若 exactFixtureTicks 为 false，issues 会列出路径、原始拍点、换算后的分数和相关标识符。odd.ostfp 包含前三项，音高测试增加第四项。可选择 requiredPpqMultiple 的整数倍。verifiedStoredStems 只表示已验证的原始音频。检查不会转换或重新合成。

**分辨率**　--ppq 指定混合语言示例中每个四分音符的拍点数，默认960。若原始位置不能用整数拍点表示，程序会报告字段路径并停止输出。指定125毫秒时，/s/ 从第100800帧开始，两个声部的元音均从第106800帧开始。四个 WAV、恢复状态和十二个区间的合成结果均一致。101.5毫秒一栏仅展示新编辑时按最近整数拍点计算的结果。

**非整数帧**　fractional.wav 前半段使用原始 /s/，后半段指定125毫秒。按整数拍点定位后，最接近的长度为5996帧（约124.917毫秒）。两个声部的元音都从第87491帧开始。含尾音的范围为 [19688,168272)。以分数累加各段时长，只在转换绝对位置时取整，恰好半帧时选偶数。256段测试避免了逐段取整造成的23帧偏差。不支持连续变速。

**跨变速点的辅音**　tempo-ab.wav 比较「sí」中100和125毫秒的 /s/。速度在第105600帧变化，两个声部的元音都从第106800帧开始。此示例的区间为 [21000,179280)，包含480帧尾音。用正十进制数指定 `--advance-ms`，不能同时指定 `--advance-ticks`。按帧距离选取最近的整数拍点，距离相同时选较短的辅音。拒绝零长度或消除前一元音的操作。onsets 返回实际时刻和长度。接收端支持960 PPQ的阶梯变速。

**先行辅音**　syllable.wav 比较「sí」和「su」。onset.wav 比较「su」中125和100毫秒的 /s/。使用 `--syllable` 依次指定单元 ID、文本、读音、s 和元音。下声部仍只唱元音。可选的 `--advance-ticks` 用正整数指定提前的总拍点数。仅移动与前一个相邻元音的边界，必须保留该元音的有效时长。辅音从第102000帧移动到第103200帧。两个声部的元音仍从第108000帧开始。时刻改变的声部完整重新合成，两个下声部 WAV 保持不变。

**编辑**　使用本示例生成的混合语言文件，两个音源都需要可用。另存为新 OSTFP。指定音符 ID 和 MIDI 音高，或共享单元 ID、文本、读音和单个 IPA 元音（a、i、u、e、o）。两个声部必须各有一个对应元音事件。保留语言和时刻。核对重叠区间后，从变更前1440帧开始替换到尾音结束。合成失败时不会使用旧音频冒充编辑结果。每次编辑后，包内八个文件都与完整合成一致。edits.wav 使用相同歌手组合比较编辑前后。

**区间合成**　`--frames START END` 使用绝对帧号，包含 START，不含 END。两个 WAV 都从 START 放置。接收端恢复音素开始前的状态，向后预读最多1440帧，只输出指定区间。contextPcm 表示实际计算区间，resumedAt 表示恢复位置。旧文件没有索引时先完整合成再裁剪。如果状态来自另一歌手，仅该声部切换到已验证的保存音频。没有音源时直接裁剪保存音频。32个区间均与完整合成一致。编辑后使用与新文件绑定的索引。

示例在输入中加入240拍点的休止。试听文件按 A、静音500毫秒、B 的顺序播放，两段混音的整体有效值一致。四条音轨重新合成后均与保存的 PCM 一致。每条音轨从绝对帧21000开始，正文231000帧，尾音480帧。请使用独立确认的 SHA-256 和新输出文件名。

exact 拒绝近似发音。试听脚本与 allow-approximation 仅允许表中四项替换，并报告事件、语言、原始音素、替换音素和时间。歌词和时刻保持不变。音源缺失或重新合成失败时，仅使用对应声部和歌手的已验证 WAV。未知歌手会被拒绝。请逐声部查看 route 和 reason。

---

参照例のみ。実DAW、聴感、言語別の自然さ、実時間処理は未検証。

Repository example only. Real DAWs, listening quality, language fluency and realtime untested.

Solo ejemplo. Sin pruebas en DAW real, de escucha, fluidez lingüística ni tiempo real.

仅为示例。未验证真实 DAW、听感、各语言自然度或实时运行。
