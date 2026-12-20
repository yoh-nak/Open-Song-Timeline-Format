"""Generate the four SDK C ABI indexes from public headers. Run with --write to refresh."""
import argparse
import csv
from pathlib import Path
import re

from reader_locales import ROOT, LANGUAGES, edition, relative, switcher

SOURCE = Path("sdk/abi/README.md")
API = Path("sdk/reference/README.md")
MODULES = [
    ("OSTFP", "cpp/include/ostf/package_c.h", "examples/sdk/check_ostfp_package_c.c"),
    ("Portable DSP", "portable-dsp/include/portable_dsp/c_api.h", "sdk/portable-dsp/examples/c-api/main.c"),
    ("HPSS", "source-separation/include/ostf_hpss.h", "sdk/source-separation/examples/installed-c/main.c"),
    ("Separation", "source-separation/include/ostf_separation.h", "sdk/source-separation/examples/installed-c/pitch.c"),
]
# Match top-level prototypes, excluding callback typedefs and struct members.
PROTOTYPE = re.compile(
    r"^(?:OSTF_PACKAGE_C_API |PORTABLE_DSP_C_API |int |const )"
    r"[^();\n]*?\b((?:ostf_|portable_dsp_c_)\w+)\([^;]*?\);", re.M
)
COPY = {
    "en": (
        "OSTF SDK C ABI reference", "API reference", "C example",
        "Choose a task to see the C signatures. Each function links to its declaration. Use the matching header for types, calling conventions and status codes. This index covers the development tree. Check the symbols in your installed build. Machine-assisted text.",
        ("Check an OSTFP project before opening", "Process or synthesize audio", "Split harmonic and percussive audio", "Discover methods or isolate a guided pitch"),
        "Check `ostf_package_c_abi_version()` for 1 independently of DSP. For preflight, pass NULL and zero capacity to get the JSON size in bytes, excluding a terminator. Retry with unchanged inputs and caller-owned storage. Even on OK, inspect blocking findings before opening.",
        "Check `portable_dsp_c_abi_version()` for 1. Enumerate capability IDs from zero to NULL before using optional features such as `offline-pitch-v1`. Serialize calls on each handle and destroy it after the last block. Gain uses a sample count. For 512 stereo frames pass 1024 samples.",
        "Offline only. Provide three separate interleaved buffers of frames × channels floats. Input must be finite and within [−1, 1]. For block processing, discard partial output on error even when written_frames is positive.",
        "Query each capability from index zero until NULL. Metadata belongs to the library. Harmonic and percussive components do not identify individual instruments. For pitch guidance, keep the guide unchanged during the call. Outside the spans the target is silent and the residual retains the input.",
    ),
    "ja": (
        "OSTF SDK C ABIリファレンス", "APIリファレンス", "Cの実行例",
        "目的を選ぶとCの関数一覧に移動します。関数名から宣言を開き、型、呼び出し規約、戻り値を確認できます。開発版の一覧です。導入した版で使えるシンボルを確認してください。本文の作成には機械支援を使用しています。",
        ("OSTFPプロジェクトを開く前に確認する", "音声を加工する・音を合成する", "音声を調波成分と打撃成分に分ける", "分離方式を探す・指定した音高の成分を取り出す"),
        "DSPとは別に `ostf_package_c_abi_version()` が1を返すことを確認します。事前確認では出力先をNULL、容量を0にして、終端文字を含まないJSONのバイト数を取得します。呼び出し側で領域を確保し、入力を変えずに再実行します。OKでも、開く操作を妨げる問題が報告されていないか確認してください。",
        "`portable_dsp_c_abi_version()` が1を返すことを確認します。機能IDを0番からNULLまで列挙し、`offline-pitch-v1` などの対応を調べます。同じハンドルへの呼び出しは直列に行い、最後のブロックを処理したら破棄します。ゲイン処理に渡すのはサンプル数です。ステレオ512フレームなら1024を渡します。",
        "オフライン専用です。入力と出力2系統に、それぞれフレーム数×チャンネル数のfloatをインターリーブ形式で用意します。領域は重ねず、入力は有限値で範囲を[−1, 1]に収めます。ブロック処理に失敗したら、written_framesが正でも途中の出力を破棄してください。",
        "機能ごとに0番からNULLまで問い合わせます。メタデータはライブラリが所有します。調波成分と打撃成分に分けても、楽器ごとの音源は特定できません。音高を指定する場合は呼び出し中にガイドを変更しないでください。指定区間の外では対象音が無音になり、残差に入力音がそのまま残ります。",
    ),
    "es": (
        "Referencia de la ABI de C del SDK de OSTF", "Referencia de API", "Ejemplo en C",
        "Elige una tarea para consultar las firmas en C. Cada nombre enlaza con su declaración. Consulta los tipos, las convenciones de llamada y los códigos de estado en la cabecera correspondiente. Esta lista refleja la rama de desarrollo. Comprueba los símbolos de la versión instalada. Texto con asistencia automática.",
        ("Comprobar un proyecto OSTFP antes de abrirlo", "Procesar o sintetizar audio", "Separar componentes armónicos y percusivos", "Buscar métodos o aislar un tono guiado"),
        "Comprueba que `ostf_package_c_abi_version()` devuelva 1 independientemente de DSP. En la comprobación previa, pasa NULL y capacidad cero para obtener el tamaño del JSON en bytes sin terminador. Reserva memoria y repite la llamada con las mismas entradas. Incluso con OK, revisa si hay problemas que impidan abrir el proyecto.",
        "Comprueba que `portable_dsp_c_abi_version()` devuelva 1. Enumera los identificadores desde cero hasta NULL para detectar opciones como `offline-pitch-v1`. Serializa las llamadas a cada instancia y destrúyela tras el último bloque. Para aplicar ganancia a 512 fotogramas estéreo, indica 1024 muestras.",
        "Solo para procesamiento fuera de línea. Usa tres búferes intercalados sin solapamiento, cada uno de fotogramas × canales valores float. La entrada debe ser finita y estar en [−1, 1]. Si falla el procesamiento por bloques, descarta la salida parcial aunque written_frames sea positivo.",
        "Consulta cada capacidad desde cero hasta NULL. Los metadatos pertenecen a la biblioteca. Los componentes armónicos y percusivos no identifican instrumentos individuales. Mantén la guía de tono intacta durante la llamada. Fuera de los intervalos, la señal objetivo queda en silencio y el residuo conserva la entrada.",
    ),
    "zh": (
        "OSTF SDK C ABI 参考", "API 参考", "C 示例",
        "按任务查看 C 函数签名。点击函数名可查看声明。请在对应头文件中核对类型、调用约定和状态码。本页列出开发分支的函数，请确认已安装版本提供的符号。本文使用机器辅助编写。",
        ("打开 OSTFP 工程前进行检查", "处理或合成音频", "分离谐波与打击成分", "查找分离方法或按音高提取声音"),
        "请单独确认 `ostf_package_c_abi_version()` 返回 1，它与 DSP 独立。预检时传入 NULL 和零容量，获取不含终止符的 JSON 字节数。由调用方分配内存，保持输入不变并再次调用。即使返回 OK，也要检查报告中是否存在阻止打开工程的问题。",
        "确认 `portable_dsp_c_abi_version()` 返回 1。从索引 0 开始枚举功能 ID，直到返回 NULL，确认是否支持 `offline-pitch-v1` 等功能。对同一句柄的调用应串行执行，处理完最后一块后销毁句柄。增益处理使用采样点数，512 帧立体声应传入 1024。",
        "仅供离线处理。准备三个互不重叠的交错缓冲区，每个包含帧数乘以声道数个 float。输入须为 [−1, 1] 内的有限值。分块处理失败时，即使 written_frames 为正，也要丢弃部分输出。",
        "按功能从索引 0 查询到 NULL。元数据归库所有。谐波与打击成分不能直接对应到单件乐器。调用期间保持音高引导数据不变。指定区间外，目标声部静音，残差信号保留原始输入。",
    ),
}


LABELS = {
    "en": ("C function", "When to use", "What you get", "C signatures",
           "The C ABI defines how an application calls a compiled library. Choose a task below, then select a function to see its parameters and return type."),
    "ja": ("C関数", "使う場面", "得られる結果", "Cの関数宣言",
           "C ABIは、アプリからビルド済みのライブラリを呼び出すための取り決めです。表の「使う場面」から目的に合う関数を探し、関数名を選ぶと引数と戻り値の型を確認できます。"),
    "es": ("Función de C", "Cuándo usarla", "Qué se obtiene", "Declaraciones en C",
           "La ABI de C define cómo una aplicación llama a una biblioteca compilada. Busca tu tarea en la tabla y selecciona la función para ver sus parámetros y el tipo de retorno."),
    "zh": ("C 函数", "使用场景", "得到的结果", "C 函数声明",
           "C ABI 规定应用程序如何调用已编译的库。在表中按使用场景选择函数，即可查看参数和返回类型。"),
}


DSP_GROUPS = {
    "abi_version": ("Library and offline effects", "ライブラリとオフライン処理", "Biblioteca y efectos sin conexión", "库与离线效果"),
    "process_gain": ("Gain and distortion", "音量と歪み", "Ganancia y distorsión", "增益与失真"),
    "delay_create": ("Delay", "ディレイ", "Retardo", "延迟"),
    "low_pass_create": ("Filters and EQ", "フィルターとEQ", "Filtros y ecualización", "滤波与均衡"),
    "compressor_preflight": ("Compression", "コンプレッサー", "Compresión", "压缩"),
    "sample_peak_limiter_create": ("Peak limiting", "ピーク制御", "Limitación de picos", "峰值限制"),
    "sine_voice_create": ("Sine instruments", "正弦波音源", "Instrumentos sinusoidales", "正弦波音源"),
}


def usage(lang):
    entries = {}
    with Path(__file__).with_name("abi_usage.tsv").open(encoding="utf8", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            name = row["symbol"]
            if name in entries or None in row or not all(v and v.strip() for v in row.values()):
                raise ValueError(f"Duplicate or incomplete ABI description: {name}")
            entries[name] = row[f"{lang}_use"], row[f"{lang}_result"]
    return entries


def render(lang):
    page = edition(SOURCE, lang)
    title, api, sample, intro, tasks, *notes = COPY[lang]
    function, use, result, signatures, guide = LABELS[lang]
    descriptions = usage(lang)
    lines = ["# " + title, "", switcher(SOURCE, page), "",
             f"[{api}]({relative(page, edition(API, lang))}) · [{signatures}](#c-abi)", "", guide, ""]
    sections = []
    declarations = ["", '<a id="c-abi"></a>', "## " + signatures, "", intro, ""]
    column = ("en", "ja", "es", "zh").index(lang)
    table = [f"| {function} | {use} | {result} |", "|---|---|---|"]
    for (name, path, example), task, note in zip(MODULES, tasks, notes, strict=True):
        header = Path("sdk") / path
        body = (ROOT / header).read_text("utf8")
        url = relative(page, header)
        matches = list(PROTOTYPE.finditer(body))
        if not matches or not (ROOT / example).is_file():
            raise ValueError(path)
        anchor = name.lower().replace(" ", "-")
        lines.append(f"- [{task}](#{anchor}) · {name} ({len(matches)})")
        sections.extend(["", "## " + name, "",
                         f"[`{header.name}`]({url}) · [{sample}]({relative(page, Path(example))})",
                         "", note, ""])
        if name == "Portable DSP":
            sections.append(" · ".join(
                f"[{titles[column]}](#dsp-{key})" for key, titles in DSP_GROUPS.items()
            ))
        else:
            sections.extend(table)
        for match in matches:
            key = match[1].removeprefix("portable_dsp_c_")
            if key in DSP_GROUPS:
                anchor = "dsp-" + key
                sections.extend(["", f'<a id="{anchor}"></a>', "### " + DSP_GROUPS[key][column], "", *table])
            scenario, outcome = descriptions.pop(match[1])
            sections.append(f"| [`{match[1]}`](#{match[1]}) | {scenario} | {outcome} |")
            line = body.count("\n", 0, match.start()) + 1
            declarations.extend([f"### `{match[1]}`", "",
                                 f"{scenario} — {outcome}", "", "```c", match[0], "```", "",
                                 f"[`{header.name} L{line}`]({url}#L{line}) · [↑ {name}](#{anchor})", ""])
    if descriptions:
        raise ValueError(f"Unknown ABI functions: {sorted(descriptions)}")
    return page, "\n".join(lines + sections + declarations)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    for_write = parser.parse_args().write
    for language in LANGUAGES:
        path, content = render(language)
        target = ROOT / path
        if for_write:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf8", newline="\n")
        elif not target.exists() or target.read_text("utf8") != content:
            raise SystemExit(f"Refresh {path} with --write")
        print(path, content.count("### `"))
