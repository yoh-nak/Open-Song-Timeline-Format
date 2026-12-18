# Offline singing 0.2 · offline-selection/1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Preflight](preflight.md) · [Host](negotiate.py) · [Test](check_selection.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

DAWで歌詞ごとに発音を選び、元のスコアと声部別設定を残したまま試聴できます。診断の phonemeIssues から voiceId（親の声部）、unitId、selectionId を転記し、alternatives の配列を一つ選んで symbols に入れます。下の例では主旋律の「su」を一度選ぶと、伸ばした3音すべてに母音が反映されます。

--apply-ipa は合成前に全件を再照合します。古い選択や重複があれば終了コード3で一括拒否します。--strict で未解決があればコード2で止まります。残りを選んだら先の選択にも追加して再実行してください。通常モードで残った未対応区間は無音です。--inspect を外すと合成します。

<a id="en"></a>
## English

Audition a pronunciation per lyric unit without editing the score or voice policies. Copy voiceId from the parent voice and unitId and selectionId from phonemeIssues. Copy one complete alternatives entry into symbols. A single lead choice supplies the vowel across three held notes.

The host rechecks the whole file before rendering. Stale or duplicate choices reject the batch with exit 3. With --strict, unresolved phones stop the run with exit 2. Append the remaining decisions to the same list and retry. Permissive mode silences unresolved intervals. Remove --inspect to render.

<a id="es"></a>
## Español

Para probar una pronunciación sin modificar la canción ni los ajustes, copie voiceId de la voz y unitId y selectionId de phonemeIssues. Copie una opción completa de alternatives en symbols. Una sola elección prolonga la vocal de «su» durante tres notas.

El anfitrión comprueba la lista antes de sintetizar. Si alguna selección ha caducado o está duplicada, rechaza todo el lote con el código 3. Con --strict, el código 2 indica fonemas pendientes en el informe. Añada las decisiones restantes a la lista y repita. El modo permisivo silencia los intervalos pendientes. Quite --inspect para sintetizar.

<a id="zh"></a>
## 简体中文

可按歌词单元试听发音，原文件和声部设置保持不变。从声部复制 voiceId，从 phonemeIssues 复制 unitId 和 selectionId，再将 alternatives 中的一个完整数组复制到 symbols。主旋律的「su」只需选择一次，元音就会延续到三个音符。

合成前会重新核对全部选择。过期或重复的选择会导致整批被拒绝，退出码为 3。使用 --strict 时，若仍有未解决的音素，程序以退出码 2 返回诊断。请将其余选择追加到原列表后重试。宽松模式将未解决的区间静音。去掉 --inspect 即可合成。

## PowerShell · 2 voices / 2声部 / 2 voces / 两个声部

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_selection.py" selection-demo
python "$d/negotiate.py" --strict --inspect --mix --hold voice.lead a.lead.2 --voice-choices voice.lead selection-demo/voice.lead.json --voice-choices voice.lower selection-demo/voice.lower.json --apply-ipa selection-demo/selected.json selection-demo/voices.ostf preview python "$d/continuous.py" --singer compact
```

```text
plans.json          selected.json       applied/mix.wav
voice.lead   u.2    [s, u]          →   u ── u ── u
voice.lower  u.3    [i]             →   i
             u.4    [e]             →   e
```

Use a new directory. The test compares both partial renders with a full render using explicit voice policies. PCM, engine states and mix WAV bytes matched. The diagram counts affected events and does not show duration. These synthetic results measure placement and repeatability only.

## Host file contract

- JSON up to 65,536 bytes. Exactly `{"format":"offline-selection/1","selections":[...]}` with a nonempty array. Each row has exactly voiceId, unitId, selectionId and symbols. Duplicate keys and repeated voice/unit pairs are invalid. Use the generated selected.json for a complete example.
- Only groups with alternatives receive selectionId. This SHA-256 identifier covers the original voice request (including score bytes by digest, declared capabilities and PCM window), issue and candidate order. Even whitespace edits to the score require new selections. Identical capability declarations cannot detect a replaced executable. The ID provides no authentication.
- Success returns exit 0 and appliedAlternatives on affected voices. Check JSON code unsupported-phoneme for exit 2 or invalid-ipa-selection for exit 3. Capability queries can precede refusal. The file supplies no engine commands. This experimental host option leaves OSTF and the engine protocol unchanged.
