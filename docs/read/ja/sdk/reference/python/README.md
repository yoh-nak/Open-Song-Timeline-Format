# Python API

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/README.md)



[SDK言語一覧](../../../../../../sdk/reference/README.ja.md)

関数・型・定数から宣言と使用例に進めます。

[OSTFの全体図](../../../../../OVERVIEW.ja.md) · [仕様分野から探す](#by-area) · [A–Z](#公開名一覧--az)

<a id="トラックを選んで読む--select-a-track"></a>
## トラックを選んで読む

~~~python
from pathlib import Path
from ostf_sdk import read_core_note_window

score = Path("examples/sdk/core-note-window/selection.ostf").read_bytes()
notes = read_core_note_window(score, 360, 600, 65536, 2000, track_id="rhythm")
print([(n.id, n.sound_slot_id) for n in notes])  # [('pickup', None), ('hit', 'brush')]
~~~

音高付きノートは `pitch`、打楽器のスロットは `sound_slot_id` を読みます。[区間検索](score.md#read_core_note_window) · [入力譜面](../../../../../../examples/sdk/core-note-window/selection.ostf)

<a id="目的から探す--by-task"></a>
## 目的から探す

| API | 使う場面 | 得られるもの |
|---|---|---|
| [read_core_phoneme_window](score.md#read_core_phoneme_window) | 歌唱エディターでノートに先行する子音の位置を表示したい。 | 音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。 |
| [read_core_lyric_window](score.md#read_core_lyric_window) | 歌唱エディターで選択したトラックの歌詞をノートに重ねたい | 区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。 |
| [read_core_note_window](score.md#read_core_note_window) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [read_core_visit_note_window](score.md#read_core_visit_note_window) | 同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい | 演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。 |
| [read_lite_note_window](migrate.md#read_lite_note_window) | Liteファイルで、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [write_draft_core_note_splits](tools.md#write_draft_core_note_splits) | 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | 指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。 |
| [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) | 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | 指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。 |
| [render_portable_dsp_serial](audio.md#render_portable_dsp_serial) | 保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい | サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。 |
| [sample_expression_source_lane](audio.md#sample_expression_source_lane) | あるtickで表情カーブが指している値を読みたい | 対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。 |
| [expand_lite](migrate.md#expand_lite) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [inspect_score_performance_plan_route](sessions.md#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [open_project](archive.md#open_project) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [generate_harmony](generation.md#generate_harmony) | 空いている4小節にオフラインでコード進行を提案したい | 明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。 |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 分野別の全項目

| 分野 | API |
|---|---|
| [ツールを発見し、編集を提案する](tools.md) | 54 |
| [差分を交換してトランザクションを保存する](exchange.md) | 54 |
| [セッションの参加・同期・再開を扱う](sessions.md) | 15 |
| [生成の入力・候補・採用を追う](generation.md) | 129 |
| [演奏表現と信号処理を扱う](audio.md) | 6 |
| [対応能力・根拠・再現性を確かめる](evidence.md) | 22 |
| [Liteファイルを読み、版や形式を変換する](migrate.md) | 106 |
| [プロジェクトを開き、宣言・素材・参照をたどる](archive.md) | 165 |
| [譜面・ノート・時間軸・編集履歴を調べる](score.md) | 79 |
| [原本のバイト・版・診断を扱う](bytes.md) | 6 |


<a id="by-area"></a>
## 仕様分野から探す

APIが扱う文書や相互運用契約で探せます。変換など複数の対象に関わる項目はそれぞれに掲載します。

### Lite

[全体図での位置](../../../../../OVERVIEW.ja.md#lite)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [collapse_to_lite](migrate.md#collapse_to_lite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [ConversionResult](migrate.md#conversionresult) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_core_to_lite](migrate.md#convert_core_to_lite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_lite_to_core](migrate.md#convert_lite_to_core) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) | パッケージの譜面をLiteで渡せるか調べたい。 | ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。 |
| [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) | OSTFPからLiteへの変換で残せない要素を確認したい | 変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。 |
| [expand_lite](migrate.md#expand_lite) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [expand_lite_bytes](migrate.md#expand_lite_bytes) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [LiteCollapseError](migrate.md#litecollapseerror) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseIssue](migrate.md#litecollapseissue) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseReason](migrate.md#litecollapsereason) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteConversionLocations](migrate.md#liteconversionlocations) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteCoreConversion](migrate.md#litecoreconversion) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteExpansion](migrate.md#liteexpansion) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [LiteOmittedSongField](migrate.md#liteomittedsongfield) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [LiteWindowNote](migrate.md#litewindownote) | Liteファイルで、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [project_core_to_lite](migrate.md#project_core_to_lite) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite) | スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい | 曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。 |
| [read_lite_note_window](migrate.md#read_lite_note_window) | Liteファイルで、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |

### Core

[全体図での位置](../../../../../OVERVIEW.ja.md#core)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [add_core_subtitle](score.md#add_core_subtitle) | 副題が未設定の譜面に副題を付けたい。 | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) | 副題が未設定の譜面に副題を付けたい。 | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [BassCandidate](generation.md#basscandidate) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassCoreOutput](generation.md#basscoreoutput) | ベースを反映したCoreと原本を検査したい | 原本、変更後のCore、検査結果、照合済み候補を得る。 |
| [BassGeneratedNote](generation.md#bassgeneratednote) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGenerationContext](generation.md#bassgenerationcontext) | 外部Providerに選べるベース音を渡したい | 元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。 |
| [BassGenerationRequest](generation.md#bassgenerationrequest) | ベースを入れる位置とルート音を指定したい | 既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。 |
| [BassProvider](generation.md#bassprovider) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [BassProviderResult](generation.md#bassproviderresult) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [collapse_to_lite](migrate.md#collapse_to_lite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [ConversionResult](migrate.md#conversionresult) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_core_to_lite](migrate.md#convert_core_to_lite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_lite_to_core](migrate.md#convert_lite_to_core) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) | OSTFPからLiteへの変換で残せない要素を確認したい | 変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。 |
| [CoreInspection](score.md#coreinspection) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい。 | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [CoreInterchangeInspection](score.md#coreinterchangeinspection) | 譜面に記録された外部形式の元資料と対象を確認したい。 | 元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。 |
| [CoreLyricWindow](score.md#corelyricwindow) | 選んだ歌唱区間を歌詞付きで別のエディターに渡したい | 歌詞のないノートも含む音列、対応グループ、ユニットIDから文字列を引く辞書を得られる。 |
| [CoreMeterPoint](score.md#coremeterpoint) | 拍子と拍のグループを表示したい | 元のTick、拍子、保存された拍グループを得られる。 |
| [CoreMigrationSource](score.md#coremigrationsource) | 旧版Scoreを移行する前に何が引っかかるか知りたい。 | 原本、版、素材宣言、移行を妨げる項目を確認できる。 |
| [CoreNotePlacement](score.md#corenoteplacement) | 音高と曲全体での開始・終了位置を指定したい | MIDI音高と整数Source Tickの範囲とノートIDを指定する。 |
| [CoreResourceStructureDiagnostic](score.md#coreresourcestructurediagnostic) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。 | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [CoreResourceStructureInspection](score.md#coreresourcestructureinspection) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。 | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [CoreSongReferenceInspection](score.md#coresongreferenceinspection) | 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。 | 検査対象のSong参照が解決するかを確認できる。 |
| [CoreSourceFramePosition](archive.md#coresourceframeposition) | 音声のイベントが半フレームの前後どちらに置かれたか知りたい | Source Tickと既約分数を保持し、ちょうど半フレームなら偶数側の整数位置を返す。 |
| [CoreSourceTickPosition](archive.md#coresourcetickposition) | 音声イベントがスコアのどのTickの間にあるか確認したい | 音声フレーム番号とSource Tickを分子と分母の文字列で受け取る。 |
| [CoreSpecialTrackReferenceInspection](score.md#corespecialtrackreferenceinspection) | 専用トラックを開く前に、その参照先を確かめたい。 | 専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。 |
| [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [CoreTakeGroupInspection](score.md#coretakegroupinspection) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [CoreTempoMeterMap](score.md#coretempometermap) | テンポ点と拍子点を同じ時間軸で一覧したい | PPQと独立した2つのマップ、小節起点と長さを得られる。 |
| [CoreTempoPoint](score.md#coretempopoint) | 保存したテンポ点のBPMを誤差なく取得したい | 元のTickと四分音符BPMの既約分数を得られる。 |
| [CoreTitleEditPreview](score.md#coretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [CoreVisitNote](score.md#corevisitnote) | 同じ元ノートの複数の演奏をピアノロール上で区別したい | Visit IDと演奏位置で各出現を区別し、noteから元クリップ・元ノートIDと編集前の区間をたどれる。 |
| [CoreVocalReferenceInspection](score.md#corevocalreferenceinspection) | 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。 | 検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。 |
| [CoreWindowAlignment](score.md#corewindowalignment) | ひとつの音節を複数音で歌う場所を表示したい | 区間外の音も含む元のノートID列と歌詞ユニットID列、指定があれば声部IDを得られる。 |
| [CoreWindowMidiEvent](score.md#corewindowmidievent) | 同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい。 | スコア上の位置、クリップからの位置、その種類の生値、記録があればチャンネル・順序・対象ノートIDを読める。 |
| [CoreWindowNote](score.md#corewindownote) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [CoreWindowPhoneme](score.md#corewindowphoneme) | 作者が記録した音素を、別のエディターへ時刻付きで渡したい。 | 記号と表記体系、ユニットID、任意のノートID、時刻、同時刻に指定された順序を読める。 |
| [DraftClipVelocityEdit](tools.md#draftclipvelocityedit) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [DraftCoreBaselineProjection](migrate.md#draftcorebaselineprojection) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [DraftCoreNoteSplitOutput](tools.md#draftcorenotesplitoutput) | ノート分割を保存する前に、元の単体譜面と編集後の譜面を比較したい。 | 分割前の原本、分割後の出力、読み直した検査結果を参照できる。 |
| [DraftCoreVelocityOutput](tools.md#draftcorevelocityoutput) | 強弱を変えた単体譜面を保存する前に変更結果を確認したい。 | 原本と更新後のバイト、および更新後の譜面の検査結果を参照できる。 |
| [DraftScaleContext](tools.md#draftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [DraftTimeMapEvaluation](score.md#drafttimemapevaluation) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [DraftVelocityChange](tools.md#draftvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [encode_draft_scale_context](tools.md#encode_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [expand_lite](migrate.md#expand_lite) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [expand_lite_bytes](migrate.md#expand_lite_bytes) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [export_notation_multi_measure_rests](score.md#export_notation_multi_measure_rests) | 長休符の表示を保てるか確認して書き出したい | 移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。 |
| [generate_bass](generation.md#generate_bass) | 選んだクリップに1小節のベースを提案したい | 指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。 |
| [generate_harmony](generation.md#generate_harmony) | 空いている4小節にオフラインでコード進行を提案したい | 明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。 |
| [generate_melody](generation.md#generate_melody) | 既存の空のクリップに1小節分のメロディーを提案したい | 指定したコードと音域から四分音符4つの候補を受け取る。 |
| [generate_phrase](generation.md#generate_phrase) | 1小節に3パートをまとめて提案したい | 同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。 |
| [generate_rhythm](generation.md#generate_rhythm) | 選んだドラムキットで1小節のビートを作りたい | キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。 |
| [HarmonyCandidate](generation.md#harmonycandidate) | 曲を変える前に提案コードを確認したい | 明示された元スコアと依頼に対応するコード候補を取得する。 |
| [HarmonyCoreOutput](generation.md#harmonycoreoutput) | 変更前と変更後のスコアを確認したい | 元のバイト、和声追加後のバイト、読込結果と候補を取得する。 |
| [HarmonyGeneratedChord](generation.md#harmonygeneratedchord) | 候補のコード名と保存される位置を表示したい | Core形式と同じID、開始位置、長さ、ルートと音程を読む。 |
| [HarmonyGenerationContext](generation.md#harmonygenerationcontext) | Providerが依頼された調と拍子、小節位置、終止形を確認したい。 | 元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。 |
| [HarmonyGenerationRequest](generation.md#harmonygenerationrequest) | 生成する調、開始位置、保護区間と終止形を指定したい | 長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。 |
| [inspect_core](score.md#inspect_core) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい。 | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [inspect_core_migration_source](score.md#inspect_core_migration_source) | 旧版Scoreを移行する前に何が引っかかるか知りたい。 | 原本、版、素材宣言、移行を妨げる項目を確認できる。 |
| [inspect_draft_core_comp_note_links](tools.md#inspect_draft_core_comp_note_links) | Compのどの出力ノートが元テイクのノートに由来するか追いたい。 | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [inspect_native_core_candidate](score.md#inspect_native_core_candidate) | 6.0.0の単体Scoreを版指定で読みたい。 | 6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。 |
| [inspect_native_core_draft](score.md#inspect_native_core_draft) | 初期の実験版Coreを開きたい。 | 草案の識別子に対応する読取経路で、原本と譜面概要を得られる。 |
| [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) | ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい | OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。 |
| [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [inspect_score_performance_plan_route](sessions.md#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [interpret_expression_velocity](audio.md#interpret_expression_velocity) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [LiteConversionLocations](migrate.md#liteconversionlocations) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteCoreConversion](migrate.md#litecoreconversion) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteExpansion](migrate.md#liteexpansion) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [LiteOmittedSongField](migrate.md#liteomittedsongfield) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [materialize_bass_candidate](generation.md#materialize_bass_candidate) | ベースの候補を照合して別のCoreを作りたい | 元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。 |
| [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) | コード候補を元のスコアと照合し、確認用のCoreを作りたい | 対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。 |
| [materialize_melody_candidate](generation.md#materialize_melody_candidate) | メロディーの候補を照合して確認用のCoreを作りたい | 元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。 |
| [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate) | 既存プロジェクトにコード候補を反映した別のOSTFPを作りたい | OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。 |
| [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate) | メロディー候補を既存プロジェクトのクリップに反映したい | 元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) | 3パートのフレーズを一度に既存プロジェクトへ反映したい | 元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materialize_phrase_candidate](generation.md#materialize_phrase_candidate) | 確認した3パートを一度にスコアへ反映したい | すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。 |
| [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate) | ビート候補を照合し指定クリップに反映したい | 元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。 |
| [MelodyCandidate](generation.md#melodycandidate) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyCoreOutput](generation.md#melodycoreoutput) | メロディー適用結果と元Coreを両方参照したい | 入力、変更後のCore、読込結果と検証済み候補を得る。 |
| [MelodyGeneratedNote](generation.md#melodygeneratednote) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyGenerationContext](generation.md#melodygenerationcontext) | Providerに元バイトと使える音高を示したい | 位置と許可された3音、PPQ、元Coreの識別が渡る。 |
| [MelodyGenerationRequest](generation.md#melodygenerationrequest) | メロディーを入れるクリップ、位置、音域を指定したい | トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。 |
| [MelodyProvider](generation.md#melodyprovider) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [MelodyProviderResult](generation.md#melodyproviderresult) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) | 5.4の単体譜面を6.0草案の対応形式へ移したい。 | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [migrate_core_with_supplied_resources](migrate.md#migrate_core_with_supplied_resources) | 旧版のスコアと手元の録音を一緒に移行したい | すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。 |
| [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [MusicXmlInitialTempoPreview](migrate.md#musicxmlinitialtempopreview) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [MusicXmlOstfpRepeatPreview](migrate.md#musicxmlostfprepeatpreview) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [MusicXmlRepeatPreview](migrate.md#musicxmlrepeatpreview) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [MusicXmlTempoError](migrate.md#musicxmltempoerror) | MusicXMLのテンポ取り込みが失敗した理由を特定したい | コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。 |
| [NativeCoreMigration](migrate.md#nativecoremigration) | 5.4の単体譜面を6.0草案の対応形式へ移したい。 | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [open_project](archive.md#open_project) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [OstfpCoreResourceStructureDiagnostic](archive.md#ostfpcoreresourcestructurediagnostic) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [OstfpCoreResourceStructureInspection](archive.md#ostfpcoreresourcestructureinspection) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFixedVisitGate](archive.md#ostfpfixedvisitgate) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFixedVisitMidiEvent](archive.md#ostfpfixedvisitmidievent) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryState](archive.md#ostfpmidientrystate) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpPlanSourceTick](archive.md#ostfpplansourcetick) | 反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい | Visitと区間を特定し、丸めていないSource Tickを得られる。 |
| [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditScope](archive.md#ostfpvelocityeditscope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [package_score](archive.md#package_score) | 手元の単体譜面をプロジェクト形式で渡したい。 | 譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。 |
| [parse_draft_note_splits](tools.md#parse_draft_note_splits) | 長い1音を複数の打点に変える提案を受け取りたい。 | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [parse_draft_scale_additions](tools.md#parse_draft_scale_additions) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい。 | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [PhraseCandidate](generation.md#phrasecandidate) | 反映する前に3つの提案を比べたい | 元のCoreの識別と、パートごとの候補を確認できる。 |
| [PhraseCoreOutput](generation.md#phrasecoreoutput) | 一括反映したCoreと元のデータを確認したい | 保存用のCore、原本、検査結果と照合済みのPhraseを得る。 |
| [PhraseGenerationRequest](generation.md#phrasegenerationrequest) | 同じ小節の3パートの生成対象を設定したい | 異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。 |
| [PhraseProviders](generation.md#phraseproviders) | 1パートだけ生成器を差し替えたい | 必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。 |
| [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [plan_transport_block](score.md#plan_transport_block) | 停止・シーク・ループを含む再生ブロックの読み出し区間を計算したい | 音声デバイスに依存せず、再生区間と次の位置を取得できます。 |
| [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [preview_core_title_edit](score.md#preview_core_title_edit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [project_core_to_lite](migrate.md#project_core_to_lite) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite) | スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい | 曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。 |
| [project_ostfp_to_score](migrate.md#project_ostfp_to_score) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [read_core_lyric_window](score.md#read_core_lyric_window) | 歌唱エディターで選択したトラックの歌詞をノートに重ねたい | 区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。 |
| [read_core_midi_event_window](score.md#read_core_midi_event_window) | コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい。 | 指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。 |
| [read_core_note_window](score.md#read_core_note_window) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [read_core_phoneme_window](score.md#read_core_phoneme_window) | 歌唱エディターでノートに先行する子音の位置を表示したい。 | 音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。 |
| [read_core_source_frame_positions](archive.md#read_core_source_frame_positions) | テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい | 元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。 |
| [read_core_source_tick_positions](archive.md#read_core_source_tick_positions) | WAVの開始位置からノート候補をスコア上の時刻に合わせたい | 音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。 |
| [read_core_tempo_meter_map](score.md#read_core_tempo_meter_map) | DAWのテンポレーンと拍子マーカーを曲の途中まで表示したい | Coreの全テンポ点と拍子点を元のSource Tickで取得できる。 |
| [read_core_visit_note_window](score.md#read_core_visit_note_window) | 同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい | 演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。 |
| [read_draft_scale_context](tools.md#read_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [read_notation_multi_measure_rests](score.md#read_notation_multi_measure_rests) | 楽譜に表示する長休符の範囲を取得したい | 長休符の開始小節と終了小節の次の位置を記譜順に返す。 |
| [remove_core_subtitle](score.md#remove_core_subtitle) | 保存済みの副題を取り除きたい。 | 副題のフィールドを削除した出力を得られる。 |
| [remove_ostfp_score_subtitle](archive.md#remove_ostfp_score_subtitle) | 保存済みの副題を取り除きたい。 | 副題のフィールドを削除した出力を得られる。 |
| [replace_candidate_core_title](score.md#replace_candidate_core_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_candidate_score_title](archive.md#replace_candidate_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_core_subtitle](score.md#replace_core_subtitle) | 保存済みの副題を新しい表記に直したい。 | 対象の副題を置き換えた出力を得られる。 |
| [replace_core_title](score.md#replace_core_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_draft_score_title_and_reissue_evidence](archive.md#replace_draft_score_title_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [replace_minimal_ostfp_score_title](archive.md#replace_minimal_ostfp_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_ostfp_score_subtitle](archive.md#replace_ostfp_score_subtitle) | 保存済みの副題を新しい表記に直したい。 | 対象の副題を置き換えた出力を得られる。 |
| [replace_ostfp_score_title](archive.md#replace_ostfp_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [resolve_draft_core_comp_output_notes](tools.md#resolve_draft_core_comp_output_notes) | Compのどの出力ノートが元テイクのノートに由来するか追いたい。 | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [resolve_draft_core_velocity_comp_spans](tools.md#resolve_draft_core_velocity_comp_spans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolve_draft_velocity_comp_spans](tools.md#resolve_draft_velocity_comp_spans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolve_draft_velocity_owner_notes](tools.md#resolve_draft_velocity_owner_notes) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolve_draft_velocity_owner_spans](tools.md#resolve_draft_velocity_owner_spans) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolve_draft_velocity_scope](tools.md#resolve_draft_velocity_scope) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [resolve_draft_velocity_target_range](tools.md#resolve_draft_velocity_target_range) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [RhythmCandidate](generation.md#rhythmcandidate) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmCoreOutput](generation.md#rhythmcoreoutput) | ドラムの変更前後と照合結果を確認したい | 原本、変更したCore、検査結果、照合済み候補を得る。 |
| [RhythmGeneratedNote](generation.md#rhythmgeneratednote) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGenerationContext](generation.md#rhythmgenerationcontext) | 外部Providerにリズムの範囲と音色を伝えたい | 元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。 |
| [RhythmGenerationRequest](generation.md#rhythmgenerationrequest) | ドラムのクリップ、小節、キットと音色を指定したい | トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。 |
| [RhythmHit](generation.md#rhythmhit) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProvider](generation.md#rhythmprovider) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProviderResult](generation.md#rhythmproviderresult) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [ScoreProjection](migrate.md#scoreprojection) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [set_candidate_core_subtitle](score.md#set_candidate_core_subtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい。 | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [set_candidate_score_subtitle](archive.md#set_candidate_score_subtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい。 | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [set_draft_score_subtitle_and_reissue_evidence](archive.md#set_draft_score_subtitle_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [stage_core_midi_event_values](score.md#stage_core_midi_event_values) | 選んだMIDIイベントの値を画面なしで編集したい |Coreの元データと選択を照合し、変更候補を作成する。|
| [stage_core_note_edits](score.md#stage_core_note_edits) | 選択ノートを同じクリップ内で移動・伸縮・削除したい | 原本の識別子と選択を確認し、保存候補を取得できる。 |
| [stage_core_note_placements](score.md#stage_core_note_placements) | 確認した音高と時刻を空のメロディークリップに保存したい | 対象と原本を照合して重複を拒否しノート配列だけを変更した候補を返す。 |
| [stage_draft_note_splits](tools.md#stage_draft_note_splits) | ノートの分割案にIDを割り当て、確定前に競合を確認したい。 | 元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。 |
| [stage_draft_scale_additions](tools.md#stage_draft_scale_additions) | 既存スケールや別の編集と衝突しないことを確認してから追加したい。 | 改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。 |
| [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) | 確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい | 2つの入力を照合し、省略の許可に従って候補と変換報告を返す。 |
| [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) | 確認済みのMusicXMLの反復をOSTFPに反映したい | 承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。 |
| [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat) | 確認済みのMusicXMLの反復をCoreの再生順に反映したい | 3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。 |
| [stage_notation_beams](score.md#stage_notation_beams) | 拍に合わせて連桁をまとめ、指定した音符の前で分けたい | 声部ごとに連桁と片側の連桁を記録し、演奏を保ったスコア候補を返す。 |
| [stage_notation_courtesy_accidentals](score.md#stage_notation_courtesy_accidentals) | 主音や装飾音に注意喚起の臨時記号を付けたい | 音高を保ち、括弧の種類を指定した注意喚起の臨時記号を記録したスコア候補を返す。 |
| [stage_notation_ending](score.md#stage_notation_ending) | 弱起に合わせて最後の小節を短くし、終止線を引きたい | 演奏ノートを保ち、最後の小節の長さと右側の小節線、クリップと曲の終端を更新したスコア候補を返す。 |
| [stage_notation_grace_notes](score.md#stage_notation_grace_notes) | 主音の前後に装飾音を並べ、斜線と表示音価を指定したい | 主音の演奏位置や長さを保ち、順序付きの装飾音を記録したスコア候補を返す。 |
| [stage_notation_jump](score.md#stage_notation_jump) | 曲頭やセーニョに戻り、フィーネで終えるかコーダへ進みたい | D.C.またはD.S.の記号と戻り先を記録し、反復を含む有限の演奏順序を更新したスコア候補を返す。 |
| [stage_notation_marks](score.md#stage_notation_marks) | 強弱記号やアーティキュレーションを音符に付け、強弱の変化を示したい | 演奏ノートを保ち、音符に結び付けた記号とヘアピンを更新したスコア候補を返す。 |
| [stage_notation_melody](score.md#stage_notation_melody) | 小節をまたぐ旋律を入力して演奏と楽譜を保存したい | 声部別に休符とタイを補い、同じ五線の上下声を別トラックに記録する。各声部で最大8音の和音、付点・複付点、拍ごとの三連符・五連符を指定できる。 |
| [stage_notation_multi_measure_rests](score.md#stage_notation_multi_measure_rests) | 連続する休止小節を長休符にまとめたい | 各小節と再生位置を保ち、長休符の表示範囲を記録したスコア候補を返す。 |
| [stage_notation_phrasing](score.md#stage_notation_phrasing) | スラーでフレーズを示し、トリルやフェルマータを付けたい | 音符のまとまりと装飾・休止記号を更新し、強弱記号や演奏ノートを保ったスコア候補を返す。 |
| [stage_notation_repeats](score.md#stage_notation_repeats) | 反復記号と1番・2番括弧を楽譜に書き、指定した順で演奏したい | 元の音符を複製せず、反復記号と有限の演奏順序を同時に更新したスコア候補を返す。 |
| [stage_notation_rests](score.md#stage_notation_rests) | 声部ごとに休符を分割したり、まとめたりしたい | 再生音符を保ち、指定した位置と音価で休符を配置したスコア候補を返す。 |
| [stage_notation_spelling](score.md#stage_notation_spelling) | 演奏を変えずに小節ごとの調号と音名を編集したい | 調号と指定した音名に合わせて五線ごとの臨時記号を計算し、再編集できるスコア候補を返す。 |
| [stage_notation_splits](score.md#stage_notation_splits) | 再生音を保ちながら楽譜上の音符を分割してタイでつなぎたい | 指定位置で音符や和音を分割し、タイでつないだスコア候補を返す。 |
| [stage_notation_transposition](score.md#stage_notation_transposition) | 実音の演奏を維持して移調楽器用のパートを作りたい | 記譜音から実音への音程を設定し、調号とタイ付き音符を含む表記を更新したスコア候補を返す。 |
| [stage_piano_score](score.md#stage_piano_score) | ピアノの両手を大譜表に入力し、手を変えずに音符を別の五線に移したい | ト音記号とヘ音記号の五線を1パートにまとめ、指定音の表示先だけを変えたスコア候補を返す。両手で付点・複付点と異なる連符を使える。 |
| [TransportBlock](score.md#transportblock) | 再生ブロックの処理結果を受け取りたい | 読む区間と無音フレーム数、次の再生状態を確認できます。 |
| [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validate_core_interchange](score.md#validate_core_interchange) | 譜面に記録された外部形式の元資料と対象を確認したい。 | 元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。 |
| [validate_core_resource_structure](score.md#validate_core_resource_structure) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。 | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [validate_core_song_references](score.md#validate_core_song_references) | 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。 | 検査対象のSong参照が解決するかを確認できる。 |
| [validate_core_special_track_references](score.md#validate_core_special_track_references) | 専用トラックを開く前に、その参照先を確かめたい。 | 専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。 |
| [validate_core_take_groups](score.md#validate_core_take_groups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validate_core_vocal_references](score.md#validate_core_vocal_references) | 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。 | 検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。 |
| [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [write_draft_core_note_splits](tools.md#write_draft_core_note_splits) | 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | 指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。 |
| [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) | 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | 指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。 |
| [write_draft_core_scale_additions](tools.md#write_draft_core_scale_additions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [write_ostfp_note_splits](archive.md#write_ostfp_note_splits) | 素材を含む.ostfpプロジェクトのノートを分割して保存したい。 | 対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。 |
| [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities) | .ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。 | 選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。 |
| [write_ostfp_scale_additions](archive.md#write_ostfp_scale_additions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

### OSTFP

[全体図での位置](../../../../../OVERVIEW.ja.md#project)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) | 既存の制作セッションにホストの拡張設定を新規保存したい。 | 対応するProduction文書に拡張を追加したパッケージを得られる。 |
| [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) | 副題が未設定の譜面に副題を付けたい。 | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) | 確認した生成候補をプロジェクトに採用したい。 | 採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。 |
| [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) | 現在のプロジェクトに戻れるチェックポイントを残したい。 | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [append_candidate_history_snapshot_and_reissue_evidence](archive.md#append_candidate_history_snapshot_and_reissue_evidence) | 現在のプロジェクトに戻れるチェックポイントを残したい。 | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) | 別ホストでプラグインの保存状態を復元する前に条件を調べたい | 元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。 |
| [attach_baseline_generation_context](generation.md#attach_baseline_generation_context) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [attach_draft_package_evidence](archive.md#attach_draft_package_evidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [author_migrated_generation_context](migrate.md#author_migrated_generation_context) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [author_migrated_generation_request](migrate.md#author_migrated_generation_request) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [BaselineActiveGenerationContextDiagnostic](generation.md#baselineactivegenerationcontextdiagnostic) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineActiveGenerationContextValidation](generation.md#baselineactivegenerationcontextvalidation) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineAudioRenderProjectionValidation](migrate.md#baselineaudiorenderprojectionvalidation) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselineAudioRenderProjectionVerification](migrate.md#baselineaudiorenderprojectionverification) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselineGenerationContextAttachment](generation.md#baselinegenerationcontextattachment) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [BaselineProjectionProvenance](migrate.md#baselineprojectionprovenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) | パッケージに未束縛の元のWAVを再び利用できるようにしたい | 元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。 |
| [BoundInventoryInspection](exchange.md#boundinventoryinspection) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [CandidateAudioRenderMigrationVerification](migrate.md#candidateaudiorendermigrationverification) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [CandidateOstfpMigration](migrate.md#candidateostfpmigration) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) | 指定したVisitをTake Groupの既定のCompに戻したい | Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。 |
| [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) | パッケージの譜面をLiteで渡せるか調べたい。 | ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。 |
| [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) | OSTFPからLiteへの変換で残せない要素を確認したい | 変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。 |
| [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationValidation](migrate.md#draftaudiorendermigrationvalidation) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationVerification](migrate.md#draftaudiorendermigrationverification) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceInspection](migrate.md#draftaudiorenderprovenanceinspection) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftBoundTrackFreeze](archive.md#draftboundtrackfreeze) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftHistoryProjectInspection](migrate.md#drafthistoryprojectinspection) | プロジェクト履歴に入っている5.4資料を開きたい。 | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [DraftHistorySnapshotInspection](migrate.md#drafthistorysnapshotinspection) | 編集直前の草案プロジェクトを履歴から開きたい。 | 対象のスナップショットを指定して、内容を検査できる。 |
| [DraftOstfpBaselineCompanionBlocker](migrate.md#draftostfpbaselinecompanionblocker) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [DraftOstfpBaselineCompanionInspection](migrate.md#draftostfpbaselinecompanioninspection) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [DraftOstfpBaselineProjection](migrate.md#draftostfpbaselineprojection) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [DraftOstfpBlockedCompanion](migrate.md#draftostfpblockedcompanion) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [DraftOstfpBlockedCompanionExtraction](migrate.md#draftostfpblockedcompanionextraction) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSelection](tools.md#draftostfpscaleselection) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSnapshot](tools.md#draftostfpscalesnapshot) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpTrackFreezeInspection](archive.md#draftostfptrackfreezeinspection) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftTrackFreezeStaging](archive.md#drafttrackfreezestaging) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [DraftTrackUnfreezeAllStaging](archive.md#drafttrackunfreezeallstaging) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [DraftTrackUnfreezeStaging](archive.md#drafttrackunfreezestaging) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [EditionOstfpValidationReport](archive.md#editionostfpvalidationreport) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
| [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original) | 取り込み時に保存した外部形式の原本を取り出したい。 | 指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。 |
| [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions) | 移行後に人のレビューが必要な付随資料を保管したい。 | 参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。 |
| [FullProjectInventory](exchange.md#fullprojectinventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [HistoricalGenerationCandidate](migrate.md#historicalgenerationcandidate) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationContext](migrate.md#historicalgenerationcontext) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationRequest](migrate.md#historicalgenerationrequest) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [insert_ostfp_device_automation_point](archive.md#insert_ostfp_device_automation_point) | 空いているSource Tickにデバイスのステップオートメーション点を追加したい。 | 元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。 |
| [inspect_bound_inventory](exchange.md#inspect_bound_inventory) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [inspect_draft_history_project](migrate.md#inspect_draft_history_project) | プロジェクト履歴に入っている5.4資料を開きたい。 | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) | 編集直前の草案プロジェクトを履歴から開きたい。 | 対象のスナップショットを指定して、内容を検査できる。 |
| [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [inspect_edition_ostfp](archive.md#inspect_edition_ostfp) | 正式版の6.0プロジェクトを、関連文書を含めて開きたい。 | Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。 |
| [inspect_migrated_generation_lineage](migrate.md#inspect_migrated_generation_lineage) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [inspect_native_ostfp_candidate](archive.md#inspect_native_ostfp_candidate) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい。 | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspect_native_ostfp_draft](archive.md#inspect_native_ostfp_draft) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい。 | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspect_ostfp](archive.md#inspect_ostfp) | プロジェクト内の譜面と素材をたどりたい。 | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [inspect_ostfp_host_inventory](archive.md#inspect_ostfp_host_inventory) | 読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。 | 受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。 |
| [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) | 旧版プロジェクトを移行してよいか事前に調べたい。 | 譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。 |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) | ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい | OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。 |
| [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [inspect_supplied_ostfp_external_asset](archive.md#inspect_supplied_ostfp_external_asset) | 別途入手した音素材がプロジェクトの求めるファイルか確認したい。 | ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。 |
| [InventoryBindingEvidence](exchange.md#inventorybindingevidence) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [make_full_project_inventory](exchange.md#make_full_project_inventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [matches_migration_history_member](migrate.md#matches_migration_history_member) | 取り出した履歴ファイルが記録どおりの原本か確かめたい。 | 宣言された識別情報と実際のバイト列との一致を判定できる。 |
| [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate) | 既存プロジェクトにコード候補を反映した別のOSTFPを作りたい | OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。 |
| [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate) | メロディー候補を既存プロジェクトのクリップに反映したい | 元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) | 3パートのフレーズを一度に既存プロジェクトへ反映したい | 元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft) | 5.4プロジェクトから草案形式のパッケージを作りたい。 | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [MigratedGenerationContext](migrate.md#migratedgenerationcontext) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [MigratedGenerationRequest](migrate.md#migratedgenerationrequest) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [MusicalSnapshotProjection](generation.md#musicalsnapshotprojection) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [MusicXmlOstfpRepeatPreview](migrate.md#musicxmlostfprepeatpreview) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [NativeHistoryEntry](score.md#nativehistoryentry) | パッケージに残された変更履歴を検査したい。 | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |
| [NativeHistoryValidation](score.md#nativehistoryvalidation) | パッケージに残された変更履歴を検査したい。 | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |
| [NativeOstfpMigration](migrate.md#nativeostfpmigration) | 5.4プロジェクトから草案形式のパッケージを作りたい。 | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [NativeOstfpMigrationPlan](migrate.md#nativeostfpmigrationplan) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。 | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [open_project](archive.md#open_project) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [OstfpCoreResourceStructureDiagnostic](archive.md#ostfpcoreresourcestructurediagnostic) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [OstfpCoreResourceStructureInspection](archive.md#ostfpcoreresourcestructureinspection) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [OstfpDocumentBytes](archive.md#ostfpdocumentbytes) | パッケージから特定のScoreや付属文書を原本のまま取り出したい。 | 宣言パスとダイジェストを照合した対象文書のバイト列を使える。 |
| [OstfpFitAudioRegionFrame](archive.md#ostfpfitaudioregionframe) | fitリージョンの再生位置を波形のカーソルに対応付けたい | 元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。 |
| [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFixedVisitGate](archive.md#ostfpfixedvisitgate) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFixedVisitMidiEvent](archive.md#ostfpfixedvisitmidievent) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpGenerationReissuePlan](migrate.md#ostfpgenerationreissueplan) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [OstfpInspection](archive.md#ostfpinspection) | プロジェクト内の譜面と素材をたどりたい。 | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [OstfpInterchangeOriginal](archive.md#ostfpinterchangeoriginal) | 取り込み時に保存した外部形式の原本を取り出したい。 | 指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。 |
| [OstfpLimits](archive.md#ostfplimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい。 | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpManifestAssetStructureInspection](archive.md#ostfpmanifestassetstructureinspection) | 素材一覧と資源束縛を読み込む前に記述ミスを確認したい。 | Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。 |
| [OstfpManifestStructureInspection](archive.md#ostfpmanifeststructureinspection) | Manifest自体の記述を検査したい。 | Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。 |
| [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryState](archive.md#ostfpmidientrystate) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMigrationEvidence](migrate.md#ostfpmigrationevidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceBinding](migrate.md#ostfpmigrationevidencebinding) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceExtraction](migrate.md#ostfpmigrationevidenceextraction) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceResource](migrate.md#ostfpmigrationevidenceresource) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationSource](archive.md#ostfpmigrationsource) | 旧版プロジェクトを移行してよいか事前に調べたい。 | 譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。 |
| [OstfpNativeAudioRegionPlacement](archive.md#ostfpnativeaudioregionplacement) | 保存したリージョンを元の素材と正確な時刻に配置したい | 参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。 |
| [OstfpNativeSidechainBindingStatus](archive.md#ostfpnativesidechainbindingstatus) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeSidechainPort](archive.md#ostfpnativesidechainport) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpPlanSourceTick](archive.md#ostfpplansourcetick) | 反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい | Visitと区間を特定し、丸めていないSource Tickを得られる。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpProductionHostExtension](archive.md#ostfpproductionhostextension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [OstfpProductionSidechain](archive.md#ostfpproductionsidechain) | 保存済みのサイドチェーンの信号源とゲイン・パンを取得したい | 接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。 |
| [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpResourceStructureInspection](archive.md#ostfpresourcestructureinspection) | 譜面やDSP文書の資源行をまとめて点検したい。 | 対応する文書の資源構造について、文書ごとの問題箇所を取得できる。 |
| [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpValidationReport](archive.md#ostfpvalidationreport) | プロジェクトを開けない理由を段階別に利用者に示したい。 | ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。 |
| [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditScope](archive.md#ostfpvelocityeditscope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [package_score](archive.md#package_score) | 手元の単体譜面をプロジェクト形式で渡したい。 | 譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。 |
| [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。 | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [preflight_edition_ostfp](archive.md#preflight_edition_ostfp) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [ProductionWaveEvidenceReview](archive.md#productionwaveevidencereview) | WAV束縛の前に確認済みプロジェクトを履歴へ保存したい | 保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。 |
| [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite) | スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい | 曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。 |
| [project_ostfp_to_score](migrate.md#project_ostfp_to_score) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [ProjectTransferInventory](exchange.md#projecttransferinventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes) | パッケージから特定のScoreや付属文書を原本のまま取り出したい。 | 宣言パスとダイジェストを照合した対象文書のバイト列を使える。 |
| [recompute_packaged_observation](evidence.md#recompute_packaged_observation) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい。 | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [record_packaged_equality_observation](evidence.md#record_packaged_equality_observation) | ローカル素材の一致を検証し、今回の観測として記録したい。 | 固定版の対応条件について比較を実行し、その結果を記録できる。 |
| [remove_candidate_production_host_extension](archive.md#remove_candidate_production_host_extension) | プロジェクトから指定したホスト拡張だけを外したい。 | 一意に特定した拡張を取り除いたパッケージを得られる。 |
| [remove_ostfp_device_automation_point](archive.md#remove_ostfp_device_automation_point) | デバイスのステップオートメーション点を1点削除したい。 | 元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。 |
| [remove_ostfp_score_subtitle](archive.md#remove_ostfp_score_subtitle) | 保存済みの副題を取り除きたい。 | 副題のフィールドを削除した出力を得られる。 |
| [replace_candidate_package_title_and_reissue_evidence](archive.md#replace_candidate_package_title_and_reissue_evidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replace_candidate_production_host_extension](archive.md#replace_candidate_production_host_extension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [replace_draft_package_title_and_reissue_evidence](archive.md#replace_draft_package_title_and_reissue_evidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replace_draft_score_title_and_reissue_evidence](archive.md#replace_draft_score_title_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [replace_minimal_ostfp_score_title](archive.md#replace_minimal_ostfp_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_ostfp_device_automation_point](archive.md#replace_ostfp_device_automation_point) | デバイスの保存済みステップオートメーションを1点編集したい。 | 元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。 |
| [replace_ostfp_plugin_state](archive.md#replace_ostfp_plugin_state) | 既存のプラグインスロットに編集後の状態を保存したい。 | 元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。 |
| [replace_ostfp_score_subtitle](archive.md#replace_ostfp_score_subtitle) | 保存済みの副題を新しい表記に直したい。 | 対象の副題を置き換えた出力を得られる。 |
| [replace_ostfp_score_title](archive.md#replace_ostfp_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_ostfp_sidechain_gain](archive.md#replace_ostfp_sidechain_gain) | コンプレッサーなどの検出入力に送る静的なゲインを保存したい | 元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。 |
| [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) | 過去の編集時点のプロジェクトを取り出したい。 | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) | 過去の編集時点のプロジェクトを取り出したい。 | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restore_draft_migration_source](migrate.md#restore_draft_migration_source) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [RestoredDraftMigrationSource](migrate.md#restoreddraftmigrationsource) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [ScoreProjection](migrate.md#scoreprojection) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [set_draft_score_subtitle_and_reissue_evidence](archive.md#set_draft_score_subtitle_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [stage_draft_track_rerender](archive.md#stage_draft_track_rerender) | フリーズ中のトラックを新しいレンダー音声に切り替えたい | 古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。 |
| [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) | 確認済みのMusicXMLの反復をOSTFPに反映したい | 承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。 |
| [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) | 繰り返す区間の一回だけ別のテイクを使うか、無音にしたい | 指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。 |
| [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) | 束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい | 編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。 |
| [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move) | 束縛済みの音声リージョンを曲の別の位置に移したい | 指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。 |
| [transfer_reviewed_production_host_extension](archive.md#transfer_reviewed_production_host_extension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [UnboundOstfpResource](archive.md#unboundostfpresource) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。 | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
| [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [validate_edition_ostfp](archive.md#validate_edition_ostfp) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
| [validate_native_ostfp_history](score.md#validate_native_ostfp_history) | パッケージに残された変更履歴を検査したい。 | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |
| [validate_ostfp](archive.md#validate_ostfp) | プロジェクトを開けない理由を段階別に利用者に示したい。 | ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。 |
| [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure) | 素材一覧と資源束縛を読み込む前に記述ミスを確認したい。 | Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。 |
| [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure) | Manifest自体の記述を検査したい。 | Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。 |
| [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure) | 譜面やDSP文書の資源行をまとめて点検したい。 | 対応する文書の資源構造について、文書ごとの問題箇所を取得できる。 |
| [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [verify_packaged_pcm_audit](evidence.md#verify_packaged_pcm_audit) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_packaged_pcm_audit_origins](evidence.md#verify_packaged_pcm_audit_origins) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [write_ostfp_note_splits](archive.md#write_ostfp_note_splits) | 素材を含む.ostfpプロジェクトのノートを分割して保存したい。 | 対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。 |
| [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities) | .ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。 | 選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。 |
| [write_ostfp_scale_additions](archive.md#write_ostfp_scale_additions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

### Production

[全体図での位置](../../../../../OVERVIEW.ja.md#production)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) | 既存の制作セッションにホストの拡張設定を新規保存したい。 | 対応するProduction文書に拡張を追加したパッケージを得られる。 |
| [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) | 古いレンダーを検査済み候補に差し替えたい。 | 対応するレンダー交換の採用状態を得られる。 |
| [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) | 別ホストでプラグインの保存状態を復元する前に条件を調べたい | 元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。 |
| [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [BaselineAudioRenderProjectionValidation](migrate.md#baselineaudiorenderprojectionvalidation) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselineAudioRenderProjectionVerification](migrate.md#baselineaudiorenderprojectionverification) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) | パッケージに未束縛の元のWAVを再び利用できるようにしたい | 元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。 |
| [CandidateAudioCompRenderReference](archive.md#candidateaudiocomprenderreference) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [CandidateAudioCompSelectionInspection](archive.md#candidateaudiocompselectioninspection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [CandidateAudioRenderMigrationVerification](migrate.md#candidateaudiorendermigrationverification) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [CandidateRenderDependency](generation.md#candidaterenderdependency) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) | 指定したVisitをTake Groupの既定のCompに戻したい | Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。 |
| [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioModelValidation](archive.md#draftaudiomodelvalidation) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationValidation](migrate.md#draftaudiorendermigrationvalidation) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationVerification](migrate.md#draftaudiorendermigrationverification) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceInspection](migrate.md#draftaudiorenderprovenanceinspection) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftBoundTrackFreeze](archive.md#draftboundtrackfreeze) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftCandidateRenderDependencies](generation.md#draftcandidaterenderdependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [DraftCandidateRenderReplacementVerification](generation.md#draftcandidaterenderreplacementverification) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [DraftDspFallbackReplacement](audio.md#draftdspfallbackreplacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |
| [DraftOstfpTrackFreezeInspection](archive.md#draftostfptrackfreezeinspection) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftTrackFreezeInspection](archive.md#drafttrackfreezeinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeRecordInspection](archive.md#drafttrackfreezerecordinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeStaging](archive.md#drafttrackfreezestaging) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [DraftTrackUnfreezeAllStaging](archive.md#drafttrackunfreezeallstaging) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [DraftTrackUnfreezeStaging](archive.md#drafttrackunfreezestaging) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [insert_ostfp_device_automation_point](archive.md#insert_ostfp_device_automation_point) | 空いているSource Tickにデバイスのステップオートメーション点を追加したい。 | 元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。 |
| [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [inspect_draft_track_freezes](archive.md#inspect_draft_track_freezes) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。 | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。 | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioTakeGroupValidation](archive.md#ostfpaudiotakegroupvalidation) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [OstfpAudioVisitGroup](archive.md#ostfpaudiovisitgroup) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAutomationValue](archive.md#ostfpautomationvalue) | 再生カーソルの位置でどのパラメーター値を使うか表示したい。 | レーン、制御先、値の出典と評価値を対応付けて扱える。 |
| [OstfpFitAudioRegionFrame](archive.md#ostfpfitaudioregionframe) | fitリージョンの再生位置を波形のカーソルに対応付けたい | 元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。 |
| [OstfpFitPhase](archive.md#ostfpfitphase) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpFrameFraction](archive.md#ostfpframefraction) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection) | 演奏時に手動指定や起動順などの条件でテイクを選びたい。 | ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。 |
| [OstfpNativeAudioRegionPlacement](archive.md#ostfpnativeaudioregionplacement) | 保存したリージョンを元の素材と正確な時刻に配置したい | 参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。 |
| [OstfpNativePhase](archive.md#ostfpnativephase) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpNativeSidechainBindingStatus](archive.md#ostfpnativesidechainbindingstatus) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeSidechainPort](archive.md#ostfpnativesidechainport) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection) | 保存済みのプラグイン状態を復元するのに必要な素材を探したい。 | デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。 |
| [OstfpPlanSourceTick](archive.md#ostfpplansourcetick) | 反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい | Visitと区間を特定し、丸めていないSource Tickを得られる。 |
| [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。 | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。 | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackDeviceState](archive.md#ostfpplaybackdevicestate) | ミキサーのエフェクト列を保存時の順番と状態で表示したい。 | 各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。 |
| [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。 | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackNativeState](archive.md#ostfpplaybacknativestate) | 保存済みのプラグイン状態を復元するのに必要な素材を探したい。 | デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。 |
| [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。 | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot) | ミキサーのエフェクト列を保存時の順番と状態で表示したい。 | 各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。 |
| [OstfpProductionHostExtension](archive.md#ostfpproductionhostextension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [OstfpProductionRoute](archive.md#ostfpproductionroute) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionRoutingIssue](archive.md#ostfpproductionroutingissue) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionSidechain](archive.md#ostfpproductionsidechain) | 保存済みのサイドチェーンの信号源とゲイン・パンを取得したい | 接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。 |
| [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい。 | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpSidechainInspection](archive.md#ostfpsidechaininspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。 | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpSoloInspection](archive.md#ostfpsoloinspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。 | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい。 | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [ProductionWaveEvidenceReview](archive.md#productionwaveevidencereview) | WAV束縛の前に確認済みプロジェクトを履歴へ保存したい | 保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。 |
| [remove_candidate_production_host_extension](archive.md#remove_candidate_production_host_extension) | プロジェクトから指定したホスト拡張だけを外したい。 | 一意に特定した拡張を取り除いたパッケージを得られる。 |
| [remove_ostfp_device_automation_point](archive.md#remove_ostfp_device_automation_point) | デバイスのステップオートメーション点を1点削除したい。 | 元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。 |
| [replace_candidate_production_host_extension](archive.md#replace_candidate_production_host_extension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [replace_ostfp_device_automation_point](archive.md#replace_ostfp_device_automation_point) | デバイスの保存済みステップオートメーションを1点編集したい。 | 元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。 |
| [replace_ostfp_plugin_state](archive.md#replace_ostfp_plugin_state) | 既存のプラグインスロットに編集後の状態を保存したい。 | 元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。 |
| [replace_ostfp_sidechain_gain](archive.md#replace_ostfp_sidechain_gain) | コンプレッサーなどの検出入力に送る静的なゲインを保存したい | 元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。 |
| [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [stage_draft_track_rerender](archive.md#stage_draft_track_rerender) | フリーズ中のトラックを新しいレンダー音声に切り替えたい | 古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。 |
| [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) | 繰り返す区間の一回だけ別のテイクを使うか、無音にしたい | 指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。 |
| [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) | 束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい | 編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。 |
| [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move) | 束縛済みの音声リージョンを曲の別の位置に移したい | 指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。 |
| [transfer_reviewed_production_host_extension](archive.md#transfer_reviewed_production_host_extension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validate_draft_audio_model](archive.md#validate_draft_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |
| [verify_draft_render_replacement_package_scope](generation.md#verify_draft_render_replacement_package_scope) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [write_candidate_audio_comp_selection](archive.md#write_candidate_audio_comp_selection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。 | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [write_ostfp_audio_comp_selection](archive.md#write_ostfp_audio_comp_selection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。 | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |

<a id="expression--dsp"></a>
### 表現&DSP

[全体図での位置](../../../../../OVERVIEW.ja.md#sound)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) | DSPの代替レンダーを用いる生成候補を採用したい。 | 代替素材とその結び付きを確認して、対応する採用処理を進められる。 |
| [DraftDspFallbackReplacement](audio.md#draftdspfallbackreplacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |
| [interpret_expression_velocity](audio.md#interpret_expression_velocity) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [preflight_portable_dsp_serial](audio.md#preflight_portable_dsp_serial) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [render_portable_dsp_serial](audio.md#render_portable_dsp_serial) | 保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい | サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。 |
| [sample_expression_source_lane](audio.md#sample_expression_source_lane) | あるtickで表情カーブが指している値を読みたい | 対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。 |
| [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |

<a id="distributed-session"></a>
### 配布セッション

[全体図での位置](../../../../../OVERVIEW.ja.md#session)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [attach_draft_session_snapshot](sessions.md#attach_draft_session_snapshot) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session) | 5.4の参加者に共通の譜面でセッションを準備したい。 | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [author_draft_session_snapshot](sessions.md#author_draft_session_snapshot) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [BaselinePreparedSession](sessions.md#baselinepreparedsession) | 5.4の参加者に共通の譜面でセッションを準備したい。 | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [BaselinePreparedSessionProjectionVerification](migrate.md#baselinepreparedsessionprojectionverification) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [commit_baseline_session_state_event](sessions.md#commit_baseline_session_state_event) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [DraftSessionSnapshotVerification](sessions.md#draftsessionsnapshotverification) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。 | 渡された資料との結び付きを照合できる。 |
| [initialize_baseline_session_history](sessions.md#initialize_baseline_session_history) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [inspect_baseline_session_state_event](sessions.md#inspect_baseline_session_state_event) | 参加者から届いた状態変更を受理できるか判断したい。 | ホストが保持するリビジョンと0.7版のイベントを照合できる。 |
| [project_draft_session_lifecycle_to_baseline](sessions.md#project_draft_session_lifecycle_to_baseline) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [read_baseline_session_history](sessions.md#read_baseline_session_history) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [verify_baseline_session_state_history](sessions.md#verify_baseline_session_state_history) | セッション開始・停止の記録から現在の状態を検証したい。 | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verify_draft_session_lifecycle](sessions.md#verify_draft_session_lifecycle) | セッション開始・停止の記録から現在の状態を検証したい。 | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。 | 渡された資料との結び付きを照合できる。 |

<a id="efficient-exchange"></a>
### 効率的な交換

[全体図での位置](../../../../../OVERVIEW.ja.md#exchange)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [assemble_efficient_blob](exchange.md#assemble_efficient_blob) | 分割転送した素材を受信側で復元したい。 | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [BoundInventoryInspection](exchange.md#boundinventoryinspection) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) | 変更を採用する前に必要な素材がそろっているか知りたい。 | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientBlobChunk](exchange.md#efficientblobchunk) | 分割して届いた素材の断片を点検したい。 | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [EfficientBlobRequest](exchange.md#efficientblobrequest) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい。 | Blob要求に基づき、送信対象の範囲を決められる。 |
| [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCommitHost](exchange.md#efficientcommithost) | 複数の編集要求に対しホスト側で進捗と確定を管理したい。 | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [EfficientCommitReceipt](exchange.md#efficientcommitreceipt) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientCommitRequest](exchange.md#efficientcommitrequest) | 編集案を確定するよう要求されたホストで内容を点検したい。 | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [EfficientCommitResult](exchange.md#efficientcommitresult) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientFragmentRequest](exchange.md#efficientfragmentrequest) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [EfficientFragmentResponse](exchange.md#efficientfragmentresponse) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [EfficientInventoryRequest](exchange.md#efficientinventoryrequest) | 共同制作の相手がどの目録を求めているか読みたい。 | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [EfficientProposalInspection](exchange.md#efficientproposalinspection) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [EfficientProposalResources](exchange.md#efficientproposalresources) | 変更を採用する前に必要な素材がそろっているか知りたい。 | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientProposalStatus](exchange.md#efficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [EfficientStatusDiagnostic](exchange.md#efficientstatusdiagnostic) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [EfficientTransactionRequest](exchange.md#efficienttransactionrequest) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionStore](exchange.md#efficienttransactionstore) | 複数の編集要求に対しホスト側で進捗と確定を管理したい。 | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [FragmentSelector](exchange.md#fragmentselector) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [FullProjectInventory](exchange.md#fullprojectinventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [inspect_bound_inventory](exchange.md#inspect_bound_inventory) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) | 分割して届いた素材の断片を点検したい。 | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい。 | Blob要求に基づき、送信対象の範囲を決められる。 |
| [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) | 編集案を確定するよう要求されたホストで内容を点検したい。 | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request) | 共同制作の相手がどの目録を求めているか読みたい。 | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) | プロジェクトの目録を受け取った側で対象を確認したい。 | 応答に宣言された転送対象を取得し、素材の取得に進める。 |
| [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [InventoryBindingEvidence](exchange.md#inventorybindingevidence) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [InventoryMember](exchange.md#inventorymember) | 転送リストの各素材について何を用意するか決めたい。 | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [InventoryMemberAvailability](exchange.md#inventorymemberavailability) | 転送リストの各素材について何を用意するか決めたい。 | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) | 大きな素材の必要箇所だけを送信したい。 | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [make_efficient_commit_result](exchange.md#make_efficient_commit_result) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [make_efficient_proposal](exchange.md#make_efficient_proposal) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [make_full_project_inventory](exchange.md#make_full_project_inventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [ProjectTransferInventory](exchange.md#projecttransferinventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [read_blob_range](exchange.md#read_blob_range) | 大きな素材の必要箇所だけを送信したい。 | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [reconstruct_efficient_blob_recipe](exchange.md#reconstruct_efficient_blob_recipe) | 分割転送した素材を受信側で復元したい。 | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) | 断片要求に対し、手元の資料から該当部分を探したい。 | セレクターで参照された部分を解決し、応答を用意する材料にできる。 |
| [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk) | 転送されたチャンクの内容をバイト列として利用したい。 | 受け取った断片からデータを取り出して再構成に回せる。 |
| [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |

### Generation

[全体図での位置](../../../../../OVERVIEW.ja.md#generation)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) | DSPの代替レンダーを用いる生成候補を採用したい。 | 代替素材とその結び付きを確認して、対応する採用処理を進められる。 |
| [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) | 確認した生成候補をプロジェクトに採用したい。 | 採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。 |
| [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) | 古いレンダーを検査済み候補に差し替えたい。 | 対応するレンダー交換の採用状態を得られる。 |
| [AiConnectionManager](generation.md#aiconnectionmanager) | DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい | 接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。 |
| [attach_baseline_generation_context](generation.md#attach_baseline_generation_context) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [author_baseline_generation_context](generation.md#author_baseline_generation_context) | 5.4の生成サービスに、今回の入力曲を明示したい。 | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [author_draft_generation_request](generation.md#author_draft_generation_request) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [author_migrated_generation_context](migrate.md#author_migrated_generation_context) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [author_migrated_generation_request](migrate.md#author_migrated_generation_request) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [BaselineActiveGenerationContextDiagnostic](generation.md#baselineactivegenerationcontextdiagnostic) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineActiveGenerationContextValidation](generation.md#baselineactivegenerationcontextvalidation) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineGenerationContext](generation.md#baselinegenerationcontext) | 5.4の生成サービスに、今回の入力曲を明示したい。 | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [BaselineGenerationContextAttachment](generation.md#baselinegenerationcontextattachment) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [BassCandidate](generation.md#basscandidate) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassCoreOutput](generation.md#basscoreoutput) | ベースを反映したCoreと原本を検査したい | 原本、変更後のCore、検査結果、照合済み候補を得る。 |
| [BassGeneratedNote](generation.md#bassgeneratednote) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGenerationContext](generation.md#bassgenerationcontext) | 外部Providerに選べるベース音を渡したい | 元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。 |
| [BassGenerationRequest](generation.md#bassgenerationrequest) | ベースを入れる位置とルート音を指定したい | 既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。 |
| [BassProvider](generation.md#bassprovider) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [BassProviderResult](generation.md#bassproviderresult) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [CandidateGenerationInput](generation.md#candidategenerationinput) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [CandidateRenderDependency](generation.md#candidaterenderdependency) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) | サービスから返す生成候補をジョブに記録したい。 | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state) | 生成サービスで進捗や終了状態を確定したい。 | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) | 生成サービス側で受け付けた依頼を記録したい。 | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [compare_candidate_frame_duration_limit](generation.md#compare_candidate_frame_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compare_candidate_source_duration_limit](generation.md#compare_candidate_source_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compare_draft_visit_duration_limit](generation.md#compare_draft_visit_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [correlate_generation_candidate](generation.md#correlate_generation_candidate) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [correlate_generation_offer](generation.md#correlate_generation_offer) | あるサービスの提示条件が依頼内容と対応するか確かめたい。 | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) | 共通AI接続から承認済みのGeneration Exchange依頼を送りたい | 固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。 |
| [DraftAdoptionCheckpoint](generation.md#draftadoptioncheckpoint) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [DraftCandidateRenderDependencies](generation.md#draftcandidaterenderdependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [DraftCandidateRenderReplacementVerification](generation.md#draftcandidaterenderreplacementverification) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) | 差し替えた候補のレポートを再発行できない原因を調べたい。 | 再発行を妨げたエラーを呼び出し側で区別して扱える。 |
| [DraftGenerationArtifacts](generation.md#draftgenerationartifacts) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationCandidate](generation.md#draftgenerationcandidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationOutcomeVerification](generation.md#draftgenerationoutcomeverification) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [DraftGenerationRequestVerification](generation.md#draftgenerationrequestverification) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [generate_bass](generation.md#generate_bass) | 選んだクリップに1小節のベースを提案したい | 指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。 |
| [generate_harmony](generation.md#generate_harmony) | 空いている4小節にオフラインでコード進行を提案したい | 明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。 |
| [generate_melody](generation.md#generate_melody) | 既存の空のクリップに1小節分のメロディーを提案したい | 指定したコードと音域から四分音符4つの候補を受け取る。 |
| [generate_phrase](generation.md#generate_phrase) | 1小節に3パートをまとめて提案したい | 同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。 |
| [generate_rhythm](generation.md#generate_rhythm) | 選んだドラムキットで1小節のビートを作りたい | キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。 |
| [GenerationCancellationReply](generation.md#generationcancellationreply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [GenerationCandidateBinding](generation.md#generationcandidatebinding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [GenerationCandidateCorrelation](generation.md#generationcandidatecorrelation) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationCapabilities](generation.md#generationcapabilities) | どの生成サービスへ依頼を送れるか判断したい。 | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [GenerationClientJob](generation.md#generationclientjob) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationDiagnosticNotice](generation.md#generationdiagnosticnotice) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationJobHistory](generation.md#generationjobhistory) | ジョブでいつどの状態に移ったかを調べたい。 | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [GenerationJobProgress](generation.md#generationjobprogress) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationJobSnapshot](generation.md#generationjobsnapshot) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationJobUpdate](generation.md#generationjobupdate) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationOfferCorrelation](generation.md#generationoffercorrelation) | あるサービスの提示条件が依頼内容と対応するか確かめたい。 | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection) | 生成交換で参照されたプロジェクト資料を確認したい。 | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [GenerationProviderCandidateResult](generation.md#generationprovidercandidateresult) | サービスから返す生成候補をジョブに記録したい。 | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [GenerationProviderCheckpoint](generation.md#generationprovidercheckpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [GenerationProviderJob](generation.md#generationproviderjob) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationProviderJobStateResult](generation.md#generationproviderjobstateresult) | 生成サービスで進捗や終了状態を確定したい。 | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [GenerationProviderSubmitResult](generation.md#generationprovidersubmitresult) | 生成サービス側で受け付けた依頼を記録したい。 | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [GenerationStatusReply](generation.md#generationstatusreply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [GenerationSubmission](generation.md#generationsubmission) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [GenerationSubmissionDecision](generation.md#generationsubmissiondecision) | 同じ生成依頼が再送された場合に受付の扱いを決めたい。 | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [GenerationSubmissionLedger](generation.md#generationsubmissionledger) | 同じ生成依頼が再送された場合に受付の扱いを決めたい。 | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [GenerationSubmitBinding](generation.md#generationsubmitbinding) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [HarmonyCandidate](generation.md#harmonycandidate) | 曲を変える前に提案コードを確認したい | 明示された元スコアと依頼に対応するコード候補を取得する。 |
| [HarmonyCoreOutput](generation.md#harmonycoreoutput) | 変更前と変更後のスコアを確認したい | 元のバイト、和声追加後のバイト、読込結果と候補を取得する。 |
| [HarmonyGeneratedChord](generation.md#harmonygeneratedchord) | 候補のコード名と保存される位置を表示したい | Core形式と同じID、開始位置、長さ、ルートと音程を読む。 |
| [HarmonyGenerationContext](generation.md#harmonygenerationcontext) | Providerが依頼された調と拍子、小節位置、終止形を確認したい。 | 元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。 |
| [HarmonyGenerationRequest](generation.md#harmonygenerationrequest) | 生成する調、開始位置、保護区間と終止形を指定したい | 長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。 |
| [HarmonyProvider](generation.md#harmonyprovider) | 音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい | 共通の入力から4小節の度数候補を返す関数を差し替えられる。 |
| [HarmonyProviderResult](generation.md#harmonyproviderresult) | 候補を作ったエンジンとコードの度数を示したい | エンジンID・版・小節順の4つの度数を渡す。 |
| [HistoricalGenerationCandidate](migrate.md#historicalgenerationcandidate) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationContext](migrate.md#historicalgenerationcontext) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationRequest](migrate.md#historicalgenerationrequest) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [initialize_draft_adoption](generation.md#initialize_draft_adoption) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [inspect_generation_capabilities](generation.md#inspect_generation_capabilities) | どの生成サービスへ依頼を送れるか判断したい。 | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [inspect_generation_client_job](generation.md#inspect_generation_client_job) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [inspect_generation_job_history](generation.md#inspect_generation_job_history) | ジョブでいつどの状態に移ったかを調べたい。 | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [inspect_generation_job_state](generation.md#inspect_generation_job_state) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) | 生成交換で参照されたプロジェクト資料を確認したい。 | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [inspect_generation_status_reply](generation.md#inspect_generation_status_reply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspect_generation_submission](generation.md#inspect_generation_submission) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [inspect_generation_submit_binding](generation.md#inspect_generation_submit_binding) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [inspect_migrated_generation_lineage](migrate.md#inspect_migrated_generation_lineage) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [materialize_bass_candidate](generation.md#materialize_bass_candidate) | ベースの候補を照合して別のCoreを作りたい | 元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。 |
| [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) | コード候補を元のスコアと照合し、確認用のCoreを作りたい | 対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。 |
| [materialize_melody_candidate](generation.md#materialize_melody_candidate) | メロディーの候補を照合して確認用のCoreを作りたい | 元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。 |
| [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate) | 既存プロジェクトにコード候補を反映した別のOSTFPを作りたい | OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。 |
| [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate) | メロディー候補を既存プロジェクトのクリップに反映したい | 元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) | 3パートのフレーズを一度に既存プロジェクトへ反映したい | 元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materialize_phrase_candidate](generation.md#materialize_phrase_candidate) | 確認した3パートを一度にスコアへ反映したい | すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。 |
| [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate) | ビート候補を照合し指定クリップに反映したい | 元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。 |
| [MelodyCandidate](generation.md#melodycandidate) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyCoreOutput](generation.md#melodycoreoutput) | メロディー適用結果と元Coreを両方参照したい | 入力、変更後のCore、読込結果と検証済み候補を得る。 |
| [MelodyGeneratedNote](generation.md#melodygeneratednote) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyGenerationContext](generation.md#melodygenerationcontext) | Providerに元バイトと使える音高を示したい | 位置と許可された3音、PPQ、元Coreの識別が渡る。 |
| [MelodyGenerationRequest](generation.md#melodygenerationrequest) | メロディーを入れるクリップ、位置、音域を指定したい | トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。 |
| [MelodyProvider](generation.md#melodyprovider) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [MelodyProviderResult](generation.md#melodyproviderresult) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [MigratedGenerationContext](migrate.md#migratedgenerationcontext) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [MigratedGenerationRequest](migrate.md#migratedgenerationrequest) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [MusicalSnapshotProjection](generation.md#musicalsnapshotprojection) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [OstfpGenerationReissuePlan](migrate.md#ostfpgenerationreissueplan) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [PhraseCandidate](generation.md#phrasecandidate) | 反映する前に3つの提案を比べたい | 元のCoreの識別と、パートごとの候補を確認できる。 |
| [PhraseCoreOutput](generation.md#phrasecoreoutput) | 一括反映したCoreと元のデータを確認したい | 保存用のCore、原本、検査結果と照合済みのPhraseを得る。 |
| [PhraseGenerationRequest](generation.md#phrasegenerationrequest) | 同じ小節の3パートの生成対象を設定したい | 異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。 |
| [PhraseProviders](generation.md#phraseproviders) | 1パートだけ生成器を差し替えたい | 必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。 |
| [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [read_draft_adoption](generation.md#read_draft_adoption) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [read_generation_provider_submission](generation.md#read_generation_provider_submission) | 提供元が受理した後に失われた生成依頼の応答を確認したい | 認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。 |
| [respond_generation_provider_job](generation.md#respond_generation_provider_job) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [RhythmCandidate](generation.md#rhythmcandidate) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmCoreOutput](generation.md#rhythmcoreoutput) | ドラムの変更前後と照合結果を確認したい | 原本、変更したCore、検査結果、照合済み候補を得る。 |
| [RhythmGeneratedNote](generation.md#rhythmgeneratednote) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGenerationContext](generation.md#rhythmgenerationcontext) | 外部Providerにリズムの範囲と音色を伝えたい | 元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。 |
| [RhythmGenerationRequest](generation.md#rhythmgenerationrequest) | ドラムのクリップ、小節、キットと音色を指定したい | トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。 |
| [RhythmHit](generation.md#rhythmhit) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProvider](generation.md#rhythmprovider) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProviderResult](generation.md#rhythmproviderresult) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [validate_generation_candidate](generation.md#validate_generation_candidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [verify_draft_generation_package_scope](generation.md#verify_draft_generation_package_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verify_draft_generation_request](generation.md#verify_draft_generation_request) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [verify_draft_render_replacement_package_scope](generation.md#verify_draft_render_replacement_package_scope) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_generation_request_member](generation.md#verify_generation_request_member) | 別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい。 | 明示したメンバーパスでRequestのバイトを照合できる。 |

<a id="ostf-tools"></a>
### OSTFツール

[全体図での位置](../../../../../OVERVIEW.ja.md#tools)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](tools.md#draft_vst3_tool_discovery_id) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [DraftGlobalMixBatchPreview](tools.md#draftglobalmixbatchpreview) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [DraftGlobalMixInventory](tools.md#draftglobalmixinventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [DraftGlobalMixParameterQuery](tools.md#draftglobalmixparameterquery) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftGlobalMixParameterSelection](tools.md#draftglobalmixparameterselection) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSelection](tools.md#draftostfpscaleselection) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSnapshot](tools.md#draftostfpscalesnapshot) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftScaleContext](tools.md#draftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [DraftToolParameter](tools.md#drafttoolparameter) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterBlock](tools.md#drafttoolparameterblock) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftToolParameterCatalog](tools.md#drafttoolparametercatalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterDecision](tools.md#drafttoolparameterdecision) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftVelocityChange](tools.md#draftvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [encode_draft_scale_context](tools.md#encode_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) | ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい | OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。 |
| [negotiate_draft_tool](tools.md#negotiate_draft_tool) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [parse_draft_note_splits](tools.md#parse_draft_note_splits) | 長い1音を複数の打点に変える提案を受け取りたい。 | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [parse_draft_scale_additions](tools.md#parse_draft_scale_additions) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい。 | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [parse_draft_tool_description](tools.md#parse_draft_tool_description) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [ProjectSyncClient](tools.md#projectsyncclient) | Toolの裏側のビューを更新しながら遅延した応答を破棄したい | 最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。 |
| [ProjectSyncHost](tools.md#projectsynchost) | 同じ曲を開いている複数のToolへ確定済みの編集を知らせたい | 購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。 |
| [ProjectSyncSnapshot](tools.md#projectsyncsnapshot) | 表示範囲外の和声などを同じ改訂で読み直したい | 購読IDと改訂に結び付いた読み取り専用のビューを得る。 |
| [read_draft_scale_context](tools.md#read_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [stage_core_midi_event_values](score.md#stage_core_midi_event_values) | 選んだMIDIイベントの値を画面なしで編集したい |Coreの元データと選択を照合し、変更候補を作成する。|
| [stage_draft_note_splits](tools.md#stage_draft_note_splits) | ノートの分割案にIDを割り当て、確定前に競合を確認したい。 | 元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。 |
| [stage_draft_scale_additions](tools.md#stage_draft_scale_additions) | 既存スケールや別の編集と衝突しないことを確認してから追加したい。 | 改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。 |
| [ToolAgreement](tools.md#toolagreement) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolCapabilities](tools.md#toolcapabilities) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolOperation](tools.md#tooloperation) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolProposalRequest](tools.md#toolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |

<a id="daw-extensions"></a>
### DAW拡張機能

[全体図での位置](../../../../../OVERVIEW.ja.md#daw-extensions)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [AiConnectionManager](generation.md#aiconnectionmanager) | DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい | 接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。 |
| [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) | 共通AI接続から承認済みのGeneration Exchange依頼を送りたい | 固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。 |
| [ExternalOstfSession](sessions.md#externalostfsession) | OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい | 許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。 |

<a id="profiles--evidence"></a>
### 能力宣言と検証記録

[全体図での位置](../../../../../OVERVIEW.ja.md#assurance)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [attach_draft_package_evidence](archive.md#attach_draft_package_evidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [author_draft_evidence](evidence.md#author_draft_evidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。 | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [BaselineProjectionProvenance](migrate.md#baselineprojectionprovenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [check_implementation_offer](evidence.md#check_implementation_offer) | 必要な操作と条件に合う実装を選びたい。 | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [describe_capabilities](evidence.md#describe_capabilities) | SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。 | この言語実装が宣言する対応操作と条件をUTF-8で取得できる。 |
| [DraftEvidenceVerification](evidence.md#draftevidenceverification) | 外部から渡された根拠が指定の資料と対応するか確かめたい。 | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [inspect_implementation_profile](evidence.md#inspect_implementation_profile) | 他のアプリがどの機能に対応すると宣言しているか知りたい。 | プロファイルとローカル参照を読んで、候補になる機能を調べられる。 |
| [inspect_implementation_profile_evidence](evidence.md#inspect_implementation_profile_evidence) | 対応宣言を支える根拠の構造や参照を確認したい。 | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [inspect_packaged_observation_availability](evidence.md#inspect_packaged_observation_availability) | 再現性の観測に使われた素材がそろっているか確認したい。 | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [MigratedReproducibilitySubject](migrate.md#migratedreproducibilitysubject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。 | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [OstfpMigrationEvidence](migrate.md#ostfpmigrationevidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceBinding](migrate.md#ostfpmigrationevidencebinding) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceExtraction](migrate.md#ostfpmigrationevidenceextraction) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceResource](migrate.md#ostfpmigrationevidenceresource) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [PCM_WAVE_S16LE_DECODER](evidence.md#pcm_wave_s16le_decoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [PCM_WAVE_S24LE_DECODER](evidence.md#pcm_wave_s24le_decoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) | 2つの録音を比較できない理由を表示したい | サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。 |
| [recompute_implementation_observation_equality](evidence.md#recompute_implementation_observation_equality) | 再現性レポートの一致判定を実データで追試したい。 | 検証した参照先を使い、対象の一致条件を評価できる。 |
| [recompute_implementation_observation_pcm](evidence.md#recompute_implementation_observation_pcm) | 異なるビット深度の録音にどれだけ差があるか調べたい | 16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。 |
| [recompute_packaged_observation](evidence.md#recompute_packaged_observation) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい。 | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [record_packaged_equality_observation](evidence.md#record_packaged_equality_observation) | ローカル素材の一致を検証し、今回の観測として記録したい。 | 固定版の対応条件について比較を実行し、その結果を記録できる。 |
| [replace_candidate_package_title_and_reissue_evidence](archive.md#replace_candidate_package_title_and_reissue_evidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replace_draft_package_title_and_reissue_evidence](archive.md#replace_draft_package_title_and_reissue_evidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replace_draft_score_title_and_reissue_evidence](archive.md#replace_draft_score_title_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [select_offer](evidence.md#select_offer) | 必要な操作と条件に合う実装を選びたい。 | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [set_draft_score_subtitle_and_reissue_evidence](archive.md#set_draft_score_subtitle_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [validate_reproducibility_graph](evidence.md#validate_reproducibility_graph) | 対応宣言を支える根拠の構造や参照を確認したい。 | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [verify_draft_evidence](evidence.md#verify_draft_evidence) | 外部から渡された根拠が指定の資料と対応するか確かめたい。 | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [verify_implementation_observation_bindings](evidence.md#verify_implementation_observation_bindings) | 再現性の観測に使われた素材がそろっているか確認したい。 | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [verify_packaged_pcm_audit](evidence.md#verify_packaged_pcm_audit) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_packaged_pcm_audit_origins](evidence.md#verify_packaged_pcm_audit_origins) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_pcm_audit_record](evidence.md#verify_pcm_audit_record) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。 | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |
| [verify_pcm_audit_scope](evidence.md#verify_pcm_audit_scope) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。 | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |

<a id="sdk-utilities"></a>
### SDK共通機能

[全体図での位置](../../../../../OVERVIEW.ja.md#sdk)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [ByteSequence](bytes.md#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [Diagnostic](bytes.md#diagnostic) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [identify_bytes](bytes.md#identify_bytes) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [SDK_VERSION](bytes.md#sdk_version) | 配布パッケージを正しく導入できたか確認したい。 | 実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。 |
| [SdkError](bytes.md#sdkerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |

<a id="公開名一覧--az"></a>
## 公開名一覧

| API | 使う場面 | 得られるもの |
|---|---|---|
| [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) | 既存の制作セッションにホストの拡張設定を新規保存したい。 | 対応するProduction文書に拡張を追加したパッケージを得られる。 |
| [add_core_subtitle](score.md#add_core_subtitle) | 副題が未設定の譜面に副題を付けたい。 | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) | 副題が未設定の譜面に副題を付けたい。 | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) | DSPの代替レンダーを用いる生成候補を採用したい。 | 代替素材とその結び付きを確認して、対応する採用処理を進められる。 |
| [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) | 確認した生成候補をプロジェクトに採用したい。 | 採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。 |
| [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) | 古いレンダーを検査済み候補に差し替えたい。 | 対応するレンダー交換の採用状態を得られる。 |
| [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [AiConnectionManager](generation.md#aiconnectionmanager) | DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい | 接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。 |
| [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) | 現在のプロジェクトに戻れるチェックポイントを残したい。 | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [append_candidate_history_snapshot_and_reissue_evidence](archive.md#append_candidate_history_snapshot_and_reissue_evidence) | 現在のプロジェクトに戻れるチェックポイントを残したい。 | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [ArtifactIdentity](bytes.md#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [assemble_efficient_blob](exchange.md#assemble_efficient_blob) | 分割転送した素材を受信側で復元したい。 | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) | 別ホストでプラグインの保存状態を復元する前に条件を調べたい | 元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。 |
| [attach_baseline_generation_context](generation.md#attach_baseline_generation_context) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [attach_draft_package_evidence](archive.md#attach_draft_package_evidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [attach_draft_session_snapshot](sessions.md#attach_draft_session_snapshot) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [author_baseline_generation_context](generation.md#author_baseline_generation_context) | 5.4の生成サービスに、今回の入力曲を明示したい。 | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session) | 5.4の参加者に共通の譜面でセッションを準備したい。 | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [author_draft_evidence](evidence.md#author_draft_evidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [author_draft_generation_request](generation.md#author_draft_generation_request) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [author_draft_session_snapshot](sessions.md#author_draft_session_snapshot) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [author_migrated_generation_context](migrate.md#author_migrated_generation_context) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [author_migrated_generation_request](migrate.md#author_migrated_generation_request) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。 | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [BaselineActiveGenerationContextDiagnostic](generation.md#baselineactivegenerationcontextdiagnostic) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineActiveGenerationContextValidation](generation.md#baselineactivegenerationcontextvalidation) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineAudioRenderProjectionValidation](migrate.md#baselineaudiorenderprojectionvalidation) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselineAudioRenderProjectionVerification](migrate.md#baselineaudiorenderprojectionverification) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselineGenerationContext](generation.md#baselinegenerationcontext) | 5.4の生成サービスに、今回の入力曲を明示したい。 | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [BaselineGenerationContextAttachment](generation.md#baselinegenerationcontextattachment) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [BaselinePreparedSession](sessions.md#baselinepreparedsession) | 5.4の参加者に共通の譜面でセッションを準備したい。 | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [BaselinePreparedSessionProjectionVerification](migrate.md#baselinepreparedsessionprojectionverification) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [BaselineProjectionProvenance](migrate.md#baselineprojectionprovenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [BassCandidate](generation.md#basscandidate) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassCoreOutput](generation.md#basscoreoutput) | ベースを反映したCoreと原本を検査したい | 原本、変更後のCore、検査結果、照合済み候補を得る。 |
| [BassGeneratedNote](generation.md#bassgeneratednote) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGenerationContext](generation.md#bassgenerationcontext) | 外部Providerに選べるベース音を渡したい | 元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。 |
| [BassGenerationRequest](generation.md#bassgenerationrequest) | ベースを入れる位置とルート音を指定したい | 既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。 |
| [BassProvider](generation.md#bassprovider) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [BassProviderResult](generation.md#bassproviderresult) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) | パッケージに未束縛の元のWAVを再び利用できるようにしたい | 元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。 |
| [BoundInventoryInspection](exchange.md#boundinventoryinspection) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [ByteSequence](bytes.md#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [CandidateAudioCompRenderReference](archive.md#candidateaudiocomprenderreference) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [CandidateAudioCompSelectionInspection](archive.md#candidateaudiocompselectioninspection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [CandidateAudioRenderMigrationVerification](migrate.md#candidateaudiorendermigrationverification) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [CandidateGenerationInput](generation.md#candidategenerationinput) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [CandidateOstfpMigration](migrate.md#candidateostfpmigration) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [CandidateRenderDependency](generation.md#candidaterenderdependency) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) | 変更を採用する前に必要な素材がそろっているか知りたい。 | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [check_implementation_offer](evidence.md#check_implementation_offer) | 必要な操作と条件に合う実装を選びたい。 | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) | 指定したVisitをTake Groupの既定のCompに戻したい | Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。 |
| [collapse_to_lite](migrate.md#collapse_to_lite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [commit_baseline_session_state_event](sessions.md#commit_baseline_session_state_event) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) | サービスから返す生成候補をジョブに記録したい。 | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state) | 生成サービスで進捗や終了状態を確定したい。 | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) | 生成サービス側で受け付けた依頼を記録したい。 | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [compare_candidate_frame_duration_limit](generation.md#compare_candidate_frame_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compare_candidate_source_duration_limit](generation.md#compare_candidate_source_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compare_draft_visit_duration_limit](generation.md#compare_draft_visit_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [ConversionResult](migrate.md#conversionresult) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_core_to_lite](migrate.md#convert_core_to_lite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_lite_to_core](migrate.md#convert_lite_to_core) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) | パッケージの譜面をLiteで渡せるか調べたい。 | ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。 |
| [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) | OSTFPからLiteへの変換で残せない要素を確認したい | 変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。 |
| [CoreInspection](score.md#coreinspection) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい。 | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [CoreInterchangeInspection](score.md#coreinterchangeinspection) | 譜面に記録された外部形式の元資料と対象を確認したい。 | 元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。 |
| [CoreLyricWindow](score.md#corelyricwindow) | 選んだ歌唱区間を歌詞付きで別のエディターに渡したい | 歌詞のないノートも含む音列、対応グループ、ユニットIDから文字列を引く辞書を得られる。 |
| [CoreMeterPoint](score.md#coremeterpoint) | 拍子と拍のグループを表示したい | 元のTick、拍子、保存された拍グループを得られる。 |
| [CoreMigrationSource](score.md#coremigrationsource) | 旧版Scoreを移行する前に何が引っかかるか知りたい。 | 原本、版、素材宣言、移行を妨げる項目を確認できる。 |
| [CoreNotePlacement](score.md#corenoteplacement) | 音高と曲全体での開始・終了位置を指定したい | MIDI音高と整数Source Tickの範囲とノートIDを指定する。 |
| [CoreResourceStructureDiagnostic](score.md#coreresourcestructurediagnostic) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。 | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [CoreResourceStructureInspection](score.md#coreresourcestructureinspection) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。 | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [CoreSongReferenceInspection](score.md#coresongreferenceinspection) | 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。 | 検査対象のSong参照が解決するかを確認できる。 |
| [CoreSourceFramePosition](archive.md#coresourceframeposition) | 音声のイベントが半フレームの前後どちらに置かれたか知りたい | Source Tickと既約分数を保持し、ちょうど半フレームなら偶数側の整数位置を返す。 |
| [CoreSourceTickPosition](archive.md#coresourcetickposition) | 音声イベントがスコアのどのTickの間にあるか確認したい | 音声フレーム番号とSource Tickを分子と分母の文字列で受け取る。 |
| [CoreSpecialTrackReferenceInspection](score.md#corespecialtrackreferenceinspection) | 専用トラックを開く前に、その参照先を確かめたい。 | 専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。 |
| [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [CoreTakeGroupInspection](score.md#coretakegroupinspection) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [CoreTempoMeterMap](score.md#coretempometermap) | テンポ点と拍子点を同じ時間軸で一覧したい | PPQと独立した2つのマップ、小節起点と長さを得られる。 |
| [CoreTempoPoint](score.md#coretempopoint) | 保存したテンポ点のBPMを誤差なく取得したい | 元のTickと四分音符BPMの既約分数を得られる。 |
| [CoreTitleEditPreview](score.md#coretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [CoreVisitNote](score.md#corevisitnote) | 同じ元ノートの複数の演奏をピアノロール上で区別したい | Visit IDと演奏位置で各出現を区別し、noteから元クリップ・元ノートIDと編集前の区間をたどれる。 |
| [CoreVocalReferenceInspection](score.md#corevocalreferenceinspection) | 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。 | 検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。 |
| [CoreWindowAlignment](score.md#corewindowalignment) | ひとつの音節を複数音で歌う場所を表示したい | 区間外の音も含む元のノートID列と歌詞ユニットID列、指定があれば声部IDを得られる。 |
| [CoreWindowMidiEvent](score.md#corewindowmidievent) | 同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい。 | スコア上の位置、クリップからの位置、その種類の生値、記録があればチャンネル・順序・対象ノートIDを読める。 |
| [CoreWindowNote](score.md#corewindownote) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [CoreWindowPhoneme](score.md#corewindowphoneme) | 作者が記録した音素を、別のエディターへ時刻付きで渡したい。 | 記号と表記体系、ユニットID、任意のノートID、時刻、同時刻に指定された順序を読める。 |
| [correlate_generation_candidate](generation.md#correlate_generation_candidate) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [correlate_generation_offer](generation.md#correlate_generation_offer) | あるサービスの提示条件が依頼内容と対応するか確かめたい。 | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) | 共通AI接続から承認済みのGeneration Exchange依頼を送りたい | 固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。 |
| [describe_capabilities](evidence.md#describe_capabilities) | SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。 | この言語実装が宣言する対応操作と条件をUTF-8で取得できる。 |
| [Diagnostic](bytes.md#diagnostic) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](tools.md#draft_vst3_tool_discovery_id) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [DraftAdoptionCheckpoint](generation.md#draftadoptioncheckpoint) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioModelValidation](archive.md#draftaudiomodelvalidation) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationValidation](migrate.md#draftaudiorendermigrationvalidation) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationVerification](migrate.md#draftaudiorendermigrationverification) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceInspection](migrate.md#draftaudiorenderprovenanceinspection) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftBoundTrackFreeze](archive.md#draftboundtrackfreeze) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftCandidateRenderDependencies](generation.md#draftcandidaterenderdependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [DraftCandidateRenderReplacementVerification](generation.md#draftcandidaterenderreplacementverification) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) | 差し替えた候補のレポートを再発行できない原因を調べたい。 | 再発行を妨げたエラーを呼び出し側で区別して扱える。 |
| [DraftClipVelocityEdit](tools.md#draftclipvelocityedit) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [DraftCoreBaselineProjection](migrate.md#draftcorebaselineprojection) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [DraftCoreNoteSplitOutput](tools.md#draftcorenotesplitoutput) | ノート分割を保存する前に、元の単体譜面と編集後の譜面を比較したい。 | 分割前の原本、分割後の出力、読み直した検査結果を参照できる。 |
| [DraftCoreVelocityOutput](tools.md#draftcorevelocityoutput) | 強弱を変えた単体譜面を保存する前に変更結果を確認したい。 | 原本と更新後のバイト、および更新後の譜面の検査結果を参照できる。 |
| [DraftDspFallbackReplacement](audio.md#draftdspfallbackreplacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |
| [DraftEvidenceVerification](evidence.md#draftevidenceverification) | 外部から渡された根拠が指定の資料と対応するか確かめたい。 | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [DraftGenerationArtifacts](generation.md#draftgenerationartifacts) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationCandidate](generation.md#draftgenerationcandidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationOutcomeVerification](generation.md#draftgenerationoutcomeverification) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [DraftGenerationRequestVerification](generation.md#draftgenerationrequestverification) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [DraftGlobalMixBatchPreview](tools.md#draftglobalmixbatchpreview) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [DraftGlobalMixInventory](tools.md#draftglobalmixinventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [DraftGlobalMixParameterQuery](tools.md#draftglobalmixparameterquery) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftGlobalMixParameterSelection](tools.md#draftglobalmixparameterselection) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftHistoryProjectInspection](migrate.md#drafthistoryprojectinspection) | プロジェクト履歴に入っている5.4資料を開きたい。 | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [DraftHistorySnapshotInspection](migrate.md#drafthistorysnapshotinspection) | 編集直前の草案プロジェクトを履歴から開きたい。 | 対象のスナップショットを指定して、内容を検査できる。 |
| [DraftOstfpBaselineCompanionBlocker](migrate.md#draftostfpbaselinecompanionblocker) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [DraftOstfpBaselineCompanionInspection](migrate.md#draftostfpbaselinecompanioninspection) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [DraftOstfpBaselineProjection](migrate.md#draftostfpbaselineprojection) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [DraftOstfpBlockedCompanion](migrate.md#draftostfpblockedcompanion) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [DraftOstfpBlockedCompanionExtraction](migrate.md#draftostfpblockedcompanionextraction) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSelection](tools.md#draftostfpscaleselection) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSnapshot](tools.md#draftostfpscalesnapshot) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpTrackFreezeInspection](archive.md#draftostfptrackfreezeinspection) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftScaleContext](tools.md#draftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [DraftSessionSnapshotVerification](sessions.md#draftsessionsnapshotverification) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。 | 渡された資料との結び付きを照合できる。 |
| [DraftTimeMapEvaluation](score.md#drafttimemapevaluation) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [DraftToolParameter](tools.md#drafttoolparameter) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterBlock](tools.md#drafttoolparameterblock) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftToolParameterCatalog](tools.md#drafttoolparametercatalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterDecision](tools.md#drafttoolparameterdecision) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftTrackFreezeInspection](archive.md#drafttrackfreezeinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeRecordInspection](archive.md#drafttrackfreezerecordinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeStaging](archive.md#drafttrackfreezestaging) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [DraftTrackUnfreezeAllStaging](archive.md#drafttrackunfreezeallstaging) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [DraftTrackUnfreezeStaging](archive.md#drafttrackunfreezestaging) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [DraftVelocityChange](tools.md#draftvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [EditionOstfpValidationReport](archive.md#editionostfpvalidationreport) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
| [EfficientBlobChunk](exchange.md#efficientblobchunk) | 分割して届いた素材の断片を点検したい。 | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [EfficientBlobRequest](exchange.md#efficientblobrequest) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい。 | Blob要求に基づき、送信対象の範囲を決められる。 |
| [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCommitHost](exchange.md#efficientcommithost) | 複数の編集要求に対しホスト側で進捗と確定を管理したい。 | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [EfficientCommitReceipt](exchange.md#efficientcommitreceipt) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientCommitRequest](exchange.md#efficientcommitrequest) | 編集案を確定するよう要求されたホストで内容を点検したい。 | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [EfficientCommitResult](exchange.md#efficientcommitresult) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientFragmentRequest](exchange.md#efficientfragmentrequest) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [EfficientFragmentResponse](exchange.md#efficientfragmentresponse) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [EfficientInventoryRequest](exchange.md#efficientinventoryrequest) | 共同制作の相手がどの目録を求めているか読みたい。 | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [EfficientProposalInspection](exchange.md#efficientproposalinspection) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [EfficientProposalResources](exchange.md#efficientproposalresources) | 変更を採用する前に必要な素材がそろっているか知りたい。 | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientProposalStatus](exchange.md#efficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [EfficientStatusDiagnostic](exchange.md#efficientstatusdiagnostic) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [EfficientTransactionRequest](exchange.md#efficienttransactionrequest) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionStore](exchange.md#efficienttransactionstore) | 複数の編集要求に対しホスト側で進捗と確定を管理したい。 | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [encode_draft_scale_context](tools.md#encode_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [expand_lite](migrate.md#expand_lite) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [expand_lite_bytes](migrate.md#expand_lite_bytes) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [export_notation_multi_measure_rests](score.md#export_notation_multi_measure_rests) | 長休符の表示を保てるか確認して書き出したい | 移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。 |
| [ExternalOstfSession](sessions.md#externalostfsession) | OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい | 許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。 |
| [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original) | 取り込み時に保存した外部形式の原本を取り出したい。 | 指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。 |
| [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions) | 移行後に人のレビューが必要な付随資料を保管したい。 | 参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。 |
| [FragmentSelector](exchange.md#fragmentselector) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [FullProjectInventory](exchange.md#fullprojectinventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [generate_bass](generation.md#generate_bass) | 選んだクリップに1小節のベースを提案したい | 指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。 |
| [generate_harmony](generation.md#generate_harmony) | 空いている4小節にオフラインでコード進行を提案したい | 明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。 |
| [generate_melody](generation.md#generate_melody) | 既存の空のクリップに1小節分のメロディーを提案したい | 指定したコードと音域から四分音符4つの候補を受け取る。 |
| [generate_phrase](generation.md#generate_phrase) | 1小節に3パートをまとめて提案したい | 同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。 |
| [generate_rhythm](generation.md#generate_rhythm) | 選んだドラムキットで1小節のビートを作りたい | キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。 |
| [GenerationCancellationReply](generation.md#generationcancellationreply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [GenerationCandidateBinding](generation.md#generationcandidatebinding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [GenerationCandidateCorrelation](generation.md#generationcandidatecorrelation) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationCapabilities](generation.md#generationcapabilities) | どの生成サービスへ依頼を送れるか判断したい。 | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [GenerationClientJob](generation.md#generationclientjob) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationDiagnosticNotice](generation.md#generationdiagnosticnotice) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationJobHistory](generation.md#generationjobhistory) | ジョブでいつどの状態に移ったかを調べたい。 | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [GenerationJobProgress](generation.md#generationjobprogress) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationJobSnapshot](generation.md#generationjobsnapshot) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationJobUpdate](generation.md#generationjobupdate) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationOfferCorrelation](generation.md#generationoffercorrelation) | あるサービスの提示条件が依頼内容と対応するか確かめたい。 | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection) | 生成交換で参照されたプロジェクト資料を確認したい。 | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [GenerationProviderCandidateResult](generation.md#generationprovidercandidateresult) | サービスから返す生成候補をジョブに記録したい。 | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [GenerationProviderCheckpoint](generation.md#generationprovidercheckpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [GenerationProviderJob](generation.md#generationproviderjob) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationProviderJobStateResult](generation.md#generationproviderjobstateresult) | 生成サービスで進捗や終了状態を確定したい。 | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [GenerationProviderSubmitResult](generation.md#generationprovidersubmitresult) | 生成サービス側で受け付けた依頼を記録したい。 | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [GenerationStatusReply](generation.md#generationstatusreply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [GenerationSubmission](generation.md#generationsubmission) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [GenerationSubmissionDecision](generation.md#generationsubmissiondecision) | 同じ生成依頼が再送された場合に受付の扱いを決めたい。 | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [GenerationSubmissionLedger](generation.md#generationsubmissionledger) | 同じ生成依頼が再送された場合に受付の扱いを決めたい。 | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [GenerationSubmitBinding](generation.md#generationsubmitbinding) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [HarmonyCandidate](generation.md#harmonycandidate) | 曲を変える前に提案コードを確認したい | 明示された元スコアと依頼に対応するコード候補を取得する。 |
| [HarmonyCoreOutput](generation.md#harmonycoreoutput) | 変更前と変更後のスコアを確認したい | 元のバイト、和声追加後のバイト、読込結果と候補を取得する。 |
| [HarmonyGeneratedChord](generation.md#harmonygeneratedchord) | 候補のコード名と保存される位置を表示したい | Core形式と同じID、開始位置、長さ、ルートと音程を読む。 |
| [HarmonyGenerationContext](generation.md#harmonygenerationcontext) | Providerが依頼された調と拍子、小節位置、終止形を確認したい。 | 元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。 |
| [HarmonyGenerationRequest](generation.md#harmonygenerationrequest) | 生成する調、開始位置、保護区間と終止形を指定したい | 長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。 |
| [HarmonyProvider](generation.md#harmonyprovider) | 音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい | 共通の入力から4小節の度数候補を返す関数を差し替えられる。 |
| [HarmonyProviderResult](generation.md#harmonyproviderresult) | 候補を作ったエンジンとコードの度数を示したい | エンジンID・版・小節順の4つの度数を渡す。 |
| [HistoricalGenerationCandidate](migrate.md#historicalgenerationcandidate) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationContext](migrate.md#historicalgenerationcontext) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationRequest](migrate.md#historicalgenerationrequest) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [identify_bytes](bytes.md#identify_bytes) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [initialize_baseline_session_history](sessions.md#initialize_baseline_session_history) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [initialize_draft_adoption](generation.md#initialize_draft_adoption) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [insert_ostfp_device_automation_point](archive.md#insert_ostfp_device_automation_point) | 空いているSource Tickにデバイスのステップオートメーション点を追加したい。 | 元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。 |
| [inspect_baseline_session_state_event](sessions.md#inspect_baseline_session_state_event) | 参加者から届いた状態変更を受理できるか判断したい。 | ホストが保持するリビジョンと0.7版のイベントを照合できる。 |
| [inspect_bound_inventory](exchange.md#inspect_bound_inventory) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspect_core](score.md#inspect_core) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい。 | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [inspect_core_migration_source](score.md#inspect_core_migration_source) | 旧版Scoreを移行する前に何が引っかかるか知りたい。 | 原本、版、素材宣言、移行を妨げる項目を確認できる。 |
| [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [inspect_draft_core_comp_note_links](tools.md#inspect_draft_core_comp_note_links) | Compのどの出力ノートが元テイクのノートに由来するか追いたい。 | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [inspect_draft_history_project](migrate.md#inspect_draft_history_project) | プロジェクト履歴に入っている5.4資料を開きたい。 | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) | 編集直前の草案プロジェクトを履歴から開きたい。 | 対象のスナップショットを指定して、内容を検査できる。 |
| [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [inspect_draft_track_freezes](archive.md#inspect_draft_track_freezes) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspect_edition_ostfp](archive.md#inspect_edition_ostfp) | 正式版の6.0プロジェクトを、関連文書を含めて開きたい。 | Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。 |
| [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) | 分割して届いた素材の断片を点検したい。 | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい。 | Blob要求に基づき、送信対象の範囲を決められる。 |
| [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) | 編集案を確定するよう要求されたホストで内容を点検したい。 | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request) | 共同制作の相手がどの目録を求めているか読みたい。 | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) | プロジェクトの目録を受け取った側で対象を確認したい。 | 応答に宣言された転送対象を取得し、素材の取得に進める。 |
| [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [inspect_generation_capabilities](generation.md#inspect_generation_capabilities) | どの生成サービスへ依頼を送れるか判断したい。 | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [inspect_generation_client_job](generation.md#inspect_generation_client_job) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [inspect_generation_job_history](generation.md#inspect_generation_job_history) | ジョブでいつどの状態に移ったかを調べたい。 | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [inspect_generation_job_state](generation.md#inspect_generation_job_state) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) | 生成交換で参照されたプロジェクト資料を確認したい。 | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [inspect_generation_status_reply](generation.md#inspect_generation_status_reply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspect_generation_submission](generation.md#inspect_generation_submission) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [inspect_generation_submit_binding](generation.md#inspect_generation_submit_binding) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [inspect_implementation_profile](evidence.md#inspect_implementation_profile) | 他のアプリがどの機能に対応すると宣言しているか知りたい。 | プロファイルとローカル参照を読んで、候補になる機能を調べられる。 |
| [inspect_implementation_profile_evidence](evidence.md#inspect_implementation_profile_evidence) | 対応宣言を支える根拠の構造や参照を確認したい。 | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [inspect_migrated_generation_lineage](migrate.md#inspect_migrated_generation_lineage) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [inspect_native_core_candidate](score.md#inspect_native_core_candidate) | 6.0.0の単体Scoreを版指定で読みたい。 | 6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。 |
| [inspect_native_core_draft](score.md#inspect_native_core_draft) | 初期の実験版Coreを開きたい。 | 草案の識別子に対応する読取経路で、原本と譜面概要を得られる。 |
| [inspect_native_ostfp_candidate](archive.md#inspect_native_ostfp_candidate) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい。 | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspect_native_ostfp_draft](archive.md#inspect_native_ostfp_draft) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい。 | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspect_ostfp](archive.md#inspect_ostfp) | プロジェクト内の譜面と素材をたどりたい。 | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspect_ostfp_host_inventory](archive.md#inspect_ostfp_host_inventory) | 読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。 | 受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。 |
| [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) | 旧版プロジェクトを移行してよいか事前に調べたい。 | 譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。 |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) | ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい | OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。 |
| [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [inspect_packaged_observation_availability](evidence.md#inspect_packaged_observation_availability) | 再現性の観測に使われた素材がそろっているか確認したい。 | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [inspect_score_performance_plan_route](sessions.md#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [inspect_supplied_ostfp_external_asset](archive.md#inspect_supplied_ostfp_external_asset) | 別途入手した音素材がプロジェクトの求めるファイルか確認したい。 | ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。 |
| [interpret_expression_velocity](audio.md#interpret_expression_velocity) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [InventoryBindingEvidence](exchange.md#inventorybindingevidence) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [InventoryMember](exchange.md#inventorymember) | 転送リストの各素材について何を用意するか決めたい。 | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [InventoryMemberAvailability](exchange.md#inventorymemberavailability) | 転送リストの各素材について何を用意するか決めたい。 | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [LiteCollapseError](migrate.md#litecollapseerror) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseIssue](migrate.md#litecollapseissue) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseReason](migrate.md#litecollapsereason) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteConversionLocations](migrate.md#liteconversionlocations) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteCoreConversion](migrate.md#litecoreconversion) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteExpansion](migrate.md#liteexpansion) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [LiteOmittedSongField](migrate.md#liteomittedsongfield) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [LiteWindowNote](migrate.md#litewindownote) | Liteファイルで、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) | 大きな素材の必要箇所だけを送信したい。 | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [make_efficient_commit_result](exchange.md#make_efficient_commit_result) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [make_efficient_proposal](exchange.md#make_efficient_proposal) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [make_full_project_inventory](exchange.md#make_full_project_inventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [matches_migration_history_member](migrate.md#matches_migration_history_member) | 取り出した履歴ファイルが記録どおりの原本か確かめたい。 | 宣言された識別情報と実際のバイト列との一致を判定できる。 |
| [materialize_bass_candidate](generation.md#materialize_bass_candidate) | ベースの候補を照合して別のCoreを作りたい | 元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。 |
| [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) | コード候補を元のスコアと照合し、確認用のCoreを作りたい | 対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。 |
| [materialize_melody_candidate](generation.md#materialize_melody_candidate) | メロディーの候補を照合して確認用のCoreを作りたい | 元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。 |
| [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate) | 既存プロジェクトにコード候補を反映した別のOSTFPを作りたい | OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。 |
| [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate) | メロディー候補を既存プロジェクトのクリップに反映したい | 元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) | 3パートのフレーズを一度に既存プロジェクトへ反映したい | 元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materialize_phrase_candidate](generation.md#materialize_phrase_candidate) | 確認した3パートを一度にスコアへ反映したい | すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。 |
| [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate) | ビート候補を照合し指定クリップに反映したい | 元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。 |
| [MelodyCandidate](generation.md#melodycandidate) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyCoreOutput](generation.md#melodycoreoutput) | メロディー適用結果と元Coreを両方参照したい | 入力、変更後のCore、読込結果と検証済み候補を得る。 |
| [MelodyGeneratedNote](generation.md#melodygeneratednote) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyGenerationContext](generation.md#melodygenerationcontext) | Providerに元バイトと使える音高を示したい | 位置と許可された3音、PPQ、元Coreの識別が渡る。 |
| [MelodyGenerationRequest](generation.md#melodygenerationrequest) | メロディーを入れるクリップ、位置、音域を指定したい | トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。 |
| [MelodyProvider](generation.md#melodyprovider) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [MelodyProviderResult](generation.md#melodyproviderresult) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) | 5.4の単体譜面を6.0草案の対応形式へ移したい。 | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [migrate_core_with_supplied_resources](migrate.md#migrate_core_with_supplied_resources) | 旧版のスコアと手元の録音を一緒に移行したい | すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。 |
| [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft) | 5.4プロジェクトから草案形式のパッケージを作りたい。 | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [MigratedGenerationContext](migrate.md#migratedgenerationcontext) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [MigratedGenerationRequest](migrate.md#migratedgenerationrequest) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [MigratedReproducibilitySubject](migrate.md#migratedreproducibilitysubject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。 | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [MusicalSnapshotProjection](generation.md#musicalsnapshotprojection) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [MusicXmlInitialTempoPreview](migrate.md#musicxmlinitialtempopreview) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [MusicXmlOstfpRepeatPreview](migrate.md#musicxmlostfprepeatpreview) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [MusicXmlRepeatPreview](migrate.md#musicxmlrepeatpreview) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [MusicXmlTempoError](migrate.md#musicxmltempoerror) | MusicXMLのテンポ取り込みが失敗した理由を特定したい | コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。 |
| [NativeCoreMigration](migrate.md#nativecoremigration) | 5.4の単体譜面を6.0草案の対応形式へ移したい。 | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [NativeHistoryEntry](score.md#nativehistoryentry) | パッケージに残された変更履歴を検査したい。 | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |
| [NativeHistoryValidation](score.md#nativehistoryvalidation) | パッケージに残された変更履歴を検査したい。 | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |
| [NativeOstfpMigration](migrate.md#nativeostfpmigration) | 5.4プロジェクトから草案形式のパッケージを作りたい。 | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [NativeOstfpMigrationPlan](migrate.md#nativeostfpmigrationplan) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。 | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [negotiate_draft_tool](tools.md#negotiate_draft_tool) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [open_project](archive.md#open_project) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。 | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。 | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioTakeGroupValidation](archive.md#ostfpaudiotakegroupvalidation) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [OstfpAudioVisitGroup](archive.md#ostfpaudiovisitgroup) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAutomationValue](archive.md#ostfpautomationvalue) | 再生カーソルの位置でどのパラメーター値を使うか表示したい。 | レーン、制御先、値の出典と評価値を対応付けて扱える。 |
| [OstfpCoreResourceStructureDiagnostic](archive.md#ostfpcoreresourcestructurediagnostic) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [OstfpCoreResourceStructureInspection](archive.md#ostfpcoreresourcestructureinspection) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [OstfpDocumentBytes](archive.md#ostfpdocumentbytes) | パッケージから特定のScoreや付属文書を原本のまま取り出したい。 | 宣言パスとダイジェストを照合した対象文書のバイト列を使える。 |
| [OstfpFitAudioRegionFrame](archive.md#ostfpfitaudioregionframe) | fitリージョンの再生位置を波形のカーソルに対応付けたい | 元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。 |
| [OstfpFitPhase](archive.md#ostfpfitphase) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFixedVisitGate](archive.md#ostfpfixedvisitgate) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFixedVisitMidiEvent](archive.md#ostfpfixedvisitmidievent) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFrameFraction](archive.md#ostfpframefraction) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpGenerationReissuePlan](migrate.md#ostfpgenerationreissueplan) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [OstfpInspection](archive.md#ostfpinspection) | プロジェクト内の譜面と素材をたどりたい。 | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [OstfpInterchangeOriginal](archive.md#ostfpinterchangeoriginal) | 取り込み時に保存した外部形式の原本を取り出したい。 | 指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。 |
| [OstfpLimits](archive.md#ostfplimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい。 | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection) | 演奏時に手動指定や起動順などの条件でテイクを選びたい。 | ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。 |
| [OstfpManifestAssetStructureInspection](archive.md#ostfpmanifestassetstructureinspection) | 素材一覧と資源束縛を読み込む前に記述ミスを確認したい。 | Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。 |
| [OstfpManifestStructureInspection](archive.md#ostfpmanifeststructureinspection) | Manifest自体の記述を検査したい。 | Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。 |
| [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryState](archive.md#ostfpmidientrystate) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMigrationEvidence](migrate.md#ostfpmigrationevidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceBinding](migrate.md#ostfpmigrationevidencebinding) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceExtraction](migrate.md#ostfpmigrationevidenceextraction) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceResource](migrate.md#ostfpmigrationevidenceresource) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationSource](archive.md#ostfpmigrationsource) | 旧版プロジェクトを移行してよいか事前に調べたい。 | 譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。 |
| [OstfpNativeAudioRegionPlacement](archive.md#ostfpnativeaudioregionplacement) | 保存したリージョンを元の素材と正確な時刻に配置したい | 参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。 |
| [OstfpNativePhase](archive.md#ostfpnativephase) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpNativeSidechainBindingStatus](archive.md#ostfpnativesidechainbindingstatus) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeSidechainPort](archive.md#ostfpnativesidechainport) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection) | 保存済みのプラグイン状態を復元するのに必要な素材を探したい。 | デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。 |
| [OstfpPlanSourceTick](archive.md#ostfpplansourcetick) | 反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい | Visitと区間を特定し、丸めていないSource Tickを得られる。 |
| [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。 | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。 | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackDeviceState](archive.md#ostfpplaybackdevicestate) | ミキサーのエフェクト列を保存時の順番と状態で表示したい。 | 各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。 |
| [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。 | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackNativeState](archive.md#ostfpplaybacknativestate) | 保存済みのプラグイン状態を復元するのに必要な素材を探したい。 | デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。 |
| [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。 | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot) | ミキサーのエフェクト列を保存時の順番と状態で表示したい。 | 各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。 |
| [OstfpProductionHostExtension](archive.md#ostfpproductionhostextension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [OstfpProductionRoute](archive.md#ostfpproductionroute) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionRoutingIssue](archive.md#ostfpproductionroutingissue) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionSidechain](archive.md#ostfpproductionsidechain) | 保存済みのサイドチェーンの信号源とゲイン・パンを取得したい | 接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。 |
| [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい。 | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpResourceStructureInspection](archive.md#ostfpresourcestructureinspection) | 譜面やDSP文書の資源行をまとめて点検したい。 | 対応する文書の資源構造について、文書ごとの問題箇所を取得できる。 |
| [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpSidechainInspection](archive.md#ostfpsidechaininspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。 | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpSoloInspection](archive.md#ostfpsoloinspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。 | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい。 | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpValidationReport](archive.md#ostfpvalidationreport) | プロジェクトを開けない理由を段階別に利用者に示したい。 | ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。 |
| [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditScope](archive.md#ostfpvelocityeditscope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [package_score](archive.md#package_score) | 手元の単体譜面をプロジェクト形式で渡したい。 | 譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。 |
| [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [parse_draft_note_splits](tools.md#parse_draft_note_splits) | 長い1音を複数の打点に変える提案を受け取りたい。 | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [parse_draft_scale_additions](tools.md#parse_draft_scale_additions) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい。 | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [parse_draft_tool_description](tools.md#parse_draft_tool_description) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [PCM_WAVE_S16LE_DECODER](evidence.md#pcm_wave_s16le_decoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [PCM_WAVE_S24LE_DECODER](evidence.md#pcm_wave_s24le_decoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) | 2つの録音を比較できない理由を表示したい | サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。 |
| [PhraseCandidate](generation.md#phrasecandidate) | 反映する前に3つの提案を比べたい | 元のCoreの識別と、パートごとの候補を確認できる。 |
| [PhraseCoreOutput](generation.md#phrasecoreoutput) | 一括反映したCoreと元のデータを確認したい | 保存用のCore、原本、検査結果と照合済みのPhraseを得る。 |
| [PhraseGenerationRequest](generation.md#phrasegenerationrequest) | 同じ小節の3パートの生成対象を設定したい | 異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。 |
| [PhraseProviders](generation.md#phraseproviders) | 1パートだけ生成器を差し替えたい | 必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。 |
| [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。 | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [plan_transport_block](score.md#plan_transport_block) | 停止・シーク・ループを含む再生ブロックの読み出し区間を計算したい | 音声デバイスに依存せず、再生区間と次の位置を取得できます。 |
| [preflight_edition_ostfp](archive.md#preflight_edition_ostfp) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [preflight_portable_dsp_serial](audio.md#preflight_portable_dsp_serial) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [preview_core_title_edit](score.md#preview_core_title_edit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [ProductionWaveEvidenceReview](archive.md#productionwaveevidencereview) | WAV束縛の前に確認済みプロジェクトを履歴へ保存したい | 保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。 |
| [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [project_core_to_lite](migrate.md#project_core_to_lite) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [project_draft_session_lifecycle_to_baseline](sessions.md#project_draft_session_lifecycle_to_baseline) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite) | スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい | 曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。 |
| [project_ostfp_to_score](migrate.md#project_ostfp_to_score) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [ProjectSyncClient](tools.md#projectsyncclient) | Toolの裏側のビューを更新しながら遅延した応答を破棄したい | 最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。 |
| [ProjectSyncHost](tools.md#projectsynchost) | 同じ曲を開いている複数のToolへ確定済みの編集を知らせたい | 購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。 |
| [ProjectSyncSnapshot](tools.md#projectsyncsnapshot) | 表示範囲外の和声などを同じ改訂で読み直したい | 購読IDと改訂に結び付いた読み取り専用のビューを得る。 |
| [ProjectTransferInventory](exchange.md#projecttransferinventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [read_baseline_session_history](sessions.md#read_baseline_session_history) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [read_blob_range](exchange.md#read_blob_range) | 大きな素材の必要箇所だけを送信したい。 | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [read_core_lyric_window](score.md#read_core_lyric_window) | 歌唱エディターで選択したトラックの歌詞をノートに重ねたい | 区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。 |
| [read_core_midi_event_window](score.md#read_core_midi_event_window) | コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい。 | 指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。 |
| [read_core_note_window](score.md#read_core_note_window) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [read_core_phoneme_window](score.md#read_core_phoneme_window) | 歌唱エディターでノートに先行する子音の位置を表示したい。 | 音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。 |
| [read_core_source_frame_positions](archive.md#read_core_source_frame_positions) | テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい | 元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。 |
| [read_core_source_tick_positions](archive.md#read_core_source_tick_positions) | WAVの開始位置からノート候補をスコア上の時刻に合わせたい | 音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。 |
| [read_core_tempo_meter_map](score.md#read_core_tempo_meter_map) | DAWのテンポレーンと拍子マーカーを曲の途中まで表示したい | Coreの全テンポ点と拍子点を元のSource Tickで取得できる。 |
| [read_core_visit_note_window](score.md#read_core_visit_note_window) | 同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい | 演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。 |
| [read_draft_adoption](generation.md#read_draft_adoption) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [read_draft_scale_context](tools.md#read_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [read_generation_provider_submission](generation.md#read_generation_provider_submission) | 提供元が受理した後に失われた生成依頼の応答を確認したい | 認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。 |
| [read_lite_note_window](migrate.md#read_lite_note_window) | Liteファイルで、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [read_notation_multi_measure_rests](score.md#read_notation_multi_measure_rests) | 楽譜に表示する長休符の範囲を取得したい | 長休符の開始小節と終了小節の次の位置を記譜順に返す。 |
| [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes) | パッケージから特定のScoreや付属文書を原本のまま取り出したい。 | 宣言パスとダイジェストを照合した対象文書のバイト列を使える。 |
| [recompute_implementation_observation_equality](evidence.md#recompute_implementation_observation_equality) | 再現性レポートの一致判定を実データで追試したい。 | 検証した参照先を使い、対象の一致条件を評価できる。 |
| [recompute_implementation_observation_pcm](evidence.md#recompute_implementation_observation_pcm) | 異なるビット深度の録音にどれだけ差があるか調べたい | 16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。 |
| [recompute_packaged_observation](evidence.md#recompute_packaged_observation) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい。 | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [reconstruct_efficient_blob_recipe](exchange.md#reconstruct_efficient_blob_recipe) | 分割転送した素材を受信側で復元したい。 | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [record_packaged_equality_observation](evidence.md#record_packaged_equality_observation) | ローカル素材の一致を検証し、今回の観測として記録したい。 | 固定版の対応条件について比較を実行し、その結果を記録できる。 |
| [remove_candidate_production_host_extension](archive.md#remove_candidate_production_host_extension) | プロジェクトから指定したホスト拡張だけを外したい。 | 一意に特定した拡張を取り除いたパッケージを得られる。 |
| [remove_core_subtitle](score.md#remove_core_subtitle) | 保存済みの副題を取り除きたい。 | 副題のフィールドを削除した出力を得られる。 |
| [remove_ostfp_device_automation_point](archive.md#remove_ostfp_device_automation_point) | デバイスのステップオートメーション点を1点削除したい。 | 元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。 |
| [remove_ostfp_score_subtitle](archive.md#remove_ostfp_score_subtitle) | 保存済みの副題を取り除きたい。 | 副題のフィールドを削除した出力を得られる。 |
| [render_portable_dsp_serial](audio.md#render_portable_dsp_serial) | 保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい | サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。 |
| [replace_candidate_core_title](score.md#replace_candidate_core_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_candidate_package_title_and_reissue_evidence](archive.md#replace_candidate_package_title_and_reissue_evidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replace_candidate_production_host_extension](archive.md#replace_candidate_production_host_extension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [replace_candidate_score_title](archive.md#replace_candidate_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_core_subtitle](score.md#replace_core_subtitle) | 保存済みの副題を新しい表記に直したい。 | 対象の副題を置き換えた出力を得られる。 |
| [replace_core_title](score.md#replace_core_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_draft_package_title_and_reissue_evidence](archive.md#replace_draft_package_title_and_reissue_evidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replace_draft_score_title_and_reissue_evidence](archive.md#replace_draft_score_title_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [replace_minimal_ostfp_score_title](archive.md#replace_minimal_ostfp_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_ostfp_device_automation_point](archive.md#replace_ostfp_device_automation_point) | デバイスの保存済みステップオートメーションを1点編集したい。 | 元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。 |
| [replace_ostfp_plugin_state](archive.md#replace_ostfp_plugin_state) | 既存のプラグインスロットに編集後の状態を保存したい。 | 元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。 |
| [replace_ostfp_score_subtitle](archive.md#replace_ostfp_score_subtitle) | 保存済みの副題を新しい表記に直したい。 | 対象の副題を置き換えた出力を得られる。 |
| [replace_ostfp_score_title](archive.md#replace_ostfp_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_ostfp_sidechain_gain](archive.md#replace_ostfp_sidechain_gain) | コンプレッサーなどの検出入力に送る静的なゲインを保存したい | 元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。 |
| [resolve_draft_core_comp_output_notes](tools.md#resolve_draft_core_comp_output_notes) | Compのどの出力ノートが元テイクのノートに由来するか追いたい。 | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [resolve_draft_core_velocity_comp_spans](tools.md#resolve_draft_core_velocity_comp_spans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolve_draft_velocity_comp_spans](tools.md#resolve_draft_velocity_comp_spans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolve_draft_velocity_owner_notes](tools.md#resolve_draft_velocity_owner_notes) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolve_draft_velocity_owner_spans](tools.md#resolve_draft_velocity_owner_spans) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolve_draft_velocity_scope](tools.md#resolve_draft_velocity_scope) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [resolve_draft_velocity_target_range](tools.md#resolve_draft_velocity_target_range) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) | 断片要求に対し、手元の資料から該当部分を探したい。 | セレクターで参照された部分を解決し、応答を用意する材料にできる。 |
| [respond_generation_provider_job](generation.md#respond_generation_provider_job) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) | 過去の編集時点のプロジェクトを取り出したい。 | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) | 過去の編集時点のプロジェクトを取り出したい。 | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restore_draft_migration_source](migrate.md#restore_draft_migration_source) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk) | 転送されたチャンクの内容をバイト列として利用したい。 | 受け取った断片からデータを取り出して再構成に回せる。 |
| [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [RestoredDraftMigrationSource](migrate.md#restoreddraftmigrationsource) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [RhythmCandidate](generation.md#rhythmcandidate) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmCoreOutput](generation.md#rhythmcoreoutput) | ドラムの変更前後と照合結果を確認したい | 原本、変更したCore、検査結果、照合済み候補を得る。 |
| [RhythmGeneratedNote](generation.md#rhythmgeneratednote) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGenerationContext](generation.md#rhythmgenerationcontext) | 外部Providerにリズムの範囲と音色を伝えたい | 元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。 |
| [RhythmGenerationRequest](generation.md#rhythmgenerationrequest) | ドラムのクリップ、小節、キットと音色を指定したい | トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。 |
| [RhythmHit](generation.md#rhythmhit) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProvider](generation.md#rhythmprovider) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProviderResult](generation.md#rhythmproviderresult) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [sample_expression_source_lane](audio.md#sample_expression_source_lane) | あるtickで表情カーブが指している値を読みたい | 対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。 |
| [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [ScoreProjection](migrate.md#scoreprojection) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [SDK_VERSION](bytes.md#sdk_version) | 配布パッケージを正しく導入できたか確認したい。 | 実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。 |
| [SdkError](bytes.md#sdkerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [select_offer](evidence.md#select_offer) | 必要な操作と条件に合う実装を選びたい。 | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [set_candidate_core_subtitle](score.md#set_candidate_core_subtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい。 | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [set_candidate_score_subtitle](archive.md#set_candidate_score_subtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい。 | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [set_draft_score_subtitle_and_reissue_evidence](archive.md#set_draft_score_subtitle_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [stage_core_midi_event_values](score.md#stage_core_midi_event_values) | 選んだMIDIイベントの値を画面なしで編集したい |Coreの元データと選択を照合し、変更候補を作成する。|
| [stage_core_note_edits](score.md#stage_core_note_edits) | 選択ノートを同じクリップ内で移動・伸縮・削除したい | 原本の識別子と選択を確認し、保存候補を取得できる。 |
| [stage_core_note_placements](score.md#stage_core_note_placements) | 確認した音高と時刻を空のメロディークリップに保存したい | 対象と原本を照合して重複を拒否しノート配列だけを変更した候補を返す。 |
| [stage_draft_note_splits](tools.md#stage_draft_note_splits) | ノートの分割案にIDを割り当て、確定前に競合を確認したい。 | 元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。 |
| [stage_draft_scale_additions](tools.md#stage_draft_scale_additions) | 既存スケールや別の編集と衝突しないことを確認してから追加したい。 | 改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。 |
| [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [stage_draft_track_rerender](archive.md#stage_draft_track_rerender) | フリーズ中のトラックを新しいレンダー音声に切り替えたい | 古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。 |
| [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) | 確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい | 2つの入力を照合し、省略の許可に従って候補と変換報告を返す。 |
| [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) | 確認済みのMusicXMLの反復をOSTFPに反映したい | 承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。 |
| [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat) | 確認済みのMusicXMLの反復をCoreの再生順に反映したい | 3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。 |
| [stage_notation_beams](score.md#stage_notation_beams) | 拍に合わせて連桁をまとめ、指定した音符の前で分けたい | 声部ごとに連桁と片側の連桁を記録し、演奏を保ったスコア候補を返す。 |
| [stage_notation_courtesy_accidentals](score.md#stage_notation_courtesy_accidentals) | 主音や装飾音に注意喚起の臨時記号を付けたい | 音高を保ち、括弧の種類を指定した注意喚起の臨時記号を記録したスコア候補を返す。 |
| [stage_notation_ending](score.md#stage_notation_ending) | 弱起に合わせて最後の小節を短くし、終止線を引きたい | 演奏ノートを保ち、最後の小節の長さと右側の小節線、クリップと曲の終端を更新したスコア候補を返す。 |
| [stage_notation_grace_notes](score.md#stage_notation_grace_notes) | 主音の前後に装飾音を並べ、斜線と表示音価を指定したい | 主音の演奏位置や長さを保ち、順序付きの装飾音を記録したスコア候補を返す。 |
| [stage_notation_jump](score.md#stage_notation_jump) | 曲頭やセーニョに戻り、フィーネで終えるかコーダへ進みたい | D.C.またはD.S.の記号と戻り先を記録し、反復を含む有限の演奏順序を更新したスコア候補を返す。 |
| [stage_notation_marks](score.md#stage_notation_marks) | 強弱記号やアーティキュレーションを音符に付け、強弱の変化を示したい | 演奏ノートを保ち、音符に結び付けた記号とヘアピンを更新したスコア候補を返す。 |
| [stage_notation_melody](score.md#stage_notation_melody) | 小節をまたぐ旋律を入力して演奏と楽譜を保存したい | 声部別に休符とタイを補い、同じ五線の上下声を別トラックに記録する。各声部で最大8音の和音、付点・複付点、拍ごとの三連符・五連符を指定できる。 |
| [stage_notation_multi_measure_rests](score.md#stage_notation_multi_measure_rests) | 連続する休止小節を長休符にまとめたい | 各小節と再生位置を保ち、長休符の表示範囲を記録したスコア候補を返す。 |
| [stage_notation_phrasing](score.md#stage_notation_phrasing) | スラーでフレーズを示し、トリルやフェルマータを付けたい | 音符のまとまりと装飾・休止記号を更新し、強弱記号や演奏ノートを保ったスコア候補を返す。 |
| [stage_notation_repeats](score.md#stage_notation_repeats) | 反復記号と1番・2番括弧を楽譜に書き、指定した順で演奏したい | 元の音符を複製せず、反復記号と有限の演奏順序を同時に更新したスコア候補を返す。 |
| [stage_notation_rests](score.md#stage_notation_rests) | 声部ごとに休符を分割したり、まとめたりしたい | 再生音符を保ち、指定した位置と音価で休符を配置したスコア候補を返す。 |
| [stage_notation_spelling](score.md#stage_notation_spelling) | 演奏を変えずに小節ごとの調号と音名を編集したい | 調号と指定した音名に合わせて五線ごとの臨時記号を計算し、再編集できるスコア候補を返す。 |
| [stage_notation_splits](score.md#stage_notation_splits) | 再生音を保ちながら楽譜上の音符を分割してタイでつなぎたい | 指定位置で音符や和音を分割し、タイでつないだスコア候補を返す。 |
| [stage_notation_transposition](score.md#stage_notation_transposition) | 実音の演奏を維持して移調楽器用のパートを作りたい | 記譜音から実音への音程を設定し、調号とタイ付き音符を含む表記を更新したスコア候補を返す。 |
| [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) | 繰り返す区間の一回だけ別のテイクを使うか、無音にしたい | 指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。 |
| [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) | 束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい | 編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。 |
| [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move) | 束縛済みの音声リージョンを曲の別の位置に移したい | 指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。 |
| [stage_piano_score](score.md#stage_piano_score) | ピアノの両手を大譜表に入力し、手を変えずに音符を別の五線に移したい | ト音記号とヘ音記号の五線を1パートにまとめ、指定音の表示先だけを変えたスコア候補を返す。両手で付点・複付点と異なる連符を使える。 |
| [ToolAgreement](tools.md#toolagreement) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolCapabilities](tools.md#toolcapabilities) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolOperation](tools.md#tooloperation) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolProposalRequest](tools.md#toolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [transfer_reviewed_production_host_extension](archive.md#transfer_reviewed_production_host_extension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [TransportBlock](score.md#transportblock) | 再生ブロックの処理結果を受け取りたい | 読む区間と無音フレーム数、次の再生状態を確認できます。 |
| [UnboundOstfpResource](archive.md#unboundostfpresource) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。 | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
| [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validate_core_interchange](score.md#validate_core_interchange) | 譜面に記録された外部形式の元資料と対象を確認したい。 | 元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。 |
| [validate_core_resource_structure](score.md#validate_core_resource_structure) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。 | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [validate_core_song_references](score.md#validate_core_song_references) | 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。 | 検査対象のSong参照が解決するかを確認できる。 |
| [validate_core_special_track_references](score.md#validate_core_special_track_references) | 専用トラックを開く前に、その参照先を確かめたい。 | 専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。 |
| [validate_core_take_groups](score.md#validate_core_take_groups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validate_core_vocal_references](score.md#validate_core_vocal_references) | 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。 | 検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。 |
| [validate_draft_audio_model](archive.md#validate_draft_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [validate_edition_ostfp](archive.md#validate_edition_ostfp) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
| [validate_generation_candidate](generation.md#validate_generation_candidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [validate_native_ostfp_history](score.md#validate_native_ostfp_history) | パッケージに残された変更履歴を検査したい。 | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |
| [validate_ostfp](archive.md#validate_ostfp) | プロジェクトを開けない理由を段階別に利用者に示したい。 | ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。 |
| [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure) | 素材一覧と資源束縛を読み込む前に記述ミスを確認したい。 | Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。 |
| [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure) | Manifest自体の記述を検査したい。 | Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。 |
| [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure) | 譜面やDSP文書の資源行をまとめて点検したい。 | 対応する文書の資源構造について、文書ごとの問題箇所を取得できる。 |
| [validate_reproducibility_graph](evidence.md#validate_reproducibility_graph) | 対応宣言を支える根拠の構造や参照を確認したい。 | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [verify_baseline_session_state_history](sessions.md#verify_baseline_session_state_history) | セッション開始・停止の記録から現在の状態を検証したい。 | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |
| [verify_draft_evidence](evidence.md#verify_draft_evidence) | 外部から渡された根拠が指定の資料と対応するか確かめたい。 | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [verify_draft_generation_package_scope](generation.md#verify_draft_generation_package_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verify_draft_generation_request](generation.md#verify_draft_generation_request) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [verify_draft_render_replacement_package_scope](generation.md#verify_draft_render_replacement_package_scope) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_draft_session_lifecycle](sessions.md#verify_draft_session_lifecycle) | セッション開始・停止の記録から現在の状態を検証したい。 | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。 | 渡された資料との結び付きを照合できる。 |
| [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [verify_generation_request_member](generation.md#verify_generation_request_member) | 別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい。 | 明示したメンバーパスでRequestのバイトを照合できる。 |
| [verify_implementation_observation_bindings](evidence.md#verify_implementation_observation_bindings) | 再現性の観測に使われた素材がそろっているか確認したい。 | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [verify_packaged_pcm_audit](evidence.md#verify_packaged_pcm_audit) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_packaged_pcm_audit_origins](evidence.md#verify_packaged_pcm_audit_origins) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_pcm_audit_record](evidence.md#verify_pcm_audit_record) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。 | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |
| [verify_pcm_audit_scope](evidence.md#verify_pcm_audit_scope) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。 | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |
| [write_candidate_audio_comp_selection](archive.md#write_candidate_audio_comp_selection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。 | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [write_draft_core_note_splits](tools.md#write_draft_core_note_splits) | 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | 指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。 |
| [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) | 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | 指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。 |
| [write_draft_core_scale_additions](tools.md#write_draft_core_scale_additions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [write_ostfp_audio_comp_selection](archive.md#write_ostfp_audio_comp_selection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。 | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [write_ostfp_note_splits](archive.md#write_ostfp_note_splits) | 素材を含む.ostfpプロジェクトのノートを分割して保存したい。 | 対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。 |
| [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities) | .ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。 | 選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。 |
| [write_ostfp_scale_additions](archive.md#write_ostfp_scale_additions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
