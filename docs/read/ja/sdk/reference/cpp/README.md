<a id="c--preview-api"></a>
# C++ API（プレビュー）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/cpp/README.md)



[SDK言語一覧](../../../../../../sdk/reference/README.ja.md)

プレビューで公開している宣言とメンバーを掲載します。各機能の対応範囲はネイティブSDKのマニュアルで確認できます。

[C++ · プレビューマニュアル](../../cpp/README.md)

[歌うDSP/C++17](../../singing-dsp/README.md)

[OSTFの全体図](../../../../../OVERVIEW.ja.md) · [仕様分野から探す](#by-area) · [A–Z](#公開名一覧--az)

<a id="読み取り専用のスナップショットを作る--capture-original-bytes"></a>
## 読み取り専用のスナップショットを作る

~~~cpp
#include <ostf/byte_sequence.hpp>
#include <cassert>

int main() {
    const auto original = ostf::ByteSequence::capture({60, 64, 67}, 3);
    const auto notes = original.copyRange(1, 2, 2);
    assert((notes == ostf::ByteSequence::Bytes{64, 67}));
}
~~~

`sdk/cpp/include` をインクルードパスに加えてください。各関数のヘッダーは宣言リンクで確認できます。[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## 目的から探す

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。 | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 分野別の全項目

| 分野 | API |
|---|---|
| [ツールを発見し、編集を提案する](tools.md) | 18 |
| [プロジェクトを開き、宣言・素材・参照をたどる](archive.md) | 75 |
| [原本のバイト・版・診断を扱う](bytes.md) | 9 |


<a id="by-area"></a>
## 仕様分野から探す

APIが扱う文書や相互運用契約で探せます。変換など複数の対象に関わる項目はそれぞれに掲載します。

### Core

[全体図での位置](../../../../../OVERVIEW.ja.md#core)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。 | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |
| [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [OstfChordVoicing](archive.md#ostfchordvoicing) | 同じコード名でも、実際に指定された音の積み方を鍵盤に表示したい。 | MIDI音高列と、指定された場合は各音のベロシティを取り出せる。 |
| [OstfClipOverview](archive.md#ostfclipoverview) | アレンジ画面にクリップを配置し、中のノートを一覧にしたい。 | クリップの識別子、開始位置、長さと格納ノートを参照できる。 |
| [OstfDirectionOverview](archive.md#ostfdirectionoverview) | 特定のトラックに書かれた演奏指示を時系列で表示したい。 | 指示の位置・種類と、音域、フレージング、即興など該当する詳細を読める。 |
| [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) | 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。 | その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。 |
| [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) | 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。 | その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。 |
| [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [OstfHarmonySpan](archive.md#ostfharmonyspan) | コード譜にコード名やスケールを有効な長さで表示したい | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) で得た譜面概要の `chords` または `scales` の1区間。開始tickと長さで横幅を決め、保存されているラベル・構成音・対象を表示できる。 |
| [OstfHarmonyTarget](archive.md#ostfharmonytarget) | 同じ時刻にあるコードやトラックのうち、どれにスケール指定がかかるか知りたい | [OstfHarmonySpan](archive.md#ostfharmonyspan) の `targets` に含まれる、対象の種類とIDの組。たとえばtypeがchordなら、同じIDのコード区間にスケールを関連付けて表示する。 |
| [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) | アドリブ候補を作る前に、そのパートで使ってよい音を知りたい | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) が返すトラックの演奏指示から、即興で使う音の出典と厳守・推奨の別を読める。スケールIDや明示された主音・音程は音選びの材料になり、フレーズの生成は呼び出し側が行う。 |
| [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) | 途中の転調をタイムラインに表示したい。 | 変更位置とそこで有効になる調を追える。 |
| [OstfKeyOverview](archive.md#ostfkeyoverview) | 曲の調の情報が確定しているかを確認したい。 | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [OstfMeterOverview](archive.md#ostfmeteroverview) | 拍子変更に合わせて拍や小節のガイドを描きたい。 | 適用位置と拍子の分子・分母を知ることができる。 |
| [OstfNoteOverview](archive.md#ostfnoteoverview) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。 | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [OstfPhrasingOverview](archive.md#ostfphrasingoverview) | メロディー候補を作る前にフレーズのまとまり方を読みたい。 | 長さ、発音の密度、輪郭やモチーフなど、作者が指定した条件を確認できる。 |
| [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) | フレーズを作るときに、そのパートの指定音域に収めたい。 | 指定された最低音・最高音と制約の種類を取得できる。 |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい。 | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [OstfScoreOverview](archive.md#ostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。 | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |
| [OstfSectionOverview](archive.md#ostfsectionoverview) | イントロやサビなどの区間をタイムラインに表示したい。 | セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。 |
| [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) | 曲全体に指定されたスケールを確認したい。 | ID、主音と音程列、指定されていれば表示名を読める。 |
| [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。 | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) | 鍵盤上で同じ音高になる異名同音を、コード譜で正しく書き分けたい。 | 音名と変化量を保持するので、たとえばC♯とD♭の表記を区別できる。 |
| [OstfTempoOverview](archive.md#ostftempooverview) | テンポトラックに速度の切替点を置きたい。 | 変更が始まるtickと、その位置からのBPMを読める。 |
| [OstfTimelineOverview](archive.md#ostftimelineoverview) | 曲の時間軸を画面に組み立てたい。 | テンポと拍子の変化、セクション、調の変更を同じScoreのtickで配置できる。 |
| [OstfTrackOverview](archive.md#ostftrackoverview) | トラック一覧から特定パートのクリップをたどりたい。 | トラックのID・名前と所属クリップをまとめて参照できる。 |
| [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) | 製作者独自の演奏指示を、その形式を知る拡張に渡したい。 | 名前空間・名前・任意の版で指示を識別できる。 |
| [OstfVisitOverview](archive.md#ostfvisitoverview) | 同じ小節を2回通るときに、今回の通過を識別したい。 | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) | 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。 | そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。 |
| [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。 | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) | 歌い回しを変えるとき、どの声部で歌詞や旋律を変えてよいか判断したい。 | 声部IDと歌詞・旋律に関する方針、候補フレーズ集合など、保存された許容条件を読める。 |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい。 | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [SuppliedCoreResource](archive.md#suppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | 付属文書が別版の譜面に結び付いたままになっていないか確認したい。 | 対応するProduction、Expression、DSP、Prepared SessionのScore参照を照合できる。 |

### OSTFP

[全体図での位置](../../../../../OVERVIEW.ja.md#project)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [classifyOstfpVersions](archive.md#classifyostfpversions) | 宣言された譜面とパッケージの版に対応する読取処理を選びたい | 既知の版の組み合わせか、未対応かを判別できる。 |
| [DecodeOstfpManifest](archive.md#decodeostfpmanifest) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [InflateOstfpMember](archive.md#inflateostfpmember) | Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。 | メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。 |
| [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) | Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。 | メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。 |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip](archive.md#inspectostfpzip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip](archive.md#inspectostfpzip-1) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip32](archive.md#inspectostfpzip32) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | 照合結果から必須素材の問題と任意素材の欠落を判別したい | 元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。 |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | 外部素材の照合で失敗した箇所を表示したい | 診断コード、対象ID、JSON Pointer、原因を取得できる。 |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | ZIP内の1ファイルの所在や大きさを調べたい。 | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい。 | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい。 | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [OstfpResourceBinding](archive.md#ostfpresourcebinding) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。 | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | ZIP内の1ファイルの所在や大きさを調べたい。 | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpSuppliedExternalAsset](archive.md#ostfpsuppliedexternalasset) | ホストが選んだ外部素材を照合に渡したい | Manifestの素材IDと、取得済みの変更されないバイト列を組み合わせる。 |
| [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) | Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。 | 許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。 |
| [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) | Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。 | 許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。 |
| [OstfpVersionFamily](archive.md#ostfpversionfamily) | 宣言された譜面とパッケージの版に対応する読取処理を選びたい | 既知の版の組み合わせか、未対応かを判別できる。 |
| [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets) | 外部素材をプロジェクトで再生する前に照合したい | ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。 |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい。 | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [readOstfpBoundResource](archive.md#readostfpboundresource) | 文書中のローカル資源IDから実際の素材バイトを渡したい。 | 文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。 |
| [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) | 文書中のローカル資源IDから実際の素材バイトを渡したい。 | 文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。 |
| [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) | Manifestにある素材IDを使って、収録済みの音声などを取り出したい。 | ローカルメンバーの宣言を確認したうえで、指定した素材のバイト列を取得できる。 |
| [ReadOstfpRange](archive.md#readostfprange) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [readOstfpReadOnly](archive.md#readostfpreadonly) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | 付属文書が別版の譜面に結び付いたままになっていないか確認したい。 | 対応するProduction、Expression、DSP、Prepared SessionのScore参照を照合できる。 |
| [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。 | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |

<a id="distributed-session"></a>
### 配布セッション

[全体図での位置](../../../../../OVERVIEW.ja.md#session)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) | セッション準備時に、どの演奏経路を使うか知りたい。 | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) | セッション準備時に、どの演奏経路を使うか知りたい。 | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |

<a id="ostf-tools"></a>
### OSTFツール

[全体図での位置](../../../../../OVERVIEW.ja.md#tools)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [discovery_iid](tools.md#discovery_iid) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [DiscoveryStage](tools.md#discoverystage) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [INoteSplitProposal](tools.md#inotesplitproposal) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [IProjectSyncSource](bytes.md#iprojectsyncsource) | VST3のToolから最新の許可済みビューを取得したい | 指定改訂以上の読み取り専用ビューを取得する。 |
| [IProjectSyncTool](bytes.md#iprojectsynctool) | VST3のToolに購読を接続して改訂を知らせたい | 読み取り元を接続または解除し、確定後に改訂を通知できる。 |
| [IProjectSyncView](bytes.md#iprojectsyncview) | 大きな同期ビューを複数回に分けて読みたい | 同じ改訂に固定されたビューからバイト範囲を読み取る。 |
| [IScaleProposal](tools.md#iscaleproposal) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [IToolDiscovery](tools.md#itooldiscovery) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [IToolProposal](tools.md#itoolproposal) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [IVelocityProposal](tools.md#ivelocityproposal) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [max_description_bytes](tools.md#max_description_bytes) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [note_split_proposal_iid](tools.md#note_split_proposal_iid) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [project_sync_source_iid](bytes.md#project_sync_source_iid) | 購読元のインターフェースを照会したい | 読み取り専用スナップショットの取得に使う試作用IDを得る。 |
| [project_sync_tool_iid](bytes.md#project_sync_tool_iid) | VST3の実インスタンスで同期対応を発見したい | 同期インターフェースの照会に使う試作用IDを得る。 |
| [project_sync_view_iid](bytes.md#project_sync_view_iid) | 改訂に固定したビューのインターフェースを照会したい | ビューの長さと範囲を読み取るための試作用IDを得る。 |
| [readNoteSplitProposal](tools.md#readnotesplitproposal) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [readScaleProposal](tools.md#readscaleproposal) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [readToolDescription](tools.md#readtooldescription) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [readToolProposal](tools.md#readtoolproposal) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [readVelocityProposal](tools.md#readvelocityproposal) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [scale_proposal_iid](tools.md#scale_proposal_iid) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [tool_proposal_iid](tools.md#tool_proposal_iid) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [velocity_proposal_iid](tools.md#velocity_proposal_iid) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [writeToolDescription](tools.md#writetooldescription) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |

<a id="sdk-utilities"></a>
### SDK共通機能

[全体図での位置](../../../../../OVERVIEW.ja.md#sdk)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [ByteError](bytes.md#byteerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [ByteSequence](bytes.md#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |

<a id="公開名一覧--az"></a>
## 公開名一覧

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [ByteError](bytes.md#byteerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [ByteSequence](bytes.md#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [classifyOstfpVersions](archive.md#classifyostfpversions) | 宣言された譜面とパッケージの版に対応する読取処理を選びたい | 既知の版の組み合わせか、未対応かを判別できる。 |
| [DecodeOstfpManifest](archive.md#decodeostfpmanifest) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [discovery_iid](tools.md#discovery_iid) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [DiscoveryStage](tools.md#discoverystage) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [InflateOstfpMember](archive.md#inflateostfpmember) | Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。 | メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。 |
| [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) | Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。 | メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。 |
| [INoteSplitProposal](tools.md#inotesplitproposal) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) | セッション準備時に、どの演奏経路を使うか知りたい。 | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip](archive.md#inspectostfpzip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip](archive.md#inspectostfpzip-1) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip32](archive.md#inspectostfpzip32) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。 | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |
| [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [IProjectSyncSource](bytes.md#iprojectsyncsource) | VST3のToolから最新の許可済みビューを取得したい | 指定改訂以上の読み取り専用ビューを取得する。 |
| [IProjectSyncTool](bytes.md#iprojectsynctool) | VST3のToolに購読を接続して改訂を知らせたい | 読み取り元を接続または解除し、確定後に改訂を通知できる。 |
| [IProjectSyncView](bytes.md#iprojectsyncview) | 大きな同期ビューを複数回に分けて読みたい | 同じ改訂に固定されたビューからバイト範囲を読み取る。 |
| [IScaleProposal](tools.md#iscaleproposal) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [IToolDiscovery](tools.md#itooldiscovery) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [IToolProposal](tools.md#itoolproposal) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [IVelocityProposal](tools.md#ivelocityproposal) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [max_description_bytes](tools.md#max_description_bytes) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [note_split_proposal_iid](tools.md#note_split_proposal_iid) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [OstfChordVoicing](archive.md#ostfchordvoicing) | 同じコード名でも、実際に指定された音の積み方を鍵盤に表示したい。 | MIDI音高列と、指定された場合は各音のベロシティを取り出せる。 |
| [OstfClipOverview](archive.md#ostfclipoverview) | アレンジ画面にクリップを配置し、中のノートを一覧にしたい。 | クリップの識別子、開始位置、長さと格納ノートを参照できる。 |
| [OstfDirectionOverview](archive.md#ostfdirectionoverview) | 特定のトラックに書かれた演奏指示を時系列で表示したい。 | 指示の位置・種類と、音域、フレージング、即興など該当する詳細を読める。 |
| [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) | 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。 | その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。 |
| [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) | 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。 | その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。 |
| [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [OstfHarmonySpan](archive.md#ostfharmonyspan) | コード譜にコード名やスケールを有効な長さで表示したい | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) で得た譜面概要の `chords` または `scales` の1区間。開始tickと長さで横幅を決め、保存されているラベル・構成音・対象を表示できる。 |
| [OstfHarmonyTarget](archive.md#ostfharmonytarget) | 同じ時刻にあるコードやトラックのうち、どれにスケール指定がかかるか知りたい | [OstfHarmonySpan](archive.md#ostfharmonyspan) の `targets` に含まれる、対象の種類とIDの組。たとえばtypeがchordなら、同じIDのコード区間にスケールを関連付けて表示する。 |
| [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) | アドリブ候補を作る前に、そのパートで使ってよい音を知りたい | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) が返すトラックの演奏指示から、即興で使う音の出典と厳守・推奨の別を読める。スケールIDや明示された主音・音程は音選びの材料になり、フレーズの生成は呼び出し側が行う。 |
| [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) | 途中の転調をタイムラインに表示したい。 | 変更位置とそこで有効になる調を追える。 |
| [OstfKeyOverview](archive.md#ostfkeyoverview) | 曲の調の情報が確定しているかを確認したい。 | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [OstfMeterOverview](archive.md#ostfmeteroverview) | 拍子変更に合わせて拍や小節のガイドを描きたい。 | 適用位置と拍子の分子・分母を知ることができる。 |
| [OstfNoteOverview](archive.md#ostfnoteoverview) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。 | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | 照合結果から必須素材の問題と任意素材の欠落を判別したい | 元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。 |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | 外部素材の照合で失敗した箇所を表示したい | 診断コード、対象ID、JSON Pointer、原因を取得できる。 |
| [OstfPhrasingOverview](archive.md#ostfphrasingoverview) | メロディー候補を作る前にフレーズのまとまり方を読みたい。 | 長さ、発音の密度、輪郭やモチーフなど、作者が指定した条件を確認できる。 |
| [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) | フレーズを作るときに、そのパートの指定音域に収めたい。 | 指定された最低音・最高音と制約の種類を取得できる。 |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | ZIP内の1ファイルの所在や大きさを調べたい。 | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) | セッション準備時に、どの演奏経路を使うか知りたい。 | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい。 | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい。 | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [OstfpResourceBinding](archive.md#ostfpresourcebinding) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。 | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | ZIP内の1ファイルの所在や大きさを調べたい。 | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpSuppliedExternalAsset](archive.md#ostfpsuppliedexternalasset) | ホストが選んだ外部素材を照合に渡したい | Manifestの素材IDと、取得済みの変更されないバイト列を組み合わせる。 |
| [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) | Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。 | 許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。 |
| [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) | Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。 | 許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。 |
| [OstfpVersionFamily](archive.md#ostfpversionfamily) | 宣言された譜面とパッケージの版に対応する読取処理を選びたい | 既知の版の組み合わせか、未対応かを判別できる。 |
| [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [OstfScoreOverview](archive.md#ostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。 | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |
| [OstfSectionOverview](archive.md#ostfsectionoverview) | イントロやサビなどの区間をタイムラインに表示したい。 | セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。 |
| [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) | 曲全体に指定されたスケールを確認したい。 | ID、主音と音程列、指定されていれば表示名を読める。 |
| [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。 | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) | 鍵盤上で同じ音高になる異名同音を、コード譜で正しく書き分けたい。 | 音名と変化量を保持するので、たとえばC♯とD♭の表記を区別できる。 |
| [OstfTempoOverview](archive.md#ostftempooverview) | テンポトラックに速度の切替点を置きたい。 | 変更が始まるtickと、その位置からのBPMを読める。 |
| [OstfTimelineOverview](archive.md#ostftimelineoverview) | 曲の時間軸を画面に組み立てたい。 | テンポと拍子の変化、セクション、調の変更を同じScoreのtickで配置できる。 |
| [OstfTrackOverview](archive.md#ostftrackoverview) | トラック一覧から特定パートのクリップをたどりたい。 | トラックのID・名前と所属クリップをまとめて参照できる。 |
| [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) | 製作者独自の演奏指示を、その形式を知る拡張に渡したい。 | 名前空間・名前・任意の版で指示を識別できる。 |
| [OstfVisitOverview](archive.md#ostfvisitoverview) | 同じ小節を2回通るときに、今回の通過を識別したい。 | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) | 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。 | そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。 |
| [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。 | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) | 歌い回しを変えるとき、どの声部で歌詞や旋律を変えてよいか判断したい。 | 声部IDと歌詞・旋律に関する方針、候補フレーズ集合など、保存された許容条件を読める。 |
| [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets) | 外部素材をプロジェクトで再生する前に照合したい | ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。 |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい。 | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [project_sync_source_iid](bytes.md#project_sync_source_iid) | 購読元のインターフェースを照会したい | 読み取り専用スナップショットの取得に使う試作用IDを得る。 |
| [project_sync_tool_iid](bytes.md#project_sync_tool_iid) | VST3の実インスタンスで同期対応を発見したい | 同期インターフェースの照会に使う試作用IDを得る。 |
| [project_sync_view_iid](bytes.md#project_sync_view_iid) | 改訂に固定したビューのインターフェースを照会したい | ビューの長さと範囲を読み取るための試作用IDを得る。 |
| [readNoteSplitProposal](tools.md#readnotesplitproposal) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [readOstfpBoundResource](archive.md#readostfpboundresource) | 文書中のローカル資源IDから実際の素材バイトを渡したい。 | 文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。 |
| [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) | 文書中のローカル資源IDから実際の素材バイトを渡したい。 | 文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。 |
| [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) | Manifestにある素材IDを使って、収録済みの音声などを取り出したい。 | ローカルメンバーの宣言を確認したうえで、指定した素材のバイト列を取得できる。 |
| [ReadOstfpRange](archive.md#readostfprange) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [readOstfpReadOnly](archive.md#readostfpreadonly) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [readScaleProposal](tools.md#readscaleproposal) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [readToolDescription](tools.md#readtooldescription) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [readToolProposal](tools.md#readtoolproposal) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [readVelocityProposal](tools.md#readvelocityproposal) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [scale_proposal_iid](tools.md#scale_proposal_iid) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [SuppliedCoreResource](archive.md#suppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [tool_proposal_iid](tools.md#tool_proposal_iid) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [velocity_proposal_iid](tools.md#velocity_proposal_iid) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | 付属文書が別版の譜面に結び付いたままになっていないか確認したい。 | 対応するProduction、Expression、DSP、Prepared SessionのScore参照を照合できる。 |
| [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。 | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [writeToolDescription](tools.md#writetooldescription) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
