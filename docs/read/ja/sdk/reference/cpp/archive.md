<a id="c--preview--open-packages-and-resolve-resources"></a>
# C++（プレビュー） · プロジェクトを開き、宣言・素材・参照をたどる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/archive.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/cpp/archive.md)



プロジェクトを開き、宣言・素材・参照をたどる

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [classifyOstfpVersions](#classifyostfpversions) | 宣言された譜面とパッケージの版に対応する読取処理を選びたい | 既知の版の組み合わせか、未対応かを判別できる。 |
| [DecodeOstfpManifest](#decodeostfpmanifest) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [decodeOstfpManifestJson](#decodeostfpmanifestjson) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [identifyOstfpDeclaredVersions](#identifyostfpdeclaredversions) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [identifyOstfScoreVersion](#identifyostfscoreversion) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [InflateOstfpMember](#inflateostfpmember) | Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。 | メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。 |
| [inflateOstfpWithZlib](#inflateostfpwithzlib) | Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。 | メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。 |
| [inspectCandidatePreparedSessionRoute](#inspectcandidatepreparedsessionroute) | セッション準備時に、どの演奏経路を使うか知りたい。 | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [inspectOstfpPrefix](#inspectostfpprefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspectOstfpReadOnly](#inspectostfpreadonly) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [inspectOstfpStoredZip](#inspectostfpstoredzip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip](#inspectostfpzip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip](#inspectostfpzip-1) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip32](#inspectostfpzip32) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfScoreOverview](#inspectostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。 | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [OstfChordVoicing](#ostfchordvoicing) | 同じコード名でも、実際に指定された音の積み方を鍵盤に表示したい。 | MIDI音高列と、指定された場合は各音のベロシティを取り出せる。 |
| [OstfClipOverview](#ostfclipoverview) | アレンジ画面にクリップを配置し、中のノートを一覧にしたい。 | クリップの識別子、開始位置、長さと格納ノートを参照できる。 |
| [OstfDirectionOverview](#ostfdirectionoverview) | 特定のトラックに書かれた演奏指示を時系列で表示したい。 | 指示の位置・種類と、音域、フレージング、即興など該当する詳細を読める。 |
| [OstfEffectiveKeyScale](#ostfeffectivekeyscale) | 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。 | その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。 |
| [ostfEffectiveKeyScale](#ostfeffectivekeyscale-1) | 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。 | その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。 |
| [ostfElapsedSampleFrames](#ostfelapsedsampleframes) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [ostfElapsedScoreSeconds](#ostfelapsedscoreseconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [ostfElapsedSourceSampleFrames](#ostfelapsedsourcesampleframes) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [OstfHarmonySpan](#ostfharmonyspan) | コード譜にコード名やスケールを有効な長さで表示したい | [inspectOstfScoreOverview](#inspectostfscoreoverview) で得た譜面概要の `chords` または `scales` の1区間。開始tickと長さで横幅を決め、保存されているラベル・構成音・対象を表示できる。 |
| [OstfHarmonyTarget](#ostfharmonytarget) | 同じ時刻にあるコードやトラックのうち、どれにスケール指定がかかるか知りたい | [OstfHarmonySpan](#ostfharmonyspan) の `targets` に含まれる、対象の種類とIDの組。たとえばtypeがchordなら、同じIDのコード区間にスケールを関連付けて表示する。 |
| [OstfImprovisationOverview](#ostfimprovisationoverview) | アドリブ候補を作る前に、そのパートで使ってよい音を知りたい | [inspectOstfScoreOverview](#inspectostfscoreoverview) が返すトラックの演奏指示から、即興で使う音の出典と厳守・推奨の別を読める。スケールIDや明示された主音・音程は音選びの材料になり、フレーズの生成は呼び出し側が行う。 |
| [OstfKeyChangeOverview](#ostfkeychangeoverview) | 途中の転調をタイムラインに表示したい。 | 変更位置とそこで有効になる調を追える。 |
| [OstfKeyOverview](#ostfkeyoverview) | 曲の調の情報が確定しているかを確認したい。 | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [OstfMeterOverview](#ostfmeteroverview) | 拍子変更に合わせて拍や小節のガイドを描きたい。 | 適用位置と拍子の分子・分母を知ることができる。 |
| [OstfNoteOverview](#ostfnoteoverview) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。 | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [OstfpDeclaredVersions](#ostfpdeclaredversions) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。 | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [OstfPerformancePlanOverview](#ostfperformanceplanoverview) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | 照合結果から必須素材の問題と任意素材の欠落を判別したい | 元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。 |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | 外部素材の照合で失敗した箇所を表示したい | 診断コード、対象ID、JSON Pointer、原因を取得できる。 |
| [OstfPhrasingOverview](#ostfphrasingoverview) | メロディー候補を作る前にフレーズのまとまり方を読みたい。 | 長さ、発音の密度、輪郭やモチーフなど、作者が指定した条件を確認できる。 |
| [OstfPitchRangeDirectionOverview](#ostfpitchrangedirectionoverview) | フレーズを作るときに、そのパートの指定音域に収めたい。 | 指定された最低音・最高音と制約の種類を取得できる。 |
| [OstfpManifestProjection](#ostfpmanifestprojection) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | ZIP内の1ファイルの所在や大きさを調べたい。 | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpPreparedSessionRoute](#ostfppreparedsessionroute) | セッション準備時に、どの演奏経路を使うか知りたい。 | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpReadOnlyInspection](#ostfpreadonlyinspection) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [OstfpReadOnlyLimits](#ostfpreadonlylimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい。 | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpReadOnlyScore](#ostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい。 | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [OstfpResourceBinding](#ostfpresourcebinding) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。 | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
| [OstfpStoredMember](#ostfpstoredmember) | ZIP内の1ファイルの所在や大きさを調べたい。 | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpSuppliedExternalAsset](#ostfpsuppliedexternalasset) | ホストが選んだ外部素材を照合に渡したい | Manifestの素材IDと、取得済みの変更されないバイト列を組み合わせる。 |
| [ostfpUnicode15PathKey](#ostfpunicode15pathkey) | Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。 | 許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。 |
| [OstfpUnicodePathKey](#ostfpunicodepathkey) | Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。 | 許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。 |
| [OstfpVersionFamily](#ostfpversionfamily) | 宣言された譜面とパッケージの版に対応する読取処理を選びたい | 既知の版の組み合わせか、未対応かを判別できる。 |
| [OstfSampleFrameFraction](#ostfsampleframefraction) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [OstfScoreOverview](#ostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。 | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |
| [OstfSectionOverview](#ostfsectionoverview) | イントロやサビなどの区間をタイムラインに表示したい。 | セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。 |
| [OstfSongScaleOverview](#ostfsongscaleoverview) | 曲全体に指定されたスケールを確認したい。 | ID、主音と音程列、指定されていれば表示名を読める。 |
| [OstfSpecialTrackOverview](#ostfspecialtrackoverview) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。 | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [OstfSpelledPitchClass](#ostfspelledpitchclass) | 鍵盤上で同じ音高になる異名同音を、コード譜で正しく書き分けたい。 | 音名と変化量を保持するので、たとえばC♯とD♭の表記を区別できる。 |
| [OstfTempoOverview](#ostftempooverview) | テンポトラックに速度の切替点を置きたい。 | 変更が始まるtickと、その位置からのBPMを読める。 |
| [OstfTimelineOverview](#ostftimelineoverview) | 曲の時間軸を画面に組み立てたい。 | テンポと拍子の変化、セクション、調の変更を同じScoreのtickで配置できる。 |
| [OstfTrackOverview](#ostftrackoverview) | トラック一覧から特定パートのクリップをたどりたい。 | トラックのID・名前と所属クリップをまとめて参照できる。 |
| [OstfVendorDirectionOverview](#ostfvendordirectionoverview) | 製作者独自の演奏指示を、その形式を知る拡張に渡したい。 | 名前空間・名前・任意の版で指示を識別できる。 |
| [OstfVisitOverview](#ostfvisitoverview) | 同じ小節を2回通るときに、今回の通過を識別したい。 | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [OstfVisitPartOverview](#ostfvisitpartoverview) | 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。 | そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。 |
| [OstfVisitSegmentOverview](#ostfvisitsegmentoverview) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。 | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfVocalFreedomOverview](#ostfvocalfreedomoverview) | 歌い回しを変えるとき、どの声部で歌詞や旋律を変えてよいか判断したい。 | 声部IDと歌詞・旋律に関する方針、候補フレーズ集合など、保存された許容条件を読める。 |
| [preflightOstfpExternalAssets](#preflightostfpexternalassets) | 外部素材をプロジェクトで再生する前に照合したい | ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。 |
| [prepareOstfpReadOnlyScore](#prepareostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい。 | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [readOstfpBoundResource](#readostfpboundresource) | 文書中のローカル資源IDから実際の素材バイトを渡したい。 | 文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。 |
| [readOstfpDeclaredResource](#readostfpdeclaredresource) | 文書中のローカル資源IDから実際の素材バイトを渡したい。 | 文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。 |
| [readOstfpEmbeddedAsset](#readostfpembeddedasset) | Manifestにある素材IDを使って、収録済みの音声などを取り出したい。 | ローカルメンバーの宣言を確認したうえで、指定した素材のバイト列を取得できる。 |
| [ReadOstfpRange](#readostfprange) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [readOstfpReadOnly](#readostfpreadonly) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。 | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [SuppliedCoreResource](#suppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [verifyCandidateCompanionScorePins](#verifycandidatecompanionscorepins) | 付属文書が別版の譜面に結び付いたままになっていないか確認したい。 | 対応するProduction、Expression、DSP、Prepared SessionのScore参照を照合できる。 |
| [verifyOstfpManifestMembers](#verifyostfpmanifestmembers) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。 | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |

## classifyOstfpVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#classifyostfpversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#classifyostfpversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#classifyostfpversions)

**使う場面**　宣言された譜面とパッケージの版に対応する読取処理を選びたい。

**得られるもの**　既知の版の組み合わせか、未対応かを判別できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

SDK メンバーの検証によってサポートされる正確なバージョンカップルと一致します。

~~~cpp
OstfpVersionFamily classifyOstfpVersions(std::string_view packageVersion, std::string_view scoreVersion) noexcept
~~~

**戻り値** `OstfpVersionFamily`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L14) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L299)

## DecodeOstfpManifest

[EN](../../../../en/sdk/reference/cpp/archive.md#decodeostfpmanifest) · [ES](../../../../es/sdk/reference/cpp/archive.md#decodeostfpmanifest) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#decodeostfpmanifest)

**使う場面**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ホストの厳格な JSON パルサーを使用して提供された Manifest スナップショットを解除します。

~~~cpp
using DecodeOstfpManifest = std::function<OstfpManifestProjection(const ByteSequence&)>
~~~

**この型を使う操作** [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L48)

## decodeOstfpManifestJson

[EN](../../../../en/sdk/reference/cpp/archive.md#decodeostfpmanifestjson) · [ES](../../../../es/sdk/reference/cpp/archive.md#decodeostfpmanifestjson) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#decodeostfpmanifestjson)

**使う場面**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

オプションのJSonconsバックエンドを使用して地元のマニフェスト宣言を解読します。

~~~cpp
OstfpManifestProjection decodeOstfpManifestJson(const ByteSequence& manifest)
~~~

**戻り値** `OstfpManifestProjection`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L286) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L86)

## identifyOstfpDeclaredVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions)

**使う場面**　検査に使う読取器を選ぶため、最初に宣言された版を知りたい。

**得られるもの**　Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ホストルーティングの宣言されたバージョンをチェックします。文書とメンバーの認証は別々のステップです。

~~~cpp
OstfpDeclaredVersions identifyOstfpDeclaredVersions(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes)
~~~

**戻り値** `OstfpDeclaredVersions`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L14) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L242)

## identifyOstfScoreVersion

[EN](../../../../en/sdk/reference/cpp/archive.md#identifyostfscoreversion) · [ES](../../../../es/sdk/reference/cpp/archive.md#identifyostfscoreversion) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#identifyostfscoreversion)

**使う場面**　検査に使う読取器を選ぶため、最初に宣言された版を知りたい。

**得られるもの**　Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

限定独自または組み込まれたスコアバイトの宣言されたバージョンを読む。

~~~cpp
std::string identifyOstfScoreVersion(const ByteSequence& score)
~~~

**戻り値** `std::string`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L23) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L241)

## InflateOstfpMember

[EN](../../../../en/sdk/reference/cpp/archive.md#inflateostfpmember) · [ES](../../../../es/sdk/reference/cpp/archive.md#inflateostfpmember) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inflateostfpmember)

**使う場面**　Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。

**得られるもの**　メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

1 原油流を流すすべての入力を消費し、出力サイズバイトを正確に記入した後にのみ真実に戻ります。

~~~cpp
using InflateOstfpMember = std::function<bool(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)>
~~~

**この型を使う操作** [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1) · [inspectOstfpZip32](archive.md#inspectostfpzip32)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L33)

## inflateOstfpWithZlib

[EN](../../../../en/sdk/reference/cpp/archive.md#inflateostfpwithzlib) · [ES](../../../../es/sdk/reference/cpp/archive.md#inflateostfpwithzlib) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inflateostfpwithzlib)

**使う場面**　Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。

**得られるもの**　メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

InspectOstfpZip32のためのオプションのzlibバックエンド。

~~~cpp
bool inflateOstfpWithZlib(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)
~~~

**戻り値** `bool`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_deflate_zlib.hpp#L10) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L234)

## inspectCandidatePreparedSessionRoute

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute)

**使う場面**　セッション準備時に、どの演奏経路を使うか知りたい。

**得られるもの**　保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

候補者同伴のピンを確認し、選択したセッションルートを返します。

~~~cpp
std::optional<OstfpPreparedSessionRoute> inspectCandidatePreparedSessionRoute( const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値** `std::optional<OstfpPreparedSessionRoute>`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L274) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L359)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpprefix)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

メンバーを抽出せずに2つの主要な地元の記録を認識する。

~~~cpp
inline OstfpPrefixInspection inspectOstfpPrefix(const ByteSequence::Bytes& source, std::uint64_t maxByteLength)
~~~

**戻り値** `OstfpPrefixInspection`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L17) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_prefix.cpp#L10)

## inspectOstfpReadOnly

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpreadonly) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpreadonly) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpreadonly)

**使う場面**　ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。

**得られるもの**　受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

組み込まれたZIP、ユニコード、JSONアダプターを使用して結合されたOSTFPをチェックします。空っぽの概要は、宣言されたバージョンカップルをホストの読者に譲渡します。

~~~cpp
OstfpReadOnlyInspection inspectOstfpReadOnly(const ByteSequence::Bytes& bytes, const OstfpReadOnlyLimits& limits)
~~~

**戻り値** `OstfpReadOnlyInspection`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L23) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L98)

## inspectOstfpStoredZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpstoredzip) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpstoredzip) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpstoredzip)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

通常の ASCII メンバーパスで保存された ZIP32 アーカイブを確認します。

~~~cpp
OstfpStoredZipInspection inspectOstfpStoredZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes)
~~~

**戻り値** `OstfpStoredZipInspection`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L29) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_members_win.cpp#L26)

## inspectOstfpZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ZIP32 または ZIP64 シングルディスクを提供されたメモリ制限の範囲内で認証します。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate = {})
~~~

**戻り値** `OstfpStoredZipInspection`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L46) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip-1) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip-1) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip-1)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ホストが提供するユニコード15パス認証と衝突キーで読む。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate, const OstfpUnicodePathKey& unicodePathKey)
~~~

**戻り値** `OstfpStoredZipInspection`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L51) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip32

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip32) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip32) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip32)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ZIP32 メンバーの保存またはデフラットを有効にし、正確なオリジナルアーカイブを保持します。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip32(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate)
~~~

**戻り値** `OstfpStoredZipInspection`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L41) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L84)

## inspectOstfScoreOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfscoreoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfscoreoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfscoreoverview)

**使う場面**　C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。

**得られるもの**　曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

読むだけのスコア概要に必要なフィールドを確認します。

~~~cpp
OstfScoreOverview inspectOstfScoreOverview(const ByteSequence& score)
~~~

**戻り値** `OstfScoreOverview`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L241) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L90)

## inspectSuppliedCoreResource

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource)

**使う場面**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![同じ長さの2つのWAVを照合する](../../../../../images/workshop/ja/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

ホストが選んだバイト列を単体Coreの素材に照合し、URIはそのまま保持します。

~~~cpp
SuppliedCoreResource inspectSuppliedCoreResource(const ByteSequence& score, std::string_view resourceId, const ByteSequence& supplied)
~~~

**戻り値** `SuppliedCoreResource`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L338) · [操作の契約](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [実際の呼び出し](../../../../../../examples/sdk/check_recording.cpp#L14)

## OstfChordVoicing

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfchordvoicing) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfchordvoicing) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfchordvoicing)

**使う場面**　同じコード名でも、実際に指定された音の積み方を鍵盤に表示したい。

**得られるもの**　MIDI音高列と、指定された場合は各音のベロシティを取り出せる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfChordVoicing final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::vector<std::uint8_t> pitches` | — |
| `std::optional<std::vector<std::optional<std::uint8_t>>> velocities` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L175)

## OstfClipOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfclipoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfclipoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfclipoverview)

**使う場面**　アレンジ画面にクリップを配置し、中のノートを一覧にしたい。

**得られるもの**　クリップの識別子、開始位置、長さと格納ノートを参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfClipOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::optional<std::string> name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `bool enabled` | — |
| `std::size_t noteCount` | — |
| `std::vector<OstfNoteOverview> notes` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L36)

## OstfDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfdirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfdirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfdirectionoverview)

**使う場面**　特定のトラックに書かれた演奏指示を時系列で表示したい。

**得られるもの**　指示の位置・種類と、音域、フレージング、即興など該当する詳細を読める。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfDirectionOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::string type` | — |
| `std::uint64_t startTick` | — |
| `std::optional<std::uint64_t> durationTicks` | — |
| `std::optional<std::string> label` | — |
| `std::optional<std::string> playingRole` | — |
| `std::optional<OstfPitchRangeDirectionOverview> pitchRange` | — |
| `std::optional<OstfImprovisationOverview> improvisation` | — |
| `std::optional<OstfPhrasingOverview> phrasing` | — |
| `std::optional<OstfVocalFreedomOverview> vocalFreedom` | — |
| `std::optional<OstfVendorDirectionOverview> vendor` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L91)

## OstfEffectiveKeyScale

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfeffectivekeyscale) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfeffectivekeyscale) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfeffectivekeyscale)

**使う場面**　転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。

**得られるもの**　その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfEffectiveKeyScale final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |

**この型を使う操作** [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L243)

## ostfEffectiveKeyScale

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1)

**使う場面**　転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。

**得られるもの**　その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スコアのスケールでカノニック効果的なキースケールを解決します。曖昧、欠席またはサポートされていないキーがゼロロに戻ります。

~~~cpp
std::optional<OstfEffectiveKeyScale> ostfEffectiveKeyScale(const OstfScoreOverview& score, std::uint64_t tick)
~~~

**戻り値** `std::optional<OstfEffectiveKeyScale>`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L249) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L112)

## ostfElapsedSampleFrames

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedsampleframes) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedsampleframes) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedsampleframes)

**使う場面**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

概要に倍精度浮動小数点数として保持したBPMを使い、フレーム数を正確な分数で返します。

~~~cpp
OstfSampleFrameFraction ostfElapsedSampleFrames(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**戻り値** `OstfSampleFrameFraction`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L261) · [操作の契約](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L22)

## ostfElapsedScoreSeconds

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds)

**使う場面**　選択した小節が再生時間にして何秒か、タイムラインに表示したい。

**得られるもの**　譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![同じ480 tickの2区間をテンポ変更前後の秒数と比較](../../../../../images/api/ja/tempo.svg)

120 BPMの1拍は0.5秒、60 BPMの1拍は1秒です。この2拍を選んだ範囲の再生時間は合計1.5秒です。

ホストディスプレイのための半オープンスコアチック範囲を超える著作スピードを統合し、数秒で。スピードが効果的でない場合、または地図が間隔を説明できない場合。

~~~cpp
double ostfElapsedScoreSeconds(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick)
~~~

**戻り値** `double`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L253) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L154)

## ostfElapsedSourceSampleFrames

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes)

**使う場面**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![44.1 kHzで2拍の長さをフレーム数に換算](../../../../../images/workflows/ja/selection-time.svg)

この曲を44,100 Hzで扱うと、最初の1拍は42,336フレーム、次の1拍は21,168フレーム、合わせて63,504フレームです。最初の1 tickだけなら441/10フレーム（44.1）です。波形上の位置やバッファーの長さを整数で決める時点まで、ホストは端数を保持できます。

元のCoreファイルに書かれた十進テンポを使い、指定サンプルレートで選択区間の開始tickから終了tickの直前までの長さを測ります。

~~~cpp
OstfSampleFrameFraction ostfElapsedSourceSampleFrames(const ByteSequence& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**戻り値** `OstfSampleFrameFraction`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L265) · [操作の契約](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [実際の呼び出し](../../../../../../examples/sdk/selection_frames.cpp#L15)

## OstfHarmonySpan

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfharmonyspan) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfharmonyspan) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfharmonyspan)

**使う場面**　コード譜にコード名やスケールを有効な長さで表示したい。

**得られるもの**　[inspectOstfScoreOverview](#inspectostfscoreoverview) で得た譜面概要の `chords` または `scales` の1区間。開始tickと長さで横幅を決め、保存されているラベル・構成音・対象を表示できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![4小節のコード進行を譜面上のtickに配置したコード譜](../../../../../images/api/ja/chord-chart.svg)

Liteの4小節をCoreに展開すると、Am・F・C・Gが1小節ずつ、各3840 tick続きます。開始位置と長さを使ってコード名を表示できます。

~~~cpp
struct OstfHarmonySpan final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::string> label` | — |
| `std::vector<OstfHarmonyTarget> targets` | — |
| `std::optional<OstfSpelledPitchClass> tonic` | — |
| `std::optional<OstfSpelledPitchClass> root` | — |
| `std::optional<OstfSpelledPitchClass> bass` | — |
| `std::vector<std::uint8_t> intervals` | — |
| `std::optional<OstfChordVoicing> voicing` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L180)

## OstfHarmonyTarget

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfharmonytarget) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfharmonytarget) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfharmonytarget)

**使う場面**　同じ時刻にあるコードやトラックのうち、どれにスケール指定がかかるか知りたい。

**得られるもの**　[OstfHarmonySpan](#ostfharmonyspan) の `targets` に含まれる、対象の種類とIDの組。たとえばtypeがchordなら、同じIDのコード区間にスケールを関連付けて表示する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfHarmonyTarget final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string type` | — |
| `std::string id` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L170)

## OstfImprovisationOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfimprovisationoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfimprovisationoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfimprovisationoverview)

**使う場面**　アドリブ候補を作る前に、そのパートで使ってよい音を知りたい。

**得られるもの**　[inspectOstfScoreOverview](#inspectostfscoreoverview) が返すトラックの演奏指示から、即興で使う音の出典と厳守・推奨の別を読める。スケールIDや明示された主音・音程は音選びの材料になり、フレーズの生成は呼び出し側が行う。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfImprovisationOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string adherence` | — |
| `std::string sourceType` | — |
| `std::vector<std::string> scaleIds` | — |
| `std::optional<OstfSpelledPitchClass> explicitTonic` | — |
| `std::vector<std::uint8_t> explicitIntervals` | — |
| `std::optional<std::string> explicitLabel` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L57)

## OstfKeyChangeOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfkeychangeoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfkeychangeoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfkeychangeoverview)

**使う場面**　途中の転調をタイムラインに表示したい。

**得られるもの**　変更位置とそこで有効になる調を追える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfKeyChangeOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::uint64_t atTick` | — |
| `OstfKeyOverview key` | — |
| `std::optional<std::string> label` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L142)

## OstfKeyOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfkeyoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfkeyoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfkeyoverview)

**使う場面**　曲の調の情報が確定しているかを確認したい。

**得られるもの**　明示された状態を区別して、与えられている主音やモードを使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfKeyOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string state` | — |
| `std::optional<OstfSpelledPitchClass> tonic` | — |
| `std::optional<std::string> mode` | — |
| `std::optional<std::string> label` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L135)

## OstfMeterOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfmeteroverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfmeteroverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfmeteroverview)

**使う場面**　拍子変更に合わせて拍や小節のガイドを描きたい。

**得られるもの**　適用位置と拍子の分子・分母を知ることができる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfMeterOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::uint64_t atTick` | — |
| `std::uint8_t numerator` | — |
| `std::uint8_t denominator` | — |
| `std::vector<std::uint8_t> beatGroups` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L118)

## OstfNoteOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfnoteoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfnoteoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfnoteoverview)

**使う場面**　ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。

**得られるもの**　ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfNoteOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::int64_t relativeStartTick` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::uint8_t> pitch` | — |
| `std::optional<std::string> soundSlotId` | — |
| `std::optional<std::uint8_t> velocity` | — |
| `bool enabled` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L25)

## OstfpDeclaredVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpdeclaredversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpdeclaredversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpdeclaredversions)

**使う場面**　検査に使う読取器を選ぶため、最初に宣言された版を知りたい。

**得られるもの**　Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpDeclaredVersions final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string packageVersion` | — |
| `std::string scoreVersion` | — |

**この型を使う操作** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L8)

## OstfPerformancePlanOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfperformanceplanoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfperformanceplanoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfperformanceplanoverview)

**使う場面**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfPerformancePlanOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::string defaultRealization` | — |
| `std::vector<OstfVisitOverview> visits` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L219)

## OstfpExternalAssetAssessment

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpexternalassetassessment) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpexternalassetassessment) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpexternalassetassessment)

**使う場面**　照合結果から必須素材の問題と任意素材の欠落を判別したい。

**得られるもの**　元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpExternalAssetAssessment final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `ArtifactIdentity originalIdentity` | — |
| `std::vector<OstfpExternalAssetFinding> findings` | — |
| `std::vector<std::string> unresolvedOptionalAssetIds` | — |

**この型を使う操作** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L300) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpexternalassetfinding) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpexternalassetfinding) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpexternalassetfinding)

**使う場面**　外部素材の照合で失敗した箇所を表示したい。

**得られるもの**　診断コード、対象ID、JSON Pointer、原因を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpExternalAssetFinding final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string code` | — |
| `std::string targetId` | — |
| `std::string pointer` | — |
| `std::string cause` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L293)

## OstfPhrasingOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfphrasingoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfphrasingoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfphrasingoverview)

**使う場面**　メロディー候補を作る前にフレーズのまとまり方を読みたい。

**得られるもの**　長さ、発音の密度、輪郭やモチーフなど、作者が指定した条件を確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfPhrasingOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string adherence` | — |
| `std::optional<std::pair<std::uint64_t, std::uint64_t>> phraseLengthTicks` | — |
| `std::optional<std::pair<double, double>> onsetGroupsPerQuarter` | — |
| `std::optional<std::string> development` | — |
| `std::optional<std::string> contour` | — |
| `std::optional<std::string> energyShape` | — |
| `std::optional<std::string> motifRef` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L66)

## OstfPitchRangeDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview)

**使う場面**　フレーズを作るときに、そのパートの指定音域に収めたい。

**得られるもの**　指定された最低音・最高音と制約の種類を取得できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfPitchRangeDirectionOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::uint8_t lowPitch` | — |
| `std::uint8_t highPitch` | — |
| `std::string constraint` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L46)

## OstfpManifestProjection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpmanifestprojection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpmanifestprojection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpmanifestprojection)

**使う場面**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpManifestProjection final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string packageFormat` | — |
| `std::string packageVersion` | — |
| `std::string scoreFormat` | — |
| `std::string scoreVersion` | — |
| `OstfpMemberDeclaration score` | — |
| `std::vector<OstfpMemberDeclaration> documents` | — |
| `std::vector<OstfpMemberDeclaration> assets` | — |
| `std::vector<OstfpMemberDeclaration> history` | — |
| `std::vector<OstfpResourceBinding> bindings` | — |

**この型を使う操作** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L35)

## OstfpMemberDeclaration

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpmemberdeclaration) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpmemberdeclaration) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpmemberdeclaration)

**使う場面**　ZIP内の1ファイルの所在や大きさを調べたい。

**得られるもの**　対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpMemberDeclaration final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string path` | — |
| `std::string sha256` | — |
| `std::optional<std::uint64_t> byteLength` | — |
| `std::string assetId` | — |
| `std::string purpose` | — |
| `std::string mediaType` | — |
| `std::string role` | — |
| `std::string family` | — |
| `std::string version` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L16)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpprefixinspection)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpPrefixInspection final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `ByteSequence original` | — |
| `static constexpr std::string_view scope = "local-header-prefix"` | — |

**この型を使う操作** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L11)

## OstfpPreparedSessionRoute

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfppreparedsessionroute) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfppreparedsessionroute) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfppreparedsessionroute)

**使う場面**　セッション準備時に、どの演奏経路を使うか知りたい。

**得られるもの**　保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~cpp
struct OstfpPreparedSessionRoute final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `OstfPerformancePlanOverview plan` | — |
| `std::size_t anchorIndex` | — |

**この型を使う操作** [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L268)

## OstfpReadOnlyInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlyinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlyinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlyinspection)

**使う場面**　ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。

**得られるもの**　受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpReadOnlyInspection final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `OstfpDeclaredVersions versions` | — |
| `std::optional<OstfScoreOverview> overview` | — |

**この型を使う操作** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L16)

## OstfpReadOnlyLimits

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlylimits) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlylimits) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlylimits)

**使う場面**　大きすぎるプロジェクトを開く際のメモリ使用を制限したい。

**得られるもの**　アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpReadOnlyLimits final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::uint64_t archiveBytes` | — |
| `std::uint64_t members` | — |
| `std::uint64_t expandedBytes` | — |
| `std::uint64_t manifestBytes` | — |
| `std::uint64_t memberBytes` | — |

**この型を使う操作** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L8)

## OstfpReadOnlyScore

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlyscore) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlyscore) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlyscore)

**使う場面**　内包譜面を読み取り専用の表示器に渡したい。

**得られるもの**　メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpReadOnlyScore final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `OstfpVersionFamily family` | — |
| `ByteSequence score` | — |

**この型を使う操作** [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L17)

## OstfpResourceBinding

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpresourcebinding) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpresourcebinding) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpresourcebinding)

**使う場面**　文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。

**得られるもの**　所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpResourceBinding final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string documentPath` | — |
| `std::string resourceKind` | — |
| `std::string resourceId` | — |
| `std::string assetId` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L28)

## OstfpStoredMember

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpstoredmember) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpstoredmember) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpstoredmember)

**使う場面**　ZIP内の1ファイルの所在や大きさを調べたい。

**得られるもの**　対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpStoredMember final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string path` | — |
| `std::uint64_t dataOffset` | — |
| `std::uint64_t byteLength` | — |
| `std::optional<ByteSequence> inflated` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L12)

## OstfpStoredZipInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpstoredzipinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpstoredzipinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpstoredzipinspection)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpStoredZipInspection final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `const ByteSequence original` | — |
| `const std::vector<OstfpStoredMember> members` | — |
| `static constexpr std::string_view scope = "stored-zip32"` | — |
| `ByteSequence readMember(std::string_view path, std::uint64_t maxByteLength) const` | パッケージ内のファイルを指定パスで読み出す。 |
| `ByteSequence readVerifiedMember(std::string_view path, const ArtifactIdentity& expected, std::uint64_t maxByteLength) const` | 検査条件に従い、対象のZIPメンバーのデータを読み出す。 |

**この型を使う操作** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) · [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) · [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L19)

## OstfpSuppliedExternalAsset

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset)

**使う場面**　ホストが選んだ外部素材を照合に渡したい。

**得られるもの**　Manifestの素材IDと、取得済みの変更されないバイト列を組み合わせる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
struct OstfpSuppliedExternalAsset final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `ByteSequence bytes` | — |

**この型を使う操作** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L288)

## ostfpUnicode15PathKey

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpunicode15pathkey) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpunicode15pathkey) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpunicode15pathkey)

**使う場面**　Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。

**得られるもの**　許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ユニコード15 NFC 認証と OSTFP レーダーの衝突キー。

~~~cpp
std::string ostfpUnicode15PathKey(std::string_view path)
~~~

**戻り値** `std::string`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_unicode15.hpp#L10) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L222)

## OstfpUnicodePathKey

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpunicodepathkey) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpunicodepathkey) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpunicodepathkey)

**使う場面**　Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。

**得られるもの**　許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

Unicode 15 レパートリーと NFC を有効にし、その後 Unicode 15 の完全なケースフラットの衝突キーを返します。ByteError で無効な名前を拒否します。オリジナル UTF-8 バイトは、メンバーの検索名に残ります。

~~~cpp
using OstfpUnicodePathKey = std::function<std::string(std::string_view)>
~~~

**この型を使う操作** [inspectOstfpZip](archive.md#inspectostfpzip-1)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L38)

## OstfpVersionFamily

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpversionfamily) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpversionfamily) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpversionfamily)

**使う場面**　宣言された譜面とパッケージの版に対応する読取処理を選びたい。

**得られるもの**　既知の版の組み合わせか、未対応かを判別できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~cpp
enum class OstfpVersionFamily
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `baseline54` | — |
| `candidate60` | — |
| `unsupported` | — |

**この型を使う操作** [classifyOstfpVersions](archive.md#classifyostfpversions)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L11)

## OstfSampleFrameFraction

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsampleframefraction) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsampleframefraction) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsampleframefraction)

**使う場面**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfSampleFrameFraction final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::uint64_t numerator` | — |
| `std::uint64_t denominator` | — |

**この型を使う操作** [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L255)

## OstfScoreOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfscoreoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfscoreoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfscoreoverview)

**使う場面**　C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。

**得られるもの**　曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfScoreOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string version` | — |
| `std::string title` | — |
| `std::uint32_t ppq` | — |
| `std::vector<OstfTrackOverview> tracks` | — |
| `OstfTimelineOverview timeline` | — |
| `std::optional<std::string> primaryMelodyTrackId` | — |
| `std::optional<std::string> primaryLyricDocumentId` | — |
| `std::vector<OstfSpecialTrackOverview> specialTracks` | — |
| `std::vector<OstfHarmonySpan> chords` | — |
| `std::vector<OstfHarmonySpan> scales` | — |
| `std::optional<OstfSongScaleOverview> songScale` | — |
| `std::vector<OstfPerformancePlanOverview> performancePlans` | — |

**この型を使う操作** [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) · [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) · [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L225)

## OstfSectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsectionoverview)

**使う場面**　イントロやサビなどの区間をタイムラインに表示したい。

**得られるもの**　セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfSectionOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::string> role` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L125)

## OstfSongScaleOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsongscaleoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsongscaleoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsongscaleoverview)

**使う場面**　曲全体に指定されたスケールを確認したい。

**得られるもの**　ID、主音と音程列、指定されていれば表示名を読める。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfSongScaleOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |
| `std::optional<std::string> label` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L193)

## OstfSpecialTrackOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfspecialtrackoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfspecialtrackoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfspecialtrackoverview)

**使う場面**　歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。

**得られるもの**　専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfSpecialTrackOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::string kind` | — |
| `std::optional<std::string> documentId` | — |
| `std::optional<std::string> voiceId` | — |
| `std::optional<std::string> trackId` | — |
| `std::vector<std::string> voiceIds` | — |
| `std::vector<std::string> memberTrackIds` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L159)

## OstfSpelledPitchClass

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfspelledpitchclass) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfspelledpitchclass) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfspelledpitchclass)

**使う場面**　鍵盤上で同じ音高になる異名同音を、コード譜で正しく書き分けたい。

**得られるもの**　音名と変化量を保持するので、たとえばC♯とD♭の表記を区別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfSpelledPitchClass final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `char step` | — |
| `std::int8_t alter` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L52)

## OstfTempoOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftempooverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftempooverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftempooverview)

**使う場面**　テンポトラックに速度の切替点を置きたい。

**得られるもの**　変更が始まるtickと、その位置からのBPMを読める。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfTempoOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::uint64_t atTick` | — |
| `double bpm` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L113)

## OstfTimelineOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftimelineoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftimelineoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftimelineoverview)

**使う場面**　曲の時間軸を画面に組み立てたい。

**得られるもの**　テンポと拍子の変化、セクション、調の変更を同じScoreのtickで配置できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfTimelineOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::vector<OstfTempoOverview> tempos` | — |
| `std::vector<OstfMeterOverview> meters` | — |
| `std::optional<std::uint64_t> durationTicks` | — |
| `std::optional<std::uint64_t> barOriginTick` | — |
| `std::vector<OstfSectionOverview> sections` | — |
| `std::optional<OstfKeyOverview> initialKey` | — |
| `std::vector<OstfKeyChangeOverview> keyChanges` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L149)

## OstfTrackOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftrackoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftrackoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftrackoverview)

**使う場面**　トラック一覧から特定パートのクリップをたどりたい。

**得られるもの**　トラックのID・名前と所属クリップをまとめて参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfTrackOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::size_t clipCount` | — |
| `std::vector<OstfClipOverview> clips` | — |
| `std::vector<OstfDirectionOverview> directions` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L105)

## OstfVendorDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvendordirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvendordirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvendordirectionoverview)

**使う場面**　製作者独自の演奏指示を、その形式を知る拡張に渡したい。

**得られるもの**　名前空間・名前・任意の版で指示を識別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfVendorDirectionOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string namespaceId` | — |
| `std::string name` | — |
| `std::optional<std::string> version` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L85)

## OstfVisitOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitoverview)

**使う場面**　同じ小節を2回通るときに、今回の通過を識別したい。

**得られるもの**　VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfVisitOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string id` | — |
| `std::vector<OstfVisitSegmentOverview> segments` | — |
| `std::vector<OstfVisitPartOverview> parts` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L213)

## OstfVisitPartOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitpartoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitpartoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitpartoverview)

**使う場面**　繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。

**得られるもの**　そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfVisitPartOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string trackId` | — |
| `std::string realization` | — |
| `std::optional<std::string> role` | — |
| `std::optional<std::vector<std::string>> replacesDirectionIds` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L206)

## OstfVisitSegmentOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview)

**使う場面**　ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。

**得られるもの**　区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfVisitSegmentOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::uint64_t sourceStartTick` | — |
| `std::uint64_t performanceStartTick` | — |
| `std::uint64_t durationTicks` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L200)

## OstfVocalFreedomOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview)

**使う場面**　歌い回しを変えるとき、どの声部で歌詞や旋律を変えてよいか判断したい。

**得られるもの**　声部IDと歌詞・旋律に関する方針、候補フレーズ集合など、保存された許容条件を読める。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~cpp
struct OstfVocalFreedomOverview final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string voiceId` | — |
| `std::string textPolicy` | — |
| `std::string melodyPolicy` | — |
| `std::string adherence` | — |
| `std::optional<std::string> vocalizationKind` | — |
| `std::vector<std::vector<std::string>> candidatePhraseSets` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L76)

## preflightOstfpExternalAssets

[EN](../../../../en/sdk/reference/cpp/archive.md#preflightostfpexternalassets) · [ES](../../../../es/sdk/reference/cpp/archive.md#preflightostfpexternalassets) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#preflightostfpexternalassets)

**使う場面**　外部素材をプロジェクトで再生する前に照合したい。

**得られるもの**　ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

確認済みのローカルManifestと外部素材を照合します。呼び出し元が承認した不変のバイト列を渡します。診断がある外部素材は利用を保留します。アーカイブ、Manifest、引数の不備はByteErrorで返します。URIの取得と文書の束縛解決は別の操作です。

~~~cpp
OstfpExternalAssetAssessment preflightOstfpExternalAssets(const OstfpStoredZipInspection& archive, const std::vector<OstfpSuppliedExternalAsset>& supplied, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes, std::uint64_t maxSuppliedBytes)
~~~

**戻り値** `OstfpExternalAssetAssessment`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L309) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L39)

## prepareOstfpReadOnlyScore

[EN](../../../../en/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore) · [ES](../../../../es/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore)

**使う場面**　内包譜面を読み取り専用の表示器に渡したい。

**得られるもの**　メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

パッケージメンバーおよびスコアヘッダーを確認して、正確なスコアバイトをホストビューに送信する前に。

~~~cpp
OstfpReadOnlyScore prepareOstfpReadOnlyScore(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値** `OstfpReadOnlyScore`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L282) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L88)

## readOstfpBoundResource

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpboundresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpboundresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpboundresource)

**使う場面**　文書中のローカル資源IDから実際の素材バイトを渡したい。

**得られるもの**　文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

明確なマニフェストの結びつきを解決する。通話者は、その文書パッサーから資源アイデンティティを提供します。

~~~cpp
ByteSequence readOstfpBoundResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L318) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L307)

## readOstfpDeclaredResource

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpdeclaredresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpdeclaredresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpdeclaredresource)

**使う場面**　文書中のローカル資源IDから実際の素材バイトを渡したい。

**得られるもの**　文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ポイント、生産セッション、またはポータブル DSP で結びついたソース宣言を確認します。

~~~cpp
ByteSequence readOstfpDeclaredResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L323) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L345)

## readOstfpEmbeddedAsset

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpembeddedasset) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpembeddedasset) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpembeddedasset)

**使う場面**　Manifestにある素材IDを使って、収録済みの音声などを取り出したい。

**得られるもの**　ローカルメンバーの宣言を確認したうえで、指定した素材のバイト列を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

マニフェストIDで組み込まれた資産を読み、すべての地元のメンバーの主張を確認した後。

~~~cpp
ByteSequence readOstfpEmbeddedAsset(const OstfpStoredZipInspection& archive, std::string_view assetId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L314) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L35)

## ReadOstfpRange

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfprange) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfprange) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfprange)

**使う場面**　ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。

**得られるもの**　受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

正確なバイト範囲を目的地にコピーし、短い読み方または I/O エラーで誤りを返します。

~~~cpp
using ReadOstfpRange = std::function<bool(std::uint64_t offset, std::uint8_t* destination, std::size_t size)>
~~~

**この型を使う操作** [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L26)

## readOstfpReadOnly

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpreadonly) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpreadonly) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpreadonly)

**使う場面**　ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。

**得られるもの**　受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ホストストストリームから制限されたスナップショットを読み、ストリームの所有権を譲渡せずに。

~~~cpp
OstfpReadOnlyInspection readOstfpReadOnly(std::uint64_t byteLength, const ReadOstfpRange& read, const OstfpReadOnlyLimits& limits)
~~~

**戻り値** `OstfpReadOnlyInspection`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L29) · [実際の呼び出し](../../../../../../sdk/cpp/tests/cmake_consumer/smoke.cpp#L48)

## SuppliedCoreResource

[EN](../../../../en/sdk/reference/cpp/archive.md#suppliedcoreresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#suppliedcoreresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#suppliedcoreresource)

**使う場面**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

単体スコアとホストが選んだファイル、それぞれの実バイトから得た識別情報です。

~~~cpp
struct SuppliedCoreResource final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::string resourceId` | — |
| `std::string kind` | — |
| `std::string uri` | — |
| `std::optional<std::string> declaredSha256` | — |
| `ArtifactIdentity scoreIdentity` | — |
| `ArtifactIdentity identity` | — |

**この型を使う操作** [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource)

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L328)

## verifyCandidateCompanionScorePins

[EN](../../../../en/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins) · [ES](../../../../es/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins)

**使う場面**　付属文書が別版の譜面に結び付いたままになっていないか確認したい。

**得られるもの**　対応するProduction、Expression、DSP、Prepared SessionのScore参照を照合できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

候補生産、表現、DSPおよび準備分配セッションスコアピンを確認します。

~~~cpp
void verifyCandidateCompanionScorePins(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値** `void`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L278) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L357)

## verifyOstfpManifestMembers

[EN](../../../../en/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers) · [ES](../../../../es/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers)

**使う場面**　抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。

**得られるもの**　保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ホストデコードされた地元の声明の完全性とバイトアイデンティティを確認します。

~~~cpp
ByteSequence verifyOstfpManifestMembers(const OstfpStoredZipInspection& archive, const DecodeOstfpManifest& decode, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L51) · [実際の呼び出し](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L105)
