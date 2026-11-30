<a id="open-song-timeline-format-sdk-for-python"></a>
# Python版OSTF SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/python/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/python/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/python/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/python/README.md)



[保存されたMIDI操作を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [音素のタイミング](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[選んだ区間のノートと歌詞を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window)

[イラストされた言語参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/reference/python/README.md)

Python SDK について **0.6.0** GitHub リリースで車輪として利用できます。Core Scores と OSTFP パッケージを読み、オリジナルのバイトを保存し、スコットされた編集、認証、変換を提供します。実行時間の操作は、Python標準図書館を使用します。 [SDK 0.6.0をダウンロード](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [スケジュールとSDK範囲](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0)

パフォーマンスの順序で繰り返しバーを表示するには、電話 `read_core_visit_note_window`」それぞれの結果は、そのソースノートを保持し、その通りにゲートが聞こえた。 [働いた例](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0/examples/sdk/visit-note-window) トラックは、一つのパスで明確に休むことができます。 [トラック例](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-wheel"></a>
## ローカル車輪の設置と検査

Python 3.11 またはそれ以降のプロジェクト仮想環境を使用します。ダウンロードされた車輪をインストールします。

```sh
python -m pip install --no-index ./ostf_sdk_development-0.6.0-py3-none-any.whl
```

このブランチから作成した0.10.0候補版を試す場合は、インストールコマンドに手元の候補版ファイル名を指定してください。導入したSDKは0.10.0と表示され、serial-dsp-tanhの対応を確認できます。上のダウンロード先は公開版のSDK 0.6.0です。

下記の例では、インストールされた結合によって宣言されたオファーをリストします。

```python
import json
from ostf_sdk import SDK_VERSION, describe_capabilities

profile = json.loads(describe_capabilities())
print(SDK_VERSION, [offer["id"] for offer in profile["offers"]])
```

用途 `ostf-validate --auto-core song.ostf` スタンダードポイントを確認する。JSON レポートは、実行されたチェックを特定します。SDKも提供しています。 `ostf-convert` そして、 `ostf-lite`」それぞれの手術には、サポートされた入力、予算、診断が独自です。 [API 参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

### Lite変換

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

変換先とレポートには新規ファイル名を指定します。厳密な縮約を実行できない場合は、拒否した項目をレポートで確認できます。利用先が渡す上限は `--max-input-bytes`、`--max-output-bytes`、`--max-events` です。

<a id="develop-from-source"></a>
## 源から発展

レポジトリのルートラン `python tools/bootstrap_baseline.py`その後、 `python -m unittest discover -s sdk/python/tests`」仮想環境でソースを結びつけるために、実行 `python -m pip install -e sdk/python`」構築バックエンドはセットアップツール77.0.3に貼り付けられています。

SDKはMITライセンスの下にあります。見る `LICENSE` そして、 `UNICODE-LICENSE` 含まれる通知について。

[SDK 0.2.0 ノートウィンドウの例とピアノロール](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#note-window)
