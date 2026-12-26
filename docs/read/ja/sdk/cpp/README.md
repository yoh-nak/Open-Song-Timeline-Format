<a id="c-sdk-development-preview"></a>

# C++ SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/cpp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/cpp/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/cpp/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/cpp/README.md)



<a id="ostfp-stable-reading"></a>

<a id="stable-ostfp-reading"></a>
## 安定したOSTFP読書

安定した源の契約カバーはOSTFP 1.4.0/Core 5.4.0およびOSTFP 2.0.0/Core 6.0.0読書にバインドしました。 ZIP32は、保存されたか、メンバーとASCIIのパスを保護することでカバーします。 プロジェクトの編集、メディアの再生、ZIP64および残りのインターフェイスは別の規模を持っています。

用途 `inspectOstfpReadOnly` 記憶のためにまたは `readOstfpReadOnly` ホスト ストリーム。 サポートされているパッケージは、検証済みのスコアの概要を返します。 バージョンのペアがホストに委任されている場合、結果は宣言されたバージョンと空の概要を処理します。 C++ ソースの互換性のために選択した SDK から再構築します。

[互換性スコープ](../../../../../sdk/SCOPE.json) · [SDK 1.1.27](../../../../releases/receipts/SDK-1.1.27.json)

このC++17 SDKを使用して、ネイティブアプリケーションでパッケージ化された曲のタイトルとトラックを表示したり、ホスト内の互換性のあるVST3ツールを発見したりできます。

[アプリの用途からSDKを選ぶ（C++・Rustの実行例付き）](../../../../OVERVIEW.ja.md#choose-sdk)

[図解APIリファレンス](../reference/cpp/README.md)

`include/ostf/tools_vst3_draft.hpp` VST3 コンポーネントを取得したホストのプロジェクトの発見インターフェイスと限定読み手を宣言します。ホストのSteinberg VST3 SDKヘッドに反して構築します。ヘッダーは、SDKのTUID レイアウトと呼び出しコンベンションを使用します。ヘッダー自体がVST3バイナリーを充電しない。

独立した固定には、プロセス内のC++コンポーネントモックが使用されます。C++17コピーで実行し、含まれるルートを含む。 `pluginterfaces/`.

```sh
c++ -std=c++17 -I sdk/cpp/include -isystem "$VST3_SDK_ROOT" \
  sdk/cpp/tests/tools_vst3_discovery.cpp -o artifacts/ostf-tools-vst3-discovery
./artifacts/ostf-tools-vst3-discovery
```

ホストは、デコードされたJSONを別々に認証し、交渉します。原住民の固定には、参照所有権、成功したコピー、不一致な特定の長さ、線の上のサイズ、IIDが欠けているコンポーネントが含まれています。それはまた、失敗したリクエスト、ゼロインターフェイスで成功、失敗したサイズの読み込み、そして失敗したコピーを区別します。失敗のケースは、通話者の出力を保存し、取得した参照をリリースします。見る The [インタビュープロジェクト](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) ワイヤー契約および実質のプラグインチェックを上回るために。

プラグインアダプターを表示するには、 `IToolDiscovery` オーディオコンポーネントから `queryInterface` 使用する `discovery_iid` コンポーネントの参照所有権に関する条約実施 `getToolDescription` 返すことによって `writeToolDescription(stableJson, buffer, capacity, size)`」プラグインが実際に実行する操作に安定したUTF-8 JSONを供給します。助手はバイトに仕え、バッファー契約を執行します。ホストは、宣言された業務を別々に交渉する。

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## スコアに保存したテンポでオーディオの境界を求める

波形を保存済みのスコアに合わせるときは、Coreの元のバイト列を ostfElapsedSourceSampleFrames に渡します。四分音符が480 tick、120.1 BPM、44,100 Hzなら、最初の1 tickは正確に55125/1201フレームです。Rustの elapsed_sample_frames でも同じ分数になります。C++エディターでテンポを編集中なら、編集後の概要を ostfElapsedSampleFrames に渡すと、画面上のテンポで計算できます。

Core 5.4.0または6.0.0で、開始位置 startTick（含む）、終了位置 endTick（含まない）、サンプルレート sampleRateHz（1～768000 Hz）を指定します。有効な空区間は0/1です。C++プレビューはtick 0から始まるテンポマップ全体を検査します。選択区間の十進テンポは、正規化した係数が符号なし128ビット、10の指数が−38～38の範囲に収まる必要があります。各区間と累計の既約分数は分子・分母がそれぞれ符号なし64ビットです。演算範囲を超えると SDK.RESOURCE_LIMIT になります。

<a id="identify-a-recording-chosen-by-the-user"></a>
## 利用者が選んだ録音を照合する

C++製DAWで単体スコアの録音を再リンクする例です。Daybreakの元テイクと別テイクはファイルサイズが同じです。利用者が選んだ録音を、スコアに保存されたSHA-256で照合できます。SDKには上限付きで取り込んだスコアと録音のバイト列、素材IDを渡し、どのファイルを開くかはDAWが決めます。

![Daybreakの2つのテイク](../../../../images/workshop/ja/recording-identity.svg)

リポジトリのルートで、後述のCMake設定を使って読み取り専用サンプルを構成します。生成した実行ファイルで次の2つを試せます。2回目の別テイクではSDK.STALE_ARTIFACTが返ります。スコアにハッシュがなければ、実測値と「No saved SHA-256」が表示されます。

```sh
cmake --build artifacts/cpp-host --target check_recording
artifacts/cpp-host/check_recording examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/base.wav
artifacts/cpp-host/check_recording examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/variation.wav
```

[check_recording.cpp](../../../../../examples/sdk/check_recording.cpp)

<a id="original-byte-storage"></a>
## オリジナルバイトストレージ

含める項目 `ostf/byte_sequence.hpp` 独自の入力スナップショットと制限範囲のコピーのために。 `ByteSequence::capture` 入力ベクターのプライベートコピーを作成します。 `copyRange` 数値を確認し、結果の限界、その後半開いた間隔を確認します。検査 `ByteError::code()` SDKの診断についてこれらのAPIをコントロールテープに使用します。Windowsの実施について `identify()` バイトの長さと低箱 SHA-256 を使用して返します。 [ウィンドウ CNG](https://learn.microsoft.com/en-us/windows/seccng/creating-a-hash-with-cng)」リンク `sdk/cpp/src/byte_identity_win.cpp` とのこと `bcrypt`」非Windows構築では、オプションパッケージリーダーはシステム OpenSSL 3 Crypto ライブラリを使用します。背景を構築する `sdk/cpp/src/byte_identity_openssl.cpp` そしてリンク `OpenSSL::Crypto` それを別々に編集する場合。ZIPだけのターゲットは、この依存から独立しています。 [オープンSSL EVP 消化 API](https://docs.openssl.org/3.0/man3/EVP_DigestInit/)

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/byte_identity_win.cpp sdk/cpp/tests/byte_identity_win.cpp -lbcrypt -o artifacts/ostf-cpp-byte-identity.exe
& (Resolve-Path artifacts/ostf-cpp-byte-identity.exe)
```

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/tests/byte_sequence.cpp -o artifacts/ostf-cpp-byte-sequence.exe
& (Resolve-Path artifacts/ostf-cpp-byte-sequence.exe)
```

<a id="ostfp-prefix-inspection"></a>
## OSTFP プレフィックス検査

含める項目 `ostf/ostfp_prefix.hpp` そして呼び出す `inspectOstfpPrefix(bytes, maxByteLength)` 入力を維持し、その主要なミメタイプとマニフェストの地元の指導者を認識する。結果は範囲 `local-header-prefix`」中央ディレクトリの一貫性、マニフェストJSON、CRC、資産チェックおよび参照解像度は、パッケージの完全な読者を必要とします。

<a id="stored-zip32-member-inventory"></a>
## ZIP32 メンバーリスト

`inspectOstfpStoredZip` 中央および地元のメタデータ、メンバーCRCおよびアーカイブ、メンバー数および拡張ビット制限をチェックします。正確な入力バイトを注文されたメンバーパスとバイトランジで返します。サブセットは、通常のASCII ルートで物理的な順序で ZIP32 ファイルレコードを密接に保存しています。Deflate、ZIP64、追加フィールド、データ説明とディレクトリは、より広い読者が必要です。Manifest JSON、SHA-256の結合と音楽参照はこの検査の外です。

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/tests/ostfp_stored_zip.cpp -o artifacts/ostf-cpp-stored-zip.exe
& (Resolve-Path artifacts/ostf-cpp-stored-zip.exe) CANDIDATE.ostfp
```

<a id="reading-and-verifying-a-selected-member"></a>
### 選ばれたメンバーの読み方と検証

`readMember(path, maxByteLength)` 正確なメンバーコースのための独自のスナップショットを返します。 `readVerifiedMember(path, expected, maxByteLength)` また、バイトを返す前に、供給されたバイトの長さとSHA-256の下落ケースをチェックします。リンク `ostfp_member_identity.cpp` アイデンティティの背景、例えば、 `byte_identity_win.cpp` とのこと `bcrypt` Windows でホストは、関連する明確な宣言から期待されるアイデンティティを提供します。

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/src/ostfp_member_identity.cpp sdk/cpp/src/byte_identity_win.cpp sdk/cpp/tests/ostfp_member_identity_win.cpp -lbcrypt -o artifacts/ostf-cpp-member-identity.exe
& (Resolve-Path artifacts/ostf-cpp-member-identity.exe) CANDIDATE.ostfp MEMBER_PATH BYTE_LENGTH SHA256
```

<a id="verifying-decoded-manifest-declarations"></a>
### デコード化された宣言の検証

`verifyOstfpManifestMembers` ホスト JSON デコーダーにマニフェストの正確で制限されたスナップショットを送信します。デコーダーは、誤ったまたは曖昧な JSON を拒否し、地元のメンバーの声明を提供しなければなりません。SDK は、スコアバイトを返す前に、 5.4 または候補バージョンのカップリング、正確なコースカバー、長さ、SHA-256 をチェックします。リンク `ostfp_manifest_members.cpp` アイデンティティの裏側。完全なJSON/スケジュール認証、外部メディア、スコアセマンティックおよび参照は別々に残ります。

ホストは利用を許可したローカルファイルを選び、不変のバイト列を `preflightOstfpExternalAssets`に渡します。まずローカルのメンバーを照合し、ホストが定めた総バイト数の上限内で、渡された素材と宣言済みのSHA-256を照合します。結果にはアーカイブ原本の識別情報、解決できなかった任意素材のID、対象IDとManifest内の位置付きの外部素材の診断が含まれます。ホストがファイルを選択し、プロジェクトの原本を保持します。アーカイブや引数のエラーには `ByteError`.

Build `inspect_ostfp_read_only` とのこと `OSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON` を付けてOSTFP引き継ぎの共通サンプルを実行し、 `--cpp-reader` C++の結果をPython・JavaScriptと照合します。このプレビューは外部素材の確認に対応します。素材の紐付け、再生、レンダーには個別の検証が必要です。 [共通の引き継ぎサンプル](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

オプションのCパッケージライブラリでは、ネイティブホストが自分で確保したバッファを使って同じ事前確認を実行できます。 `OSTF_CPP_BUILD_PACKAGE_C_ABI=ON`でビルドしてインストールします。独立したCMakeプロジェクトでは `package_c` のコンポーネントを `ostf_cpp` そしてリンク `ostf::package_c`をリンクします。パッケージABIの版は専用のAPIで確認できます。 [Cヘッダー](../../../../../sdk/cpp/include/ostf/package_c.h) · [Cの呼び出し例](../../../../../examples/sdk/check_ostfp_package_c.c)

<a id="optional-manifest-json-decoder"></a>
### オプション マニフェスト JSON デコーダー

渡す `ostf::decodeOstfpManifestJson` デコードとして、 `verifyOstfpManifestMembers`」建設 `src/ostfp_manifest_json.cpp` jsoncons 1.5.0 は root を含みます. jsoncons は Boost ソフトウェア ライセンス 1.0 の下で別々に取得されます。アダプターは、複数のキー、コメント、トラリングデータ、UTF-8 が無効で、64 レベルを超えるスイッチを拒否します。バイテ確認に必要な地元のメンバーの請求を解除します。完全なスケジュールと音楽参照認証が開放されます。

読書の例も受け入れます。 `PROJECT.ostfp DOCUMENT_PATH RESOURCE_KIND RESOURCE_ID`」SHA-256を印刷するバイトは、 `ostf::readOstfpDeclaredResource`.

用途 `ostf::readOstfpEmbeddedAsset(archive, id, maxManifestBytes, maxMemberBytes)` 通話者が既に内蔵資産IDを知っている場合。ドキュメントパッサーが資源アイデンティティを提供する場合、使用 `ostf::readOstfpBoundResource(archive, documentPath, resourceKind, resourceId, maxManifestBytes, maxMemberBytes)`」両方とも、独立したバイトのスナップショットを返す前に、地元のマニフェストメンバーの主張をチェックします。無効な結合ターゲットと複数の結合キーが失敗 マニフェスト解読。失われた検索結果 `SDK.ASSET_NOT_FOUND` 成功した検証後。利用 `ostf::readOstfpDeclaredResource` に同じ引数を渡すと、Score、Production Session、Portable DSP、Musical Expressionの参照元宣言も検査します。固定版5.4のパッケージではGenerative MusicとReproducibilityの台帳にも対応します。Reproducibilityの検索は資源グラフの参照切れ、依存の重複、循環も調べます。完全な意味検証と外部素材の取得は今後の対応です。読み取り専用のScore準備ではScoreメンバーとManifestの宣言を確認します。次を呼び出してください。 `ostf::verifyCandidateCompanionScorePins` 明示的に、プロデュースセッション、音楽表現およびポータブルDSPプロフィールのバージョンおよびスコアピンを確認するために、宣言された文書および修正IDおよび宣言されたプロデュースSHA-256依存性を含む。また、閉鎖された準備済み配布セッション 0.1.0 スナップショットとスコアアイデンティティ形式、スナップショットの状態、状態レビュー 0 スコアドキュメントとレビューID、SHA-256 とバイトの長さをチェックします。選択した訪問は、スコアの概要で「最終パフォーマンスプラン」に属する必要があります。ロスターが提供される場合、検証人は参加者のIDとタイプ、権威会員および割り当てられたスコアトラックをチェックします。イベント再生はこのチェックの外に残ります。利用 `ostf::inspectCandidatePreparedSessionRoute` Visit セグメントとゼロベースのアンカーインデックスで確認された最終計画を取得する。セッションなしの候補者は、空きオプションを返します。読むだけの例が受け入れられる。 `--prepared-session-route` 選択したプランを Visit セグメントおよびパーツ設定、アンカー Visit ID およびゼロベースのアンカー インデックスで印刷する。

TypeScript SDK を構築した後、実行 `node sdk/cpp/tests/ostfp_score_binding_fixtures.mjs artifacts` リポジトリの根から。ブロックされた 5.4 参照を、AGENTS.md の bootstrap コマンドで準備します。ポータブル DSP 候補者 OSTFP、生成されたテスト固定ディレクトリ、および準備された 5.4 例ディレクトリを、実行可能な構築に必要な 3 つの引数として送信します。 `tests/ostfp_manifest_json_win.cpp`」生成されたファイルは、スコアレジストリチェックを実行し、意図的に SDK フィクションを解除します。

<a id="windows-native-module-smoke-test"></a>
## Windows Native モジュール タバコテスト

LLVM-MinGW C++ コピーラーと同じヘッダー ルーツを使用して、PowerShell を使用します。充電器も構築をサポート `NDEBUG`.

以下の2ファイルをビルド後、`artifacts/curve-editor-fixture.vst3` を `--fixture --parameter-audio` 付きでローダーに渡します。プローブは `IEditController` で通常のVST3ゲインクラスを読み取り、コントローラーを更新し、`IParameterChanges` でオフセット0に正規化値をキュー登録します。モノラルのFloat32サンプル4個で35%、25.5%、復元後の35%を確認します。コントローラーだけへの書き込みや、拒否された0以外のオフセット指定では音声のゲインは変わりません。JavaScriptとPythonの提案ホストは個別に試験します。

```powershell
clang++ -std=c++17 -static -shared -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/curve-editor-fixture.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/ostf-tools-vst3-loader.exe
& (Resolve-Path artifacts/ostf-tools-vst3-loader.exe) (Resolve-Path artifacts/curve-editor-fixture.vst3) --fixture
```

充電器は、Windowsモジュールを直接開き、工場に電話し、それぞれのオーディオコンポーネントで共有 IID を尋ねます。固定モードでは、1つのスピードツールと1つの普通のコンポーネントを期待します。別のプラグインを調べるには、その VST3 パッケージ内の Windows モジュールへのコースを通過し、それを無効にします。 `--fixture`」充電器は描写を印刷し、オーディオコンポーネントが数える。Exit 3 は、適切なコンポーネントなしで完成した発見を意味します。Exit 4 は、モジュール、コンポーネントライフサイクル、または発見エラーが発生したことを意味します。探査は工場の発見をカバーし、DAWパンドルスキャン、運用交渉、編集には別々のテストが必要です。

Windows向けの配布ワークフローは、同じモジュールとプローブをVisual Studioでビルドします。`pluginterfaces` が `$vstSdk` の下にある場合は、上のコンパイラーコマンドと同じビルドを以下のCMakeコマンドで実行できます。

```powershell
cmake -S sdk/cpp -B artifacts/windows-vst3 -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON "-DOSTF_CPP_VST3_SDK_ROOT=$vstSdk"
cmake --build artifacts/windows-vst3 --config Release --target ostf_vst3_fixture_probe ostf_vst3_gain_fixture
```

Visual Studioジェネレーターは `ostf_vst3_fixture_probe.exe` と `ostf_vst3_gain_fixture.vst3` を `artifacts/windows-vst3/Release` に出力します。[保存状態の再現試験](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)で、最初の2つのバイナリ引数に指定できます。

インストールされた TypeScript および Python SDK に本土固定の説明器を移行するには、 `OSTF_VST3_PROBE` 実行可能な充電と、 `OSTF_VST3_FIXTURE` 再構築された匿名の固定に、その後配布チェックを実行します。予想される修正と運用を確認し、ホストが無視した場合の適用性を拒否する。 `edit-transaction`. [配布チェック](../../../../../tools/check_sdk_distribution.mjs)

Windows Loader の固定モードには、スピード提案が必要です。 `readVelocityProposal` 発見後。配布チェックは、返却された変更を確認し、OSTF スコアとOSTFP プロジェクトを保存し、再開後に正確なスコア バイトを比較します。OSTFP ケースはまた、ユーティリティと楽器の保存された順序とユーティリティに結びついた不透明な状態のバイトをチェックします。Python が提供されると、それぞれの SDK は他の SDK の出力を再開します。ホストは書き込みと取引を所有しています。

使用するもの `--class-id HEX --state FILE`探査機は、明示的に提供されたファイルから選択したコンポーネントに65,536バイトまで移動します。 `setState` 初期化後の読書のみの流れを通じて。とのこと `--capture-state FILE`その後、65,536バイトまで節約します。 `getState` 求められた道へ。配布チェックソースは、保存されたプロジェクトの明示的に結びついた状態からバイトを回復します。固定は修正後変更された提案を返し、不一致状態を拒否します。コントローラーの復元および各プロバイダー特定の州コンテナは、ホストの責任を残します。

ソンダは、各オーディオクラスIDを32ヘクサデシマル数字として、ガイドフィールドのカノニック順序で印刷します。保存されたIDを送信する `--class-id HEX` 提供されたモジュールに合致するオーディオクラスのみをインスタントする。ヘクサデシマル事件は無視されている。原住民配布テストは、報告されたIDをVST3として保存します。 `pluginId` 価値観と再開後にそれらを使用して、ツールと通常のクラスを解決します。この条約は、探査固定に適用されます。既存のホスト特性 `pluginId` ストレッチは無視です。

以前のスケールプロジェクトに合致するためには、 `IScaleProposal` とのこと `scale_proposal_iid` 宣言する `edit-scale` のために `harmony-range`」ホスト通話 `readScaleProposal` コア・ハーモニーはJSONとしてWindows サークルは、この要求を受け入れる。 `--scale-context FILE`」地元の配布チェックは、ホストSDKを通じてフィクションの提案を完了し、OSTFPを再開し、Undoが以前のバイトを復元することを確認します。

運送のための共同提案、展示 `IToolProposal` とのこと `tool_proposal_iid`」独立したWindows探査機は、交渉された要請を通じて `--proposal-request FILE`」固定にはスピード提案と同じ IID を超えるテスト延長が含まれています。ホストはまだ有料負荷認証、トランザクションおよび Undo を所有しています。 [運送プロジェクトの共同提案](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)

前回の議案と合致するため、議案を解説する。 `INoteSplitProposal` とのこと `note_split_proposal_iid` 宣言する `split-notes` のために `note-selection` とのこと `edit-transaction`」ホストが利用できる `readNoteSplitProposal` UTF-8 は、共有フィクションから選択します。ウィンドウズ探査機がこの要請を接続する `--note-split-selection FILE`」SDKのノート分割提案パッサーで回答を確認し、ホストエディットをスケジュールする前に回答を確認します。 [合意分割契約](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#ノート分割提案)

<a id="score-overview-and-vocal-references"></a>
## スコア概要と音声参照

読まれたみのスコア概要は、リリック文書、フレーズ、ユニット、音声および調和参照をチェックします。音声パフォーマンスでは、トラックとクリップ、明確なノートID、および音声スコーディングの調整をチェックします。Phoneme ノート 参照と曲線 ノート ターゲットは、明確なセットまたは、無視された場合、そのクリップの調整されたノートを使用します。読者は、ターゲットノートの半開いた間隔内で選択されたイベントタイミング、標準値、フィッチポイントをチェックします。

これらのチェックが戻ってくる。 `SDK.UNRESOLVED_RESOURCE` 欠けている参考と、 `SDK.INVALID_STRUCTURE` 無効な所有権または制限について。概要 API は、読みのみのプロジェクションです。コードとスケールスペースは、著作ID、スコアティックランジ、および文書の順序で選択的なラベルを表示します。スケールスペースはまた、明確に指定されたターゲット、トニック、および間隔を示しています。コードスパンは、著作の根、バス、間隔、音声をあらゆるものに暴露します。音声は、繰り返しフィックを保存し、欠席のスピードと明確なゼロの入力を区別します。インターバルとターゲットライトは、著名な順序を維持します。オプションの曲スケールフィールドは、著作曲幅広いスケール定義を報告します。ostfEffectiveKeyScale(スコア、チック)を使用して、無論の効果的なキーからカノニックの間隔を引き出します。それは、アトナル、未定、未知または曖昧なキーのための空の結果を返します。消費者を更新された概要構造に反して復活させる。フルコアコンフォーマンス、フォネム解釈、歌う合成はその範囲外に残ります。

<a id="track-direction-overview"></a>
## トラック・ディレクション概要

各トラックの方向の声明を見るために、読むだけのCLIを使用して OSTFP をチェックします。例は、効果的なキースケール検索のための選択肢のスコアティックを受け入れる。

~~~sh
./inspect_ostfp_read_only project.ostfp 960
~~~

C++で読む `overview.tracks[i].directions`」各項目には著作権ID、タイプおよびスコアティックが含まれています。空っぽ `durationTicks` ポイントを指定する。長さは半開い範囲を表します。パラメーターフィールドは、 `playingRole`, `pitchRange`, `improvisation`, `phrasing` そして、 `vocalFreedom`」売り手の支払い負担は、オリジナルのスコアバイトを使用して保存することができます。指向を読むことは、実行、フレーズ選択、再生を呼び出しに残します。

<a id="deflate-zip32-members"></a>
## デフライト ZIP32メンバー

インスペクトOstfpZip32を原料のデフライト通話で呼び出すか、 src/ostfp_deflate_zlib.cpp をコピーし、zlib をリンクして ostf::inflateOstfpWithZlib を使用します。Windows テストでは zlib 1.3.2 を Zlib ライセンスの下で使用しました。読者の限界は、割り当ての前に拡張サイズを宣言し、CRCとマニフェストのアイデンティティを拡張し、オリジナルのアーカイブビットを保存する前にチェックします。サインおよび未サイン ZIP32 データ説明は、非リーダー エントリーの後に受け入れられ、中央ディレクトリに反してチェックされます。中央局の命令は、物理的なメンバーの命令とは異なります。Windows フィクションは、保存された説明者と逆転中央ディレクトリのエントリーを含む Deflate 説明者を実行します。InspectOstfpZip を使用して、固定サイズの ZIP64 エンド レコードとサイズ/オフセットの追加フィールドを搭載した ZIP64 シングルディスクに接続します。一般的な追加フィールドは、このサブセットの外に残ります。メンバーパス UTF-8 を可能にする OstfpUnicodePathKey を提供します。通話は、ユニコード15のレパートリーとNFCをチェックし、同じユニコード15の完全なケースフラットキーを返す必要があります。C++ リーダーは UTF-8 と相対パス構造を有効にし、正確な検索名称を保存します。オプションの ostfp::ostfpUnicode15PathKey の src/ostfp_unicode15.cpp での実装は、この呼び出しを提供します。生成されたテーブルは、共有 Unicode 15.0 レパートリーとフォルダーを使用し、UNICODE-LICENSE の下で使用します。ツール/build_cpp_unicode_paths.py と Unicode 15.0 または 15.1 データでそれらをリジェネートします。Windows テストには ZIP64 メンバー解像度、不適切なロケーターの拒否、サインおよび未サインの ZIP64 記述、および上の 32 ビットで圧縮されたサイズの誤解が含まれています。

独自のユニコード差別テストを実行して、Python sdk/cpp/tests/ostfp_unicode15_vectors.py artifacts/ostfp-unicode15-vectors.txt でケースを生成します。sdk/cpp/src/ostfp_unicode15.cpp を sdk/cpp/tests/ostfp_unicode15_vectors.cpp と組み合わせ、生成されたファイルを唯一実行可能な引数として通過します。Python 3.13.9 は記録された実行に使用されました。

公式のNFCメンバーシップケースでは、ダウンロードされた Unicode 15.0.0 テストファイルを第 2 回生成器論文として入力してください。発電機はSHA-256を検証し、公式NFCコラムを使用して、それぞれの入力がすでにNFCであるかどうかを判断します。受け入れられた入力の場合、予想されるキーは、ピンクされたフィールドとPython NFCを使用します。 [ユニコード 15.0.0 NormalizationTest.txt](https://www.unicode.org/Public/15.0.0/ucd/NormalizationTest.txt)

ホストルーティングでは、IDIDOstfpDeclaredVersions は ZIP 検査の後、Manifest パッケージと Score バージョンを読み取ります。読者を選択した後、プロフィールとメンバーの認証を実行します。

TypeScript SDK を構築した後、サンプルフレームベクターを生成する `node sdk/cpp/tests/ostf_sample_frame_vectors.mjs artifacts/ostf-sample-frame-vectors.txt`。Windows用Manifestテストの実行形式に、ベクトルファイルを任意の第4引数として渡します。C++で検査対象とする数値範囲内で、C++の分数計算とTypeScript SDKのBigInt演算を照合します。

対象の [OSTFP ホスト 例](../../../../../examples/sdk/inspect_ostfp_read_only.cpp) 呼びかけ `inspectOstfpReadOnly` 明確な一つで `OstfpReadOnlyLimits`」下のCMake オプションで構築し、その後 1 つの OSTFP ファイル名を入力します。JSON を成功に印刷し、SDK を失敗に診断します。A `requires-host-reader` 結果は、ホストが自分の遺産ポリシーで評価するために宣言されたバージョンを持ちます。

<a id="cmake-targets"></a>
## CMAKの目標

追加 `sdk/cpp` とのこと `add_subdirectory` そしてリンク `ostf::zip` ZIP検査とユニコードパスキー。設定 `OSTF_CPP_BUILD_PACKAGE_READER=ON` リンクへ `ostf::package` JSON、Deflate、SHA-256のチェックに適しています。Windows は CNG を使用しています。他のプラットフォームには、OpenSSL 3 Cryptoが必要です。CMakeのサービスを通じてZlibを供給する `FindZLIB` そしてポイント `OSTF_CPP_JSONCONS_INCLUDE_DIR` コンテンツを含むディレクトリ `jsoncons/json.hpp`」セット `OSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON` 建設する `inspect_ostfp_read_only` しかも。

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR=PATH_TO_JSONCONS_INCLUDE
cmake --build artifacts/cpp-host --config Release
```

対象の [消費者喫煙プロジェクト](../../../../../sdk/cpp/tests/cmake_consumer/CMakeLists.txt) 外部ホストリンクの境界線を確認します。設定して、 `-S sdk/cpp/tests/cmake_consumer` 同じ依存の道を歩む。走る `ostf_cpp_consumer` OSTFP コース、予想されたパッケージバージョン、予想されたスコアバージョン、予想された曲タイトル。利用 `host-reader` タイトルの代わりに、遺産アーカイブがホストリーダーにルーティングされる必要がある場合。

Windows MSVC 環境を搭載して、 `OSTF_CPP_JUCE_SOURCE_DIR` 既存のJUCEソースツリーと構築 `--target ostfp_juce_stream`」テストは、OSTFPパス、予想されたスコアバージョン、および予想された曲タイトルを受け入れる。利用 `host-reader` 遺産ルーティングのタイトルまたはSDK診断コードとして、クルサー復元で拒否を確認します。JUCE と SDK は、この構築において同じ Zlib ターゲットを使用しています。

オープンSSL 3 を搭載した地元の macOS 構築の場合、インストールされた OpenSSL プレフィックスに CMake をポイントし、スイッチされた jsoncons にはディレクトリが含まれます。読み取れのみ実行可能なパッケージおよびスコアバージョンおよびスコア概要は、マニフェストメンバーのアイデンティティをチェックした後に報告します。

```sh
cmake -S sdk/cpp -B build/ostf-cpp \
  -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON \
  -DOPENSSL_ROOT_DIR="$OPENSSL_ROOT_DIR" \
  -DOSTF_CPP_JSONCONS_INCLUDE_DIR="$JSONCONS_INCLUDE_DIR"
cmake --build build/ostf-cpp
./build/ostf-cpp/inspect_ostfp_read_only PROJECT.ostfp
```

<a id="use-the-installed-c-reader"></a>
### インストールしたC++リーダーを使う

C++のビルドを指定した場所にインストールします。別のCMakeプロジェクトでCMAKE_PREFIX_PATHにその場所を指定し、取り込んだパッケージ読み取りターゲットをリンクします。リンク時にはzlibが必要で、Windows以外ではOpenSSL 3 Cryptoも必要です。jsonconsは読み取りライブラリーのビルド時に使います。

```sh
cmake --install artifacts/cpp-host --config Release --prefix artifacts/cpp-install
```

```cmake
find_package(ostf_cpp CONFIG REQUIRED COMPONENTS package)
target_link_libraries(my_app PRIVATE ostf::package)
```

ZIP検査だけを使うなら、zipコンポーネントとostf::zipを選びます。zlibやOpenSSLは不要です。ZIP検査だけをインストールするには、OSTF_CPP_BUILD_PACKAGE_READERとOSTF_CPP_BUILD_READ_ONLY_EXAMPLEを両方OFFにします。

インストールしたライブラリーで既存サンプルを動かすには、sdk/cpp/tests/cmake_consumerをOSTF_CPP_CONSUMER_USE_INSTALLED=ONと同じインストール先で構成します。ostf_cpp_consumerにexamples/6.0/a-path-into-the-chorus.ostfp、2.0.0、6.0.0、曲名「A path into the chorus」を渡します。

渡す `sdk/rust/tests/fixtures/functional-groups.ostf` を同じ実行ファイルの任意の第5引数に渡します。44.1 kHzでは1 tickが正確に441/10サンプルフレームに相当し、渡した素材のバイト列を変更すると保存済みのSHA-256と一致しないことを確認します。

<a id="finite-performance-plans"></a>
### 完成実績計画

読まれたみのスコア概要は、文書順序で最終的な計画と通常の順序でその訪問を示しています。各 Visit は、ソースとパフォーマンスのスタート ティックとドキュメント 順序のパーツ 設定を含む再生順序のソース セグメントをリストします。部分設定には、トラックID、実現、およびオプションプレイ役割が含まれています。オプションの代替IDは、宣言された注文を保持します。明示的に空っぽのリストは、C++概要と例CLI JSONに存在します。
