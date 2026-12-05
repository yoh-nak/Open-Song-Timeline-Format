"""Editorial descriptions shared across spellings of the same SDK operation."""
from pathlib import Path


def canonical(name):
    return name.replace("_", "").lower()


def load_notes(paths, columns):
    purposes = {}
    for path in paths:
        for index, line in enumerate(path.read_text("utf8").splitlines(), 1):
            names, *content = (item.strip() for item in line.split("|"))
            if not names or len(content) != columns or not all(content):
                raise ValueError(f"Incomplete API description at {path.name}:{index}")
            for name in names.split():
                key = canonical(name)
                if key in purposes:
                    raise ValueError(f"Duplicated API description for {name}")
                purposes[key] = content
    return purposes


HERE = Path(__file__).resolve().parent
# Reading areas name the subject of an API, independently of its implementation module.
AREAS = {
    "lite": "Lite", "core": "Core", "project": "OSTFP", "production": "Production",
    "sound": "Expression & DSP", "session": "Distributed Session", "exchange": "Efficient Exchange",
    "generation": "Generation", "tools": "OSTF Tools", "daw-extensions": "DAW extensions",
    "assurance": "Profiles & Evidence",
    "sdk": "SDK utilities",
}
_entries = load_notes(sorted((HERE / "api_purposes").glob("*.txt")), 3)
PURPOSES = {key: (intent, outcome) for key, (_, intent, outcome) in _entries.items()}
API_AREAS = {key: tuple(areas.split()) for key, (areas, _, _) in _entries.items()}
for key, areas in API_AREAS.items():
    if not areas or len(set(areas)) != len(areas) or set(areas) - AREAS.keys():
        raise ValueError(f"Invalid reference areas for {key}: {areas}")
METHODS = load_notes([HERE / "api_reference_methods.txt"], 1)

# Each plate supports the specific claim in its caption. Other entries are text only.
PLATES = [
    ("recomputeImplementationObservationPcm", "../../../docs/images/workshop/pcm-depth.svg", "同じ振幅単位でステレオ録音の右チャンネルを比較",
     "24ビットの目盛りにそろえると、2フレーム目の右だけが−256から−255に変わります。 The second right-channel sample differs by one 24-bit step."),
    ("inspectSuppliedCoreResource migrateCoreWithSuppliedResources", "../../../docs/images/workshop/recording-identity.svg", "同じ長さの2つのWAVを照合する",
     "Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。"),
    ("readCoreMidiEventWindow CoreWindowMidiEvent", "../music/midi-messages.svg", "D4を伸ばしている間のMIDI操作", "ノートのベロシティは80。発音中にCC11を48から96へ上げ、チャンネルとD4に圧力を加え、ベンドを10240から中央の8192へ戻します。"),
    ("readCorePhonemeWindow CoreWindowPhoneme", "../music/phoneme-window.svg", "ノートより先に始まる子音を読む", "「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。"),
    ("readCoreLyricWindow CoreWindowAlignment", "../music/lyric-window.svg", "2音にまたがる1音節", "D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例"),
    ("CoreVisitNote", "../music/visit-parts.svg", "2回目だけ伴奏が休む2トラックの演奏区間",
     "1回目のリズム2音は候補に入り、2回目のsilent Partではメロディーだけが残ります。 The second pass keeps the melody and rests the rhythm track."),
    ("readCoreVisitNoteWindow", "../music/visit-notes.svg", "2回の演奏で採用されるテイクと発音区間",
     "同じ元位置のメロディーが、1回目はMIDI 67、2回目は60。横軸は演奏順で、2回目はVisit末尾で音を切ります。 The repeat selects a different take and ends its gate early."),
    ("readCoreNoteWindow", "../../../docs/images/workshop/core-note-window.svg",
     "ピアノロールの選択範囲に重なるメロディーと打楽器",
     "色の付いた360〜600 tickが選択範囲。左端より前から鳴っている音も、元の開始位置と長さで読み取れます。 Notes crossing the selection keep their original gates."),
    ("readLiteNoteWindow", "../../../docs/images/workshop/lite-note-window.svg",
     "Liteファイルで選択した範囲と、境界をまたぐメロディーのノート",
     "横棒がノートの発音区間です。選択範囲と重なる音を探し、元の長さを読み取れます。 The window crosses a bar line and includes overlapping notes."),
    ("writeDraftCoreNoteSplits writeOstfpNoteSplits", "../music/note-split.svg",
     "音高60の持続音を同じ高さの2音に分割したピアノロール",
     "800〜1040 tickの1音が、800〜900と920〜1040の2音になります。間の20 tickは休符です。図は単体Coreへの書き込み例です。 One held note becomes two notes at the same pitch with a 20-tick rest."),
    ("writeDraftCoreNoteVelocities writeOstfpNoteVelocities", "../music/velocity.svg",
     "3音のベロシティの比較。選択した2音だけが変わる",
     "1音目は60から70へ、強さが未指定の2音目には50を設定。選択外の音は55のままです。図は単体Coreへの書き込み例です。 Only the selected velocities change, including one previously unset value."),
    ("sampleExpressionSourceLane interpretExpressionVelocity", "../music/expression.svg",
     "メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案",
     "横軸は譜面上のtick、点はenergyの評価値です。最初の0.25をこの曲の規則で変換するとベロシティ案は60。譜面に保存された値は80です。 The sampled energy drives a velocity proposal while the original note keeps its saved velocity."),
    ("renderPortableDspSerial", "../music/serial-delay.svg", "直列ゲインとディレイを通した左チャンネルの入力・出力サンプル",
     "横軸はフレーム番号。入力の +1 と +0.25 が2フレーム後に −2 と −0.5 になります。図はテールを含む生のレンダー出力です。 The raw output inverts and doubles the input two frames later, including the tail."),
    ("elapsed_sample_frames ostfElapsedSourceSampleFrames", "../../../docs/images/workflows/selection-time.svg", "Two beats in frames at 44.1 kHz",
     "At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer."),
    ("ostfElapsedScoreSeconds elapsed_score_seconds", "../music/tempo.svg", "同じ480 tickの2区間をテンポ変更前後の秒数と比較",
     "120 BPMの1拍は0.5秒、60 BPMの1拍は1秒。選択範囲全体の再生時間は1.5秒です。 Two equal-length score beats take 0.5 and 1 second respectively."),
    ("OstfHarmonySpan expandLite", "../music/chord-chart.svg", "4小節のコード進行を譜面上のtickに配置したコード譜",
     "Liteの4小節をCoreに展開した例です。Am・F・C・Gが各3840 tick続きます。区間の開始と長さを使ってコード名を表示できます。 Each chord in this Lite song occupies one bar of the expanded score."),
]
IMAGES = {canonical(name): (path, alt, caption) for names, path, alt, caption in PLATES for name in names.split()}

# Start with a callable. A reader can follow the result's definition from that entry.
TASKS = [
    "readCorePhonemeWindow",
    "readCoreLyricWindow",
    "readCoreNoteWindow", "readCoreVisitNoteWindow", "readLiteNoteWindow", "writeDraftCoreNoteSplits", "writeDraftCoreNoteVelocities",
    "renderPortableDspSerial", "sampleExpressionSourceLane", "expandLite", "ostfElapsedScoreSeconds", "elapsed_score_seconds", "inspectOstfScoreOverview",
    "inspectScoreOverview", "inspectScorePerformancePlanRoute", "inspectOstfpManifestBindings", "openProject",
    "projectOstfpMusicalSnapshot", "verifyDraftGenerationNoteScope", "generateHarmony",
]
