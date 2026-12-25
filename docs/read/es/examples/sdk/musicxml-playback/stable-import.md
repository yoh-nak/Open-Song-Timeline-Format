# MusicXML 4.0 → OSTF

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/musicxml-playback/stable-import.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/musicxml-playback/stable-import.md) [![Español](../../../../../images/nav/lang-es.svg)](stable-import.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/musicxml-playback/stable-import.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/musicxml-playback/stable-import.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)

[API](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Scope](../../../../../../sdk/SCOPE.json) · [Examples](README.md) · [SDK 1.1.27](../../../../../releases/receipts/SDK-1.1.27.json)

<a id="en"></a>
## English

Preview an opening tempo in an existing Core 6.0 score or map one finite repeat to Core or a supported OSTFP 2.0 project. Stage a separate candidate after review. For uncompressed MusicXML 4.0, the six TypeScript and six Python entry points listed in `musicXmlConversion` preserve their signatures, result fields, input identity checks, omission policy and documented diagnostics for supported inputs. MXL, export, full notation round trips and external host behavior are outside this guarantee.

Migration from 1.1.27 requires no call changes. Development now rejects a selected playback tempo above 1000 BPM (`tempo-out-of-range`) or any missing, nonnumeric or out-of-range saved BPM (`invalid-tempo-map`). Correct the source or score and preview again. The limit applies to quarter notes per minute after conversion, independently of the printed mark.

<a id="ja"></a>
## 日本語

既存のCore 6.0スコアへ冒頭テンポを取り込むか、小節対応表で有限反復1組をCoreまたは対応するOSTFP 2.0へ取り込みます。プレビューを確認してから別の候補を作ります。非圧縮MusicXML 4.0について、`musicXmlConversion`に記載のTypeScript・Python各6関数の呼出方法、結果の項目、入力の同一性確認、省略の扱い、文書化した診断コードを対応範囲内で維持します。MXL、書出、楽譜全体の往復、外部ホストの動作は保証対象外です。

1.1.27から呼出方法の変更はありません。開発版では、選択した再生テンポが1000 BPMを超えると`tempo-out-of-range`、保存済みの再生テンポに値の欠落、数値以外、範囲外の値があると`invalid-tempo-map`で停止します。元データを修正して再度プレビューしてください。判定には楽譜上の表記と区別して、四分音符換算の再生テンポを使います。

<a id="es"></a>
## Español

Previsualice el tempo inicial en Core 6.0 o una repetición finita con mapa de compases en Core u OSTFP 2.0 compatible. Tras la revisión se crea un candidato separado. Para MusicXML 4.0 sin comprimir se conservan las firmas de las seis funciones por lenguaje de `musicXmlConversion`, los campos, la comprobación de identidad, las reglas de omisión y los diagnósticos documentados. Se excluyen MXL, exportación, ida y vuelta completa y aplicaciones externas.

Se mantienen las llamadas de 1.1.27. En desarrollo, más de 1000 negras por minuto produce `tempo-out-of-range`. Un tempo guardado ausente, no numérico o fuera del intervalo produce `invalid-tempo-map`. Corrija los datos y repita la vista previa.

<a id="zh"></a>
## 简体中文

预览已有 Core 6.0 乐曲的起始速度，或通过小节映射将一组有限反复导入 Core 或支持的 OSTFP 2.0 项目。确认后生成独立候选。对于未压缩的 MusicXML 4.0，保持 `musicXmlConversion` 中两种语言各六个函数的签名、结果字段、输入一致性检查、省略规则和已记录的诊断代码。范围不含 MXL、导出、完整乐谱往返和外部宿主。

沿用 1.1.27 的调用方式。开发版中，每分钟超过 1000 个四分音符会触发 `tempo-out-of-range`，已保存的速度缺失、非数值或越界会触发 `invalid-tempo-map`。请修正数据后重新预览。

## Replay / 再検証 / Verificación / 验证

Windows x64 · Node.js 24.19.0 · Python 3.12.14 · 0 < BPM ≤ 1000

- [SDK 1.1.27 ↔ develop](../../../../../../tools/check_installed_musicxml.mjs) · 10 tempo + 3 repeat · SHA-256
- [develop](../../../../../../tools/check_musicxml_tempo_range.mjs) · 10 BPM cases

```sh
node tools/check_installed_musicxml.mjs NPM_PACKAGE PYTHON PYTHON_SITE NEW_OUTPUT_DIR
node tools/check_musicxml_tempo_range.mjs NPM_PACKAGE PYTHON PYTHON_SITE
```

Machine-assisted translations · 機械翻訳併用 · Traducciones asistidas · 机器辅助翻译
