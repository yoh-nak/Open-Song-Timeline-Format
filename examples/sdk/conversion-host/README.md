# Conversion worker v1 · C++20 ↔ Python

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Wire protocol](#wire) · [採用条件](#comparison)

[Worker](../../../sdk/python/src/ostf_sdk/conversion_worker.py) · [C++20](../../../sdk/python/src/ostf_sdk/conversion_example.cpp) · [Launcher](../../../sdk/python/src/ostf_sdk/conversion_demo.py) · [Cases](cases.json) · [Tests](../../../sdk/python/tests/test_conversion_worker.py)

```text
host / ホスト                                    one worker / 1変換1プロセス
  snapshot + options  ── preview ────────────►  decode → project → reopen
  review              ◄─ lossy + candidate ──  retain exact bytes
  current snapshot    ── acceptLoss ─────────►  compare request + source
  compare and save    ◄─ ok + same bytes ─────  exit
  cancel / close      ───────────────────────►  discard
```

<a id="ja"></a>
## 日本語

これは作業ブランチの開発版です。SDK 1.1.28と同じ版番号が表示されるため、専用の仮想環境にこのブランチのwheelを入れ、最初に別プロセスで `capabilities` を確認します。主旋律とコーラスの区別はホストで解決し、スコアのトラックIDを渡します。選択しない場合は全トラックを対象にします。保存先の選択、欠落の承認、編集中の状態との照合、保存とプロジェクト反映はホストが担当します。処理中はUIとオーディオスレッドを塞がないでください。

次の例で `--accept-loss` は試験用の明示承認です。実装時は `warnings`、`report.notPreserved` と候補を提示し、同じプロセスに確定か取消を返してください。対応外の機能が必要なら既存経路を維持し、不正入力を互換経路で自動再試行しないでください。実測はWindows x64の独立したC++20例です。macOS arm64とStudio本体での結合・再生は未検証です。

<a id="en"></a>
## English

Install this branch's wheel in an isolated environment. The version string still reads 1.1.28. Probe capabilities in a separate process. Resolve singer roles in the host and send track IDs in the Core score. Omit the selection for all tracks. Run outside UI and audio threads. Review losses and warnings before returning a decision to the same process. The example's explicit approval is for fixtures. The host owns the dialog, current project revision, save and adoption. Keep the existing route for unsupported features. Windows x64 standalone client tested. No Studio or macOS arm64 integration result.

<a id="es"></a>
## Español

Instale el wheel de esta rama en un entorno aislado. La versión sigue indicando 1.1.28. Consulte las capacidades en otro proceso. El anfitrión identifica melodía y coros mediante los identificadores de pista de Core. Sin selección se usan todas las pistas. Revise las pérdidas antes de confirmar en el mismo proceso. La aprobación del ejemplo solo sirve para pruebas. El anfitrión conserva la selección de archivos, el control de cambios y el guardado. Mantenga la ruta anterior para casos no admitidos. Se probó un cliente independiente en Windows x64. Studio y macOS arm64 quedan sin verificar.

<a id="zh"></a>
## 简体中文

在独立环境安装此分支的 wheel。版本号仍为 1.1.28，请先用单独进程查询能力。宿主负责区分主唱和合唱并传入 Core 轨道标识，省略选择表示全部轨道。在同一进程中核对损失后确认或取消。示例中的批准仅用于测试。文件选择、当前项目版本检查、保存及应用均由宿主负责。不支持的功能保留原有路径。仅验证了 Windows x64 独立客户端，未验证 Studio 集成及 macOS arm64。

### Installed example / インストール後の実行

Use a CPython 3.11+ environment and a C++20 compiler. Tested with CPython 3.12.14 and MSVC 14.44 on Windows x64. No JUCE, Python headers, repository paths, shells inside the worker or CLI output parsing are needed. The wheel includes the source and launcher. The host must provide a trusted Core input. Vocal exports additionally require the [pinned LibreSVIP 2.9.3 environment](../singing/requirements-exchange-win312.txt) with its dependencies and trusted codecs. DAWproject uses the standard library. No automatic installation or network access is required by the protocol.

```powershell
# Developer PowerShell with the candidate environment active
$cpp = python -c "import ostf_sdk,pathlib; print(pathlib.Path(ostf_sdk.__file__).with_name('conversion_example.cpp'))"
cl /nologo /std:c++20 /EHsc /utf-8 "$cpp" /Fe:client.exe
python -m ostf_sdk.conversion_demo ./client.exe
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 dawproject@1.0 --velocity 92 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe notes.dawproject dawproject@1.0 ostf@6.0.0 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 svp@100 --track lead --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 vsqx@4 --track upper --track lower --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 ustx@0.6 --accept-loss
```

The input files above are independent host inputs. The demo only keeps bytes in memory and checks equality. Omit the last flag to cancel. For a POSIX build use `c++ -std=c++20 "$cpp" -o client` and pass `./client` to the same module. This build path is unverified. In a native app start the worker directly with binary pipes and call `exchange::call(std::istream&, std::ostream&, const std::string&, const Bytes&) -> Reply` with serialized JSON and bytes. Parse `Reply.json` with the host's JSON library. Use `Reply.bytes` only after reviewing the full response and status. The launcher is a test harness for a trusted executable.

<a id="wire"></a>
## Protocol 1

Run `python -m ostf_sdk.conversion_worker` with a trusted interpreter and dedicated binary pipes. No paths, prompts or project writes cross this boundary. Drain stderr separately. Frame lengths are unsigned 32-bit big-endian byte counts. A request is `headerBytes | payloadBytes | UTF-8 JSON | raw bytes`. A response prefixes that layout with `statusCode` (also uint32). Read exact lengths. The JSON header is 1–65,536 bytes and the raw body is 0–4,194,304 bytes. Reject truncation, unknown protocol or status, inconsistent counts, unexpected bodies, duplicate keys and size violations. Treat lost pipes, timeouts, bad frames and abnormal process exit as failures. A host should limit concurrent jobs and terminate a blocked worker after its own deadline. The demo uses 90 seconds. Use one worker per transaction and serialize writes to its input. A host must never issue a second preview in a pending session.

- Send `{"v":1,"op":"capabilities"}` with no payload. The response reuses the binding identity from `describe_capabilities()` and reports the worker's own directed routes, allowed options, limits and per-target codec availability. This process exits. Missing module, version mismatch or unavailable codec means keep the existing route.
- Start another process. Send the Core or DAWproject bytes with a header such as `{"v":1,"op":"preview","source":"ostf@6.0.0","target":"dawproject@1.0","trackIds":["lead"],"options":{"missingVelocity":92}}`. The source and target encode direction and exact versions. Explicit track IDs must be distinct and present. Output follows source order. Import takes all lanes. Export velocity defaults to 100 unless an integer from 1 through 127 is supplied. No other options are recognized.
- Each supported route is a potentially lossy projection. Status 1 returns the complete candidate and its scope. The report includes `sourceSha256`, `outputSha256`, `profile`, `projectionChecked`, track and note counts, PPQ, meter, tempo and `notPreserved`. Warnings describe observed exclusions, defaults or the first affected pronunciation unit. Diagnostics have `code` and `path` (input JSON pointer, ZIP member with XML location, request field or `/` for a document-wide issue). These are representative locations, not a complete semantic audit.
- After approval, send the same request with only `op` changed to `acceptLoss` and fresh source bytes. Exact input and equivalent options are required. The pending candidate belongs to this single session. The worker returns the retained bytes, never reruns export, then exits. Verify byte identity and the host's own revision again before publishing. No token is transferable across sessions. External mixer state, selected takes, assets and edits outside the bytes are the host's responsibility.
- Send `{"v":1,"op":"cancel"}` without data or close stdin to discard the pending result. No acceptance after cancellation. Mid-codec cancellation is cooperative at the transaction boundary. For immediate stop kill the process and discard all candidate bytes. A forced exit can leave private codec temporary files. Use an isolated temporary directory and clean it on exit.

| Code | JSON status | Host action |
|---|---|---|
| 0 | ok | Capability response or accepted output |
| 1 | lossy | Review candidate and reported omissions |
| 2 | unsupported | Keep existing route or report missing capability |
| 3 | invalid | Correct malformed input or request |
| 4 | failed | Report execution failure, keep project unchanged |
| 5 | stale | Discard and preview current snapshot |
| 6 | cancelled | Discard |
| 7 | limit | Refuse oversized request or response |

<a id="comparison"></a>
## 適用範囲と採用条件 / Adoption matrix

[SDK 1.1.28 source](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/79bc4952583accfb0d1d65a9db8c9f11f8637ecc) and [develop used for comparison](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/fd2bb7129558c3afb429ea58487efdd58248b164) share the same three note conversion modules. Both use file-based CLI commands with separate preview and approval calls. Neither offers this byte worker or a corresponding C/C++ conversion entry point. Only the working branch adds the v1 calls. The Studio comparison is a source review at `01a66d06b764ddf8aaab3f73e0be284e6b709227`, independent of integration status.

| 方向 | SDK 1.1.28 / develop | Studioの既存経路 | v1の採用条件 |
|---|---|---|---|
| DAWproject 1.0 → Core 6.0.0 | `import-dawproject` | `readDawProject` は960 PPQ、最大15トラック、秒・拍、ループ、共有クリップ、テンポ・拍子変化、マーカー、パン、音声を扱う | `dawproject@1.0` → `ostf@6.0.0`。最大8トラックの音符のみ。受け側が480 PPQを許容する場合 |
| Core → DAWproject 1.0 | `export-dawproject` | `writeDawProject` はSessionMix、チャンネル、リリース速度、複数クリップ、WAVなどを扱う | 逆方向の指定。欠落を承認でき、外部ミキサー等が不要な場合だけ。Studioと既定ベロシティを合わせるなら92を指定 |
| Core → SVP | `convert-vocal`、既定100 | `writeSynthV` は113、末尾NUL、拍子・テンポ変化、重なる音の声部分割 | `svp@100` を明示的に許容する場合のみ。113要求は拒否。1拍705600000 blick |
| Core → VSQX | `convert-vocal`、VSQ4、言語ID 0 | `writeVocalProject` はVSQ4、発音欄に固定値を置く | `vsqx@4`。480 PPQ、4/4のプリメジャー1小節、パート開始1920。歌詞を保持し、発音欄の一致は要求しない場合 |
| Core → USTX | `convert-vocal`、0.6 | `writeVocalProject` は0.6、480 PPQ、歌唱パートとテンポ・拍子列 | `ustx@0.6`。480 PPQの音高・歌詞・発音区間だけでよい場合。キー構成や歌手・音素処理の互換性は未確認 |

Coreは単体スコアのみです。OSTFP全体や編集途中のテイクはホスト側で解決してください。一定テンポ（0超〜1000 BPM）、冒頭から4/4、弱起なし、480 PPQ換算で1000万tick以内、入力1〜8トラック、各選択トラック1〜2048音が対象です。Coreの時刻は480 PPQへ整数で換算できるものだけです。DAWprojectは保存またはDeflateの2メンバー、各XML最大4 MiB、全長クリップ1個、チャンネル0、MIDIベロシティ1〜127に制限します。元のクリップ配置、識別子、音声、ミキサー、デバイス、自動制御は保持しません。テンポ変化やループを含むプロジェクトは既存経路に残します。

歌声は信頼できる入力から、1トラック1声・単音・1音に歌詞1単位を取り出します。主旋律・コーラスの推測はしません。共有トラックの複数歌手、合唱の声部分割、歌詞がない場合の代替音節、複数音への歌詞配分、発音・調声・歌手の保持が必要なら既存経路を使います。歌声の逆変換、VPR、VSQ、UST、MusicXML、PDFは既存のCLIのままで、ワーカーv1の対象外です。

### Evidence

Studio source review at the commit above covered `src/ui/DawProject.cpp`, `src/ui/SynthVExport.cpp`, `tests/dawproject_tests.cpp` and `tests/synthv_export_tests.cpp`. Studio tests were read only. No Studio binary or source was changed.

[Fixtures](cases.json) use [three voices](../singing/voices.ostf). Mutation paths use zero-based indexes, appending at the array length. Compare integer ticks, pitch, gate, lyrics, track order, MIDI velocity and confirmed bytes exactly. DAWproject beat input allows 0.5 × 10⁻¹⁸ beat error and the normalized velocity multiplied by 127 must be within 10⁻¹² of its integer step. Compare lyric text after decoding. No acoustic tolerance or playback claim.

| Windows x64 installed candidate | Checked outcome |
|---|---|
| DAWproject out and back | 3 tracks, 24 notes, 960 → 480 PPQ, 96 BPM, 3840 ticks, velocity 92 |
| SVP 100 | lead, 8 notes, first pitch 62, native blick times |
| VSQX 4 | upper and lower, 16 notes, first pitches 65 and 50, note times relative to premeasure |
| USTX 0.6 | all three, 24 notes, first pitches 62, 65 and 50, part offsets included |
| C++20 | Exact preview and acceptance on all five routes, cancellation and rejection of SVP 113 |
| Worker tests | Eight tests with optional codecs enabled, including malformed input, clock changes, stale bytes, changed selection, unsupported options, one-tick boundary and simulated engine failure |

For a source checkout with the candidate installed, run `python examples/sdk/conversion-host/check_installed.py ./client.exe` and `python sdk/python/tests/test_conversion_worker.py` with `OSTF_RUN_VOCAL_WORKER=1`. To also validate the worker archive against both XSDs, install lxml in the test environment and set `OSTF_DAWPROJECT_XSD` to the directory containing `Project.xsd` and `MetaData.xsd` linked from the [existing example](../note-exchange.md). The Windows check used lxml 6.1.1. The [1.1.28 CLI comparison](../check_dawproject_cli.py) used a local wheel from the tagged source, including both DAWproject XSD checks and [six vocal round trips](../check_vocal_cli.py). These are separate from host acceptance. Next verify the host's fallback routing, cancellation, unchanged open project on failure, editor import and macOS arm64.
