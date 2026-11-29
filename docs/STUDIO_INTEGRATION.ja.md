# OSTF StudioへのSDK統合方針

Studio側で参照する版識別、SDKの対応範囲、利用・検証状況の記録方法は [OSTF 6.0 — Studio連携仕様・対応状況](../spec/6.0/STUDIO_INTEROPERABILITY.ja.md) にまとめています。

**設計メモ／Starter 0.1.0／2026-11-26**

OSTF Studioは、このスターターとは別の開発対象です。このセットはStudioのソースコード、ビルド構成、現在の言語、実装済み機能を含んでいません。最初のSDKを作るために、Studioを作り直したり、既存リポジトリを移動したりする必要はありません。

## 1. 最初に調べること

Studio側への統合を依頼されたCodexは、アクセスできる実際のリポジトリから、次の事実を確認します。

| 調査対象 | 決めること |
|---|---|
| 使用言語・ビルド方式 | SDKを直接依存させるか、C ABI、プロセス境界、ファイル交換などを使うか。 |
| 読み込み・保存の入口 | 既存処理のどこにSDKを差し込めるか。 |
| 編集状態とUndo/Redo | SDKの不変スナップショットとUI上の可変状態をどう結び付けるか。 |
| 音声スレッドと制御スレッド | JSON処理・ハッシュ・I/O・ネットワークを音声処理からどう分離するか。 |
| 実際の対応OSTF版 | 必要なCore・Production・Profile・Packageの組み合わせ。 |
| プラグイン・素材の解決 | ホストが与える権限、既存の素材保管先、利用可能なエンジン。 |
| 自動保存とプロジェクトの所有 | 誰が最終的な一括保存と永続的な結果記録を行うか。 |

この調査ができない段階では、特定のフレームワークや言語を使っていると断定しません。SDK側のTypeScriptとPythonの先行開発は、Studio側にその言語を強制するものではありません。

## 2. 小さく置き換える順序

2026-11-29に確認したStudioのC++／JUCE実装では、`src/ui/MainComponent.cpp` が試聴用OSTFPを `src/ui/OstfpPreview.cpp` の `readOstfpPreview` に渡します。この経路が受理するManifestは1.0.0・1.1.0・1.2.0です。C++ SDKの `identifyOstfpDeclaredVersions` は、ZIPを検査した後にManifest宣言の版を読み、既存プレビューへ渡すか、5.4または6.0候補のSDK側検査へ進むかを制御スレッドで判断するために使えます。受理や編集可否の判定には、選んだ経路での文書・メンバー検証が必要です。

WindowsのSDK試験では、Studio配布デモの `blue-hour-waltz.ostfp` と `four-notes-pitch-study.ostfp`、および6.0候補の宣言版を確認しました。Studio本体の読み込み経路への組み込み、UIでの表示・再生・再保存は未検証です。

C++ SDKで `classifyOstfpVersions` が5.4または6.0候補を返した場合、`prepareOstfpReadOnlyScore` で宣言メンバーとScoreヘッダーを照合し、参照専用ビューに元のScoreバイトを渡せます。旧版と未対応の組み合わせは、Studio側の既存版判定へ渡します。編集・再生を有効にするには、Studio側で利用する文書構造と意味の検証が別途必要です。

単体OSTFでは、上限付きで取り込んだバイトを `identifyOstfScoreVersion` に渡して版宣言を読み取れます。同じ判定が埋め込みScoreにも使われるため、Manifestと本文の版が異なる場合は参照専用読込で拒否されます。

参照専用画面の曲名・PPQ・トラック一覧には `inspectOstfScoreOverview` を使用できます。クリップの開始tick、長さ、有効状態に加え、音符の相対・絶対tick、長さ、音高または解決済みSound Slot ID、任意ベロシティ、有効状態を返します。空のトラック一覧も表示可能な概要です。MIDIイベントや再生には対応する構造と意味の検証が必要です。

同APIの `timeline` は、テンポと拍子の変更位置、BPM、拍子の分子・分母、加算拍グループを返します。長さと小節起点は宣言されている場合に返します。表示用の経過秒は `ostfElapsedScoreSeconds` がテンポ区間を積算して返します。開始位置に有効なテンポが必要です。サンプル位置の厳密な算出は別の処理です。

同じtick範囲のサンプルフレーム数には `ostfElapsedSampleFrames` を使用できます。サンプルレートを指定し、丸め前の既約分数を受け取ります。分子・分母と途中計算は符号なし64ビットの範囲内で扱い、超過時は `SDK.RESOURCE_LIMIT` を返します。

セクションはID、名前、開始tick、長さ、任意の役割を返します。初期調は `song.key` から取得し、後続の調変化は正のtickで返します。調性の状態、主音の綴り、独自モード名を保持します。

[C++の参照専用ホスト例](../examples/sdk/inspect_ostfp_read_only.cpp)は、5.4と6.0候補で `read-only-overview`、SDKの対象外の版で `requires-host-reader` を返します。Studio側は後者を既存リーダーで再判定できます。ファイルが壊れている場合は診断を返します。

アプリからは `ostf::package` をリンクし、ホストが読み取ったOSTFPのバイトと読込上限を `inspectOstfpReadOnly` に渡します。戻り値には宣言された版と任意のScore概要が入ります。概要が空の場合は、宣言された版を既存リーダーの規則で判定します。

Studioの `MainComponent::loadSong` では、`songReader_` のジョブで開いた `juce::InputStream` を `readOstfpReadOnly` に接続できます。`getTotalLength()` の負値を処理したうえで、コールバックで `setPosition(offset)` と指定バイト数の完全読込を確認します。旧版リーダーへ渡す場合は、先頭に戻すかファイルを開き直します。概要を表示する場合は既存の `songRequest_` 照合を通してメッセージスレッドへ渡し、現在の編集プロジェクトを差し替えない参照専用画面で扱います。

[JUCEストリーム接続例](../examples/sdk/inspect_ostfp_juce_stream.hpp) は、読込後に元のカーソル位置を復元します。Windowsでは、Studioと同じJUCE 9.0.5とMSVCで `FileInputStream` を使う独立ホストを検証しました。アプリへ組み込む際は、ホストとSDKを同じC++ ABIでビルドします。

1. **参照専用で読む。** SDKで開いた内容を、既存UIと独立した情報表示に利用する。再生エンジンを変更する必要はない。
2. **別ファイルへの保持・書き出しに使う。** 原本と編集中の状態を区別し、保存処理の担当を明確にする。
3. **影響が追える編集を渡す。** 許可範囲、保護範囲、変更前の状態、変更後の全依存関係をSDKの提案へ結び付ける。
4. **素材と生成候補の受渡しへ広げる。** 受信・準備・採用を分け、既存のホスト権限を使う。
5. **必要な演算だけを追加する。** 音程処理、DSP、歌唱合成などは、実際の処理エンジンの対応範囲とともに統合する。

最初の統合で既存のすべての読み込み・保存経路を置換する必要はありません。利用者のプロジェクトの所有、Undo履歴、既存保存先を壊さず、対象経路を明記して移行します。

## 3. SDKとStudioの責務

| SDK側 | Studio側 |
|---|---|
| 形式・版・参照・時間単位の共通処理 | ユーザーの操作と表示、選択、編集中の状態 |
| 不変の元データ、依存素材の同一性 | 現在のプロジェクトと保存先の所有 |
| 許可範囲に従った提案と診断 | 操作を許可する既存ポリシー、採用タイミング |
| 部分取得・交換・候補のデータ契約 | 接続先・アカウント・実際のエンジン選択 |
| 明示された変換と損失レポート | 損失や未対応事項の分かりやすい表示 |
| 実際に対応した演算のライブラリ | オーディオI/O、プラグインホスト、再生制御 |

SDKが提供する演算が増えた場合も、この責務は実際の構成に合わせて調整します。保存されたプロンプトや能力宣言だけで、Studioの権限や外部素材へのアクセスを広げません。既存の権限で自動採用が許可されている場合は、その方針に従い、仕様だけを理由とした追加の確認画面を必須にしません。

## 4. データの境界

- 元のZIPのバイト同一性と、展開したメンバーの同一性を区別する。
- 読み込み時に知らなかった拡張や非アクティブ素材も、保持が必要な範囲で残す。
- Core、Production、Expression、DSPなどが同じ曲状態を指すように保存する。
- 編集中に元の状態が変わった場合は、古い候補や提案を現在の状態へ無条件で適用しない。
- DSPグラフを読み込んだことから、そのグラフを再生に採用したと推定しない。
- 元トラックと採用した代替音声を二重に再生しない。
- 生成候補に含まれる歌声や音源を、独立編集可能な情報があるか確認せず「音符単位で編集可能」と表示しない。

これらは、基準版の [SDK Contract](../reference/ostf-5.4.0/docs/SDK_CONTRACT.md) と [Package and Migration](../reference/ostf-5.4.0/docs/PACKAGE_AND_MIGRATION.md) にある所有・状態・保存の区別を、Studioの統合箇所へ対応させる方針です。

## 5. C++・Rustの導入判断

Studioが直接利用できる言語のSDKは、実際の統合経路が分かってから優先順位を上げます。共通の外部動作を維持しながら、メモリ所有・例外・非同期処理は言語の通常の方式で設計します。

音声処理中にJSON解析、ファイルアクセス、大きなメモリ確保を行わないよう、制御用のスナップショットとリアルタイムに必要なデータを分けます。これだけで低遅延や音質が保証されるわけではないため、実際の負荷やエンジンの結果は測定した範囲として記録します。

## 6. バージョンと導入の記録

Studioのリリースには、利用したSDKの版、対応する正確なOSTFの版、使用した操作・モジュール、未対応事項、実行した確認を記載します。規格6.0、SDK1.0、Studio1.0のように、番号をそろえるためだけの変更は行いません。

最初はこのスターターの `sdk/` 内で実装を共有できます。将来SDKを別リポジトリに移す場合は、実際の履歴と公開版、パッケージ名、ライセンス、依存先を引き継ぎます。まだ作成していないGitHubリポジトリやパッケージを依存先として書き込みません。

M1で利用できる入口は、Core 5.4.0の曲名・PPQと原本を取得するAPIです。Studio側の接続を調べる際は、この呼び出しを非リアルタイム処理に置き、ホスト側でファイルの所有と保存先を管理する経路から検討します。詳細は [SDK開発者マニュアル](../sdk/DEVELOPER_GUIDE.ja.md) を参照してください。


## Scale Editorの公開VST3アダプター

StudioのScale Editorは現在、ScaleEditor.cppのqueryIAudioProcessorでStudio専用のProjectScalesとTrackToolを提供しています。独立ホスト向けには、同じ照会点で既存のIToolDiscoveryと新しいIScaleProposalを公開し、edit-scale、harmony-range、edit-transactionを宣言します。公開要求の和声だけを対象に候補を返し、既存のProjectWriterによるプロジェクト同期はStudioの内部接続で使用します。 [VST3契約](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [C++ヘッダー](../sdk/cpp/include/ostf/tools_vst3_draft.hpp)

ホストは参照SDKで和声文脈を選択し、TypeScriptの encodeDraftScaleContext またはPythonの encode_draft_scale_context で送信バイトを作れます。返された提案はホスト側でステージし、元の改訂に対して確定します。公開要求のバイト表記は処理系間で同一である必要はなく、JSONの数値と区間を解釈します。同じホスト呼び出し内では同一バイトをサイズ照会とコピーに使います。 [SDK API](../sdk/API_REFERENCE.md)

Studio側の確認対象は、Studioで作成していないScoreでのコード読み取り、提案の公開IID経由での取得、第三者ホストでの確定、Studio本体での再読込です。Windows試験用モジュールでは発見・提案・保存・Undoを実行済みです。Studio製Scale Editorの公開アダプターは別途組み込みと検証が必要です。

### フォールバック置換を含むプロジェクトの読み戻し

両SDKは、置換済みの試作OSTFPをCore 5.4.0、Manifest 1.4.0、Production 0.7.0、Portable DSP 1.0.0へ投影し、新しい保持音声、ソースチャンネルのミュート、旧音声への証拠束縛を再読込で確認しました。試作側の履歴は投影元とともに保持します。

参照したStudio作業ツリーの `src/ui/OstfpPreview.cpp` の読込分岐はManifest 1.0.0・1.1.0・1.2.0を受理するため、この1.4.0成果物の読込にはStudio側の形式対応が必要です。再生選択のStudio受け入れ試験では、対象領域の新素材、元トラックのミュート、旧音声の証拠としての取得を個別に照合します。SDKの再読込結果はStudio本体の実行結果として扱いません。

## OSTFPの版と素材束縛の確認

ホストで受理条件を確認する場合は、入力を該当するSDKのOSTFP検査に渡してから、`inspectOstfpHostInventory`（TypeScript）または `inspect_ostfp_host_inventory`（Python）を呼ぶ。Manifest、Score、付随文書の保存版と、元ZIPの識別子が得られる。素材を特定するときは文書パス・リソース種別・リソースIDを組み合わせ、返されたメンバーパスを検査結果の読込APIに渡す。未束縛リソース、未解決の外部素材、必須の不透明文書はホストの受理判定に使う。Studioの読込対応版はStudio側で検証する。外部素材の宣言は `externalAssets` にあり、ホストで利用者に確認する際に参照できる。URIを取得する処理は一覧APIに含まれない。必須外部素材が未供給の場合は、一覧を作る前のパッケージ検査が失敗する。

```ts
const project = await inspectOstfp(bytes, limits);
const report = await inspectOstfpHostInventory(project);
const binding = report.bindings.find(row =>
  row.documentPath === "production.json" &&
  row.resourceKind === "productionAsset" &&
  row.resourceId === selectedResourceId
);
const asset = binding && project.readMember(binding.memberPath);
```

## OSTFP製品受入試験

`ostf-validate --candidate FILE.ostfp` は、候補Readerで検査した製品受入用データのManifest版、アーカイブとScoreの長さ・SHA-256をJSONで返す。ステージは `candidate-package`。ホストは終了コードと `error` を確認し、試験データの `expected.json` と照合できる。検査経路は候補SDKの対応範囲を対象とする。

単体の候補Coreには `ostf-validate --candidate-core FILE.ostf` を使う。候補CoreのメタデータとSong参照を検査し、ステージ `candidate-core`、`candidateCore` の版・長さ・SHA-256をJSONで返す。

SDKのインベントリの `history` から候補OSTFP内の履歴ID・エントリー・識別子を取得できる。 CLIからは `ostf-validate --candidate-inventory FILE.ostfp` を使い、成功時のJSONの `inventory` から文書・素材・束縛・履歴を取得する。既存の `--candidate` の応答にはインベントリを追加しない。[外部ホストのサンプル](../examples/sdk/candidate_host_inventory.mjs) は、終了コードとJSONの版を確認し、パッケージ版・Score版・ローカル束縛数・移行元履歴を表示する。配布CLIをPATHで解決できる場合の実行例を示す。

`node examples/sdk/candidate_host_inventory.mjs FILE.ostfp` は、インベントリと検査結果のアーカイブ識別子、およびScoreのパス・版・SHA-256を照合してから概要を出力する。固定5.4ファイルを候補として指定すると、Validatorの診断を標準エラーに返す。JSONを返さない起動コマンドでは `HOST.INVALID_VALIDATOR_RESPONSE` を返す。ローカル束縛数と未解決の外部素材IDは、その場で再生や編集が可能かを判断する際の入力になる。

`unboundResources` には、宣言済みのリソースにローカル素材との束縛がない場合に、文書パス・リソース種別・IDが入る。例えばScoreに宣言したメモ素材の束縛がなければ、そのIDがここに現れる。 `unresolvedExternalAssetIds` はManifestの外部素材宣言に対応する別の一覧である。 `requiredOpaqueDocumentPaths` は必須の不透明文書の一覧で、候補Readerが読み込みを拒否した場合はインベントリの代わりに診断を返す。

外部素材の取得には利用者の認可が必要になる。候補Validatorは取得を行わず、`onMissing: "warn"` の未解決素材は `unresolvedExternalAssetIds` に含める。ローカル素材に対する束縛数は増えない。`onMissing: "fail"` の素材が供給されていない場合、ホスト例は一覧の代わりに `SDK.UNRESOLVED_RESOURCE` を標準エラーに返す。

他の条件を満たす候補では、警告扱いの未解決素材を残したまま副題編集と5.4互換投影ができる。保存後も外部素材の宣言と未解決IDは維持される。必須素材の欠落は、編集・投影ともに読み込み段階で拒否する。

候補OSTFPで素材が不足する場合の、読み込み・副題編集・5.4投影の対応は次のとおり。副題編集と投影には、対象のCompanionや履歴に関する個別の条件も適用される。

| 素材の状態 | インベントリ | 限定副題編集 | 5.4互換投影 |
|---|---|---|---|
| Coreリソースがローカル素材に束縛済み | ローカル束縛に表示 | 束縛と素材を保持して保存 | 束縛を照合し、素材と参照を保持して出力 |
| Coreリソースが宣言済みで未束縛 | `unboundResources` に表示 | 未束縛の宣言を保持して保存 | Core素材を解決できないため `SDK.UNRESOLVED_RESOURCE` |
| 警告扱いの外部素材が未解決 | `unresolvedExternalAssetIds` に表示 | 外部宣言を保持して保存 | 外部宣言と未解決状態を維持して出力 |
| 必須外部素材が未供給 | 読み込み時に `SDK.UNRESOLVED_RESOURCE` | 読み込み時に拒否 | 読み込み時に拒否 |

[ローカル素材を保持する保存サンプル](../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs) は、選択時に控えた入力SHA-256とScoreのリソースIDを使う。実行例は `node examples/sdk/edit_candidate_subtitle_with_local_asset.mjs INPUT.ostfp ARCHIVE_SHA256 RESOURCE_ID "新しい副題" OUTPUT.ostfp`。副題編集後に対象素材を再解決してバイトを照合し、新規出力を保存・再読込する。入力が変わった場合と、出力がすでに存在する場合は拒否する。

ホストが認可を得て外部素材のバイトを用意した後は、`inspectSuppliedOstfpExternalAsset` または `inspect_supplied_ostfp_external_asset` に検査済みパッケージ・素材ID・バイト列・上限を渡す。返り値の `declaredSha256` がある場合は、取得したバイトと宣言が一致している。`null` の場合は取得したバイトの識別子だけを得る。ホストが素材を取得し、SDKがそのバイトを照合する。保存済みの束縛を変更するには別の編集が必要となる。

同じAPIを候補OSTFPにも、そこから投影した固定5.4のOSTFPにも使用できる。ホストが供給結果を一時保存する場合は、返された `archiveIdentity` と `assetId` を組として保持する。例えば投影前後で素材IDが同じでもアーカイブ識別子は異なるため、後者のManifestに対して改めて照合する。

[外部素材の照合サンプル](../examples/sdk/check_host_external_asset.mjs) は、選択時に控えたアーカイブのSHA-256と、認可後にホストが用意したローカルファイルを受け取る。例えば `node examples/sdk/check_host_external_asset.mjs candidate PROJECT.ostfp ARCHIVE_SHA256 ASSET_ID ACQUIRED_FILE` と実行する。固定5.4を検査する場合は `baseline` を指定する。アーカイブが変わっていると `SDK.STALE_ARTIFACT` を返す。

```text
node examples/sdk/candidate_host_inventory.mjs portable-dsp.candidate.ostfp
```

履歴の中身を開く場合は復元操作を使用する。

候補OSTFPの受入用入力は、SDKをビルドしてから `node examples/sdk/prepare_studio_candidate_fixture.mjs NEW_DIRECTORY` で生成できる。第2引数にインストール済みnpmパッケージの `dist/index.js` を指定できる。固定5.4のPortable DSP例04から候補OSTFPと `expected.json` を出力する。生成時に元の5.4 ZIPを復元してバイト一致を確認し、履歴ID・SHA-256・バイト長を期待値に記録する。候補版に対応する製品ビルドで開き、表示されたCore・Manifest版、素材の取得、履歴の保持を照合する。編集後に再保存して読み戻し、未変更素材と履歴のハッシュ、変更されたScoreと依存文書の束縛を確認する。

草案スキーマとAjvを指定した配布試験は、同じ隔離インストール済みnpmから `studio-candidate-fixture/` を生成する。製品試験に持ち込む前に、配布ディレクトリを `node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY` で検査する。これによりnpm、wheel、草案・候補スキーマ、入力OSTFP、期待値の同一性を同じ検証記録で照合できる。 同じ配布検証では隔離npmのConverterで曲名を編集した単体OSTFとOSTFPを作り、受入チェッカーの出力と両Scoreの完全バイト識別子を比較する。この実行結果は `studioCandidateFixture.sdkControlChecks` に記録する。

受入用の `portable-dsp.candidate.ostf` は、同じディレクトリのOSTFPに格納されたScoreと完全に同じバイト列。単体OSTFとOSTFPをそれぞれ読み込み、Coreの版・バイト長・SHA-256を `expected.json` の `standaloneScore` と `score` に照合する。

Portable DSP例04のScoreタイトルだけを変更する受入ケースでは、再保存したファイルを `node examples/sdk/check_studio_candidate_roundtrip.mjs EXPECTED_JSON SAVED_OSTFP EXPECTED_TITLE` で検査できる。第4引数でインストール済みSDKの入口を指定できる。比較には、期待値ファイルと同じディレクトリにある元の候補OSTFPを使う。成功時は入出力とScoreの識別子、保持した素材・履歴の件数、復元した元5.4 ZIPの履歴IDと識別子をJSONで返す。元と再保存後の候補ZIPから移行元を独立に復元し、両者の完全バイトを比較する。復元した元ZIPのSHA-256と長さは、固定Portable DSP例04の原典台帳の識別子とも照合する。

曲名と副題を変更したケースでは、単体OSTF・OSTFPともに末尾へ `--subtitle EXPECTED_SUBTITLE` を追加する。例えば `node examples/sdk/check_studio_candidate_roundtrip.mjs expected.json saved.ostf "新しい曲名" --subtitle "新しい副題"` を使用する。配布試験では隔離npmのConverterで両形式を作り、Scoreの完全バイト識別子とOSTFPから復元した元ZIPを照合する。対照試験の実行結果は `studioCandidateFixture.sdkSubtitleControlChecks` に記録する。

曲名を維持して副題だけを変更した場合も、現在の曲名と `--subtitle EXPECTED_SUBTITLE` を指定する。チェッカーは副題の変更と曲名の保持を照合する。配布試験でこのケースを実行した結果は `studioCandidateFixture.sdkSubtitleOnlyControlChecks` に記録する。

この限定編集の受入ケースでは、パッケージのManifestを比較する際にScore記述子と同梱文書記述子のSHA-256欄だけを比較対象から外す。候補Readerが各SHA-256と実メンバーの一致を検査する。パッケージの題名、素材・外部素材の宣言、メタデータ、履歴などに変更があれば、限定編集の期待と異なるため受入チェッカーは拒否する。

Production SessionとPortable DSPは、編集前の本文に新しいScoreのSHA-256と、既に参照がある場合は新しいProduction SessionのSHA-256を適用した期待値と比較する。例えばミキサー設定を変えたうえで各ハッシュを正しく更新しても、曲名・副題の限定編集としては拒否する。

配布試験では、候補Readerで読み込める状態に保ちながら、パッケージの題名だけを追加で変更したケースと、ミキサー設定を変更して関連ハッシュを更新したケースも作る。両方が受入チェッカーで拒否された結果は `studioCandidateFixture.sdkUnexpectedChangesRejected` に記録する。

配布試験では、初期状態・曲名のみ編集・曲名と副題を編集・副題のみ編集の4組について、単体Coreのほか、OSTFP内のManifest、Score、Production Session、Portable DSPを公開予定スキーマでも検査する。結果は `studioCandidateFixture.publicSchemaChecks` に記録する。

単体OSTFを読み込んで同じタイトル編集を行った場合は、上のコマンドに `SAVED.ostf` を渡す。候補Coreとして読めること、元の単体Scoreが期待値およびパッケージ内Scoreの識別子と一致すること、タイトル以外のJSON値が維持されることを検査する。

単体Scoreの保存には、読み込み時の識別子を渡して `replaceCandidateCoreTitle` / `replace_candidate_core_title` を使用できる。この受入ケースのOSTFP側に対応するSDK操作は `replaceCandidateScoreTitle` / `replace_candidate_score_title`。候補ZIPを開き、Scoreタイトルと依存ハッシュを更新して再保存する。素材と履歴は保持する。対応範囲はSDKのAPIリファレンスに記載する。

同じ操作を配布CLIから呼ぶ場合は `ostf-convert set-candidate-score-title CANDIDATE.ostfp "New title" OUTPUT.ostfp` を使う。成功時のJSONには元ZIPと出力ZIPの長さ・SHA-256、再束縛した文書のパスが含まれる。既存の出力ファイルは `CLI.OUTPUT_EXISTS` で拒否する。

Studioコミット `d37a1d1` の既存プレビュー経路はManifest 1.0.0、1.1.0、1.2.0を受理する。後続のWindowsビルドでは、候補の読取専用経路を `--startup-smoke` で確認した。SDKが生成した単体候補・候補OSTFPと、独立したSDKのConverterで曲名を変更した候補OSTFPを開けた。編集済みファイルのバイトはStudioで開いた前後で一致した。Studio本体による候補の編集・再保存は未検証。[実行ファイルと入力の識別子](PROGRESS.md)

Studioの `7e1dbd8f933f86371fea7717df0cacfdaf704675` の `src/ui/OstfpPreview.cpp` にある `readOstfpPreview` をソース上で確認した。

| 読込経路 | ManifestとCoreの組み合わせ |
| --- | --- |
| Studio Preview | 1.0.0は4.3.0・5.0.0。1.1.0は5.1.0も受理候補。1.2.0は5.2.0も受理候補。 |
| SDKの基準読込 | 1.4.0と5.4.0。 |
| SDKの6.0草案読込 | 2.0.0-draft.1と6.0.0-draft.1。 |
| SDKの6.0候補読込 | 2.0.0と6.0.0。 |

製品受入では、対応ビルドの識別子、入力のアーカイブ識別子、操作対象、保存したファイルを記録し、同じ候補用チェッカーで出力を照合する。ホストのサンプルで確認した古い識別子の拒否と既存出力への非上書きは、製品側の保存操作でも個別に確認する。

製品試験ではチェッカーに `--product-build BUILD_FILE` を渡せる。照合に成功したJSONの `declaredProductBuild` に、指定したローカルビルドファイルの名前・SHA-256・バイト長が入る。チェッカーは保存結果を検査し、どの製品が実際に保存したかは試験実施者が実行記録に残す。オプションを省略したSDK対照試験の出力に製品ビルド欄はない。

Previewでは上記の版に加え、ZIP全体80 MiB、通常読込メンバー4 MiB、音声16 MiBなどの実装上限が適用される。外部素材宣言を含むパッケージも拒否する。これは当該実装の受理条件であり、ファイル形式自体の上限ではない。

基準資料を展開しTypeScript SDKをビルドした後、新規ディレクトリを指定して以下を実行する。

```powershell
node examples/sdk/studio_ostfp_acceptance.mjs artifacts/studio-acceptance-run
```

固定例05の原本、6.0草案に移行したZIP、5.4へ投影したZIP、およびSDKによる期待値JSONを出力する。上記のPreview実装では3件ともManifestの版で拒否される見込み。対応したStudioのビルドでは、対応表に該当するファイルを実際に開き、ファイル名ごとに受理結果、保存済み代替音声のRegion ID、再生に使われた素材の識別子を期待値と照合する。製品試験結果にはStudioのビルド識別子を記録する。SDKの検査合格と製品での再生確認はそれぞれ記録する。

## Scale Editor製品の公開IIDでの受入

Production Session付きの5.4・6.0候補OSTFPでも、両言語の隔離SDKで実製品提案を確定し、Scoreと構成を照合した。ツールと音源の順序、バイパス、利用不能時の方針、束縛された試験用状態バイトを保持できた。Windows Synth版の既定コンポーネント状態は、候補OSTFPから別インスタンスへ再適用し、再取得バイトと公開提案の一致を確認した。ウィンドウ幅を1120から1320に変更した状態でも同じ照合が通過した。他の設定とコントローラー側の状態は未検証。

隔離配布の製品試験では、同じ提案を両SDKで確定する。5.4と6.0候補で、再読込後のScoreのバイト一致、競合拒否、Undoによる元のZIPの復元を確認した。Studioアプリと第三者DAWの往復では、候補の編集保存およびツール構成の復元が残る。

2026-11-29に、公開IIDを備えたWindows Synth版をStudio本体に依存しないプローブで発見した。隔離配布のTypeScript参照ホストで製品が返した提案を5.4と6.0候補に確定し、単体Scoreの出力と再読込したOSTFPのScoreバイトの一致、競合拒否、Undo後の原本一致を確認した。Python参照ホストでもCore 5.4／OSTFP 1.4の確定・再読込・Undoを確認した。[ビルド識別子と実行範囲](PROGRESS.md)。

Studioのコミット `e9f97ca54831e467b3029a47e140ac5cdd3d4f76` で確認した `src/plugins/scale/ScaleEditor.cpp` の `Processor::queryIAudioProcessor` は、Studio内の `trackToolId` と `projectScalesId` を実装し、他のIIDはJUCEの既定処理に渡す。Windowsの既存Effects版・Synth版では、最小ホストによるOSTF Toolsの公開IID照会が `tresult 1` を返した。試験したバイナリの識別子は [進捗記録](PROGRESS.md) を参照する。

この受入試験で使うScale Editorは、同じVST3コンポーネントから [OSTF Toolsの発見とScale提案の公開契約](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) を提供する。ホストが作成したコードを含む選択範囲を公開契約で渡し、提案をホストの明示操作で確定する。候補 `.ostf` ではScaleイベントを、候補 `.ostfp` ではScaleイベントと対応するツール構成を保存し、再読込した内容を照合する。公開IIDの照会を通過する製品ビルドで、競合拒否とUndoも確認する。
