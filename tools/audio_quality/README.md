# OSTF SDK 音質評価

既存の SDK の音響品質を機能開発と独立して追跡する。市販制作環境と競争できる品質は長期目標。測定値や聴感の裏付けなしに同等性を表明しない。

## 進め方

- 変更前に対象コミット、担当ファイル、並行変更、仕様上固定された演算、API・ABI、音声の再現条件を確認する。評価器と記録はこのディレクトリに置く。契約変更が必要な案は分離し、合意前に既存処理を置き換えない。
- 同一素材・設定・初期状態で旧版と候補をレンダーし、遅延を記録する。未補正の出力で測定し、聴感用コピーだけ時間と音量を揃える。再生順を伏せ、素材、環境、試行数、判定と副作用を残す。
- 比較前に改善指標と許容差を定め、無音、過大入力、左右独立性、有限性、既存の回帰試験を確認する。速度・メモリは音質と分けて記録する。基準測定、候補、実測改善、聴感確認を区別し、改善を確認した範囲だけを報告する。

| 対象 | 次に調べる量 |
|---|---|
| 基本 SDK・PCM | 対応する各レート・ビット深度での量子化残差、直流偏り、クリップ |
| DSP・エフェクト | 折り返し、フィルター応答、ゲイン追従、残響の減衰、長時間安定性と処理時間 |
| ピッチ・時間伸縮 | 音程誤差、アタックの広がり、接続部の不連続 |
| 音源・歌声 | 高音域の折り返し、発音境界、母音と子音の自然さ |

## 2026-12-22 · tanh 基準測定

Windows x64 / Python 3.12.14 / SDK 1.1.27 ソース。develop の 9b6d68ae68f8c3469f523edc023dbca4d14729c8 と取得済み origin/develop の 7e3145568e52ce577cc37bcd2a9a04a082725742 で下表の表示桁まで一致。両方で test_serial_tanh が成功。ネイティブ ABI、実ホスト、他 OS、聴感は未評価。公開宣言、実装、既存図の信号経路に変更なし。

リポジトリ直下で実行する。試聴用の新規フォルダーが不要なら --preview 以下を省く。

```sh
python tools/audio_quality/measure_tanh.py --preview tanh-preview
python -m unittest discover -s sdk/python/tests -p test_bytes.py -k serial_tanh
```

[テスト用プロジェクト](../../examples/sdk/serial-tanh.ostfp) の soft を [Python レンダラー](../../sdk/python/src/ostf_sdk/_dsp_render.py) で実行。Portable DSP 1.0.0、drive・ceiling・mix はすべて 1。48 kHz、左にピーク 0.9 の正弦波、右は無音。4,800 フレームの倍精度出力を整数周期で正弦・余弦に射影し、対象振幅と基本波振幅の比を 20 log10 で示す。

| 入力 | 測定点 | 基本波ピーク | 基本波比 |
|---|---|---:|---:|
| 1 kHz | 3 kHz | 0.756049001 | −25.000183 dBc |
| 9 kHz | 21 kHz | 0.756048996 | −25.000198 dBc |

9 kHz の第3高調波は 27 kHz から 21 kHz に折り返す。同じ周波数に重なる高次成分も含む。総折り返し電力や可聴性は示さない。dry / wet WAV は左を同じ係数で約 12 dB 下げた 16 bit モノラル各1秒。高周波のため小音量で扱う。入出力の確認用で、改修前後の比較ではない。

5.4 Portable DSP §5・§8.3 で規定された tanh に暗黙のオーバーサンプリングは導入しない。次は既存音源の発振器で、帯域制限の有無を変更できる実装範囲を確認し、同一音高・音量で不要成分を比較する。

## Measurement notes · 機械翻訳補助

EN · Python offline baseline only. The 21 kHz bin includes folded harmonics. No listening test or quality gain claimed.

ES · Referencia sin conexión en Python. La componente de 21 kHz incluye armónicos plegados. Sin prueba auditiva ni mejora demostrada.

中文 · 仅测量 Python 离线基线。21 kHz 分量包含折叠谐波。尚未试听，也未证实音质改善。
