<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-038.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-038.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-038.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-038.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 3701–3724

> Se conserva el registro original de mediciones. Los enlaces llevan a los procedimientos y condiciones de prueba en cada idioma.

[Mover una frase](../../../../sdk/multi-rests/README.md#move-phrase) · Candidato 0.14.0-rc.1. Desplace un acorde y la nota siguiente incluso sobre su posición anterior. Se conservan los identificadores, la separación y la voz inferior. Las ligaduras de prolongación se recalculan en las barras de compás. (Python SDK 1.1.27, Windows x64 CLI)

[Copiar una frase](../../../../sdk/multi-rests/README.md#phrase) · Candidato 0.13.0-rc.1. El ejemplo con el SDK de Python 1.1.27 copia una tríada y una nota posterior conservando el silencio inicial y la separación. El bajo se mantiene. Si hay una nota en el intervalo de destino de la misma voz, se rechaza toda la operación. Sin prueba en una DAW.

[Copiar una nota o un acorde](../../../../sdk/multi-rests/README.md#copy) · [versión preliminar pública 0.12.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.12.0-rc.1). El ejemplo con el SDK de Python 1.1.27 copia una tríada sobre una barra de compás con tres ligaduras de prolongación. Las notas originales, el bajo y la dinámica se mantienen en su lugar. Sin prueba en una DAW.

[Mover una nota o un acorde](../../../../sdk/multi-rests/README.md#move) · [versión preliminar pública 0.11.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.11.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, al mover la tríada superior sobre una barra de compás, las tres notas reciben ligaduras de prolongación. El bajo queda en su sitio y los dos compases siguientes siguen agrupados. Sin prueba en una DAW.

[Asignar alturas individuales a un acorde](../../../../sdk/multi-rests/README.md#revoice) · [versión preliminar pública 0.10.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.10.0-rc.1). El ejemplo con el SDK de Python 1.1.27 mantiene mi en do–mi–sol y cambia do por la y sol por fa en una operación. Las ligaduras y la dinámica conservan su vínculo con cada nota aunque cambie el orden de las alturas. Sin prueba en una DAW.

[Transportar notas seleccionadas de un acorde](../../../../sdk/multi-rests/README.md#transpose-tones) · [versión preliminar pública 0.9.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.9.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, subir mi y sol tres semitonos a la vez transforma do–mi–sol en do–sol–la♯. Se conservan las ligaduras, la dinámica y el silencio de varios compases que sigue. Sin prueba en una DAW.

[Eliminar varias notas de un acorde](../../../../sdk/multi-rests/README.md#delete-tones) · [versión preliminar pública 0.8.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.8.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, al borrar mi y sol a la vez se conservan las ligaduras y la dinámica de do. Al borrar todas las notas del acorde, indique un rango para agrupar los compases en silencio en todas las voces. Sin prueba en una DAW.

[Añadir una nota al acorde](../../../../sdk/multi-rests/README.md#add-tone) · [versión preliminar pública 0.7.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.7.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, al añadir fa♯ a un re que cruza la barra de compás, ambas notas quedan ligadas en la misma voz y pentagrama. Se conserva el silencio de varios compases que sigue. Sin prueba en una DAW.

[Transportar un acorde y cambiar su duración](../../../../sdk/multi-rests/README.md#chord) · [versión preliminar pública 0.6.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.6.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, seleccione mi para subir do–mi–sol dos semitonos y prolongar el acorde hasta el compás siguiente. Re, fa♯ y la reciben una ligadura cada uno. Se conservan la voz inferior y el silencio de tres compases. Sin prueba en una DAW.

[Desplegar por Source Tick y modificar una nota](../../../../sdk/multi-rests/README.md#change) · [versión preliminar pública 0.5.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.5.0-rc.1). La herramienta independiente despliega los compases agrupados que toca la selección. El ejemplo con el SDK de Python 1.1.27 cambia la altura y la duración sin mover el inicio. Al prolongar la voz inferior se añade una ligadura de prolongación y quedan dos compases agrupados. Sin prueba en una DAW.

[Reagrupar y borrar](../../../../sdk/multi-rests/README.md#delete) · 0.4.0-rc.1. Con el SDK 1.1.27 quedaron dos grupos de dos compases alrededor de la voz restante. Al borrar la última nota se agruparon cinco compases. Deshacer restauró el original. Sin prueba en DAW. [GitHub · multi-rests-v0.4.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.4.0-rc.1) · [ZIP · 36,277 B](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/multi-rests-v0.4.0-rc.1/multi-rests-0.4.0-rc.1-58fd33e55901.zip)

[Abrir compases e insertar una nota](../../../../sdk/multi-rests/README.md#entry) · 0.3.0-rc.1. Apertura independiente y ejemplo con SDK 1.1.27. Una nota ligada dejó grupos de tres y dos compases. Deshacer recuperó el original. Sin prueba en DAW.

[Edición de silencios 0.2.0-rc.1](../../../../sdk/multi-rests/README.md#edit) · Versión preliminar independiente. Selección, cambio de rango, eliminación y deshacer en dos voces y 11 compases. Cuatro operaciones coincidieron byte a byte con el SDK 1.1.27. Sin prueba en DAW.

[複小節休符の読取API 0.1.0-rc.1](../../../../sdk/multi-rests/README.md#es) · Windows、Python 3.12.14で2声11小節の4区間を確認。公開SDK 1.1.27と一致。弱起・拍子・反復・声部不一致を識別し、MusicXML 4.0との往復で表示範囲の消失と記号の描き分けの損失を区別した。実DAW未検証。 [GitHub · multi-rests-v0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.1.0-rc.1) · [ZIP · 18,999 B](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/multi-rests-v0.1.0-rc.1/multi-rests-0.1.0-rc.1-68d9dd36aa3a.zip)

## 2026-12-20 OSTFPの操作別判定と復元を公開SDKで照合

Windows x64でSDK 1.1.27の公開wheel・npmと、公開ソースから作ったPackage C ABI 1を隔離実行した。プリセットの欠落・不一致・供給後の再検査、異常レンダー7件、WAVの再オープン・Undoが一致した。同じ保存状態を参照CLAPに適用し、静的ゲイン6フレームの一致と不正状態の拒否を確認した。Portable DSPのオフライン処理は保存済みPCM16の30,000フレームと一致した。SDK 1.0の安定9操作の存在と旧OSTFPの原本保持を確認した。編集とリアルタイム実行は操作固有の検証が残る。次は同じ受入ZIPを他の独立ホストで再実行し、自動化付きネイティブ出力を照合する。 [ホスト向け判定と再現手順](SDK_ADOPTION.md#check-native-restore-before-loading-a-plug-in)

## 2026-12-20 · develop · OSTF Toolsの拍グループごとのコード指定

[scoped-generation-v3](../examples/sdk/scoped-generation/README.md#group-chords) はTools revision 1の参照例。5/4から7/8へ進むF・Dm・B♭で既存のコードを保持した。WindowsでSDK 1.1.26のTypeScriptビルドとPythonの11試験が通過。新規3選択×2シードでJavaScript側の再計算と一致し、B案を適用してUndoで元のバイト列を復元。v2への暗黙の切り替えやグループ途中の変更を拒否した。実DAWと音声は未検証。次は通常拍子との混在を追加し、PYTHONPATH=sdk/python/src で python examples/sdk/scoped-generation/test_scoped.py を再実行する。

[HPSS 2026.12.20-rc.1](../sdk/source-separation/README.md) · C ABIと2出力を維持。Windows x64の共有・静的Cホストで44分割が一括結果と一致。VocalSetの持続母音4件で打楽器側への漏れが2.46～7.60 dB減少。実DAWとブラインド試聴は未検証。 develop で tests/check_quality.py を実行し旧版を対照に確認。[6adcde945 の配布候補](../../../releases/receipts/source-separation-v2026.12.20-rc.1.json) はZIPから6件の比較値を再現し、公開承認待ち。一時DLL 4件、219,648バイトを削除。次は別の打音で検証する。

[歌声の境界試聴](../sdk/portable-dsp/README.md#pitch-listen) · develop の e92e8f06f で4名の持続母音を上下200セント移調。32窓の絶対誤差は平均0.713セント、最大2.767セント。16境界の段差、区間外PCMと全長を保持。Windowsで配布候補の隔離展開後に8試験と8組の再生成が成功。Edgeの操作確認はミュート再生と模擬入力のみ。次は試聴者の回答を収集する。[未公開の候補記録](../../../releases/receipts/portable-dsp-v2026.12.20-rc.3.json)

[PDF楽譜の五線検出](../examples/sdk/score-recognition/README.md) · develop 121889f18 を基点に Windows で検証。図形、模擬スキャン、縮小・移動した画像でCore候補が一致。画像の音符欠損は未読、小節線欠損は拒否。[94e953c31 の独立CLI候補](../../../releases/receipts/score-layout-v0.1.0-rc.1.json) はZIP全7項目と隔離実行を検証済み。公開承認待ち。次は実機の傾斜を含む資料で検証する。

### 2026-12-20 · develop · d26cc9c81 · 変拍子の範囲指定生成

[独立した拍グループ計算 0.1.0-rc.1](../../../releases/receipts/grouped-meter-v0.1.0-rc.1.json) を承認後に公開。公開ZIPを再取得し、全10項目と Python・Node.js の隔離実行を確認した。検証用の展開先2件を片付け、論理サイズ計15,204バイトを解放した。

[生成ホストの参照例](../examples/sdk/scoped-generation/README.md) は別途 develop で検証。SDK 1.1.26 のビルドと8試験が通過した。5/4から7/8へ移る区間を含む10通りで2案ずつ出力を照合し、一括適用とUndoを確認した。実DAW・音声・全体試験は未実施。次は小節内のコード境界を扱い、PYTHONPATH=sdk/python/src で python examples/sdk/scoped-generation/test_scoped.py を再実行する。

### 2026-12-20 · develop · ebb224a6c · 三声の長音

OSTF 6.0.0 offline-singing/0.2 [三声の位相選択](../../../../examples/sdk/offline-singing/trio_vibrato.py)。日仏混在の各36音、両配役を10レンダー。主旋律を固定し各フレーズ5,184通りを比較した。長音の音程偏差の相関の絶対値は三組の最大で0.960～0.993から0.514～0.544に低下し、主旋律との個別の相関は増加。上声と下声を再利用し中声だけを部分合成した結果が全体合成と一致。聴感、外部製品、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/trio_vibrato.py OUT --verify` 後、三声の子音と発声開始が重なる部分を測る。

### 2026-12-20 · develop · 14d24bed6 · フレーズ別のビブラート位相

OSTF 6.0.0 offline-singing/0.2 [--phrase-vibrato-phase](../examples/sdk/offline-singing/phrase-v8.md)。日仏二声で下声の位相を歌詞のフレーズIDごとに135度と−95度に固定。一律−70度に対して両配役のPCM音程偏差の相関の絶対値は0.396～0.471から0.011～0.052へ変化。10レンダー、両検証、編集前後の第1フレーズのPCM一致、再開と部分合成、設定順序・重複・範囲の検証に合格。聴感、変換、外部エンジン、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_phrase_phase.py OUT --verify` 後に三声の同時発声を測る。

### 2026-12-20 · develop · d314e66b8 · 歌い出しと語尾のずれ

OSTF 6.0.0 offline-singing/0.2 [部分的に重なる長音](../../../../examples/sdk/offline-singing/check_staggered_vibrato.py)。下声の /i/ を12.5 ms遅らせた区間と早めた区間に共通の−70度を選択。日仏二声の両配役で音程偏差の相関の絶対値は0.687～0.992から0.396～0.470に低下。8レンダー、両検証、先行子音とノート時刻、重なりの下限、編集後の部分合成と全体合成の一致を確認。試聴、変換、外部エンジン、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_staggered_vibrato.py OUT --verify` 後にフレーズ別の位相選択を比較する。

### 2026-12-20 · develop · 65f4ed679 · 二重唱の長音と位相

OSTF 6.0.0 offline-singing/0.2 [位相選択のホスト例](../../../../examples/sdk/offline-singing/duet_vibrato.py)。日仏二声の675 msの /i/ 2か所で下声に−65度を選択。両配役のPCM音程偏差の相関は0.919～0.953から0.051～0.116へ変化。平均音量差は0.005 dB未満。8レンダー、指定カーブと明示設定の除外、上声再利用、下声の部分合成と全体合成の一致を検証。試聴、開始・終了が異なる声部、変換、外部製品、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/duet_vibrato.py OUT --verify` 後に部分的に重なる長音を検証する。

### 2026-12-20 · develop · f0508d8c9 · 日仏混在の変奏と部分編集

OSTF 6.0.0 offline-singing/0.2 [--phrase-v8](../examples/sdk/offline-singing/phrase-v8.md)。各声部36音、テンポ6区間の二重唱を8回合成。配役交換、代替選択前の未対応18件、明示設定との能力一致を確認。先行 /z/ は音符開始の600フレーム前なので、検査を音符開始まで延ばして再測定。2回目の「es」を2半音上げ、上声を331680フレームから再合成し下声を再利用。重複検査は0フレームで、別途全体合成と両声部のPCM・再開データ・ミックスの一致を確認。試聴、外部製品、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_phrase_v8.py OUT --verify` 後、繰り返す長音のビブラートと強弱を測る。

### 2026-12-20 · develop · 9b115df02 · 音程移行後の母音の強さ

OSTF 6.0.0 offline-singing/0.2 [--portamento-balance](../examples/sdk/offline-singing/phrase-v7.md)。直前の音量と強度を5バイトで保存。日西二声の40・60・65 msで /e/ と /o/ 境界の音量差は12条件とも縮小し最大2.062から0.616 dB、周辺の最大差は9条件で縮小、3条件で不変。位相、冒頭20 ms以外のPCM、75 ms対照、60 msの途中再開と配役交換、既存の音程移行を再検証。試聴、変換、外部エンジン、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_portamento_balance.py OUT --verify` 後、長い多言語フレーズで母音関連の処理を併用して編集時の挙動を調べる。

### 2026-12-20 · develop · 95e5fc141 · 短い母音の音程移行

OSTF 6.0.0 offline-singing/0.2 [--vowel-portamento](../examples/sdk/offline-singing/phrase-v7.md)。日西二声で40 msの /e/ から /o/ への最大隣接音程差が700から1.641 centに縮小。既存の音量補正が30 msの重なりを使うため、初回のPCM検査を音源位相と重なり前のPCMに分けて検証。75・90・120・150 msの比較区間が同一、60 msの上行、指定カーブ保護、途中再開と配役交換を確認。40・60・65 msで10 msごとの最大音量差は全体で4.23から2.06 dBに低下した一方、12条件中6条件で増加。試聴、外部エンジン、リアルタイム、変換は未検証。次は `py -3 examples/sdk/offline-singing/check_vowel_portamento.py OUT --verify` 後、下声で増加した音量差を調べる。

### 2026-12-20 · develop · 6b1f406d4 · 連続する短い母音

OSTF 6.0.0 offline-singing/0.2 [--brief-nucleus 第2版](../examples/sdk/offline-singing/phrase-v7.md)。日西二声で /e/ と /o/ を10＋10、12＋12、20＋12 msに設定。2種類のシンガーと両声部で持続音とのスペクトル距離が24件とも縮小。/o/ と /i/ 冒頭20 msの音量差は最大約0.19 dB。12＋12 msで位相、各母音からの再開、配役交換を含む比較音源を確認。長い後続母音の回帰検証にも合格。試聴、リアルタイム、変換、外部エンジンは未検証。次は `py -3 examples/sdk/offline-singing/check_linked_nuclei.py OUT --verify` 後、60～150 msの歌詞のつながりと母音の音色を調べる。

### 2026-12-20 · develop · c044fb855 · 短い母音の合成停止と音色

OSTF 6.0.0 offline-singing/0.2 [--brief-nucleus](../examples/sdk/offline-singing/phrase-v7.md)。日西二声の /me/ → /o/ で12 msの /e/ が sy1 未初期化で停止する現象を再現し、移行を母音内に限定。修正後を基準に任意設定で10・12 msの母音前半を保持。両声部と2種類のシンガーで160 ms持続音に対する正規化スペクトル距離が縮小。20 ms不変、12 msの位相と途中再開、既存の日仏二声の再検証に合格。聴感、外部エンジン、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_brief_nucleus.py OUT --verify` 後、短い母音が連続する場合を調べる。

### 2026-12-20 · develop · 3a4810685 · 母音接続の音量上昇

OSTF 6.0.0 offline-singing/0.2 [--vowel-rise](../examples/sdk/offline-singing/phrase-v7.md) を任意設定として追加。日仏二声6レンダーで配役交換を含む母音接続20か所を測定。8か所で10 msごとの最大上昇が縮小し、対象外PCMと再開状態は不変。部分合成と全体合成、音量を揃えた比較音源、5条件の保護を確認。聴感、外部エンジン、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_vowel_rise.py OUT --verify` 後、短い多言語フレーズで母音の音色の区別を調べる。

### 2026-12-20 · develop · 4ad8b8e92 · カーブなしの短い /z/

OSTF 6.0.0 offline-singing/0.2 [--z-anticipation 第2版](../examples/sdk/offline-singing/phrase-v7.md)。カーブなしの12.5 msで声帯音源の最大隣接差が700から0.911 centに低下。日仏二声8レンダー、配役交換、カーブ追加後の部分合成と全体の一致、10種類の長さ、旧状態の再開を確認。母音を一定音程とした初回検査は自動ビブラートで失敗。開始前2地点と開始後6地点を分けて再検証し合格。聴感、外部エンジン、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_plain_z.py OUT --verify` 後にフレーズ全体で有声音の接続と音量変化を測る。

### 2026-12-20 · develop · 0a5ded132 · 母音から短い /z/ への移行

OSTF 6.0.0 offline-singing/0.2 [--z-anticipation](../examples/sdk/offline-singing/phrase-v7.md) を接続例に追加。到着音にカーブを指定した12.5 msの /z/ で、声帯音源の最大隣接差が1.662から0.866 centに低下。日仏二声8レンダー、配役交換、部分合成と全体の一致、1～1153フレームの8条件、直前のカーブ保護、25 ms回帰を確認。試聴、外部エンジン、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_early_z.py OUT --verify` 後に両音ともカーブのない条件を測る。

### 2026-12-20 · develop · 9b13fb137 · 短い /z/ と指定カーブ

OSTF 6.0.0 offline-singing/0.2 [--z-curve 第2版](../examples/sdk/offline-singing/phrase-v7.md)。1728から1727フレームへ短縮すると700 cent跳ぶ問題を再現し、下限を撤廃。1727～1729フレームで声帯音源の隣接差は最大約0.58 cent。25 msの8レンダー、両検証、配役交換、上声部分再合成と下声再利用の全曲一致を確認。1フレームでは母音側に665 centの段差が残る。試聴、外部製品、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_short_z.py OUT --verify` 後、直前の母音に指定カーブがない場合に限り極短の子音への移行を早める試験。

### 2026-12-20 · develop · c91d1a5b5 · 先行する /z/ と指定カーブ

OSTF 6.0.0 offline-singing/0.2 [--z-curve](../examples/sdk/offline-singing/phrase-v7.md) で36～220 ms、1オクターブ以内の先行 /z/ に対応。日仏二重唱で声帯音源の700、35 centの段差がともに0.001 cent未満に。8レンダーと再検証、両配役の上声部分合成と下声再利用、指定カーブ3地点、最小構成の「かざ」、従来の /z/ 開始試験を確認。48 kHzで124800から再開、10800フレームを照合し、135600～233280未満の差し替えで全曲再合成と一致。聴感、変換、外部製品、リアルタイム未検証。次は `py -3 examples/sdk/offline-singing/check_z_curve.py OUT --verify` 後、36 ms付近の短い子音を測る。

### 2026-12-20 · develop · 24e108c3d · カーブ間の短い持続音

OSTF 6.0.0 offline-singing/0.2 [指定開始とカーブ間の持続音](../examples/sdk/offline-singing/phrase-v7.md)。開始100 msでも260 ms基準の残り時間で揺れが消える現象を compact で再現し、指定時刻を使うよう修正。350 msの母音を50、100、200 msで分割して両歌手で再開一致。8レンダーと再検証、従来のカーブ終了試験、開始時刻の回帰試験に成功。カーブ編集は上声全体と下声再利用で全体再合成と一致。聴感、変換、外部製品、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_bend_onset.py OUT --verify` 後、長い混在言語の後半を編集して上声部分再合成を確認。

### 2026-12-20 · develop · a6a9437ac · 持続母音のビブラート開始

OSTF 6.0.0 offline-singing/0.2 [--vibrato-onset-ms](../examples/sdk/offline-singing/phrase-v7.md) は自動ビブラートの立ち上がりを100～360 msで指定。省略時は従来の自動設定。日仏二重唱の /i/ で260→160 msにすると前半11窓の音程標準偏差は上声約1.19、下声0.72～0.75 cent。8レンダー、開始・深さの再検証、旧4声部、分割、再開、編集差分、0%と指定カーブ、CLI両端値を確認。試聴、外部製品、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_vibrato_onset.py OUT --verify` 後にカーブ直後の短いノートから続く持続音を検証。

### 2026-12-20 · develop · 01f9167b4 · 自動ビブラートの深さ

OSTF 6.0.0 offline-singing/0.2 [--vibrato-depth](../examples/sdk/offline-singing/phrase-v7.md) を追加。下声−60度、深さ100→60%で二声音程差の標準偏差が9.69→7.88と9.78→7.94 cent。既定値は100%。8レンダー、深さ・位相の再検証、前版4声部、分割・再開・差分、指定カーブ、CLI範囲を確認。1.2秒の母音で0%でも語尾の下降を確認。聴感、外部製品、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_vibrato_depth.py OUT --verify` 後に持続母音の最初の350 msの音程を測る。

### 2026-12-20 · develop · 17200af9f · 位相と二声の音程差

OSTF 6.0.0 offline-singing/0.2 [ブラインド試聴](../examples/sdk/offline-singing/phrase-v7.md)で日仏二重唱の下声0度、＋60度、−60度を比較。両配役で音程差の標準偏差は順に2.77～2.90、5.01～5.15、9.69～9.78 cent。前回版の再検証、＋60度の下声2本の全曲合成、埋め込み16本、音量合わせ、空回答とメモリ上の模擬集計、ハッシュ不一致の拒否、JS構文を確認。試聴回答なし。ブラウザー再生、外部製品、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_blind_phase.py PHASE_LISTEN` とビブラートの深さを抑えた比較。

### 2026-12-20 · develop · 711a3cfd2 · 声部別ビブラート位相

OSTF 6.0.0 offline-singing/0.2 [--vibrato-phase](../examples/sdk/offline-singing/phrase-v7.md) を任意指定。下声−60度で /i/ の音程相関が0.934→0.162と0.927→0.141、下声の平均は約0.4 cent低下。日仏6レンダー、持続音2レンダー、再検証で分割と単音、再開、上声維持、カーブ、編集差分の一致を確認。容量不足で一度起動できず、削除せずに再試行成功。試聴、変換、外部エンジン、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_vibrato_phase.py OUT --verify` 後に既存ステムを利用して位相と音程差の関係を測る。

### 2026-12-20 · develop · 8ad846fa5 · 母音から /z/ への強弱

OSTF 6.0.0 offline-singing/0.2 [--z-entry](../examples/sdk/offline-singing/phrase-v7.md) で下降する /z/ の入りを調整。両配役で10 ms間の最大音量差が上声2.721→2.646と3.001→2.400 dB、下声3.472→3.093と3.608→3.048 dB。6レンダー、前版4声部、母音と /z/ からの再開、位相、編集差分、短い子音とカーブの除外、前版の再検証を確認。聴感、他社製品、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_z_entry.py OUT --verify` 後に終端 /k/ 前の持続母音 /i/ を調査。

### 2026-12-20 · develop · 58750e3fd · musique の /zi/

OSTF 6.0.0 offline-singing/0.2 の[任意設定 --z-opening](../examples/sdk/offline-singing/phrase-v7.md)で7半音下がる /z/ から /i/ へ戻る時間を32→42 msに延長。6レンダー、両検証スクリプト、前版4声部との一致、/z/ 開始点での再開、声帯位相、編集差分、カーブ指定と /za/ の除外を確認。10 ms間の最大音量差は下声で4.425→3.747、4.293→3.533 dB。/i/ 以降は同一。試聴、変換、外部エンジン、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_z_opening.py OUT --verify` 後に193200フレームでの /z/ への入りを測る。

### 2026-12-20 · develop · dcf0fa451 · 日仏二重唱と一括設定

OSTF 6.0.0 offline-singing/0.2 の[合成例](../examples/sdk/offline-singing/phrase-v7.md)に `--phrase-v7` を追加。従来の個別指定と両配役のPCM・再開情報が一致。8レンダーと再検証で compact の未対応9音素、指定代替、先行子音、120→100→80 BPM、下声末尾編集の差分一致を確認。60000フレームの音程差は最大0.093 cent未満。音量合わせした6本を生成。聴感、他社製品、変換、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_phrase_v7.py OUT --verify` 後に musique の母音から /z/ への接続を測る。

### 2026-12-20 · develop · 6df5156cc · 鼻音から母音へ戻る強さ

OSTF 6.0.0 offline-singing/0.2 [--descending-no 第2版](../examples/sdk/offline-singing/phrase-v6.md) で鼻音の前半に声の強さを移した。前版との比較で /i n o/ と /a n o/ の両配役とも2 ms間の最大音量差が減り、位相ずれのRMSは0.08〜0.12 cent増加。変数名の衝突を修正後、6レンダーと再検証に成功。前版との比較用WAVも別途4本作成。試聴、外部製品、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_descending_no.py OUT --verify` と独立した混在言語スコアで一連の設定をまとめて比較する。

### 2026-12-20 · develop · dbb2e5bb2 · 下降する「の」

OSTF 6.0.0 offline-singing/0.2 の [合成例](../examples/sdk/offline-singing/phrase-v6.md) に任意の `--descending-no` を追加。下声の先行 /n/ 2か所で約1.0〜1.3 dB減衰し、後続 /o/ の開始1000フレーム以降は差0.15 dB未満。後半の音源位相に対する基本音のずれは compact 40.70→31.26、extended 39.20→30.26 cent RMS。6レンダーと再検証で上声の同一性、配役交換、再開、編集後の差分と全曲の一致を確認。試聴、外部製品、リアルタイムは未検証。次は `py -3 examples/sdk/offline-singing/check_descending_no.py OUT --verify` 後に前半の /i/ からの下降も位相測定する。

## 2026-12-20 · 高音から /ma/ に下がるときの共鳴

develop `d082d8ccc77756f67068d64436f33dd2a63a03b3` · OSTF 6.0.0 offline-singing/0.2 · [再現手順](../examples/sdk/offline-singing/phrase-v6.md)。音源の位相を維持し、任意の --wide-m で大きな下降時の鼻音と口腔の低い共鳴の減衰を早めた。15・19半音下降の /m/ で2 msごとの音量変化の最大値が1.95〜2.32 dBから1.22〜1.39 dBへ変化。位相差の変化は聴感上の音程誤差と区別。閉母音や低音の一部で試作の指標が悪化したため、適用範囲を絞り /mi/・/mu/、低音、指定カーブ、1オクターブの対照が不変と確認。6回合成、比較8本、歌手交換、両音素での再開と部分更新、前回の4声部を照合。試聴、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_wide_m.py OUT --verify` の出力で /ma/ から /no/ まで音量と音程の戻りを調べる。

## 2026-12-20 · 高い「に」を含む日西二声のブラインド試聴

develop `36dfbfefedde4d001762875b741bc361a794af6f` · OSTF 6.0.0 offline-singing/0.2 · [生成と集計](../examples/sdk/offline-singing/blind-ni.md)。8回の二声合成から主旋律・下声・二声の比較6組と、低い音域で独立合成した同一波形の対照2組を作成。埋め込み16音声、空の回答、対照を除いた集計、誤ったハッシュの拒否、同じ乱数での再生成、前回の高音8声部、既存 check_blind_expression.py、JavaScript構文、リンクを確認。模擬回答はメモリ内のみ。ブラウザー再生、聴感、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_blind_ni.py study` の対象音源で後続 /i/ → /m/ の下降時の音量と音高を比較する。

## 2026-12-20 · 高い「に」の共鳴上限と音量の立ち上がり

develop `1503a94b5632460d3f1cf0c5effe7cdecd45b680` · OSTF 6.0.0 offline-singing/0.2 · [測定と比較手順](../examples/sdk/offline-singing/phrase-v6.md)。任意の --ni-range で共鳴上限を歌手の第2フォルマントに合わせ、鼻音の長さに応じて対数振幅で立ち上げる。最初の試作では急変が前に移り、測定開始を境界前78 msまで拡大。最終6回の合成で MIDI 85・86 の音量変化の最大値が3.62〜5.16 dBから1.38〜1.45 dBになった。単音節18条件、歌手交換、比較8本、指定カーブ、両音素での再開と差分合成を確認。MIDI 88・89では最大約0.022 dB増加。聴感、外部エンジン、リアルタイムは未評価。次は `Get-Content examples/sdk/offline-singing/blind_phrase.py` で既存の試聴手順を調べ、低音域の対照を含むフレーズ比較に進む。

## 2026-12-20 · 高い「に」で歌手ごとに第3倍音を調整

develop `aec793a2ba673113e3225e915c3fa6087d401e1a` · OSTF 6.0.0 offline-singing/0.2 · [測定と比較手順](../examples/sdk/offline-singing/phrase-v6.md)。任意の --ni-balance は内部状態 +close-join/3 で鼻音からの引き継ぎを識別。6回合成し、音域調整後に両音素での再開を全4声部で照合。下声 compact の MIDI 80 で境界の第3倍音対基本音比が +2.50 から −2.53 dB。ほか3声部は同一。比較11本、旧設定4声部、差分更新、指定カーブ、単音節22条件を確認。MIDI 77〜84では境界前24 msから後120 msまで第3倍音が基本音を下回る。76・85では突出が残る。聴感、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_ni_balance.py OUT --verify` で MIDI 85 の共鳴周波数上限と音量の急変を調べる。

## 2026-12-20 · 高音の /n/ から /i/ へ共鳴状態を渡す

develop `ad5b01b2e27235e2447a60aac442d21f83ae3521` · OSTF 6.0.0 offline-singing/0.2 · [手順と比較表](../examples/sdk/offline-singing/phrase-v6.md)。既存の --close-support と --close-join を両条件で使用。任意の --ni-bridge で /n/ 終端前48 msから /i/ の共鳴を準備。MIDI 80・81の二声で境界前48 ms〜後24 msにおける第2倍音と基本音の比の最大値は +13.56〜+15.80 dB から −3.52〜−0.32 dB。歌手交換、6回合成、音量を合わせた10比較、両音素での再開、部分合成、指定カーブを確認。単音節18条件中、MIDI 78・84は正のまま、77・85は変更なし。聴感、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_ni_bridge.py OUT --verify` の /i/ で第3倍音と音量推移を併せて確認する。

## 2026-12-20 · 高い /n/ で基本音が埋もれる場合の補正

develop `d017d6c781021dc9ea7ff9d9f2e3a41f4949101d` · OSTF 6.0.0 offline-singing/0.2 · [二声と単音節の比較](../examples/sdk/offline-singing/phrase-v6.md)。任意の --n-fundamental で MIDI 81 の /n/ の第2倍音対基本音比が +10.97 dB から −2.14 dB に変化。MIDI 80 と81の二声で /n/ のRMS変化は0.06 dB未満。歌手交換、6回の合成、比較12本、8音高の /m/ 不変、指定カーブ、途中再開と部分更新を照合。聴感上の音高、聞き取りやすさ、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_n_fundamental.py OUT --verify` の /n/ 最後の24 msと /i/ 冒頭で倍音比と短時間音量を測る。

## 2026-12-20 · 「mi mano」の /m/ の響き

develop `95c713e2b4683d8f929bb5baa5378fedc6f3a9cf` · OSTF 6.0.0 offline-singing/0.2 · [手順と測定値](../examples/sdk/offline-singing/phrase-v6.md)。任意の --m-closure で閉鎖中の1040 Hz付近を補強。2人の歌手を入れ替えた4声部で第3倍音の基本音に対する比が mi で3.91〜3.92 dB、mano で0.43〜0.91 dB上昇。16個の /m/ の各RMS差は0.01 dB未満。他音素のPCM、途中再開、下声の mi 編集時の差分と全体の一致、旧設定の4声部、長さの境界を確認。6回合成し抜粋を含む比較8本を生成。聴感と聞き取り、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_m_closure.py OUT --verify` の途中状態で /m/ と /n/ の後続母音と音高をそろえて比較する。

## 2026-12-20 · 母音本体の強さに合わせて語尾を整える

develop `ab8b60d92f942d41b6b71a7a2c6c751a47cf745d` · OSTF 6.0.0 offline-singing/0.2 · [比較と再現手順](../examples/sdk/offline-singing/phrase-v6.md)。/i/ より /a/ の余韻が強い条件もあり、母音名による一律補正を避けた。任意の --balanced-breath で「mi mano、あの愛」の最後の10 msが母音本体比で −24.86〜−23.16 dB から −25.80〜−25.49 dB に変化。歌手交換、6回の合成、比較WAV 6本、途中再開、差分と全体の一致、指定カーブ、別途400 msと後続無音を確認。下声の途中状態を用いた2母音×4音高×2歌手の16条件中13条件は不変。聴感、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_balanced_breath.py OUT --verify` の出力から mi mano の2か所の /m/ と隣接母音の音量・スペクトル変化を測る。

## 2026-12-20 · 二声の終端が違うときの余韻

develop `aa6abe02139ea7848f015e3928d99324e05d30d7` · OSTF 6.0.0 offline-singing/0.2 · [二声の比較手順](../examples/sdk/offline-singing/phrase-v6.md)。共通の合成本体に余韻を書いた試作は SDK の最終音素後の無音検査で拒否されたため撤回。既存の --voice-ends で下声の終端を4363フレーム早め、480フレームの余韻を確保。上声は同一、混合波形は全360292サンプルで各声部の合算と一致。6回の合成、歌手交換、下声の差分更新と全再合成、音量をそろえた4比較、リンクを確認。曲末 /o/ と同一状態から差し替えた4母音で測定。聴感、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_aligned_breath.py OUT --verify` の測定を複数音高に拡張し、/i/ と /a/ の余韻を母音本体に対する比で比較する。

## 2026-12-20 · 曲末の長母音で声の振動を息より先に弱める

develop `4b51df06648eb1c2a1dece9f1538b2294f817b86` · OSTF 6.0.0 offline-singing/0.2 · [再現手順](../examples/sdk/offline-singing/phrase-v6.md)。日西二声、原調と5半音上、歌手交換で8本を測定。/o/ の最後の10 msは各声部で4.29〜6.48 dB低下。息を消した合成との差は3.72〜3.87 dB増加。位相、雑音列、末尾60 msより前のPCMと短い休みを保持。480フレームの余韻、途中再開、400 msと指定カーブの対照、部分更新と全再合成の一致を確認。音量を合わせた比較12本を生成。聴感、外部エンジン、リアルタイムは未評価。次は `py -3 examples/sdk/offline-singing/check_breath_fade.py OUT --verify` の末尾を使い、他の母音と後続無音の影響を測る。

## 2026-12-20 · 長さに応じてビブラートの入りを変える

develop ca67db0f5046f0fa98eb2999d281fb79805c2fd4 · OSTF 6.0.0 offline-singing/0.2

[continuous.py](../../../../examples/sdk/offline-singing/continuous.py) の任意指定 --timed-vibrato。独立した長音で発振位相の差を一時的に加え、660 msで元の位相に戻す。先読みは最低57600フレーム。check_timed_vibrato.py で日西二重唱と歌手交換を生成し --verify を実行。局所音程が2セントを超える時刻は主旋律の /a i o/ で320/315/315 → 300/380/295 ms。末尾100 msのPCM差は最大1。速度指定、明示カーブ、800 msの対照、途中再開、差分と全体合成の一致、比較WAV 6本、過去の基準WAV 6本のバイト一致、前提指定、リンクと差分を確認。自然さの聴感、外部エンジン、リアルタイムは未検証。

次は `rg -n "_release_air|_release_cents" examples/sdk/offline-singing/continuous.py` で語尾の /o/ の有声音と息のエネルギーを調べ、移調と短い休みを比較する。

## 2026-12-20 · 長音の倍音バランス

develop a46e265a8f22d0fd2974a69fd0e2c0556af9535a · OSTF 6.0.0 offline-singing/0.2

[duet_preview.py --held-detail](../examples/sdk/offline-singing/held-unison.md) で低音域の混合比を維持し、それ以外の成分は両声部を均等な配分に近づける。保存した8例で check_held_detail.py と check_held_unison.py の --verify、単独CLIを実行。4〜5半音移調の4例で冒頭の5 ms間の最大変化が0.706 → 0.641 dB。3帯域の最大偏差が縮小した一方、最小相対レベルは従来補正より最大0.553 dB低下。残り4例は従来版と一致。声部、通常ミックス、局所音程、再合成、比較WAV 8本、競合指定拒否、リンクと差分を確認。聴感、他製品、リアルタイムは未評価。

次は `rg -n "_vibrato_cents|_vibrato_window" examples/sdk/offline-singing/continuous.py` から単独声部の長音の揺れと語尾を比較する。

## 2026-12-20 · 長いユニゾンの打ち消し

develop a8a321d576e0dcec8b2d21c8205661d0b8200548 · OSTF 6.0.0 offline-singing/0.2

[duet_preview.py --held-unison](../examples/sdk/offline-singing/held-unison.md) は無音に入る長音の試聴用に混合比を調整。check_held_unison.py で日西混在の原調と3〜5半音移調、歌手交換を生成。--verify 2回と単独CLIを実行。8例中5例で比率変更、3例は不変。5半音上げた歌手交換版では2声のエネルギーに対する40 ms窓の最小値が−11.12 → −2.08 dB。ビブラート中の局所音程、語尾、1000フレームの休み、対象外条件、声部と通常ミックスの保持、差分と全体からの試聴PCM一致、比較WAV 16本、リンクと差分を確認。声部の強弱は変わる。聴感、他エンジン、リアルタイムは未検証。

次は `python examples/sdk/offline-singing/check_held_unison.py OUT` で冒頭100 msの音量と音色変化を調べ、混合比の偏りを減らせるか比較する。

## 2026-12-20 · 高音へ上がる /e/ → /i/ の音量差

develop 71db59ce214d263eaa61529c167d975c1c41ce06 · OSTF 6.0.0 offline-singing/0.2

[continuous.py](../../../../examples/sdk/offline-singing/continuous.py) の任意指定 --ei-bridge は既存の再開用1バイトを /a/ と /i/ で使い分け、状態形式に +ei-bridge/1 を付加。check_ei_bridge.py で日西二重唱の3〜5半音移調と歌手交換を合成し --verify を2回実行。既存ミックス6本のバイト一致を確認。主旋律6例のうち5例で /e/ 末尾30 msと /i/ 冒頭16 msの範囲だけ変化し、下声部と後続子音は不変。固定窓の最大絶対差2.123 → 1.384 dB、移動窓の最大上昇3.779 → 2.113 dB。比較WAV 12本、局所音程、5半音移調時の位相と途中再開、短すぎるゲートと異なる母音の再開拒否、差分と全体合成の一致、前提オプション、リンクと差分を確認。聴感、実製品、リアルタイムは未評価。

次は `python examples/sdk/offline-singing/check_phrase_v6.py OUT` の「あのとり」で弾き音後の長い /i/ の強弱、ビブラートと次のフレーズ直前の短い休みを比較する。

## 2026-12-20 · 移調した二重唱の /i/

develop 3dd5aa446e1176fb83fd30e1c0d68dee9f3190c3 · OSTF 6.0.0 offline-singing/0.2

[continuous.py](../../../../examples/sdk/offline-singing/continuous.py) の任意指定 --upper-i。check_high_i.py で日西二重唱を全音符ごと3、4、5半音上げ、両方の歌手配置で旧版と新版を分けて合成。--verify と check_front_i.py --verify を実行。比較WAV 6本。主旋律の冒頭と中央の最大差8.182 → 5.034 dB、10 ms移動窓の最大上昇4.225 → 3.779 dB、境界固定では1.174 → 2.123 dB。下声MIDI 74の冒頭と中央の差は最大0.096 dB増加。後続子音の変化は最大0.242 dB。5半音上げた例で位相、途中再開、1音編集の差分と全体合成が一致。前提指定漏れの拒否、リンク、差分も確認。聴感、実製品、リアルタイムは未評価。

次は `python examples/sdk/offline-singing/check_high_i.py OUT` で再生成し、直前の /e/ 末尾30 msから /i/ にかけての固定窓、移動窓と後続の弾き音を比較する。

## 2026-12-20 · 短い高音の /i/ の共鳴

develop dee48ca91188f3d09bbca3c142769edd86c2155f · OSTF 6.0.0 offline-singing/0.2

[continuous.py](../../../../examples/sdk/offline-singing/continuous.py) に --close-support と併用する --front-i を追加。check_front_i.py で日西二重唱を生成し --verify を実行。歌手交換を含む「iré」の /i/ で中央と冒頭10 msの差が5.019 → 2.189、4.805 → 2.116 dB。「み」でも縮小。後続子音に0.06 dB未満の変化があり、次のフレーズでPCMと再開状態は一致。位相、PCM局所音程、途中再開、半音編集の差分と全体合成、比較WAV 4本、固定状態の単音68–77、前提指定漏れの拒否、check_phrase_v6.py --verify、リンクと差分を確認。試聴、全曲移調、外部製品、リアルタイムは未検証。

次は `Get-Content examples/sdk/offline-singing/check_front_i.py -Head 50` で単音試験を確認し、曲全体を移調したときのMIDI 75–77の立ち上がりと前後の発音を調べる。

## 2026-12-20 · 日本語とスペイン語の二重唱で補正を統合

develop 47fd90062d0a854446344c4442854f250c9811f2 · OSTF 6.0.0 offline-singing/0.2

[--phrase-v6](../examples/sdk/offline-singing/phrase-v6.md) で鼻音、母音、破裂音を併用。check_phrase_v6.py OUT の全工程と別出力の --verify で比較WAV 2本と測定JSONが一致。5テンポ、2声、歌手交換、/t/ の4000フレーム先行、/a/ のカーブ、途中再開、主旋律1音の半音編集で差分と全体の一致を確認。/to/ の最大上昇は5.516 → 4.226 dB。下声の下降 /n/ でPCM推定音程と発振位相の差のRMSは compact 28.41 → 25.51、extended 30.31 → 26.02セント。例示ホストの未対応音素例外を並列処理で復元できるよう修正し、v5単独で2声の /t/ 診断を確認。競合オプション拒否、リンクと差分を確認。聴感、実製品変換、リアルタイムは未評価。

次は `python examples/sdk/offline-singing/check_phrase_v6.py OUT` の3フレーズで音節ごとの強弱と歌手交換の影響を確認する。

## 2026-12-20 · 母音の長さに合わせて音量を戻す

develop cfa8028617ea65334d0ee9403ff5fab4638d6a17 · OSTF 6.0.0 offline-singing/0.2

[continuous.py](../../../../examples/sdk/offline-singing/continuous.py) の任意指定 --voiced-rise を voicedrise/2 に更新。先頭6 msと末尾24 msを残し、最長64 msで補正を終える。[check_stop_rise.py](../../../../examples/sdk/offline-singing/check_stop_rise.py) OUT を新規生成から実行し、別の出力でも --verify を実行。日仏2声の16件で8–40 msの最大変化は1.537 → 0.949 dB、4 ms窓を1 ms間隔で移動した最大上昇は2.200 → 2.036 dB。補正なしは各0.762、2.020 dB。補正なしと新版の25 ms時点のPCM推定音程差は最大0.129セント未満。旧版再現は保存済み4声部と2ミックスに一致。短縮スコアの50、60、75 ms、位相、途中再開、差分合成、比較WAV 7本、リンク、差分を確認。聴感、実製品とリアルタイムは未評価。

次は `Get-Content examples/sdk/offline-singing/check_open_release.py -Head 45` で前提を確認し、鼻音・母音・破裂音の各補正を同一の混在言語スコアで併用する。

## 2026-12-20 · 破裂後の息から母音へ

develop 5f483cb3c683d9b6c2dd96393f21ef626a41cd1e · OSTF 6.0.0 offline-singing/0.2

[continuous.py](../../../../examples/sdk/offline-singing/continuous.py) に任意指定 `--phrase-v5 --voiced-rise` を追加。[check_stop_rise.py](../../../../examples/sdk/offline-singing/check_stop_rise.py) で日仏2声の歌手交換を含む16件を合成。先頭の8 ms窓間の最大上昇は8.673 → 6.653 dB、8–40 ms区間の最大変化は0.762 → 1.537 dB。母音開始25 ms後のPCM推定音程差は最大0.373セント。ピッチカーブ付き「と」からの途中再開で発振位相と各版の出力を照合。テンポ3区間、2声部の時刻、差分合成と全体合成の一致、RMSを合わせた比較4本、リンク、差分を確認。check_stop_rise.py と check_stop_closure.py の --verify を再実行。聴感、一般言語対応、実製品とリアルタイムは未検証。

次は `python examples/sdk/offline-singing/check_stop_rise.py OUT` で再生成し、短い母音と長い母音で4 ms窓を移動して「か」などの後半に急な立ち上がりが残るか調べる。

## 2026-12-20 · 先行する破裂音の直前で母音を弱める

develop 003bcea1a888540b71a3cdfe968a57e61003bcfe · OSTF 6.0.0 offline-singing/0.2

[continuous.py](../../../../examples/sdk/offline-singing/continuous.py) の任意指定 `--phrase-v5 --stop-closure`。日仏混在の風の歌で2声部と歌手交換を合成し、[check_stop_closure.py](../../../../examples/sdk/offline-singing/check_stop_closure.py) の --verify を実行。先行 /t/ 12件で閉鎖前の2窓の音量差が1.768–4.341 → 3.764–4.509 dB。/p k/ は置換試験。末尾24 ms以外のPCM、再開状態、途中再開の出力、主旋律の半音編集後の差分と全体合成が一致。比較WAV 4本のRMS差は各0.001 dB未満。ガイドのリンクと差分を確認。聴感、一般の多言語、実製品、リアルタイムは未検証。

次は `python examples/sdk/offline-singing/check_stop_closure.py OUT` で新規出力を作り、破裂後の息から母音への立ち上がりを測る。

## 2026-12-20 · 鼻音の位相参照を訂正

develop 4647d61d3f9731406558eb62be9aa93fa11e4cdf · OSTF 6.0.0 offline-singing/0.2

[比較表](../examples/sdk/offline-singing/phrase-v5.md) の鼻音4試験は位相更新後に出力されるフレームを基準に再測定。以下の履歴の旧数値よりこの訂正を優先する。check_nasal_slope.py の最大差40.53 → 40.218セント、check_nasal_crossing.py は33.43 → 33.095。check_crossing_range.py の24条件のRMSは23.877 → 23.337、追加14条件中2件は冒頭の差が増加。check_nasal_duration.py は補正対象20条件の改善と対照26条件の不変を再確認。4本の --verify、実際の移動音程のフレーム照合、リンク、git diff --check を実行。各試験のWAV 24本をパス順に連結したSHA-256が再測定前後ですべて一致。合成器変更と試聴評価はなし。次は `Get-Content examples/sdk/offline-singing/check_stop_air.py` で持続母音と破裂音の接続試験を確認する。

## 2026-12-20 · 母音境界の音量と息の寄与

develop 2adbe59ea912027262c54947252fc5af3e0d5cca · OSTF 6.0.0 offline-singing/0.2

[比較例](../../../../examples/sdk/offline-singing/check_open_bridge.py) で生成と --verify を実施。extended の主旋律で境界の音量低下が4.948 → 3.810 dB。位相更新が出力前なので試験の参照位置を1フレーム修正し、各声部7000フレームでカーブと一致。声帯の気流ノイズを除くと補正判定も変わるため、補正量を固定した再合成との差を測定。判定を再実行すると残差比が最大約0.14 dB変化。途中再開、差分と全体、既存版、6本のRMS差0.001 dB未満、リンクを確認。聴感未評価。次は `rg -n 'cents\(' examples/sdk/offline-singing -g 'check_nasal*.py' -g 'check_crossing*.py'` で鼻音の比較位置を点検し再測定する。

[OSTF Tools · Escucha y selección de tomas MIDI](../../../../examples/sdk/tool-session/README.md#es) · SDK 1.1.27 · Pasaron 11 pruebas aisladas de capacidades de escucha, edición atómica y deshacer en dos consumidores. Sin pruebas de audio ni DAW real.
