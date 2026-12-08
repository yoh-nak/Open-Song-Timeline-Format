# Music Generation Engine 設計案

[![English](images/nav/lang-en.svg)](MUSIC_GENERATION_ENGINE.md) [![日本語](images/nav/lang-ja.svg)](MUSIC_GENERATION_ENGINE.ja.md) [![Español](images/nav/lang-es.svg)](MUSIC_GENERATION_ENGINE.es.md) [![简体中文](images/nav/lang-zh.svg)](MUSIC_GENERATION_ENGINE.zh.md)

**方向性承認済み**。初期実装はdevelopで利用できます。Portable DSPの開発と並行する設計資料です。最初の利用場面は、ネット接続なしで空いた4小節にコード進行を提案し、開発者が同じ候補表示と適用処理を外部AIにも使うことです。

承認された最初のSDK実装では、TypeScript／JavaScriptとPythonで単体Core 6.0.0に対する4小節のコード進行をオフライン生成できます。呼び出し側のProviderにも同じ候補検証を使い、確認用の別Coreを作れます。既存OSTFPでは、ZIPとCore両方の同一性を確認し、対応するProduction Sessionの参照を更新して添付素材を保持できます。実AI接続は後続の開発対象です。 [オフライン和声のAPIと実行例](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## 現在の設計と追加範囲

| 領域 | 実装・規格の現状 | 追加の必要性とコスト |
| --- | --- | --- |
| Coreの楽曲データ | `ppq` が時間単位を定め、`timeline` がセクション・テンポ・拍子・調号を持つ。`harmony.chords[]` と `harmony.scales[]` は時刻付き。演奏ノートは `tracks[].clips[].notes[]` にあり、ノートの開始位置はクリップ内のTick。 | コード案は既存Coreに収まる。初期の変換・検証は小規模。譜面対訳や伴奏ノートは別の領域。 |
| Generative Music | 6.0の1.2.0は入力コンテキスト、要求、エンジンとOffer、候補・評価・採用を結ぶ。TypeScriptとPythonには結合やアクティブコンテキストの検査があり、草案Note候補には差分検証がある。 | 候補を計算するオフライン実装と、和声だけを対象にした差分検証を追加する。中規模。 |
| Generation Exchange・AI接続 | 既存のExchange 1.1は要求・ジョブ・候補・キャンセルを実バイトで照合する。AI接続草案とSDKアダプターはスコープ付きの依頼や再接続・照会を扱う。 | 外部プロバイダー用アダプターで候補を共通の検証に渡す。現行1.1と6.0のアーティファクトを混同しない。6.0用の外部交換を要する場合は別の版結合と相互運用検証が必要。中〜大規模。 |
| Analysis | Audio Modelの解析レコード・仮説・素材結合をSDKが検査する。PCM比較や独立WAVツールのピーク・RMS測定もある。 | 生成が任意で使うテンポ・キーなどの推定は別の解析機能。初期の生成はCoreで明示された拍子と指定された調を使う。初期コストなし。 |
| Portable DSP | 独立C++ランタイムは音声バッファを処理する。OSTFPのグラフを実行するTypeScript/Python SDKは対応ノードを操作別に宣言する。 | コード生成とのビルド依存は不要。将来プレビューする際はホスト側で発音・処理を接続する。 |
| Validator・Converter | Validatorは構造・参照・意味の検証範囲を報告する。Converterは変換したバイトと損失を扱う。 | Validatorの既存チェックを再利用し、和声の変更境界だけは生成候補の検証で確かめる。採用後のMIDIやMusicXML出力は既存Converterの対応操作に委ねる。中規模。 |

[OverviewのGeneration](OVERVIEW.ja.md#generation) · [OSTF 6.0規格](../spec/6.0/SPECIFICATION.md) · [版の対応表](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [SDK対応範囲](SDK_COVERAGE_PLAN.md) · [C++ Portable DSP](../sdk/portable-dsp/README.md)

## アーキテクチャと依存関係

```mermaid
flowchart LR
    UI["DAW / アプリ / SDK利用者"] --> Req["Generation Request + 固定した入力"]
    Req --> P{"Generation Provider"}
    P --> Local["オフライン Music Generation Engine"]
    P --> AI["外部AIアダプター"]
    P --> Other["第三者プロバイダー"]
    Offline["Harmony → Melody / Bass / Rhythm → Phrase"] --> Local
    An["Analysis Engine・任意の観測"] -. 参照データ .-> Req
    Local --> Candidate["Generation Candidate / 結果のバイト識別"]
    AI --> Candidate
    Other --> Candidate
    Candidate --> Check["Validator + 要求・範囲・鮮度の照合"]
    Check --> Host["ホストの明示的な採用処理とUndo"]
    Host --> Data["Core / OSTFP"]
    Data --> Preview["ホストのプレビュー・レンダリング"]
    DSP["独立 Portable DSP"] --> Preview
```

Coreが楽曲データを所有し、プロバイダーは候補を返します。SDKの保存処理はホストの権限で実行し、候補の検証と採用を別操作にします。Pureな生成モジュールの依存はCoreのデータ型、クロック、検証ユーティリティです。Exchange、AI認証、外部解析、DSP、プラグイン形式の依存はアプリ側のアダプターに置きます。

## 既存のOSTF 6.0に統合する方法

| 欲しい情報 | 既存形式での対応 | 追加案 |
| --- | --- | --- |
| Generation Request・Context | Generative Music `requests[]` と `contexts[]`。要求は `baseContextId` に結び、`scope.target`、`readContext`、`protected` を区別する。 | SDKの入力型でリクエストを実行しやすくする。範囲はSource TickとPPQを明示する。 |
| Generation Result・History | `candidates[]` が入出力Contextと実成果を参照し、`adoptions[]` が採否を記録する。Exchangeのジョブ履歴は通信状態。Coreにも依存・処理を記録する任意の `generation` がある。 | SDKの結果型から保存境界で既存候補に写像する。Coreの `generation` に同じ履歴を重複保存する必要はない。 |
| Harmony Context・Constraints | `conditioning` が固定したCoreを参照し、`constraints[]` が必須と希望を区別する。調号、タイムラインのスケール、コードは別のデータ。 | 初期APIでは調を明示。既存スケールや調号と矛盾する場合は診断を返す。エンジン間で共有する型付き条件が必要と確認できた時点で、バージョン付きの特徴・パラメーター資源を提案する。 |
| Generator Identifier・Engine Version、Seed・Metadata | `engines[].engine` の `id` と `version`、`requests[].reproducibility.seed`、候補の出所・評価。 | エンジンの実装・ルール・設定の識別を保持する。固定レシピはseedを要求しない。乱数を導入する段階でそのエンジンのPRNGと再現条件を記録する。 |

最初の候補は `symbolic` の `score-data`。確定スコアに入るのは既存仕様の `harmony.chords[]` の行です。`root: {step, alter}` と `intervals` を組にし、`id`、`start`、`duration`、`label` を持たせます。コードの追加だけでMIDIノートもオーディオも自動生成しません。既存の和声を残し、保護範囲や選択外の変更、同一ID、古い編集元は拒否します。

初期のNote向け草案APIは、1トラックの既存クリップ内でノート差分だけを許可し、Coreルートの変更を拒否します。和声の差分は専用の検証が必要です。和声を対象にしたGenerative Musicのポインターと時間範囲の組み合わせ、結果の選択の解決、パッケージの従属pin更新は、実パッケージを使って検証してから対応を宣言します。

初期提案はCore・OSTFP・固定スキーマを変更しません。外部へ保存する共通の調・終止条件が既存の条件資源で表現しきれない場合は、実例と損失表を付けて拡張を提案します。既存文書はそのまま読め、対応しない実装は未知の必須条件を合格にできません。5.4のExchange 1.1互換経路は正規の対応文書・固定バイトを使います。6.0のプロジェクトをバージョン文字列だけで変換しません。

## SDKモジュールとAPIの案

最初はTypeScript/JavaScriptとPythonで同じ振る舞いを揃えます。現行の公開命名に合わせた候補名です。既存の `createGenerationExchangeAiAdapter` は外部接続の側に置きます。

| 操作 | 提案API | 振る舞い |
| --- | --- | --- |
| 対応条件を知る | `GenerationProvider.describeCapabilities()` / `describe_capabilities()` | ローカルにも同じOffer判定を使う。名前だけで対応判定をしない。 |
| 和声を生成する | `generateHarmony(request, provider, limits)` / `generate_harmony(...)` | 固定したベース、Typed Harmony Request、上限から候補または診断を返す。プレビューがファイルや現在の曲を変更しない。 |
| 候補を検証する | `verifyHarmonyCandidate(base, request, candidate, limits)` / `verify_harmony_candidate(...)` | 入力・結果識別、選択、拍境界、コード、変更範囲、保護条件を同じ検証器で照合する。 |
| 曲へ適用する | 既存ホストの編集トランザクションを拡張 | 検証結果に加え現行リビジョンを再確認し、確定の単位をUndoに記録する。SDK内の候補が直接DAWを更新しない。 |

プロバイダーは、要求と読み取り専用コンテキストを受け取り、候補・非対応・取消・失敗を結果として返します。ホストが選択・注入するため、第三者が独自実装を利用できます。オフラインと外部でエンジン、経路、遅延、キャンセル受付のタイミングは異なります。候補の型、検証、保護範囲、採用時の鮮度判定は共有します。通信の切断と候補の取消確定も別状態のまま扱います。

## オフラインHarmony Generatorの最小実装

1. 明示的なメジャーキー、固定の4/4、連続4小節、1候補、既存コードのない区間から始める。拍子変更、曖昧なコンテキスト、未知の必須条件には診断を返す。テンポを変更しない。
2. 音階の度数で固定進行 `I–IV–V–I` を指定し、音名と三和音の半音間隔に変換する。後にルール、確率重み、パターンライブラリ、音楽文法、既存パターンの組み替えをProvider内で追加できるようにする。規格は内部選択アルゴリズムを固定しない。
3. Cメジャー、PPQ 960、開始0なら、`C–F–G–C` を開始 `0 / 3840 / 7680 / 11520`、各 `3840` Tickで提案する。結果を表示し、採用時に実ファイルを検証してリロードする。ここに示した数値は計画上の試験値。
4. パターン選択に乱数を追加する場合だけ、seedの既定値・表現、選択順とバージョン、上限を候補のメタデータに結ぶ。異なるProviderの結果が同じになることは前提にしない。

任意の `ending` には、主和音で終わる `tonic`、第5度で終わる `dominant`、下属和音から主和音に進む `plagal` を指定できます。内蔵Providerの `plagal` はCメジャーでC・Am・F・C、AナチュラルマイナーでAm・F・Dm・Amです。どちらの実行例でも `--plagal-ending` を試せます。SDKは内蔵・外部どちらの候補も生成時と適用時に照合し、指定と合わなければ `SDK.INVALID_STRUCTURE` を返します。省略時、内蔵の進行は従来どおりCメジャーでC・F・G・Cです。外部Providerは調内の任意の度数で終えられます。

2つの `offline-harmony` の実行例に `--harmonic-minor --dominant-ending` を付けると、Aの和声的短音階でAm・F・Bdim・Eを生成します。自然短音階では最後がEmです。第7音がGからG♯に上がり、Eの三和音が半音間隔 [0, 4, 7] になります。APIではリクエストに `mode: "harmonic-minor"` を指定します。スコアの短調のKeyは保持し、交差するHarmony Scaleがあれば [0, 2, 3, 5, 7, 8, 11] と照合します。外部Providerも同じモードを受け取り、増三和音のIIIや減三和音のviiを含む度数を返せます。Coreへの保存には従来の候補検証を通します。

```mermaid
flowchart LR
    A["A 自然短音階 · G"] --> B["Em · E G B"]
    C["A 和声的短音階 · G♯"] --> D["E · E G♯ B"]
```

`seed` に0〜4,294,967,295の整数を指定すると、同じ終止形の候補から再現可能な進行を選べます。Cメジャーの `--plagal-ending --seed 4` ではC・Dm・F・Cになります。シード付きの内蔵レシピはエンジン版 `2` を返します。独自Providerにもシードが渡り、採用用のCoreを作るときにも同じシードかを照合します。採用したコードは従来のCoreのフィールドに保存されます。

<a name="local-harmony-provider"></a>

## 別プロセスからコード進行の候補を受け取る

JavaScriptとPythonの両方のホストから、同じローカルPythonワーカーを呼び出せます。SDKが読み取り専用のHarmonyコンテキストを作り、アプリが調、モード、終止先、PPQとSource Tickを別プロセスに送ります。元スコア、その識別情報、保護範囲はホスト内で管理します。別プロセスは照合用ID、エンジンIDと版、4小節分の音階の度数を返します。

```mermaid
flowchart LR
    Context["HarmonyGenerationContext"] --> Host["JavaScript / Python app"]
    Host -->|"JSON · stdin"| Worker["Python worker"]
    Worker -->|"4 degrees · stdout"| Host
    Host -->|"HarmonyProviderResult"| Sdk["generateHarmony → materializeHarmonyCandidate"]
    Sdk --> Core["Core"]
```

```sh
node examples/sdk/local-harmony-provider.mjs /path/to/python
python examples/sdk/local-harmony-provider.py
python examples/sdk/test_local_harmony_provider.py
```

この例のメッセージ版1は、ローカル連携例で使います。各ストリームは4 KiB、待ち時間は3秒に制限します。結果は既存のHarmony検証に通し、別のCoreを作ります。Windowsでは両ホストがSource Tick 0・3840・7680・11520にC・F・Dm・Gを生成し、Coreの全バイトが一致しました。返信IDの相違、終止先の不一致、出力超過、タイムアウトは両方で拒否しました。

両ホストの実行例に `--harmonic-minor --waltz --seed 9` を付けられます。ワーカーは和声的短音階と小節長2880 Tickを受け取り、第7度を含む4つの度数をエンジン版3として返します。両ホストはSource Tick 0・2880・5760・8640にAm・Bdim・G♯dim・Eを保存し、CoreのSHA-256が一致します。

既存のProvider契約を再利用する小規模な工程です。CoreとGeneration Exchangeのスキーマは現行のまま利用できます。ジョブの受付や取消はGeneration Exchangeで扱います。外部モデルとの接続には、別途スコープ、承認、処理中の状態管理が必要です。 [JavaScript host](../examples/sdk/local-harmony-provider.mjs) · [Python host](../examples/sdk/local-harmony-provider.py) · [Worker](../examples/sdk/local-harmony-worker.py)

どちらのホストにも `--seed 9` を付けると、シードをワーカーに渡せます。このワーカーのシード付きレシピはC・Dm・F・Gを返します。両ホストがシード、エンジン版、コードの位置、Coreのハッシュを表示します。JSONにシードが入るのは指定した場合です。

いずれのホストも `--waltz --seed 9` を付けると、固定3/4で実行できます。960 PPQでワーカーに `ticksPerBar: 2880` が渡り、両ホストが0・2880・5760・8640の位置にC・Dm・F・Gを持つ同一のCoreを生成します。

`--meter-context --six-eight` を指定すると、ローカルワーカーへの通信形式が版2になり、`context.meter: "6/8"` が届きます。960 PPQで `--waltz` を指定すると、`ticksPerBar: 2880` のまま `"3/4"` を渡します。ワーカーは拍子に応じて進行を選べます。`--meter-context` を省略すると従来の通信形式を使い、既存ワーカーに同じフィールドを渡します。同梱のワーカーでは両方の通信形式で同じCoreが得られます。

<a name="audition-generated-harmony"></a>

## 生成したコード進行をPortable DSPで試聴する

アプリが候補を採用したCoreからコードのルートと半音間隔を読み、試聴用の音高を割り当てます。テンポごとの長さを分数のまま積算して、Source Tickを整数のサンプル位置に変換します。Portable DSPは受け取った発音リストから3ボイスのWAVを作ります。

```mermaid
flowchart LR
    Harmony["Harmony Provider"] --> Core["採用後のCore · harmony.chords"]
    Core --> App["試聴アプリ · Source Tick → サンプルフレーム"]
    App --> Program["JSON · note-on / note-off"]
    Program --> DSP["独立Portable DSP · 3ボイス"]
    DSP --> WAV["PCM16 WAV"]
```

```sh
python examples/sdk/preview-generated-harmony.py cadence.json
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py \
  /path/to/libportable_dsp_c.so cadence.json cadence.wav --voice-pool 3 4096 --block-frames 4096
```

Windowsの試験では120 BPM、PPQ 960、48 kHzで、C・F・G・Cがフレーム0・96,000・192,000・288,000に始まりました。各コードの終わりには2,400フレームのリリースを確保しています。8秒のステレオWAVは処理単位を257と4,096に変えても全バイトが一致しました。

2小節目の途中で90 BPMへ変える例は `python examples/sdk/preview-generated-harmony.py slower.json --tempo-change 5760 90` です。コードの開始位置は0・96,000・208,000・336,000フレームで、WAVは464,000フレームになります。コード境界がサンプルの間に来る場合は書き出しを拒否します。

`python examples/sdk/preview-generated-harmony.py plagal.json --ending plagal` でC・Am・F・Cを試聴できます。別の出力名で `--mode minor` を加えるとAm・F・Dm・Amになります。どちらのJSONも上のPortable DSPコマンドでWAVにできます。48 kHzで8秒のステレオPCM16となり、257と4,096フレームの処理単位で全バイトが一致しました。第5度で終える進行は `--ending dominant` で選べます。

`python examples/sdk/preview-generated-harmony.py waltz.json --waltz --tempo-change 4320 90` で、3/4の第2小節の途中で120 BPMから90 BPMに変わる例を作れます。同じ独立WAVレンダラーに `waltz.json` を渡します。48 kHzでコードの開始フレームは0・72000・156000・252000、全体は348000フレーム（7.25秒）のステレオです。Windowsで257と4096フレームの処理単位を比べ、WAVが全バイト一致しました。

<a name="first-melody-generator"></a>

## Melody Generatorの最初の設計案

アプリで既存のメロディートラックと空のクリップを1つずつ選びます。依頼に元スコアの識別、4/4の小節先頭のSource Tick、基準となるMIDI音高を含めます。最初は小節全体を覆う構成音付きの三和音が1つある場合を扱い、指定の音域でルート・第3音・第5音・第3音を四分音符にします。

例では `lead` の `lead-clip` を選びます。クリップの先頭はSource Tick 3360、生成する小節の先頭は3840です。`notes[].start` を書くときはクリップの先頭を引きます。

| Source Tick | クリップ内のTick | MIDI音高 |
| ---: | ---: | ---: |
| 3840 | 480 | 60 |
| 4800 | 1440 | 64 |
| 5760 | 2400 | 67 |
| 6720 | 3360 | 64 |

選択したクリップの空の `notes` に4ノートだけを追加する案です。伴奏トラック、コード、Key、クリップの位置を保持します。適用前に元バイトの識別、ノートID、音高、小節とクリップの境界を再確認します。メロディーの既存ノートと重なる場合、保護範囲、解決していないTakeやClip Choiceは拒否します。依頼にベロシティーが省略されていれば `velocity` も省略します。

既存のCoreノート読取とバイト保持のJSON編集を再利用できます。草案のGeneration Note範囲の検証は、パッケージ候補のトラックと時間範囲を確認します。最初のローカル実装ではクリップを指定し、変更をノート追加に絞ります。現行スキーマで表現でき、両言語と共有試験を合わせた作業規模は中です。

手作業で作った出力はCore Validatorと両SDKのノート読取を通過しました。この範囲のMelody APIをTypeScript／JavaScriptとPythonに実装し、同じ位置と音高を生成・照合して確認用Coreを返せるようにしました。 [Coreのサンプル](../examples/sdk/melody-clip.ostf)

ミキサー経路と添付ファイルがある既存OSTFPにも候補を反映できます。元OSTFPと内蔵スコアを照合し、添付ファイルとミキサー経路を保持した別のOSTFPを作ります。実行例では `lead-clip` に4音を追加し、`lead-mixer` から `master` までの既存の経路を保持します。 [OSTFPの実行例](../examples/sdk/melody-routing.ostfp)

Melodyも、既存のクリップと構造化された1つの三和音で1小節を覆うとき、固定3/4に対応します。JavaScriptまたはPythonの `offline-melody` の例に `--waltz` を付けます。960 PPQで小節はSource Tick 2880、クリップは2400から始まります。ド・ミ・ソの開始位置は2880・3840・4800で、クリップ内では480・1440・2400です。Providerには `beatsPerBar: 3`（Pythonは `beats_per_bar`）が渡り、3つの音高の選択を返します。項目がない場合は4拍です。

<a name="first-bass-generator"></a>

## Bass Generatorの最初の設計案

アプリはトラックと空のクリップをIDで指定し、4/4の小節先頭のSource TickとMIDIのルート音を渡します。Coreではベースを `melodic` トラックのノートとして保持します。どのトラックをベースに使うかは、アプリのアレンジで選びます。

最初のパターンはルートの二分音符、コードに記録された第5音の四分音符、ルートの四分音符です。PPQが480でクリップが1680に始まるとき、曲全体で読む位置とクリップに書くTickは次のようになります。

| Source Tickの範囲 | クリップ内の開始Tick | 長さ（Tick） | MIDI音高 |
| --- | ---: | ---: | ---: |
| 1920–2880 | 240 | 960 | 36 |
| 2880–3360 | 1200 | 480 | 43 |
| 3360–3840 | 1680 | 480 | 36 |

Melodyと共通のCore検査で、元のスコア、範囲、ノートID、既存の演奏との重なりを照合できます。外部Providerは同じ3枠でルートか第5音を選べる設計です。別のリズムやOSTFPへの採用は後続です。手作業で作った例を両SDKで読み直し、リードトラックの保持を確認しました。Core Validatorは入力と作例の両方を受理しました。両SDKと共有試験を合わせた作業規模は中です。 [Bass用のCore入力](../examples/sdk/bass-clip.ostf)

TypeScript／JavaScriptとPythonで、このパターンを単体Coreに生成・適用できるようにしました。同じ入力から生成したCoreはバイト単位で一致し、内蔵Providerと任意のProviderの両方を検証しています。

固定3/4は、両言語の `offline-bass` の例に `--waltz` を付けて試せます。480 PPQの例ではルートがSource Tick 1440から2400、第5音が2400から2880です。クリップ内の開始位置は240と1200です。独自Providerには3拍の指定が渡り、2つの音高インデックスを返します。

<a name="first-rhythm-generator"></a>

## Rhythm Generatorの最初の設計案

既存の `drum` トラックと空のクリップをIDで指定します。トラックの `drumKitId` が参照するキットから、キック、スネア、クローズド・ハイハット用の異なるSound Slot IDをアプリが指定します。表示名やMIDI割り当ては表示や書き出しに使えます。

最初の4/4パターンは1・3拍目にキック、2・4拍目にスネア、八分音符ごとにハイハットを置きます。異なるスロットは同時に鳴らせます。PPQは480、クリップ先頭はTick 1680、小節先頭はTick 1920です。長さ120 Tickの各ノートを `notes` に書き、音色の参照に `soundSlotId` を使います。

```text
     1   &   2   &   3   &   4   &
bd   ×   ·   ·   ·   ×   ·   ·   ·
sd   ·   ·   ×   ·   ·   ·   ×   ·
hh   ×   ×   ×   ×   ×   ×   ×   ×
```

手作業で作った例を両SDKで読み、同時に始まるノートを含む12件が一致しました。Core Validatorは入力と出力を受理しました。生成器は元バイトと範囲の検査を再利用し、キット内の所属、拍の等分、同じスロットの二重発音を追加で確認します。この範囲は既存のCoreで表現できます。両SDKと共有試験の実装規模は中です。 [リズム用のCore入力](../examples/sdk/rhythm-clip.ostf)

TypeScript／JavaScriptとPythonにこのRhythmを実装しました。内蔵Providerが出力する12イベントとCoreのバイト列は両SDKで一致します。独自Providerも同じグリッド上で発音位置とスロットを指定できます。

固定3/4では八分音符の位置が6つです。内蔵Rhythmは第1・第3拍にキック、第2拍にスネア、八分音符ごとにクローズドハイハットを置き、計9打です。`offline-rhythm` の例に `--waltz` を指定できます。独自Providerは位置0〜5に重複なしで最大18打を返せます。

<a name="first-phrase-generator"></a>

## Phrase Generatorの最初の設計案

どちらの `offline-phrase` 例も `--mixed-meter` を付けると、4/4のイントロに続く6/8の1小節に、メロディー2音、ベース2音、ドラム8打を生成します。480 PPQでは3パートともSource Tick 1920に始まり、Tick 3360の3/4への切り替わりが小節の終点です。有効な拍子の開始位置を起点に小節境界を求め、選んだ小節の途中に拍子変更があれば処理を止めます。

同じ4/4小節で、異なる3つのトラックのMelody・Bass・Rhythmクリップを選びます。例は既存のCの三和音と3スロットのドラムキットを使い、オフラインで生成できます。3候補とも元のCoreと曲中の同じ小節を参照します。

適用時は各候補を同じ元Coreに照合します。その後、クリップごとの先頭位置を使い、3つの `notes` 配列を反映した別のCoreを作ります。ホストは返されたCoreを一つの編集として扱えます。元バイトが古い、対象が重複する、またはパートが不正な場合には適用全体を止めます。

| パート | クリップ先頭Tick | 保存上の最初のTick | イベント数 |
| --- | ---: | ---: | ---: |
| Melody | 1680 | 240 | 4 |
| Bass | 1440 | 480 | 3 |
| Rhythm | 1440 | 480 | 12 |

組み合わせた作例を両SDKで開き、Source Tick 1920からリード4音、ベース3音、ドラム12打を読み出しました。Core Validatorは入力と作例を受理しています。既存のパート別の検証を再利用し、共通の識別と一括出力を追加する中規模の工程です。両SDKで、同じ候補をルーティングのみのProductionがあるOSTFPへまとめて反映できます。既存のOSTFP編集経路を再利用し、3本のルーティングと添付ファイルを保持します。外部Providerとの通信は後続です。 [Phrase用のCore入力](../examples/sdk/phrase-clips.ostf) [OSTFPサンプル](../examples/sdk/phrase-routing.ostfp)

`offline-phrase` の両言語の例に `--waltz --existing-project` を付けると、ルーティング付きの3/4サンプルを使います。両SDKが同じ6219バイトのOSTFPを再読込し、マスターへの3ルートと添付ファイルを保持しました。 [ルーティング付き3/4プロジェクト](../examples/sdk/phrase-routing-waltz.ostfp)

どちらの言語でも `--output-project reviewed.ostfp` を追加すると、生成したプロジェクトを未使用のパスに書き出せます。次の例では、第2小節をPCM24で試聴します。試聴WAVは梱包済みスコアのノートを使い、OSTFPには制作ルーティングと添付ファイルも含まれます。

```sh
python examples/sdk/offline-phrase.py --waltz --existing-project --output-project reviewed.ostfp
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY reviewed.ostfp audio/second-bar.wav --start-bar 2 --bars 1 --drum-cues --sample-bits 24
```

TypeScript／JavaScriptとPythonで、3候補を生成し一つのCoreに反映できるようにしました。実行例の2,891バイトは両SDKで一致し、不正なパート、古い入力、出力の容量超過で適用全体を止めることを検証しました。

<a name="sequence-two-phrase-bars"></a>

### 2小節のアレンジを順番に生成する

アプリはCの小節を3つの空クリップに生成してメモリ内で検証し、そのCoreを次の入力として、Fの小節を別の3つの空クリップに生成します。両工程で既存の1小節用APIを使い、両方が成功してから完成したCoreを標準出力に書きます。2小節目の対象クリップが無効なら、Coreを出力する前に止まります。

```sh
node examples/sdk/offline-phrase-sequence.mjs
python examples/sdk/offline-phrase-sequence.py
```

PPQ 480では1小節が1,920 Source Tickです。2小節目のリードクリップは1,680から始まるため、最初のノートをクリップ内のTick 240に保存し、曲全体ではSource Tick 1,920に鳴ります。各小節にリード4音、ベース3音、ドラム12打が入ります。 [Core](../examples/sdk/phrase-two-bars.ostf) · [JavaScript](../examples/sdk/offline-phrase-sequence.mjs) · [Python](../examples/sdk/offline-phrase-sequence.py)

<a name="audition-generated-phrase"></a>

### メロディーとベースを試聴する

試聴アプリがメロディーとベースのノートをSource Tickで読み、サンプルフレームに変換して、独立Portable DSPの2ボイスに渡します。112 BPMでは位置を分数で求めてから48 kHzの最寄りのフレームに丸め、ちょうど中間なら偶数側を選びます。2小節目は102,857フレームから始まり、WAVは205,714フレームのステレオPCM16です。

```sh
python examples/sdk/offline-phrase-sequence.py > phrase.ostf
python examples/sdk/preview-generated-phrase.py phrase.ostf phrase.json
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py \
  /path/to/libportable_dsp_c.so phrase.json phrase.wav --voice-pool 2 4096 --block-frames 4096
```

## ロードマップとテスト

| 段階 | 到達条件 | コスト |
| --- | --- | --- |
| A 現状調査 | 規格・台帳・SDKの既存能力を対応表に記録する。 | 小。実施済み。 |
| B・C・D 設計と整合 | Provider境界、生成・検証・採用の分離、和声選択のワイヤ適合、JSON損失と互換性をレビューする。 | 中。この文書が提案。ワイヤ適合の実証は後続。 |
| E 最小実装 | NodeとPythonでネット接続なしの同一Fixtureを実行する。既存Coreへ保存、再読込、検証する。本文・API索引・4言語例を更新する。 | 中。承認後。 |
| 外部プロバイダー | 同じ要求・結果で偽ProviderとローカルProviderを比較。古い基準、改変候補、未承認の範囲、取消後の遅着を検証する。6.0用Exchangeの必要性を実証する。 | 中〜大。 |
| Melody・Bass・Rhythm・Phrase | Melodyはノート選択、Bassは和声と低音域、Rhythmはドラムキットと拍グリッド。Phraseは各パートを別々に検証し、複数パートを一つの採用で整合させる。代理コード、ボイシング、変拍子は段階的に追加する。 | 中〜大。操作ごとに分割。 |

共有試験は別PPQ、異名同音の綴り、開始位置、端点、既存コードとの重なり、保護範囲、ID衝突、整数上限、必須条件の非対応、失敗時の入力保持を含めます。正しいコードでも選択外や他トラックを変更した候補は失敗にします。単体ビルド・既存SDKの互換性、Converter/Validator既存試験、APIとサンプルのリンクを回帰確認します。

今回の調査では、6.0の空スコアのコピーに上記4コードを手作業で追加した。両SDKの既存Validatorが診断0件、同一SHA-256（09360225a9acaa24809b59e77fa3af65c1ad1a03293c1f3edf7bc09fb352d7a3）を返した。これはCoreの表現を確認した結果。Providerの実行、和声選択、パッケージ採用は後続の検証対象。

## Overviewへの掲載案

Generation欄に「同じ依頼から、PC内の生成器または外部AIが候補を返す。初期開発対象は4小節のコード進行。採用したコードはCoreの和声に保存する」と載せます。図のPortable DSP欄は音声信号処理、Generation欄は素材候補、Analysis欄は任意の観測として接続します。実装前は設計案と明記し、エンジンの実行範囲が実証できた時点でSDKの対応表を加えます。

<a id="generation-bar-numbering"></a>

## 生成位置と小節番号

生成の開始位置は0を基準にしたSource Tickで指定します。4/4で480 PPQなら、最初の2小節の先頭は0と1920です。`timeline.barOrigin` を1に設定すると、画面に出す小節番号が変わります。Harmony・Melody・Bass・Rhythm・Phraseの保存後も、生成位置と小節番号の設定は保持されます。

Harmonyは固定3/4にも対応します。Source Tick 0にある拍子から1小節の長さを計算します。SDKをインストールし、`node examples/sdk/offline-harmony.mjs --waltz` または `python examples/sdk/offline-harmony.py --waltz` を実行できます。960 PPQの例では、保存したプロジェクトを開き直すと、0・2880・5760・8640にC・F・G・Cが並びます。

`--six-eight` では6/8の拍子を保持し、八分音符6つ分にコードを1つ置きます。960 PPQのコード位置は3/4の例と同じです。BassとPhraseの単体Coreの例にも `--six-eight` を指定できます。480 PPQでは、ルート音はSource Tick 1440、第5音は2160に始まり、それぞれ720 tick続きます。Phraseはメロディー2音・ベース2音・ドラム8打です。

`offline-harmony` の両言語の例に `--mixed-meter` を指定すると、480 PPQで4/4のイントロに続く6/8の4小節にコードを生成します。OSTFPを開き直すとSource Tick 1920・3360・4800・6240にC・F・G・Cが並び、それぞれ1440 Tick続きます。次の3/4は選択範囲の終端であるTick 7680から始まります。選択した4小節は同じ拍子の区間内に収まる必要があります。

`offline-melody` を `--six-eight` で実行します。960 PPQでは、Providerは1440 tickの枠を2つ受け取り、それぞれの和音構成音を選びます。

| ノート | Source Tickの開始 | Source Tickの終了 |
| --- | ---: | ---: |
| ド · ルート | 2880 | 4320 |
| ソ · 第5音 | 4320 | 5760 |

Rhythmの実行例では `--six-eight` を指定できます。6/8では八分音符の位置0でキック、3でスネアを鳴らし、ハイハットは6か所すべてに置きます。480 PPQの例ではキックがSource Tick 1440、スネアが2160です。Providerには `meter: "6/8"` が渡ります。

HarmonyProviderには固定拍子を `meter`（`"3/4"`、`"4/4"`、`"6/8"`）で渡します。たとえば960 PPQでは3/4も6/8も1小節2880 tickなので、Providerは `meter` を読んで拍子を区別します。旧SDKの候補では `meter` を省略できます。値がある候補は適用時に元スコアの拍子と照合します。

C・F・G・Cと四分音符のテンポをそろえて、拍のまとまりを聞き比べられます。`--waltz --meter-clicks` または `--six-eight --meter-clicks` でJSONを作り、独立レンダラーに `--voice-pool 4 4096` を指定します。120 BPM、48 kHzでは1小節が72000フレームです。小節内のクリックは3/4で0・24000・48000、6/8で0・36000。どちらも小節頭を強くしています。


| 八分音符の位置 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 3/4 | **●** | · | ● | · | ● | · |
| 6/8 | **●** | · | · | ● | · | · |

`offline-phrase` の両言語の例に `--waltz` を付けると、固定3/4の1小節を作ります。480 PPQでは3パートがSource Tick 1440に始まり、メロディー3音、ベース2音、ドラム9打が一度に保存されます。スコアだけを含むOSTFPを編集して開き直す検証でも、同じCoreを得ました。

両言語の2小節生成例に `examples/sdk/phrase-two-bars-waltz.ostf` を渡すと、固定3/4の2小節を生成します。コードCとFの開始位置はSource Tick 0と1440。表示用の小節番号を保持し、メロディー6音、ベース4音、ドラム18打を保存します。音程のある2パートを48 kHzで試聴すると、第2小節は77143フレームから始まり、全体は154286フレームのステレオです。独立レンダラーでは257・4096フレームの処理単位でWAVが全バイト一致しました。 [3/4 Core](../examples/sdk/phrase-two-bars-waltz.ostf)

2小節の6/8を試聴するには、生成例に `examples/sdk/phrase-two-bars-six-eight.ostf` を渡し、試聴例に `--drum-cues` を指定します。四分音符120 BPM・48 kHzでは、リードとベースが0・36000・72000・108000フレームで同時に鳴ります。2小節でリード4音、ベース4音、ドラム16打です。独立レンダラーが出力した3秒のステレオWAVは、処理単位257と4096フレームで全バイト一致しました。 [6/8 Core](../examples/sdk/phrase-two-bars-six-eight.ostf)

<a id="audition-three-parts-with-drums"></a>

### ドラムを含む3パートを試聴する

`preview-generated-phrase.py` に `--drum-cues` を付け、独立レンダラーに `--voice-pool 4 4096` を指定します。試聴アプリは `bd` に55 Hz、`sd` に180 Hz、`hh` に1600 Hzの確認音を割り当てます。Coreでは各打音が引き続きSound Slot IDを参照します。3/4の2小節ではメロディー6音、ベース4音、ドラムの確認音18打を再生し、処理単位257と4096のWAVが全バイト一致しました。 [Preview script](../examples/sdk/preview-generated-phrase.py)

<a name="compose-four-bars-offline"></a>

## コード進行から4小節をオフラインで編曲する

3/4のテンプレートには3トラックに空のクリップが4つずつあります。Harmonyでコードを4つ生成して新しいCoreに反映し、各コードのルートとSource TickをMelody・Bass・Rhythmへ渡します。4小節すべての範囲とクリップを照合してからCoreを書き出します。

```mermaid
flowchart LR
    Template["Core · 空のクリップ"] --> Harmony["コードを生成して照合"]
    Harmony --> Phrase["各コードにPhraseを適用"]
    Phrase --> Core["Core · 編曲した4小節"]
```

```sh
node examples/sdk/compose-offline.mjs > composed.ostf
python examples/sdk/compose-offline.py --seed 4 --ending plagal > seeded.ostf
```

既定はC・F・G・Cです。`--seed 4 --ending plagal` ではC・Dm・F・Cになります。保存結果にはメロディー12音、ベース8音、ドラム36打が入ります。 [テンプレートのCore](../examples/sdk/composition-four-bars.ostf)

図は2つの出力Coreからコードと3トラックを読み取っています。第2・第3小節の色が付いた箇所でコードが変わり、ドラムのパターンは共通です。

![既定とシード付きの4小節をコード、メロディー、ベース、ドラムの配置で比較](images/compose-offline-four-bars.svg)

```sh
python examples/sdk/draw-composed-bars.py composed.ostf seeded.ostf compose-offline-four-bars.svg
```


`--key Db --ending plagal` ではD♭・B♭m・G♭・D♭、`--key E --mode minor --ending plagal` ではEm・C・Am・Emを生成します。各コードのルートに記録された半音の変化をMIDIノートに反映します。入力スコアに調が指定されている場合は、編集前に照合します。

同じ編成で聞き比べるには、どちらかの `compose-offline` を `--mode minor` と `--mode harmonic-minor` で実行します。既定の主音はどちらもAです。第3小節のコードがEmからEに変わり、リードの2音目がG4（MIDI 67）からG♯4（68）になります。ベースとドラムのノートは両方で一致します。独立DSPの48 kHzの試聴では、その音の区間にあたるフレーム180002から205712に差が出ました。


<a name="compose-after-an-intro"></a>

準備済みの `.ostfp` を入力すると、既存プロジェクトの4小節を生成できます。4小節すべての処理が成功すると、完成したOSTFPを標準出力に書き出します。SDKのHarmonyとPhraseの編集機能で、対応するProductionルーティングを更新後のスコアに結び直し、添付素材のバイト列を保持します。このサンプルの上限は32メンバーで、ZIPと展開後の合計はそれぞれ64 KiBです。

`--output` で完成したCoreまたはOSTFPの保存先を指定できます。既存のファイルがある場合は上書きせずに終了します。生成したファイルはそのままフレーズ試聴コマンドに渡せます。

```sh
python examples/sdk/compose-offline.py prepared.ostfp --output arranged.ostfp
```

ルーティングの回帰テストでは、準備済みの6/8のOSTFPに作曲し、スコアとProduction文書を開き直してルーティングと添付素材を確認します。生成したOSTFPと単体Coreの第2小節をドラムキュー付きで試聴し、PCM24 WAVをバイト単位で照合します。

### イントロのあとに4小節を生成する

サンプルの1小節目にはGのコードとリードノートがあります。3/4拍子・480 PPQでは、第2小節の頭にあたるSource Tick 1440から4小節を生成できます。第2〜5小節にC–F–G–Cを作り、イントロのコードとノートを保持します。生成先には小節の頭から4小節分の空のクリップが必要です。範囲に既存コードがある場合や開始位置が小節の途中にある場合は、スコアを出力しません。

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-with-intro.ostf --start-tick 1440 > after-intro.ostf
python examples/sdk/preview-generated-phrase.py after-intro.ostf after-intro.json --start-bar 2 --bars 4 --drum-cues
```

第2〜5小節を切り出し、下記と同じ単体レンダラーで試聴できます。48 kHz・112 BPMではステレオ308,571フレームになります。 [イントロ付きCore](../examples/sdk/composition-with-intro.ostf)

### 4/4のイントロに続く6/8の4小節を作る

480 PPQのテンプレートでは、4/4のイントロがSource Tick 1920で終わり、6/8の4小節を経てTick 7680から3/4に切り替わります。この例では、1920・3360・4800・6240にC・Dm・F・Cを配置します。各小節にメロディー2音、ベース2音、ドラム8打が入ります。保存したスコアにはイントロのコードとノート、アウトロの区間、3つの拍子指定も残ります。 [拍子変更のあるCoreテンプレート](../examples/sdk/composition-mixed-meter.ostf)

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-mixed-meter.ostf --start-tick 1920 --seed 4 --ending plagal --output mixed-meter.ostf
```

保存した `mixed-meter.ostf` の第2〜5小節を試聴します。Source Tick 1920から7680を指定しても、同じ96イベントが選ばれます。Windowsでは単体Coreの直接レンダーと、同じCoreを含むOSTFPのローカルMCP経由のレンダーで、48 kHz・24-bit PCMのステレオ308,571フレームが一致しました。波形用のマーカーデータでは6/8がフレーム0にあり、次の3/4は範囲に含まれない終端から始まります。

```sh
python examples/sdk/preview-generated-phrase.py mixed-meter.ostf mixed-meter.json --start-bar 2 --bars 4 --drum-cues --include-score-clock
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY mixed-meter.json mixed-meter.wav --block-frames 4096 --voice-pool 4 65536 --sample-bits 24
```

同じ範囲の波形を描くには、ローカルMCPの例に現行のWAV検査ツールを渡します。開始マーカーはフレーム0に6/8を表示し、終端マーカーはフレーム308,571の試聴範囲の終わりを示します。

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf --start-bar 2 --bars 4 --drum-cues --sample-bits 24 --include-score-clock --measure-with WAV_INSPECTOR --measure-window-frames 24000 --measurement-svg mixed-meter.svg
```

<a id="prepare-portable-gain-events"></a>

### 保存済みプロジェクトからPortable DSPのゲイン変更を準備する

Productionのレーンはデバイス `lead-gain` のグラフパラメーター `level` を指定します。グラフは正規化値を0.25〜1の線形ゲインに変換します。サンプルは紐付いた文書から抜粋開始時の値を引き継ぎ、以後のSource Tickを抜粋内の音声フレームに換算します。

```mermaid
flowchart LR
    L["Production · deviceId / parameterId"] --> G["Portable DSP · parameters[]"]
    T["Core · tempo / Source Tick"] --> F["initialGain / frame / linearGain"]
    G --> F
    F --> D["Portable DSP C · GainEvent"]
```

[サンプルOSTFPをダウンロード](../examples/sdk/portable-gain-step.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-step.ostfp lead-gain-envelope --source-ticks 1 10
```

区間 `[1, 10)` では初期ゲインが0.25、フレーム54で0.625、フレーム375で1になります。Tick 10のポイントは範囲外です。参照試験はランプ長0の変更をインストール済みのCゲインスムーサーに渡し、Float32のサンプルを比較します。対象は数値のステップレーンと連続的な線形マッピングを持つ単一のゲインノードです。

[線形補間のサンプル](../examples/sdk/portable-gain-linear.ostfp)では、テンポ変更をまたいでゲインが変わります。クライアントはテンポ変更とオートメーション点で区間を分け、各区間の最初と最後のサンプルの値を求めて、同じCの処理にフレーム単位のイベントを渡します。参照試験では48 kHzの514フレームを、Source Tickから独立に計算したゲインと照合します。

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-linear.ostfp lead-gain-envelope --source-ticks 0 11
```

JSON出力を `gain.json` に保存し、計画とサンプルレート・チャンネル数・フレーム数が一致するWAVとともに[単体WAVツール](read/ja/sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav)へ渡せます。

ランプの途中から試聴するには、区間を `--source-ticks 3 9` に変更します。抜粋の開始位置は正確には1125/7フレームです。開始ゲインは0.6875で、フレーム54から新しいテンポ、フレーム225から次のオートメーション点を適用します。268フレームの参照試験では、この分数の開始位置からゲインを計算して照合します。開始位置を先に整数へ丸めると、サンプル値が変わります。

268フレームの計画を `gain.json` に保存し、同じ長さの48 kHzステレオWAVと一緒に外部ツールへ渡します。ローカルフレーム `[48, 60)` を測定または書き出すと、フレーム54でのテンポ変更を確認できます。フレーム位置は出力した抜粋の先頭が基準です。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py --preview SHARED_LIBRARY input.wav --gain-plan gain.json --start-frame 48 --frame-count 12 --frames-per-window 5
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY input.wav excerpt.wav --gain-plan gain.json --start-frame 48 --frame-count 12
```

MCPでは、出力したJSONを `gainPlan` として `portable_dsp_wav_preview_gain_plan` または `portable_dsp_wav_gain_plan` に渡し、`startFrame: 48` と `frameCount: 12` を指定します。参照試験は別のフォルダのWAVをアダプターで開き、3区間の測定値と書き出したPCM24を全体のレンダーと照合します。

配布試験では、この例を `portable-dsp-gain-excerpt-*` として保管します。計画、入力・全体・抜粋のWAV、MCPのレポート、`input-identities.json` が入っています。各ファイルのSHA-256は `capture.json` に記録されます。展開先を `capture` としたときは、次のコマンドで抜粋を再現できます。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY capture/source.wav replay.wav --gain-plan capture/gain-plan.json --start-frame 48 --frame-count 12 --expected-input-identities capture/input-identities.json --reject-clipping
```

`verify_gain_excerpt.py` でアーカイブ内のファイルを照合し、保存した音声からプレビューの値を再計算できます。`--library` を指定すると、プレビューとWAVの書き出しを再現し、WAVをバイト単位で照合します。

```sh
python -S sdk/portable-dsp/examples/c-api/verify_gain_excerpt.py capture --library SHARED_LIBRARY
```

<a id="audition-a-track-with-its-saved-gain-lane"></a>

### 保存済みのゲインレーンでトラックを試聴する

同じOSTFPからリードトラックを2回書き出します。1つ目はドライ音声、2つ目はそのトラックのデバイスに保存されたゲインレーンを適用した音声です。プロジェクトの内容は変わりません。この例は1段のゲイン処理を行い、Production Session全体のミックスはホストが担当します。`--describe-output` を指定すると、WAVを書き出さずにゲイン計画を確認できます。 [サンプルOSTFP](../examples/sdk/portable-gain-audition.ostfp)

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp lead-dry.wav --source-ticks 0 1920 --part lead --sample-bits 24
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp lead-wet.wav --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope
```

保存済みゲインレーンを使うと、試聴クライアントはレンダー前にローカルMCPでゲインの測定機能を確認します。プレビューで得た処理前のWAV、ゲイン計画、フレーム範囲の識別情報を書き出しに渡します。savedGainPreview に処理前後のピーク・RMSと、照合に使う入力識別情報が入ります。

測定専用モードでは、ローカルMCPからピークとRMSを取得できます。出力先を指定せずに実行してください。区間サイズを指定すると、各区間の開始位置とフレーム数を試聴WAV上の値で返し、余ったフレームは最後の短い区間に入ります。処理前の試聴には一時WAVを使います。ローパス計画でも同じ方法で測定できます。

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope --preview-effect --measure-window-frames 6000
```

<a id="compare-a-tracks-saved-gain-levels"></a>

### 保存済みゲインの処理前後で音量を比較する

同じリードの演奏を、ゲインレーン適用前と適用後で測ります。図の棒はピーク、折れ線はRMSで、それぞれ6,000フレームごとの測定値です。上段にスコア上の位置、下段にゲインが変化するサンプル位置を示します。SVGで目印にポインターを合わせると、正確なフレーム番号を確認できます。この例では、区間全体のRMSが両チャンネルとも0.128から0.087に下がりました。

![リードの保存済みゲイン適用前後のピークとRMSの比較](images/lead-saved-gain-comparison.svg)

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope --measure-with WAV_TOOL --measure-window-frames 6000 --measurement-svg lead-gain.svg --include-score-clock
```

<a id="apply-saved-gain-to-an-audio-region"></a>

### 録音クリップに保存済みゲインを適用する

このOSTFPでは、2つのAudio Regionが同じステレオWAVを参照します。`recording-track-clip` を選ぶと、そのチャンネルが持つ `lead-gain-envelope` を適用して750フレームのPCM16 WAVを書き出します。出力のフレーム0は、素材のフレーム3に対応し、曲のタイムラインではフレーム375に当たります。切り出しの途中でゲインが0.25から1.0に変わります。出力のフレーム375、曲全体ではフレーム750です。

```mermaid
flowchart LR
    source["録音素材 · 素材のフレーム3から"] --> clip["選んだクリップ · 曲のフレーム375〜1125"]
    clip --> lane["所属するオーディオトラック · 保存済みゲイン"]
    lane --> output["出力WAV · 750フレーム"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-region.ostfp lead-gain-envelope --audio-region-id recording-track-clip --library SHARED_LIBRARY --output-wav recording-with-gain.wav
```

この試聴例は、DSPグラフと同じサンプルレート・チャンネル数で、保存済みのゲインとフェードを持つネイティブPCM16・PCM24のAudio Regionに対応します。ミックス全体と他のエフェクトのレンダーはホストが担当します。OSTFPと録音素材の内容は保持します。 [サンプルOSTFPを開く](../examples/sdk/portable-gain-audio-region.ostfp)

**小数フレームの配置。** 2つ目の例では、クリップの開始位置は曲の `3000/7` フレームです。出力の最初のサンプルは曲のフレーム `429` に対応します。この位置では、録音を切り出した先頭から `3/7` フレーム進んだ値を補間します。ゲインも同じ整数フレーム上で評価し、切り出し末尾では最後のサンプル値を保持します。上のコマンドのOSTFPを次のファイルに置き換えて再現できます。 [小数フレーム配置のサンプル](../examples/sdk/portable-gain-fractional-region.ostfp)

**クリップの途中でテンポが変わる場合** 3つ目の例では、曲のTick上ではゲインが一定の傾きで変わります。Tick 4で112 BPMから140 BPMに上がるため、テンポ変更後は同じゲインの変化に必要なサンプル数が減ります。出力WAVは375フレームで、新しいテンポが最初に適用される位置は曲のフレーム215、出力のフレーム161です。 [テンポ変更を含むサンプル](../examples/sdk/portable-gain-region-tempo-change.ostfp)

<a id="export-part-of-a-native-audio-region"></a>

### クリップの一部を書き出す

`--source-ticks START END` を追加すると、指定したクリップの中から開始を含み、終了を含まない区間を書き出せます。テンポ変更を含む例で `[3, 8)` を指定すると225フレームになり、録音素材のフレーム110に元のクリップの補間位相 `3/7` を加えた位置から読み始めます。出力は、クリップ全体を書き出したWAVのフレーム107〜331に一致します。

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-tempo-change.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-ticks-3-8.wav
```

<a id="apply-the-recorded-clip-level-before-the-device"></a>

### デバイス処理の前にクリップのゲインを適用する

この例では、Audio Regionに `gainDb` を保存し、トラックのデバイスには別にゲインのランプを保存しています。録音素材を補間し、クリップの +6.02 dB を適用してから、デバイスのゲインを処理します。2段の処理の途中では、PCMの上限を超えた値も浮動小数点で保持します。PCMの範囲に収めるのはWAVへの書き出し時です。 [クリップゲインのサンプル](../examples/sdk/portable-gain-region-level.ostfp)

```mermaid
flowchart LR
    crop["素材の切り出しと補間"] --> trim["クリップの gainDb"]
    trim --> device["トラックのデバイスのゲインレーン"]
    device --> wav["PCM WAVを書き出す"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-level.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-clip-level.wav
```

<a id="keep-clip-fades-when-exporting-a-selection"></a>

### 区間を書き出しても元のフェードを維持する

この試聴例では、`fadeInTicks` と `fadeOutTicks` から、元のクリップのSource Tickに沿って振幅が直線的に変化するフェードを計算し、デバイスのゲインより先に適用します。クリップは `[1, 9)` です。フェードインはTick 1〜5で、途中のTick 4でテンポが変わります。フェードアウトはTick 6から始まり、出力に含まれない終点のTick 9でゼロになります。`[3, 8)` の書き出しは、元の両フェードの途中から始まり、途中で終わります。 [保存済みフェードのサンプル](../examples/sdk/portable-gain-region-fades.ostfp)

```mermaid
flowchart LR
    fadeIn["フェードイン · Tick 1〜5"] --> level["クリップの設定音量 · Tick 5〜6"] --> fadeOut["フェードアウト · Tick 6〜9"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-fades.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-fades.wav
```

<a id="stop-at-the-earlier-native-clip-endpoint"></a>

### タイムラインと素材のうち先に終わる位置で止める

ネイティブクリップは素材の元の速度で再生します。WAVは、保存されたタイムラインの終点と、素材の切り出し範囲の終点のうち、先に来る位置で終わります。指定した区間が素材の終わりを越える場合も同じ位置で止まります。フェードは元のクリップの位置を基準に評価します。処理結果には実際の出力終点、保存されたクリップ終点、素材の切り出し範囲の終点をそれぞれ返します。

| 先に来る終点 | 出力フレーム数 | サンプル |
| --- | ---: | --- |
| タイムライン | 696 | [OSTFP](../examples/sdk/portable-gain-region-short-timeline.ostfp) |
| 素材の切り出し範囲 | 750 | [OSTFP](../examples/sdk/portable-gain-region-short-crop.ostfp) |

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-short-crop.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 21 23 --library SHARED_LIBRARY --output-wav recording-to-source-end.wav
```

<a id="mix-native-clips-before-the-track-device"></a>

### 同じトラックのクリップを重ねてからゲインを適用する

ProductionのAudio TrackチャンネルIDを指定すると、選択範囲をPCM24で試聴できます。各クリップを元の素材位置から読み、保存済みの音量とフェードを適用して、浮動小数点のまま合算します。その後、トラックのデバイスのゲインを適用します。この例では、クリップが重なる区間に続く375フレームの無音も残ります。これは通常のネイティブクリップのプリフェーダー試聴です。Take Groups、Audio Model、他のデバイスや後段のルーティングはDAWが担当します。 [オーディオトラックのサンプル](../examples/sdk/portable-gain-audio-track-mix.ostfp)

```mermaid
flowchart LR
    a["クリップA · 保存済み音量"] --> mix["浮動小数点で合算 · 隙間は無音"]
    b["クリップB · 保存済みフェード"] --> mix
    mix --> device["保存済みデバイスゲイン"] --> output["PCM24 WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-mix.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 0 42 --library SHARED_LIBRARY --output-wav recording-track.wav
```

<a id="listen-after-the-saved-fader-and-pan"></a>

### 保存済みフェーダーとパンを反映して試聴する

`--post-fader` を追加すると、デバイス処理の後に、Audio Trackに保存されたフェーダー音量とパンを適用します。既定はプリフェーダーです。ステレオ試聴にはリニアバランスを使います。この例では、フェーダーの −6.02 dB で左右とも半分になり、右寄りのパン +0.5 で左だけがさらに半分になります。デバイス直後の信号に対して左は4分の1、右は2分の1です。PCMへの変換と上限処理はWAVを書き出すときに行います。 [フェーダーとパンのサンプル](../examples/sdk/portable-gain-audio-track-controls.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-controls.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 0 42 --post-fader --library SHARED_LIBRARY --output-wav recording-post-fader.wav
```

<a id="follow-saved-track-automation"></a>

### 保存済みのトラックオートメーションを反映する

ポストフェーダー試聴では、選んだAudio Trackの音量・パン・ミュートを、元の曲のタイムラインに沿って評価します。音量はdBの値を、パンはバランスの値を補間します。ミュートは指定した位置で切り替えます。この例ではTick 4で112 BPMから140 BPMに変わります。最初は無音で、Tick 2で鳴り始め、Tick 7で無音になり、Tick 8で再び鳴ります。プリフェーダーではデバイス直後の信号を試聴できます。 [オートメーションのサンプル](../examples/sdk/portable-gain-audio-track-automation.ostfp)

```mermaid
flowchart LR
    device["デバイス出力"] --> controls["保存済みの音量・パン"] --> mute["保存済みのミュート"] --> wav["WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-automation.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --post-fader --library SHARED_LIBRARY --output-wav recording-automated.wav
```

<a id="preview-a-saved-send-at-the-bus-input"></a>

### 保存済みセンドをバスの入力で試聴する

`--send-id` でAudio Trackの保存済みセンドを選びます。保存されたプリ／ポストフェーダーの位置、センド音量と有効状態のオートメーション、送信元トラックのミュートを反映します。サンプルではトラックの直接出力は `master` へ、センドは別の `cue-bus` へ向かいます。`cue-pre` はフェーダー前、`cue-post` は音量とパンの後から信号を取り出します。無効な `cue-off` は無音です。WAVに入るのは、選択したセンドがバスの入力へ送る信号です。 [保存済みセンドのサンプル](../examples/sdk/portable-gain-audio-track-sends.ostfp)

```mermaid
flowchart LR
    device["デバイス出力"] --> fader["トラックのフェーダー・パン"] --> direct["直接出力 · master"]
    device -->|preFader| send["選択センド · 音量・有効状態・送信元のミュート"]
    fader -->|postFader| send
    send --> bus["バスの入力 · cue-bus"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-sends.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --send-id cue-pre --library SHARED_LIBRARY --output-wav cue-bus-input.wav
```

<a id="combine-sends-at-one-bus-input"></a>

### 同じバスへ送るセンドを合算して試聴する

`--send-bus-id` を指定すると、このAudio Trackから選んだバスへ向かう保存済みセンドを合算できます。例では `cue-pre` と `cue-post` を、それぞれの取り出し位置と有効な区間で合算します。無効な `cue-off` の寄与はゼロです。共通のデバイス出力に対する各経路のゲインを浮動小数点で合算し、出力時に一度だけPCM24に変換します。WAVに入るのは、このトラックからバスの入力へ送る信号です。トラックの直接出力とバス内部の処理は別の段階です。

```mermaid
flowchart LR
    pre["cue-pre · フェーダー前"] --> bus["合算 · cue-busの入力"]
    post["cue-post · フェーダー後"] --> bus
    off["cue-off · 無効"] --> bus
    bus --> wav["PCM24へ一度だけ変換"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-sends.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --send-bus-id cue-bus --library SHARED_LIBRARY --output-wav combined-cue-bus-input.wav
```

<a id="mix-sends-from-multiple-audio-tracks"></a>

### 複数トラックから同じバスへ送る音を合わせて試聴する

`--bus-mix-id` でバスを選び、`--bus-source` で送信元のAudio Trackと、そのトラックに保存されたデバイスのゲインレーンを指定します。トラックごとに独立してデバイスを処理し、保存済みのセンド設定を反映します。曲のフレーム位置を揃えて浮動小数点で合算し、最後に1つのPCM24 WAVへ書き出します。WAVには、指定したトラックからバスの入力へ送る信号が入ります。 [複数トラックのバス入力サンプル](../examples/sdk/portable-gain-multi-source-bus.ostfp)

```mermaid
flowchart LR
    a["録音トラック · 1つ目のゲインデバイス"] -->|センド| mix["曲のフレームで同期したバス入力"]
    b["別のトラック · 2つ目のゲインデバイス"] -->|センド| mix
    mix --> wav["1つのPCM24 WAV"]
    a --> direct["保存済み直接出力 · フェーダー後"] --> mix
    mix --> device["保存済みのバスゲインデバイス"] --> fader["バスの音量 · 左右バランス · ミュート"] --> output["フェーダー後のPCM24 WAV"]
    mix -.-> fader
    fader --> masterSum["選んだバス出力の合算"]
    masterSum --> masterDevice["任意の保存済みマスターゲインデバイス"] --> master["マスターの音量 · 左右バランス · ミュート"] --> masterWav["マスター出力のWAV"]
    masterDirect["オーディオトラックの直接出力 · フェーダー後"] --> masterSum
    second["2つ目のバスの出力"] --> masterSum
    second -.->|親バスへの保存済み経路| mix
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-multi-source-bus.ostfp --bus-mix-id cue-bus --bus-source recording-track lead-gain-envelope --bus-source other-track secondary-envelope --source-ticks 1 100 --library SHARED_LIBRARY --output-wav cue-bus-mix.wav
```

同じセンドをバスのフェーダー、左右バランス、ミュートのオートメーションを通して聴くには、`portable-gain-bus-output.ostfp` に替えて `--post-fader` を追加します。WAVへ変換する前の合算信号にバス設定を適用し、バス出力で書き出します。デバイスチェーンが空のバスが対象です。上のサンプルはバスがミュートされているため、入力は鳴り、出力は無音になります。 [バス出力のサンプル](../examples/sdk/portable-gain-bus-output.ostfp)

バスのデバイスも試すには、バスデバイスのサンプルに替えて `--bus-gain-lane cue-envelope` を指定します。センドを合算してから、一つのPortable DSPゲインデバイスで処理した音をWAVに書き出します。`--post-fader` を追加するとバスのフェーダー、左右バランス、ミュートも反映されます。バスに保存されたデバイスはこの一つとし、センドとサンプルレート・チャンネル数をそろえます。 [バスデバイスのサンプル](../examples/sdk/portable-gain-bus-device.ostfp)

保存済みの直接出力を加えるには、直接出力のサンプルに替えて `--bus-direct-source recording-track lead-gain-envelope` を追加します。トラックのフェーダー、左右バランス、ミュートを通った信号を使い、保存された出力先が選択したバスかを確認します。同じトラックを両方のオプションで選ぶと、トラックのゲイン処理を一回行い、直接出力とセンドを合算します。 [直接出力とセンドのサンプル](../examples/sdk/portable-gain-bus-direct.ostfp)

選んだバスの音をマスター出力で聴くには、マスターのサンプルに替え、上のセンド・直接出力・バスゲインの指定と、`--post-fader` の代わりに `--master-output` を使います。バスに保存された直接出力先をたどり、マスターの音量・左右バランス・ミュートを同じスコアの時間軸で適用します。WAVに入るのは、選択したバスを通る信号です。このコマンドでは、同じチャンネル数でデバイスチェーンが空のマスターを使います。 [バスからマスターへのサンプル](../examples/sdk/portable-gain-bus-master.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-bus-master.ostfp --bus-mix-id cue-bus --bus-source recording-track lead-gain-envelope --bus-source other-track secondary-envelope --bus-direct-source recording-track lead-gain-envelope --bus-gain-lane cue-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav selected-bus-master.wav
```

2つのバスを合わせるときは、経路ごとに `--master-bus-source` または `--master-bus-direct-source` でバスとオーディオトラックを選びます。バスのゲインデバイスは `--master-bus-gain-lane` で指定します。処理済みのバス出力を同じフレーム位置で合算し、マスター設定を適用してPCM24に書き出します。 [2つのバスのサンプル](../examples/sdk/portable-gain-master-two-buses.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-two-buses.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav two-buses-master.wav
```

入れ子のサンプルでは、returnバスの保存済み出力先がcueバスです。マスター試聴はその経路をたどり、cueバスに直接入る選択済みの信号と合算してから、cueバスのデバイスとフェーダーを適用します。 [親子バスのサンプル](../examples/sdk/portable-gain-nested-buses.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-nested-buses.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav nested-buses-master.wav
```

マスターデバイスのサンプルでは `--master-gain-lane master-envelope` を指定します。選んだバス出力を浮動小数点で合算し、マスターのゲインデバイスを一つ通してから、マスターのフェーダー、左右バランス、ミュートを適用します。デバイスのフレーム位置とチャンネル数はミックスとそろえます。 [マスターデバイスのサンプル](../examples/sdk/portable-gain-master-device.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-device.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-source parallel-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-gain-lane master-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav master-device.wav
```

同じ例に `--master-track-source other-track secondary-envelope` を追加すると、バスへのセンドに加え、トラックからマスターへの保存済み直接出力も聴けます。直接出力にはトラックのフェーダー、左右バランス、ミュートが反映されます。直接出力だけを聴くときは、トラックの指定を残し、バスの入力とゲインレーンの指定を省きます。

デバイスチェーンが空のトラックは、レーンIDの代わりに `-` を指定し、`--native-sample-rate` に元のWAVのサンプルレートを渡します。リサンプリングせず、保存済みのクリップ音量・フェード・ミキサー経路を反映します。この例では、デバイスのないトラックの直接出力とセンドに、保存済みゲインデバイスを使う別のトラックを合わせます。 [デバイスなしトラックのサンプル](../examples/sdk/portable-gain-master-native-track.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-native-track.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-source parallel-bus other-track - --master-track-source other-track - --native-sample-rate 48000 --master-gain-lane master-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav master-native-track.wav
```

選んだトラック、バス、マスターのデバイスチェーンがすべて空なら、`--library` を省略できます。このサンプルはCoreスコア、Production Session、音声素材で構成されます。Portable DSPの文書や共有ライブラリがなくても、保存済みのクリップ設定とミキサー設定が反映されます。 [Production Sessionだけで試聴するサンプル](../examples/sdk/portable-gain-production-only.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --master-track-source other-track - --master-bus-source parallel-bus other-track - --native-sample-rate 48000 --master-output --source-ticks 1 100 --output-wav production-only-master.wav
```

試聴する経路を選ぶ前に、`--list-mixer-routes` で保存済みの出力先、センドID、ゲインレーン、マスターへの候補経路をJSONで確認できます。各経路の `sourceArguments` と、必要な `mixerArguments` を使います。複数の経路で共通するミキサーの指定は一度だけ渡します。Source Tick範囲とネイティブのサンプルレートは別途選び、その範囲のクリップとフレーム位置は書き出し時に検証します。

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --list-mixer-routes
```

オーディオトラック、バス、マスターの試聴で `--output-wav FILE` を `--check-mix` に替えると、指定区間を事前に検証できます。実際の書き出しと同じクリップ配置、PCM範囲、サンプルレート、チャンネル数、経路を確認します。ゲインデバイスがある場合は同じライブラリを指定し、初期化まで確認します。予定フレーム数とデバイス数はJSONで確認でき、音声処理とWAV作成は書き出し時に行います。

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --master-track-source other-track - --master-bus-source parallel-bus other-track - --native-sample-rate 48000 --master-output --source-ticks 1 100 --check-mix
```

選んだトラックごとの `clipSpans` で、クリップがタイムラインに入る範囲と、元のWAVから実際に読む範囲を確認できます。どちらも0始まりで、終端を含みません。WAVの読み取り範囲には補間に使う隣接フレームも含まれ、最初の小数フレーム位置は `firstWavFramePosition` に分数で載ります。ミュートしたクリップや読み取れるフレームがないクリップは状態で分かり、`uncoveredTimelineFrameRanges` にはミキサー処理前にクリップが入らない区間が載ります。

選択した経路にチャンネルのミュートが効く区間は `mutedTimelineFrameRanges` に載ります。プリフェーダーのセンドにも送信元トラックのミュートが反映されます。センド自体が無効な区間は `disabledTimelineFrameRanges` で確認できます。いずれも `clipSpans` と同じ0始まりで、終端を含みません。有効な経路でも、クリップの空白、音量ゼロ、上流のミュートによって無音になる場合があります。

`possibleSources` は、クリップが入っている区間に、選択した経路のミュートとセンド有効状態を重ねた結果です。`channelPath` で経路を、センドの場合は `sendId` で識別します。`timelineFrameRanges` は、その経路で選択した出力点までクリップが届き得る範囲で、終端を含みません。空の配列は有効な区間がない経路を示します。区間内の実際の音量は素材やゲインにも依存します。

トラック、バス、マスターをWAVに書き出すときに `--measure-output` を加えると、実際に書き出したPCMの集計を `pcmMeasurement` で確認できます。チャンネルごとのPCM整数の絶対ピーク、全チャンネルがゼロのフレーム数、最初から最後の非ゼロフレームまでの範囲を返します。この範囲は終端を含まず、途中に無音を含む場合があります。全区間が無音なら範囲は `null` です。

`--measure-output` の `sourceRangeComparison` では、選んだ経路の到達可能区間を重複なしでまとめ、実際に書いたPCMと照合します。区間内と区間外の非ゼロフレーム数、および区間内で全チャンネルがゼロのフレーム数を返します。区間はクリップと経路の設定から求め、フレーム数は量子化済みのサンプルから測定します。

`audioResult.wavIdentity` に、RIFFヘッダーと必要なパディングを含むWAV全体のSHA-256とバイト数が入ります。WAVを別の場所にコピーした場合も、両方の値を照合すると、そのファイルに計測結果が対応するか確認できます。書き出し先に配置する前に、完成したWAVを一定サイズずつ読み取ってハッシュを計算します。

元のプロジェクトを開かずにコピーを確かめるには、`python examples/sdk/mixer_output_measurement.py measurement.json production-only-master.wav` を実行します。`measurement.json` には計測付き書き出しで出力したJSONを使います。WAVの同一性、音声の形式、記録された区間内外のPCM集計を照合します。経路の到達可能区間自体を再計算するには、元のプロジェクトを使います。

外部アプリは `python examples/sdk/mixer_output_measurement.py --describe` を実行すると、引数の順序と入力・成功結果のJSON Schemaを取得できます。この照会ではファイルを開きません。検証はファイルを読み取り、結果のJSONを標準出力に返します。失敗時は終了コードと標準エラー出力で確認できます。

任意で利用できるMCP stdioアダプターは、照合を `ostf_verify_mixer_wav_measurement` として公開します。Portable DSPのMCP依存関係が入った環境で、クライアントの起動コマンドに `python examples/sdk/mixer_output_measurement_mcp.py measurement.json production-only-master.wav` を指定します。利用者が起動時に2ファイルを選び、ツールには `{}` を渡します。成功時はCLIと同じ構造化結果を返します。照合が一致しなければ `verification_failed` を返します。 [任意の依存関係](../sdk/portable-dsp/examples/standalone/requirements-mcp.txt)

一つのMCP接続に複数の書き出し結果を登録するには、起動コマンドで `--pair ID REPORT WAV` を繰り返します。例は `--pair track track.json track.wav --pair master master.json master.wav` です。ツール照会では `pairId` の候補が分かり、`{"pairId":"master"}` を渡すと対応するレポートとWAVを照合します。ファイルパスはローカルの起動設定で管理します。

`verification_failed` の応答には `reason` が入ります。`report_invalid` は不正なレポート、`wav_identity_mismatch` はファイルの同一性の不一致、`wav_metadata_mismatch` はサンプルレート・チャンネル数・ビット深度・フレーム数の不一致です。`pcm_measurement_mismatch` と `source_range_comparison_mismatch` は、どの集計が一致しないかを示します。`wav_invalid` は読み取れないか未対応の音声、`wav_changed` は読み取り中に変更を検出したことを示します。

<a id="compare-a-filter-scheduled-in-score-time"></a>

### スコア上の位置を指定してフィルターの効果を比較する

以下を `cutoffs.json` に保存します。カットオフは試聴用のミックス全体にかかります。各変更は絶対Source Tickで指定し、クライアントがテンポマップから抜粋先頭基準のフレームに換算します。

```json
{"cutoffHz":12000,"changes":[{"sourceTick":1920,"cutoffHz":100},{"sourceTick":3361,"cutoffHz":40}]}
```

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf --source-ticks 0 7680 --drum-cues --sample-bits 24 --measure-with WAV_INSPECTOR --measure-window-frames 24000 --low-pass-plan cutoffs.json --measurement-svg mixed-meter-cutoffs.svg
```

6/8に入るTick 1920と最初のカットオフ変更は、いずれもフレーム102857です。Tick 3361はフレーム180054に丸められます。図の上段はスコア上の位置、下段はカットオフを示します。JSON出力の `lowPassPlan` で変更位置を確認でき、ピークとRMSの実測値も比較できます。

![スコア上の位置を指定してフィルターの効果を比較する](images/phrase-mixed-meter-cutoffs.svg)

<a id="save-the-filtered-audition-as-a-wav"></a>

#### ローパス処理後の試聴をWAVに保存する

同じ `cutoffs.json` を使い、新しいWAVのパスを指定します。指定したビット深度で処理後のPCMを保存し、既存ファイルは上書きしません。JSONには保存したWAVのファイル名と、フレームに変換した `lowPassPlan` が入ります。レンダー前に選択範囲、WAV形式、フレームを確認する場合は `--describe-output` を付けます。

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf mixed-meter-filtered.wav --source-ticks 0 7680 --drum-cues --sample-bits 24 --low-pass-plan cutoffs.json
```

クライアントはカットオフ計画の書き出しとプレビューの対応を確認します。ローカルMCPで試聴WAVを測定し、WAV・カットオフ計画・フレーム範囲の識別情報をレンダーに渡します。lowPassPreview に処理前後のピークとRMSが入ります。出力形式だけを確認する場合は音を生成せずに対応機能を調べます。旧ライブラリでもフィルターなしの試聴WAVは保存できます。

レンダー中に別の処理が同じパスにWAVを保存した場合は、保存先の競合を報告し、そのWAVを保持します。

抜粋の開始時刻を引いてから、最も近いサンプルフレームに丸めます。ちょうど中間なら偶数側を選び、2.5は2、7.5は8になります。2つの変更が同じフレームに重なる場合は、両方のSource Tickと該当フレームを報告します。抜粋の終端に丸められる変更も、レンダー前に拒否します。

参考試験では、曲全体で5/8フレームの位置から抜粋を始めます。Source Tick 1、4、13の変更は、抜粋内のフレーム0、2、8で適用されます。曲全体での位置を先に丸めると、後ろ2つの変更がフレーム1と7にずれ、異なるPCMになります。

参考試験では、Tick 1440からの6/8の抜粋でテンポを120 BPMから90 BPMに変えます。48 kHzでは、Tick 1799、1800、1801が、それぞれフレーム17950、18000、18067に対応します。このフレーム番号を直接指定した処理と、実測レベルおよびピーク位置が一致します。3回の変更を1フレームずつ遅らせると、テンポ境界付近のRMSに差が出ます。

既定では `lead`、`bass`、`drums` のトラックを使います。`lead-1` などの既定クリップが有効で空かつ対象小節全体を覆う場合は、そのクリップを選びます。既定クリップを使えない場合は、同じトラックで条件を満たす候補が1つの場合に選びます。候補が複数なら、選択先を一意にしてから実行します。対象小節の同じトラックに既存ノートがあると生成は停止します。選んだクリップが小節の120ティック前から始まる場合、最初の生成ノートはクリップ内の120ティック目に入ります。

準備済みクリップが複数ある場合は `--clip-map clips.json` で選択できます。キーは `lead`、`bass`、`drums` です。指定したパートごとに4小節分のクリップIDを小節順に並べ、自動で選ぶ小節には `null` を指定します。明示したクリップにも、有効・空・小節全体を覆う条件が適用されます。

同じパートで同一のクリップIDを2つの小節に指定すると、作曲前にパート名、クリップID、該当する小節番号を表示します。

自動選択する小節では、同じパートの後続小節で明示指定したクリップを候補から外します。条件を満たすクリップがすべて後続小節で指定済みの場合は、選択できなかった小節番号とトラックIDを表示し、出力を作成しません。

`python examples/sdk/compose-offline.py template.ostfp --list-clips` を実行すると、各小節のSource Tick範囲と、選んだトラック上の候補クリップIDを確認できます。JavaScript版でも同じオプションが使えます。既定のクリップが候補に含まれない場合、`preferredClipId` は `null` です。候補は入力時点の状態を小節ごとに示します。一度生成に使ったクリップにはノートが入るため、後の小節で再利用できません。`--clip-map` や `--output` を指定する前に一覧を確認してください。

```json
{"lead":["prepared-lead",null,null,null]}
```

別のトラックに生成する場合は、`--lead-track`、`--bass-track`、`--drum-track` に異なる3つのCoreトラックIDを指定します。キットは選んだドラムトラックの `drumKitId` から取得します。そのキットのSound Slot IDを `--kick-slot`、`--snare-slot`、`--hat-slot` で指定できます。存在しないスロットや重複したトラックIDを指定すると、スコアを出力する前に停止します。独自IDの編成を試聴するには、同じ6つのIDオプションを `preview-generated-phrase.py` または `render-phrase-excerpt-mcp.py` に渡します。ドラムを鳴らすには `--drum-cues` または `--part drums` を指定します。結果には実際のトラックIDが入り、Portable DSPへは変換済みのノートプログラムだけを渡します。

<a name="audition-four-composed-bars"></a>

## 作曲した4小節を試聴する

`--bars 4 --drum-cues` を指定して、独立レンダラーに4音同時発音のプログラムを渡します。メロディー12音、ベース8音、ドラム確認音36打の開始と終了は計112イベントです。112 BPM、48 kHzで、4小節の開始は0・77143・154286・231429フレーム、全体は308571ステレオフレーム。既定とシード付きはそれぞれ、処理単位257と4096でWAVが全バイト一致しました。

```sh
python examples/sdk/preview-generated-phrase.py composed.ostf composed.json --bars 4 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY composed.json composed.wav --voice-pool 4 4096
```

<a name="audition-four-bars-in-68"></a>

### 固定6/8の4小節を試聴する

固定6/8のテンプレートをどちらかの作曲例に渡します。480 PPQでは1小節は1440 Source Tickです。`--seed 4 --ending plagal` ではC・Dm・F・Cと、リード8音、ベース8音、ドラム32打を生成します。四分音符120 BPM・48 kHzで小節の開始は0・72000・144000・216000フレームです。独立レンダラーでは処理単位257と4096フレームで、6秒のステレオWAVが全バイト一致しました。 [6/8のCoreテンプレート](../examples/sdk/composition-four-bars-six-eight.ostf)

![固定6/8の4小節で、既定とシード付きのコード進行、各小節に2音ずつ入るリードとベース、ドラムの打点を比較](images/compose-offline-four-bars-six-eight.svg)

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-four-bars-six-eight.ostf --seed 4 --ending plagal > composed-six-eight.ostf
python examples/sdk/preview-generated-phrase.py composed-six-eight.ostf composed-six-eight.json --bars 4 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY composed-six-eight.json composed-six-eight.wav --voice-pool 4 4096
```

`--start-bar 2 --bars 1` を指定すると、第2小節だけを試聴できます。小節はSource Tickゼロから数えます。選んだ小節の先頭をサンプル0にし、範囲内のテンポ変更も反映します。両端をまたぐノートがある範囲は、アタックやリリースを途中で切らないよう拒否します。

```sh
python examples/sdk/preview-generated-phrase.py composed-six-eight.ostf second-bar.json --start-bar 2 --bars 1 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY second-bar.json second-bar.wav --voice-pool 4 65536
```

選んだ小節はローカルMCPのボイスプール経由でも試聴できます。OSTF SDKを使うPython環境にサンプルのMCP依存パッケージを入れてください。コマンドは試聴プログラムをPortable DSPに渡し、既存の音声フォルダに新しいWAVを書き出して、小節範囲と出力フレーム数を返します。

```sh
python -m pip install -r sdk/portable-dsp/examples/standalone/requirements-mcp.txt
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY composed-six-eight.ostf audio/second-bar.wav --start-bar 2 --bars 1 --drum-cues
```

両方の試聴コマンドでOSTFP 2.0プロジェクトを開けます。SDKがManifestで宣言されたCoreスコアとハッシュを照合し、試聴ではそのノート、テンポ、小節番号を正弦波音源に渡します。たとえば確認済みのスコアを梱包した `composed-six-eight.ostfp` を、同じコマンドに指定できます。この例の上限はアーカイブと展開データが各16 MiB、メンバーが256件、Coreスコアが64 KiBです。

パック形式のPCM24で試聴ファイルを書き出すには、MCP経由の試聴コマンドまたは直接WAVに書き出すレンダラーに `--sample-bits 24` を指定します。既定はPCM16です。どちらの経路でも同じ小節範囲とノートイベントを使い、MCPの結果には `audioResult.sampleBits: 24` が入ります。

同じMCP試聴コマンドに `--describe-output` を追加すると、レンダー前に選択区間と出力予定のWAV形式を確認できます。JSONの `excerpt` と `outputAudio` に、区間とエンコード、ビット幅、形式タグ、サンプルレート、チャンネル数が入ります。照会ではWAVの作成や上書きが発生しません。旧アダプターでは `sampleBits` のスキーマから形式を判定し、ビット幅指定がない場合はPCM16を使います。

試聴WAVを保存せずにパートを測定するには、出力先を省略し、`--measure-with WAV_TOOL` を指定します。`WAV_TOOL` にはビルド済みの `portable_dsp_wav_gain` を指定します。選択区間を一時WAVにレンダーし、`durationSeconds` に長さ、`inspection.levels` に各チャンネルのピークとRMS振幅を返します。`--part`、`--note-velocity`、`--sample-bits` は保存する試聴と同じように指定できます。

`--measure-with` に `--measure-window-frames 24000` を追加すると、48 kHzでは0.5秒ごとに測定できます。`inspection.windows` の各要素には開始フレーム、フレーム数、各チャンネルのピークとRMS、ピークのフレーム位置が入ります。位置は試聴区間の先頭が基準で、無音のチャンネルのピーク位置はnullです。末尾の区間は短くなる場合があります。レンダー前に解析ツールが公開する区間数の上限を確認します。

`--measurement-svg bass-levels.svg` を追加すると、測定結果をSVGに保存できます。棒はピーク、線はRMSです。この図は生成した6/8フレーズの2小節目のベースを、48 kHz・9600フレームごと（0.2秒間隔）に測定した結果です。

![ベースの2小節目のピークを棒、RMSを線で示す図](images/phrase-bass-levels.svg)

区間測定に `--compare-score revised.ostf` を追加すると、同じ区間の2つの版を比較できます。CoreまたはOSTFPの両方に、同じ小節とパートの指定を適用します。サンプルレート、チャンネル数、総フレーム数の一致が必要です。JSONの `comparison` に、2つ目から1つ目を引いたピーク、RMS、ピーク位置の差が入ります。`--measurement-svg` を指定すると同じフレーム軸と振幅の尺度で2つを表示します。両方の試聴WAVは一時ファイルです。

試聴範囲全体のピークとRMSを比較するときは、`--compare-score revised.ostf --compare-summary-only --measure-with WAV_TOOL` を使います。結果にはバージョン付きの `comparisonSummary`、2つの書き出し結果と区間情報が入ります。試聴WAVは一時ファイルです。ピーク位置やSVGが必要な場合は区間測定を使います。 2つの試聴WAVは同じローカルMCP接続で書き出します。クライアントはボイスプールを一度だけ確認し、試聴ごとにプログラムと出力名を渡します。

プログラムのプレビューまたはMCP試聴に `--include-score-clock` を追加すると、区間の要約に `scoreClock` が入ります。PPQ、1小節のtick数、サンプルレートに加え、選択区間の開始Source Tick、途中の各テンポ変更、終了Source Tickに対応する、区間先頭からの正確なフレーム位置を返します。`frameNumerator` と `frameDenominator` は10進文字列です。境界間は線形補間し、整数フレームに丸めるのは最後の1回です。ちょうど中間の値は偶数側に丸めます。比較では両方のスコアがそれぞれの対応表を持つため、同じ音声位置を各テンポマップでたどれます。

`--measurement-svg` と併用すると、Source Tickの境界がSVGにも入ります。このベースの実測比較では、どちらも48 kHzで90,000フレームです。上段はTick 1,800（18,000フレーム）、下段はTick 2,160（36,000フレーム）でテンポが変わります。両段の横軸は同じ音声フレーム尺度で、破線は各スコアの境界を示します。位置が近い場合も、破線にカーソルを合わせるとTickとフレームを確認できます。

![2つのベース試聴の音量と、それぞれのテンポ変更位置](images/phrase-tempo-comparison.svg)

`--include-score-clock` を区間測定と併用すると、`peakScorePositions` に各チャンネルの `sampleFrame` と、スコア上の同じ位置を表す `sourceTickNumerator`・`sourceTickDenominator` が入ります。無音のチャンネルはnullです。比較時の `comparedPeakScorePositions` は、2つ目のスコアのテンポマップと、その試聴で測定したピークを使います。音が鳴っている途中のピークは、整数のSource Tickの間に来ることがあります。

編曲メモなどの表示小節番号を使うときは、`--start-bar` の代わりに `--display-bar` を指定します。スコアが `timeline.barOrigin: 12` なら、`--display-bar 13 --bars 1` と `--start-bar 2 --bars 1` は同じ区間を再生します。通常の試聴とMCP経由の試聴で使えます。表示番号で指定するには、Coreに小節番号の起点が明記されている必要があります。

拍子が変わる曲でも、通常の試聴とMCP経由の試聴で `--source-ticks 1440 2880` と指定すると、Coreの開始Tickを含み終了Tickを含まない範囲を試聴できます。このオプションは単独で指定します。音声フレームの位置にはテンポ変化が反映されます。試聴する各ノートが区間に収まるように境界を選んでください。

拍子が小節の境界で変わる場合は、小節番号でも選べます。480 PPQでTick 1440から6/8が4/4に変わる場合、`--start-bar 2 --bars 1` はTick 1440以上3360未満を選びます。小節の途中で拍子が変わる場合は `--source-ticks` で範囲を指定してください。

`--include-score-clock` を使うと、試聴範囲内の拍子変更を `scoreClock.meterChanges` で確認できます。Source Tick、正確な音声フレーム位置、変更後の拍子を記録します。計測SVGのマーカーにも拍子を表示し、テンポと拍子が同じTickで変わるときは1つのマーカーにまとめます。

どちらの試聴コマンドでも `--note-velocity` を付けると、メロディー、ベース、有効にしたドラムの目印音のゲインに、ノートに保存した `velocity / 127` を掛けます。たとえば `64` なら通常のゲインの約半分です。値が省略されたノートには通常のゲインを使います。音程と発音位置は上の図と共通です。

ベースだけを聴くには `--part bass`、メロディーとドラムの目印音を一緒に聴くには `--part lead --part drums` を指定します。パートを個別に指定するときは `--part` を使います。通常の試聴とMCP試聴の両方で、小節指定や `--note-velocity` と組み合わせられます。

48 kHzで選択範囲に2,400フレーム以下のノートがあれば、試聴音源の共通リリースを最短ノートの半分に切り下げ、アタックも残りのフレームに収めます。たとえば200フレームのノートには、アタック100フレームとリリース100フレームを使います。3フレーム未満はエラーになります。選んだパートに対し、通常の試聴とMCPで同じ規則を使います。
