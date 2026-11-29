# SDKを入れて、最初の4小節を読む

[![English](../../images/nav/lang-en.svg)](../en/start.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/start.md) [![Español](../../images/nav/lang-es.svg)](../es/start.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/start.md)

ゴールは、Am・F・C・G がいつ鳴るかを自分のアプリで表示することです。必要なのは一方のSDKと小さなLite譜だけです。音源やDAWを用意する前に試せます。

[配布物を選ぶ](#download) · [Node.js](#node) · [Python](#python) · [目的別に選ぶ](#choose) · [Codex・Claude Codeで開発](build.md)

<a name="download"></a>

## 配布ファイルと譜面を同じフォルダーに置く

![GitHub ReleasesのAssetsから、Node.js用のtgzかPython用のwheelを一つ選び、コード譜と一緒に置く手順図。](../../images/onboarding/assets-ja.svg)

新しい作業フォルダー `ostf-lab` を作り、そこでターミナルを開きます。OSTF 6.0.0のリリースページで **Assets** を開き、下表のうち使う言語のファイルを展開せずに保存してください。同じ場所に `four-bars.ostfl.json` と、選んだ言語の `chart.mjs` または `chart.py` を保存します。GitHubのファイル画面からは **Download raw file** で取得できます。

| 使う環境 | Assetsで選ぶファイル |
| --- | --- |
| Node.js 22+ | [`ostf-sdk-development-0.1.0.tgz`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/ostf-sdk-development-0.1.0.tgz) |
| Python 3.11+ | [`ostf_sdk_development-0.1.0-py3-none-any.whl`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/ostf_sdk_development-0.1.0-py3-none-any.whl) |

ランタイムが未導入なら、選んだ言語の公式配布先から用意してください。Windowsで `py` が見つからず `python --version` が3.11以上なら、最初の行は `python -m venv .venv` でも実行できます。 [Node.js](https://nodejs.org/en/download) · [Python](https://www.python.org/downloads/)

[リリース配布物](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [4小節のLite譜](../../../examples/sdk/four-bars.ostfl.json) · [JavaScriptの見本](../../../examples/sdk/first-chart/chart.mjs) · [Pythonの見本](../../../examples/sdk/first-chart/chart.py)

同じリリースの [SHA256SUMS.txt](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/SHA256SUMS.txt) でダウンロードを照合できます。Windowsでは `Get-FileHash ファイル名`、macOSでは `shasum -a 256 ファイル名`、Linuxでは `sha256sum ファイル名` の結果を、同じ名前の行と比べてください。

<a name="node"></a>

## Node.jsで読む（JavaScript・TypeScript共通パッケージ）

`node --version` で22以上を確認します。次は新しいフォルダーで実行する例です。すでに `package.json` があるアプリでは2行目から進めます。PowerShellで `npm` を起動できない環境では `npm.cmd` を使えます。

```sh
npm init -y
npm install --offline ./ostf-sdk-development-0.1.0.tgz
node --input-type=module -e "import {SDK_VERSION} from 'ostf-sdk-development'; console.log(SDK_VERSION)"
node chart.mjs four-bars.ostfl.json
```

<a name="python"></a>

## Pythonで読む

Python 3.11以上を使用します。作業フォルダーに仮想環境を作り、そのPythonを指定してインストールと実行を行います。環境をアクティブにする操作は省けます。

**Windows · PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
.\.venv\Scripts\python.exe -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
.\.venv\Scripts\python.exe chart.py four-bars.ostfl.json
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
.venv/bin/python -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
.venv/bin/python chart.py four-bars.ostfl.json
```

## 出力を確かめる

![配布版を新規導入して得た出力の抜粋。SDK版は0.1.0、両言語で最後のGが11520 Tickにある。](../../images/onboarding/install-output.svg)

版の確認で `0.1.0`、見本のプログラムで次の4行が出れば、インストールからLite譜の読み込みまで通っています。左列は曲の先頭からのTickです。両方の見本はLiteをCore 5.4.0へ展開し、和声の開始位置とラベルだけを読みます。

```text
0 Am
3840 F
7680 C
11520 G
```

[Codex・Claude Codeで開発](build.md) · [処理前後を聴く](workshop.md)

### うまくいかないときは

- **ファイルが見つからない**　ターミナルを開いた場所に配布物、譜面、見本があり、拡張子まで表と一致するか確認します。HTMLが保存されていたら、譜面やコードをRawで取り直します。
- **importが失敗する**　Nodeはインストールしたフォルダーで `.mjs` を実行します。Pythonはインストール時と同じ `.venv` の実行ファイルで `chart.py` を開きます。

<a name="choose"></a>

## 自分のアプリに必要な機能だけ選ぶ

![一言のイメージを、別のアプリで続けられる曲へ](../../images/onboarding/routes-ja.svg)

図のDaybreakは手書きの全曲候補例です。譜面があればコード表だけを渡し、別の人が第4小節のベースだけを変え、選んだテイクを遠隔の演奏者へ届けられます。

各行のリンク先に、利用者が見る結果の図と開発者向けの実装図があります。右列は、最初の試作で実際に確かめることです。

| 作りたいもの | 最初に扱うデータ・処理 | 確認できる結果 |
| --- | --- | --- |
| [Liteコード譜](score.md#lite) | `sections[].chords` | 4小節をAm・F・C・Gと表示する。 |
| [理論・曲構成の共有](score.md#harmony) | セクション、和声の開始Tickと音価 | 鍵盤とギターでボイシングを変えても、コードの切り替わる位置は一致する。 |
| [ボーカルソフトへの受け渡し](score.md#handoff) | 歌詞単位・IPAとノートIDの対応 | 「あ」のC4が曲中2.500秒から625ミリ秒鳴る。 |
| [分散セッション](sessions.md#session) | Scoreの識別子、確定イベント、ホストの時計 | 再接続で同じイベントを再送しても割当は1回。時計同期はホストが担う。 |
| [共同制作](sessions.md#coedit) | 同じ元版からの候補、現行版、受領記録 | 先に確定したテイクを保ったまま、もう一方を競合として比較できる。 |
| [クラウドDAW](sessions.md#cloud) | 権限内の素材の範囲要求とSHA-256 | 後半を先に取得しても、全体の照合後に同じ素材が開く。 |
| [自動アドリブ](sessions.md#adlib) | 現在のコードと残り拍数から再生用候補 | G上のフィルが小節内に収まり、採用前の譜面は同じ。 |
| [AIによる部分アレンジ](sessions.md#arrange) | 元版、対象トラック・区間、外部生成器の候補 | ベースの第4小節だけを聴き比べ、歌や他の小節を保持する。 |
| [イメージから全曲を作る](sessions.md#compose) | 一言の依頼、外部作曲エンジン、曲全体の候補 | 譜面で返れば構成・和声・旋律を編集できる。音声で返れば録音として試聴する。 |
| [和音の1音を移調](audio.md#pitch) | 多音解析、分離可能な対象、移調量 | Eだけを半音上げ、C・Gへの漏れとアタックの変化を比較試聴する。 |
| [不要音の選択と欠損修復](audio.md#repair) | 元音声の対象区間、左右の文脈、置換素材 | 前後をつないだ境界のクリックと、残したい発音を試聴する。 |
| [楽器別のステム推定](audio.md#stems) | 単一ミックス、外部分離器、推定ステム | 各楽器をソロにし、残りのミックスにも音漏れがないか聴く。 |
| [歌声の5要素を独立に扱う](audio.md#timbre) | 音高・倍音・フォルマント・子音・ブレスの制御 | 一度に1項目を変え、狙った区間と音色の変化を比較する。 |
| [音程・アタックを保つ時間伸縮](audio.md#warp) | 元フレーム、固定する境界、持続部 | 440 Hzを保ちながら0.5秒から0.75秒に延び、前後の波形が一致する。 |
| [自然な歌声の合成](audio.md#singing) | 歌詞、音高、発音、強弱と表情を歌唱エンジンへ | タイミング、言葉の明瞭さ、フレーズ末尾の息を実際の歌声で評価する。 |

実音で試せる範囲は各作例に示しています。SDKが保存・交換する計画をレンダリングするには対応エンジンが必要です。和音・修復・歌声の試聴教材には人工音を使っています。
