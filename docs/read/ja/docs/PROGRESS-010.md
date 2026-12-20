<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-010.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-010.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-010.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-010.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 901–1000

## C++ Direction概要でvocalFreedomの設定と候補を取得

Voice、歌詞・メロディ方針、遵守方針、任意発声種別、代替Phraseの候補列を型付きで返す。候補とPhraseの記載順を維持し、CLI出力を候補Scoreと照合する。公開構造体変更により利用側は再ビルドする。差分検査済み、実行結果はCI待ち。

## C++ Direction概要でphrasingの設定を取得

遵守方針、長さ・オンセット密度の範囲、展開・輪郭・エネルギー、motif参照を型付きで返す。CLI例と分数密度を含む候補の比較を更新。公開構造体変更につき再ビルドが必要。差分検査済み、追加CI待ち。

## C++ Direction概要からImprovisationのピッチ指定を取得

遵守方針、ピッチソース種別、和声Scale IDの記載順、明示Scaleの主音・音程・任意ラベルを型付きで返す。CLI例の比較対象に4方式のパラメーターを追加した。公開構造体変更のため利用側は再ビルドが必要。差分検査済み。実行結果はCI待ち。

## C++ Direction概要から演奏ロールと音域を取得

公開概要にplayingRoleおよびpitchRangeの型付き値を追加し、CLI例で元のScoreと照合する。ほかの種類のパラメーター公開は残る。公開構造体変更につき利用側は再ビルドする。差分検査済み。追加CI待ち。先行のphrasing列挙値試験はCI 46245289218でUbuntu・macOSとも通過した。

## C++ Score概要でTrack Directionの時刻と種類を取得

Track別にDirectionのID・種類・時刻・ラベルを宣言順で返し、長さの有無で点と区間を区別する。CLI例と候補Scoreの比較を更新した。パラメーターの公開投影は残る。公開構造体変更につき利用側は再ビルドする。差分検査済み、CIは結果待ち。

## phrasingとvocalFreedomの対照試験を両OSで確認

Ubuntu・macOSのネイティブ試験で、フレーズ長の逆転（46245115825）、未宣言Voice（46245173810）、別文書の代替Phrase（46245224766）の拒否を確認した。正常例も受理した。列挙値の新規CI 46245289218は実行中。STATUS.jsonとSDK対応表を更新した。

## C++でphrasingの列挙値を検査

固定Coreのdevelopment、contour、energyShapeを互いに独立した値集合で照合する。contourで有効なascendingをenergyShapeに入れた場合の拒否例を、risingの受理例と対にした。差分検査済み。実行結果はCI待ち。

## vocalFreedomの候補Phrase文書所属を対照試験に追加

Voiceの歌詞文書から二つの候補を参照する受理例と、一つのPhraseを別の既存文書に移した拒否例を追加した。Phrase IDの存在確認とVoiceの文書への所属を区別する。差分検査済み、実行結果はCI待ち。

## C++でvocalFreedomのVoiceと歌詞候補を照合

Voiceを同じTrackから解決し、歌詞・メロディ方針、adherence、任意vocalizationKindを検査する。alternativesでのみ候補を要求し、各PhraseをVoiceの歌詞文書に照合する。正しいVoiceと未宣言Voiceの対照試験を追加。差分検査済み、実行結果はCI待ち。

## C++でphrasing Directionの長さ・密度・motif参照を検査

固定CoreのphrasingDirectionParametersに沿い、adherence、音楽プロパティの存在、長さと密度の数値範囲、motifRefのPhrase Template参照を確認する。長さの上下限が等しい受理例と逆転した拒否例を追加した。輪郭などの列挙値とvocalFreedomの詳細は残る。差分検査済み、CI待ち。

## C++でpitchRangeとplayingRoleのパラメーターを検査

音域の上下限0〜127、上下順、strict/preferredを検査し、playingRoleは空文字を拒否する。同一ピッチを上下限に指定した受理例と、上限だけ1下げた拒否例を追加した。差分検査済み。追加試験はCI待ち。

## vendor Directionの点と区間を混在させる入力を検査

点指定に不透明データを含めた受理例と、同じ宣言に開始・期間を併記した拒否例を追加した。試験は不透明データの内容を解釈しないことも確認する。差分検査済み、CI待ち。先行の実効Key全区間試験はCI 46244803566で両OSが通過した。

## C++でTrack Directionの点と区間の時刻を検査

vendorの点指定と範囲指定を区別し、他のDirectionも開始と終端を安全Tick範囲へ制限する。playingRoleの終端が上限の候補と1 Tick超える候補を対照試験に追加した。差分検査済み。実行結果はCI待ち。

## C++でTrack Directionの宣言IDを共通集合へ登録

Direction IDをTrack・Clip・Note等の既読宣言と照合し、Track IDを再利用する候補を拒否例に追加した。差分検査済み。追加試験はCI待ち。先行CI 46244669035、46244741717で和声Scale範囲と曲全体・明示Scaleの検査がUbuntu・macOSで通過した。実効Keyの全区間試験はCI 46244803566で実行中。

## C++でImprovisationの全区間にわたり実効Keyを検査

Directionの開始と範囲内の調変更を照合する。範囲外の終了Tickで無調になる場合は受理し、同じDirectionを1 Tick延ばして無調を含む場合は拒否する対照試験を追加した。差分検査済み。CI結果は未確認。

## C++でImprovisationの曲全体Scaleと明示Scaleを検査

Core 5.4継承のDirection開始・期間とadherenceを検査し、songScaleが選ばれたときは既存の曲全体Scaleを要求する。explicitScaleでは主音と音程を検査する。曲全体Scaleあり・なしと明示Scaleの試験を追加した。effectiveKeyScaleの区間全体での解決可能性は今後の対象。差分検査済み、実行結果はCI待ち。

## 和声Scale参照の欠落とDirection範囲外の重複を試験

Directionが参照するScaleの一方を除いた拒否例と、同じ重複がDirectionの半開区間外にある受理例を追加した。追加試験はCI待ち。CI 46244442985で実効Keyの7モードはUbuntu・macOS両方が通過した。差分検査済み。

## C++でImprovisation Directionの和声Scale重複を検査

固定版Complete Manual §103に従い、harmonyScalesの参照を解決し、Direction内で交差する半開区間を検査する。参照順が逆でも隣接区間を受理し、重複は拒否する試験を追加した。差分検査済み、実行結果はCI待ち。先行の7モード試験はCI 46244442985のUbuntuで通過し、macOSは未完了。

## 実効Keyの境界・競合試験と和声の順序を両OSで確認

修正後のCI 46244373067で、和声対象の順序・ボイシング速度配列の省略と、実効Keyの切替・未知モード・競合・回復を確認した。Ubuntu・macOSのネイティブ試験が通過。7モード全件を増補したCI 46244442985は確認時点で実行中。STATUS.jsonと対応表を更新した。

## 実効Key Scaleで規定7モードを試験

既存のmajorとdorianにminor、phrygian、lydian、mixolydian、locrianを追加し、指定Tickの完全な音程集合を照合する。未知モードと同時刻競合からの回復ケースも維持。差分検査済み。先行CI 46244373067と追加試験の結果は確認待ち。

## 実効KeyのCIを止めていた和声試験データを修正

CI 46244243771は両OSで和声順序の正常例を読む途中に失敗した。同じChordから派生させた二つの宣言が同じIDを持っていたため、速度配列省略側に固有IDを割り当てた。差分検査済み。修正後の和声順序・実効Keyの検証はCI待ち。

## C++実効Key Scaleの未知モード・競合・回復を試験

未知モードと同時Tickの複数調変更で未解決が継続し、後続する単独の調変更で解決が再開することを候補OSTFPのCLI試験に追加した。差分検査済み。CI結果は未確認。

## 実効Key ScaleをCLI例と候補試験に接続

読取例の任意KEY_TICK引数からAPIを呼ぶ。候補OSTFPで調変更直前のC major、変更時のD♭ dorian、無調開始時の未解決を照合する。既存の引数1個の出力は維持。差分検査済み。試験の実行結果はCI待ち。

## C++で有効なKeyから規定のScaleを導出

固定5.4資料のComplete Manual §101に沿い、指定Tickの初期Keyまたは直近の調変更から7種類の既定モードを導出する。無調・未指定・未知モード・同時刻の競合では未解決を返す。曲全体のScaleや和声Scaleとは独立のAPI。差分検査済み。API固有の実行試験は未実施。

## 曲全体のScaleのC++出力を両OSで確認

CI 46243959419のUbuntu・macOSネイティブ試験でsongScaleを候補Scoreと照合した。和声区間、対象、音程、ボイシングについて検証済みの出力範囲もSDK対応表へまとめた。複数対象の順序と速度配列省略を組み合わせたCI 46244027813は確認時点で実行中。実効Scale選択は残る。

## 和声概要で複数対象の順序と速度配列の省略を検査

Note・Chord・Trackの順に対象を記載したScaleと、速度配列がないChordボイシングを同じ候補に追加した。元ScoreとCLI概要で順序と省略を照合する。新規CIは未確認。先行CI 46243873243では重複ピッチとnull速度の出力がUbuntu・macOSで通過した。差分検査済み。

## C++和声概要で曲全体のScaleを取得

OstfScoreOverviewに任意songScaleを追加し、曲に記載されたID・主音・音程・ラベルを返す。CLI例も出力し、候補Scoreとの照合に追加した。公開構造体変更につき再ビルドが必要。差分検査済み。追加試験はCI待ち。先行CI 46243741183、46243805162で種別付き対象と音程等の出力照合がUbuntu・macOSとも通過した。

## C++和声概要でボイシングを取得可能にする

Chordから記載順のピッチと任意の速度配列を取得する。重複ピッチ、速度配列の有無、個々のnullを維持し、既存の対照例とCLI出力を照合する。公開構造体が変わるため再ビルドが必要。差分検査済み、実行結果はCI待ち。

## C++の和声概要から和声の主音・根音・音程を取得

検査済みのScale主音と音程、Chordの根音・ベース・音程を公開概要とCLI例へ反映した。音程の配列順を維持する。候補Scoreと出力を照合する試験を更新した。公開構造体変更のため利用側は再ビルドする。差分検査済み。CI結果は未確認。

## C++の和声概要でScale対象を取得可能にする

和声区間にScaleの明示対象を種別とIDの組で追加した。宣言順を維持し、CLI例でも対象を出力する。候補Scoreの出力照合にtargetsを加えた。公開構造体変更のため利用側は再ビルドが必要。音程・主音の投影は残る。差分検査済み、CI待ち。

## C++のScore概要からChord・Scaleの区間を取得可能にする

OstfScoreOverviewの末尾に和声区間一覧を追加し、種類ごとに宣言順のID、開始、長さ、任意ラベルを返す。CLI例も同じ情報を出力し、CIで候補Scoreと照合する。公開構造体のレイアウトが増えるため利用側は再ビルドする。音程や対象の公開投影、実効Scale選択は残る。差分検査済み。CIは結果待ち。先行ボイシング試験はCI 46243546410のUbuntu・macOSで通過した。

## C++の和声参照と曲全体のScaleを両OSで確認

CI 46243278644、46243354963、46243414264、46243474208のネイティブ試験がUbuntu・macOSで通過した。種別が異なるScale対象、音程0欠落、曲全体のScaleのID衝突・音程重複を拒否した。最新のChordボイシング試験はCI 46243546410で実行中。STATUS.jsonとSDK対応表に記録した。

## C++で構造化Chordとボイシングを検査

Core 5.4のChordを参照し、ルートと音程の組、ベースの綴り、ボイシングのピッチと任意ベロシティの対応を検査する。繰り返しピッチとnull速度を受理し、速度配列との長さ不一致を拒否する試験を追加した。差分検査済み、CI待ち。

## 曲全体のScaleにもC++の音程・ID検査を適用

Core 5.4のsong.scaleにも和声Scaleと同じ綴り・音程集合の検査を適用し、IDを共通宣言集合へ登録する。正常例、TrackとのID衝突、重複音程を含む拒否試験を追加した。差分検査済み。CIは結果待ち。

## C++で和声Scaleの主音と音程集合を検査

CoreのspelledPitchClassとScaleのintervalsに従い、主音の綴りと、0を含む重複のない0〜11の音程集合を検査する。既存の正常例と対になるよう0だけを除いた候補を追加した。差分検査済み、CIは結果待ち。Scaleの実効選択は対象外。

## C++で和声Scaleの対象参照を種別とIDで解決

Core 5.4のScale対象Section・Track・Clip・Chord・Noteを照合し、欠落・種別違い・重複を拒否する。同じChord IDをChordとして参照する受理例と、Noteとして参照する拒否例を追加。差分検査済み。CIは結果待ち。実効Scale選択や音程検査は残る。

## C++概要のID・時刻照合に和声ChordsとScalesを追加

Core 5.4継承の和声イベントを共通宣言IDへ登録し、期間を安全なTick範囲で検査する。固有IDのChordを受理し、Trackと同じIDを拒否する対照試験を追加した。和声対象参照・音程の詳細は残る。差分検査済み。実行結果はCI待ち。先行の空キット・未宣言Slotと下側MPEの試験はCI 46243087225、46243013890で両OSが通過した。

## ドラムキットを指定できる推論TrackをC++で検査

Core 5.4のdrumKitIdの説明に従い、種別を省略したTrackにピッチNoteのみがある場合はキット指定を拒否する。空TrackとSlotを含むTrackの扱いは維持した。拒否例をCIへ追加した。差分検査済み。実行結果は未確認。

## ドラムキットのNote所属を対照試験に追加

同じScore内に宣言されたSound SlotをNoteが参照し、指定キットのメンバーである場合だけ概要を返す試験を追加した。キットの一覧だけを変更し、Slotの存在とキット所属を区別する。差分検査済み、CI結果は未確認。

## C++でドラムキットのSound Slot参照とTrack所属を検査

Core 5.4継承のdrumKitのIDとSound Slot一覧を読み、未宣言Slot、未宣言キット、キット外のSlotを使うNoteを検出する。空キットを受理し不明Slotを拒否する対照試験を追加。差分検査済み。実行結果はCI待ち。

## MPE下側ゾーンのメンバー対照試験を追加

上側ゾーンのメンバー受理・マスター拒否はCI 46242855732でUbuntu・macOSとも通過。下側ゾーンにメンバー1個を宣言した場合にチャンネル2を受理し、一般のMIDI範囲内でもメンバー外の3を拒否する試験を追加した。差分検査済み。新規試験はCI待ち。

## C++のMIDI Note参照と明示チャンネルを両OSで確認

CI 46242707208でMIDIイベントのNote参照を検査し、Track IDを拒否した。46242779192ではNoteの明示チャンネル16を受理し17を拒否した。両OSのネイティブ試験が通過。MPEメンバーのCI 46242855732は確認時点で実行中。STATUS.jsonとSDK対応表に検証範囲を記録した。

## C++でMPE Noteの明示チャンネルをゾーンと照合

Core 5.4 Complete Manual §93–94に従ってメンバーチャンネル範囲を算出する。上側ゾーンのチャンネル15を受理し、マスター16をNoteの明示チャンネルとして拒否する対照試験を追加した。チャンネル省略の扱いは未変更。差分検査済み。新規試験はCI待ち。先行CI 46242525094はネイティブ・配布とも両OSで成功し、MIDI時刻とPitch Bend値の試験も46242582254、46242641234の両OSで成功した。

## C++でNoteに明示されたMIDIチャンネルを検査

Core 5.4が定める1〜16に従い、チャンネル16を受理し17を拒否する対照試験を追加した。Trackによる継承とMPEメンバーの意味上の解決は未実装。差分検査済み。追加試験はCI待ち。

## C++でMIDIイベントのNote参照を解決

Core 5.4のMIDIイベントのtargetNoteIdをScore内のNoteに照合し、他種別の有効なIDでも拒否する。参照を持てないProgram ChangeとChannel Modeも確認する。Pitch Bendの有効試験と、同じイベントがTrack IDを指す拒否試験を用意した。チャンネル・ピッチの意味整合性は残る。差分検査済み。実行結果はCI待ち。

## C++でMIDIイベント型ごとの値を検査

Coreの6イベント型で必要な整数値を検査する。Control ChangeとChannel Modeのコントローラー範囲を区別し、Pitch Bendは14ビットとする。16383と16384の対照試験を追加した。物理出力、チャンネル解決、参照Noteとの意味整合性は残る。差分検査済み。実行結果はCI待ち。

## C++でMIDIイベントのID・絶対Tick・明示チャンネルを検査

Core 5.4のClip相対開始をScore上の位置へ換算できる範囲で検査し、負の相対開始は絶対位置が非負なら許容する。MIDIイベントIDを既読の宣言と照合し、明示チャンネルは1〜16とする。Scoreの0 Tickで受理し、-1 Tickで拒否する対照試験を追加した。イベント型別の値・ルーティング検査は残る。差分検査済み、実行結果はCI待ち。

## C++でTrackのMIDIモードとMPEゾーンを検査

Core 5.4継承のtrackMidiとmpeSettingsの条件に沿って、チャンネル1〜16、モードごとの排他的な設定、MPEのupper/lowerとメンバー数1〜15を確認する。MPEメンバー15と16の対照試験を追加した。差分検査済み、実行結果はCI待ち。イベント単位のMIDI検査は残る。

## C++ Score概要で論理MIDIバス参照を検査

Core 5.4継承のmidi.busesを読み、Trackの任意busIdを同じScore内で解決する。バスIDは主要宣言と照合する。バス宣言だけを変えた受理・拒否の対照試験を追加した。MIDIモード、イベント意味検証、物理ポート割当は対象外。差分検査済み。実行結果はCI待ち。ID対照試験の先行CI 46242292311はUbuntuネイティブで通過を確認した。

## C++歌唱カーブの制御点検査を読みやすく整理

Vocal Performanceの参照解決から制御点検査を関数に抽出した。ピッチ曲線には対象Noteの区間を渡し、表情曲線には区間を渡さない。診断と検査条件は維持。差分検査済み、変更後のCI結果は未確認。先行CI 46242212100では調変更と素材IDの衝突拒否がUbuntuで通過した。

## 調変更と素材宣言の固有IDを受理する対照試験

Trackと重複する拒否例に対し、IDだけを別名にした調変更と素材宣言の正常例を追加した。差分検査済み。実行結果はCI待ち。先行CI 46241991617のUbuntu・macOSではClipの最大安全終端での受理と1 Tick超過での拒否を確認した。

## 調変更の衝突例を正しいキー構造に修正

先行試験の調性オブジェクトが不完全で、ID照合前の構造検査でも失敗する可能性があった。候補Coreに沿ってstateと綴り付きtonicを設定し、Trackと素材宣言のID衝突も試験に追加した。差分検査済み。修正後の試験はCI待ち。先行CI 46241991617はUbuntuでClip終端の超過拒否と上限での受理に通過した。

## C++ Score概要のID照合に調変更と素材宣言を追加

Rust概要と同じく、調変更およびCoreのresourcesのIDを主要な宣言と照合する。Track IDを調変更で再利用する候補OSTFPの拒否試験を追加した。素材のハッシュや依存関係を検査する処理とは別の照合。差分検査済み、追加試験はCI待ち。

## C++の歌詞なし候補とClip終端超過の検証状況を更新

歌詞ブロックなしで未宣言Voiceを参照する場合の拒否をCI 46241791277のUbuntu・macOSで確認した。Clip終端超過の拒否はCI 46241924973のUbuntuで確認し、macOSは実行中。終端ちょうどの対照試験はCI 46241991617で実行中。STATUS.jsonとSDK対応表を更新した。

## 最大安全Tickちょうどで終わるClipの対照試験

開始を1 Tick早めて終端を最大安全Tickに合わせた正常例を、終端超過を拒否する既存試験に追加した。差分検査済み。実行結果はCI待ち。先行CI 46241702278ではmacOS側もピッチ制御点の境界と呼吸強度を検証済み。

## C++で安全なTick範囲を越えるClip終端を拒否

Clip開始と長さの組を照合し、両方が個別に範囲内でも終端が最大安全Tickを越える場合は拒否する。最大Tickに長さ1の空Clipを置いた回帰試験を追加した。差分検査済み。追加試験はCI待ち。歌詞ブロックなしで未宣言Voiceを指す候補はCI 46241791277のUbuntuで拒否を確認した。macOSの確認は保留。

## ピッチ制御点の対照試験をUbuntuで確認

CI 46241702278のUbuntuネイティブ試験で、対象Note開始Tickの制御点を受理し、終了Tickの制御点と範囲外の呼吸強度を拒否した。macOSはキュー待ち。歌詞なしの参照検査CI 46241791277も確認時点で未完了。C++ READMEに読取時の歌詞・歌唱参照と診断の範囲を記載した。

## 歌詞ブロックなしのScoreでも歌唱参照を検査

歌詞ブロックがないScoreもVocal Performanceを検査する。Voice宣言が無いまま歌唱が参照するケースを回帰試験に追加した。差分検査済み。追加試験はCI待ち。先行CI 46241647343はUbuntuで呼吸強度の範囲外拒否に通過した。

## ピッチ制御点の開始Tickと終了Tickを対照試験で確認

対象Noteの終了Tickに置いた制御点の拒否に対し、同じ候補で制御点だけを開始Tickへ移した正常例を追加した。半開区間の両端を比較する。終了Tickの拒否はCI 46241574737でUbuntuが通過し、macOSはキュー待ち。対照試験と強度試験は未確認。差分検査済み。

## C++で歌唱イベントの強度を検査し先行CIを確認

Technique・Breath Eventの任意強度は数値0〜1に限定する。呼吸強度1.5の拒否試験を追加し、差分検査を実施した。新規試験はCI待ち。46241157184は両OSのネイティブと配布監査が通過。46241230316と46241314997は両OSのネイティブ試験が通過し、明示Note所属の矛盾と音素の不明Noteを拒否した。歌唱カーブ制御点のCI 46241574737は確認時点で未完了。

## C++で歌唱カーブの制御点と値を検査

補間方式、ピッチ単位・表情パラメーター、空でない昇順の制御点、Clip時刻範囲、表情値0〜1を確認する。ピッチ制御点は対象Noteの半開区間に限定し、終端ちょうどの点を拒否試験に追加した。差分検査済み。ネイティブCIは結果待ち。

## C++で同時刻の音素順序を照合

同じVoiceの同時刻グループ内で明示orderの重複、および明示と省略の混在をRustと同様に拒否する。異なるIDで同じ時刻・orderの音素を持つ候補OSTFPを回帰試験に追加した。差分検査済み、実行結果はCI待ち。カーブ制御点と値の検査は残る。

## C++で音素・技法・呼吸イベントの時刻を検査

イベント開始がScoreの0 Tickより前へ出ず、正の長さを持ち、Clipの終端を越えないことを確認する。Clip終端から始まる呼吸イベントの拒否例を追加した。同時刻の音素順序やカーブ制御点・値の検査は残る。差分検査済み、追加試験はCI待ち。

## C++で歌唱カーブ・技法の対象Noteを照合

Pitch Curveの対象はVocal Performanceに属する有音程Noteとし、同一NoteへのPitch Curveの重複を拒否する。Expression CurveとTechniqueは対象が明示された場合に所属を確認する。Breath Eventを含む各イベントのIDも照合する。不明Pitch Curve対象の回帰試験を追加。差分検査済み、追加試験はCI待ち。時刻・制御点と値の検査は残る。

## C++で音素イベントの歌詞UnitとNote所属を検査

音素イベントのUnitをVoiceの歌詞文書と照合する。明示Note一覧がなければVoice付きアラインメントとClip内Noteの積集合を使い、音素の任意Note参照を照合する。不明Noteの拒否試験を追加した。音素の時刻・値や他の歌唱イベントは今後の対象。差分検査済み。追加試験はCI待ち。対照試験の修正後、CI 46241157184のUbuntuネイティブジョブは通過した。

## 歌詞アラインメントとVocal Performanceの明示Note所属を照合

Voiceを指定するアラインメントが同じClipのNoteを参照する場合、Vocal Performanceの明示Note一覧にそのNoteが含まれることを検査する。別の実在Noteだけを指定した候補を拒否試験に追加した。暗黙の所属を使ったイベント検査は未実装。差分検査済み。CIは確認待ち。

## Special TracksなしのCI対照試験をCLI出力に合わせる

Ubuntu CI 46241010030でC++のビルドと候補OSTFPの読取は成功したが、対照ケースのJSON比較が失敗した。概要CLIはSpecial Tracks一覧が空の場合にキーを省略するため、期待値を実際の出力契約に合わせた。次の失敗時にケース名と観測値を記録する。差分検査済み。修正後のCIは未確認。

## C++ Score概要に歌詞アラインメント参照検査を追加

Unit・Note・任意のVoice参照を解決する。Voiceを明示する場合はUnitの歌詞文書とNoteのTrackも照合する。不明Noteの拒否試験を追加した。アラインメントによるVocal Performanceの暗黙のNote所属は未対応。差分検査済み。実行結果はCI待ち。

## C++ Score概要で歌詞Phrase・Unitの親参照を確認

Phraseから歌詞文書、UnitからPhraseへの参照を解決し、両宣言のIDも共通集合に登録する。不明な親を指定した候補OSTFPをCIの拒否試験に追加した。アラインメントは未対応。差分検査済み、実行結果はCI待ち。先行CI 46240807751ではClip内のVoice重複を両OSで拒否した。

## Special Tracksなしの歌唱付きScoreを受理する対照試験

Special Tracksだけを省いた正しい参照の候補OSTFPを追加した。同構成の不明Noteを拒否する既存試験と対にし、正常な歌唱参照がある場合はSpecial Tracks一覧が空の概要を読み取れることを検査する。差分検査済み。追加試験はCI待ち。先行CI 46240737614ではSpecial Tracks付き候補の不明Note拒否がUbuntu・macOSで通過した。

## 歌詞を含むScoreでSpecial Tracksがなくても歌唱参照を照合

歌詞ブロックのあるScoreではSpecial Tracksの有無に関係なく、歌詞文書・Voice・Vocal Performanceの読取検査を適用する。既存の不明Note試験からSpecial Tracksだけを除いたケースを追加した。歌詞ブロックなしの経路、歌詞アラインメントとイベント詳細は今後の対象。差分検査済み。実行結果はCI待ち。

## 同一Clipで同じVoiceを使うVocal Performanceの拒否試験を追加

別IDのVocal Performanceに同じVoiceを割り当て、Clip内のVoice重複を拒否するケースを追加した。差分検査済み。実行結果はCI待ち。先行CI 46240620609ではVoiceとTrackの宣言ID衝突をUbuntu・macOSの両方で拒否した。

## C++ Special Tracks読取でVocal Performanceの所属を検査

Voiceが同じTrackに属すること、Clip内でVoiceが重複しないこと、明示Note参照が同じClipにあることを検査する。Vocal PerformanceのIDも既読の宣言と照合する。候補OSTFPに不明Noteを設定する拒否試験を追加した。アラインメントからの所属導出、イベント時刻とパラメーター検査、Special Tracksなしの経路は未対応。差分検査済み、実行結果はCI待ち。

## SectionのID衝突拒否を両OSで確認

CI 46240480301のUbuntu・macOSネイティブ試験で、TrackとSectionのID衝突を拒否することを確認した。歌詞文書の追加拒否例はCI 46240549941のUbuntuで通過し、macOSは確認時点で実行中。Voice拒否例のCI 46240620609は未完了。次に、C++概要のID照合と別に、Vocal PerformanceのVoiceとNoteが正しいTrack・Clipに属するかの検査範囲を決める。

## C++のSpecial Tracks読取でVoiceと他の宣言とのID重複を拒否

Special Tracksの解決時に読むVoiceを共通ID照合へ追加した。既存のVoice参照先を残し、Trackと同じIDのVoiceを追加する拒否例をCIへ追加した。差分検査済み。新規試験はCI待ち。先行CI 46240419559ではTrackとClipの衝突拒否がUbuntuとmacOSで通過した。

## C++の共通宣言ID照合をSectionと歌詞文書へ拡張

既に概要で読むSectionと歌詞文書を主要宣言IDの照合に含めた。TrackとSectionの重複、および既存の歌詞参照を維持したままTrackと歌詞文書のIDを重複させる入力をCI試験に追加した。歌詞文書の照合は主要歌詞またはSpecial Tracksを解決する読取経路に適用する。差分検査済み。追加試験の結果はCI待ち。

## C++ Score概要の主要な宣言で種類をまたぐID重複を拒否

Rustと同様、Sound Slot・Track・Clip・Noteは同じ宣言ID集合で照合する。参照の解決先は引き続き宣言種別ごとに特定する。TrackとClipに同じIDを置く候補OSTFPの拒否試験を追加した。差分検査済み。実行結果はCI待ち。

## C++ Score概要でTrackをまたぐClip ID重複を拒否

Clip IDの照合範囲をScore全体へ拡張した。異なるTrackに同じClip IDを置き、追加側のノートを空にした候補OSTFPを回帰試験に追加した。差分検査済み。CI 46240352954のUbuntu・macOSネイティブ試験で通過した。

## C++ Score概要でClipをまたぐNote ID重複を拒否

Score内のNote IDを照合し、Clipが別でも同じIDをSDK.INVALID_STRUCTUREで拒否する。別のClip IDで同じノートを含む候補OSTFPの回帰試験を追加した。差分検査済み。CI 46240211757のUbuntu・macOSネイティブ試験で合格した。先行CI 46239773895はUbuntu・macOSのネイティブとnpm・wheel配布の全4ジョブが通過した。

## C++でSpecial Tracksと追加のCore宣言を照合

Rust概要と比較し、Provenance記録、Presentationロール、Phrase Library、Generationプロセス、Clip Choiceグループと候補を追加した。Clip Choice候補のIDを再利用した入力をC++ CIの拒否例に追加し、同じ構造でIDだけが異なる読取成功例と対にした。この入力は概要のID検査用で、完全なスキーマ適合例ではない。CI 46240003804のUbuntu・macOSネイティブジョブで両ケースが通過した。

## 製品非依存の配布監査をUbuntu・macOSで確認

0c7b444のCI 46239525070で隔離npm・wheelの配布ジョブ、ネイティブ候補ジョブが両OSで通過した。SDK対応表の冒頭を現行監査へ更新した。未知メタデータのC++回帰試験を含む別のCI 46239773895は確認時点で実行中。正式版の全適合性は引き続き未確認。

## C++概要で未知データと宣言IDを区別する回帰試験

同一IDを既知の代替曲名宣言に置いた場合は拒否し、未知のメタデータに置いた場合は候補OSTFPの概要が一致することをCIで検査する。SDKの限定的な読取動作を対象とし、未知フィールドのスキーマ適合性や保存を判定しない。CI 46239773895のUbuntu・macOSネイティブジョブで、既知宣言との衝突の拒否と未知フィールドを含む候補の概要一致が通過した。

## C++のSpecial Tracks ID衝突検査を相互運用CIで確認

候補CoreのSpecial Tracksプロファイルと各宣言のIDを、対象範囲の曲名、歌詞、トラック、ノート等のCore宣言と照合する。CI 46239525070のUbuntu・macOS両ジョブで、TypeScript生成候補の読取と、代替曲名にプロファイルIDを重複させてManifestを再計算した入力の拒否を確認した。全Core宣言の網羅検査は今後の作業。同CIのnpm・wheel配布ジョブはこの記録時点で実行中。

## 共通編集操作の名称とABIの位置付けを明確化

OSTF Tools草案とSDKガイドを操作名に揃え、スケール追加・ノート分割の個別IIDを先行草案との互換経路として記載した。共通の提案搬送を新規操作の入口とし、既存の識別子と公開シグネチャは維持した。差分検査を実施した。

## SDKと適合検証を製品非依存に統一

先行変更で削除したStudio専用アダプター・受入手順に続き、配布検証器の製品別判定と旧製品専用レポートの読取分岐を削除した。旧レポートを再検証する場合は、その生成時点の検証器を使う。試験とサンプルのホスト拡張には例示用の名前空間を使い、SDKの公開シグネチャ、OSTFのスキーマ、既存ファイルにある任意のホスト拡張の扱いを維持した。開発計画とリリース条件は規格の契約と独立したホストによる相互運用を基準とする。変更したJavaScript 2本の構文とGit差分を検査した。続けて現行配布監査のCI結果を確認する。

## C++ Score概要にSpecial Tracksの読取と参照解決を追加

歌詞・ボーカル・コーラスの宣言を順序付きで取得し、歌詞文書とVoiceの対応、Voiceのトラック、コーラスのVocal宣言を照合する。TypeScript生成候補を共通入力に、Ubuntu・macOSのCI 46239154777で無圧縮・Deflateの読取と未解決コーラス参照の拒否が通過した。Score全体のID衝突や歌唱イベントの意味検査はこのC++概要の検証範囲外。

## C++で主旋律トラックと主要歌詞文書を解決

候補Scoreの概要に primaryMelodyTrackId と primaryLyricDocumentId を追加し、宣言されたIDを照合する。Manifestハッシュを更新した入力でも参照先が存在しない場合にSDK.UNRESOLVED_RESOURCEを返す。試験のhashlibインポート不足を修正し、編集時に一時的に空になったCIファイルを直前の内容から復元した。修正後のCI 46238810857でUbuntu・macOSのネイティブ試験が通過した。Special TracksのC++概要は今後の対象。

## macOSでもネイティブSDKの候補OSTFP読取を検証

UbuntuとmacOSの両方で同じネイティブ候補ジョブを実行し、CI 46238151086で成功した。macOSではOpenSSL 3を使ってC++ ReaderをCMakeでビルドし、stored・Deflate候補OSTFPの概要とManifestハッシュ不一致拒否を検査した。Rustでは通常試験とTypeScript生成候補の相互運用を実施した。両言語の対応表にmacOSの実測記録を追加した。

## C++ ReaderがZIPとして正常なScoreのハッシュ不一致を拒否

候補Scoreへ空白を追加してJSON内容を維持し、DeflateとZIP CRCを更新した入力を作った。ManifestのScore SHA-256は更新せず、LinuxのC++ Readerが SDK.INVALID_MANIFEST を返して概要を出力しないことを試験した。GitHub Actions 46237998121のネイティブ試験が通過した。

## LinuxでC++パッケージReader全体をビルド・実行

UbuntuのCI 46237822887で、jsoncons 1.5.0の固定コミット、システムzlib、OpenSSL 3を使ってCMakeのReaderと例をビルドした。TypeScript生成の候補OSTFPと、そのメンバーのバイトを維持したDeflate再圧縮版を読み込み、版、曲名、PPQ、トラック一覧とClip件数を元Scoreと照合した。編集や全意味検査はこの証拠の範囲外。

## C++の素材識別をOpenSSL 3でLinuxに接続

C++の任意パッケージReader構成ではWindowsのCNGと、他環境のOpenSSL Cryptoを選択する。UbuntuのCI 46237621338で空・バイナリ・16 MiB超のSHA-256、TypeScript生成候補OSTFPのScoreメンバー一致、誤った長さ・ハッシュの拒否を確認した。jsonconsとzlibを含むCMakeパッケージReader全体のLinuxビルドは未実施。

## LinuxでC++17とTypeScript候補OSTFPのZIP読取を照合

Ubuntu CI 46237391416でC++17のByteSequenceとstored ZIPテストを実行し、TypeScript生成の候補OSTFPについて原本バイト保持、ローカルと中央ディレクトリ、CRC異常、入力上限の試験が通過した。Linuxで確認した範囲はポータブルZIP層で、Windows CNGと外部JSON依存を使うManifest検証はこのジョブの対象外。対応表に実測を記録した。

## LinuxでRustプレビューとTypeScriptの候補OSTFPを照合

Rust 1.85.1で通常の試験18件と、TypeScript生成の候補OSTFPを読む個別相互運用試験1件が成功した。候補のZIP保持、Scoreの概要、準備済みセッションのVisit経路、パッケージ証拠を確認した。GitHub ActionsのRustジョブ141265607202を対応表へ記録した。先行コミット9ce59b3の隔離配布監査もUbuntu・macOSで通過し、レビュー用Score抽出と未記載パスの拒否を確認した。

## レビュー抽出後の修正と候補移行を通しで確認

移行保留となるScoreを抽出し、試験上の意図したVoiceを明示して修正し、Score束縛のSHA-256を更新した新しいOSTFPを作った。両SDKで再計画が適格となり、草案・候補への移行、歌唱参照の再検査、修正版ZIPの完全復元を確認した。元の不整合ZIPのバイトも保持された。Windowsで対象試験が両SDKとも通過した。

## 移行診断からレビュー用Scoreを取得する手順を整備

開発者ガイドにplan-migrationの診断位置、原本抽出、編集後の再検査の手順を追加した。未記載のパスを指定したときの診断をScoreにも共通する文言へ修正し、Windowsの両CLIで出力が作られないことを確認した。このケースを隔離配布監査に追加した。

## 移行保留時にレビュー用Score原本を抽出

歌唱参照で移行を保留した5.4.0 OSTFPから、既存のレビュー抽出契約とCLIでScoreの完全バイトを取得できるようにした。両SDKの対象試験で原本一致と抽出上限を確認した。両Converter CLIは同じScore・入力の識別子を報告し、TypeScript CLIで既存出力の上書き拒否も確認した。隔離配布監査に両CLIの抽出と上書き拒否を追加した。

## 歌唱参照の移行診断に実フィールドのJSON Pointerを追加

歌詞アラインメントとVocalPerformanceの未解決Voice参照では、両SDKの移行前診断が対象フィールドを指す。WindowsでTypeScriptビルドと両SDKの対象試験が通過し、両Converter CLIが /tracks/0/clips/0/vocalPerformances/0/voiceId を返すことを確認した。この期待値を隔離配布監査にも追加した。

## 隔離Converterで歌唱参照の移行拒否を検証

5.4.0 OSTFPの未解決Voiceを使い、両Converterのplan-migrationとmigrate-draftが同じ素材識別・Scoreパス・診断コードを返し、出力を作らず入力を維持するケースを配布監査に追加した。WindowsのCLI確認と、隔離SDKを使うUbuntu・macOSのCI 46236144103が通過した。

## 未解決の歌唱参照を5.4移行前に診断

Special Tracksがない5.4.0のCoreとOSTFPを、Validatorと同じ参照検査で移行前に判定する。未解決参照は vocal-references-unverified として報告し、OSTFPではScoreパスと診断を保持する。TypeScriptビルドと対象試験、Python全49件が通過した。両SDKでパッケージ変換が保留されることを確認した。

## 隔離Validatorの歌唱参照回帰を両OSで確認

Special Tracksがない未解決Voiceを持つ5.4.0・候補6.0.0の単体とOSTFPを追加し、隔離npmとwheelのValidatorで終了コード・診断段階・診断コードを照合した。GitHub Actions 46235513567でUbuntuとmacOSの配布監査全体が通過した。SDK対応表に当該の実測記録を反映した。
