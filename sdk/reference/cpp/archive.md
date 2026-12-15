# C++ · preview · Open packages and resolve resources

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/cpp/archive.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/cpp/archive.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/cpp/archive.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/cpp/archive.md)

プロジェクトを開き、宣言・素材・参照をたどる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [classifyOstfpVersions](#classifyostfpversions) | 宣言された譜面とパッケージの版に対応する読取処理を選びたい | 既知の版の組み合わせか、未対応かを判別できる。 |
| [DecodeOstfpManifest](#decodeostfpmanifest) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [decodeOstfpManifestJson](#decodeostfpmanifestjson) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [identifyOstfpDeclaredVersions](#identifyostfpdeclaredversions) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [identifyOstfScoreVersion](#identifyostfscoreversion) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [InflateOstfpMember](#inflateostfpmember) | Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい | メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。 |
| [inflateOstfpWithZlib](#inflateostfpwithzlib) | Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい | メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。 |
| [inspectCandidatePreparedSessionRoute](#inspectcandidatepreparedsessionroute) | セッション準備時に、どの演奏経路を使うか知りたい | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [inspectOstfpPrefix](#inspectostfpprefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspectOstfpReadOnly](#inspectostfpreadonly) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [inspectOstfpStoredZip](#inspectostfpstoredzip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip](#inspectostfpzip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip](#inspectostfpzip-1) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfpZip32](#inspectostfpzip32) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspectOstfScoreOverview](#inspectostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [OstfChordVoicing](#ostfchordvoicing) | 同じコード名でも、実際に指定された音の積み方を鍵盤に表示したい | MIDI音高列と、指定された場合は各音のベロシティを取り出せる。 |
| [OstfClipOverview](#ostfclipoverview) | アレンジ画面にクリップを配置し、中のノートを一覧にしたい | クリップの識別子、開始位置、長さと格納ノートを参照できる。 |
| [OstfDirectionOverview](#ostfdirectionoverview) | 特定のトラックに書かれた演奏指示を時系列で表示したい | 指示の位置・種類と、音域、フレージング、即興など該当する詳細を読める。 |
| [OstfEffectiveKeyScale](#ostfeffectivekeyscale) | 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい | その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。 |
| [ostfEffectiveKeyScale](#ostfeffectivekeyscale-1) | 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい | その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。 |
| [ostfElapsedSampleFrames](#ostfelapsedsampleframes) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [ostfElapsedScoreSeconds](#ostfelapsedscoreseconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [ostfElapsedSourceSampleFrames](#ostfelapsedsourcesampleframes) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [OstfHarmonySpan](#ostfharmonyspan) | コード譜にコード名やスケールを有効な長さで表示したい | [inspectOstfScoreOverview](#inspectostfscoreoverview) で得た譜面概要の `chords` または `scales` の1区間。開始tickと長さで横幅を決め、保存されているラベル・構成音・対象を表示できる。 |
| [OstfHarmonyTarget](#ostfharmonytarget) | 同じ時刻にあるコードやトラックのうち、どれにスケール指定がかかるか知りたい | [OstfHarmonySpan](#ostfharmonyspan) の `targets` に含まれる、対象の種類とIDの組。たとえばtypeがchordなら、同じIDのコード区間にスケールを関連付けて表示する。 |
| [OstfImprovisationOverview](#ostfimprovisationoverview) | アドリブ候補を作る前に、そのパートで使ってよい音を知りたい | [inspectOstfScoreOverview](#inspectostfscoreoverview) が返すトラックの演奏指示から、即興で使う音の出典と厳守・推奨の別を読める。スケールIDや明示された主音・音程は音選びの材料になり、フレーズの生成は呼び出し側が行う。 |
| [OstfKeyChangeOverview](#ostfkeychangeoverview) | 途中の転調をタイムラインに表示したい | 変更位置とそこで有効になる調を追える。 |
| [OstfKeyOverview](#ostfkeyoverview) | 曲の調の情報が確定しているかを確認したい | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [OstfMeterOverview](#ostfmeteroverview) | 拍子変更に合わせて拍や小節のガイドを描きたい | 適用位置と拍子の分子・分母を知ることができる。 |
| [OstfNoteOverview](#ostfnoteoverview) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [OstfpDeclaredVersions](#ostfpdeclaredversions) | 検査に使う読取器を選ぶため、最初に宣言された版を知りたい | Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。 |
| [OstfPerformancePlanOverview](#ostfperformanceplanoverview) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | 照合結果から必須素材の問題と任意素材の欠落を判別したい | 元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。 |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | 外部素材の照合で失敗した箇所を表示したい | 診断コード、対象ID、JSON Pointer、原因を取得できる。 |
| [OstfPhrasingOverview](#ostfphrasingoverview) | メロディー候補を作る前にフレーズのまとまり方を読みたい | 長さ、発音の密度、輪郭やモチーフなど、作者が指定した条件を確認できる。 |
| [OstfPitchRangeDirectionOverview](#ostfpitchrangedirectionoverview) | フレーズを作るときに、そのパートの指定音域に収めたい | 指定された最低音・最高音と制約の種類を取得できる。 |
| [OstfpManifestProjection](#ostfpmanifestprojection) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | ZIP内の1ファイルの所在や大きさを調べたい | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpPreparedSessionRoute](#ostfppreparedsessionroute) | セッション準備時に、どの演奏経路を使うか知りたい | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpReadOnlyInspection](#ostfpreadonlyinspection) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [OstfpReadOnlyLimits](#ostfpreadonlylimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpReadOnlyScore](#ostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [OstfpResourceBinding](#ostfpresourcebinding) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
| [OstfpStoredMember](#ostfpstoredmember) | ZIP内の1ファイルの所在や大きさを調べたい | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpSuppliedExternalAsset](#ostfpsuppliedexternalasset) | ホストが選んだ外部素材を照合に渡したい | Manifestの素材IDと、取得済みの変更されないバイト列を組み合わせる。 |
| [ostfpUnicode15PathKey](#ostfpunicode15pathkey) | Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい | 許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。 |
| [OstfpUnicodePathKey](#ostfpunicodepathkey) | Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい | 許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。 |
| [OstfpVersionFamily](#ostfpversionfamily) | 宣言された譜面とパッケージの版に対応する読取処理を選びたい | 既知の版の組み合わせか、未対応かを判別できる。 |
| [OstfSampleFrameFraction](#ostfsampleframefraction) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [OstfScoreOverview](#ostfscoreoverview) | C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい | 曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。 |
| [OstfSectionOverview](#ostfsectionoverview) | イントロやサビなどの区間をタイムラインに表示したい | セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。 |
| [OstfSongScaleOverview](#ostfsongscaleoverview) | 曲全体に指定されたスケールを確認したい | ID、主音と音程列、指定されていれば表示名を読める。 |
| [OstfSpecialTrackOverview](#ostfspecialtrackoverview) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [OstfSpelledPitchClass](#ostfspelledpitchclass) | 鍵盤上で同じ音高になる異名同音を、コード譜で正しく書き分けたい | 音名と変化量を保持するので、たとえばC♯とD♭の表記を区別できる。 |
| [OstfTempoOverview](#ostftempooverview) | テンポトラックに速度の切替点を置きたい | 変更が始まるtickと、その位置からのBPMを読める。 |
| [OstfTimelineOverview](#ostftimelineoverview) | 曲の時間軸を画面に組み立てたい | テンポと拍子の変化、セクション、調の変更を同じScoreのtickで配置できる。 |
| [OstfTrackOverview](#ostftrackoverview) | トラック一覧から特定パートのクリップをたどりたい | トラックのID・名前と所属クリップをまとめて参照できる。 |
| [OstfVendorDirectionOverview](#ostfvendordirectionoverview) | 製作者独自の演奏指示を、その形式を知る拡張に渡したい | 名前空間・名前・任意の版で指示を識別できる。 |
| [OstfVisitOverview](#ostfvisitoverview) | 同じ小節を2回通るときに、今回の通過を識別したい | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [OstfVisitPartOverview](#ostfvisitpartoverview) | 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい | そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。 |
| [OstfVisitSegmentOverview](#ostfvisitsegmentoverview) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfVocalFreedomOverview](#ostfvocalfreedomoverview) | 歌い回しを変えるとき、どの声部で歌詞や旋律を変えてよいか判断したい | 声部IDと歌詞・旋律に関する方針、候補フレーズ集合など、保存された許容条件を読める。 |
| [preflightOstfpExternalAssets](#preflightostfpexternalassets) | 外部素材をプロジェクトで再生する前に照合したい | ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。 |
| [prepareOstfpReadOnlyScore](#prepareostfpreadonlyscore) | 内包譜面を読み取り専用の表示器に渡したい | メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。 |
| [readOstfpBoundResource](#readostfpboundresource) | 文書中のローカル資源IDから実際の素材バイトを渡したい | 文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。 |
| [readOstfpDeclaredResource](#readostfpdeclaredresource) | 文書中のローカル資源IDから実際の素材バイトを渡したい | 文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。 |
| [readOstfpEmbeddedAsset](#readostfpembeddedasset) | Manifestにある素材IDを使って、収録済みの音声などを取り出したい | ローカルメンバーの宣言を確認したうえで、指定した素材のバイト列を取得できる。 |
| [ReadOstfpRange](#readostfprange) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [readOstfpReadOnly](#readostfpreadonly) | ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい | 受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。 |
| [SuppliedCoreResource](#suppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [verifyCandidateCompanionScorePins](#verifycandidatecompanionscorepins) | 付属文書が別版の譜面に結び付いたままになっていないか確認したい | 対応するProduction、Expression、DSP、Prepared SessionのScore参照を照合できる。 |
| [verifyOstfpManifestMembers](#verifyostfpmanifestmembers) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |

## classifyOstfpVersions

**使う場面 / When to use**　宣言された譜面とパッケージの版に対応する読取処理を選びたい。

**得られるもの / Outcome**　既知の版の組み合わせか、未対応かを判別できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Match an exact version pair supported by the SDK member verifier.

~~~cpp
OstfpVersionFamily classifyOstfpVersions(std::string_view packageVersion, std::string_view scoreVersion) noexcept
~~~

**戻り値 / Returns** `OstfpVersionFamily`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L14) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L299)

## DecodeOstfpManifest

**使う場面 / When to use**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの / Outcome**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Decode the supplied Manifest snapshot using the host's strict JSON parser.

~~~cpp
using DecodeOstfpManifest = std::function<OstfpManifestProjection(const ByteSequence&)>
~~~

**この型を使う操作 / Used by** [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L48)

## decodeOstfpManifestJson

**使う場面 / When to use**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの / Outcome**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Decode local Manifest declarations using the optional jsoncons backend.

~~~cpp
OstfpManifestProjection decodeOstfpManifestJson(const ByteSequence& manifest)
~~~

**戻り値 / Returns** `OstfpManifestProjection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L286) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L86)

## identifyOstfpDeclaredVersions

**使う場面 / When to use**　検査に使う読取器を選ぶため、最初に宣言された版を知りたい。

**得られるもの / Outcome**　Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect the declared versions for host routing. Document and member validation is a separate step.

~~~cpp
OstfpDeclaredVersions identifyOstfpDeclaredVersions(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes)
~~~

**戻り値 / Returns** `OstfpDeclaredVersions`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L14) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L242)

## identifyOstfScoreVersion

**使う場面 / When to use**　検査に使う読取器を選ぶため、最初に宣言された版を知りたい。

**得られるもの / Outcome**　Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read the declared version of bounded standalone or embedded Score bytes.

~~~cpp
std::string identifyOstfScoreVersion(const ByteSequence& score)
~~~

**戻り値 / Returns** `std::string`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L23) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L241)

## InflateOstfpMember

**使う場面 / When to use**　Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。

**得られるもの / Outcome**　メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inflate one raw stream. Return true only after consuming all input and filling exactly outputSize bytes.

~~~cpp
using InflateOstfpMember = std::function<bool(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)>
~~~

**この型を使う操作 / Used by** [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1) · [inspectOstfpZip32](archive.md#inspectostfpzip32)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L33)

## inflateOstfpWithZlib

**使う場面 / When to use**　Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。

**得られるもの / Outcome**　メンバーの圧縮データを所定サイズのバッファーに展開する処理を読取器に渡せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Optional zlib backend for inspectOstfpZip32.

~~~cpp
bool inflateOstfpWithZlib(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)
~~~

**戻り値 / Returns** `bool`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_deflate_zlib.hpp#L10) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L234)

## inspectCandidatePreparedSessionRoute

**使う場面 / When to use**　セッション準備時に、どの演奏経路を使うか知りたい。

**得られるもの / Outcome**　保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Verify candidate companion pins and return the selected session route, if present.

~~~cpp
std::optional<OstfpPreparedSessionRoute> inspectCandidatePreparedSessionRoute( const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `std::optional<OstfpPreparedSessionRoute>`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L274) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L359)

## inspectOstfpPrefix

**使う場面 / When to use**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの / Outcome**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Recognize the two leading local records without extracting any members.

~~~cpp
inline OstfpPrefixInspection inspectOstfpPrefix(const ByteSequence::Bytes& source, std::uint64_t maxByteLength)
~~~

**戻り値 / Returns** `OstfpPrefixInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_prefix.cpp#L10)

## inspectOstfpReadOnly

**使う場面 / When to use**　ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。

**得られるもの / Outcome**　受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect a bounded OSTFP with the built-in ZIP, Unicode and JSON adapters. An empty overview delegates the declared version pair to the host's reader.

~~~cpp
OstfpReadOnlyInspection inspectOstfpReadOnly(const ByteSequence::Bytes& bytes, const OstfpReadOnlyLimits& limits)
~~~

**戻り値 / Returns** `OstfpReadOnlyInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L23) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L98)

## inspectOstfpStoredZip

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate a stored ZIP32 archive with ordinary ASCII member paths.

~~~cpp
OstfpStoredZipInspection inspectOstfpStoredZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes)
~~~

**戻り値 / Returns** `OstfpStoredZipInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L29) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_members_win.cpp#L26)

## inspectOstfpZip

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate single-disk ZIP32 or ZIP64 within the supplied in-memory limits.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate = {})
~~~

**戻り値 / Returns** `OstfpStoredZipInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L46) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Read with host-provided Unicode 15 path validation and collision keys.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate, const OstfpUnicodePathKey& unicodePathKey)
~~~

**戻り値 / Returns** `OstfpStoredZipInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L51) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip32

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate stored or Deflate ZIP32 members while retaining the exact original archive.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip32(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate)
~~~

**戻り値 / Returns** `OstfpStoredZipInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L41) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L84)

## inspectOstfScoreOverview

**使う場面 / When to use**　C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。

**得られるもの / Outcome**　曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate the fields needed for a read-only Score overview.

~~~cpp
OstfScoreOverview inspectOstfScoreOverview(const ByteSequence& score)
~~~

**戻り値 / Returns** `OstfScoreOverview`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L241) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L90)

## inspectSuppliedCoreResource

**使う場面 / When to use**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの / Outcome**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ長さの2つのWAVを照合する](../../../docs/images/workshop/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

Match host-supplied bytes to one standalone Core resource without opening its URI.

~~~cpp
SuppliedCoreResource inspectSuppliedCoreResource(const ByteSequence& score, std::string_view resourceId, const ByteSequence& supplied)
~~~

**戻り値 / Returns** `SuppliedCoreResource`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L338) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [実際の呼び出し / Example](../../../examples/sdk/check_recording.cpp#L14)

## OstfChordVoicing

**使う場面 / When to use**　同じコード名でも、実際に指定された音の積み方を鍵盤に表示したい。

**得られるもの / Outcome**　MIDI音高列と、指定された場合は各音のベロシティを取り出せる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfChordVoicing final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::vector<std::uint8_t> pitches` | — |
| `std::optional<std::vector<std::optional<std::uint8_t>>> velocities` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L175)

## OstfClipOverview

**使う場面 / When to use**　アレンジ画面にクリップを配置し、中のノートを一覧にしたい。

**得られるもの / Outcome**　クリップの識別子、開始位置、長さと格納ノートを参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfClipOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `std::optional<std::string> name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `bool enabled` | — |
| `std::size_t noteCount` | — |
| `std::vector<OstfNoteOverview> notes` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L36)

## OstfDirectionOverview

**使う場面 / When to use**　特定のトラックに書かれた演奏指示を時系列で表示したい。

**得られるもの / Outcome**　指示の位置・種類と、音域、フレージング、即興など該当する詳細を読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfDirectionOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L91)

## OstfEffectiveKeyScale

**使う場面 / When to use**　転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。

**得られるもの / Outcome**　その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfEffectiveKeyScale final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |

**この型を使う操作 / Used by** [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L243)

## ostfEffectiveKeyScale

**使う場面 / When to use**　転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。

**得られるもの / Outcome**　その位置で一意に解決できた調の主音と音程列を使える。調が不明または解釈対象外なら関数は空を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve a canonical effective Key scale at a Score tick. An ambiguous, absent or unsupported key returns nullopt.

~~~cpp
std::optional<OstfEffectiveKeyScale> ostfEffectiveKeyScale(const OstfScoreOverview& score, std::uint64_t tick)
~~~

**戻り値 / Returns** `std::optional<OstfEffectiveKeyScale>`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L249) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L112)

## ostfElapsedSampleFrames

**使う場面 / When to use**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの / Outcome**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Return the exact frame fraction for the BPM values already stored as double in the overview.

~~~cpp
OstfSampleFrameFraction ostfElapsedSampleFrames(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**戻り値 / Returns** `OstfSampleFrameFraction`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L261) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L22)

## ostfElapsedScoreSeconds

**使う場面 / When to use**　選択した小節が再生時間にして何秒か、タイムラインに表示したい。

**得られるもの / Outcome**　譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ480 tickの2区間をテンポ変更前後の秒数と比較](../music/tempo.svg)

120 BPMの1拍は0.5秒、60 BPMの1拍は1秒。選択範囲全体の再生時間は1.5秒です。 Two equal-length score beats take 0.5 and 1 second respectively.

Integrate authored tempos over a half-open Score tick range for host display, in seconds. Throws if no tempo is effective at the start or the map cannot describe the interval.

~~~cpp
double ostfElapsedScoreSeconds(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick)
~~~

**戻り値 / Returns** `double`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L253) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L154)

## ostfElapsedSourceSampleFrames

**使う場面 / When to use**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの / Outcome**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![Two beats in frames at 44.1 kHz](../../../docs/images/workflows/selection-time.svg)

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

Measure a half-open source tick selection from the original Core decimal tempos at the given sample rate.

~~~cpp
OstfSampleFrameFraction ostfElapsedSourceSampleFrames(const ByteSequence& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**戻り値 / Returns** `OstfSampleFrameFraction`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L265) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [実際の呼び出し / Example](../../../examples/sdk/selection_frames.cpp#L15)

## OstfHarmonySpan

**使う場面 / When to use**　コード譜にコード名やスケールを有効な長さで表示したい。

**得られるもの / Outcome**　[inspectOstfScoreOverview](#inspectostfscoreoverview) で得た譜面概要の `chords` または `scales` の1区間。開始tickと長さで横幅を決め、保存されているラベル・構成音・対象を表示できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![4小節のコード進行を譜面上のtickに配置したコード譜](../music/chord-chart.svg)

Liteの4小節をCoreに展開した例です。Am・F・C・Gが各3840 tick続きます。区間の開始と長さを使ってコード名を表示できます。 Each chord in this Lite song occupies one bar of the expanded score.

~~~cpp
struct OstfHarmonySpan final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L180)

## OstfHarmonyTarget

**使う場面 / When to use**　同じ時刻にあるコードやトラックのうち、どれにスケール指定がかかるか知りたい。

**得られるもの / Outcome**　[OstfHarmonySpan](#ostfharmonyspan) の `targets` に含まれる、対象の種類とIDの組。たとえばtypeがchordなら、同じIDのコード区間にスケールを関連付けて表示する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfHarmonyTarget final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string type` | — |
| `std::string id` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L170)

## OstfImprovisationOverview

**使う場面 / When to use**　アドリブ候補を作る前に、そのパートで使ってよい音を知りたい。

**得られるもの / Outcome**　[inspectOstfScoreOverview](#inspectostfscoreoverview) が返すトラックの演奏指示から、即興で使う音の出典と厳守・推奨の別を読める。スケールIDや明示された主音・音程は音選びの材料になり、フレーズの生成は呼び出し側が行う。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfImprovisationOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string adherence` | — |
| `std::string sourceType` | — |
| `std::vector<std::string> scaleIds` | — |
| `std::optional<OstfSpelledPitchClass> explicitTonic` | — |
| `std::vector<std::uint8_t> explicitIntervals` | — |
| `std::optional<std::string> explicitLabel` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L57)

## OstfKeyChangeOverview

**使う場面 / When to use**　途中の転調をタイムラインに表示したい。

**得られるもの / Outcome**　変更位置とそこで有効になる調を追える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfKeyChangeOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `std::uint64_t atTick` | — |
| `OstfKeyOverview key` | — |
| `std::optional<std::string> label` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L142)

## OstfKeyOverview

**使う場面 / When to use**　曲の調の情報が確定しているかを確認したい。

**得られるもの / Outcome**　明示された状態を区別して、与えられている主音やモードを使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfKeyOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string state` | — |
| `std::optional<OstfSpelledPitchClass> tonic` | — |
| `std::optional<std::string> mode` | — |
| `std::optional<std::string> label` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L135)

## OstfMeterOverview

**使う場面 / When to use**　拍子変更に合わせて拍や小節のガイドを描きたい。

**得られるもの / Outcome**　適用位置と拍子の分子・分母を知ることができる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfMeterOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::uint64_t atTick` | — |
| `std::uint8_t numerator` | — |
| `std::uint8_t denominator` | — |
| `std::vector<std::uint8_t> beatGroups` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L118)

## OstfNoteOverview

**使う場面 / When to use**　ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。

**得られるもの / Outcome**　ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfNoteOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `std::int64_t relativeStartTick` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::uint8_t> pitch` | — |
| `std::optional<std::string> soundSlotId` | — |
| `std::optional<std::uint8_t> velocity` | — |
| `bool enabled` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L25)

## OstfpDeclaredVersions

**使う場面 / When to use**　検査に使う読取器を選ぶため、最初に宣言された版を知りたい。

**得られるもの / Outcome**　Scoreの版、パッケージの場合はManifestの版も読み取れる。後段の内容検査は別途行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpDeclaredVersions final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string packageVersion` | — |
| `std::string scoreVersion` | — |

**この型を使う操作 / Used by** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L8)

## OstfPerformancePlanOverview

**使う場面 / When to use**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの / Outcome**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfPerformancePlanOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `std::string defaultRealization` | — |
| `std::vector<OstfVisitOverview> visits` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L219)

## OstfpExternalAssetAssessment

**使う場面 / When to use**　照合結果から必須素材の問題と任意素材の欠落を判別したい。

**得られるもの / Outcome**　元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpExternalAssetAssessment final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `ArtifactIdentity originalIdentity` | — |
| `std::vector<OstfpExternalAssetFinding> findings` | — |
| `std::vector<std::string> unresolvedOptionalAssetIds` | — |

**この型を使う操作 / Used by** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L300) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

**使う場面 / When to use**　外部素材の照合で失敗した箇所を表示したい。

**得られるもの / Outcome**　診断コード、対象ID、JSON Pointer、原因を取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpExternalAssetFinding final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string code` | — |
| `std::string targetId` | — |
| `std::string pointer` | — |
| `std::string cause` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L293)

## OstfPhrasingOverview

**使う場面 / When to use**　メロディー候補を作る前にフレーズのまとまり方を読みたい。

**得られるもの / Outcome**　長さ、発音の密度、輪郭やモチーフなど、作者が指定した条件を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfPhrasingOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string adherence` | — |
| `std::optional<std::pair<std::uint64_t, std::uint64_t>> phraseLengthTicks` | — |
| `std::optional<std::pair<double, double>> onsetGroupsPerQuarter` | — |
| `std::optional<std::string> development` | — |
| `std::optional<std::string> contour` | — |
| `std::optional<std::string> energyShape` | — |
| `std::optional<std::string> motifRef` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L66)

## OstfPitchRangeDirectionOverview

**使う場面 / When to use**　フレーズを作るときに、そのパートの指定音域に収めたい。

**得られるもの / Outcome**　指定された最低音・最高音と制約の種類を取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfPitchRangeDirectionOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::uint8_t lowPitch` | — |
| `std::uint8_t highPitch` | — |
| `std::string constraint` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L46)

## OstfpManifestProjection

**使う場面 / When to use**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの / Outcome**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpManifestProjection final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L35)

## OstfpMemberDeclaration

**使う場面 / When to use**　ZIP内の1ファイルの所在や大きさを調べたい。

**得られるもの / Outcome**　対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpMemberDeclaration final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L16)

## OstfpPrefixInspection

**使う場面 / When to use**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの / Outcome**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpPrefixInspection final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `ByteSequence original` | — |
| `static constexpr std::string_view scope = "local-header-prefix"` | — |

**この型を使う操作 / Used by** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L11)

## OstfpPreparedSessionRoute

**使う場面 / When to use**　セッション準備時に、どの演奏経路を使うか知りたい。

**得られるもの / Outcome**　保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~cpp
struct OstfpPreparedSessionRoute final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `OstfPerformancePlanOverview plan` | — |
| `std::size_t anchorIndex` | — |

**この型を使う操作 / Used by** [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L268)

## OstfpReadOnlyInspection

**使う場面 / When to use**　ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。

**得られるもの / Outcome**　受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpReadOnlyInspection final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `OstfpDeclaredVersions versions` | — |
| `std::optional<OstfScoreOverview> overview` | — |

**この型を使う操作 / Used by** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L16)

## OstfpReadOnlyLimits

**使う場面 / When to use**　大きすぎるプロジェクトを開く際のメモリ使用を制限したい。

**得られるもの / Outcome**　アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpReadOnlyLimits final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::uint64_t archiveBytes` | — |
| `std::uint64_t members` | — |
| `std::uint64_t expandedBytes` | — |
| `std::uint64_t manifestBytes` | — |
| `std::uint64_t memberBytes` | — |

**この型を使う操作 / Used by** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L8)

## OstfpReadOnlyScore

**使う場面 / When to use**　内包譜面を読み取り専用の表示器に渡したい。

**得られるもの / Outcome**　メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpReadOnlyScore final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `OstfpVersionFamily family` | — |
| `ByteSequence score` | — |

**この型を使う操作 / Used by** [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L17)

## OstfpResourceBinding

**使う場面 / When to use**　文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。

**得られるもの / Outcome**　所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpResourceBinding final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string documentPath` | — |
| `std::string resourceKind` | — |
| `std::string resourceId` | — |
| `std::string assetId` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L28)

## OstfpStoredMember

**使う場面 / When to use**　ZIP内の1ファイルの所在や大きさを調べたい。

**得られるもの / Outcome**　対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpStoredMember final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string path` | — |
| `std::uint64_t dataOffset` | — |
| `std::uint64_t byteLength` | — |
| `std::optional<ByteSequence> inflated` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L12)

## OstfpStoredZipInspection

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpStoredZipInspection final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `const ByteSequence original` | — |
| `const std::vector<OstfpStoredMember> members` | — |
| `static constexpr std::string_view scope = "stored-zip32"` | — |
| `ByteSequence readMember(std::string_view path, std::uint64_t maxByteLength) const` | パッケージ内のファイルを指定パスで読み出す。 |
| `ByteSequence readVerifiedMember(std::string_view path, const ArtifactIdentity& expected, std::uint64_t maxByteLength) const` | 検査条件に従い、対象のZIPメンバーのデータを読み出す。 |

**この型を使う操作 / Used by** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) · [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) · [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L19)

## OstfpSuppliedExternalAsset

**使う場面 / When to use**　ホストが選んだ外部素材を照合に渡したい。

**得られるもの / Outcome**　Manifestの素材IDと、取得済みの変更されないバイト列を組み合わせる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
struct OstfpSuppliedExternalAsset final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `ByteSequence bytes` | — |

**この型を使う操作 / Used by** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L288)

## ostfpUnicode15PathKey

**使う場面 / When to use**　Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。

**得られるもの / Outcome**　許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Unicode 15 NFC validator and collision key for the OSTFP reader.

~~~cpp
std::string ostfpUnicode15PathKey(std::string_view path)
~~~

**戻り値 / Returns** `std::string`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_unicode15.hpp#L10) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L222)

## OstfpUnicodePathKey

**使う場面 / When to use**　Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。

**得られるもの / Outcome**　許容されるパス表記を検査し、比較用のキーを作れる。読出しには元のパスを使う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate Unicode 15 repertoire and NFC, then return the Unicode 15 full case-folded collision key. Reject invalid names with ByteError. The original UTF-8 bytes remain the member's lookup name.

~~~cpp
using OstfpUnicodePathKey = std::function<std::string(std::string_view)>
~~~

**この型を使う操作 / Used by** [inspectOstfpZip](archive.md#inspectostfpzip-1)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L38)

## OstfpVersionFamily

**使う場面 / When to use**　宣言された譜面とパッケージの版に対応する読取処理を選びたい。

**得られるもの / Outcome**　既知の版の組み合わせか、未対応かを判別できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~cpp
enum class OstfpVersionFamily
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `baseline54` | — |
| `candidate60` | — |
| `unsupported` | — |

**この型を使う操作 / Used by** [classifyOstfpVersions](archive.md#classifyostfpversions)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L11)

## OstfSampleFrameFraction

**使う場面 / When to use**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの / Outcome**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfSampleFrameFraction final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::uint64_t numerator` | — |
| `std::uint64_t denominator` | — |

**この型を使う操作 / Used by** [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L255)

## OstfScoreOverview

**使う場面 / When to use**　C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。

**得られるもの / Outcome**　曲名、PPQ、トラック、ノート、テンポに加え、保存されたコード・スケール・演奏計画を読み取り専用で参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfScoreOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) · [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) · [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L225)

## OstfSectionOverview

**使う場面 / When to use**　イントロやサビなどの区間をタイムラインに表示したい。

**得られるもの / Outcome**　セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfSectionOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::string> role` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L125)

## OstfSongScaleOverview

**使う場面 / When to use**　曲全体に指定されたスケールを確認したい。

**得られるもの / Outcome**　ID、主音と音程列、指定されていれば表示名を読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfSongScaleOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |
| `std::optional<std::string> label` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L193)

## OstfSpecialTrackOverview

**使う場面 / When to use**　歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。

**得られるもの / Outcome**　専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfSpecialTrackOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::string kind` | — |
| `std::optional<std::string> documentId` | — |
| `std::optional<std::string> voiceId` | — |
| `std::optional<std::string> trackId` | — |
| `std::vector<std::string> voiceIds` | — |
| `std::vector<std::string> memberTrackIds` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L159)

## OstfSpelledPitchClass

**使う場面 / When to use**　鍵盤上で同じ音高になる異名同音を、コード譜で正しく書き分けたい。

**得られるもの / Outcome**　音名と変化量を保持するので、たとえばC♯とD♭の表記を区別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfSpelledPitchClass final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `char step` | — |
| `std::int8_t alter` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L52)

## OstfTempoOverview

**使う場面 / When to use**　テンポトラックに速度の切替点を置きたい。

**得られるもの / Outcome**　変更が始まるtickと、その位置からのBPMを読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfTempoOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::uint64_t atTick` | — |
| `double bpm` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L113)

## OstfTimelineOverview

**使う場面 / When to use**　曲の時間軸を画面に組み立てたい。

**得られるもの / Outcome**　テンポと拍子の変化、セクション、調の変更を同じScoreのtickで配置できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfTimelineOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::vector<OstfTempoOverview> tempos` | — |
| `std::vector<OstfMeterOverview> meters` | — |
| `std::optional<std::uint64_t> durationTicks` | — |
| `std::optional<std::uint64_t> barOriginTick` | — |
| `std::vector<OstfSectionOverview> sections` | — |
| `std::optional<OstfKeyOverview> initialKey` | — |
| `std::vector<OstfKeyChangeOverview> keyChanges` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L149)

## OstfTrackOverview

**使う場面 / When to use**　トラック一覧から特定パートのクリップをたどりたい。

**得られるもの / Outcome**　トラックのID・名前と所属クリップをまとめて参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfTrackOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::size_t clipCount` | — |
| `std::vector<OstfClipOverview> clips` | — |
| `std::vector<OstfDirectionOverview> directions` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L105)

## OstfVendorDirectionOverview

**使う場面 / When to use**　製作者独自の演奏指示を、その形式を知る拡張に渡したい。

**得られるもの / Outcome**　名前空間・名前・任意の版で指示を識別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfVendorDirectionOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string namespaceId` | — |
| `std::string name` | — |
| `std::optional<std::string> version` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L85)

## OstfVisitOverview

**使う場面 / When to use**　同じ小節を2回通るときに、今回の通過を識別したい。

**得られるもの / Outcome**　VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfVisitOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string id` | — |
| `std::vector<OstfVisitSegmentOverview> segments` | — |
| `std::vector<OstfVisitPartOverview> parts` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L213)

## OstfVisitPartOverview

**使う場面 / When to use**　繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。

**得られるもの / Outcome**　そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfVisitPartOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string trackId` | — |
| `std::string realization` | — |
| `std::optional<std::string> role` | — |
| `std::optional<std::vector<std::string>> replacesDirectionIds` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L206)

## OstfVisitSegmentOverview

**使う場面 / When to use**　ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。

**得られるもの / Outcome**　区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfVisitSegmentOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::uint64_t sourceStartTick` | — |
| `std::uint64_t performanceStartTick` | — |
| `std::uint64_t durationTicks` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L200)

## OstfVocalFreedomOverview

**使う場面 / When to use**　歌い回しを変えるとき、どの声部で歌詞や旋律を変えてよいか判断したい。

**得られるもの / Outcome**　声部IDと歌詞・旋律に関する方針、候補フレーズ集合など、保存された許容条件を読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~cpp
struct OstfVocalFreedomOverview final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string voiceId` | — |
| `std::string textPolicy` | — |
| `std::string melodyPolicy` | — |
| `std::string adherence` | — |
| `std::optional<std::string> vocalizationKind` | — |
| `std::vector<std::vector<std::string>> candidatePhraseSets` | — |

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L76)

## preflightOstfpExternalAssets

**使う場面 / When to use**　外部素材をプロジェクトで再生する前に照合したい。

**得られるもの / Outcome**　ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Check external asset readiness against a verified local Manifest without opening its URIs. The caller authorizes and supplies immutable bytes. Findings block use of the external assets. Archive, Manifest and argument failures use ByteError. This check does not resolve document bindings.

~~~cpp
OstfpExternalAssetAssessment preflightOstfpExternalAssets(const OstfpStoredZipInspection& archive, const std::vector<OstfpSuppliedExternalAsset>& supplied, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes, std::uint64_t maxSuppliedBytes)
~~~

**戻り値 / Returns** `OstfpExternalAssetAssessment`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L309) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L39)

## prepareOstfpReadOnlyScore

**使う場面 / When to use**　内包譜面を読み取り専用の表示器に渡したい。

**得られるもの / Outcome**　メンバーとScoreヘッダーの照合を経て、元のScoreバイトと版の系列を取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify the package members and Score header before handing exact Score bytes to a read-only host view.

~~~cpp
OstfpReadOnlyScore prepareOstfpReadOnlyScore(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `OstfpReadOnlyScore`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L282) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L88)

## readOstfpBoundResource

**使う場面 / When to use**　文書中のローカル資源IDから実際の素材バイトを渡したい。

**得られるもの / Outcome**　文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Resolve an explicit Manifest binding. The caller supplies the resource identity from its document parser.

~~~cpp
ByteSequence readOstfpBoundResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L318) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L307)

## readOstfpDeclaredResource

**使う場面 / When to use**　文書中のローカル資源IDから実際の素材バイトを渡したい。

**得られるもの / Outcome**　文書パス・資源種別・IDから束縛先をたどる。Declared版では対応する元文書の資源宣言も検査する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Verify the bound source declaration in Score, Production Session or Portable DSP.

~~~cpp
ByteSequence readOstfpDeclaredResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L323) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L345)

## readOstfpEmbeddedAsset

**使う場面 / When to use**　Manifestにある素材IDを使って、収録済みの音声などを取り出したい。

**得られるもの / Outcome**　ローカルメンバーの宣言を確認したうえで、指定した素材のバイト列を取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Read an embedded asset by its Manifest ID after verifying all local member claims.

~~~cpp
ByteSequence readOstfpEmbeddedAsset(const OstfpStoredZipInspection& archive, std::string_view assetId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L314) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L35)

## ReadOstfpRange

**使う場面 / When to use**　ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。

**得られるもの / Outcome**　受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Copy an exact byte range into destination, returning false on a short read or an I/O error.

~~~cpp
using ReadOstfpRange = std::function<bool(std::uint64_t offset, std::uint8_t* destination, std::size_t size)>
~~~

**この型を使う操作 / Used by** [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L26)

## readOstfpReadOnly

**使う場面 / When to use**　ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。

**得られるもの / Outcome**　受け取った範囲をスナップショットとして読める。ホスト側のストリームには範囲読取のコールバックを使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Read a bounded snapshot from a host stream, without transferring ownership of the stream.

~~~cpp
OstfpReadOnlyInspection readOstfpReadOnly(std::uint64_t byteLength, const ReadOstfpRange& read, const OstfpReadOnlyLimits& limits)
~~~

**戻り値 / Returns** `OstfpReadOnlyInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L29) · [実際の呼び出し / Example](../../../sdk/cpp/tests/cmake_consumer/smoke.cpp#L48)

## SuppliedCoreResource

**使う場面 / When to use**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの / Outcome**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Measured identities for the standalone score and the file selected by its host.

~~~cpp
struct SuppliedCoreResource final
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `std::string resourceId` | — |
| `std::string kind` | — |
| `std::string uri` | — |
| `std::optional<std::string> declaredSha256` | — |
| `ArtifactIdentity scoreIdentity` | — |
| `ArtifactIdentity identity` | — |

**この型を使う操作 / Used by** [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L328)

## verifyCandidateCompanionScorePins

**使う場面 / When to use**　付属文書が別版の譜面に結び付いたままになっていないか確認したい。

**得られるもの / Outcome**　対応するProduction、Expression、DSP、Prepared SessionのScore参照を照合できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify candidate Production, Expression, DSP and Prepared Distributed Session Score pins.

~~~cpp
void verifyCandidateCompanionScorePins(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `void`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L278) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L357)

## verifyOstfpManifestMembers

**使う場面 / When to use**　抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。

**得られるもの / Outcome**　保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Check completeness and byte identity of the host-decoded local declarations.

~~~cpp
ByteSequence verifyOstfpManifestMembers(const OstfpStoredZipInspection& archive, const DecodeOstfpManifest& decode, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L51) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L105)
