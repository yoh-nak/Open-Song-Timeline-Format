<a id="open-song-timeline-format-sdk-for-typescript-and-javascript"></a>
# TypeScript・JavaScript版OSTF SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/typescript/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/typescript/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/typescript/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/typescript/README.md)



[保存されたMIDI操作を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [音素のタイミング](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[選んだ区間のノートと歌詞を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window)

[イラストされた言語参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/reference/typescript/README.md)

Node.js SDK について **0.6.0** GitHub リリースで npm tarball として利用できます。Core Scores と OSTFP パッケージを読み、オリジナルのバイトを保存し、スコットされた編集、認証、変換を提供します。ホストは、サポートされている Lite、Expression、Portable DSP、および Reproduccibility のための実行 SDK をリクエストできます。 [SDK 0.6.0をダウンロード](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [スケジュールとSDK範囲](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0)

パフォーマンスの順序で繰り返しバーを表示するには、電話 `readCoreVisitNoteWindow`」それぞれの結果は、そのソースノートを保持し、その通りにゲートが聞こえた。 [働いた例](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0/examples/sdk/visit-note-window) トラックは、一つのパスで明確に休むことができます。 [トラック例](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-package"></a>
## 地元パッケージをインストール・チェック

アプリケーションディレクトリから、ダウンロードされたアーカイブをインストールします。

```sh
npm install --offline ./ostf-sdk-development-0.6.0.tgz
```

このブランチから作成した0.10.0候補版を試す場合は、インストールコマンドに手元の候補版ファイル名を指定してください。導入したSDKは0.10.0と表示され、serial-dsp-tanhの対応を確認できます。上のダウンロード先は公開版のSDK 0.6.0です。

この例をESモジュールとして実行します。SDK バージョンと、インストールされた結合によって宣言されたオファー ID を印刷します。

```js
import { SDK_VERSION, describeCapabilities } from "ostf-sdk-development";

const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
console.log(SDK_VERSION, profile.offers.map(offer => offer.id));
```

独自のスコアを確認するには、走る `npx --no-install ostf-validate --auto-core song.ostf`」JSON レポートは、実行されたチェックを特定します。それぞれの編集または変換には、それぞれのサポートされた入力、予算、および診断が含まれています。TypeScript の声明はアーカイブに含まれています。 [API 参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="build-from-source"></a>
## 源から作られた

リポジトリのルートで、走る `python tools/bootstrap_baseline.py` 固定テスト入力の準備内 `sdk/typescript`走る `npm ci`, `npm run typecheck`, `npm run build` そして、 `npm test`」ロックファイルは TypeScript 5.9.3 をインストールします。パッケージはNode.js 22 またはそれ以降をターゲットにします。オプションのSQLiteストアには、実行時間が必要です。 `node:sqlite`」ブラウザの実行は無制限です。

SDKはMITライセンスの下にあります。見る `LICENSE` そして、 `UNICODE-LICENSE` 含まれる通知について。

[SDK 0.2.0 ノートウィンドウの例とピアノロール](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#note-window)
