# Python · Read scores, notes, timing and history

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/score.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/score.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/score.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/score.md)

譜面・ノート・時間軸・編集履歴を調べる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [add_core_subtitle](#add_core_subtitle) | 副題が未設定の譜面に副題を付けたい | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [CoreInspection](#coreinspection) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [CoreInterchangeInspection](#coreinterchangeinspection) | 譜面に記録された外部形式の元資料と対象を確認したい | 元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。 |
| [CoreLyricWindow](#corelyricwindow) | 選んだ歌唱区間を歌詞付きで別のエディターに渡したい | 歌詞のないノートも含む音列、対応グループ、ユニットIDから文字列を引く辞書を得られる。 |
| [CoreMeterPoint](#coremeterpoint) | 拍子と拍のグループを表示したい | 元のTick、拍子、保存された拍グループを得られる。 |
| [CoreMigrationSource](#coremigrationsource) | 旧版Scoreを移行する前に何が引っかかるか知りたい | 原本、版、素材宣言、移行を妨げる項目を確認できる。 |
| [CoreNotePlacement](#corenoteplacement) | 音高と曲全体での開始・終了位置を指定したい | MIDI音高と整数Source Tickの範囲とノートIDを指定する。 |
| [CoreResourceStructureDiagnostic](#coreresourcestructurediagnostic) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [CoreResourceStructureInspection](#coreresourcestructureinspection) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [CoreSongReferenceInspection](#coresongreferenceinspection) | 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい | 検査対象のSong参照が解決するかを確認できる。 |
| [CoreSpecialTrackReferenceInspection](#corespecialtrackreferenceinspection) | 専用トラックを開く前に、その参照先を確かめたい | 専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。 |
| [CoreSubtitleEditPreview](#coresubtitleeditpreview) | 既存の副題の変更を確定前に見たい | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [CoreSubtitlePresenceEditPreview](#coresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [CoreTakeGroupDiagnostic](#coretakegroupdiagnostic) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [CoreTakeGroupInspection](#coretakegroupinspection) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [CoreTempoMeterMap](#coretempometermap) | テンポ点と拍子点を同じ時間軸で一覧したい | PPQと独立した2つのマップ、小節起点と長さを得られる。 |
| [CoreTempoPoint](#coretempopoint) | 保存したテンポ点のBPMを誤差なく取得したい | 元のTickと四分音符BPMの既約分数を得られる。 |
| [CoreTitleEditPreview](#coretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [CoreVisitNote](#corevisitnote) | 同じ元ノートの複数の演奏をピアノロール上で区別したい | Visit IDと演奏位置で各出現を区別し、noteから元クリップ・元ノートIDと編集前の区間をたどれる。 |
| [CoreVocalReferenceInspection](#corevocalreferenceinspection) | 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい | 検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。 |
| [CoreWindowAlignment](#corewindowalignment) | ひとつの音節を複数音で歌う場所を表示したい | 区間外の音も含む元のノートID列と歌詞ユニットID列、指定があれば声部IDを得られる。 |
| [CoreWindowMidiEvent](#corewindowmidievent) | 同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい | スコア上の位置、クリップからの位置、その種類の生値、記録があればチャンネル・順序・対象ノートIDを読める。 |
| [CoreWindowNote](#corewindownote) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [CoreWindowPhoneme](#corewindowphoneme) | 作者が記録した音素を、別のエディターへ時刻付きで渡したい | 記号と表記体系、ユニットID、任意のノートID、時刻、同時刻に指定された順序を読める。 |
| [DraftTimeMapEvaluation](#drafttimemapevaluation) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [evaluate_draft_core_time_map](#evaluate_draft_core_time_map) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [evaluate_draft_ostfp_time_map](#evaluate_draft_ostfp_time_map) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [export_notation_multi_measure_rests](#export_notation_multi_measure_rests) | 長休符の表示を保てるか確認して書き出したい | 移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。 |
| [inspect_core](#inspect_core) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [inspect_core_migration_source](#inspect_core_migration_source) | 旧版Scoreを移行する前に何が引っかかるか知りたい | 原本、版、素材宣言、移行を妨げる項目を確認できる。 |
| [inspect_native_core_candidate](#inspect_native_core_candidate) | 6.0.0の単体Scoreを版指定で読みたい | 6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。 |
| [inspect_native_core_draft](#inspect_native_core_draft) | 初期の実験版Coreを開きたい | 草案の識別子に対応する読取経路で、原本と譜面概要を得られる。 |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [NativeHistoryEntry](#nativehistoryentry) | パッケージに残された変更履歴を検査したい | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |
| [NativeHistoryValidation](#nativehistoryvalidation) | パッケージに残された変更履歴を検査したい | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |
| [plan_transport_block](#plan_transport_block) | 停止・シーク・ループを含む再生ブロックの読み出し区間を計算したい | 音声デバイスに依存せず、再生区間と次の位置を取得できます。 |
| [preview_core_subtitle_addition](#preview_core_subtitle_addition) | 副題を持たない曲に副題を追加する前に変更案を確認したい | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [preview_core_subtitle_edit](#preview_core_subtitle_edit) | 既存の副題の変更を確定前に見たい | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [preview_core_subtitle_removal](#preview_core_subtitle_removal) | 副題の有無を変える際に変更を事前確認したい | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [preview_core_title_edit](#preview_core_title_edit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [read_core_lyric_window](#read_core_lyric_window) | 歌唱エディターで選択したトラックの歌詞をノートに重ねたい | 区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。 |
| [read_core_midi_event_window](#read_core_midi_event_window) | コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい | 指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。 |
| [read_core_note_window](#read_core_note_window) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [read_core_phoneme_window](#read_core_phoneme_window) | 歌唱エディターでノートに先行する子音の位置を表示したい | 音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。 |
| [read_core_tempo_meter_map](#read_core_tempo_meter_map) | DAWのテンポレーンと拍子マーカーを曲の途中まで表示したい | Coreの全テンポ点と拍子点を元のSource Tickで取得できる。 |
| [read_core_visit_note_window](#read_core_visit_note_window) | 同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい | 演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。 |
| [read_notation_multi_measure_rests](#read_notation_multi_measure_rests) | 楽譜に表示する長休符の範囲を取得したい | 長休符の開始小節と終了小節の次の位置を記譜順に返す。 |
| [remove_core_subtitle](#remove_core_subtitle) | 保存済みの副題を取り除きたい | 副題のフィールドを削除した出力を得られる。 |
| [replace_candidate_core_title](#replace_candidate_core_title) | 譜面の曲名を書き換えて保存したい | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_core_subtitle](#replace_core_subtitle) | 保存済みの副題を新しい表記に直したい | 対象の副題を置き換えた出力を得られる。 |
| [replace_core_title](#replace_core_title) | 譜面の曲名を書き換えて保存したい | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [set_candidate_core_subtitle](#set_candidate_core_subtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [stage_core_midi_event_values](#stage_core_midi_event_values) | 選んだMIDIイベントの値を画面なしで編集したい | Coreの元データと選択を照合し、変更候補を作成する。 / Stage selected MIDI values in a reviewed Core score. |
| [stage_core_note_edits](#stage_core_note_edits) | 選択ノートを同じクリップ内で移動・伸縮・削除したい | 原本の識別子と選択を確認し、保存候補を取得できる。 |
| [stage_core_note_placements](#stage_core_note_placements) | 確認した音高と時刻を空のメロディークリップに保存したい | 対象と原本を照合して重複を拒否しノート配列だけを変更した候補を返す。 |
| [stage_notation_beams](#stage_notation_beams) | 拍に合わせて連桁をまとめ、指定した音符の前で分けたい | 声部ごとに連桁と片側の連桁を記録し、演奏を保ったスコア候補を返す。 |
| [stage_notation_courtesy_accidentals](#stage_notation_courtesy_accidentals) | 主音や装飾音に注意喚起の臨時記号を付けたい | 音高を保ち、括弧の種類を指定した注意喚起の臨時記号を記録したスコア候補を返す。 |
| [stage_notation_ending](#stage_notation_ending) | 弱起に合わせて最後の小節を短くし、終止線を引きたい | 演奏ノートを保ち、最後の小節の長さと右側の小節線、クリップと曲の終端を更新したスコア候補を返す。 |
| [stage_notation_grace_notes](#stage_notation_grace_notes) | 主音の前後に装飾音を並べ、斜線と表示音価を指定したい | 主音の演奏位置や長さを保ち、順序付きの装飾音を記録したスコア候補を返す。 |
| [stage_notation_jump](#stage_notation_jump) | 曲頭やセーニョに戻り、フィーネで終えるかコーダへ進みたい | D.C.またはD.S.の記号と戻り先を記録し、反復を含む有限の演奏順序を更新したスコア候補を返す。 |
| [stage_notation_marks](#stage_notation_marks) | 強弱記号やアーティキュレーションを音符に付け、強弱の変化を示したい | 演奏ノートを保ち、音符に結び付けた記号とヘアピンを更新したスコア候補を返す。 |
| [stage_notation_melody](#stage_notation_melody) | 小節をまたぐ旋律を入力して演奏と楽譜を保存したい | 声部別に休符とタイを補い、同じ五線の上下声を別トラックに記録する。各声部で最大8音の和音、付点・複付点、拍ごとの三連符・五連符を指定できる。 |
| [stage_notation_multi_measure_rests](#stage_notation_multi_measure_rests) | 連続する休止小節を長休符にまとめたい | 各小節と再生位置を保ち、長休符の表示範囲を記録したスコア候補を返す。 |
| [stage_notation_phrasing](#stage_notation_phrasing) | スラーでフレーズを示し、トリルやフェルマータを付けたい | 音符のまとまりと装飾・休止記号を更新し、強弱記号や演奏ノートを保ったスコア候補を返す。 |
| [stage_notation_repeats](#stage_notation_repeats) | 反復記号と1番・2番括弧を楽譜に書き、指定した順で演奏したい | 元の音符を複製せず、反復記号と有限の演奏順序を同時に更新したスコア候補を返す。 |
| [stage_notation_rests](#stage_notation_rests) | 声部ごとに休符を分割したり、まとめたりしたい | 再生音符を保ち、指定した位置と音価で休符を配置したスコア候補を返す。 |
| [stage_notation_spelling](#stage_notation_spelling) | 演奏を変えずに小節ごとの調号と音名を編集したい | 調号と指定した音名に合わせて五線ごとの臨時記号を計算し、再編集できるスコア候補を返す。 |
| [stage_notation_splits](#stage_notation_splits) | 再生音を保ちながら楽譜上の音符を分割してタイでつなぎたい | 指定位置で音符や和音を分割し、タイでつないだスコア候補を返す。 |
| [stage_notation_transposition](#stage_notation_transposition) | 実音の演奏を維持して移調楽器用のパートを作りたい | 記譜音から実音への音程を設定し、調号とタイ付き音符を含む表記を更新したスコア候補を返す。 |
| [stage_piano_score](#stage_piano_score) | ピアノの両手を大譜表に入力し、手を変えずに音符を別の五線に移したい | ト音記号とヘ音記号の五線を1パートにまとめ、指定音の表示先だけを変えたスコア候補を返す。両手で付点・複付点と異なる連符を使える。 |
| [TransportBlock](#transportblock) | 再生ブロックの処理結果を受け取りたい | 読む区間と無音フレーム数、次の再生状態を確認できます。 |
| [validate_candidate_core_take_groups](#validate_candidate_core_take_groups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validate_core_interchange](#validate_core_interchange) | 譜面に記録された外部形式の元資料と対象を確認したい | 元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。 |
| [validate_core_resource_structure](#validate_core_resource_structure) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [validate_core_song_references](#validate_core_song_references) | 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい | 検査対象のSong参照が解決するかを確認できる。 |
| [validate_core_special_track_references](#validate_core_special_track_references) | 専用トラックを開く前に、その参照先を確かめたい | 専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。 |
| [validate_core_take_groups](#validate_core_take_groups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validate_core_vocal_references](#validate_core_vocal_references) | 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい | 検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。 |
| [validate_native_ostfp_history](#validate_native_ostfp_history) | パッケージに残された変更履歴を検査したい | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |

## add_core_subtitle

**使う場面 / When to use**　副題が未設定の譜面に副題を付けたい。

**得られるもの / Outcome**　副題を追加した譜面またはプロジェクトのバイト列を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Insert an original-language subtitle when the field is absent.

~~~python
add_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `add_core_subtitle(source, expected, subtitle, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L275) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## CoreInspection

**使う場面 / When to use**　単体譜面の基本情報を表示し、読み込んだ原本も保持したい。

**得られるもの / Outcome**　対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `format: str` | — |
| `version: str` | — |
| `title: str` | — |
| `ppq: int` | — |

**この型を使う操作 / Used by** [inspect_core](score.md#inspect_core) · [inspect_native_core_candidate](score.md#inspect_native_core_candidate) · [inspect_native_core_draft](score.md#inspect_native_core_draft) · [open_project](archive.md#open_project)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project)

## CoreInterchangeInspection

**使う場面 / When to use**　譜面に記録された外部形式の元資料と対象を確認したい。

**得られるもの / Outcome**　元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreInterchangeInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `core: CoreInspection` | — |
| `required_resource_ids: tuple[str, ...]` | — |
| `deferred_targets: tuple[str, ...]` | — |

**この型を使う操作 / Used by** [validate_core_interchange](score.md#validate_core_interchange)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L17)

## CoreLyricWindow

**使う場面 / When to use**　選んだ歌唱区間を歌詞付きで別のエディターに渡したい。

**得られるもの / Outcome**　歌詞のないノートも含む音列、対応グループ、ユニットIDから文字列を引く辞書を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Selected gates, complete intersecting lyric groups and authored unit texts.

~~~python
CoreLyricWindow
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `notes: list[CoreWindowNote]` | — |
| `alignments: list[CoreWindowAlignment]` | — |
| `unit_text: dict[str, str]` | — |

**この型を使う操作 / Used by** [read_core_lyric_window](score.md#read_core_lyric_window)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L2026)

## CoreMeterPoint

**使う場面 / When to use**　拍子と拍のグループを表示したい。

**得られるもの / Outcome**　元のTick、拍子、保存された拍グループを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Source Tick, time signature and optional authored denominator-unit groups.

~~~python
CoreMeterPoint
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `source_tick: int` | — |
| `numerator: int` | — |
| `denominator: int` | — |
| `beat_groups: tuple[int, ...] \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core_time_map.py#L21) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreMigrationSource

**使う場面 / When to use**　旧版Scoreを移行する前に何が引っかかるか知りたい。

**得られるもの / Outcome**　原本、版、素材宣言、移行を妨げる項目を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreMigrationSource
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `format: str` | — |
| `version: str` | — |
| `inventory_status: str` | — |
| `inspection: CoreInspection \| None` | — |
| `song_reference_diagnostic: Diagnostic \| None` | — |
| `resources: tuple[CoreMigrationResource, ...]` | — |
| `blockers: tuple[CoreMigrationBlocker, ...]` | — |
| `special_track_diagnostic: Diagnostic \| None` | — |

**この型を使う操作 / Used by** [inspect_core_migration_source](score.md#inspect_core_migration_source)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L756)

## CoreNotePlacement

**使う場面 / When to use**　音高と曲全体での開始・終了位置を指定したい。

**得られるもの / Outcome**　MIDI音高と整数Source Tickの範囲とノートIDを指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

A pitched Note with caller-assigned ID and integer Source Tick boundaries.

~~~python
CoreNotePlacement
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `end_tick_exclusive: int` | — |
| `pitch: int` | — |

**この型を使う操作 / Used by** [stage_core_note_placements](score.md#stage_core_note_placements) · [stage_notation_melody](score.md#stage_notation_melody) · [stage_piano_score](score.md#stage_piano_score)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_note_staging.py#L13) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#native-melody-editing)

## CoreResourceStructureDiagnostic

**使う場面 / When to use**　単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。

**得られるもの / Outcome**　対象の資源行を検査し、構造の問題を診断位置からたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreResourceStructureDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `pointer: str` | — |
| `keyword: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L231)

## CoreResourceStructureInspection

**使う場面 / When to use**　単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。

**得られるもの / Outcome**　対象の資源行を検査し、構造の問題を診断位置からたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreResourceStructureInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `core: CoreInspection` | — |
| `diagnostics: tuple[CoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [validate_core_resource_structure](score.md#validate_core_resource_structure)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L237)

## CoreSongReferenceInspection

**使う場面 / When to use**　曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。

**得られるもの / Outcome**　検査対象のSong参照が解決するかを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreSongReferenceInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `core: CoreInspection` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [validate_core_song_references](score.md#validate_core_song_references)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L32)

## CoreSpecialTrackReferenceInspection

**使う場面 / When to use**　専用トラックを開く前に、その参照先を確かめたい。

**得られるもの / Outcome**　専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreSpecialTrackReferenceInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `core: CoreInspection` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [validate_core_special_track_references](score.md#validate_core_special_track_references)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L92)

## CoreSubtitleEditPreview

**使う場面 / When to use**　既存の副題の変更を確定前に見たい。

**得られるもの / Outcome**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreSubtitleEditPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_subtitle: str` | — |
| `next_subtitle: str` | — |
| `changed_pointers: tuple[Literal['/song/subtitle'], ...]` | — |

**この型を使う操作 / Used by** [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L213)

## CoreSubtitlePresenceEditPreview

**使う場面 / When to use**　副題の有無を変える際に変更を事前確認したい。

**得られるもの / Outcome**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreSubtitlePresenceEditPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_subtitle: str \| None` | — |
| `next_subtitle: str \| None` | — |
| `changed_pointers: tuple[Literal['/song/subtitle'], ...]` | — |

**この型を使う操作 / Used by** [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) · [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L222)

## CoreTakeGroupDiagnostic

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreTakeGroupDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: Literal['invalid-id', 'duplicate-id', 'unresolved-track', 'unresolved-active-comp'] \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| VisitOverrideCode \| ClipChoiceDiagnosticCode` | — |
| `pointer: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1526)

## CoreTakeGroupInspection

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreTakeGroupInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `core: CoreInspection` | — |
| `diagnostics: tuple[CoreTakeGroupDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) · [validate_core_take_groups](score.md#validate_core_take_groups)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1532)

## CoreTempoMeterMap

**使う場面 / When to use**　テンポ点と拍子点を同じ時間軸で一覧したい。

**得られるもの / Outcome**　PPQと独立した2つのマップ、小節起点と長さを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

The two independent maps on one original Score Tick clock.

~~~python
CoreTempoMeterMap
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `ppq: int` | — |
| `duration_ticks: int \| None` | — |
| `bar_origin: int \| None` | — |
| `tempos: tuple[CoreTempoPoint, ...]` | — |
| `meters: tuple[CoreMeterPoint, ...]` | — |

**この型を使う操作 / Used by** [read_core_tempo_meter_map](score.md#read_core_tempo_meter_map)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core_time_map.py#L31) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreTempoPoint

**使う場面 / When to use**　保存したテンポ点のBPMを誤差なく取得したい。

**得られるもの / Outcome**　元のTickと四分音符BPMの既約分数を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Source Tick and exact reduced quarter-note BPM fraction.

~~~python
CoreTempoPoint
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `source_tick: int` | — |
| `bpm_numerator: str` | — |
| `bpm_denominator: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core_time_map.py#L12) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreTitleEditPreview

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreTitleEditPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_title: str` | — |
| `next_title: str` | — |
| `changed_pointers: tuple[Literal['/song/title'], ...]` | — |

**この型を使う操作 / Used by** [preview_core_title_edit](score.md#preview_core_title_edit)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L157)

## CoreVisitNote

**使う場面 / When to use**　同じ元ノートの複数の演奏をピアノロール上で区別したい。

**得られるもの / Outcome**　Visit IDと演奏位置で各出現を区別し、noteから元クリップ・元ノートIDと編集前の区間をたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2回目だけ伴奏が休む2トラックの演奏区間](../music/visit-parts.svg)

1回目のリズム2音は候補に入り、2回目のsilent Partではメロディーだけが残ります。 The second pass keeps the melody and rests the rhythm track.

An authored note occurrence in one finite Visit. The source note keeps its full gate.

~~~python
CoreVisitNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `visit_id: str` | — |
| `note: CoreWindowNote` | — |
| `performance_start_tick: int` | — |
| `performance_end_tick: int` | — |

**この型を使う操作 / Used by** [read_core_visit_note_window](score.md#read_core_visit_note_window)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1926) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreVocalReferenceInspection

**使う場面 / When to use**　歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。

**得られるもの / Outcome**　検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreVocalReferenceInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `core: CoreInspection` | — |
| `document_ids: tuple[str, ...]` | — |
| `voice_ids: tuple[str, ...]` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [validate_core_vocal_references](score.md#validate_core_vocal_references)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L72)

## CoreWindowAlignment

**使う場面 / When to use**　ひとつの音節を複数音で歌う場所を表示したい。

**得られるもの / Outcome**　区間外の音も含む元のノートID列と歌詞ユニットID列、指定があれば声部IDを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2音にまたがる1音節](../music/lyric-window.svg)

D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例

An authored lyric link with complete ID lists in stored order.

~~~python
CoreWindowAlignment
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `unit_ids: tuple[str, ...]` | — |
| `note_ids: tuple[str, ...]` | — |
| `voice_id: str \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L2016)

## CoreWindowMidiEvent

**使う場面 / When to use**　同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい。

**得られるもの / Outcome**　スコア上の位置、クリップからの位置、その種類の生値、記録があればチャンネル・順序・対象ノートIDを読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![D4を伸ばしている間のMIDI操作](../music/midi-messages.svg)

ノートのベロシティは80。発音中にCC11を48から96へ上げ、チャンネルとD4に圧力を加え、ベンドを10240から中央の8192へ戻します。

One saved point in a MIDI editor, including the message's original wire values.

~~~python
CoreWindowMidiEvent
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `type: str` | — |
| `clip_offset_tick: int` | — |
| `start_tick: int` | — |
| `order: int \| None` | — |
| `channel: int \| None` | — |
| `target_note_id: str \| None` | — |
| `controller: int \| None` | — |
| `value: int \| None` | — |
| `program: int \| None` | — |
| `value14: int \| None` | — |
| `pitch: int \| None` | — |

**この型を使う操作 / Used by** [read_core_midi_event_window](score.md#read_core_midi_event_window)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L2150)

## CoreWindowNote

**使う場面 / When to use**　ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい。

**得られるもの / Outcome**　選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
CoreWindowNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int \| None` | — |
| `sound_slot_id: str \| None` | — |
| `velocity: int \| None` | — |
| `probability: float` | — |

**この型を使う操作 / Used by** [read_core_note_window](score.md#read_core_note_window)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1827) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowPhoneme

**使う場面 / When to use**　作者が記録した音素を、別のエディターへ時刻付きで渡したい。

**得られるもの / Outcome**　記号と表記体系、ユニットID、任意のノートID、時刻、同時刻に指定された順序を読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![ノートより先に始まる子音を読む](../music/phoneme-window.svg)

「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

A written phoneme gate with its original clip offset and complete interval on the score.

~~~python
CoreWindowPhoneme
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `unit_id: str` | — |
| `alphabet: str` | — |
| `symbol: str` | — |
| `clip_offset_tick: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `note_id: str \| None` | — |
| `namespace: str \| None` | — |
| `order: int \| None` | — |

**この型を使う操作 / Used by** [read_core_phoneme_window](score.md#read_core_phoneme_window)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L2074)

## DraftTimeMapEvaluation

**使う場面 / When to use**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの / Outcome**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
DraftTimeMapEvaluation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `map_id: str` | — |
| `from_clock_id: str` | — |
| `to_clock_id: str` | — |
| `coordinate: Fraction` | — |

**この型を使う操作 / Used by** [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) · [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_time_map.py#L15)

## evaluate_draft_core_time_map

**使う場面 / When to use**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの / Outcome**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Evaluate a verified standalone draft Score's non-audio map.

~~~python
evaluate_draft_core_time_map(source: bytes | bytearray, max_byte_length: int, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**呼び出し方 / Call** `evaluate_draft_core_time_map(source, max_byte_length, map_id, numerator, denominator)`

**戻り値 / Returns** `DraftTimeMapEvaluation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_time_map.py#L63) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## evaluate_draft_ostfp_time_map

**使う場面 / When to use**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの / Outcome**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Evaluate a map with the package's verified Production ownership context.

~~~python
evaluate_draft_ostfp_time_map(source: bytes | bytearray, limits: OstfpLimits, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**呼び出し方 / Call** `evaluate_draft_ostfp_time_map(source, limits, map_id, numerator, denominator)`

**戻り値 / Returns** `DraftTimeMapEvaluation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_time_map.py#L72) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## export_notation_multi_measure_rests

**使う場面 / When to use**　長休符の表示を保てるか確認して書き出したい。

**得られるもの / Outcome**　移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Export multi-measure rests for a selected edition and report display loss.

~~~python
export_notation_multi_measure_rests(source: bytes | bytearray, target: str, allow_display_loss: bool=False) -> tuple[ByteSequence | None, tuple[str, ...]]
~~~

**呼び出し方 / Call** `export_notation_multi_measure_rests(source, target, allow_display_loss)`

**戻り値 / Returns** `tuple[ByteSequence | None, tuple[str, ...]]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1393) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/multi-rests.py#L25)

## inspect_core

**使う場面 / When to use**　単体譜面の基本情報を表示し、読み込んだ原本も保持したい。

**得られるもの / Outcome**　対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect Core metadata and retain exact bytes, or raise SdkError.

~~~python
inspect_core(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**呼び出し方 / Call** `inspect_core(source, max_byte_length)`

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../examples/sdk/preserve_core.py#L16)

## inspect_core_migration_source

**使う場面 / When to use**　旧版Scoreを移行する前に何が引っかかるか知りたい。

**得られるもの / Outcome**　原本、版、素材宣言、移行を妨げる項目を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preserve standalone Core bytes and inspect version, resources and supported references.

~~~python
inspect_core_migration_source(source: bytes | bytearray, max_byte_length: int) -> CoreMigrationSource
~~~

**呼び出し方 / Call** `inspect_core_migration_source(source, max_byte_length)`

**戻り値 / Returns** `CoreMigrationSource`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L769) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L893)

## inspect_native_core_candidate

**使う場面 / When to use**　6.0.0の単体Scoreを版指定で読みたい。

**得られるもの / Outcome**　6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect candidate Core metadata and Song references, retaining exact input bytes.

~~~python
inspect_native_core_candidate(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**呼び出し方 / Call** `inspect_native_core_candidate(source, max_byte_length)`

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L193) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_tempo_save.py#L37)

## inspect_native_core_draft

**使う場面 / When to use**　初期の実験版Coreを開きたい。

**得られるもの / Outcome**　草案の識別子に対応する読取経路で、原本と譜面概要を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect draft Core metadata and Song references, retaining exact input bytes.

~~~python
inspect_native_core_draft(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**呼び出し方 / Call** `inspect_native_core_draft(source, max_byte_length)`

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L188) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3730)

## inspect_supplied_core_resource

**使う場面 / When to use**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの / Outcome**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ長さの2つのWAVを照合する](../../../docs/images/workshop/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

Match host-supplied bytes to one standalone Core resource without opening its URI.

~~~python
inspect_supplied_core_resource(source: bytes | bytearray, resource_id: str, supplied: bytes | bytearray, max_score_bytes: int, max_resource_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_supplied_core_resource(source, resource_id, supplied, max_score_bytes, max_resource_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L253) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [実際の呼び出し / Example](../../../examples/sdk/workshop/inspect-resource.py#L7)

## NativeHistoryEntry

**使う場面 / When to use**　パッケージに残された変更履歴を検査したい。

**得られるもの / Outcome**　履歴項目と保存された対象との対応を追い、不整合を見つけられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
NativeHistoryEntry
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `path: str` | — |
| `kind: str` | — |
| `format_version: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_history.py#L17)

## NativeHistoryValidation

**使う場面 / When to use**　パッケージに残された変更履歴を検査したい。

**得られるもの / Outcome**　履歴項目と保存された対象との対応を追い、不整合を見つけられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
NativeHistoryValidation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `entries: tuple[NativeHistoryEntry, ...]` | — |
| `source_history_id: str \| None` | — |

**この型を使う操作 / Used by** [validate_native_ostfp_history](score.md#validate_native_ostfp_history)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_history.py#L27)

## plan_transport_block

**使う場面 / When to use**　停止・シーク・ループを含む再生ブロックの読み出し区間を計算したい。

**得られるもの / Outcome**　音声デバイスに依存せず、再生区間と次の位置を取得できます。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Plan a finite block starting at a host-selected playback frame.

~~~python
plan_transport_block(position_frame: int, total_frames: int, block_frames: int, *, playing: bool, loop: tuple[int, int] | None=None, max_spans: int) -> TransportBlock
~~~

**呼び出し方 / Call** `plan_transport_block(position_frame, total_frames, block_frames, playing=playing, loop=loop, max_spans=max_spans)`

**戻り値 / Returns** `TransportBlock`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core_transport.py#L18) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#plan-a-playback-frame-block) · [実際の呼び出し / Example](../../../examples/sdk/check_transport_block.py#L42)

## preview_core_subtitle_addition

**使う場面 / When to use**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの / Outcome**　追加操作のプレビューを得て、元の識別情報と照合できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview insertion of a missing subtitle.

~~~python
preview_core_subtitle_addition(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**呼び出し方 / Call** `preview_core_subtitle_addition(source, subtitle, max_byte_length)`

**戻り値 / Returns** `CoreSubtitlePresenceEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L237) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_edit

**使う場面 / When to use**　既存の副題の変更を確定前に見たい。

**得られるもの / Outcome**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview replacement of an existing standalone Core subtitle.

~~~python
preview_core_subtitle_edit(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitleEditPreview
~~~

**呼び出し方 / Call** `preview_core_subtitle_edit(source, subtitle, max_byte_length)`

**戻り値 / Returns** `CoreSubtitleEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L230) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_removal

**使う場面 / When to use**　副題の有無を変える際に変更を事前確認したい。

**得られるもの / Outcome**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview deletion of an existing subtitle.

~~~python
preview_core_subtitle_removal(source: bytes | bytearray, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**呼び出し方 / Call** `preview_core_subtitle_removal(source, max_byte_length)`

**戻り値 / Returns** `CoreSubtitlePresenceEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L246) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_title_edit

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview the exact standalone Core bytes that a title edit would produce.

~~~python
preview_core_title_edit(source: bytes | bytearray, title: str, max_byte_length: int) -> CoreTitleEditPreview
~~~

**呼び出し方 / Call** `preview_core_title_edit(source, title, max_byte_length)`

**戻り値 / Returns** `CoreTitleEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L165) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## read_core_lyric_window

**使う場面 / When to use**　歌唱エディターで選択したトラックの歌詞をノートに重ねたい。

**得られるもの / Outcome**　区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2音にまたがる1音節](../music/lyric-window.svg)

D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例

Read saved note gates and lyric groups for a half-open Source Tick interval on one track.

~~~python
read_core_lyric_window(source: bytes | bytearray, track_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> CoreLyricWindow
~~~

**呼び出し方 / Call** `read_core_lyric_window(source, track_id, start_tick, end_tick, max_input_bytes, max_checks)`

**戻り値 / Returns** `CoreLyricWindow`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L2034) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [実際の呼び出し / Example](../../../examples/sdk/lyric-window/read.py#L5)

## read_core_midi_event_window

**使う場面 / When to use**　コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい。

**得られるもの / Outcome**　指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![D4を伸ばしている間のMIDI操作](../music/midi-messages.svg)

ノートのベロシティは80。発音中にCC11を48から96へ上げ、チャンネルとD4に圧力を加え、ベンドを10240から中央の8192へ戻します。

Read saved MIDI control messages in one clip at source positions in [start_tick, end_tick).

~~~python
read_core_midi_event_window(source: bytes | bytearray, track_id: str, clip_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowMidiEvent]
~~~

**呼び出し方 / Call** `read_core_midi_event_window(source, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

**戻り値 / Returns** `list[CoreWindowMidiEvent]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L2177) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [実際の呼び出し / Example](../../../examples/sdk/check-clap-note-adoption.py#L24)

## read_core_note_window

**使う場面 / When to use**　ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい。

**得られるもの / Outcome**　選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![ピアノロールの選択範囲に重なるメロディーと打楽器](../../../docs/images/workshop/core-note-window.svg)

色の付いた360〜600 tickが選択範囲。左端より前から鳴っている音も、元の開始位置と長さで読み取れます。 Notes crossing the selection keep their original gates.

Read eligible saved Score notes on the source clock, in track/clip/note order.

~~~python
read_core_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int, track_id: str | None=None, clip_id: str | None=None) -> list[CoreWindowNote]
~~~

**呼び出し方 / Call** `read_core_note_window(source, start_tick, end_tick, max_input_bytes, max_checks, track_id, clip_id)`

**戻り値 / Returns** `list[CoreWindowNote]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1839) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-core-note-window) · [実際の呼び出し / Example](../../../examples/sdk/check-mpe-adoption.py#L72)

## read_core_phoneme_window

**使う場面 / When to use**　歌唱エディターでノートに先行する子音の位置を表示したい。

**得られるもの / Outcome**　音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![ノートより先に始まる子音を読む](../music/phoneme-window.svg)

「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

Read explicitly timed phonemes in one voice and clip over a half-open Source Tick window.

~~~python
read_core_phoneme_window(source: bytes | bytearray, voice_id: str, clip_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowPhoneme]
~~~

**呼び出し方 / Call** `read_core_phoneme_window(source, voice_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

**戻り値 / Returns** `list[CoreWindowPhoneme]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L2089) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-consonant-before-a-note) · [実際の呼び出し / Example](../../../examples/sdk/phoneme-window/check_candidates.py#L54)

## read_core_tempo_meter_map

**使う場面 / When to use**　DAWのテンポレーンと拍子マーカーを曲の途中まで表示したい。

**得られるもの / Outcome**　Coreの全テンポ点と拍子点を元のSource Tickで取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read the ordered step tempos and meters authored in a Core 5.4 or 6.0 score.

~~~python
read_core_tempo_meter_map(source: bytes | bytearray, max_input_bytes: int, max_points: int) -> CoreTempoMeterMap
~~~

**呼び出し方 / Call** `read_core_tempo_meter_map(source, max_input_bytes, max_points)`

**戻り値 / Returns** `CoreTempoMeterMap`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core_time_map.py#L45) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [実際の呼び出し / Example](../../../examples/sdk/check_core_tempo_meter_map.py#L41)

## read_core_visit_note_window

**使う場面 / When to use**　同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい。

**得られるもの / Outcome**　演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2回の演奏で採用されるテイクと発音区間](../music/visit-notes.svg)

同じ元位置のメロディーが、1回目はMIDI 67、2回目は60。横軸は演奏順で、2回目はVisit末尾で音を切ります。 The repeat selects a different take and ends its gate early.

Find gates overlapping a half-open performance window for fixed tracks in a resolved finite plan.

~~~python
read_core_visit_note_window(source: bytes | bytearray, plan_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreVisitNote]
~~~

**呼び出し方 / Call** `read_core_visit_note_window(source, plan_id, start_tick, end_tick, max_input_bytes, max_checks)`

**戻り値 / Returns** `list[CoreVisitNote]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1934) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [実際の呼び出し / Example](../../../examples/sdk/check-clap-note-adoption.py#L22)

## read_notation_multi_measure_rests

**使う場面 / When to use**　楽譜に表示する長休符の範囲を取得したい。

**得られるもの / Outcome**　長休符の開始小節と終了小節の次の位置を記譜順に返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read the validated multi-measure rest ranges for display in written order.

~~~python
read_notation_multi_measure_rests(source: bytes | bytearray, include_suggestions: bool=False) -> tuple[tuple[int, int], ...]
~~~

**呼び出し方 / Call** `read_notation_multi_measure_rests(source, include_suggestions)`

**戻り値 / Returns** `tuple[tuple[int, int], ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1386) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.py#L83)

## remove_core_subtitle

**使う場面 / When to use**　保存済みの副題を取り除きたい。

**得られるもの / Outcome**　副題のフィールドを削除した出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Delete an existing original-language subtitle.

~~~python
remove_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `remove_core_subtitle(source, expected, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L282) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_core_title

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Produce a candidate Core revision with only the /song/title token changed.

~~~python
replace_candidate_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_candidate_core_title(source, expected, title, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L197) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/shared_session.py#L28)

## replace_core_subtitle

**使う場面 / When to use**　保存済みの副題を新しい表記に直したい。

**得られるもの / Outcome**　対象の副題を置き換えた出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace an existing original-language subtitle in standalone Core.

~~~python
replace_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_core_subtitle(source, expected, subtitle, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L268) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replace_core_title

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Produce a standalone Core revision with only the /song/title token changed.

~~~python
replace_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_core_title(source, expected, title, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L190) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## set_candidate_core_subtitle

**使う場面 / When to use**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの / Outcome**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the subtitle of a standalone candidate Core, or remove it with None.

~~~python
set_candidate_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str | None, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `set_candidate_core_subtitle(source, expected, subtitle, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L204) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stage_core_midi_event_values

**使う場面 / When to use**　選んだMIDIイベントの値を画面なしで編集したい。

**得られるもの / Outcome**　Coreの元データと選択を照合し、変更候補を作成する。 / Stage selected MIDI values in a reviewed Core score.

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Stage MIDI value changes as event ID to (before, after) pairs within a reviewed selection.

~~~python
stage_core_midi_event_values(source: bytes | bytearray, changes: Mapping[str, tuple[int, int]], *, track_id: str, clip_id: str, start_tick: int, end_tick: int, selected_event_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_core_midi_event_values(source, changes, track_id=track_id, clip_id=clip_id, start_tick=start_tick, end_tick=end_tick, selected_event_ids=selected_event_ids, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core_midi_edit.py#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-existing-core-midi-event-values) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_headless_midi_edit.py#L81)

## stage_core_note_edits

**使う場面 / When to use**　選択ノートを同じクリップ内で移動・伸縮・削除したい。

**得られるもの / Outcome**　原本の識別子と選択を確認し、保存候補を取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Stage selected Notes in one standalone Core Clip. A Source Tick pair replaces the gate, None deletes.

~~~python
stage_core_note_edits(source: bytes | bytearray, changes: Mapping[str, tuple[int, int] | None], *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_core_note_edits(source, changes, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core_note_edit.py#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-direct-core-note-edits) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_direct_note_edits.py#L48)

## stage_core_note_placements

**使う場面 / When to use**　確認した音高と時刻を空のメロディークリップに保存したい。

**得られるもの / Outcome**　対象と原本を照合して重複を拒否しノート配列だけを変更した候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Stage up to 64 nonoverlapping pitched Notes in one empty enabled melodic Clip.

~~~python
stage_core_note_placements(source: bytes | bytearray, notes: Sequence[CoreNotePlacement], *, track_id: str, clip_id: str, expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_core_note_placements(source, notes, track_id=track_id, clip_id=clip_id, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_note_staging.py#L22) · [実際の呼び出し / Example](../../../examples/sdk/preview-audio-note-alignment.py#L116)

## stage_notation_beams

**使う場面 / When to use**　拍に合わせて連桁をまとめ、指定した音符の前で分けたい。

**得られるもの / Outcome**　声部ごとに連桁と片側の連桁を記録し、演奏を保ったスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Regroup by quarter or dotted-quarter beat, optionally breaking before the specified notation events.

~~~python
stage_notation_beams(source: bytes | bytearray, break_before: Sequence[str]=()) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_beams(source, break_before)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1283) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#beams-by-beat) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/beams.py#L14)

## stage_notation_courtesy_accidentals

**使う場面 / When to use**　主音や装飾音に注意喚起の臨時記号を付けたい。

**得られるもの / Outcome**　音高を保ち、括弧の種類を指定した注意喚起の臨時記号を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace courtesy accidentals on principal and grace notes without changing pitch.

~~~python
stage_notation_courtesy_accidentals(source: bytes | bytearray, courtesy: Sequence[tuple[str, str, str] | tuple[str, str, str, int] | tuple[str, str, str, int, int]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_courtesy_accidentals(source, courtesy)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1351) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#courtesy-accidentals) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/courtesy.py#L16)

## stage_notation_ending

**使う場面 / When to use**　弱起に合わせて最後の小節を短くし、終止線を引きたい。

**得られるもの / Outcome**　演奏ノートを保ち、最後の小節の長さと右側の小節線、クリップと曲の終端を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the final measure length and right barline. Zero restores the active meter length.

~~~python
stage_notation_ending(source: bytes | bytearray, final_bar_ticks: int, right_barline: str='light-heavy') -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_ending(source, final_bar_ticks, right_barline)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1294) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#closing-measures-and-barlines) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/check_beam_pickups.py#L50)

## stage_notation_grace_notes

**使う場面 / When to use**　主音の前後に装飾音を並べ、斜線と表示音価を指定したい。

**得られるもの / Outcome**　主音の演奏位置や長さを保ち、順序付きの装飾音を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace ordered grace notes without moving or shortening the principal notes.

~~~python
stage_notation_grace_notes(source: bytes | bytearray, graces: Sequence[tuple[str, str, str, int, str, bool]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_grace_notes(source, graces)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1342) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#grace-notes-before-and-after-a-note) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/check_rest_split.py#L513)

## stage_notation_jump

**使う場面 / When to use**　曲頭やセーニョに戻り、フィーネで終えるかコーダへ進みたい。

**得られるもの / Outcome**　D.C.またはD.S.の記号と戻り先を記録し、反復を含む有限の演奏順序を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set one D.C. or D.S. return with optional Fine or Coda. Zero clears the jump.

~~~python
stage_notation_jump(source: bytes | bytearray, jump_after: int, return_stop: int=0, segno: int | None=None, coda: int | None=None) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_jump(source, jump_after, return_stop, segno, coda)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1312) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#dc-ds-fine-and-coda) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/jump.py#L17)

## stage_notation_marks

**使う場面 / When to use**　強弱記号やアーティキュレーションを音符に付け、強弱の変化を示したい。

**得られるもの / Outcome**　演奏ノートを保ち、音符に結び付けた記号とヘアピンを更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace dynamics, articulations and hairpins by note ID without changing playback notes.

~~~python
stage_notation_marks(source: bytes | bytearray, marks: Sequence[tuple[str, str]], hairpins: Sequence[tuple[str, str, str]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_marks(source, marks, hairpins)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1324) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#dynamics-articulations-and-hairpins) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.py#L86)

## stage_notation_melody

**使う場面 / When to use**　小節をまたぐ旋律を入力して演奏と楽譜を保存したい。

**得られるもの / Outcome**　声部別に休符とタイを補い、同じ五線の上下声を別トラックに記録する。各声部で最大8音の和音、付点・複付点、拍ごとの三連符・五連符を指定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Create a melody with optional measure-indexed meters or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets.

~~~python
stage_notation_melody(measure_count: int, notes: Sequence[CoreNotePlacement], source: bytes | bytearray | None=None, *, allow_chords: bool=False, lower_voice: Sequence[CoreNotePlacement] | None=None, dotted: bool | None=None, tuplets: Sequence[tuple[str, int, int]] | None=None, meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None=None, pickup_ticks: int | None=None) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_melody(measure_count, notes, source, allow_chords=allow_chords, lower_voice=lower_voice, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1234) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#native-melody-editing) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/edit.py#L16)

## stage_notation_multi_measure_rests

**使う場面 / When to use**　連続する休止小節を長休符にまとめたい。

**得られるもの / Outcome**　各小節と再生位置を保ち、長休符の表示範囲を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace multi-measure rest display ranges without removing measures or changing playback.

~~~python
stage_notation_multi_measure_rests(source: bytes | bytearray, ranges: Sequence[tuple[int, int]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_multi_measure_rests(source, ranges)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1378) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.py#L85)

## stage_notation_phrasing

**使う場面 / When to use**　スラーでフレーズを示し、トリルやフェルマータを付けたい。

**得られるもの / Outcome**　音符のまとまりと装飾・休止記号を更新し、強弱記号や演奏ノートを保ったスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace slurs, ornaments, fermatas, breaths and caesuras while retaining dynamics and playback notes.

~~~python
stage_notation_phrasing(source: bytes | bytearray, symbols: Sequence[tuple[str, str]], slurs: Sequence[tuple[str, str, str, str]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_phrasing(source, symbols, slurs)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1333) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#slurs-ornaments-and-pauses) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/phrasing.py#L17)

## stage_notation_repeats

**使う場面 / When to use**　反復記号と1番・2番括弧を楽譜に書き、指定した順で演奏したい。

**得られるもの / Outcome**　元の音符を複製せず、反復記号と有限の演奏順序を同時に更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace written repeats and their finite playback plan. An empty list removes repeats and retains any jump.

~~~python
stage_notation_repeats(source: bytes | bytearray, repeats: Sequence[tuple[int, int, int] | tuple[int, int, int, int, int]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_repeats(source, repeats)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1303) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#repeats-and-alternate-endings) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/repeats.py#L17)

## stage_notation_rests

**使う場面 / When to use**　声部ごとに休符を分割したり、まとめたりしたい。

**得られるもの / Outcome**　再生音符を保ち、指定した位置と音価で休符を配置したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace written rest groups without changing playback notes.

~~~python
stage_notation_rests(source: bytes | bytearray, rests: Sequence[tuple[str, int, int, int]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_rests(source, rests)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1370) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#musicxml-interchange-documented-develop-profile) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/check_rest_split.py#L31)

## stage_notation_spelling

**使う場面 / When to use**　演奏を変えずに小節ごとの調号と音名を編集したい。

**得られるもの / Outcome**　調号と指定した音名に合わせて五線ごとの臨時記号を計算し、再編集できるスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace printed key signatures and pitch spellings without changing any playback note.

~~~python
stage_notation_spelling(source: bytes | bytearray, keys: Sequence[tuple[int, int]], names: Sequence[tuple[str, str]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_spelling(source, keys, names)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1259) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#key-signatures-and-spelling) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/check_rest_split.py#L228)

## stage_notation_splits

**使う場面 / When to use**　再生音を保ちながら楽譜上の音符を分割してタイでつなぎたい。

**得られるもの / Outcome**　指定位置で音符や和音を分割し、タイでつないだスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace manual notation splits while keeping each playback note intact.

~~~python
stage_notation_splits(source: bytes | bytearray, splits: Sequence[tuple[str, int]]) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_splits(source, splits)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1361) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#split-a-written-note-without-another-attack) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/move_staff.py#L510)

## stage_notation_transposition

**使う場面 / When to use**　実音の演奏を維持して移調楽器用のパートを作りたい。

**得られるもの / Outcome**　記譜音から実音への音程を設定し、調号とタイ付き音符を含む表記を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the absolute written-to-sounding interval. Core pitches and note timing remain unchanged.

~~~python
stage_notation_transposition(source: bytes | bytearray, diatonic: int, chromatic: int, octave_change: int=0) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_notation_transposition(source, diatonic, chromatic, octave_change)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1267) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#transposing-instruments) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/check_rest_split.py#L278)

## stage_piano_score

**使う場面 / When to use**　ピアノの両手を大譜表に入力し、手を変えずに音符を別の五線に移したい。

**得られるもの / Outcome**　ト音記号とヘ音記号の五線を1パートにまとめ、指定音の表示先だけを変えたスコア候補を返す。両手で付点・複付点と異なる連符を使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets.

~~~python
stage_piano_score(measure_count: int, right: Sequence[CoreNotePlacement], left: Sequence[CoreNotePlacement], cross_staff_note_ids: Sequence[str], source: bytes | bytearray | None=None, *, dotted: bool | None=None, tuplets: Sequence[tuple[str, int, int]] | None=None, meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None=None, pickup_ticks: int | None=None) -> ByteSequence
~~~

**呼び出し方 / Call** `stage_piano_score(measure_count, right, left, cross_staff_note_ids, source, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1244) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#piano-grand-staff) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/check_beam_pickups.py#L22)

## TransportBlock

**使う場面 / When to use**　再生ブロックの処理結果を受け取りたい。

**得られるもの / Outcome**　読む区間と無音フレーム数、次の再生状態を確認できます。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Playback spans (start frame, frame count), then silence and the next state.

~~~python
TransportBlock
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `spans: tuple[tuple[int, int], ...]` | — |
| `silence_frames: int` | — |
| `next_frame: int` | — |
| `playing: bool` | — |

**この型を使う操作 / Used by** [plan_transport_block](score.md#plan_transport_block)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core_transport.py#L9) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#plan-a-playback-frame-block)

## validate_candidate_core_take_groups

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate inherited Take Group and Clip Choice semantics in a candidate Core Score.

~~~python
validate_candidate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**呼び出し方 / Call** `validate_candidate_core_take_groups(source, max_byte_length, max_checks)`

**戻り値 / Returns** `CoreTakeGroupInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1617) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../examples/sdk/tool-session/session.py#L76)

## validate_core_interchange

**使う場面 / When to use**　譜面に記録された外部形式の元資料と対象を確認したい。

**得られるもの / Outcome**　元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Interchange references and declared digests without opening source URIs.

~~~python
validate_core_interchange(source: bytes | bytearray, max_byte_length: int) -> CoreInterchangeInspection
~~~

**呼び出し方 / Call** `validate_core_interchange(source, max_byte_length)`

**戻り値 / Returns** `CoreInterchangeInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L23) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interchange元資料の参照) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1036)

## validate_core_resource_structure

**使う場面 / When to use**　単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。

**得られるもの / Outcome**　対象の資源行を検査し、構造の問題を診断位置からたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Report structural findings for the pinned Core 5.4 resource rows.

~~~python
validate_core_resource_structure(source: bytes | bytearray, max_byte_length: int) -> CoreResourceStructureInspection
~~~

**呼び出し方 / Call** `validate_core_resource_structure(source, max_byte_length)`

**戻り値 / Returns** `CoreResourceStructureInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L276) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-54-資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L928)

## validate_core_song_references

**使う場面 / When to use**　曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。

**得られるもの / Outcome**　検査対象のSong参照が解決するかを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core song-to-melody and song-to-lyric-document references.

~~~python
validate_core_song_references(source: bytes | bytearray, max_byte_length: int) -> CoreSongReferenceInspection
~~~

**呼び出し方 / Call** `validate_core_song_references(source, max_byte_length)`

**戻り値 / Returns** `CoreSongReferenceInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L63) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.py#L23)

## validate_core_special_track_references

**使う場面 / When to use**　専用トラックを開く前に、その参照先を確かめたい。

**得られるもの / Outcome**　専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate local Special Tracks targets in a baseline Core.

~~~python
validate_core_special_track_references(source: bytes | bytearray, max_byte_length: int) -> CoreSpecialTrackReferenceInspection
~~~

**呼び出し方 / Call** `validate_core_special_track_references(source, max_byte_length)`

**戻り値 / Returns** `CoreSpecialTrackReferenceInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L97) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3488)

## validate_core_take_groups

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score.

~~~python
validate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**呼び出し方 / Call** `validate_core_take_groups(source, max_byte_length, max_checks)`

**戻り値 / Returns** `CoreTakeGroupInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1611) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validate_core_vocal_references

**使う場面 / When to use**　歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。

**得られるもの / Outcome**　検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core lyric and voice references independently of Special Tracks.

~~~python
validate_core_vocal_references(source: bytes | bytearray, max_byte_length: int) -> CoreVocalReferenceInspection
~~~

**呼び出し方 / Call** `validate_core_vocal_references(source, max_byte_length)`

**戻り値 / Returns** `CoreVocalReferenceInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L79) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/offline-singing/accent_host.py#L24)

## validate_native_ostfp_history

**使う場面 / When to use**　パッケージに残された変更履歴を検査したい。

**得られるもの / Outcome**　履歴項目と保存された対象との対応を追い、不整合を見つけられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate history fields against bounded members and resolved active paths.

~~~python
validate_native_ostfp_history(manifest: object, members: Mapping[str, ByteSequence], active_paths: Sequence[str]) -> NativeHistoryValidation
~~~

**呼び出し方 / Call** `validate_native_ostfp_history(manifest, members, active_paths)`

**戻り値 / Returns** `NativeHistoryValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_history.py#L42) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)
