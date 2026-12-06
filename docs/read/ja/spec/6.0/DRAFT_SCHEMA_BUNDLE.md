<a id="ostf-60-試作スキーマと54継承状況"></a>
# 試作スキーマと5.4からの継承

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/DRAFT_SCHEMA_BUNDLE.md) [![日本語](../../../../images/nav/lang-ja.svg)](DRAFT_SCHEMA_BUNDLE.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/DRAFT_SCHEMA_BUNDLE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)



リポジトリのルートから、基準版を展開済みの状態で新しいディレクトリに出力する。

```text
node tools/build_native_draft_schemas.mjs native-draft-schemas
```

入力は `baseline.lock.json` に記録された5.4.0のメンバーと `registry/native-migration-draft-1.json`。入力メンバーの長さとSHA-256を確認し、ローカル試作スキーマ、参照先の5.4スキーマ、ライセンスを出力する。元版の参照先スキーマは完全バイトでコピーする。出力には試作版の公開 `$id` を設定しない。参照先はバンドル内の名前または継承した既存の `$id` で解決できるよう、検証器へバンドルを登録する。適合性検査ではインメモリの複製にオフライン検証用IDを割り当て、ファイル間参照を絶対IDに変換する。継承スキーマには固定5.4のIDと内容を使い、元の草案バンドルと同じ構造検査結果になることを確認する。検証には移行レジストリの `publicSchemaNamespaceProposal` にある公開ID候補を使い、候補IDは草案目録の `proposedId` に記録する。草案スキーマのファイル本体には候補IDを書き込まない。

| 継承対象 | 構造の根拠 | SDKの現状と残作業 |
|---|---|---|
| Core、MIDI、Timeline、歌詞、Voice、Special Tracks | Core 5.4.0の全プロパティと `$defs`。最上位の版定数だけを試作版に変更する。 | 限定読み込み・移行と元バイト保持。全参照、MIDI／歌詞／歌唱の意味検証と処理は未完了。 |
| 楽譜、Musical Model、Interchange | Coreの参照先スキーマとその依存先を継承する。 | 元バイト保持。すべての記譜・交換操作、外部形式の往復は未完了。 |
| OSTFP・素材・履歴 | Manifest 1.4.0のメンバー構造に試作の版・役割の組み合わせと履歴構造を適用する。 | 両SDKで物理ZIP・ハッシュと限定束縛を検査する。スキーマ検証は完全なZIP・依存関係の検査を含まない。 |
| 生産、表現、ポータブル DSP | 5.4側の構造を継承し、版とScore pinを変更する。 | 限定移行と静的な座標・依存検査。一部のレポート・拡張、Audio Model、リアルタイム処理や音響比較は残る。 |
| Distributed Session、生成・再現性 | 追加した試作文書のスキーマを同梱する。 | スナップショット、Visit切替、生成要求・結果・採用、限定束縛の機能がある。5.4の全イベント、生成・観測記録のアクティブ移行は未完了。 |
| エクスパイド交換、Generation Exchange、Efficient Exchange | 5.4の独立版を基準とする。 | 5.4側の処理は個別に実装中。新しいCoreと併用する契約は未完了。 |
| プラグイン、C++、Rust、ホスト連携 | Plugin Context、SDK Contract、独立したホストの相互運用要件を参照する。 | 共通インターフェースと実環境での統合、正式リリースに必要な検証が残る。 |

Manifestスキーマの役割・版制約は生成時点の試作レジストリに従う。`companionSchemaFiles` が役割とファイル名を対応付け、バンドル監査で各ファイルの `profile` と `profileVersion` を照合する。Distributed Sessionのイベント用スキーマも同系列として目録に載る。ManifestにアクティブなDistributed Sessionとして格納する文書はスナップショットである。GenerationとReproducibilityは同じ証拠スキーマを使う。試作の6つのアクティブな役割は各1件を上限とする。適合性検査では全役割ごとに、正しい記述子、異なる系列・版、重複役割をAjvで検査する。版の異なる記述子を含むZIPは両SDKのリーダーでも拒否を確認する。草案リーダーはアクティブ役割の重複を、各コンパニオンの内容を解釈する前にManifestの違反として診断する。ID・パスが異なっていても同じ役割の2件は拒否する。対応する文書本体の版も別途照合する。埋込証拠では系列・版の不一致を構造の不備とし、対応する証拠の対象が一致しない場合と区別する。束縛種別は coreResource、productionAsset、expressionResource、dspResource を許可する。後者3種は対応する文書の存在を要求する。例えば生成証拠に generationResource を指定すると試作スキーマは拒否する。試作証拠はManifest射影を対象とし、5.4の独立した生成・再現性素材レジストリは継承した5.4 Readerで扱う。宣言パスと実際の所有文書、素材の対応はReaderで照合する。構造上許容されるコンパニオンでも、SDKの移行・再編集では別の前提条件がある。SDKの実装状況は `docs/SDK_COVERAGE_PLAN.md` を参照する。

試作版Productionの空でない `hostExtensions`、Expressionの空でない拡張と実装レポート・証拠付きレポート、DSPの空でない文書・グラフ拡張と `unassessed`／`authored-fixture` 以外の保存済みレンダーを、SDKの読み込み範囲に合わせて試作スキーマでも拒否する。5.4のスキーマと元ZIPはそのまま保持する。識別子の解決や素材のSHA-256など、文書をまたぐ制約はSDKで検査する。正式版候補のProductionでは、固定5.4のホスト拡張配列と要素の構造を継承する。候補バンドルと公開予定配置に適用し、Readerは未知のデータを解釈せず保持する。

試作Audio Modelスキーマは1.0.0のSource、Object、waveform・curve・stft-mask・opaque Representationを継承する。試作リーダーは、素材の完全バイト束縛とSHA-256、Productionのフレーム数・チャンネル、フレーム区間、親ソースの循環を検査する。例えば `startFrame = frameCount - 1` は1フレームを選べる。Analysisの入力区間を照合し、同一Analysis内のグループで選択できるHypothesisを最大1件とする。readyのEditPlanはgain、pitch-shift、formant-shift、reverse、time-warp、replace、pitch-curve、gain-curve、spectral-mask、engine-operationの宣言を扱う。対象Objectの仮説を計画に含め、座標を元素材のフレームで表す。同じ対象の時刻変更は1件までとする。例えば元のフレーム区間が [10, 14) の場合、time-warpの最初と最後の元アンカーは10と14になる。置換波形のサンプルレートを対象と照合し、保存Renderの入力pinに操作の素材を含める。pre-channel replacement Renderの記録について、現行Score、計画から到達する音声素材、別の出力素材、Productionリージョンの束縛を照合する。解析とレンダーの設定素材はManifest束縛と宣言SHA-256を照合する。計画が参照する解析およびレンダー自身の設定素材をRenderの `dataInputs` に含める。解析プロキシは、変換元を直接の親に持つanalysis-proxy素材として検査する。オフセットと正の傾きは既約有理数とし、最後のプロキシフレームの位置を変換元の半開区間内に求める。行列はプロキシのチャンネル数を行数、変換元のチャンネル数を列数とする。保存Renderの入力pinに両素材を含める。曲線は対象と同じ元素材上に置き、ピッチ編集はHzまたはセント差、ゲイン編集はdBとする。終端境界の点とnullを保持する。STFTマスクは対象の元フレーム区間と照合し、次元、実バイト長、係数の有限性と [0,1] の範囲を検査する。保存Renderではマスクと窓素材をデータ入力として束縛する。音源分解は構成波形とObjectの対応、サンプルレート、選択チャンネルの行列、残差を照合する。例えば2チャンネルの入力に1チャンネルの波形を寄与させるなら2行1列の行列を要求する。sample-consistentの宣言はlinear-sumおよび入力と同じ比較フレーム数を持つ証拠を必要とする。非線形処理素材はManifestで束縛する。engine-operationの設定・パラメーター素材はManifestで束縛し、保存Renderのデータ入力に含める。例えば独自機能のrender要件を記録した計画は保存できる。試作リーダーが対応しないread要件を読む場合、preserve指定で原データを保持し、rejectまたはrenderedFallback指定では対応外とする。プロセッサの機能宣言は申告として保存する。opaque表現は素材束縛と形式ID・版を照合し、内容を解釈せず保持する。未解決計画では明示した欠落対象のIDを保持する。保存Renderを伴う未解決計画の出力はミュートされた通常リージョンとし、ミュート自動化を許容しない。例えば置換リージョンを保存選択した場合、同じ選択で元の対象リージョンを再生する指定は拒否する。deltaではチャンネル・開始Tick・長さが一致する元と出力を一対一に対応付ける。元と出力をnative配置とし、フレーム数、サンプルレート、チャンネル数を照合する。差分出力は0 dBでフェードを持たず、有効な差分出力には元リージョンも選択される。通常再生とVisitの指定位置で選択を再検査する。信号の位相・加算、Visit全域の検証、編集の実行、PCMのデコード、再構成の実測、代替再生とレンダリングは残作業。

試作リーダーは、継承した3コンパニオンのルートとScore pinの必須・許可フィールド、Productionの最低1チャンネル、ExpressionとDSPの文書IDを検査する。例えば、空のProduction `channels` に対して正しいSHA-256を宣言してもリーダーは拒否する。ネストしたすべてのフィールドに対する構造検証は、この検査とは別に実行する。

Coreの `timeline`、`tempo`、`meter`、`section` とProductionの `channel`、`send` について、対応する5.4の定義を試作リーダーで部分検査する。範囲の例はテンポ `0 < bpm ≤ 1000`、チャンネルゲイン `-120 ≤ gainDb ≤ 24`。拍子の `beatGroups` があるときは合計と分子を照合する。Productionの `kind: "track"` はCore Track IDを一意に解決し、他の種類には `trackId` を指定できない。検査対象外の補助フィールドと他のネスト型については、生成スキーマも用いて検査する。

CoreのTrack、Clip、Noteは継承したフィールド名を検査し、Noteの `pitch` と `soundSlotId` の排他、Sound Slotの存在、MIDI値とベロシティ変化後の範囲を検査する。ClipがTick 240から始まり、Noteのローカル開始位置が−120の場合、Score絶対位置はTick 120となり、そのオフセットを維持する。絶対位置が負になる入力は拒否する。

論理MIDIバス、歌詞の文書・句・単位、Voiceの文書・Track、Alignmentの単位とNoteを照合する。Voiceを明示するAlignmentでは、同じ文書の単位とVoiceのTrack上のピッチNoteを要求する。例えば固定トリガーをVoiceの歌唱Noteとして指定すると拒否する。VocalPerformanceは所属ClipのTrackとVoiceを照合し、明示された `noteIds` はそのClipの参照だけを許容する。

MIDIイベントの種類と `clip.start + midiEvent.start` を検査し、非負の整数となる負のClip内オフセットは保持する。音素の歌詞単位をVoiceの文書に、音素・曲線・奏法のNote参照を同じClipのピッチNoteに解決する。特殊Trackのコーラスは同一プロファイル内のVocal宣言を参照する。MIDIの全メッセージ値や歌唱曲線の補間と出力検証は別途行う。

Notationでは共通IDの重複、PartとStaff・Voice・Measure・Eventの所有関係、Instrument、Musical Model Object、歌詞EventとCore Performance Planへの参照を検査する。Interchangeでは参照元レコードの親子関係と循環、保存資源の宣言SHA-256を照合する。`originalPreserved: true` の元ファイルと保存断片が試作OSTFPにある場合は実バイトへの素材束縛を要求する。例えば元MusicXMLを保持する作例では、URIとSHA-256をScoreへ記録し、`coreResource` の束縛を追加する。この検証はURIやセレクターを評価せず、Typed EntityRefの全対象や楽譜の有理数時間検査は別に実装する。

NotationのLayout、Interchangeの `mapped`／`estimated`、Musical Model Relationの `proposed`／`confirmed` の参照は、Core・Model・Notationの型別IDおよびOSTFP内のProductionの型別IDで解決する。Core Noteを指す場合は `ownerId` を実際のClip IDと照合する。非アクティブな対応は元データとして保持する。NotationのMeasure内アンカーとEventの終了位置は有理数を整数の交差積で比較し、小節末尾の一致を許容する。例えば長さ4の小節で `11/3 + 1/3` は受理され、`11/3 + 2/3` は拒否される。装飾音は長さ `0/1` とし、同一Partのアンカーと一意な順序を検査し、アンカーの循環を拒否する。Audio Modelの参照とTime Map自体の意味検査は残作業とする。

Musical ModelではScore・PerformanceのTick時計が実ScoreのPPQと一致すること、有限計画を所有者とするPerformance時計とそのVisitを指すOccurrence、小節を所有者とする四分音符時計を検査する。試作OSTFPでは音声時計の所有者をProductionの音声素材に解決し、サンプルフレーム時計を素材のサンプルレートに照合する。Time Mapでは異なる時計、2点以上のアンカー、既約有理数と両軸の厳密な増加を検査する。たとえばターゲットが `1/3` から `1/2` へ進む場合は受理し、`1/4` へ戻る場合は拒否する。検査は補間や外挿を実行しない。

評価APIでは、呼び出し側が選択した `valid` のTime Mapだけを、最初と最後のアンカーを含む閉区間で線形補間する。例えばソース `0 → 1`、ターゲット `1/3 → 1/2` の場合、ソース `1/2` はターゲット `5/12` となる。出力は約分された任意精度の有理数で、フレームやTickへの整数丸めは行わない。音声時計を含む評価には、Productionの所有関係を検査できるOSTFPを使用する。

## 固定例による構造検証

TypeScript SDKのビルド後、利用環境にあるAjv 8.17.1のDraft 2020-12モジュールを指定する。この検証用スクリプトはSDKの配布依存を追加しない。

```text
node tools/check_native_draft_schemas.mjs native-draft-schemas PATH_TO_AJV/dist/2020.js
```

2026-11-28の開発検査では、固定入力から18スキーマを生成し、Ajv 8.17.1で既存の受理例と拒否例を照合した。対象は移行した例03・04・05、試作のセッション、証拠、生成と、再発行した固定0.7のライフサイクル出力。測定範囲は検査スクリプトに含まれる構造ケースに限る。

固定例03〜05を移行し、生成したManifest、Scoreと各対象コンパニオンを検査する。JSON Schemaの構造制約が対象となり、`format` の外部検証器と実行時の音楽・素材の意味検証は含まない。

Audio Modelの試作Validatorは読取時と同じ検査を行い、ProductionメンバーのパスとJSON Pointerを付ける。プロキシ、分解、編集操作は個別に検査して独立した問題をまとめて報告する。ソース系譜、解析、Object、Representation、計画の不整合はID単位で追跡し、依存するRenderを保留しながら独立したRenderを検査する。保留結果にはRenderのIDと文書上の位置、および最初に到達した原因診断を含める。例えば親ソースが欠落していれば、その親IDが書かれた配列要素を原因として示す。通常の読取は最初のエラーで停止する。例えば、最初の波形表現で素材の末尾を超えた場合は、Production内の /audioModel/representations/0/waveform/frameCount を指す。個別位置を付けていない検査は /audioModel を指す。ZIP・Manifest等のAudio Model検査に入る前のエラーは通常の読取エラーとして返す。

Audio Model Objectの関連は同じScoreとProductionの型付きIDで解決する。例えばAudio操作の参照に ownerId を指定し、別の計画の同名操作から区別する。音楽的な関連付けは編集の伝播を発生させない。parentObjectIds と supersedesObjectIds は併せて循環を検査し、前任記録が無効な場合は依存するRenderを保留する。

Analysisの supersedesAnalysisIds とEditPlanの supersedesPlanIds は各コレクション内の前任記録を参照する。各グラフは非循環で、前任が無効な場合は後続の保存Renderを保留する。例えば計画AがBを置換しBがAを置換する宣言は拒否する。前任の音声素材を現行計画の入力に追加する場合は、現行計画の入力として明示する。

試作パッケージ証拠のsubjectは生成Manifestスキーマを参照し、証拠ファミリーの記述子を許可しない。例えば元Manifestをそのままsubjectに入れて自己の記述子を含める形は拒否する。順序を含む親Manifestとの差分や実バイトの照合はReaderの責務。検証ツールには、SDKが発行した証拠・preparedスナップショットと、自己記述子、誤った束縛型、非ゼロprepared改訂などの拒否例を含める。

試作のManifest・履歴・セッション・証拠は同じIDとSHA-256の定義を参照する。IDは最大128文字、バイト長は安全整数範囲とする。例えば空の素材のsizeBytesには0を使えるが、履歴や証拠の完全バイト識別子のbyteLengthには1以上を要求する。試作Manifestと履歴のメンバーパスでは空・ドットセグメント、パーセントやコロン、制御文字を拒否する。例えば a/.. と a%2fb は不適合。NFC、Unicodeレパートリ、実メンバーの存在とハッシュはReaderが照合する。継承元の5.4スキーマは変更しない。

外部証拠の歴史参照、生成要求のbaseContext、生成結果のrequest・baseContext・outputContextは、IDと完全バイト識別子から成る同じ束縛定義を参照する。生成要求のinstructionとtrackIdは孤立サロゲートを許さない。例えば旋律記号のUnicodeスカラー値は許容する。要求範囲の終端、対象Track解決、結果と元の成果物の違い、完全バイトの照合はSDKの検査対象。

生成要求の書き込み範囲は半開区間。開始が9,007,199,254,740,990で長さ1の場合は終端が安全整数範囲内に収まり、長さ2は拒否する。ワイヤの小数・真偽値のTickは構造エラー。生成結果は要求文書の完全バイトを束縛するため、同じJSON値でも末尾空白が加われば鮮度照合に失敗する。共通確認データは sdk/fixtures/draft-generation-scope-cases.json。

Noteの変更前後の区間は要求の半開区間内に収まる必要がある。例えばNoteの区間が [320, 560) なら、同じ範囲の要求では境界が一致する。開始を321または終端を559に狭めると拒否する。対応範囲内のNote更新ではProductionのScore pinを再束縛できるが、素材の変更は許可されない。素材差し替え後にManifestとProductionのハッシュを整合させても、元の素材を保持する条件を満たさない。

生成候補の作成APIは、呼び出し側が与えた改善案Scoreを既存の要求へ束縛する。例えばNoteのピッチだけを変更した場合、ProductionのScoreハッシュを更新し、Expression・DSPが持つScore・Productionの参照とManifestの該当ハッシュを再計算する。出力候補、Context、Outcomeは既存の候補範囲検査を通過してから返る。採用は別の手続きで行う。

候補作成でScoreが変わる場合、保存Renderやレポートには別途再発行が必要となる。現在の候補Writerは該当文書パス付きで拒否する。採用は検査済み候補・Context・Outcomeを既存のローカル採用APIに渡し、現在のZIPと元ZIPの識別子を比較する。同じ採用IDの完全一致は同じ受領記録を返し、更新済みチェックポイントに古い元ZIPから別IDで採用する場合は競合となる。

preparedセッションを含むNote候補では、対応するScoreの完全バイト識別子だけを更新した構造値からスナップショットを再生成する。元の文書・改訂ID、有限計画、全Visitの開始情報、選択Visit、セッションIDと権限者を保持する。例えば元と権限者が異なる候補は、候補ZIPの束縛自体が成立していても変更範囲外として拒否する。Noteの追加・削除を伴う候補は既存の同梱文書制約に従う。

同梱の生成・再現性証拠は、Note更新候補で各役割の新規IDを明示した場合に再発行できる。元の証拠文書のパス、役割、版を維持し、更新した音楽状態と依存文書のManifest射影を対象とする。例えば生成と再現性の両方を持つ候補では両方に異なる新規IDが必要であり、再現性の主張はunknownのまま。元の証拠は元プロジェクトに残る。

## 5.4から6.0候補へのスキーマ差分

[移行台帳の `schemaInheritance`](../../../../../registry/native-migration-draft-1.json) は固定版との差分をJSON Pointerで列挙する。候補バンドルの監査では、台帳に記録した差分の範囲に収まることと、固定版に戻した制約が一致することを検査する。

| スキーマ | 6.0候補との構造差分 | 移行への影響 |
|---|---|---|
| Core | 識別情報とルートの版。継承する音楽データのフィールド定義は同じ。 | 文書形式を判別して移行し、OSTFPでは同梱Scoreの版とハッシュも更新する。 |
| 制作 | ProfileとScore pinの版、Audio Model参照先。候補は固定版の `hostExtensions` 配列制約を復元する。 | 未知のホスト拡張を読み取って保持できる。限定再束縛・逆投影の可否は別途確認する。 |
| オーディオモデル | EditPlanとSTFTに試作由来の構造制約がある。 | 固定版の有効なプランすべてが候補で受理されるとは限らない。実行と保存データの検査を区別する。 |
| 音楽表現 | Profile版とScore pinの参照先を更新する。拡張、解釈レポートの根拠、証拠素材IDは固定版の構造を継承する。 | 実装が記録したレポートは、対象が変わる場合に旧対象の証拠として保存する。 |
| 携帯 DSP | Profile版とScore pinの参照先を更新する。文書・グラフ拡張、代替音源の関係と申告者が示す根拠は固定版の構造を継承する。 | 保存された代替音源の宣言は元のグラフとProductionに結び付く。再束縛の際は適用先を確認する。 |
| OSTFP マニフェスト | 版、パス・識別子・サイズ制約、同梱役割と束縛、履歴と移行参照。 | 文書と素材の宣言を照合し、対応外の文書は移行台帳の保全・拒否条件に従う。 |

この表は候補スキーマと固定版の比較を示す。STFTの構造検査例では、`window: "hann"` と `windowAssetId` の併記は固定5.4スキーマを通過するが、6.0候補スキーマでは拒否する。候補では組み込み窓なら素材IDを省略し、係数素材を使う窓なら `window: "asset"` と素材IDを宣言する。EditPlanでも、`state: "ready"` に `unresolvedObjectIds` を併記すると固定5.4スキーマでは通過するが候補では拒否する。候補は `state: "unresolved"` の場合に限って未解決ID一覧を要求し、プランの保存を認める。これらは構造の対照であり、素材・対象IDの解決や処理結果の検証は別工程とする。

候補OSTFPでSTFTマスクを読む場合は、マスクの素材参照を、そのAudio Modelを持つProduction文書の `productionAsset` 束縛で解決する。素材メンバーがZIP内にあり、Manifest上のハッシュが正しくても、該当する束縛がなければ `SDK.UNRESOLVED_RESOURCE` を返す。Windowsで両SDKが同じ候補で拒否することと、束縛が有効な場合にマスク素材と原本ZIPを完全バイトで保持することを確認した。

`window: "asset"` のときは `windowAssetId` を必須とし、組み込み窓では省略する。素材窓の `windowAssetId` は同じProduction文書の `productionAsset` 束縛で解決する。窓素材は固定5.4の定義を継承し、`fftSize` 個の有限な `float64le` 係数、合計 `8 × fftSize` バイトを格納する。例えばFFTサイズ2では16バイトが必要になる。係数素材の束縛が解決できなければ `SDK.UNRESOLVED_RESOURCE`、解決した素材の長さが宣言と違う場合や係数がNaNまたは無限大の場合は `SDK.INVALID_MANIFEST` を返す。窓係数にはマスク係数の範囲 [0,1] を適用しない。Audio Model検査の診断は、マスク素材については表現の `assetId`、窓素材については同じ表現の `stft/windowAssetId` を指す。 表現の構造が有効なら、診断APIはマスク素材と窓素材をそれぞれ検査する。両方に問題がある場合はマスク、窓の順に報告し、依存するRenderを保留する。保存済みRenderがその窓を使う場合は、Renderのデータ入力にも窓素材とそのハッシュを記録する。

候補で絞られている機能の規範適用と移行対応は、正式化まで引き続き追跡する。

## 版の検討に使う継承境界

`registry/conformance-inventory.json` の `draftBoundaries` は、固定5.4の規範資料と照合する19系列を対象とする。CoreとManifestは継承した構造への試作差分を参照する。Common、Musical Model、Notation、Interchange、Special Tracksは固定スキーマの参照を維持する。Production、Distributed Session、Audio Model、Expression、Portable DSPは、別途記載した試作範囲を持つ。GenerationとReproducibilityは、固定版の規則に加えて新状態の証拠と履歴の試作規則を持つ。Plugin Context、Generation Exchange、Implementation Profile、Lite、Efficient Exchangeの行は固定版の規範資料と版を参照する。

この分類は今回の草案と固定5.4を対応付けるためのもので、SDKのサポート宣言や6.0正式版での採否を表さない。例えばLiteの現行展開先はCore 5.4.0であり、試作Coreを入力として扱えるかは別の契約で決める。

## ManifestとScoreの版結合の検証

試作の固定版ReaderはManifest 1.4.0とScore 5.4.0を、草案ReaderはManifest 2.0.0-draft.1とScore 6.0.0-draft.1を照合する。Manifest上のScore記述子に宣言する版と、ハッシュで照合したScoreメンバー内の版の両方が必要となる。7件の試験ZIPで、固定版と草案の混在や未発行の版が `SDK.UNSUPPORTED_FORMAT` になることを検査する。
## 配布時のワイヤ版の互換条件

草案目録の `wireVersions` は Score の形式・版、Manifest の形式・版と要求する Score 版、保持対象の任意補足を示す。アクティブ文書の role・family・version は同じ目録の `companions` に記載する。草案では Core 6.0.0-draft.1 と OSTFP 2.0.0-draft.1 を組み合わせる。

正式版候補の検証では、Manifest の Score 版と Core スキーマの版が一致し、アクティブ文書の各 role・family・version が対応するペイロードスキーマと一致することを確認する。任意補足の保持範囲は、アクティブ機能の対応範囲と別に示す。配布する両 SDK で同一の組み合わせを読み書きし、固定 5.4 形式を別途読み込み・保存できることも確認する。草案から正式版への変換は移行規則と適合試験で扱う。
候補スキーマの適合試験では、ローカル名と公開予定IDの両方で同じ受理・拒否例を照合する。公開IDでの試験は新規スキーマ間の参照を候補URLに、固定5.4への参照を既存のIDに解決する。

Core、Manifest、Production、Audio Model、Expression、Portable DSPの草案・候補の継承監査では、固定5.4の原典を台帳のSHA-256・長さと照合する。候補スキーマと原典をJSON Pointer単位で比較し、`schemaInheritance` で宣言した変更箇所だけが異なることを確認する。候補が固定5.4の構造を復帰させる場合は、草案の制限箇所を台帳の `candidateRestoresBaseline` に明記する。Productionのホスト拡張配列がこの例に当たる。候補CoreのPPQ上限のような未宣言の変更は検査で拒否する。

`node tools/build_native_draft_schemas.mjs NEW_DIRECTORY --candidate-public-layout` で公開予定の配置をローカルに生成できる。新規ファイルには公開予定IDと対応する参照を付与し、`schema/6.0.0/` に配置する。固定5.4の依存スキーマとライセンスは `baseline/` に完全バイトで同梱する。版2の目録に収録する移行台帳は、配布生成に使用した台帳と同じ公開名前空間、候補・継承ファイルの集合、版結合、コンパニオン版遷移を記述する。配置監査では個々のファイルのハッシュに加え、収録した台帳と配布生成側のこれらの値を照合する。例えば、収録した台帳の基準URLから版を取り除き、その台帳のSHA-256を更新した目録は、候補スキーマに元の版付きIDが残っていても拒否する。目録とスキーマの版、保存形式、継承元バイトに変更はない。

公開配置の検証では、それらを配置目録と固定5.4の原典台帳の両方に照合する。原典のバイトと異なるファイルは、配置目録の値が一致していても拒否する。`public-schema-catalog.json` は配置パス、ID、バイト長、SHA-256を記録する。配備前の照合では、同梱された参照先スキーマと、URLデコードしたJSON Pointerの参照先が存在することも確認する。URLの配備は別工程とする。

`node tools/check_public_schema_layout.mjs PUBLIC_LAYOUT_DIRECTORY AJV_2020_MODULE_PATH` は、その目録に対しファイル一覧、識別情報、IDと配置パスの対応、参照先を照合し、スキーマをオフラインでコンパイルする。配布検証では生成直後にこれを実行し、目録自体のSHA-256と長さを保存する。

候補配置の名前空間は、検証に使用するチェックアウトの移行契約台帳に記録した公開予定の値と一致させる。CoreとManifestの形式・版、およびManifestが参照するScoreの版も台帳に照合する。変更したスキーマのSHA-256と長さを目録に反映しても、台帳と版が異なる配置は拒否する。

アクティブなCompanionは、Manifestが許可する各 `role`・`family`・`version` の組み合わせと、対応する本文スキーマの `profile`・`profileVersion` を台帳から照合する。任意補足文書では許可したファミリーと版に加え、記述子の `required: false` を照合する。

目録版4の `specificationEntryPoint` は `normative/spec/6.0/SPECIFICATION.md` を指す。実装者はこの本文から19系列の原典対応表、6.0の変更、検査・変換の範囲、任意のTools草案を開ける。`normativeSources` の資料はすべて配置内に収録する。版3から引き継ぐ `baselineArchive` は `normative/baseline/OSTF_5.4.0_GitHub_Release.zip` に固定5.4.0の原典を置き、`inheritedBaseline` で長さとSHA-256を示す。配布物には89メンバーそれぞれの識別子と19系列の固定スキーマの台帳もある。過去の目録には当時の資料集合を適用する。

例えばLiteの拒否報告書を検査するには、同梱した規格台帳の `fixedExchangeEntryPoints` から `OSTF-Lite-Conversion-Report` を選ぶ。対応する `families[].baselineSchema.archiveMember` に指定されたスキーマをZIPから取得し、原本の `$id` で登録する。共通定義への参照も同じZIPで解決し、選んだ行の `fragment` にある定義を適用する。規範本文と実例も同じZIPから取得できる。

旧目録版2は `normative/` に候補の規範本文、移行台帳、ライセンスを収録し、5.4の原典ZIPは識別情報で指定する。配置監査は各目録版に合わせてファイルの集合とバイトを検証する。

規範ソースの改行は生成時にLFへ統一し、`normativeLineEndings: "LF"` を記録する。長さとSHA-256は配置後のバイト列で計算する。継承スキーマと固定5.4資料のバイトは改行変換の対象外とする。

生成直後の配布監査では、目録との一致に加え、収録した6.0規範資料を生成元のチェックアウトにある同じパスのLF正規化後のバイト列と照合する。資料を変更して目録も更新した配置は、この照合で拒否する。過去の配布成果物は、その成果物の目録と記録済みの出典に基づいて検査する。候補のURLを配備した際の応答バイトの照合は別途行う。

配置目録の `catalogVersion: 1` は目録構造の版を表す。`wireVersions` はCore・Manifest・Manifest内のScoreの版結合を記録し、`inheritedBaseline` は継承元ZIPの版・バイト長・SHA-256を記録する。目録の版結合は移行台帳とスキーマ定数で照合し、継承元ZIPの識別子は原典台帳で照合する。従来の版メタデータなしの配布記録は、ファイル識別子とスキーマ定数で引き続き検証できる。

公開配置の検証では、ManifestのScore記述子とProductionのScore pinが各自の定義を参照することを確認する。ExpressionとPortable DSPは同じProductionのScore pinを参照し、準備済みDistributed Sessionはバイト識別子の定義、Package Evidenceのsubjectは候補Manifest、ProductionのaudioModelは候補Audio Modelを参照する。参照先の存在と併せて、これらの参照URIとProductionのScore版指定を照合する。 Manifestの履歴と移行は移行履歴スキーマの対応する別々の定義を、SHA-256とIDは証拠スキーマの対応する共通定義を参照する。公開配置の監査では、各参照が所定のURIとフラグメントを指すことも照合する。
### 公開予定の配置と仕様の対応

以下のパスはローカルで生成する候補公開配置の相対パス。表の仕様に基づいて適合範囲を確認する。

| スキーマ | 対応する仕様 |
|---|---|
| `schema/6.0.0/core.schema.json` | [Coreの継承](NATIVE_MIGRATION_DRAFT.md#coreとmanifestのスキーマ継承) |
| `schema/6.0.0/ostfp-manifest.schema.json` | [版結合](NATIVE_MIGRATION_DRAFT.md#m5の再束縛対象と版候補)、[素材と束縛](NATIVE_MIGRATION_DRAFT.md#素材の完全性と束縛)、[補足文書](NATIVE_MIGRATION_DRAFT.md#任意補足文書) |
| `schema/6.0.0/production.schema.json` | [アクティブ文書の移行](NATIVE_MIGRATION_DRAFT.md#アクティブコンパニオン移行の設計案) |
| `schema/6.0.0/audio-model.schema.json` | [保存Renderを含む変換](NATIVE_MIGRATION_DRAFT.md#変換手順と失敗) |
| `schema/6.0.0/expression.schema.json` | [文書と素材の再束縛](NATIVE_MIGRATION_DRAFT.md#m5の再束縛対象と版候補) |
| `schema/6.0.0/portable-dsp.schema.json` | [文書と素材の再束縛](NATIVE_MIGRATION_DRAFT.md#m5の再束縛対象と版候補) |
| `schema/6.0.0/session-snapshot.schema.json` | [準備済みセッション](NATIVE_MIGRATION_DRAFT.md#版とスコープ) |
| `schema/6.0.0/package-evidence.schema.json` | [生成と再現性の埋込証拠](NATIVE_MIGRATION_DRAFT.md#生成と再現性の証拠) |
| `schema/6.0.0/migration-history.schema.json` | [履歴領域と復元](NATIVE_MIGRATION_DRAFT.md#manifestの履歴領域) |
| `schema/6.0.0/evidence.schema.json` | [新状態の束縛と識別子](NATIVE_MIGRATION_DRAFT.md#新状態の束縛を作成する試作プロファイル) |
| `baseline/ostf-common-1.0.schema.json` | 固定5.4 Common |
| `baseline/ostf-musical-model-1.0.schema.json` | 固定5.4 Musical Model |
| `baseline/ostf-notation-1.0.schema.json` | 固定5.4 Notation |
| `baseline/ostf-interchange-1.0.schema.json` | 固定5.4 Interchange |
| `baseline/ostf-special-tracks-1.0.schema.json` | 固定5.4 Special Tracks |

公開予定目録のファイル集合は [移行台帳](../../../../../registry/native-migration-draft-1.json) と完全一致させる。生成器は出力ディレクトリを作成する前に、監査ツールは読み込んだ目録に対して、同じファイル集合を照合する。固定5.4の依存スキーマとライセンスの原典識別子は [原典台帳](../../../../../baseline.lock.json) に記録している。各系列の規範資料と適合試験は [適合性台帳](../../../../../registry/conformance-inventory.json) を参照。

### 配布監査の実行結果と成果物の照合

配布監査は隔離したSDKで適合ケースを実行し、パッケージ、スキーマ、実行ログの識別情報を `verification.json` に記録する。保存後の照合は、そのレポートが指す実ファイルを再読込し、長さとSHA-256に加えてスキーマ識別子、継承資料、配布目録の整合性を検査する。各OSのCIでは同じ実行で生成した成果物を照合する。SDK対応表を指定する場合は、その表が参照する個別の監査記録を使用する。

配布監査では別のディレクトリにも同じ入力から候補公開配置を生成する。両配置の目録の完全バイトと、そこに記録されたスキーマ・継承資料・規範本文を照合し、再生成した配置の目録識別子を実行記録に保存する。

版2の公開配置では、`normative/` 以下のファイルと中間ディレクトリの集合を `normativeSources` の規定パスと一致させる。未記載の資料や通常ファイルでない項目を含む場合は配置監査で拒否する。
