"""Render the four catalog editions from one current record per feature."""
import argparse
import hashlib
import json
import re
from pathlib import Path

from reader_locales import LANGUAGES, ROOT, edition, switcher

BASE = Path("sdk/features")
DATA = ROOT / BASE / "data"
LANGS = ("en", "ja", "es", "zh")
INDEX = BASE / "README.md"
REFERENCE = BASE / "compatibility.md"
TOPICS = {
    "conversion": ("File conversion", "ファイル変換", "Conversión de archivos", "文件转换"),
    "score": ("Scores and arrangements", "スコア・編曲", "Partituras y arreglos", "乐曲与编曲"),
    "notation": ("Notation and repeats", "楽譜・反復", "Notación y repeticiones", "乐谱与反复"),
    "effects": ("Instruments and effects", "音源・エフェクト", "Instrumentos y efectos", "音源与效果"),
    "singing": ("Singing and MIDI", "歌声合成・MIDI", "Canto y MIDI", "歌声合成与 MIDI"),
    "pitch": ("Pitch and audio editing", "ピッチ・音声編集", "Tono y edición de audio", "音高与音频编辑"),
    "analysis": ("Analysis and separation", "音源解析・分離", "Análisis y separación", "音频分析与分离"),
    "hosts": ("Tools and hosts", "Tools・ホスト連携", "Tools y anfitriones", "Tools 与宿主"),
    "network": ("Network collaboration", "ネットワークと共同制作", "Colaboración en red", "网络协作"),
}
# The register makes new operations explicit. A new test or release keeps the same ID.
REGISTER = {
    "conversion": "svp vsqx vpr ustx dawproject recognition pdf-export musicxml-import musicxml-io",
    "score": "core-status arrangement",
    "notation": "theory xml-status piano-staff delete stretch transpose quantize strength swing-quantize visits playhead rest-playhead reveal-playhead split-playhead",
    "effects": "dsp-status keys delay feedback both seek duck peak",
    "singing": "singing voice-binding voice-archive refresh-host stem-session hybrid audition-duet ipa native-vowels midi",
    "pitch": "pitch audition offsets smoothing audio-editing",
    "analysis": "analysis attacks separation separation-host separation-blocks",
    "hosts": "tools-status mac-playback external-session",
    "network": "exchange-ranges exchange-review network-recovery network-mtls network-delivery network-standalone network-status network-suspend session-history session-read",
}
FIELDS = ("name", "purpose", "status", "links")
LINK = re.compile(r"\[([^\[\]\n]+)\]\(([^()\s]+)\)")
LOG = re.compile(r"\b20\d\d[-/]\d{1,2}[-/]\d{1,2}\b|\b[0-9a-f]{12,40}\b")
DETAIL = re.compile(r"\d+\.\d+\.\d+|rc\.\d+|未検証|検証済み|unverified|未验证|sin verificar", re.I)


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate catalog key: {key}")
        result[key] = value
    return result


def load_records():
    expected = {name + ".json" for name in TOPICS}
    if {p.name for p in DATA.glob("*.json")} != expected:
        raise ValueError("Unexpected or missing topic file")
    records = {}
    for topic, ids in REGISTER.items():
        path = DATA / (topic + ".json")
        data = json.loads(path.read_text("utf8"), object_pairs_hook=unique)
        if set(data) != set(ids.split()):
            raise ValueError(f"{path}: update the existing operation ID or register a new operation")
        for key in ids.split():
            if key in records or set(data[key]) != set(LANGS):
                raise ValueError(f"{key}: expected one record with all four languages")
            records[key] = data[key]
            for lang, row in data[key].items():
                where = f"{topic}/{key}/{lang}"
                if set(row) != set(FIELDS):
                    raise ValueError(f"{where}: expected {FIELDS}")
                status_limit = 180 if lang in ("ja", "zh") else 340
                for field, limit in zip(FIELDS, (70, 190, status_limit, 1600)):
                    text = row[field]
                    if (not isinstance(text, str) or not text.strip() or len(text) > limit
                            or any(ch in text for ch in "\r\n|<>")):
                        raise ValueError(f"{where}/{field}: use a single concise field (max {limit})")
                for field in FIELDS[:3]:
                    if LOG.search(row[field]) or "](" in row[field]:
                        raise ValueError(f"{where}/{field}: keep history in Git and links in links")
                if DETAIL.search(row["purpose"]) or DETAIL.search(row["name"]):
                    raise ValueError(f"{where}: put release and verification details in status")
                if not LINK.fullmatch(row["links"].split(" · ")[0]) or any(
                    not LINK.fullmatch(item) for item in row["links"].split(" · ")
                ):
                    raise ValueError(f"{where}: use Markdown links separated by ' · '")
    return records


def anchor(key):
    return f'<a id="{key}"></a>'


def render(records, lang):
    i = LANGS.index(lang)

    def label(*values):
        return values[i]

    def filename(source):
        return edition(source, lang).name

    def top(source, title):
        return ["# " + title, "", switcher(source, edition(source, lang)), "",
                f"<!-- Generated by tools/build_feature_catalog.py. See sdk/features/EDITING.txt. Replace the current record in sdk/features/data/{source.stem if source != INDEX else '<topic>'}.json by ID. -->", ""]

    title = label("SDK feature reference", "SDK機能カタログと対応状況", "Catálogo de funciones y compatibilidad del SDK", "SDK 功能目录与支持情况")
    note = label("Machine-assisted text.", "機械支援で作成した資料です。", "Texto con asistencia automática.", "本文使用机器辅助编写。")
    ref = label("Compatibility tables", "対応表", "Tablas de compatibilidad", "兼容性表")
    home = label("Catalog", "機能一覧", "Catálogo", "功能目录")
    maturity = f"[{GUIDE[lang][0]}]({filename(MATURITY_PAGE)})"
    yield edition(MATURITY_PAGE, lang), maturity_section(lang, home, ref, note)
    index = top(INDEX, title)
    index += [f"[API](../reference/{filename(INDEX)}) · [C ABI](../abi/{filename(INDEX)}) · [SDK](../README.md) · {maturity} · [{CONNECTION_TITLE[i]}]({filename(MATURITY_PAGE)}#integration) · [{ref}]({filename(REFERENCE)})", "",
              label("Select an operation for its purpose, current support and evidence. Some examples require a separate build.",
                    "操作名を選ぶと、機能の説明、現在の対応状況、確認に使った資料を読めます。実行例には別途ビルドが必要なものがあります。",
                    "Elige una operación para ver su uso, soporte actual y pruebas. Algunos ejemplos requieren compilación aparte.",
                    "点击操作查看用途、当前支持范围与验证依据。部分示例需单独构建。") + " " + note, "",
              anchor("features"), anchor("development"), "## " + home, "",
              label("| Area | Operations |", "| 分野 | 操作 |", "| Área | Operaciones |", "| 领域 | 操作 |"), "|---|---|"]
    for topic, names in TOPICS.items():
        source = BASE / (topic + ".md")
        page = top(source, names[i])
        keys = REGISTER[topic].split()
        links = []
        local = []
        for key in keys:
            name = records[key][lang]["name"]
            links.append(f'{anchor(key)}[{name}]({filename(source)}#{key})')
            local.append(f'[{name}](#{key})')
        if topic == "hosts":
            links.append(tools_links(i, filename(MATURITY_PAGE)))
        index.append(f'| [{names[i]}]({filename(source)}) | {" · ".join(links)} |')
        page += [f"[← {home}]({filename(INDEX)}) · {maturity} · [{ref}]({filename(REFERENCE)})", "",
                 " · ".join(local), "", note, ""]
        if topic == "notation":
            # Retain the old recognition fragment for incoming links.
            conversion = filename(BASE / "conversion.md")
            page += [anchor("recognition"),
                     " · ".join(f'[{records[k][lang]["name"]}]({conversion}#{k})'
                                for k in ("recognition", "pdf-export")), ""]
        if topic == "conversion":
            page += [conversion_plan(lang), "", label(
                "Keep the original. The Python examples report known losses on reopen. Install LibreSVIP for the four vocal formats. A successful conversion does not verify playback in the destination editor.",
                "原本を残し、再読込の結果と既知の欠落を確認してください。歌声4形式の変換には別途LibreSVIPが必要です。変換先の製品での再生は未検証です。",
                "Conserva el original y revisa las pérdidas al volver a abrirlo. Los cuatro formatos vocales requieren LibreSVIP. No se verificó la reproducción en el editor de destino.",
                "请保留原件，重读后检查已知损失。四种歌声格式需另装 LibreSVIP。目标软件的播放尚未验证。"),
                f"[MIDI]({filename(BASE / 'singing.md')}#midi) · [OSTF Lite / WAV]({filename(REFERENCE)}#formats)", ""]
        elif topic == "analysis":
            page += [speech_links(i, filename(MATURITY_PAGE)), ""]
        elif topic == "hosts":
            page += [TOOLS_GUIDE["tools"][1][i], "", tools_links(i, filename(MATURITY_PAGE)), ""]
        elif topic == "singing":
            page += [" · ".join(f"[{AREAS[k][i]}]({filename(MATURITY_PAGE)}#area-{k})"
                                 for k in ("voice", "voice-expression", "voice-host")), ""]
            page += [label(
                "The score supplies notes and pronunciation. The host chooses the singer, voice font and engine per voice. The examples below cover offline rendering and stored playback.",
                "スコアに音符と発音を記録し、ホスト側で声部ごとに歌手・声フォント・音源を選びます。以下はオフライン合成と保存音声再生の参照例です。",
                "La partitura aporta notas y pronunciación. El anfitrión elige cantante, fuente y motor por voz. Los ejemplos cubren síntesis sin conexión y audio guardado.",
                "乐谱记录音符与发音，宿主按声部选择歌手、声库和引擎。以下为离线合成及已存音频回放示例。"),
                f"[SVP / VSQX / VPR / USTX]({filename(BASE / 'conversion.md')})", ""]
        for key in keys:
            row = records[key][lang]
            page += [anchor(key), '## ' + row["name"], "", row["purpose"], "",
                     label("| Current support | Usage and evidence |", "| 現在の対応状況 | 使い方・根拠 |",
                           "| Estado actual | Uso y pruebas |", "| 当前状态 | 用法与依据 |"),
                     "|---|---|", f'| {row["status"]} | {row["links"]} |', ""]
        yield edition(source, lang), "\n".join(page)
    index += ["", "## " + ref, "", f'- {anchor("capabilities")}{maturity}']
    for key, titles in (
        ("dsp", ("DSP and effects", "DSP・エフェクト", "DSP y efectos", "DSP 与效果")),
        ("formats", ("Formats", "フォーマット", "Formatos", "格式")),
        ("hosts", ("Plug-in hosts", "ホスト・プラグイン", "Anfitriones", "宿主与插件")),
        ("engines", ("Engines and dependencies", "エンジン・外部依存関係", "Motores y dependencias", "引擎与外部依赖")),
        ("integration", ("Integration and Studio", "統合・Studio連携", "Integración y Studio", "集成与 Studio")),
    ):
        target = (STUDIO.removesuffix("#").format(lang="" if lang == "en" else "." + lang)
                  if key == "integration" else f"{filename(REFERENCE)}#{key}")
        index.append(f'- {anchor(key)}[{titles[i]}]({target})')
    yield edition(INDEX, lang), "\n".join(index) + "\n"


MATURITY_PAGE = BASE / "maturity.md"
AREAS = {
    "conversion": ("File conversion", "ファイル変換", "Conversión de archivos", "文件转换"),
    "files": ("Scores and projects", "スコア・プロジェクト", "Partituras y proyectos", "乐谱与工程"),
    "midi-editing": ("Piano roll and MIDI editing", "ピアノロール・MIDI編集", "Piano roll y edición MIDI", "钢琴卷帘与 MIDI 编辑"),
    "notation": ("Notation and editing", "記譜・楽譜編集", "Notación y edición", "记谱与编辑"),
    "arrangement": ("Music generation by part", "音楽生成・コードと各パート", "Generación musical por parte", "音乐生成与各声部"),
    "composition": ("Multi-bar arrangements", "複数小節の編曲とリズム", "Arreglos de varios compases", "多小节编曲与节奏"),
    "regeneration": ("Selective regeneration", "既存の演奏を残した部分再生成", "Regeneración selectiva", "保留原演奏的局部再生成"),
    "generation-review": ("Review, audition and adoption", "生成案の比較・試聴・採用", "Comparación, escucha y adopción", "生成方案的比较、试听与采纳"),
    "transport": ("Playback, tempo and meter", "再生制御・テンポ・拍子", "Transporte, tempo y compás", "播放控制、速度与拍号"),
    "sound": ("Instruments and DSP", "音源・DSP", "Instrumentos y DSP", "音源与 DSP"),
    "pitch": ("Pitch and audio editing", "音程・音声編集", "Tono y edición de audio", "音高与音频编辑"),
    "voice": ("Singing, pronunciation and casting", "歌声合成・発音と配役", "Síntesis vocal, pronunciación y reparto", "歌声合成、发音与配唱"),
    "voice-expression": ("Vocal expression and listening tests", "歌い方の調整と聴感評価", "Expresión vocal y pruebas de escucha", "演唱表现与听感评估"),
    "voice-host": ("Singing hosts, playback and resynthesis", "歌声のホスト連携・再生・再合成", "Integración vocal, reproducción y resíntesis", "歌声宿主集成、回放与重新合成"),
    "analysis": ("Audio analysis, speech and lyrics", "音声解析・発音位置・音高・テンポ・文字起こし", "Análisis de audio, voz y letras", "音频分析、语音与歌词"),
    "noise": ("Noise checks and reduction", "ノイズの点検と低減", "Detección y reducción de ruido", "噪声排查与降噪"),
    "separation": ("Source separation and WAV export", "音源分離とWAV書き出し", "Separación de fuentes y exportación WAV", "音源分离与 WAV 导出"),
    "tools": ("Tools discovery and negotiation", "Tools・探索と機能交渉", "Detección y negociación de Tools", "Tools 发现与协商"),
    "score-tools": ("Tools score edits and saving", "Tools・スコア編集と保存", "Edición y guardado con Tools", "Tools 乐谱编辑与保存"),
    "project-sync": ("Tools project sync", "Tools・プロジェクト同期", "Sincronización del proyecto con Tools", "Tools 工程同步"),
    "plugin-control": ("Plug-in control from Tools", "Tools・プラグイン操作", "Control de complementos desde Tools", "通过 Tools 控制插件"),
    "plugin-formats": ("Host support by plug-in format", "プラグイン形式別の接続", "Compatibilidad por formato de complemento", "各插件格式的宿主支持"),
    "network": ("Network collaboration", "ネットワークと共同制作", "Colaboración en red", "网络协作"),
}
TOOLS_GUIDE = {
    "tools": ("DRAFT.ja", (
        "Negotiation selects a shared version and available operations. The host grants access and decides which proposals to apply.",
        "機能交渉では共通の版と利用できる操作を選びます。ホストが権限を付与し、どの提案を適用するか決めます。",
        "La negociación elige una versión común y las operaciones disponibles. El anfitrión concede permisos y decide qué propuestas aplicar.",
        "协商选择共同版本和可用操作。宿主授予权限并决定采纳哪些提案。")),
    "score-tools": ("EDITING_PROFILE", (
        "Editing Profile r1 lets a Tool propose changes to selected project data. The Core and OSTFP schemas stay unchanged.",
        "Editing Profile r1 では、Tool がプロジェクト内の指定範囲に対する変更を提案します。Core と OSTFP のファイル仕様は変わりません。",
        "Editing Profile r1 permite proponer cambios en datos seleccionados del proyecto. Los esquemas de Core y OSTFP se mantienen.",
        "Editing Profile r1 允许 Tool 提议修改工程中指定范围的数据。Core 与 OSTFP 的模式保持不变。")),
    "project-sync": ("PROJECT_SYNC", (
        "Project Sync r1 tells Tools sharing an open project about committed changes. See [network collaboration](#area-network) for separate machines.",
        "Project Sync r1 は同じプロジェクトを開いている各 Tool に確定した変更を通知します。別端末との同期は[ネットワークと共同制作](#area-network)を参照してください。",
        "Project Sync r1 avisa de cambios confirmados a las Tools del mismo proyecto abierto. Para otros equipos, consulta [colaboración en red](#area-network).",
        "Project Sync r1 将已提交的修改通知打开同一工程的各个 Tool。跨设备同步见[网络协作](#area-network)。")),
    "plugin-control": ("PARAMETER_CATALOG", (
        "Tool → host → plug-in. The host loads the plug-in, exposes permitted parameters and checks requests. Each row covers only the tested path.",
        "Tool → ホスト → プラグインの順に操作が伝わります。ホストはプラグインを読み込み、許可したパラメーターを公開し、要求を確認します。各行の判定は記載の接続経路に限ります。",
        "Tool → anfitrión → complemento. El anfitrión carga el complemento, expone los parámetros autorizados y comprueba las solicitudes. Cada fila cubre solo la vía indicada.",
        "Tool → 宿主 → 插件。宿主加载插件，公开获准的参数并检查请求。每行仅适用于所列路径。")),
}


def tools_links(i, path=""):
    return " · ".join(f"[{AREAS[k][i]}]({path}#area-{k})"
                      for k in ("score-tools", "project-sync", "plugin-control", "plugin-formats"))


MATURITY = ROOT / BASE / "maturity.json"
STABLE_CONTRACTS = ROOT / BASE / "stable-contracts.json"
LEVELS = {
    "compared": ("Compared with 1.1.27", "1.1.27と照合", "Comparado con 1.1.27", "已与 1.1.27 比对"),
    "recheck": ("Failing check", "試験不一致", "Prueba fallida", "测试不一致"),
    "stable": ("Stable contract", "安定保証", "Contrato estable", "稳定保证"),
    "planned": ("Planned", "計画段階", "Previsto", "规划中"),
    "unverified": ("Unverified", "未検証", "Sin verificar", "未验证"),
    "unguaranteed": ("No guarantee", "保証なし", "Sin garantía", "无保证"),
    "host": ("Host responsibility", "ホスト担当", "Responsabilidad del anfitrión", "宿主负责"),
    "scoped": ("Limited support", "限定対応", "Soporte limitado", "有限支持"),
    "preview": ("Preview", "プレビュー", "Vista previa", "预览版"),
    "candidate": ("Release candidate", "候補版", "Versión candidata", "候选版"),
    "experimental": ("Experimental", "実験段階", "Experimental", "实验阶段"),
    "example": ("Reference example", "参照例", "Ejemplo de referencia", "参考示例"),
    "unavailable": ("Unsupported", "未対応", "Sin soporte", "暂不支持"),
    "excluded": ("Out of scope", "対象外", "Fuera de alcance", "范围之外"),
}

GUIDE = {
    "en": ("Maturity by feature", "Feature or scope | Status | Current support and evidence",
           "Stable contracts apply only to the stated interfaces and inputs. Limited support covers implemented extensions. A preview may change. A candidate is packaged for evaluation.",
           "Experimental means prototype. An example covers the sample workflow. Planned means explicitly documented work. Unsupported means no qualifying implementation.",
           "Unverified means evidence is missing. No guarantee means a property such as timing is not promised, even when measured. Host responsibilities and explicit exclusions are separate from development work."),
    "ja": ("機能別の成熟度", "機能・判定範囲 | 判定 | 現在の対応内容と根拠",
           "安定保証は記載した入力とインターフェースの互換性に限ります。限定対応は実装済みの拡張、プレビューは変更の可能性がある機能、候補版は評価用の配布物です。",
           "実験段階は試作、参照例はサンプルで確認した範囲です。計画段階は計画が明記されたもの、未対応は条件を満たす実装がないものです。",
           "未検証は確認記録がない状態です。保証なしは、測定結果があっても処理期限などを約束していない状態です。ホスト担当と仕様上の対象外は開発の残件に含めません。"),
    "es": ("Madurez por función", "Función o alcance | Estado | Soporte actual y pruebas",
           "El contrato estable solo cubre las interfaces y entradas indicadas. El soporte limitado corresponde a extensiones implementadas. La vista previa puede cambiar. Una versión candidata se prepara para evaluación.",
           "Experimental indica un prototipo. El ejemplo cubre el flujo mostrado. Previsto requiere un plan explícito. Sin soporte indica que falta una implementación apta.",
           "Sin verificar indica falta de pruebas. Sin garantía indica que una propiedad como el plazo no se garantiza incluso si se midió. Las tareas del anfitrión y las exclusiones no se cuentan como trabajo pendiente."),
    "zh": ("各功能的成熟度", "功能与范围 | 状态 | 当前支持情况与依据",
           "稳定保证仅适用于所列输入和接口。有限支持表示已实现的扩展，预览版可能变更，候选版供评估。",
           "实验阶段指原型，参考示例仅涵盖示例流程。规划中表示有明确计划，暂不支持表示没有符合条件的实现。",
           "未验证表示缺乏验证记录。无保证表示即使已有测量结果也不承诺时限等特性。宿主职责和明确排除的范围不计入待开发任务。"),
}

STATUS_GROUPS = (
    (("Implementation", "実装・提供状況", "Implementación", "实现与提供情况"),
     ("stable", "compared", "scoped", "preview", "candidate", "experimental", "example")),
    (("Plans and gaps", "計画・未対応", "Planes y carencias", "规划与缺口"),
     ("planned", "unavailable")),
    (("Evidence and guarantees", "検証・保証の制限", "Pruebas y garantías", "验证与保证限制"),
     ("recheck", "unverified", "unguaranteed")),
    (("Responsibility and scope", "役割・仕様の境界", "Responsabilidad y alcance", "职责与范围"),
     ("host", "excluded")),
)


def status_overview(rows, lang):
    i = LANGS.index(lang)
    title = ("Status overview", "開発状況の一覧", "Resumen de estado", "开发状态概览")[i]
    intro = ("Each row rates one scope. A stable feature can have an experimental extension. Counts include separate boundaries and are not a completion percentage.",
             "同じ機能でも、保証済みの処理と拡張・制約を別々に判定します。件数は判定範囲ごとの集計です。",
             "Cada fila evalúa un alcance. Una función estable puede tener extensiones experimentales. Las cifras incluyen límites separados y no miden el porcentaje completado.",
             "同一功能的稳定部分、扩展和限制分别判定。数量按范围统计，不代表完成率。")[i]
    qualification = (
        "◎ covers only a published SDK commitment or a versioned ABI checked against an older consumer or frozen implementation. ◆ records comparison with SDK 1.1.27 on the stated cases. Neither predicts field reliability. R marks a failing regression check.",
        "◎は公開SDKで約束した範囲、または旧クライアントや固定した旧実装と照合した版付きABIに限定します。◆は記載の条件でSDK 1.1.27と比較した記録です。実運用の信頼性は別途確認が必要です。Rは回帰試験の不一致です。",
        "◎ cubre compromisos publicados del SDK o una ABI versionada contrastada con un cliente anterior o implementación fija. ◆ indica comparación con SDK 1.1.27 en casos concretos. La fiabilidad en producción se evalúa aparte. R señala una prueba fallida.",
        "◎ 仅限已发布的 SDK 承诺，或经过旧客户端或固定旧实现比对的版本化 ABI。◆ 表示所列条件下已与 SDK 1.1.27 比对。实际运行可靠性需单独验证。R 表示回归测试不一致。")[i]
    lines = [anchor("status"), "## " + title, "", qualification, "", intro, ""]
    for group, levels in STATUS_GROUPS:
        entries = []
        for level in levels:
            matches = [key for key, r in rows.items() if r["level"] == level]
            if not matches:
                continue
            label = f"{LEVEL_MARKS[level]} {LEVELS[level][i]} **{len(matches)}**"
            if len(matches) <= 3 or level == "unverified":
                links = [f'[{rows[key][lang][0]}](#scope-{key})' for key in matches]
                label += " (" + " / ".join(links) + ")"
            entries.append(label)
        if entries:
            lines.append(f"**{group[i]}**  " + " · ".join(entries))
            lines.append("")
    return lines


DAW = ROOT / BASE / "daw.json"
DAW_TEXT = {
    "en": ("SDK maturity by DAW feature", "Feature maturity and evidence", "Host",
           "Ratings cover the SDK contribution in each row. The host supplies the remaining steps. The detailed totals count each underlying scope once."),
    "ja": ("DAW機能別のSDK成熟度", "機能別の成熟度と根拠", "ホスト",
           "判定は各行に示すSDKの処理に限ります。ホスト側で用意する処理も併記します。開発状況の集計にはこの表を重ねて数えません。"),
    "es": ("Madurez del SDK por función de la DAW", "Madurez y pruebas por función", "Anfitrión",
           "La evaluación cubre la parte del SDK. El anfitrión aporta los demás pasos. Esta vista no se suma al recuento detallado."),
    "zh": ("DAW 各功能的 SDK 成熟度", "功能成熟度与依据", "宿主",
           "评级仅涵盖各行所列的 SDK 处理，并列出宿主负责的部分。开发状态统计不重复计入本表。"),
}


TOOLS_ACCESS = ROOT / BASE / "tools-access.json"
TOOLS_AREAS = {"tools", "score-tools", "project-sync", "plugin-control", "plugin-formats"}
TOOLS_MARKS = {"proposal": "✓", "limited": "◐", "example": "E", "host": "H",
               "unknown": "?", "blocked": "×", "na": "—"}
TOOLS_LABELS = {
    "proposal": ("Edit proposal", "変更提案可", "Propuesta de edición", "可提议修改"),
    "limited": ("Selected operations", "一部操作可", "Operaciones concretas", "部分操作可用"),
    "example": ("Reference example", "参照例のみ", "Solo ejemplo", "仅参考示例"),
    "host": ("Host action", "ホスト担当", "A cargo del anfitrión", "宿主负责"),
    "unknown": ("No confirmed route", "経路未確認", "Vía sin verificar", "路径未确认"),
    "blocked": ("Unavailable", "利用不可", "No disponible", "不可用"),
    "na": ("Not applicable", "対象外", "No aplica", "不适用"),
}
TOOLS_HINT = (
    "Tools shows what an OSTF Tool can request through the host. The host must grant access, negotiate the operation and approve changes. An SDK API alone does not establish a route. Tools infrastructure itself uses —.",
    "Tools 列は OSTF Tool からホストに依頼できる範囲です。操作の合意と権限が必要で、変更の採否はホストが決めます。SDKのAPIだけが確認できる場合は「?」、Tools自体の仕組みは「—」です。",
    "Tools indica qué puede solicitar una OSTF Tool al anfitrión. Se negocia la operación y el anfitrión autoriza el acceso y los cambios. Una API por sí sola se marca con ?. La infraestructura de Tools lleva —.",
    "Tools 列表示 OSTF Tool 可向宿主请求的操作。双方须协商操作，由宿主授权并决定是否采纳。仅确认 SDK API 时标为 ?，Tools 自身机制标为 —。",
)


def tools_cells(features, tasks):
    access = json.loads(TOOLS_ACCESS.read_text("utf8"), object_pairs_hook=unique)
    if access.keys() - (features.keys() | {"daw:" + k for k in tasks}):
        raise ValueError("Unknown Tools access ID")
    result = {}

    def cell(key, level, infrastructure=False):
        if infrastructure:
            if key in access:
                raise ValueError(f"Tools infrastructure cannot rate itself: {key}")
            return "na", TOOLS_MARKS["na"]
        if key in access:
            state, link = access[key]
            if state not in {"proposal", "limited", "example", "host"} or not link:
                raise ValueError(f"Missing Tools evidence: {key}")
            return state, f"[{TOOLS_MARKS[state]}]({link})"
        state = {"host": "host", "planned": "blocked", "unavailable": "blocked",
                 "excluded": "na"}.get(level, "unknown")
        return state, TOOLS_MARKS[state]

    for key, row in features.items():
        result[key] = cell(key, row["level"], row["area"] in TOOLS_AREAS or key == "midi-tool-value-transport")
    for key, row in tasks.items():
        ref = row["evidence"]
        name = "daw:" + key
        if name not in access and "level" not in row and ref in result and result[ref][0] != "na":
            result[name] = result[ref]
        else:
            result[name] = cell(name, row.get("level", features.get(ref, {}).get("level")))
    return result


def maturity_table(i, header, levels, routes, tools, entries):
    rating = header.split(" | ")[1]
    return [f"[{LEGEND[i]}](#legend) · **{rating}**　" + mark_key(LEVEL_MARKS, LEVELS, i, levels), "",
            "**DAW / PLG / EXT**　" + mark_key(ROUTE_MARKS, READINESS, i, routes), "",
            "**Tools**　" + mark_key(TOOLS_MARKS, TOOLS_LABELS, i, tools), "",
            f"| {header} |", "|---|:---:|:---:|:---:|:---:|:---:|---|", *entries, ""]


def daw_section(lang, features, header, rows, tools):
    states = json.loads(INTEGRATION.read_text("utf8"), object_pairs_hook=unique)
    i = LANGS.index(lang)
    title, detail, host_label, note = DAW_TEXT[lang]
    names, levels, routes, entries = set(), set(), {}, []
    for key, row in rows.items():
        evidence = row["evidence"]
        if key in {"roll", "timing"} or features.get(evidence, {}).get("area") == "midi-editing" or evidence == "quantize":
            raise ValueError(f"Use the dedicated editing table: {key}")
        if set(row) == {"evidence", *LANGS} and evidence in features:
            level, routes[key] = features[evidence]["level"], states[evidence]
        elif set(row) == {"level", "routes", "evidence", *LANGS} and row["level"] in LEVELS and row["level"] != "stable":
            level, routes[key] = row["level"], row["routes"]
        else:
            raise ValueError(f"Invalid DAW maturity: {key}")
        levels.add(level)
        name, sdk, host = row[lang]
        if name in names or any(not v.strip() or len(v) > 160 or LOG.search(v)
                                or re.search(r"[|\r\n]", v) for v in (name, sdk, host)):
            raise ValueError(f"Invalid DAW entry: {key}/{lang}")
        names.add(name)
        if evidence in features:
            target = "#scope-" + evidence
        elif ".md#" in evidence or evidence.endswith(".tsv"):
            target = evidence.format(lang="" if lang == "en" else "." + lang)
        else:
            raise ValueError(f"Unknown DAW evidence: {evidence}")
        entries.append((key, name, target, level, sdk, host))
    used = {"daw": set()}
    cells = render_connections({key: {"area": "daw"} for key in rows}, routes, lang, None, used)
    body = [f"| [{name}]({target}) | **{LEVEL_MARKS[level]}** | {cells[key]} | {tools['daw:' + key][1]} | **SDK**　{sdk}<br>**{host_label}**　{host} |"
            for key, name, target, level, sdk, host in entries]
    return [f"[{LEGEND[i]}](#legend) · [{CONNECTION_TITLE[i]}](#integration) · [{title}](#daw) · [{detail}](#details)", "",
            *status_overview(features, lang),
            anchor("daw"), "## " + title, "", note, "",
            f"[{AREAS['midi-editing'][i]}](#area-midi-editing) · [{features['quantize'][lang][0]}](#scope-quantize)", "",
            *maturity_table(i, header, levels, used["daw"], {tools["daw:" + k][0] for k in rows}, body),
            anchor("details"), "## " + detail, ""]


INTEGRATION = ROOT / BASE / "integration.json"
DESTINATIONS = (
    ("DAW", "DAW", "DAW", "DAW"),
    ("Plug-in", "プラグイン", "Complemento", "插件"),
    ("External device", "外部デバイス", "Dispositivo externo", "外部设备"),
)
# The three columns evaluate the same scope independently. Only an explicit
# route can claim a connection. SDK maturity never implies host evidence.
READINESS = {
    "tested": ("Tested", "実測", "Probado", "实测"),
    "connected": ("Wired", "接続", "Conectado", "已接入"),
    "dev": ("Dev build", "開発版", "En desarrollo", "开发版"),
    "probe": ("Test host", "試験ホスト", "Host de prueba", "测试宿主"),
    "output": ("OS output", "OS出力", "Salida SO", "系统输出"),
    "api": ("Component", "部品あり", "Componente", "已有组件"),
    "sample": ("Example only", "例のみ", "Solo ejemplo", "仅示例"),
    "file": ("File only", "ファイル", "Archivo", "文件交换"),
    "host": ("Host work", "要実装", "Por integrar", "需实现"),
    "unknown": ("Unknown", "未確認", "Sin verificar", "未确认"),
    "pending": ("Planned", "計画中", "Previsto", "规划中"),
    "blocked": ("Unavailable", "非対応", "No disponible", "不支持"),
    "na": ("Not applicable", "非該当", "No aplica", "不适用"),
}
ADOPTION = "../../docs/SDK_ADOPTION.md#"
STUDIO = "../../docs/STUDIO_INTEGRATION{lang}.md#"
# target column, evidence class, trace or contract
CONVERSION_PLAN = "../../examples/sdk/external-conversion.md#plan{lang}"


def conversion_plan(lang):
    text = ("Device and LLM conversion requests via a host · planned only",
            "外部機器・LLMからホスト経由で変換を依頼する設計案（未実装）",
            "Solicitudes de conversión desde dispositivos y LLM mediante un anfitrión · solo diseño",
            "外部设备和 LLM 通过宿主请求转换的设计方案（未实现）")[LANGS.index(lang)]
    return f"[◇ {text}]({CONVERSION_PLAN.format(lang='' if lang == 'en' else '.' + lang)})"


EDITING = "../../examples/sdk/tools-editing/README.md#"
ROUTES = {
    "tool-edit": (1, "probe", EDITING + "run-the-windows-vst3-comparison"),
    "tool-sync": (1, "probe", EDITING + "verify-the-native-project-sync-binding"),
    "tool-params": (1, "probe", EDITING + "control-vst3-and-clap-from-one-client"),
    "tool-points": (1, "probe", EDITING + "request-a-saved-point-edit-from-vst3"),
    "tool-pair": (1, "probe", EDITING + "clap-pair"),
    "tool-state": (1, "probe", EDITING + "restore-state-in-fresh-instances"),
    "tool-chain": (1, "probe", EDITING + "save-the-new-order-in-ostfp"),
    "tool-insert": (1, "probe", EDITING + "save-an-inserted-effect-and-undo-in-ostfp"),
    "tool-remove": (1, "probe", EDITING + "preview-removal-of-an-existing-effect"),
    "tool-replace": (1, "probe", EDITING + "live-replacement"),
    "conversion-plan": (2, "pending", CONVERSION_PLAN),
    "studio-open": (0, "connected", STUDIO + "ostfp"),
    "studio-tools": (0, "connected", STUDIO + "tools"),
    "dev-conversion": (0, "dev", STUDIO + "area-conversion"),
    "dev-theory": (0, "dev", STUDIO + "area-notation"),
    "dev-voice": (0, "dev", STUDIO + "area-voice-host"),
    "dev-singer-plugin": (1, "dev", STUDIO + "area-voice-host"),
    "dev-region": (0, "dev", STUDIO + "area-pitch"),
    "dev-studio-b": (0, "dev", STUDIO + "studio-b"),
    "dev-lite": (0, "dev", STUDIO + "area-files"),
    "dev-xml": (0, "dev", STUDIO + "musicxml"),
    "dev-serial": (0, "dev", STUDIO + "dsp"),
    "gain-daw": (0, "tested", ADOPTION + "replay-the-saved-gain-steps-in-a-clap-callback"),
    "vst-daw": (0, "tested", ADOPTION + "translate-vst3-events-to-portable-dsp-voices"),
    "side-daw": (0, "tested", ADOPTION + "measure-the-projected-clap-route-in-two-daws"),
    "vst-voice": (1, "tested", ADOPTION + "translate-vst3-events-to-portable-dsp-voices"),
    "gain-plugin": (1, "tested", ADOPTION + "replay-the-saved-gain-steps-in-a-clap-callback"),
    "side-plugin": (1, "tested", ADOPTION + "measure-the-projected-clap-route-in-two-daws"),
    "synth": (1, "probe", "../instrument-dsp/FEATURES.tsv"),
    "tools": (1, "probe", "compatibility{lang}.md#hosts"),
    "keys-output": (2, "output", "effects{lang}.md#keys"),
    "effects-output": (2, "output", "../../examples/sdk/effects-host/FEATURES.tsv"),
}
BASE_STATES = {"api", "sample", "file", "host", "unknown", "pending", "blocked", "na"}
CONNECTION_TITLE = ("Integration readiness", "接続先別の結合状況", "Estado de integración", "各目标集成情况")
CONNECTION_GUIDE = {
    "ja": (
        "下の機能別表で接続先を横に比較できます。リンクは根拠です。判定は記録のある処理と環境に限ります。",
        "**実測**は実際のDAWで処理を確認。**接続**は公開アプリのコード、**開発版**は開発版のソースや試験記録で接続を確認。**試験ホスト**はプラグインの読込や処理を参照環境で確認した段階です。",
        "**OS出力**はWindowsのWASAPI経路での測定です。無音試験を含みます。外部機器の型番別動作、マイク入力、MIDI実機接続、処理期限は別途確認が必要です。",
        "**部品あり**は組み込める処理、**例のみ**は試作の出発点、**ファイル**はデータ交換までです。**要実装**はホストの担当、**未確認**は根拠不足、**非対応**は現行経路なし、**—** はその接続を評価する対象外です。",
        "実測例は正弦波音源のVST3、ゲイン・フィルターのCLAP、コンプレッサーのサイドチェインです。プラグイン欄にはホスト側からの利用も含みます。全形式・全設定の保証はありません。"),
    "en": (
        "Compare targets in each feature row. Links identify evidence for the specific path and environment.",
        "**Tested** means processing in a real DAW. **Wired** identifies an integration in public application code. **Dev build** uses development code or test records. **Test host** covers plug-in loading or processing in a reference host.",
        "**OS output** covers Windows WASAPI measurements, including muted tests. Device models, microphone input, physical MIDI and deadlines require separate checks.",
        "**Component** needs integration. **Example only** is a starting point. **File only** covers exchange. **Host work** needs host implementation. **Unknown** lacks evidence. **Unavailable** has no current path. **—** means inapplicable.",
        "Tests cover VST3 sine voices, CLAP gain and filters, and compressor sidechains. The plug-in column includes hosting. Results apply only to the recorded configurations."),
    "es": (
        "Compara los destinos en cada fila. Los enlaces documentan la ruta y el entorno concretos.",
        "**Probado** indica procesamiento en una DAW real. **Conectado** identifica código público integrado. **En desarrollo** se limita a una compilación de desarrollo. **Host de prueba** indica carga o ejecución en un anfitrión de referencia.",
        "**Salida SO** indica mediciones WASAPI en Windows, incluso en silencio. El modelo físico, la entrada de micrófono, MIDI real y los plazos requieren pruebas propias.",
        "**Componente** requiere integración. **Solo ejemplo** ofrece un punto de partida. **Archivo** cubre intercambio. **Por integrar** corresponde al anfitrión. **Sin verificar** indica falta de pruebas. **No disponible** indica que no hay ruta actual. **—** significa que no aplica.",
        "Se probaron voces sinusoidales VST3, ganancia y filtros CLAP y compresión con cadena lateral. La columna de complementos incluye el alojamiento. Solo se cubren las configuraciones documentadas."),
    "zh": (
        "在下方功能表中横向比较各个目标。链接指向相应路径与环境的依据。",
        "**实测**表示已在实际 DAW 中运行。**已接入**表示在公开应用代码中确认接入，**开发版**仅限开发构建。**测试宿主**表示已在参考宿主中验证插件加载或处理。",
        "**系统输出**指 Windows WASAPI 测量，含静音测试。具体外设型号、麦克风输入、实体 MIDI 连接及处理时限需单独验证。",
        "**已有组件**需要集成，**仅示例**供原型参考，**文件交换**仅传递数据。**需实现**由宿主负责，**未确认**表示证据不足，**不支持**表示当前无可用途径，**—** 表示不适用。",
        "实测包括 VST3 正弦波音源、CLAP 增益与滤波器、压缩器侧链。插件栏也包括宿主加载插件的情况，仅涵盖所记录的配置。"),
}


# One visible character per cell. Shared meanings keep the same mark across columns.
LEVEL_MARKS = {
    "stable": "◎", "compared": "◆", "recheck": "R", "scoped": "◐", "preview": "P", "candidate": "C",
    "experimental": "△", "example": "E", "planned": "◇", "unavailable": "×",
    "unverified": "?", "unguaranteed": "!", "host": "H", "excluded": "—",
}
ROUTE_MARKS = {
    "tested": "✓", "connected": "●", "dev": "D", "probe": "T", "output": "O",
    "api": "A", "sample": "E", "file": "F", "host": "H", "unknown": "?",
    "pending": "◇", "blocked": "×", "na": "—",
}
LEGEND = ("Symbol key", "記号の凡例", "Leyenda", "符号说明")


def mark_key(marks, labels, i, selected=None):
    return " · ".join(f"**{mark}** {labels[key][i]}" for key, mark in marks.items()
                      if selected is None or key in selected)


def symbol_legend(i):
    level = ("Maturity", "判定（成熟度）", "Madurez", "成熟度")[i]
    targets = ("Integration", "結合状況", "Integración", "集成情况")[i]
    hint = ("Linked symbols open the supporting evidence.", "リンク付きの記号から確認記録を開けます。",
            "Los símbolos enlazados llevan a las pruebas.", "点击带链接的符号可查看验证依据。")[i]
    return [anchor("legend"), "### " + LEGEND[i], "",
            f"**{level}**", "", mark_key(LEVEL_MARKS, LEVELS, i), "",
            f"**{targets}**　DAW · PLG = {DESTINATIONS[1][i]} · EXT = {DESTINATIONS[2][i]}", "",
            mark_key(ROUTE_MARKS, READINESS, i),
            "", "**OSTF Tools**　" + mark_key(TOOLS_MARKS, TOOLS_LABELS, i), "", TOOLS_HINT[i], "", hint, ""]


def integration_cells(rows, lang, highlights=None, by_area=None):
    states = json.loads(INTEGRATION.read_text("utf8"), object_pairs_hook=unique)
    return render_connections(rows, states, lang, highlights, by_area)


def render_connections(rows, states, lang, highlights, by_area):
    if states.keys() != rows.keys():
        raise ValueError(f"Missing or extra integration IDs: {sorted(states.keys() ^ rows.keys())}")
    result = {}
    i = LANGS.index(lang)
    for key, codes in states.items():
        if not isinstance(codes, list) or len(codes) != len(DESTINATIONS):
            raise ValueError(f"Expected DAW, plug-in and device states for {key}")
        cells = []
        for column, code in enumerate(codes):
            if code in BASE_STATES:
                if by_area is not None:
                    by_area[rows[key]["area"]].add(code)
                cells.append(ROUTE_MARKS[code])
                continue
            if code not in ROUTES or ROUTES[code][0] != column:
                raise ValueError(f"Unknown or misplaced integration route: {key}/{code}")
            _, state, path = ROUTES[code]
            if by_area is not None:
                by_area[rows[key]["area"]].add(state)
            evidence = path.format(lang="" if lang == "en" else "." + lang)
            label = READINESS[state][i]
            cells.append(f"[{ROUTE_MARKS[state]}]({evidence})")
            if highlights is not None:
                highlights[column].setdefault(f"{ROUTE_MARKS[state]} {label}", []).append(f"[{rows[key][lang][0]}](#scope-{key})")
        result[key] = " | ".join(cells)
    return result


def speech_links(i, path=""):
    names = (("Speech to text", "Lyrics from singing", "Align existing lyrics", "LRC"),
             ("話し声の文字起こし", "歌声からの歌詞抽出", "既存歌詞の時刻合わせ", "LRC出力"),
             ("Transcripción", "Letra del canto", "Sincronizar la letra", "LRC"),
             ("语音转文字", "歌声提词", "已有歌词对齐", "LRC 导出"))[i]
    keys = ("speech-text", "singing-transcription", "lyrics-align", "lyrics-lrc")
    return " · ".join(f"[{name}]({path}#scope-{key})" for name, key in zip(names, keys))


def stable_evidence(key, row, contracts, i):
    evidence = contracts.get(key, {})
    encoded = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    if (set(evidence) != {"contract", "source", "check", "scopeSha256"}
            or not all(evidence.values()) or evidence["source"] == evidence["check"]
            or hashlib.sha256(encoded).hexdigest() != evidence["scopeSha256"]):
        raise ValueError(f"Separate stable scope and limitations: missing or changed contract review for {key}")
    check = ("Check", "検証", "Prueba", "验证")[i]
    return f" [{evidence['contract']}]({evidence['source']}) · [{check}]({evidence['check']})"


def maturity_section(lang, home, ref, note):
    contracts = json.loads(STABLE_CONTRACTS.read_text("utf8"), object_pairs_hook=unique)
    rows = json.loads(MATURITY.read_text("utf8"), object_pairs_hook=unique)
    title, header, *guide = GUIDE[lang]
    highlights = [{} for _ in DESTINATIONS]
    by_area = {key: set() for key in AREAS}
    connections = integration_cells(rows, lang, highlights, by_area)
    i = LANGS.index(lang)
    page = edition(MATURITY_PAGE, lang)
    columns = header.split(" | ")
    # Word joiners keep the short CJK heading on one line on GitHub.
    rating = "&#8288;".join(columns[1]) if lang in ("ja", "zh") else columns[1]
    header = " | ".join([columns[0], rating, "DAW", "PLG", "EXT", "Tools", columns[2]])
    jumps = " · ".join(f"[{v[i]}](#area-{k})" for k, v in AREAS.items())
    intro = ("Follow each feature link for evidence. The rating covers only the stated interface and environment.",
             "機能名から根拠や詳細を確認できます。判定は記載したインターフェースと環境に限ります。",
             "Cada función enlaza a sus pruebas. La clasificación solo cubre la interfaz y el entorno indicados.",
             "点击功能名称查看依据。评级仅适用于所列接口和环境。")[i]
    tasks = json.loads(DAW.read_text("utf8"), object_pairs_hook=unique)
    tools = tools_cells(rows, tasks)
    lines = ["# " + title, "", switcher(MATURITY_PAGE, page), "",
             f"[← {home}]({edition(INDEX, lang).name}) · [{ref}]({edition(REFERENCE, lang).name})", "",
             "<!-- Generated from sdk/features/daw.json, integration.json, maturity.json and tools-access.json. Update the existing feature ID. -->",
             anchor("capabilities"), *daw_section(lang, rows, header, tasks, tools), intro + " " + note, "",
             jumps, "", *symbol_legend(i),
             *("- " + line for line in guide), ""]
    # Keep the connection guide above the longer workflow and feature tables.
    position = lines.index(anchor("daw"))
    overview = [anchor("integration"), "## " + CONNECTION_TITLE[i], "", jumps, ""]
    for destination, grouped in zip(DESTINATIONS, highlights):
        for label, links in grouped.items():
            overview.append(f"- **{destination[i]} · {label} ({len(links)})**　" + " · ".join(links))
    lines[position:position] = [*overview, "", *("- " + t for t in CONNECTION_GUIDE[lang]), ""]
    tool_states = {key: set() for key in AREAS}
    groups = {key: [] for key in AREAS}
    used = {key: set() for key in AREAS}
    names = set()
    for key, row in rows.items():
        if (set(row) != {"area", "level", "target", *LANGS} or row["level"] not in LEVELS
                or row["area"] not in AREAS
                or not re.fullmatch(r"[a-z][a-z0-9-]*", key)):
            raise ValueError(f"Invalid maturity record: {key}")
        name, scope = row[lang]
        target = row["target"].format(lang="" if lang == "en" else "." + lang)
        if (name in names or not all(s.strip() and not re.search(r"[|\r\n]", s)
                                     for s in (name, scope, target)) or LOG.search(scope) or len(scope) > 200):
            raise ValueError(f"Invalid feature in {lang}: {key}")
        if row["level"] == "stable" and re.search(
                r"対象外|保証外|未対応|未検証|保証しません|未保証|不保证|不支持|未验证|范围之外|"
                r"\b(?:excluded|unsupported|unverified|out of scope|no guarantee|sin soporte|sin garantía|fuera de alcance)\b",
                scope, re.I):
            raise ValueError(f"Separate stable scope and limitations: {key}/{lang}")
        if row["level"] == "stable":
            scope += stable_evidence(key, row, contracts, i)
        names.add(name)
        level = LEVEL_MARKS[row["level"]]
        used[row["area"]].add(row["level"])
        tool_states[row["area"]].add(tools[key][0])
        ref = anchor("scope-" + key)
        groups[row["area"]].append(f"| [{name}]({target}){ref} | **{level}** | {connections[key]} | {tools[key][1]} | {scope} |")
    if contracts.keys() != {key for key, row in rows.items() if row["level"] == "stable"}:
        raise ValueError("Stable contract register differs from maturity rows")
    for key, entries in groups.items():
        if not entries:
            raise ValueError(f"Empty maturity area: {key}")
        lines += [anchor("area-" + key), "## " + AREAS[key][i], ""]
        if key == "arrangement":
            lines += [("The offline SDK proposes chords and notes for a prepared score. Start with one bar per part or a four-bar progression. The examples below show tested sizes, not a song-length limit.",
                       "オフラインで、用意したスコアにコードやノートを提案します。各パートは1小節、コード進行は4小節が基本単位です。以下の小節数は実例の規模で、曲全体の長さの上限ではありません。",
                       "El SDK propone acordes y notas sin conexión sobre una partitura preparada. Empieza con un compás por parte o cuatro de acordes. Las cifras describen ejemplos, no la duración máxima de una canción.",
                       "离线 SDK 在预设乐谱中提出和弦和音符方案。每个声部以一小节为单位，和弦进行以四小节为单位。示例长度不代表整曲长度上限。")[i], "",
                      " · ".join(f"[{AREAS[k][i]}](#area-{k})" for k in ("composition", "regeneration", "generation-review")), "",
                      ("[SDK tests](../python/tests/test_music_generation.py) · [Four-bar example](#scope-gen-four) · [Full song from text](#scope-gen-full-song)",
                       "[SDKの試験条件](../python/tests/test_music_generation.py) · [4小節の編曲例](#scope-gen-four) · [文章からの楽曲生成](#scope-gen-full-song)",
                       "[Pruebas del SDK](../python/tests/test_music_generation.py) · [Cuatro compases](#scope-gen-four) · [Canción a partir de texto](#scope-gen-full-song)",
                       "[SDK 测试](../python/tests/test_music_generation.py) · [四小节编曲](#scope-gen-four) · [文字生成整曲](#scope-gen-full-song)")[i], ""]
        if key == "voice":
            lines += [("The Windows examples synthesize offline from notes and explicit phonemes. The host chooses a singer and engine per voice. The two-voice tests cover short passages. Matching samples establish repeatability, not vocal quality.",
                       "Windowsの参照例では、音符と発音を指定し、ホストが声部ごとに歌手と音源を選んでオフライン合成します。2声の短いフレーズで音声の再現性を確認しました。歌声の自然さや歌詞の明瞭さは未評価です。",
                       "Los ejemplos de Windows sintetizan sin conexión a partir de notas y fonemas explícitos. El anfitrión elige cantante y motor por voz. Se comprobó la reproducción exacta de fragmentos a dos voces. Falta evaluar la naturalidad.",
                       "Windows 参考示例按指定音符和音素离线合成，宿主为各声部选择歌手与引擎。已用二声部短句验证音频可复现，尚未评价歌声自然度与歌词清晰度。")[i], "",
                      " · ".join(f"[{AREAS[k][i]}](#area-{k})" for k in ("voice-expression", "voice-host")), ""]
        if key == "analysis":
            lines += [("For cut markers, tuning and grid suggestions, start with the offline measurements below. For processed audio, see the next two tables.",
                       "録音を切る位置や音程、グリッドの目安を得るには下のオフライン解析を使います。音声を加工したい場合は次の2表を参照してください。",
                       "Las mediciones sin conexión sugieren cortes, afinación y rejilla. Para procesar audio, consulta las dos tablas siguientes.",
                       "下表离线分析用于选择剪辑点、检查音准和估算网格。音频处理见后两表。")[i], "",
                      " · ".join(f"[{AREAS[k][i]}](#area-{k})" for k in ("noise", "separation")), ""]
            lines += [speech_links(i), "",
                      ("Speech and lyric examples use one channel of mono or stereo PCM16 WAV, 8–48 kHz, up to 60 seconds. They are Python examples outside the SDK API.",
                       "文字起こし・歌詞処理はPythonの参照例です。入力は8～48 kHzのPCM16 WAVで、モノまたはステレオの片方を最長60秒まで指定できます。SDKの公開APIには含まれません。",
                       "Los ejemplos Python de voz y letra usan un canal de WAV PCM16 mono o estéreo, de 8 a 48 kHz, hasta 60 segundos. No forman parte de la API pública.",
                       "语音和歌词功能为 Python 参考示例，未纳入 SDK 公共 API。可选取 8–48 kHz 单声道或立体声 PCM16 WAV 中的一个声道，最长 60 秒。")[i], ""]
        if key == "noise":
            lines += [("To attenuate a band manually, see [filters and EQ](#scope-filters). Automatic cleanup is unverified.",
                       "特定の帯域を手動で弱めるには[フィルター・EQ](#scope-filters)を使えます。自動ノイズ低減は未確認です。",
                       "Para atenuar una banda manualmente, consulta [filtros y EQ](#scope-filters). La limpieza automática no se ha verificado.",
                       "手动衰减指定频段见[滤波器与均衡器](#scope-filters)。自动降噪尚未验证。")[i], ""]
        if key == "separation":
            lines += [("HPSS and pitch-comb produce audio estimates. Isolating vocals, bass and drums by instrument remains unsupported.",
                       "HPSSとpitch-combは分離した音を出力します。歌声・ベース・ドラムなどを楽器別のステムに分ける機能は未対応です。",
                       "HPSS y pitch-comb generan audio estimado. Aún no se admite separar voces, bajo y batería por instrumento.",
                       "HPSS 和 pitch-comb 可输出估算的音频。尚不支持按人声、贝斯和鼓等乐器分轨。")[i], ""]
        if key == "conversion":
            lines += [conversion_plan(lang), ""]
        if key in TOOLS_GUIDE:
            spec, descriptions = TOOLS_GUIDE[key]
            link = ("Draft", "仕様草案", "Borrador", "草案")[i]
            lines += [f"{descriptions[i]} [{link}](../../spec/6.0/OSTF_TOOLS_{spec}.md)", ""]
        if key == "tools":
            lines += [tools_links(i), ""]
        if key == "plugin-formats":
            lines += [f"↑ [{AREAS['plugin-control'][i]}](#area-plugin-control)", ""]
        lines += maturity_table(i, header, used[key], by_area[key], tool_states[key], entries)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    write = parser.parse_args().write
    records = load_records()
    pages = dict(item for lang in LANGS for item in render(records, lang))
    expected = set(pages) | {edition(REFERENCE, lang) for lang in LANGS}
    if set(p.relative_to(ROOT) for p in (ROOT / BASE).glob("*.md")) - expected:
        raise SystemExit("Unregistered catalog page")
    for lang in LANGS:
        path = edition(REFERENCE, lang)
        body = (ROOT / path).read_text("utf8")
        before, start, rest = body.partition(anchor("capabilities"))
        _, end, after = rest.partition(anchor("dsp"))
        if not start or not end:
            raise SystemExit(f"Missing maturity section in {path}")
        link = f"[{GUIDE[lang][0]}]({edition(MATURITY_PAGE, lang).name})"
        link += f" · [{CONNECTION_TITLE[LANGS.index(lang)]}]({edition(MATURITY_PAGE, lang).name}#integration)"
        body = before + start + "\n**" + link + "**\n\n" + end + after
        tables = re.findall(r"(?:^\|.*\|\n)+", body, re.M)
        if len(tables) != 4 or any(len(set(line.count("|") for line in table.splitlines())) != 1 for table in tables):
            raise SystemExit(f"Unexpected compatibility table shape in {path}")
        for line in body.splitlines():
            plain = LINK.sub(r"\1", line)
            if (LOG.search(plain) or re.search(r"\brc[.-]\d|Windows x64|CPython \d+\.\d+\.\d+", plain)
                    or len(plain) > 440):
                raise SystemExit(f"Put test results in the owning topic, not {path}: {plain[:60]}")
        if switcher(REFERENCE, path) not in body:
            raise SystemExit(f"Missing language navigation in {path}")
        pages[path] = body
    stale = []
    for path, body in pages.items():
        target = ROOT / path
        if not target.exists() or target.read_text("utf8") != body:
            if write:
                target.write_bytes(body.encode())
            else:
                stale.append(str(path))
        for link in LINK.findall(body):
            file, _, fragment = link[1].partition("#")
            if "/" not in file:
                dest = path.with_name(file) if file else path
                if dest not in pages or (fragment and anchor(fragment) not in pages[dest]):
                    raise SystemExit(f"Broken catalog link in {path}: {link[1]}")
    if stale:
        raise SystemExit("Edit data by feature ID and run with --write: " + ", ".join(stale))
    print(f"{len(records)} operations, {len(pages)} pages, {len(LANGS)} languages")


if __name__ == "__main__":
    main()
