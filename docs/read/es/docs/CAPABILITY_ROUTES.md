# OSTF SDK · Capability routes

[![English](../../../images/nav/lang-en.svg)](../../en/docs/CAPABILITY_ROUTES.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/CAPABILITY_ROUTES.md) [![Español](../../../images/nav/lang-es.svg)](CAPABILITY_ROUTES.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/CAPABILITY_ROUTES.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../CAPABILITY_ROUTES.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

<a id="en"></a>
## English

24 measurements reused, 14 recomputed. All 38 matched fresh calculations on three OSTFP fixtures. No speed benchmark, DSP graph render or DAW.

For the melody in [this Lite score](../../../../examples/sdk/note-window/phrase.ostfl), do note gates survive strict conversion through Core? The local probe finds two routes and compares ordered IDs, clip IDs, complete gates, pitch and optional velocity. Six windows match the authored fixture on Windows x64, Python 3.12.14, SDK 1.1.27. Both paths share expansion code. A separate exact timing evaluator matched both routes on two new scores across 18 windows (36 comparisons). A shared one-tick error was detected on both routes. All 72 checkpoints matched. Injected faults were localized at three stages, including an error hidden by later processing. Review only. No listening or DAW tests.

<a id="ja"></a>
## 日本語

OSTFP 3例で24件を再利用し14件を再計算。全38件がキャッシュなしの結果と一致。速度・DSP グラフ全体・実 DAW は未検証。

コード進行・旋律・曲の区間を扱う OSTF Lite の[旋律例](../../../../examples/sdk/note-window/phrase.ostfl)で、Core を往復しても音の開始と終了が保たれるかを調べる。順序、音符とクリップの ID、音の全長、音高、任意のベロシティを比較する。Windows x64、Python 3.12.14、SDK 1.1.27 で6区間が既存の期待値と一致。両経路は展開処理を共有する。別に実装した時刻評価器で新規2曲の18区間を検証し、36比較すべて一致。両経路に注入した1 tick の誤差も検出した。試聴と実 DAW は未検証。

<a id="es"></a>
## Español

Se reutilizaron 24 mediciones y se recalcularon 14. Las 38 coincidieron con el cálculo sin caché en tres ejemplos OSTFP. Sin pruebas de velocidad, renderizado DSP completo ni DAW.

¿Se conservan los inicios y finales de las notas de [esta melodía Lite](../../../../examples/sdk/note-window/phrase.ostfl) tras pasar por Core? Se comparan el orden, los identificadores de nota y clip, los límites completos, la altura y la velocidad opcional. Las seis ventanas coinciden con los datos esperados en Windows x64, Python 3.12.14 y SDK 1.1.27. Las rutas comparten la expansión. Un evaluador independiente verificó 18 ventanas de dos piezas nuevas (36 coincidencias) y detectó un error de un tick introducido en ambas rutas. Coincidieron los 72 controles. Se localizaron fallos inyectados en tres etapas, incluso un error ocultado después. Solo revisión. Sin pruebas auditivas ni de DAW.

<a id="zh"></a>
## 简体中文

3个 OSTFP 示例中复用了24项测量并重算14项。全部38项均与无缓存计算一致。未测试速度、完整 DSP 图渲染或实际 DAW。

将[这段 Lite 旋律](../../../../examples/sdk/note-window/phrase.ostfl)转换成 Core 再转回，音符起止时间是否保留？工具比较顺序、音符与片段 ID、完整起止时间、音高及可选力度。在 Windows x64、Python 3.12.14、SDK 1.1.27 上，六个区间均符合预设值。两条路径共用展开逻辑，独立时间评估器在两首新曲的18个区间内完成36次比较，结果全部一致，并检出了两条路径中人为加入的一个 tick 的误差。72处检查均一致，定位了三个阶段的注入错误，包括后续处理掩盖的错误。仅供审查，未进行试听或实际 DAW 测试。

### PowerShell · local-note-routes/1

```powershell
$env:PYTHONPATH = "sdk/python/src"
python tools/capability_routes.py
python -B tools/check_route_timing.py
python -B tools/compare_route_timing.py
python -B -m unittest discover -s tools -p "test_*route*.py" -v
python tools/check_lite_note_window.py sdk/python/src
```

```text
Lite 1.0.0 ────────────────────────────────────► Lite note window
     └─ expand ► Core 5.4.0 ─ strict collapse ► Lite note window
                    [3600, 4320) @ 960 PPQ  →  60, 67, 64
```

### 設計案と既存契約の境界

2026-12-21、develop の f9041911e33599cda699340e044f358cf7f9ef6b を調査。以下は開発ツールの設計案。規格、公開 API、[C ABI](../../../../sdk/abi/README.es.md)、配布単位は変更しない。既存の音符図が表すゲートの意味も変わらない。

| 既存の根拠 | 再利用と不足点 |
|---|---|
| [機能カタログ](../../../../sdk/features/README.es.md)・[配布範囲](../../../../sdk/FEATURES.tsv) | OS、ホスト、成熟度は配布証拠。実行可能性、既知の問題、性能、未実装部分は別に管理し、未測定をゼロにしない。 |
| [Python](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py)・[TypeScript](../../../../sdk/typescript/src/implementation-profile.ts) | Implementation Profile 1.0.0 の claim、offer、依存、制約を再利用。自己申告から処理方向や実行権限は決まらない。既存の offer 判定で unknown となる条件を合格扱いしない。今回はローカルで指定した関数だけを実測する。 |
| [Lite 変換](../../../../sdk/python/src/ostf_sdk/_lite.py)・[区間読み取り](../../../../sdk/python/src/ostf_sdk/_lite_note_window.py) | 変換先は 5.4.0。6.0.0 専用の core-note-window へ直結しない。厳密な逆変換に失敗したら停止し、損失を伴う投影に切り替えない。 |
| [既存の期待値](../../../../sdk/fixtures/lite-note-window.json)・[試験](../../../../tools/test_capability_routes.py) | 区間の境界、同時発音、空区間を再利用。期待値と測定値を別に保つ。独立した時刻計算を追加。継続評価には別の未使用曲も必要。 |

### Phase 2 · lite-timing/1 → lite-timing/2

[7/8](../../../../sdk/fixtures/routes-seven.ostfl) · [5/16](../../../../sdk/fixtures/routes-five.ostfl) · [Evaluator](../../../../tools/lite_timing_oracle.py) · [Report](../../../../tools/check_route_timing.py) · [Tests](../../../../tools/test_route_timing.py)

評価器は SDK に依存せず、Lite 1.0.0 の規定から小節長を 3840 × 拍子の分子 ÷ 分母、音符の位置と長さを四分音符単位 × 960 で計算する。対象は既知の試験入力。一般のスキーマ検証や外部データの読み込みには使わない。7/8 の休み2小節の直後は 6720 tick、最後の1 tick の音は [10079, 10080)。5/16 の2小節目の終端は 2400 tick。空区間、重複音、同時発音、入力順、明示・省略したベロシティも照合する。

実行例の JSON は入力と実装宣言の SHA-256、対象区間、経路間の一致、独立判定を分けて記録する。差異があれば findings に操作列、期待行、観測行を返し、終了値を 1 にする。テストでは両経路の開始を 2400 から 2401 に変え、経路同士が一致していても双方の誤りを検出した。これは意図的な故障注入であり、実際の SDK 障害ではない。今回の2曲は以後、既知の回帰用データとして扱う。

### Phase 3 · lite-timing/2

[診断ツール](../../../../tools/check_route_timing.py)は原本から求めた期待行を、直接読み取りの1段と、Core 展開・Lite 逆変換・区間読み取りの3段で照合する。18区間 × 4段の72か所が一致した。36件の最終結果はこの72件に含まれる。判定範囲は選択区間と交差する旋律の音符行に限る。

[故障注入試験](../../../../tools/test_route_timing.py)では各段に 1 tick の遅れを入れた。展開後だけ開始が 2401 tick となり、後段で 2400 tick に戻った場合も、firstDivergence は lite.expand、finalMatches は true、区間の passed は false になる。記録するのは最初に観測した差で、根本原因は未確定。candidate は確認箇所を示すルールベースの提案。時刻差には音符 ID、クリップ ID、期待 tick、観測値から期待値を引いた差を添える。音符数の違いから補正量は推定しない。自動適用は行わない。

### 2026-12-22 · lite-timing/3 · local-timing-comparison/1

[比較例](../../../../tools/compare_route_timing.py) · [故障注入と比較の試験](../../../../tools/test_route_comparison.py)

診断時は処理実行、出力制限、評価を区別する。SDK 例外や読み取りエラーでは当該経路を止めて、予定経路、失敗した操作、入力の SHA-256、取得済みなら出力の SHA-256、エラーコードを failures に返す。例外本文を含めない。先行する差分を残し、他の経路は続行する。失敗した経路は比較数に含めず、経路間の一致は null とする。通常の probe は例外を呼び出し側へ返す。

比較例は2曲の原本バイト列と18区間を一度だけ取得し、同じ条件で2回実行する。両経路の音符開始を 1 tick 遅らせた合成基準と変更していない SDK を比べると、12区間で差が消え、空の6区間は変わらない。実際の SDK 不具合や修正効果を示す測定ではない。

| decision | 条件 |
|---|---|
| reject | 候補に不一致または失敗が残る |
| incomplete-baseline | 候補が全件一致し、基準側に未完の経路がある |
| no-measured-gain | 両者が全件一致する |
| review | 基準側の比較が完了し、差がすべて解消した |

信頼済みのローカル関数だけを同一プロセスで比較する。結果は標準出力の JSON。比較単体では保存しない。履歴への保存は下記の専用コマンドを使う。プロセス異常終了の監視と自動採用は未実装。公開 API・ABI は変更しない。

### local-route-history/1 · [CLI](../../../../tools/route_history.py) · [Tests](../../../../tools/test_route_history.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
$record = python -B tools/route_history.py save regression | ConvertFrom-Json
python -B tools/route_history.py list --decision reject
python -B tools/route_history.py replay $record.id
```

| save | baseline → candidate | decision |
|---|---|---|
| recovery | synthetic +1 tick → SDK | review |
| regression | SDK → synthetic +1 tick | reject |
| control | SDK → SDK | no-measured-gain |
| interrupted | synthetic SDK refusal → SDK | incomplete-baseline |

実測では4件を別々に保存し、別プロセスで比較レポート全体が4件とも再現した。reject で絞ると regression だけが残る。reproduced は却下や中断も含めて判定を再現できたことを示す。製品の性能向上や採用許可を意味しない。

保存先は Git 管理外の `artifacts/route-history/<SHA-256>.json`。各記録に UTC 時刻、調査元コミット、比較の方向、実装宣言、Python 実行環境、SDK と評価ツールの Python ソース、入力のハッシュと対象区間、測定レポートを結び付ける。コミットは来歴用。無関係な文書変更では失効しない。未コミットのソースもファイル単位で照合する。署名やソース自体のバックアップは含まない。

list の contextMatches は現在の条件との一致のみを示す。replay は登録済みの実験だけを現行コードで実行し、条件の相違や結果の不一致で失敗する。ファイル名と内容の照合は破損検出用であり、作成者の証明には使えない。信頼済みのローカル記録に限定する。保存には同一ファイルシステムでのハードリンクが必要。SDK の例外を模した interrupted はプロセス停止試験ではない。

### local-route-priorities/1 · [CLI](../../../../tools/route_priorities.py) · [Tests](../../../../tools/test_route_priorities.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
foreach ($case in "recovery", "regression", "control", "interrupted") {
    python -B tools/route_history.py save $case
}
python -B tools/route_priorities.py
```

保存済みなら最後の集計だけを実行できる。各実験を一度再実行し、現行の条件と実測レポートが一致した履歴だけを使う。重複保存、条件の変更、読めない記録、再現できない結果は excluded に分ける。未確認の実験は missing に示す。欠落、破損、結果の不一致があれば終了値は 1。終了値 0 は集計の完了を示し、候補の採用を許可しない。

候補の確認順 candidateReview と基準側の中断 baselineFailures を独立に決める。各列では実行・評価を妨げる失敗を先に置き、次に異なる入力の数、最初の差として観測した音符数の多い順とする。同順位は操作 ID、段階、項目、実験の処理名で整列する。優先順位は確認用の規則で、音楽的な重大度や根本原因は推定しない。

対象は 960 PPQ の旋律のみ。同じ処理・操作・段階・項目について、入力の SHA-256、クリップ ID、音符 ID が一致すれば、別経路や重複区間でも1件とする。音符を特定できない例外や行数の違いは入力単位で数える。異なる入力が2つ以上で recurrent が true になる。同じ曲の異なるバイト表現は別入力として扱う。

4実験を再現し、除外と欠落は0件。合成した開始時刻の遅れは2曲で確認し、区間ごとの最初の差に現れた音符は重複を除いて6件。影響した全音符数は未測定。6件とも同じ差が解消した対照記録を recoveryRecord で参照できた。基準側の合成した SDK.RESOURCE_LIMIT は2入力で確認した。実際の SDK 障害を示す結果ではない。

### local-cross-check/1 · [CLI](../../../../tools/check_route_core.py) · [Tests](../../../../tools/test_route_core.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B tools/check_route_core.py
python -B tools/check_route_core.py --inject
python -B tools/check_core_midi_event_window.py sdk/python/src
```

[Core 6.0 のスコア](../../../../examples/sdk/score-expression/hold-the-d.ostf) の1クリップと[既存の試験条件](../../../../sdk/fixtures/core-midi-event-window.json)を使う。Lite の展開先 5.4.0 からの変換は行わない。どちらも 960 PPQ のソース時刻で評価する。

音符の全長と MIDI の発生点を別々に原本から計算する。例えば [5800, 6000) には 3840 から 7680 まで続く音符が重なる。直前の 5760 のベンドは区間内に発生したメッセージには含めない。MIDI の時刻・順序・内容を照合し、対象が明示された場合に限り targetNoteId で音符の開始・終了と結び付ける。ここで扱う参照は区間内に対象音符がある例だけ。どちらかの読み取りが SDK 例外なら links は null。

通常実行で9区間の延べ MIDI 13行、音符7行、参照2件が一致した。--inject は Lite の開始と Core MIDI の発生点をメモリ上で 1 tick 遅らせる。差を検出するため終了値 1 が期待される。実行失敗、対象スコア数、最初の差として現れたイベント数の順に確認する。元の Core スコアは1曲と数え、入力を変えた試験条件は別の事例として扱う。機能横断の再実行には次の専用コマンドを使う。実機の再生や音質は評価していない。

### local-cross-history/1 · [CLI](../../../../tools/route_cross_history.py) · [Tests](../../../../tools/test_route_cross_history.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
$pair = python -B tools/route_cross_history.py save | ConvertFrom-Json
python -B tools/route_cross_history.py list
python -B tools/route_cross_history.py replay $pair.id
```

通常実行と 1 tick の合成遅延を一組にして、Git 管理外の `artifacts/route-cross-history/<SHA-256>.json` に保存する。既存の Lite 履歴は別に保つ。実装、実行環境、入力、評価器、優先順位の計算を照合する。list の contextMatches は条件の一致だけを示す。replay は同じ2実験を再計測し、両レポート全体が一致した場合にだけ再現済みと判定する。記録は署名されておらず、信頼済みのローカル入力に限る。

通常実行の失敗、比較件数の欠落、想定外の差がある場合は確認案を出さない。今回の実測では通常側が合格し、合成側で遅延を検出した。別プロセスで再現した後に次の2規則を使い、入力ハッシュ、区間、対象 ID、観測 tick と期待 tick を返した。

| 対象 | 確認する計算 | 区間で最初に差が出た事例 |
|---|---|---|
| Lite 音符 | セクション開始に四分音符単位の正確な位置を加え、音符の全長を保つ | 6件 |
| Core MIDI | クリップ開始に符号付きの相対 tick を加え、順序・値・対象 ID を保つ | 5件 |

例として expr.soft は合成側の 3841 tick に対し、期待値は 3840 tick。各条件は個別の回帰試験用で、一律の時刻補正は行わない。AI による生成、コード変更、採用処理は含まない。

### local-route-holdout/1 · [CLI](../../../../tools/check_route_holdout.py) · [Tests](../../../../tools/test_route_holdout.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
$pair = python -B tools/route_cross_history.py save | ConvertFrom-Json
python -B tools/check_route_holdout.py $pair.id
```

前回の2規則を再現してから、提案に使わなかったスコアで試す。入力のバイト列と、空白・キー順を正規化した JSON を照合して重複を拒否する。編曲や移調による類似性は判定しない。今回使った2曲は次回から既知の回帰用データとして扱う。

| 入力 | PPQ | 合成したずれ（tick、入力順） | 再計算後の開始 tick |
|---|---:|---|---|
| [3/8 拍子の応答フレーズ .ostfl](../../../../sdk/fixtures/routes-three.ostfl) | 960 | +3, −2, 0, +5 | 4880, 4320, 4880, 6000 |
| [ピッチベンド .ostf](../../../../examples/sdk/pitch-bend-audition.ostf) | 480 | −4, 0, +2 | 480, 720, 960 |

例として3小節の休みの後、四分音符の7/12だけ遅れて始まる音は 4320 + 560 = 4880 tick。Core はクリップ開始と符号付き相対 tick を足す。一律に 1 tick 引く処理は両曲で不一致。各規則では音符の終了・音高・ベロシティ、メッセージの値・対象 ID・順序を含む全7行が手書きの期待値と一致した。読み取り後の開始時刻だけをメモリ上で変えた試験で、欠落した行の復元や実際の音質改善は検証していない。

### local-route-boundaries/1 · [CLI](../../../../tools/check_route_boundaries.py) · [Tests](../../../../tools/test_route_boundaries.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
$pair = python -B tools/route_cross_history.py save | ConvertFrom-Json
python -B tools/check_route_boundaries.py $pair.id
```

時刻試験を再実行した同じ2曲で、SDK の通常抽出、意図的に境界を誤った抽出、全件データからの再抽出を比較する。期待する行と順序は区間ごとに手書きで指定した。故障注入では開始だけを見て左端を除外し右端を含める。例えば MIDI の [480, 720) で件数が1件のまま bend-up が抜けて bend-down が混入しても識別できる。Lite の [5360, 5760) は 4880 に始まった音符を全長のまま保持する。

| 対象 | 区間数 | 故障注入で差が出た区間 | 延べ欠落 | 延べ混入 | 再抽出後の一致 |
|---|---:|---:|---:|---:|---:|
| Lite · 960 PPQ | 8 | 6 | 6 | 3 | 8 |
| Core MIDI · 480 PPQ | 8 | 5 | 3 | 4 | 8 |

通常の SDK 抽出は16区間すべて一致した。補正候補は検証済みの全件データに限定し、未知の ID、重複、順序変更、値の変更があるときは作らない。候補の全行を再照合し、時刻以外の退行も却下する。原本に存在しない行は復元しない。スコアへの書き込みや採用は行わない。

### local-route-partitions/2 · [CLI](../../../../tools/check_route_partitions.py) · [Tests](../../../../tools/test_route_partitions.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B tools/check_route_partitions.py
```

各曲で端点を含む9地点を選び、36区間の SDK 出力を原本から別に求めた期待値と比較する。確認済みの読み取り結果を再利用し、内側7地点の分割有無を組み合わせる。各128通りに分割なしの対照1件を含む。Lite は指定地点のみ、Core は全8 tick を対象とする。

| スコア | 区切り候補（tick） | 単純連結の不一致 | ID 結合の一致 |
|---|---|---:|---:|
| [6/8 拍子の呼びかけ .ostfl](../../../../sdk/fixtures/routes-six.ostfl) | 320, 321, 1919, 1920, 2880, 2881, 3360 | 120 | 128 |
| [同じ高さの2音 .ostf](../../../../examples/sdk/stacked-notes.ostf) | 1, 2, 3, 4, 5, 6, 7 | 124 | 128 |

境界をまたぐ音符は各区間に全長で現れる。別区間で同じ ID と内容を持つ音符を一度だけ残し、原本の順に戻す。高さの同じ別 ID は残す。MIDI メッセージの重複は拒否する。Core の tick 3 では2音とも鳴っているが、ポリフォニック・キープレッシャーの対象は first-a のみ。結合後に見えなくなる片側の欠落と対象の取り違えは、区間ごとの照合で検出する。単純連結の不一致は比較用の実験であり SDK の不具合を示さない。

#### 区間を結合する前の改訂照合

ByteSequence.capture で原本を固定し、identify で取得した SHA-256 とバイト数、呼び出し側の改訂 ID、対象のスコア・トラック・クリップ、PPQ、半開区間を記録する。Lite は旋律全体、Core は指定した1クリップを扱う。全区間を要求元の条件と照合してから読み取り結果を展開する。全区間が同じ古い改訂でも拒否する。

2曲の各7地点で片側だけを入れ替えた。原本が同一で改訂 ID のみ異なる14件、改訂 ID とバイト数が同じで題名の大文字・小文字だけが異なる14件をすべて拒否した。別試験で Core のポリフォニック・キープレッシャーをメモリ上で32から33に変更。変更を含まない区間でも旧原本の結果は混用せず、両側を再取得して33を確認した。

改訂 ID は試験用の明示ラベルで、ホストの実改訂を自動取得しない。信頼済みのメモリ内キャッシュに限定する。単独スコアの一致だけでは OSTFP の素材、Expression、DSP の依存関係まで保証できない。

### local-route-dependencies/1 · [CLI](../../../../tools/check_route_dependencies.py) · [Tests](../../../../tools/test_route_dependencies.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B tools/check_route_dependencies.py
```

パッケージの検査には SDK 1.1.27 の inspect_ostfp と inspect_native_ostfp_candidate を使う。対象はローカルに揃った3例。スコア・文書・素材の参照を検査してから、版、プロジェクト ID、解析の識別子、全メンバーのパスと SHA-256 を照合する。ZIP 原本の識別子は別に保持する。再圧縮しても各メンバーが同じなら、メンバーだけを使う解析を再利用できる。補足文書やマニフェストの書式変更でも失効する保守的な判定で、次の試験で一部の解析だけ依存範囲を絞る。

| プロジェクト | スコアを保ったまま別々に変更した内容 | 再利用不可 | 再圧縮のみ |
|---|---|---:|---|
| [Expression 1.4.0 .ostfp](../../../../examples/5.4/03-musical-expression.ostfp) | Expression レーンの先頭値 | 1 | 再利用可 |
| [Portable DSP 1.4.0 .ostfp](../../../../examples/5.4/04-portable-dsp.ostfp) | ゲイン、音声、FIR 係数 | 3 | 再利用可 |
| [音声リージョン 2.0.0 .ostfp](../../../../examples/sdk/portable-gain-audio-region.ostfp) | ゲイン、音声 | 2 | 再利用可 |

表の版は OSTFP の版。変更はメモリ上で行い、音声を変えたときは Production の素材参照、DSP の productionSha256、マニフェストを更新する。古い参照のままの試験入力は拒否された。

唯一の音源 WAV の全チャンネルを符号付き16ビット整数で読み、サンプル値の二乗和を測定した。1.4.0 は48,000サンプルで 1610355789200 から 1610355790143、2.0.0 は1,508サンプルで 69114560000 から 69114600001 に変化。いずれも再計測値がキャッシュなしの計算と一致した。これは素材変更の検出試験で、聴感やエフェクト処理後の品質を評価していない。

### local-route-selective/1 · [CLI](../../../../tools/check_route_selective.py) · [Tests](../../../../tools/test_route_selective.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B tools/check_route_selective.py
```

上記の3プロジェクトで、パッケージ全体を検査してから、版・プロジェクト ID・解析名と版・解析別の入力を照合する。メモリ上の信頼済み結果に限定し、参照が壊れていれば再利用前に停止する。

| 測定 | 照合する入力 |
|---|---|
| テンポの範囲 | スコア全体 |
| Expression の各レーンの点の値域 | Expression 文書のパスと内容 |
| 原音のサンプル数と二乗和 | 音声素材の ID・パス・内容 |
| 単一ゲインを掛けた二乗和 | 原音の入力識別情報、先頭グラフと先頭ノードの ID、ゲイン値、DSP 文書 ID |
| FIR 係数 | カーネル、素材との対応、係数ファイルのパスと内容 |
| 全メンバー一覧の識別値 | 各メンバーのパスと内容 |

3件の再圧縮と6件の変更で、解析38件のうち24件を再利用、14件を再計算した。検証用に別途全件を計算し、結果が一致した。ゲイン、FIR 係数の順に変更した場合も原音の再デコードを省けた。Expression の中間点だけを変更した場合は値域が変わらなくても再計算した。

原音の二乗和にゲインの二乗を掛けた試算を、各サンプルに直接ゲインを掛けてから二乗した合計と比較した。丸め・クリッピング・他ノード・自動化は含まない。解析ごとに計算量が異なるため、再利用件数から処理時間の短縮率は求められない。

### Phase 1 の実装範囲

[実行ツール](../../../../tools/capability_routes.py) の Adapter に操作 ID、offer、claim、モジュール版、操作、入出力の形式と版、信頼済み関数を登録する。単一 claim、依存なし、追加の数値制約なしに限定。重複を拒否し、完全一致する辺を操作 ID 順に最大3段、同じ操作は1回まで探索する。外部の宣言からコードを読み込まない。

各経路は同じ原本バイト列から開始する。各段は最大 1 MiB、SDK のイベント予算は 4096。レポートには実装版、宣言の SHA-256、制約、区間、各段の入出力型と SHA-256、結果行を含める。行は音符 ID、クリップ ID、開始 tick、終了 tick、MIDI 音高、ベロシティまたは null の順。半開区間と交差する音符の端は切らない。経路不足や SDK エラーは例外で停止、不一致は agree=false と終了値 1。一致は採用権限を与えない。隔離、時間制限、再試行、永続化は未実装。

### 長期ロードマップ（提案）

1. **登録・実行**　スコア、プロジェクト、MIDI、作編曲、楽譜・MusicXML、歌声、解析・ピッチ、分離、DSP、Tools、ミックス、マスタリング、AI を同じ登録方式で追加する。次に時計、単位、対象 ID、改訂、依存の同一性と損失条件を明記し、条件分岐と再試行は副作用と冪等性を宣言した処理に限定する。
2. **相互検証**　別実装で作った未使用の曲と独立した評価器を用意する。評価器の実装系統、入力、基準版、環境、測定条件を固定し、共有コードがある結果を区別する。精度、聴感・自然さ、時間、メモリ、安定性、互換性を個別に判定し、必須項目の欠測や悪化で採用を止める。
3. **フィードバック**　失敗した段、再現入力の識別子、期待値と観測値、影響範囲、頻度、重大度、関連機能を記録する。原因仮説と確定原因を区別し、再現可能な問題を担当機能へ返す。
4. **候補生成**　ルール、探索、AI は変更候補と根拠、適用条件、費用上限、復元方法を提示する。訓練・探索用データと留保評価用データを分離する。
5. **隔離実験と回帰防止**　原本を読み取り専用にし、外部入力とプラグインを権限制限した別プロセスで扱う。時間・メモリ・試行数を制限し、異常終了時は候補を破棄する。API、ABI、プロジェクト往復を既存利用側で確認し、採用前に復元も試験する。
6. **継続改善**　実験 ID、親版、入力、評価器、成功・失敗、適用条件、承認、復元先を追記保存する。低リスクのパラメータ変更は許可範囲内、コード・アルゴリズム変更はレビュー後、API・ABI 変更は互換性審査と明示承認後に限定する。採用後の退行時は直前の検証済み版に戻し、再試行予算の終了で停止する。
7. **外部連携**　既存の OSTF Tools の版付き提案と能力交渉を通じて外部ホストにも開く。製品別アダプターは利用側に置く。独立したホストの実測を得るまで対応を表明しない。
