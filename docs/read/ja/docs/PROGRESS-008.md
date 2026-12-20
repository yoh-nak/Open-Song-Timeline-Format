<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-008.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-008.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-008.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-008.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 701–800

## 2026-11-29 — Rust SDKのExpression・Generation・Reproducibility素材参照

6.0候補Expression 1.1.0と、固定5.4のExpression 1.0.0、Generation 1.1.0、Reproducibility 1.0.0の素材宣言を照合する。Reproducibilityは欠落ID、重複辺、循環を検査する。6.0候補でのGeneration・Reproducibilityは既存の証拠文書の方針に従う。参照根拠は固定5.4の対応スキーマと `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` の役割・束縛規則。Windows Rust 1.85.1で単体9件と共通フィクスチャ試験1件（7ケース）が通過した。5.4 Expressionの実パッケージ試験、依存素材自体の一括解決、文書全体の意味検証は残る。


## 2026-11-29 — Rust SDKの参照元文書の素材宣言検証

Score、Production Session、Portable DSPの本文にあるリソース宣言と、Manifestの素材情報を照合する入口を追加した。Windows Rust 1.85.1で候補の付属文書2種から素材を取得し、共有Score試験でSHA-256不一致、宣言欠落、重複IDを拒否した。単体9件、共有試験6件が通過した。次はExpression、Generation、Reproducibilityの宣言と依存検証。

## 2026-11-29 — Rust SDKの埋め込み素材バインディング

Manifest内の文書パス・種別・リソースIDから埋め込み素材を引く入口を追加した。対象の文書・素材宣言と重複を検査し、全メンバーのバイト照合後に素材を参照できる。Windows Rust 1.85.1で候補OSTFPのProduction SessionとPortable DSPから素材を取得し、種別違い・存在しないIDの扱いを確認した。単体9件、共有試験5件が通過した。次は参照元文書本文の宣言との照合。

## 2026-11-29 — Rust SDKのManifest JSONデコーダー

ローカルメンバー宣言を読み取るRust内蔵JSONデコーダーを追加した。UTF-8、JSON文法、深さ上限、エスケープ解決後の重複キーを検査し、宣言上の長さを安全な非負整数として取得する。Windows Rust 1.85.1で単体9件と候補OSTFPの全宣言メンバー照合が通過した。候補照合は内蔵JSONとSHA-256を使用する。次はバインディングと素材参照。

## 2026-11-29 — Rust SDKの内蔵SHA-256

FIPS 180-4に基づくバイト列のSHA-256を追加し、候補OSTFPのManifest照合テストで外部ハッシュ処理を置き換えた。WindowsのRust 1.85.1で空入力・短い入力・複数ブロックへまたがるパディングの既知値を照合し、単体7件と候補Manifest試験が通過した。次は重複キーを拒否するManifest JSONデコーダーと素材参照解決。

## 2026-11-29 — Rust SDKのManifest素材識別検証

ホストが解析したManifest宣言から、対応版、ローカルメンバーの過不足と重複、長さ、SHA-256を検証し、Scoreの元バイトを返すAPIを追加した。WindowsのRust 1.85.1で候補OSTFPの実Manifestを使い、試験用Nodeアダプターで全メンバーの照合、素材ハッシュ不一致、長さ欠落、素材宣言欠落の拒否を確認した。厳密JSONデコーダーとSHA-256実装の同梱、参照解決は残る。

## 2026-11-29 — Rust SDKの単一ディスクZIP64

ZIP64の終端、ロケーター、中央とローカルの64ビット追加フィールド、署名付き・署名なしディスクリプターを照合するAPIを追加した。Windows Rust 1.85.1で単体6件と共有フィクスチャ4件が通過した。ZIP64素材取得、ロケーター不一致、圧縮サイズ上位32ビット不一致の拒否を確認した。次はManifestと素材SHA-256の照合。

## 2026-11-29 — Rust SDKのDeflateコールバックと固定5.4原本

ZIP32の圧縮メンバーを、上限確認済みの出力スライスに展開するホストAPIを追加した。WindowsのRust 1.85.1と試験用Node zlibで、固定5.4の圧縮OSTFP原本6件と署名付きディスクリプターを持つ候補素材を読み、原本保持とメンバーCRCを確認した。デコーダーの失敗とCRC不一致を拒否した。単体6件、共有フィクスチャ3件が通過。Rust同梱のDeflate実装、ZIP64、Manifest本文検証は残る。

## 2026-11-29 — Rust SDKのZIP32データディスクリプター

非圧縮メンバーの署名付き・署名なしディスクリプターを、次の物理ローカルヘッダーまたは中央ディレクトリまでの長さで判定する。WindowsのRust 1.85.1で単体6件と共有フィクスチャ2件の試験が通過した。署名と同じCRC値を持つ署名なし形式、CRC・サイズの照合、サイズ不一致の拒否を確認した。次はDeflateメンバーの上限付き展開。

## 2026-11-29 — Rust SDKの非圧縮ZIP32検査

原本を保持し、中央ディレクトリを物理順に照合して、展開上限内のメンバーをCRC確認後に参照できるようにした。WindowsのRust 1.85.1で通常試験5件と候補OSTFPの実ファイル試験1件が通過した。実ファイル試験でCRC不一致、末尾切断、件数・サイズ上限を拒否した。次はDeflate・データディスクリプター対応とManifestの宣言検証。

## 2026-11-29 — Rust SDKのOSTFP先頭ヘッダー検査

Rustの原本保持に、先頭の非圧縮mimetypeと続くManifestのローカルヘッダーを識別するAPIを追加した。公式Rust 1.85.1のコンパイラーと標準ライブラリをハッシュ照合して作業フォルダーに展開し、Windows MSVCでRustの4試験を実行した。原本バイト、切断、非対応フラグと上限の診断を確認した。次はZIP中央ディレクトリとメンバーCRCの検査。

## 2026-11-29 — JUCE接続試験のCMake再現

外部CMakeホストに任意のJUCEターゲットを追加した。WindowsのMSVC 2022とNinjaでJUCE 9.0.5およびSDKを同じビルドでリンクし、5.4配布例、6.0候補、Studio旧版、版不一致時のカーソル復元を確認した。Studio本体の読込画面への統合は引き続き未検証。

## 2026-11-29 — JUCE FileInputStreamとC++ SDKの接続試験

JUCE入力をSDKの絶対オフセット読込に接続し、正常終了とエラー時の両方で元のカーソル位置へ戻す参照例を追加した。Studioと同じJUCE 9.0.5とMSVC 2022のC++20で、5.4配布例、6.0候補、Studio旧版デモ、版不一致の4件を検証した。JUCEがMinGWを拒否したためMSVCで実施した。Studio本体のUIへの組み込みは残る。

## 2026-11-29 — Studioの入力ストリームとSDKの接続

Studioの `MainComponent::loadSong` と `songReader_` を確認し、SDKに絶対オフセット指定の上限付き読込APIを追加した。Windows外部CMakeホストで5.4・候補・Studio旧版の読込、短い読込の拒否、上限超過でコールバックを呼ばないことを確認した。Studio側の作業ブランチには対象UIファイルの未コミット編集があり、本体の変更はこの工程では行っていない。次はStudio側の作業に合わせて参照専用表示を接続する。

## 2026-11-29 — C++ SDKのホスト向け参照専用読込入口

ZIP・Unicode・JSONの組み合わせ、明示的な読込上限、版の振り分けを `inspectOstfpReadOnly` にまとめた。独立例と外部CMakeホストを同APIに切り替え、Windowsで5.4・6.0候補の概要、Studio旧版の既存リーダーへの振り分け、Score版不一致の拒否を確認した。次はStudioアプリでこの入口を呼び、既存UIの表示と版の振り分けを検証する。

## 2026-11-29 — 外部CMakeホストからのC++ SDKリンク

SDKを `add_subdirectory` で取り込み、ホストが `ostf::package` だけをリンクする独立した試験プロジェクトを追加した。Windows C++17で5.4配布例と6.0候補の曲名を確認し、Studio旧版デモを既存リーダー経路に分類できた。Studio本体のUIへの組み込みは残る。

## 2026-11-29 — C++ SDKのCMakeビルド入口

`ostf::zip` と任意のWindows用 `ostf::package` をCMakeターゲットとして追加した。既存のCMake、Ninja、LLVM-MinGW、zlibおよびjsonconsで最小ホストを構成・ビルドし、5.4、6.0候補、Studio旧版デモの振り分けを確認した。次はStudioのCMakeから組み込み、実アプリで読込を検証する。

## 2026-11-29 — C++のOSTFP参照専用ホスト例

SDKの公開APIだけで原本を上限付きで読み、版に応じて参照専用概要または既存ホスト読込への指示をJSONで返す例を追加した。Windows C++17で5.4正式配布例、6.0候補、Studio旧版デモの出力と版不一致の拒否を確認した。次はこの境界をStudio本体のファイル選択と表示に接続し、実アプリで検証する。

## 2026-11-29 — C++とTypeScriptのサンプルフレーム分数の照合

TypeScript SDKの多倍長演算で4種類のPPQ、4種類のサンプルレート、7種類の区間の期待値を生成した。Windows C++17で112件すべての既約分数が一致した。小数BPMで複数区間にまたがる分数加算、テンポ境界、空区間を含む。C++の64ビット演算範囲を超える入力とStudio実再生は、今回の一致確認の範囲外。

## 2026-11-29 — C++ SDKのサンプルフレーム分数

テンポ区間の共通処理を再利用し、BPMの倍精度値を分数として扱うサンプルフレーム換算APIを追加した。Windows C++17で整数フレーム、44.1 kHzの1 tickの端数、小数BPM、64ビット演算上限の診断を確認し、既存のOSTFP回帰試験も通過した。TypeScriptの多倍長範囲とStudio再生への組み込みは残る。

## 2026-11-29 — C++ SDKのテンポ区間による経過秒

Score tick範囲をBPM変更点ごとに積算し、表示用の秒を返すAPIを追加した。Windows C++17で複数区間、変更境界、空区間、開始位置に有効なテンポがない場合、変更位置重複を確認した。5.4配布例、6.0候補、Studio旧版デモの回帰試験も通過した。サンプル位置の厳密計算とStudio本体への統合は残る。

## 2026-11-29 — C++ SDKのセクションと調の参照専用概要

セクション範囲と、`song.key` の初期調および `timeline.keyChanges` の変更をC++概要に追加した。Windows C++17でセクションの長さ、嬰ヘの綴り、独自モード名の保持、無調への変化、tick 0の調変化の拒否を確認した。5.4配布例、6.0候補、Studio旧版デモの回帰試験も通過した。次はテンポ区間を積算する時間変換と実際のStudio表示の確認。

## 2026-11-29 — C++ SDKのテンポと拍子の参照専用概要

参照専用Score概要にテンポ変化、拍子変化、任意の加算拍グループ、曲の長さと小節起点の宣言値を追加した。Windows C++17で小数BPMと複数の変化、7/8の加算グループ、小節起点、拍グループ合計不一致の拒否を確認した。5.4配布例、6.0候補、Studio旧版デモの回帰試験も通過した。次はセクションや調号の表示、時間変換とStudio本体での統合検証。

## 2026-11-29 — C++ SDKの音符表示とSound Slot参照

参照専用Score概要に音符の相対・絶対tick、長さ、音高またはSound Slot、任意ベロシティ、有効状態を追加した。Windows C++17で負の相対tickが有効な絶対位置になること、ベロシティ省略の保持、未宣言Sound Slotの拒否を確認した。5.4配布例、6.0候補、Studio旧版の回帰試験も通過した。次はテンポと拍子を含むタイムライン表示とStudio本体での検証。

## 2026-11-29 — C++ SDKのクリップ表示用概要

Score概要にクリップID、任意の名前、開始tick、長さ、enabled、音符件数を追加した。Windows C++17で5.4正式配布のMusical Expression例の2クリップを照合し、長さゼロの拒否も確認した。6.0候補とStudio旧版デモの既存試験も通過した。次は参照専用ビューでの利用および音符本文・参照の検証。

## 2026-11-29 — C++ SDKの参照専用Score概要

5.4と6.0候補のScoreから、曲名、PPQ、トラックID・名前・クリップ件数を取得するAPIを追加した。Windows C++17で固定5.4配布例6件と6.0候補を検査し、トラックが空の正規サンプルも確認した。概要の対象フィールドは検査するが、クリップ本文や楽曲全体の意味検証は残る。次はStudio側の参照専用ビューでの利用を検証する。

## 2026-11-29 — C++ SDKの単体Score版識別と参照専用読込の拒否試験

単体OSTFと埋め込みScoreで共通の版識別APIを追加した。候補ManifestとScoreのSHA-256が一致し、本文だけが5.4を宣言するOSTFPを生成した。Windows C++17で両方の宣言を個別に識別し、参照専用APIが不一致を拒否することを確認した。5.4配布例と6.0候補、Studioデモの既存試験も通過した。次は参照専用表示に必要なScore構造の検証を進める。

## 2026-11-29 — Studio向け参照専用Scoreの受け渡し

C++ SDKに5.4と6.0候補の版組み合わせの判定と、全宣言メンバー・Scoreヘッダーを検査してScore原本バイトを返す参照専用APIを追加した。Windows C++17で5.4配布OSTFP 6件と6.0候補、旧Studioデモの版識別、混在版の分類を確認した。次はStudio本体での参照専用表示と、その前提となるScore全体の意味検証。

## 2026-11-29 — Studio読込経路に向けたC++版識別

Studioの `src/ui/OstfpPreview.cpp` のManifest版制限を確認し、C++ SDKに版宣言を読む制御スレッド向けAPIを追加した。Windows C++17でStudioデモ実ファイル2件のOSTFP 1.1.0／Core 5.1.0、OSTFP 1.2.0／Core 5.2.0と、候補OSTFP 2.0.0／Score 6.0.0を識別した。既存SDK試験も通過した。次はStudio本体側の読込先分岐と参照専用表示の統合。

## 2026-11-29 — C++ Unicode 15.0公式正規化ケース

Unicode Consortiumの15.0.0 NormalizationTest.txtのSHA-256を固定した。19,074行の5列から得た95,370入力をWindows C++17のOSTFPパス照合に通し、公式NFC列との一致による受理・拒否と、受理時の固定フォールドキーを確認した。従来の差分302,718件も再実行した。次はStudioの実際のOSTFP読込経路への組み込みを確認する。

## 2026-11-29 — C++ Unicode 15パス照合の差分試験

固定Unicode 15の全収録コードポイント、正規分解形、複数の結合文字の並びから、Python 3.13.9のNFCと固定ケースフォールドによる期待値を生成した。Windows C++17で302,718件のキーと非NFC拒否結果が一致した。Unicode Consortiumの公式複数文字適合テストおよびStudio統合は未実施。次はホストでの読込APIの組み込みと適合範囲の確認。

## 2026-11-29 — C++ SDKのUnicode 15パス照合実装

既存SDKの固定文字範囲と全ケースフォールドを再利用し、同じ文字範囲の正規分解・合成データを生成してC++の任意アダプターを追加した。Windows C++17で日本語名、全ケースフォールド衝突、Hangul合成、アクセント付き文字およびKawiの結合順序を確認した。5.4配布例と候補OSTFPも再試験した。Unicode全適合データとの照合とStudio統合が残る。

## 2026-11-29 — C++ SDKのUTF-8パスとUnicode照合境界

C++のOSTFP読込に、UTF-8フラグ、符号化、相対パスを検査し、Unicode 15のNFC・文字範囲・ケースフォールドをホストに委ねるAPIを追加した。ローカルと中央の名前は元バイトで比較する。Windows C++17の試験用コールバックとTypeScriptの既存実装で、日本語素材名の保持と、全ケースフォールドによる衝突の拒否を確認した。C++用の汎用Unicode 15実装と、実ホストでの統合検証が残る。

## 2026-11-29 — C++ SDKのReproducibility依存グラフ

Reproducibility素材を取得する際に文書内の依存グラフを非再帰で検査する。Windows C++17とTypeScriptで同じ4件を確認し、依存チェーンを受理し、参照先欠落・同一依存の重複・循環を拒否した。5.4正式配布例と候補OSTFPの既存試験も通過した。次はZIPの非ASCIIパス規則と意味検証の対応範囲を詰める。

## 2026-11-29 — ZIP64ディスクリプターのSDK間照合

署名付き・署名なしのZIP64ディスクリプターと、圧縮サイズの上位32ビットだけが異なる不正例を生成した。Windows C++17とTypeScriptのZIP読込で同じ3件を検証し、正常例の素材取得と不正例の拒否が一致した。ZIP64以外の追加フィールドは現行の両SDKで対応範囲外。次はパス規則とReproducibilityの依存グラフを照合する。

## 2026-11-29 — C++ SDKのZIP64終端とメンバーサイズ

上限付きの単一ディスクZIP64読込APIを追加した。終端、ロケーター、中央ディレクトリ、ローカルヘッダーの64ビット情報を照合する。Windows C++17でZIP64の素材参照を解決し、誤ったロケーター位置の拒否を確認した。ZIP64ディスクリプターの専用試験、未知の追加フィールド、非ASCIIパスは残る。

## 2026-11-29 — C++ SDKのZIP32中央ディレクトリ順とDeflateディスクリプター

中央ディレクトリをローカルヘッダーのオフセット順に処理し、中央ディレクトリの記載順に依存せず物理レコードと照合するようにした。Windows C++17で、全ディレクトリ項目を逆順にし、末尾のDeflate素材に署名付きディスクリプターを付けたOSTFPから正しい素材バイトを取得した。従来の非圧縮ディスクリプター、5.4原本、候補OSTFPも再試験した。次はZIP64の終端情報とメンバーサイズの扱い。

## 2026-11-29 — C++ SDKのZIP32データディスクリプター

非先頭メンバーの署名あり・なしのZIP32データディスクリプターを、次のローカルヘッダーまたは中央ディレクトリまでの長さで判定し、CRCと両サイズを照合する処理を追加した。Windows C++17で非圧縮の署名あり・なしと圧縮サイズ不一致の拒否を検証し、従来の候補および固定配布例も試験した。Deflateとディスクリプターを併用する個別フィクスチャ、ZIP64、ディレクトリ順が物理順と異なる場合は次の検証範囲。

## 2026-11-29 — C++ SDKでDeflate付きOSTFP原本を読込

ZIP32のメンバー展開をホストに渡すAPIと任意のzlibアダプターを追加した。Windows C++17とStudio同梱のzlib 1.3.2で、固定5.4配布例6件を再格納せずに読み、全宣言メンバーと15件の素材バインディングを照合し、原本バイトの保持を確認した。空ストリーム、切断、後続データ、展開長不一致も検証した。ZIP64、データディスクリプター、依存グラフは次の範囲。

## 2026-11-29 — C++ SDKで5.4正式配布例の素材照合

固定配布ZIPと6件の展開済みOSTFPのSHA-256をロックと照合した。TypeScript SDKで各OSTFPを展開して非圧縮ZIP32に再格納し、全メンバーのバイト完全一致を確認した。Windows C++17で6件のManifest宣言と全ローカルメンバー、15件の素材バインディングの照合に成功した。配布時のOSTFP原本はいずれも圧縮メンバーを含む。原本のC++読込に必要なDeflate対応と、リソース依存グラフの検証が残る。

## 2026-11-29 — C++ SDKの付属文書リソース種別の照合

固定5.4と候補の版組み合わせをC++の参照解決で検査し、候補Musical Expressionおよび固定5.4のGenerative MusicとReproducibilityに対応した。Windows C++17で生成した3件の付属文書フィクスチャ、ScoreのURI欠落と不正種別の拒否、既存の候補Production SessionとPortable DSPの解決を確認した。次は実際の固定5.4配布例と依存グラフを検証する。

## 2026-11-29 — C++ SDKのScore素材バインディング試験

TypeScriptの既存ZIP32ライターでScoreのリソース宣言に絞った試験用OSTFPを4件生成した。Windows C++17で正しい宣言から素材が取得できること、Score自体のハッシュが正しくても素材SHA-256の不一致、宣言欠落、重複IDを拒否することを確認した。既存のProduction SessionとPortable DSP試験も通過した。次は他の付属文書のリソース種別と必須フィールドを規格と照合する。

## 2026-11-29 — C++ SDKの文書内リソース宣言の照合

Score、Production Session、Portable DSPを対象に、Manifestの参照元文書を読み、宣言されたリソースIDと素材メタデータを照合するAPIを追加した。Windows LLVM-MinGWのC++17で候補OSTFPのProduction SessionとPortable DSPからの参照を解決し、素材IDで直接取得したバイトとの一致を確認した。Score経路の実ファイル試験、文書宣言不一致の試験、他の付属文書と完全な意味検証を次の対象とする。

## 2026-11-29 — C++ SDKのManifest素材バインディング

C++の候補OSTFP読込に、文書パス・リソース種別・リソースIDから埋め込み素材を取得するAPIを追加した。Manifest上の文書・素材宣言を確認し、同じ参照元からの重複バインディングを拒否する。Windows LLVM-MinGWのC++17で候補OSTFPの全バインディングが素材ID直接取得と同じバイトを返すこと、未宣言素材・重複バインディングを拒否することを確認した。次は文書本文のリソース宣言とバインディングを照合する。

## 2026-11-29 — C++ SDKの埋め込み素材ID解決

任意のjsonconsアダプターでManifestの埋め込み素材IDを読み取り、全ローカルメンバーのバイト照合後にIDから素材を取得するAPIを追加した。Windows LLVM-MinGWのC++17警告エラー扱いで候補OSTFPを検証し、宣言された全素材のSHA-256、存在しないID、重複IDの拒否を確認した。次は文書を起点とした素材バインディングを照合する。外部素材とStudio製品統合は未検証。

## 2026-11-29 — C++ SDKの候補Manifest JSONデコーダー

Studio側に既存のjsoncons 1.5.0（Boost Software License 1.0）を使用する任意デコーダーを追加した。C++だけで候補OSTFPのManifest本文を読み、Score・素材・履歴を含む実メンバーの照合をWindowsで実行した。エスケープを含む重複キー、入れ子の重複、コメント、後続JSON、無効UTF-8、深さ超過の拒否を確認した。全スキーマの意味検証と参照解決、Studio製品への統合は未実施。

## 2026-11-29 — C++ SDKのManifestメンバー宣言の一括照合

原本ManifestをホストのJSONデコーダーに渡すAPIを追加した。戻された宣言に対し、固定5.4または候補の版組み合わせ、メンバーの過不足、長さ、SHA-256を確認してScoreバイトを返す。Windowsで候補Manifestから取得した宣言を使い、正常系、誤った版、ハッシュ不一致、素材長さの欠落、未宣言素材、重複パス、読み込み上限を検証した。C++でのJSONデコーダー統合と参照解決は残る。

## 2026-11-29 — C++ SDKのOSTFPメンバー識別照合

検査済みの非圧縮ZIP32から指定パスの完全バイトを上限付きで取得し、長さとSHA-256を照合できるようにした。Windows版をビルドし、候補OSTFPのScoreと素材についてManifest宣言との一致、欠落パス、長さ・ハッシュ不一致、上限超過を確認した。試験ではPythonでManifest宣言を取得し、C++のManifest解析と参照解決はまだ未実装。

## 2026-11-29 — C++ SDKの非圧縮ZIP32メンバー検査

中央ディレクトリとローカルヘッダー、CRC、メンバー範囲、件数と展開サイズ上限を照合するC++ APIを追加した。WindowsのLLVM-MinGWで候補OSTFPを読み、原本の保持、改変CRCとローカル宣言の不一致、切断、上限超過の拒否を確認した。対応するのはASCIIパスの連続した非圧縮ZIP32。Manifest本文、素材のSHA-256、参照解決は次の範囲。

## 2026-11-29 — C++ SDKのOSTFP先頭検査

固定5.4と候補OSTFPで共有するmimetypeとManifestの先頭ローカルヘッダーを認識するC++ APIを追加した。TypeScript・Pythonと同じ先頭検査の上限と診断を使用する。StudioのLLVM-MinGWで候補ZIP、バイト上限超過、mimetype名違い、descriptorフラグ、切断を検証した。中央ディレクトリとManifest本文・素材の実バイトは後続の実装対象。

## 2026-11-29 — C++ SDKのWindows原本識別

Windows CNGを使うC++の原本識別APIを実装した。バイト長と小文字SHA-256を返す。StudioのLLVM-MinGWで警告エラー扱いのビルドを行い、空入力、元バッファ変更後のバイナリ、16 MiBを超える分割入力を照合した。バイナリと分割入力の期待値はNodeで計算した。別OSの識別と形式読込みは未実装。

## 2026-11-29 — C++ SDKの上限付き原本保持

C++に原本の独立コピーと上限付き範囲コピーを追加した。TypeScript・Pythonと同じ安全整数範囲、サイズ超過、範囲外の診断順序を適用した。StudioのLLVM-MinGWでC++17、警告エラー扱いでビルドし、入力変更からの分離、範囲コピー、終端の空範囲、失敗時の診断を実行確認した。C++でのSHA-256、OSTF/OSTFP読込とStudio実装への組込みは未実施。

## 2026-11-29 — Rust SDKの原本保持プリミティブ

Rustの開発用クレートに入力コピー、読み取り専用アクセス、上限付き範囲コピーと共有診断を実装した。TypeScript・Pythonの安全整数境界と検査順序を適用し、原本の独立性と範囲の境界を確認するテストを追加。Cargoとrustcが利用できないためRustのコンパイル・実行は未実施。Cargo.tomlの解析とソース配布の対象ファイル選択を確認した。配布ツールにRustのビルド出力除外を追加し、既存の日本語READMEも配布対象として登録した。次はRust実行環境で確認し、SHA-256と形式読込を追加する。

## 2026-11-29 — C++の公開IID診断と現行最小ホスト

C++の発見試験に照会失敗、成功扱いのnull、サイズ取得失敗、コピー失敗を追加し、段階・出力保持・参照解放を照合した。Studioの既存LLVM-MinGWとJUCE 9.0.5同梱VST3ヘッダーで単体試験、最小ホスト、試験モジュールを再ビルドして実行した。試験モジュールの編集提案と通常VST3の区別は通過。既存製品のVelocity Shaperは発見し、Scale Editor Effects版はIID照会でtresult 1を返すことを再確認した。Rustコンパイラは作業環境のPATHと既定配置に見つからず、Rust実行は未実施。

## 2026-11-29 — 証拠付き候補OSTFPのチェックポイント追記

両SDKに、履歴追記とGeneration・Reproducibility再発行を一つの検査済み出力にまとめるAPIを追加した。6役割を含む候補ファイルで両証拠を再発行し、保存済み履歴から元のZIPを完全復元した。TypeScriptで必須ID不足の拒否も確認し、両ソースSDKの候補適合試験が終了コード0。両Converterに証拠再発行付きの追記コマンドを追加した。両ソースCLIでGeneration・Reproducibilityの新IDを指定し、互いの出力から元ZIPを復元してSHA-256一致を確認した。配布用の追記・復元回帰試験を追加し、隔離npm・wheel（sdk-distribution-d8ZuWL）の配布試験が終了コード0。両証拠を再発行した別の確認でも、相互復元したZIPのSHA-256は入力と一致した。配布物、候補適合ログ、公開予定配置とGitの記録を再照合した。

## 2026-11-29 — 候補OSTFPのチェックポイント追記

両SDKに、入力ZIPそのものを指定の履歴IDとパスで追記するAPIを追加した。TypeScriptで既存メンバーのバイト保持、2回の追記後の最初の履歴復元、履歴ID重複の拒否を確認した。Pythonでも追記・復元の元バイト一致を確認し、候補適合試験は終了コード0。両Converterに追記コマンドを追加し、ソースCLI同士で互いの出力から同じ入力ZIPを復元してSHA-256を照合した。回帰試験は隔離両CLIによる追記と復元を扱う。隔離npm・wheelの配布検証（sdk-distribution-ZtuP3D）が終了コード0。相互の出力を復元し、入力ZIPのSHA-256と一致した。埋込証拠付きでは両CLIが出力なしで拒否した。目録と成果物を再照合し、証拠再発行を伴う追記を次の作業とする。

## 2026-11-29 — 候補OSTFPの履歴スナップショットの復元

TypeScript・Python SDKに履歴IDで候補ZIPを復元する公開APIを追加した。候補適合試験が終了コード0。両SDKで格納済みZIPのハッシュと外側の原本保持、内側の独立したサイズ上限を確認した。TypeScriptでは候補ZIPを旧版として宣言する例も拒否した。両Converterに履歴復元コマンドを追加した。両ソースCLIで格納済み候補ZIPと出力の完全バイト一致、欠落IDと既存出力の拒否を確認した。sdk-distribution-56Bo2wの隔離npm・wheelで配布試験が完走。両Converterの復元ZIPは格納済みZIPと同一のSHA-256だった。配布物、候補適合ログと公開予定スキーマを再照合し、開始・終了時のクリーンなHEAD c360385を目録で確認した。次は候補スナップショットを安全に追記するAPIを検討する。

## 2026-11-29 — 6.0候補識別子の開発基準を採用

D6-101でCore 6.0.0、Manifest 2.0.0、版付き公開配置を候補の開発基準として採用した。固定5.4・第1草案・候補の対応表を移行契約冒頭に置いた。候補の配布検証記録とスキーマを再照合した。正式発行と公開配備は未実施。次は候補で支援する履歴復元・投影の操作境界を確定する。

## 2026-11-29 — 配布目録のGit作業ツリー記録

配布実行の開始・終了時のGit HEADと作業ツリー状態を検証目録に記録する。Git情報のないソース配布や従来目録も扱う。スクリプト構文検査と前回成果物の再照合に成功。コミット6cb0bd7の隔離配布検証が終了コード0。sdk-distribution-HAt6z5の目録では開始・終了とも同じHEADとclean:trueを記録した。npm・wheel、スキーマ目録、候補適合ログ、Studio受入用合成入力も再照合した。

## 2026-11-29 — Converterで候補のタイトル変更と証拠再発行

両言語のConverterに、候補Manifestタイトルの変更と証拠再発行を行うサブコマンドを追加した。両ソースCLIで同一入力を保存し、候補Validatorが両出力を診断なしで受理した。既存出力は両CLIで終了コード1になり、SHA-256が変わらないことを確認。配布CLIの回帰試験も追加した。再ビルドした隔離npm・wheel（sdk-distribution-WaBZBz）で、両証拠の新IDを指定した出力を候補Validatorで再読込し、レポートの出力識別子と照合した。IDが欠ける場合は両CLIが終了コード1を返し、出力ファイルが作られないことを確認。配布全体の試験は終了コード0。npm・wheel、草案・候補・公開予定スキーマ、候補適合ログ、Studio受入用の合成入力を目録に再照合した。次は製品対応の残条件と候補版の規範範囲を照合する。

## 2026-11-29 — 公開予定スキーマの配布ファイルを台帳化

移行台帳に候補スキーマ10件と固定5.4由来の5スキーマ・ライセンスを列挙し、公開予定目録の過不足を監査するようにした。目録の欠落・余分な項目を拒否する回帰試験を追加。新規生成と15スキーマのコンパイル、既存配布物の再照合、候補適合試験のTypeScript経路が通過した。生成器にも同じ台帳照合を接続し、目録に過不足がある場合は出力ディレクトリの作成前に拒否するようにした。新規配置の生成・コンパイルと既存の回帰試験を再実行し、終了コード0。公開URIは候補のまま。

## 2026-11-29 — 公開配置のManifest履歴参照を照合

公開予定配置の監査に、Manifestのhistory・migrationと共通SHA-256・ID定義への参照を追加した。既存の15スキーマはオフラインで照合・コンパイルに成功。historyを実在するmigration定義へ差し替え、目録の長さとハッシュも更新した派生入力を拒否した。4参照すべての誤配線を候補適合試験へ追加した。実在する別定義へ差し替え、目録の長さとSHA-256を更新した4例を拒否し、TypeScript経路の候補適合試験は終了コード0。正式な公開識別子の採用と公開は未実施。

## 2026-11-29 — Velocity Shaper製品の候補OSTFP相互読込

最小Windowsホストが取得した実製品の提案を、配布npm・wheelの両SDKで同じ候補OSTFPに適用した。相互に保存結果を再読込し、Scoreの完全バイト一致とVST3保存状態の保持を確認した。両SDKが古いアーカイブ識別子を拒否。第三者DAWとStudio本体の相互運用、およびScale Editorの製品検証は残る。

## 2026-11-29 — Velocity Shaper製品提案の候補OSTFP保存

公開IIDで発見した既存のStudio Velocity Shaperからの実提案を、隔離npmの候補OSTFP Writerで確定した。再読込で選択したノートの変更、非対象ノート、保存済みVST3状態バイトを照合し、古いアーカイブ識別子を使った再編集を拒否した。最小ホストの検証であり、第三者DAWやStudio本体の実行検証は残る。

## 2026-11-29 — 証拠再発行のSDK保存例

配布npm・wheel（sdk-distribution-Y57Hdd）で、同じ候補OSTFPからガイド記載の両コード例を実行した。出力を候補Validatorで再読込し、両方で診断なし、ScoreのSHA-256一致を確認した。サンプルをSDK利用手順から案内した。次は公開IIDを備えたScale Editorビルドで製品受入を進める。

## 2026-11-29 — 証拠再発行の配布検証とStudio製品試験

sdk-distribution-Y57Hddの隔離npm・wheelで候補Manifestタイトル編集と証拠再発行を含む配布検証が終了コード0。成果物、スキーマ、候補適合ログの識別子を再照合した。Studio本体のHEAD e9f97caのPreviewソースは引き続きManifest 1.2.0までを受理する。既存のWindows製品モジュールを最小ホストで個別に試し、Velocity Shaper（SHA-256 04c80d02328bb84c44950a9e40ee3554a4b88beab8b31a49c91ccebd6818ac98）は公開IIDで発見し、編集提案の確定とOSTFP再読込まで確認した。Scale EditorのEffectsビルド（6d3d37cf443736737b150d7c8665e347ba493f10881d389a812a4b08cdf380e8）とSynthビルド（7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6）はqueryInterfaceが1を返し、製品の編集試験には未到達。既存バイナリのビルド元コミットは未確認。StudioのScaleEditor.cppを確認し、VST3照会がStudio内の2つのIIDを扱い、公開IIDはJUCEへ委譲することを特定した。連携ガイドに製品側の受入条件を追記した。次は公開契約を提供する製品ビルドで再試験する。

## 2026-11-29 — 候補Manifestのタイトル変更と証拠再発行

両SDKに、候補Manifestのタイトルを書き換え、明示された新IDで証拠を再発行する公開APIを追加した。6役割のパッケージで保存・再読込し、Pythonの出力をTypeScriptで読み直した。証拠JSONは意味が一致し、他の文書と素材は元のバイトに一致した。SDK間のZIP全体のSHA-256は異なる。TypeScript型検査と両ソースSDKの候補適合試験は通過。SDK APIリファレンスに引数、出力、拒否条件を追記した。更新後の隔離npm・wheelによる配布検証を開始し、TypeScript 5.9.3のビルド通過を確認した。

## 2026-11-29 — 6役割が共存する候補OSTFPの適合

全6文書、Score、束縛済み素材を含むZIPを構成した。Score・Production参照と2件の証拠対象が解決し、隔離npm・wheelが入力ZIPを完全バイトで保持した。Manifestのタイトルのみを変更すると両SDKが古い証拠を拒否し、TypeScriptでは証拠再発行を伴わないScoreタイトル編集も拒否した。候補スキーマのローカル・公開予定配置を含む適合試験は終了コード0。次は更新時の再発行と保存の検証を広げる。

## 2026-11-29 — 候補OSTFPの同梱本文と役割の照合

Distributed Session・Generation・Reproducibilityの本文を旧版・草案版に差し替え、候補Manifestの宣言を保持して拒否を確認した。Reproducibility役割に候補スキーマで妥当なGeneration本文を置く例も追加した。元のハッシュと再計算したハッシュの両方を試し、隔離npm・wheelの診断コードが一致した。候補スキーマ試験と差分検査は通過。次は6役割が共存する実パッケージの依存と保存境界を確認する。

## 2026-11-29 — 候補Manifestの6役割の版照合

移行台帳から6役割の系列と版を適合性草案に掲載した。候補スキーマのローカル配置と公開予定配置で、6役割の共存、追加3役割の旧版・草案版・草案系列および重複の拒否を確認した。sdk-distribution-gIKAJ3の隔離npmとwheelを指定した候補適合試験は終了コード0。次はManifestの宣言だけでなく同梱する追加3役割の本文について、旧版・草案版の組み合わせを検査する。

## 2026-11-29 — 候補単体ScoreのInterchange検査

TypeScriptとPythonの候補単体Readerを既存のInterchange検査に接続した。固定5.4のInterchange 1.0で規定する添付リソースへの参照、SHA-256と親Sourceの整合性を読み込み時に照合する。単体ファイルから外部素材を読み込む処理は追加していない。TypeScriptの型検査と差分検査は通過。両SDKで、候補スキーマに適合する3例を実行した。妥当なSourceは受理し、欠落リソースはSDK.UNRESOLVED_RESOURCE、不一致ダイジェストはSDK.STALE_ARTIFACTを返した。適合性草案で単体Readerが照合する宣言とOSTFPが照合する実バイトの境界を明記した。現行実装を含む隔離npm・wheelの配布検証が終了コード0で完了した。sdk-distribution-gIKAJ3の候補適合ログ、npm、wheel、草案・候補・公開予定スキーマ、Studio試験フィクスチャの同一性を再照合した。Validatorの診断例にInterchangeの確認箇所を追記した。次は規範本文と未確定の版結合を照合する。

## 2026-11-29 — 候補参照診断の配布試験を追加

隔離npmとwheelに対し、Musical ModelのクロックとNotationのSpanアンカーが解決できる例と欠落する例を単体ScoreとOSTFPで試すケースを追加した。明示指定と自動判定で終了コードと診断JSONを照合する。試験スクリプトの構文検査、現行草案スキーマの生成と目録検査、TypeScript 5.9.3のビルドは通過。隔離npmとwheelの両Validatorで対象ケースの一致を確認した（`artifacts/sdk-distribution-9rMPVv`）。全体検証はこの確認後、Python CLIの後続試験中に既定の180秒で時間切れとなり、検証目録は未生成。制限を600秒にして全体検証を再実行し、完走後に成果物を再照合する。

## 2026-11-29 — 候補Musical Model・Notationの参照検査

固定5.4からの参照規則を確認し、既存の草案参照検査を候補単体ScoreのMusical ModelとNotation、および候補OSTFPのNotationにも接続した。スキーマに適合する候補で、Time Mapが指すクロックとSpanのイベント・小節アンカーを両SDKで照合し、存在しない参照は拒否、成立する例は原本バイトを保持した。次は隔離インストールした配布Validatorで同じ検査を確認する。

## 2026-11-29 — 候補Special Tracksの配布Validator適合

隔離npmとwheelのValidatorで、空のSpecial Tracksと、存在しないVocalを参照するChorusを単体ScoreとOSTFPに入れて検査した。明示指定と自動判定で受理・拒否のJSONが一致し、欠落参照はSDK.UNRESOLVED_RESOURCEを返した。公開予定スキーマ付き配布検証が通過し、`artifacts/sdk-distribution-DhpVnc/verification.json` の配布物とスキーマ目録を再照合した。次は候補形式のMusical Model・Notationの依存参照を照合する。

## 2026-11-29 — 継承Profileの照合と候補Special Tracks参照検査

固定5.4の19系列と候補スキーマ・Readerの範囲をSDK対応表に整理した。候補の単体ScoreとOSTFPで、Special Tracksの参照検査に既存の検証処理を適用した。スキーマ上は妥当でも存在しないVocalを指すChorusは、両SDKがSDK.UNRESOLVED_RESOURCEで拒否した。次は候補Validatorの配布版で同じ参照拒否を確認する。Studio実製品は未検証。

## 2026-11-29 — Validator診断の実測例と利用手順

隔離npmとwheelに草案CoreとPPQが0の候補Coreを渡し、両方が終了コード1と同じJSONを返すことを確認した。実測JSON、判定の流れ、終了コード、段階別の対処を使用例へ掲載した。次は固定5.4から継承する各Profileについて、候補Reader・スキーマ・Validatorの対応範囲を照合する。

## 2026-11-29 — 単体CoreのValidator版自動判定

両CLIに `--auto-core` を追加した。Core 5.4.0と6.0.0候補の正常入力で明示指定時と同じレポートを返し、不正な候補PPQは候補側の診断、草案版は判別工程の診断で拒否した。ソースと隔離npm・wheelで同じケースを確認した。次はCLIの診断サンプルを利用者向けの適合手順に整備する。

## 2026-11-29 — Validator CLIのOSTFP版自動判定

npm・PythonのValidatorに `--auto` を追加した。固定1.4と候補2.0をManifestから選択する。判別後のエラーは選択したReaderの診断を返す。両ソースCLIで候補の成功レポートと識別子を照合した。隔離npmとwheelで、固定・候補の成功レポート、未対応Manifestの拒否、候補と旧版の宣言・本文を混在させた4組の診断を確認した。`artifacts/sdk-distribution-kSsmAb/verification.json` のnpm・wheel識別子を再照合した。今回の実行はスキーマを省略。次はValidatorの運用手順と候補リリース対象の診断一覧を照合する。

## 2026-11-29 — 候補Productionの版不一致と診断を照合

固定版・草案版のProduction宣言、草案版の本文、草案Coreを指すProduction参照の4件を追加した。正しいメンバーハッシュを付けた上で、隔離npmとwheelの候補ReaderがすべてSDK.INVALID_MANIFESTを返すことと、ローカル・公開予定スキーマの構造判定を確認した。候補の版結合と診断を適合性文書へ追記した。次は同じ方式で自動検出するCLIの版・診断の組み合わせを確認する。

## 2026-11-29 — 候補編集の操作別適合範囲を照合

候補CoreとOSTFPの編集を操作別に照合し、対象版・対応範囲と根拠をSDK対応表へ集約した。隔離npm、wheel、公開予定15スキーマ、候補適合ログの識別子を再照合した。匿名VST3の検証、有限Visitの追加検証とStudio実製品の残条件を記録した。次は公開予定の候補Core・Manifest・Productionの版結合と診断の表明を整理する。

## 2026-11-29 — 候補Note Splitterの有限Performance Plan保持

固定5.4のPerformance Plan付き音声プロジェクトを候補OSTFPへ移行し、分割前後の計画、Track Direction、3つのVisitのComp選択、既存レンダーの素材バイトを比較した。無音の明示指定、保存済み選択、Visit固有の選択は保持され、存在しないDirectionを差し替える候補Scoreは拒否された。ソースと隔離インストール済みの両環境でTypeScript 13件、Python 11件が通過。次は候補Score編集の適合範囲とリリース対象一覧を照合する。

## 2026-11-29 — 候補Note Splitterの配布版相互再読込

同じ候補OSTFPを隔離インストールしたnpmとwheelで分割し、両方向の再読込でScoreバイトの一致とVST3状態の保持を確認した。候補Note Splitterの両言語向け使用例を追加した。公開予定スキーマを含む一括配布検証も通過した。`artifacts/sdk-distribution-THIOzk/verification.json` の配布物・目録・候補ログの識別子を再照合した。Studio製品での動作は未検証。次は候補形式での有限Performance Planと分割参照の適合性を照合する。

## 2026-11-29 — 候補形式のNote Splitter保存

両SDKで候補Coreと候補OSTFPの直接Note分割を有効にした。単体とパッケージのScoreバイトの一致、和音とローカルプラグイン状態の保持、古いZIP識別子の拒否を確認した。候補単体ScoreのHarmony Scaleは元のNote参照を維持し、新規の分割片のIDを追加する。TypeScriptビルドと対象13件、Python対象11件が通過。次は隔離インストールしたSDKで候補形式の分割を再検証する。

## 2026-11-29 — レビュー済み拡張の配布SDK検証

新規npmとwheelをオフライン構築して隔離インストールし、レビュー済み拡張の登録、候補Scoreのバイト保持、元ZIP・候補ZIP双方の改訂競合の拒否を含む対象試験を確認した。TypeScript 13件、Python 11件が通過。二つのZIPを照合するSDK使用例を追記した。公開予定スキーマを含む一括配布検証も完走し、`artifacts/sdk-distribution-UO5h73/verification.json` のnpm・wheel、候補ログ、スキーマ目録を再照合した。Studio実製品は未検証。次は候補ScoreのNote Splitter保存とその参照保持を検証する。

## 2026-11-29 — 所有ホストのレビュー済み拡張を候補へ引き継ぐ

固定1.4と候補OSTFP双方の識別子を照合し、元の名前空間と版を確認してからレビュー済みdataを候補へ登録するAPIを両SDKに追加した。候補Scoreのバイト保持と、元ZIPと候補ZIPそれぞれの古い識別子の拒否を確認した。次は隔離配布物で再検証する。Studio実製品は未検証。

## 2026-11-29 — 固定5.4ホスト拡張の移行レビューと原本抽出

Studio型のホスト拡張を持つ5.4 OSTFPからの標準移行の拒否、対象Productionパスを伴うレビュー抽出、ZIPと文書の原本バイト、抽出上限超過の拒否を両SDKで確認した。TypeScript対象13件、Python対象11件が通過。所有ホストが依存を確認する手順を追記した。次は元文書・移行対象の明示的な識別子を持つ所有ホストの移行判断をSDKに渡せるようにする。

## 2026-11-29 — ホスト拡張編集の配布検証とSDK使用例

新規npm・wheelの隔離インストールで候補Productionホスト拡張の登録・置換・削除と依存文書付き更新の拒否を確認した。公開予定スキーマを含む一括配布検証が通過し、`artifacts/sdk-distribution-e9Ok6D/verification.json` の配布物、目録、候補ログを再照合した。TypeScriptとPythonのホスト向け使用例を追加した。例はSDK対象試験と同じAPIを説明するコード断片。Studio実製品は未検証。次は固定5.4からのホスト拡張を含む移行で、拡張が失われず参照を更新できる条件を整理する。

## 2026-11-29 — 候補Productionのホスト拡張を登録・削除

両SDKに候補Productionの登録・削除を追加した。ホスト拡張がないProductionへの初回登録、重複の拒否、削除後の再読込とScoreバイト保持を検証した。公開予定スキーマの適合試験にも、Productionを参照するExpression・DSPがあるときに更新が拒否されるケースを追加した。次は隔離配布物で登録・更新・削除と依存拒否を確認する。

## 2026-11-29 — 候補Productionの既存ホスト拡張を限定更新

両SDKに、名前空間と版で指定した既存拡張のdataだけを置換するAPIを追加した。Score参照を維持し、ManifestのProductionハッシュを更新する。依存ハッシュ・埋込証拠・保存済みAudio Modelレンダーを持つ構成はレビューを要求する。素材を含む候補で更新結果と元Score・状態ファイルの一致、古いZIP識別子の拒否を確認した。配布物とStudio実製品は未検証。次は依存文書付きの拒否と、拡張の新規登録や削除の契約を検証する。

## 2026-11-29 — 候補Productionのホスト拡張を適合試験に組み込み

候補版が固定5.4のスキーマ構造に戻す箇所を継承台帳に記録し、草案と候補の差分監査を揃えた。候補の適合試験に、名前空間の形式検査、Productionを参照するExpressionとDSPのハッシュ照合、両SDKの原本読み取り、逆投影拒否を追加した。新規npm・wheelの隔離配布検証が通過した。`artifacts/sdk-distribution-s0IMOn/verification.json` のnpm・wheel、候補適合ログと公開予定15スキーマの識別子を再照合した。Studio実製品は未検証。次はScore参照を変更せずに候補パッケージのホスト拡張を更新する契約を検討する。

## 2026-11-29 — 候補Productionのホスト拡張を読み取り可能に

候補スキーマと両SDKのReaderで、固定5.4と同じProductionホスト拡張の構造を受理し、名前空間と版で取得できるようにした。Score変更時は既存の限定保存に加え、生成の参照更新と逆投影をレビュー対象にした。候補の原本バイトとProductionメンバーの一致、版が異なる場合の未検出、限定保存の拒否を両SDKで確認した。草案・候補スキーマを生成し、Ajvで同じ拡張の草案拒否・候補受理を確認した。次は公開予定スキーマと隔離配布物を組み合わせた検証を行う。

## 2026-11-29 — 候補Productionのホスト拡張制約を再現

候補OSTFPにStudio型の不透明なProduction拡張を入れ、Manifestの文書ハッシュも更新したケースを両SDKに追加した。候補Readerは空でないホスト拡張を拒否し、固定5.4のAPIは元のペイロードと原本を取得できることを確認した。TypeScriptビルドと13件、Pythonの11件が通過。次は候補スキーマとReaderを同時に改訂し、読み取り・保存・移行で許可する範囲を定義する。

## 2026-11-29 — 候補OSTFPのベロシティ編集事前検査

TypeScript・Pythonの事前検査APIに候補Reader指定を追加した。制作チェーン付き候補では同じZIP識別子を返し、パッケージメタデータを持つ候補では事前にレビューを要求し、保存も拒否することを確認した。TypeScriptビルドと対象13件、Python対象11件が通過。配布物・製品は未検証。次は候補OSTFPのProductionホスト拡張の読み取り経路を照合する。

## 2026-11-29 — Studio Scale Editor向け候補形式の受入条件

製品モジュールの任意受入試験を候補OSTFPにも拡張した。同じ公開VST3提案で単体CoreとOSTFPのScoreバイトを比較し、競合確定の拒否とUndoの完全復元を確認する。隔離npmに接続し、匿名VST3を製品指定欄に入れた対照ケースで旧版・候補版の両受入経路が通過した。製品アダプターの適合は未確認。次は公開IIDを備えたStudio製モジュールと第三者ホストで受入試験を行う。

## 2026-11-29 — 匿名VST3提案の候補OSTFP受入試験

配布CLI試験に、匿名VST3から得た同じScale提案を両SDKの候補OSTFP参照ホストで確定し、Scoreバイトの一致、競合拒否、Undo後の原本一致を検証する経路を追加した。`artifacts/sdk-distribution-P8Oao1` の隔離npmとwheelで実行し、旧OSTFPと候補OSTFPの確定・再読込・Undoを確認した。CLI、OSTF Tools、Render移行試験も通過し、npmとwheelの識別情報を再照合した。今回の配布実行ではスキーマ検査を省略した。独立プローブでStudioのsection-tools-windows同梱Scale Editor（SHA-256 `7d540c80319749317988faf6591df253cfdfe99e0e673e40afbc1d841eb19680`）も確認したが、公開IIDの照会が tresult 1 を返した。製品の編集確定には公開インターフェースを備えたビルドが必要。

## 2026-11-29 — 候補Scaleの参照ホストと一括配布検証

制限を延長した一括配布検証が完走した。`artifacts/sdk-distribution-JGbywS/verification.json` で隔離SDKのCLI、OSTF Tools、草案・候補スキーマを確認し、成果物と目録の識別子を再照合した。その後、両SDKのScale参照ホストに候補OSTFPの選択・ステージ・確定を追加した。競合確定の拒否とUndoによるZIP原本の復元をTypeScript 13件、Python 11件のソース試験で確認した。参照ホスト追加後の再配布検証とStudio製品は未検証。次は匿名VST3を使う候補OSTFPの参照ホスト試験を配布検証に追加する。

## 2026-11-29 — 隔離インストール済みSDKで候補Tools編集を検証

新規npmとwheelをオフライン構築し、`artifacts/sdk-distribution-5d7AeK` の隔離先にインストールした。インストール済みSDKを指定してOSTF Tools試験を直接実行し、TypeScript 13件とPython 11件が通過。候補Scaleの単体・パッケージ往復と候補Velocityの単一Clip・一括・Comp出力を含む。一括配布試験はCLI工程で既定180秒を超えたため、設定を延長して別途再実行中。Studio ScaleEditor.cppの照会経路は専用インターフェースを使用しており、公開アダプターを含む製品の検証は継続する。

## 2026-11-29 — 候補Core・OSTFPのScale Editor読み取りと保存

両SDKで候補Scoreのホスト作成コードを読み、同じスケール提案を単体Scoreと候補OSTFPに保存した。再読込したScoreバイトの一致、ローカル状態の保持、古いZIP識別子の拒否を確認した。TypeScriptビルドと対象試験13件、Python対象試験11件が通過。配布物とStudio製Scale Editor実機は未検証。次は配布済みSDKで候補の編集経路を再検証する。

## 2026-11-29 — 候補OSTFPのComp出力ベロシティ保存

両SDKのComp出力保存APIで候補OSTFPを扱えるようにした。Productionを含む5.4由来の候補ZIPで、選択したComp出力Noteのベロシティを保存し、再読込後の値と範囲外Noteの拒否を確認した。TypeScriptビルドと対象試験13件、Python対象試験11件が通過。配布物と製品は未検証。次工程は候補CoreとOSTFPのScale Editor用読み取り・保存経路。

## 2026-11-29 — 候補OSTFPの複数Clipベロシティ編集を一括保存

両SDKの一括保存APIで候補Readerを指定できるようにした。異なる2つのClipを1つの候補ZIPに保存し、Scoreの編集結果、素材・履歴のバイト保持、古いZIP識別子や2件目の古い編集前値による一括拒否を検証した。TypeScriptビルドと対象試験13件、Python対象試験11件が通過。配布物とStudio実製品は未検証。次工程はComp出力の候補保存で所有関係と保存範囲を確認する。
