# OSTF SDKをインストールする

[Lite、Core、OSTFP、Toolsの使い分けを図で見る](../../OVERVIEW.ja.md)

[![English](../../images/nav/lang-en.svg)](../en/start.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/start.md) [![Español](../../images/nav/lang-es.svg)](../es/start.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/start.md)

[アプリの用途からSDKを選ぶ（C++・Rustの実行例付き）](../../OVERVIEW.ja.md#choose-sdk)

Node.js（JavaScript／TypeScript）またはPythonを選び、SDK 0.12.0をインストールします。最後に、インストールしたSDKのバージョンを確認します。

[パッケージを選ぶ](#download) · [Node.js](#node) · [Python](#python) · [目的別に選ぶ](#choose) · [Codex・Claude Codeで開発](build.md)

<a name="download"></a>

## SDKパッケージをダウンロードする

![Node.js用の.tgzとPython用の.whlのファイル名。使う言語に合わせて一方を選ぶ。](../../images/onboarding/assets-ja.svg)

SDKを使うアプリのフォルダーを開きます。初めて試す場合は、空のフォルダー（例：`ostf-lab`）を作成してください。下の表から使う言語のパッケージをそのフォルダーにダウンロードし、そこでターミナルを開きます。パッケージは展開せずに使います。

| 使う環境 | Assetsで選ぶファイル |
| --- | --- |
| Node.js 22+ | [`ostf-sdk-development-0.12.0.tgz`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/ostf-sdk-development-0.12.0.tgz) |
| Python 3.11+ | [`ostf_sdk_development-0.12.0-py3-none-any.whl`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/ostf_sdk_development-0.12.0-py3-none-any.whl) |

ランタイムが未導入なら、選んだ言語の公式配布先から用意してください。Windowsで `py` が見つからず `python --version` が3.11以上なら、最初の行は `python -m venv .venv` でも実行できます。 [Node.js](https://nodejs.org/en/download) · [Python](https://www.python.org/downloads/)

[リリース配布物](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.12.0)

同じリリースの [SHA256SUMS.txt](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/SHA256SUMS.txt) でダウンロードを照合できます。Windowsでは `Get-FileHash ファイル名`、macOSでは `shasum -a 256 ファイル名`、Linuxでは `sha256sum ファイル名` の結果を、同じ名前の行と比べてください。

<a name="node"></a>

## Node.js（JavaScript／TypeScript）

`node --version` で22以上を確認します。次は新しいフォルダーで実行する例です。すでに `package.json` があるアプリでは2行目から進めます。PowerShellで `npm` を起動できない環境では `npm.cmd` を使えます。

```sh
npm init -y
npm install --offline ./ostf-sdk-development-0.12.0.tgz
node --input-type=module -e "import {SDK_VERSION} from 'ostf-sdk-development'; console.log(SDK_VERSION)"
```

<a name="python"></a>

## Python

Python 3.11以上を使用します。作業フォルダーに仮想環境を作り、そのPythonを指定してインストールと実行を行います。環境をアクティブにする操作は省けます。

**Windows · PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index ./ostf_sdk_development-0.12.0-py3-none-any.whl
.\.venv\Scripts\python.exe -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ./ostf_sdk_development-0.12.0-py3-none-any.whl
.venv/bin/python -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
```

## インストールの完了を確認する

![Node.jsとPythonで配布パッケージを導入し、SDKのバージョン0.6.0を確認した実行例。](../../images/onboarding/install-output.svg)

画像はSDK 0.6.0公開時の実行例です。上のコマンドでインストールした場合は0.12.0と表示されます。

最後のコマンドでSDKを読み込み、`0.12.0` と表示されればインストールは完了です。

[任意の実習：4小節のコード進行を読む](score.md#first-chart)

### うまくいかないときは

- **ファイルが見つからない**　ダウンロードしたパッケージの名前と、インストールコマンドで指定したパスを確認してください。
- **SDKを読み込めない**　Node.jsはパッケージをインストールしたフォルダーで、Pythonはインストールに使った `.venv` のPythonでバージョン確認コマンドを実行してください。

<a name="choose"></a>

## 自分のアプリに必要な機能だけ選ぶ

![一言のイメージを、別のアプリで続けられる曲へ](../../images/onboarding/routes-ja.svg)

図のDaybreakは手書きの全曲候補例です。曲のデータがあればコード表だけを渡し、別の人が第4小節のベースだけを変え、選んだテイクを遠隔の演奏者へ届けられます。

各行のリンク先に、利用者が見る結果の図と開発者向けの実装図があります。右列は、最初の試作で実際に確かめることです。

| 作りたいもの | 最初に扱うデータ・処理 | 確認できる結果 |
| --- | --- | --- |
| [Liteでコード進行を渡す](score.md#lite) | `sections[].chords` | 4小節をAm・F・C・Gと表示する。 |
| [理論・曲構成の共有](score.md#harmony) | セクション、和声の開始Tickと音価 | 鍵盤とギターでボイシングを変えても、コードの切り替わる位置は一致する。 |
| [ボーカルソフトへの受け渡し](score.md#handoff) | 歌詞単位・IPAとノートIDの対応 | 「あ」のC4が曲中2.500秒から625ミリ秒鳴る。 |
| [分散セッション](sessions.md#session) | Scoreの識別子、確定イベント、ホストの時計 | 再接続で同じイベントを再送しても割当は1回。時計同期はホストが担う。 |
| [共同制作](sessions.md#coedit) | 同じ元版からの候補、現行版、受領記録 | 先に確定したテイクを保ったまま、もう一方を競合として比較できる。 |
| [クラウドDAW](sessions.md#cloud) | 権限内の素材の範囲要求とSHA-256 | 後半を先に取得しても、全体の照合後に同じ素材が開く。 |
| [自動アドリブ](sessions.md#adlib) | 現在のコードと残り拍数から再生用候補 | G上のフィルが小節内に収まり、採用前のノートは変わらない。 |
| [AIによる部分アレンジ](sessions.md#arrange) | 元版、対象トラック・区間、外部生成器の候補 | ベースの第4小節だけを聴き比べ、歌や他の小節を保持する。 |
| [イメージから全曲を作る](sessions.md#compose) | 一言の依頼、外部作曲エンジン、曲全体の候補 | Coreファイルで返れば構成・和声・旋律を編集できる。音声で返れば録音として試聴する。 |
| [和音の1音を移調](audio.md#pitch) | 多音解析、分離可能な対象、移調量 | Eだけを半音上げ、C・Gへの漏れとアタックの変化を比較試聴する。 |
| [不要音の選択と欠損修復](audio.md#repair) | 元音声の対象区間、左右の文脈、置換素材 | 前後をつないだ境界のクリックと、残したい発音を試聴する。 |
| [楽器別のステム推定](audio.md#stems) | 単一ミックス、外部分離器、推定ステム | 各楽器をソロにし、残りのミックスにも音漏れがないか聴く。 |
| [歌声の5要素を独立に扱う](audio.md#timbre) | 音高・倍音・フォルマント・子音・ブレスの制御 | 一度に1項目を変え、狙った区間と音色の変化を比較する。 |
| [音程・アタックを保つ時間伸縮](audio.md#warp) | 元フレーム、固定する境界、持続部 | 440 Hzを保ちながら0.5秒から0.75秒に延び、前後の波形が一致する。 |
| [自然な歌声の合成](audio.md#singing) | 歌詞、音高、発音、強弱と表情を歌唱エンジンへ | タイミング、言葉の明瞭さ、フレーズ末尾の息を実際の歌声で評価する。 |

実音で試せる範囲は各作例に示しています。SDKが保存・交換する計画をレンダリングするには対応エンジンが必要です。和音・修復・歌声の試聴教材には人工音を使っています。
