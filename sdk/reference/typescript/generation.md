# TypeScript · Track generation inputs, candidates and adoption

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/generation.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/generation.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/generation.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/generation.md)

生成の入力・候補・採用を追う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [adoptDraftDspFallbackReplacement](#adoptdraftdspfallbackreplacement) | DSPの代替レンダーを用いる生成候補を採用したい | 代替素材とその結び付きを確認して、対応する採用処理を進められる。 |
| [adoptDraftGenerationCandidate](#adoptdraftgenerationcandidate) | 確認した生成候補をプロジェクトに採用したい | 採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。 |
| [adoptDraftRenderReplacementCandidate](#adoptdraftrenderreplacementcandidate) | 古いレンダーを検査済み候補に差し替えたい | 対応するレンダー交換の採用状態を得られる。 |
| [AiConnectionManager](#aiconnectionmanager) | DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい | 接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。 |
| [attachBaselineGenerationContext](#attachbaselinegenerationcontext) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [authorBaselineGenerationContext](#authorbaselinegenerationcontext) | 5.4の生成サービスに、今回の入力曲を明示したい | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [authorDraftGenerationCandidate](#authordraftgenerationcandidate) | AIが出した編曲案を、比較や採用のための候補として渡したい | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [authorDraftGenerationOutcome](#authordraftgenerationoutcome) | 生成依頼の結果としてどの候補が返ったか記録したい | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [authorDraftGenerationRequest](#authordraftgenerationrequest) | ある曲への生成依頼を作り、受信側で元の曲を照合したい | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [BassCandidate](#basscandidate) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGeneratedNote](#bassgeneratednote) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGenerationContext](#bassgenerationcontext) | 外部Providerに選べるベース音を渡したい | 元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。 |
| [BassGenerationRequest](#bassgenerationrequest) | ベースを入れる位置とルート音を指定したい | 既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。 |
| [BassProvider](#bassprovider) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [BassProviderResult](#bassproviderresult) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [commitGenerationProviderCandidate](#commitgenerationprovidercandidate) | サービスから返す生成候補をジョブに記録したい | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [commitGenerationProviderJobState](#commitgenerationproviderjobstate) | 生成サービスで進捗や終了状態を確定したい | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [commitGenerationProviderSubmit](#commitgenerationprovidersubmit) | 生成サービス側で受け付けた依頼を記録したい | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [compareCandidateFrameDurationLimit](#comparecandidateframedurationlimit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compareCandidateSourceDurationLimit](#comparecandidatesourcedurationlimit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compareDraftVisitDurationLimit](#comparedraftvisitdurationlimit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [correlateGenerationCandidate](#correlategenerationcandidate) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [correlateGenerationOffer](#correlategenerationoffer) | あるサービスの提示条件が依頼内容と対応するか確かめたい | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [createGenerationExchangeAiAdapter](#creategenerationexchangeaiadapter) | 共通AI接続から承認済みのGeneration Exchange依頼を送りたい | 固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。 |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | 差し替えた候補のレポートを再発行できない原因を調べたい | 再発行を妨げたエラーを呼び出し側で区別して扱える。 |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | AIが出した編曲案を、比較や採用のための候補として渡したい | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationInput](#draftgenerationinput) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [generateBass](#generatebass) | 選んだクリップに1小節のベースを提案したい | 指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。 |
| [generateHarmony](#generateharmony) | 空いている4小節にオフラインでコード進行を提案したい | 明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。 |
| [generateMelody](#generatemelody) | 既存の空のクリップに1小節分のメロディーを提案したい | 指定したコードと音域から四分音符4つの候補を受け取る。 |
| [generatePhrase](#generatephrase) | 1小節に3パートをまとめて提案したい | 同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。 |
| [generateRhythm](#generaterhythm) | 選んだドラムキットで1小節のビートを作りたい | キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。 |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | 生成の失敗や候補の問題を画面に表示したい | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | 生成交換で参照されたプロジェクト資料を確認したい | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [GenerationProviderJob](#generationproviderjob) | クライアントまたは生成サービスでジョブを追跡したい | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationSubmissionLedger](#generationsubmissionledger) | 同じ生成依頼が再送された場合に受付の扱いを決めたい | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [HarmonyCandidate](#harmonycandidate) | 曲を変える前に提案コードを確認したい | 明示された元スコアと依頼に対応するコード候補を取得する。 |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | 候補のコード名と保存される位置を表示したい | Core形式と同じID、開始位置、長さ、ルートと音程を読む。 |
| [HarmonyGenerationContext](#harmonygenerationcontext) | Providerが依頼された調と拍子、小節位置、終止形を確認したい | 元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。 |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | 生成する調、開始位置、保護区間と終止形を指定したい | 長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。 |
| [HarmonyProvider](#harmonyprovider) | 音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい | 共通の入力から4小節の度数候補を返す関数を差し替えられる。 |
| [HarmonyProviderResult](#harmonyproviderresult) | 候補を作ったエンジンとコードの度数を示したい | エンジンID・版・小節順の4つの度数を渡す。 |
| [initializeDraftAdoption](#initializedraftadoption) | 生成候補の採用を、元の状態から追跡したい | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [inspectCandidateGenerationInput](#inspectcandidategenerationinput) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspectDraftCandidateRenderDependencies](#inspectdraftcandidaterenderdependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [inspectEditionGenerationContext](#inspecteditiongenerationcontext) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspectGenerationCancellationReply](#inspectgenerationcancellationreply) | 生成ジョブの状態照会や中止要求に対応したい | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspectGenerationCandidateBinding](#inspectgenerationcandidatebinding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [inspectGenerationCapabilities](#inspectgenerationcapabilities) | どの生成サービスへ依頼を送れるか判断したい | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [inspectGenerationClientJob](#inspectgenerationclientjob) | クライアントまたは生成サービスでジョブを追跡したい | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [inspectGenerationDiagnostic](#inspectgenerationdiagnostic) | 生成の失敗や候補の問題を画面に表示したい | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [inspectGenerationJobHistory](#inspectgenerationjobhistory) | ジョブでいつどの状態に移ったかを調べたい | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [inspectGenerationJobState](#inspectgenerationjobstate) | 長い生成処理の進み具合を利用者に表示したい | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [inspectGenerationProjectArtifact](#inspectgenerationprojectartifact) | 生成交換で参照されたプロジェクト資料を確認したい | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [inspectGenerationStatusReply](#inspectgenerationstatusreply) | 生成ジョブの状態照会や中止要求に対応したい | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspectGenerationSubmission](#inspectgenerationsubmission) | 送信済みの生成依頼が何を参照しているか確認したい | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [inspectGenerationSubmitBinding](#inspectgenerationsubmitbinding) | 送信済みの生成依頼が何を参照しているか確認したい | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [materializeBassCandidate](#materializebasscandidate) | ベースの候補を照合して別のCoreを作りたい | 元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。 |
| [materializeHarmonyCandidate](#materializeharmonycandidate) | コード候補を元のスコアと照合し、確認用のCoreを作りたい | 対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。 |
| [materializeMelodyCandidate](#materializemelodycandidate) | メロディーの候補を照合して確認用のCoreを作りたい | 元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。 |
| [materializePhraseCandidate](#materializephrasecandidate) | 確認した3パートを一度にスコアへ反映したい | すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。 |
| [materializeRhythmCandidate](#materializerhythmcandidate) | ビート候補を照合し指定クリップに反映したい | 元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。 |
| [MelodyCandidate](#melodycandidate) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyGeneratedNote](#melodygeneratednote) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyGenerationContext](#melodygenerationcontext) | Providerに元バイトと使える音高を示したい | 位置と許可された3音、PPQ、元Coreの識別が渡る。 |
| [MelodyGenerationRequest](#melodygenerationrequest) | メロディーを入れるクリップ、位置、音域を指定したい | トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。 |
| [MelodyProvider](#melodyprovider) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [MelodyProviderResult](#melodyproviderresult) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [PhraseCandidate](#phrasecandidate) | 反映する前に3つの提案を比べたい | 元のCoreの識別と、パートごとの候補を確認できる。 |
| [PhraseGenerationRequest](#phrasegenerationrequest) | 同じ小節の3パートの生成対象を設定したい | 異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。 |
| [PhraseProviders](#phraseproviders) | 1パートだけ生成器を差し替えたい | 必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。 |
| [projectOstfpMusicalSnapshot](#projectostfpmusicalsnapshot) | AIへ現在の制作状態から楽曲部分を渡したい | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [readDraftAdoption](#readdraftadoption) | 生成候補の採用を、元の状態から追跡したい | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [readGenerationProviderSubmission](#readgenerationprovidersubmission) | 提供元が受理した後に失われた生成依頼の応答を確認したい | 認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。 |
| [respondGenerationProviderJob](#respondgenerationproviderjob) | 生成ジョブの状態照会や中止要求に対応したい | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [restoreGenerationProviderCheckpoint](#restoregenerationprovidercheckpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [RhythmCandidate](#rhythmcandidate) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGeneratedNote](#rhythmgeneratednote) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGenerationContext](#rhythmgenerationcontext) | 外部Providerにリズムの範囲と音色を伝えたい | 元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。 |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | ドラムのクリップ、小節、キットと音色を指定したい | トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。 |
| [RhythmHit](#rhythmhit) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProvider](#rhythmprovider) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProviderResult](#rhythmproviderresult) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [saveGenerationProviderCheckpoint](#savegenerationprovidercheckpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [validateBaselineActiveGenerationContext](#validatebaselineactivegenerationcontext) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [validateGenerationCandidate](#validategenerationcandidate) | AIが出した編曲案を、比較や採用のための候補として渡したい | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [verifyDraftCandidateRenderReplacement](#verifydraftcandidaterenderreplacement) | 提案されたレンダー差し替えの影響を採用前に点検したい | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verifyDraftGenerationNoteScope](#verifydraftgenerationnotescope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verifyDraftGenerationOutcome](#verifydraftgenerationoutcome) | 生成依頼の結果としてどの候補が返ったか記録したい | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [verifyDraftGenerationPackageScope](#verifydraftgenerationpackagescope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verifyDraftGenerationRequest](#verifydraftgenerationrequest) | ある曲への生成依頼を作り、受信側で元の曲を照合したい | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [verifyDraftRenderReplacementPackageScope](#verifydraftrenderreplacementpackagescope) | 提案されたレンダー差し替えの影響を採用前に点検したい | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verifyGenerationRequestMember](#verifygenerationrequestmember) | 別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい | 明示したメンバーパスでRequestのバイトを照合できる。 |

## adoptDraftDspFallbackReplacement

**使う場面 / When to use**　DSPの代替レンダーを用いる生成候補を採用したい。

**得られるもの / Outcome**　代替素材とその結び付きを確認して、対応する採用処理を進められる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Expression & DSP](../../../docs/OVERVIEW.md#sound)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

~~~typescript
adoptDraftDspFallbackReplacement(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L91) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

**使う場面 / When to use**　確認した生成候補をプロジェクトに採用したい。

**得られるもの / Outcome**　採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
adoptDraftGenerationCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L60) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

**使う場面 / When to use**　古いレンダーを検査済み候補に差し替えたい。

**得られるもの / Outcome**　対応するレンダー交換の採用状態を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

Explicit adoption for a package with a verified single-Render replacement.

~~~typescript
adoptDraftRenderReplacementCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L75) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1087)

## AiConnectionManager

**使う場面 / When to use**　DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい。

**得られるもの / Outcome**　接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [DAW extensions](../../../docs/OVERVIEW.md#daw-extensions)

Trusted application-side lifecycle for AI provider adapters. No network or credentials.

~~~typescript
AiConnectionManager
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `connect(grant: Grant, transport: Transport): string` | 認可済みの提供元と利用範囲を登録し、呼び出し元専用の接続IDを取得する。 Register an authorized, negotiated grant and an adapter already bound to that provider. |
| `disconnect(clientId: string, connectionId: string): void` | End the grant immediately; any provider job may continue. |
| `submit(clientId: string, connectionId: string, request: ApprovedRequest, recordAttempt?: (attempt: Attempt) => Promise<boolean>): Promise<Job>` | 承認済みのデータだけを送り、応答したジョブの状態を確認する。 Send immutable bytes whose disclosure the application has already approved. |
| `resume(clientId: string, connectionId: string, request: ApprovedRequest, retained: Attempt): Promise<Job>` | Recover a journaled request on a newly authorized connection using a read-only provider lookup. |
| `status(clientId: string, connectionId: string, requestId: string): Promise<Job>` | 同じ依頼と提供元の仕事を照会し、新たな生成を開始せずに状態を確認する。 Check an existing job with a current grant for the same client, route and scope. |
| `cancel(clientId: string, connectionId: string, requestId: string): Promise<Job>` | 提供元に取り消しを依頼し、結果が確認できたかを判別する。 Ask to cancel; only a provider response with state cancelled confirms cancellation. |

[宣言 / Source](../../../sdk/typescript/src/ai-connection.ts#L33) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manage-a-shared-ai-connection)

## attachBaselineGenerationContext

**使う場面 / When to use**　作成した5.4生成Contextをプロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定Contextを含むパッケージを得て、他のアプリで読み直せる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~typescript
attachBaselineGenerationContext(parentSource: Uint8Array, parentLimits: OstfpLimits, snapshotSource: Uint8Array, snapshotLimits: OstfpLimits, input: BaselineGenerationContextInput & { readonly documentPath: string; readonly snapshotPath: string; readonly assetId: string }): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>
~~~

**呼び出し方 / Call** `await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L287) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3621)

## authorBaselineGenerationContext

**使う場面 / When to use**　5.4の生成サービスに、今回の入力曲を明示したい。

**得られるもの / Outcome**　指定した楽曲スナップショットに結び付くContext文書を作成できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~typescript
authorBaselineGenerationContext(source: Uint8Array, limits: OstfpLimits, input: BaselineGenerationContextInput): Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorBaselineGenerationContext(source, limits, input)`

**戻り値 / Returns** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L259) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3601)

## authorDraftGenerationCandidate

**使う場面 / When to use**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの / Outcome**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~typescript
authorDraftGenerationCandidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, proposedScore: Uint8Array, input: { contextId: string; outcomeId: string; maxDocumentBytes: number; evidenceIds?: Partial<Record<PackageEvidenceRole, string>>; archiveExpressionReports?: readonly string[] }): Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>
~~~

**呼び出し方 / Call** `await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)`

**戻り値 / Returns** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L520) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

**使う場面 / When to use**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの / Outcome**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Bind a verified request to a distinct output project and context.

~~~typescript
authorDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, maxDocumentBytes: number, id: string): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)`

**戻り値 / Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L114) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

**使う場面 / When to use**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの / Outcome**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Bind a single Track and Score Tick interval to exact context bytes.

~~~typescript
authorDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, input: DraftGenerationInput): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>
~~~

**呼び出し方 / Call** `await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)`

**戻り値 / Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L40)

## BassCandidate

**使う場面 / When to use**　曲に入れる前にベースの位置と音高を確認したい。

**得られるもの / Outcome**　クリップ内Tickの位置・長さとMIDI音高を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
BassCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `requestId: string` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: readonly BassGeneratedNote[]` | — |

**この型を使う操作 / Used by** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[宣言 / Source](../../../sdk/typescript/src/bass-generation.ts#L35)

## BassGeneratedNote

**使う場面 / When to use**　曲に入れる前にベースの位置と音高を確認したい。

**得られるもの / Outcome**　クリップ内Tickの位置・長さとMIDI音高を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

A Note with a Clip-local start and duration in ticks.

~~~typescript
type BassGeneratedNote = MelodyGeneratedNote
~~~

[宣言 / Source](../../../sdk/typescript/src/bass-generation.ts#L8)

## BassGenerationContext

**使う場面 / When to use**　外部Providerに選べるベース音を渡したい。

**得られるもの / Outcome**　元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
BassGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `bassPitches: readonly [number, number]` | Root and written fifth in the requested root's register. |
| `beatsPerBar?: 2 \| 3` | Two dotted-quarter beats in 6/8, or three quarter beats in 3/4. Omission means four quarter beats. |
| `meter?: "6/8"` | — |
| `beatTicks?: number` | Dotted-quarter duration in Source Ticks for 6/8. Otherwise use ppq. |

[宣言 / Source](../../../sdk/typescript/src/bass-generation.ts#L10)

## BassGenerationRequest

**使う場面 / When to use**　ベースを入れる位置とルート音を指定したい。

**得られるもの / Outcome**　既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
type BassGenerationRequest = MelodyGenerationRequest
~~~

**この型を使う操作 / Used by** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[宣言 / Source](../../../sdk/typescript/src/bass-generation.ts#L7)

## BassProvider

**使う場面 / When to use**　3つのベース音を外部の生成器で選びたい。

**得られるもの / Outcome**　生成器を識別し、各枠のルートか第5音を表すインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
type BassProvider = (context: BassGenerationContext) => BassProviderResult | Promise<BassProviderResult>
~~~

**この型を使う操作 / Used by** [generateBass](generation.md#generatebass)

[宣言 / Source](../../../sdk/typescript/src/bass-generation.ts#L33)

## BassProviderResult

**使う場面 / When to use**　3つのベース音を外部の生成器で選びたい。

**得られるもの / Outcome**　生成器を識別し、各枠のルートか第5音を表すインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
BassProviderResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | One index into bassPitches for each note slot. Fixed 3/4 and 6/8 bars use two slots. |

[宣言 / Source](../../../sdk/typescript/src/bass-generation.ts#L26)

## commitGenerationProviderCandidate

**使う場面 / When to use**　サービスから返す生成候補をジョブに記録したい。

**得られるもの / Outcome**　確定結果を取得し、依頼と結び付いた候補として受け渡せる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Commit a verified candidate and its next running Job State as one revision.

~~~typescript
commitGenerationProviderCandidate(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, publication: Uint8Array, resultProject: Uint8Array, stateMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>
~~~

**呼び出し方 / Call** `await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2249) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

**使う場面 / When to use**　生成サービスで進捗や終了状態を確定したい。

**得られるもの / Outcome**　状態更新の確定結果を取得し、後続の照会に利用できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Commit a trusted worker update. Publication and cancellation flags use their dedicated operations.

~~~typescript
commitGenerationProviderJobState(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, message: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2356) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L266)

## commitGenerationProviderSubmit

**使う場面 / When to use**　生成サービス側で受け付けた依頼を記録したい。

**得られるもの / Outcome**　受付の確定結果を取得し、その後のジョブ照会に引き継げる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Commit an approved Submit before exposing its acceptance or replay response.

~~~typescript
commitGenerationProviderSubmit(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, serviceNamespace: string, requester: string, submit: InspectedSubmit, requestPath: string, proposedJobId: string, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>
~~~

**呼び出し方 / Call** `await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2197) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L132)

## compareCandidateFrameDurationLimit

**使う場面 / When to use**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの / Outcome**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Compare a range in the bound PCM source's own frame clock with a literal Offer limit.

~~~typescript
compareCandidateFrameDurationLimit(archive: Uint8Array, limits: OstfpLimits, offer: Uint8Array, maxDocumentBytes: number, selection: { assetId: string; startFrame: number; frameCount: number }): Promise<"within-limit" | "incompatible">
~~~

**呼び出し方 / Call** `await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)`

**戻り値 / Returns** `Promise<"within-limit" | "incompatible">`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1461) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L153)

## compareCandidateSourceDurationLimit

**使う場面 / When to use**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの / Outcome**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

~~~typescript
compareCandidateSourceDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**呼び出し方 / Call** `compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)`

**戻り値 / Returns** `"within-limit" | "incompatible"`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1436) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L80)

## compareDraftVisitDurationLimit

**使う場面 / When to use**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの / Outcome**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

~~~typescript
compareDraftVisitDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { performancePlanId: string; visitId: string; startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**呼び出し方 / Call** `compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)`

**戻り値 / Returns** `"within-limit" | "incompatible"`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1477) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L82)

## correlateGenerationCandidate

**使う場面 / When to use**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの / Outcome**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~typescript
correlateGenerationCandidate(candidate: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>, job: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>, prior?: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...
~~~

**呼び出し方 / Call** `correlateGenerationCandidate(candidate, job, prior)`

**戻り値 / Returns** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1952) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

**使う場面 / When to use**　あるサービスの提示条件が依頼内容と対応するか確かめたい。

**得られるもの / Outcome**　依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~typescript
correlateGenerationOffer(discovery: ReturnType<typeof inspectGenerationCapabilities>, submit: InspectedSubmit): Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>
~~~

**呼び出し方 / Call** `correlateGenerationOffer(discovery, submit)`

**戻り値 / Returns** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1333) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## createGenerationExchangeAiAdapter

**使う場面 / When to use**　共通AI接続から承認済みのGeneration Exchange依頼を送りたい。

**得られるもの / Outcome**　固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [DAW extensions](../../../docs/OVERVIEW.md#daw-extensions)

Bind one authorized frozen Generation Exchange 1.1 Submit to an AI connection adapter.

~~~typescript
createGenerationExchangeAiAdapter(binding: Binding, scopeId: string, maxMessageBytes: number, exchange: (message: ByteSequence) => Promise<ByteSequence>, nextMessageId: () => string, recoverSubmission?: (original: ByteSequence) => Promise<ByteSequence | undefined>): Transport
~~~

**呼び出し方 / Call** `createGenerationExchangeAiAdapter(binding, scopeId, maxMessageBytes, exchange, nextMessageId, recoverSubmission)`

**戻り値 / Returns** `Transport`

[宣言 / Source](../../../sdk/typescript/src/generation-ai-adapter.ts#L16) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L142)

## DraftCandidateReportReissueError

**使う場面 / When to use**　差し替えた候補のレポートを再発行できない原因を調べたい。

**得られるもの / Outcome**　再発行を妨げたエラーを呼び出し側で区別して扱える。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
DraftCandidateReportReissueError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `documentPath: string` | — |
| `fields: readonly string[]` | — |
| `constructor(documentPath: string, fields: readonly string[]): DraftCandidateReportReissueError` | — |

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L507) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

**使う場面 / When to use**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの / Outcome**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
DraftGenerationArtifacts
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `project: Uint8Array` | — |
| `context: Uint8Array` | — |

**この型を使う操作 / Used by** [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) · [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope)

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L109)

## DraftGenerationInput

**使う場面 / When to use**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの / Outcome**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
DraftGenerationInput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `startTick: number` | — |
| `durationTicks: number` | — |
| `instruction: string` | — |

**この型を使う操作 / Used by** [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) · [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest)

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L11)

## generateBass

**使う場面 / When to use**　選んだクリップに1小節のベースを提案したい。

**得られるもの / Outcome**　指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Propose a root and fifth pattern in one empty Bass Clip in a 3/4, 4/4 or 6/8 bar.

~~~typescript
generateBass(source: Uint8Array, request: BassGenerationRequest, maxByteLength: number, provider?: BassProvider): Promise<BassCandidate>
~~~

**呼び出し方 / Call** `await generateBass(source, request, maxByteLength, provider)`

**戻り値 / Returns** `Promise<BassCandidate>`

[宣言 / Source](../../../sdk/typescript/src/bass-generation.ts#L79) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-bass.mjs#L18)

## generateHarmony

**使う場面 / When to use**　空いている4小節にオフラインでコード進行を提案したい。

**得られるもの / Outcome**　明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Propose four Chords from a standalone Core using the offline recipe or an injected provider.

~~~typescript
generateHarmony(source: Uint8Array, request: HarmonyGenerationRequest, maxByteLength: number, provider?: HarmonyProvider): Promise<HarmonyCandidate>
~~~

**呼び出し方 / Call** `await generateHarmony(source, request, maxByteLength, provider)`

**戻り値 / Returns** `Promise<HarmonyCandidate>`

[宣言 / Source](../../../sdk/typescript/src/music-generation.ts#L238) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L114)

## generateMelody

**使う場面 / When to use**　既存の空のクリップに1小節分のメロディーを提案したい。

**得られるもの / Outcome**　指定したコードと音域から四分音符4つの候補を受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Propose one Note per beat within one existing empty melodic Clip in a 3/4, 4/4 or 6/8 bar.

~~~typescript
generateMelody(source: Uint8Array, request: MelodyGenerationRequest, maxByteLength: number, provider?: MelodyProvider): Promise<MelodyCandidate>
~~~

**呼び出し方 / Call** `await generateMelody(source, request, maxByteLength, provider)`

**戻り値 / Returns** `Promise<MelodyCandidate>`

[宣言 / Source](../../../sdk/typescript/src/melody-generation.ts#L250) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-melody.mjs#L20)

## generatePhrase

**使う場面 / When to use**　1小節に3パートをまとめて提案したい。

**得られるもの / Outcome**　同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Generate Melody, Bass and Rhythm candidates over one shared authored bar.

~~~typescript
generatePhrase(source: Uint8Array, request: PhraseGenerationRequest, maxByteLength: number, providers?: PhraseProviders): Promise<PhraseCandidate>
~~~

**呼び出し方 / Call** `await generatePhrase(source, request, maxByteLength, providers)`

**戻り値 / Returns** `Promise<PhraseCandidate>`

[宣言 / Source](../../../sdk/typescript/src/phrase-generation.ts#L62) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L158)

## generateRhythm

**使う場面 / When to use**　選んだドラムキットで1小節のビートを作りたい。

**得られるもの / Outcome**　キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Propose a one-bar Rhythm for three explicit Drum Kit slots.

~~~typescript
generateRhythm(source: Uint8Array, request: RhythmGenerationRequest, maxByteLength: number, provider?: RhythmProvider): Promise<RhythmCandidate>
~~~

**呼び出し方 / Call** `await generateRhythm(source, request, maxByteLength, provider)`

**戻り値 / Returns** `Promise<RhythmCandidate>`

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L134) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-rhythm.mjs#L22)

## GenerationCandidateDiagnostic

**使う場面 / When to use**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの / Outcome**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
GenerationCandidateDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: "missing-required-output" \| "context-projection" \| "resource-binding" \| "output-selection" \| "output-coverage" \| "audio-dependency" \| "score-dependency"` | — |
| `severity: "error" \| "warning"` | — |
| `status: string` | — |
| `outputId?: unknown` | — |
| `requirementId?: unknown` | — |
| `pointer?: string` | — |
| `evidenceIndex?: number` | — |

**この型を使う操作 / Used by** [validateGenerationCandidate](generation.md#validategenerationcandidate)

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1097)

## GenerationProjectArtifactInspection

**使う場面 / When to use**　生成交換で参照されたプロジェクト資料を確認したい。

**得られるもの / Outcome**　与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
GenerationProjectArtifactInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `archiveIdentity: Readonly<ArtifactIdentity>` | — |
| `project: OstfpInspection` | — |

**この型を使う操作 / Used by** [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember)

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L23)

## GenerationProviderJob

**使う場面 / When to use**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの / Outcome**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
GenerationProviderJob
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `requester: string` | — |
| `requestPath: string` | — |
| `submit: InspectedSubmit` | — |
| `history: GenerationHistory` | — |

**この型を使う操作 / Used by** [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2083)

## GenerationSubmissionLedger

**使う場面 / When to use**　同じ生成依頼が再送された場合に受付の扱いを決めたい。

**得られるもの / Outcome**　受付履歴と判定から、新規の送信と以前の送信を対応付けられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Local ledger for authoritatively approved submissions in one durable service namespace.

~~~typescript
GenerationSubmissionLedger
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(readonly serviceNamespace: string): GenerationSubmissionLedger` | — |
| `register(requester: string, submit: InspectedSubmit, newJobId: string): Readonly<{ disposition: "rejected"; code: "SERVICE_STATE_LOST"; }> \| Readonly<{ disposition: "rejected"; code: "IDEMPOTENCY_CONFLICT"; }> \| Readonly<{ disposition: "rejected"; code: "REQUEST_ID_CONFLICT"; }> \| Readonly<...> \| Readonly<...> \| Readonly<...>` | 認証済み依頼者の生成依頼を登録し、重複受付か新しいジョブかを判定する。 Register an approved Submit. The requester identity is supplied by the authenticated host. |
| `expire(jobId: string): void` | 指定した生成ジョブを期限切れとして扱う。 |
| `markStateLost(): void` | ジョブの保存状態を失ったことを受付台帳に記録する。 |
| `activeJobIds(): readonly string[]` | 受付台帳から現在有効なジョブのIDを列挙する。 |
| `verifyAdvancesFrom(previous: GenerationSubmissionLedger): void` | 古い台帳から現在の台帳への変化が履歴と整合するか検証する。 |
| `verifyRetainedJob(requester: string, submit: InspectedSubmit, jobId: string): void` | 保存したジョブが依頼者と提出内容に正しく結び付くか確かめる。 |
| `checkpoint(maxBytes: number): ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 |
| `static restore(serviceNamespace: string, source: Uint8Array, maxBytes: number): GenerationSubmissionLedger` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 |

**この型を使う操作 / Used by** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1121) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## HarmonyCandidate

**使う場面 / When to use**　曲を変える前に提案コードを確認したい。

**得られるもの / Outcome**　明示された元スコアと依頼に対応するコード候補を取得する。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
HarmonyCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `requestId: string` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: readonly HarmonyGeneratedChord[]` | — |

**この型を使う操作 / Used by** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[宣言 / Source](../../../sdk/typescript/src/music-generation.ts#L56)

## HarmonyGeneratedChord

**使う場面 / When to use**　候補のコード名と保存される位置を表示したい。

**得られるもの / Outcome**　Core形式と同じID、開始位置、長さ、ルートと音程を読む。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
HarmonyGeneratedChord
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `label: string` | — |
| `root: Pitch` | — |
| `intervals: readonly number[]` | — |

[宣言 / Source](../../../sdk/typescript/src/music-generation.ts#L47)

## HarmonyGenerationContext

**使う場面 / When to use**　Providerが依頼された調と拍子、小節位置、終止形を確認したい。

**得られるもの / Outcome**　元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
HarmonyGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `key: string` | — |
| `ppq: number` | — |
| `startTick: number` | — |
| `ticksPerBar: number` | — |
| `meter?: "3/4" \| "4/4" \| "6/8"` | Meter of the four selected bars. Older candidates may omit this field. |
| `mode?: HarmonyGenerationRequest["mode"]` | — |
| `ending?: HarmonyGenerationRequest["ending"]` | — |
| `seed?: number` | — |

[宣言 / Source](../../../sdk/typescript/src/music-generation.ts#L25)

## HarmonyGenerationRequest

**使う場面 / When to use**　生成する調、開始位置、保護区間と終止形を指定したい。

**得られるもの / Outcome**　長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
HarmonyGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `key: string` | Tonic with explicit spelling, such as "C", "F#" or "Db". |
| `mode?: "major" \| "minor" \| "harmonic-minor"` | Defaults to major. Use "minor" for natural minor and "harmonic-minor" for a raised seventh. |
| `protectedRanges?: readonly Range[]` | — |
| `ending?: "tonic" \| "dominant" \| "plagal"` | Optional ending. Tonic is I, dominant is V, and plagal requires IV to I. |
| `seed?: number` | Optional unsigned 32-bit seed for deterministic recipe selection. |

**この型を使う操作 / Used by** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[宣言 / Source](../../../sdk/typescript/src/music-generation.ts#L11)

## HarmonyProvider

**使う場面 / When to use**　音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい。

**得られるもの / Outcome**　共通の入力から4小節の度数候補を返す関数を差し替えられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
type HarmonyProvider = (context: HarmonyGenerationContext) => HarmonyProviderResult | Promise<HarmonyProviderResult>
~~~

**この型を使う操作 / Used by** [generateHarmony](generation.md#generateharmony)

[宣言 / Source](../../../sdk/typescript/src/music-generation.ts#L45) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

**使う場面 / When to use**　候補を作ったエンジンとコードの度数を示したい。

**得られるもの / Outcome**　エンジンID・版・小節順の4つの度数を渡す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
HarmonyProviderResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `degrees: readonly number[]` | Four diatonic triad degrees, in source-bar order. |

[宣言 / Source](../../../sdk/typescript/src/music-generation.ts#L38)

## initializeDraftAdoption

**使う場面 / When to use**　生成候補の採用を、元の状態から追跡したい。

**得られるもの / Outcome**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
initializeDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, project: Uint8Array, limits: OstfpLimits, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方 / Call** `await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)`

**戻り値 / Returns** `Promise<EfficientCheckpointWrite>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

**使う場面 / When to use**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの / Outcome**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Inspect the active candidate Generation context and pin the exact package examined.

~~~typescript
inspectCandidateGenerationInput(source: Uint8Array, limits: OstfpLimits, contextId: string, expectedArchive?: ArtifactIdentity): Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

**使う場面 / When to use**　生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。

**得られるもの / Outcome**　候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

~~~typescript
inspectDraftCandidateRenderDependencies(source: Uint8Array, limits: OstfpLimits, proposedScore: Uint8Array): Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>
~~~

**呼び出し方 / Call** `await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L358) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3273)

## inspectEditionGenerationContext

**使う場面 / When to use**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの / Outcome**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Check the exact history-free musical snapshot declared by a full edition Generation document.

~~~typescript
inspectEditionGenerationContext(project: OstfpInspection<"6.0.0">, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await inspectEditionGenerationContext(project, snapshotLimits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L343) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

**使う場面 / When to use**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの / Outcome**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

~~~typescript
inspectGenerationCancellationReply(cancelRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: ReturnType<typeof jobSnapshot>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**呼び出し方 / Call** `inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)`

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1800) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

**使う場面 / When to use**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの / Outcome**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Correlate a candidate notification and resolve its stored context resources.

~~~typescript
inspectGenerationCandidateBinding(message: Uint8Array, maxMessageBytes: number, submit: Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>, expectedJobId: string, projectSource: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...
~~~

**呼び出し方 / Call** `await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)`

**戻り値 / Returns** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1899) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

**使う場面 / When to use**　どの生成サービスへ依頼を送れるか判断したい。

**得られるもの / Outcome**　プロバイダーが宣言した機能と対応条件を読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Read one explicit discovery exchange and retain its exact request and response.

~~~typescript
inspectGenerationCapabilities(request: Uint8Array, reply: Uint8Array, maxMessageBytes: number): Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>
~~~

**呼び出し方 / Call** `inspectGenerationCapabilities(request, reply, maxMessageBytes)`

**戻り値 / Returns** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1302) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

**使う場面 / When to use**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの / Outcome**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Reconcile locally supplied job evidence and keep diagnostic notifications outside the state transition path.

~~~typescript
inspectGenerationClientJob(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[], diagnosticMessages: readonly Uint8Array[], maxDiagnosticBytes: number): Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...
~~~

**呼び出し方 / Call** `inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)`

**戻り値 / Returns** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2070) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

**使う場面 / When to use**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの / Outcome**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Read a wire diagnostic, and bind every identity the sender actually supplied.

~~~typescript
inspectGenerationDiagnostic(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, expectedJobId?: string, expectedReplyTo?: string): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...
~~~

**呼び出し方 / Call** `inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2034) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

**使う場面 / When to use**　ジョブでいつどの状態に移ったかを調べたい。

**得られるもの / Outcome**　記録された遷移をたどり、途中の更新や終了結果を追跡できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Validate available history without synthesizing missing sequences.

~~~typescript
inspectGenerationJobHistory(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[] = []): Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......
~~~

**呼び出し方 / Call** `inspectGenerationJobHistory(submit, snapshots, publications)`

**戻り値 / Returns** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1983) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

**使う場面 / When to use**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの / Outcome**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Retain the highest bound Job State and distinguish stale delivery from replay.

~~~typescript
inspectGenerationJobState(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...
~~~

**呼び出し方 / Call** `inspectGenerationJobState(message, maxMessageBytes, submit, previous)`

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1752) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

**使う場面 / When to use**　生成交換で参照されたプロジェクト資料を確認したい。

**得られるもの / Outcome**　与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

~~~typescript
inspectGenerationProjectArtifact(descriptor: unknown, source: Uint8Array, limits: OstfpLimits): Promise<GenerationProjectArtifactInspection>
~~~

**呼び出し方 / Call** `await inspectGenerationProjectArtifact(descriptor, source, limits)`

**戻り値 / Returns** `Promise<GenerationProjectArtifactInspection>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

**使う場面 / When to use**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの / Outcome**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Correlate a polling reply to its actual request and the retained complete snapshot.

~~~typescript
inspectGenerationStatusReply(statusRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**呼び出し方 / Call** `inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)`

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1832) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

**使う場面 / When to use**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの / Outcome**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Correlate accepted, replayed or rejected Submission to the exact Submit.

~~~typescript
inspectGenerationSubmission(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit): Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>
~~~

**呼び出し方 / Call** `inspectGenerationSubmission(message, maxMessageBytes, submit)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1718) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

**使う場面 / When to use**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの / Outcome**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Check frozen Submit bytes and the independently obtained request project.

~~~typescript
inspectGenerationSubmitBinding(message: Uint8Array, maxMessageBytes: number, maxRequestBytes: number, projectSource: Uint8Array, limits: OstfpLimits, requestPath: string): Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...
~~~

**呼び出し方 / Call** `await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L118)

## materializeBassCandidate

**使う場面 / When to use**　ベースの候補を照合して別のCoreを作りたい。

**得られるもの / Outcome**　元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Verify the candidate and return a separate Core with the selected Clip's Notes inserted.

~~~typescript
materializeBassCandidate(source: Uint8Array, request: BassGenerationRequest, candidate: BassCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>
~~~

**呼び出し方 / Call** `await materializeBassCandidate(source, request, candidate, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>`

[宣言 / Source](../../../sdk/typescript/src/bass-generation.ts#L100) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-bass.mjs#L19)

## materializeHarmonyCandidate

**使う場面 / When to use**　コード候補を元のスコアと照合し、確認用のCoreを作りたい。

**得られるもの / Outcome**　対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Revalidate a candidate against the exact authorized Core and return a new Score for review.

~~~typescript
materializeHarmonyCandidate(source: Uint8Array, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>
~~~

**呼び出し方 / Call** `await materializeHarmonyCandidate(source, request, candidate, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>`

[宣言 / Source](../../../sdk/typescript/src/music-generation.ts#L251) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L132)

## materializeMelodyCandidate

**使う場面 / When to use**　メロディーの候補を照合して確認用のCoreを作りたい。

**得られるもの / Outcome**　元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Recheck the candidate and return a separate Core with only the scoped Notes inserted.

~~~typescript
materializeMelodyCandidate(source: Uint8Array, request: MelodyGenerationRequest, candidate: MelodyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>
~~~

**呼び出し方 / Call** `await materializeMelodyCandidate(source, request, candidate, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>`

[宣言 / Source](../../../sdk/typescript/src/melody-generation.ts#L273) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-melody.mjs#L35)

## materializePhraseCandidate

**使う場面 / When to use**　確認した3パートを一度にスコアへ反映したい。

**得られるもの / Outcome**　すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Verify all three candidates against the original Core, then return one combined Core.

~~~typescript
materializePhraseCandidate(source: Uint8Array, request: PhraseGenerationRequest, candidate: PhraseCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await materializePhraseCandidate(source, request, candidate, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/phrase-generation.ts#L79) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L167)

## materializeRhythmCandidate

**使う場面 / When to use**　ビート候補を照合し指定クリップに反映したい。

**得られるもの / Outcome**　元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Verify the Rhythm candidate and return a separate Core with its selected Clip edited.

~~~typescript
materializeRhythmCandidate(source: Uint8Array, request: RhythmGenerationRequest, candidate: RhythmCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>
~~~

**呼び出し方 / Call** `await materializeRhythmCandidate(source, request, candidate, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>`

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L157) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-rhythm.mjs#L23)

## MelodyCandidate

**使う場面 / When to use**　適用する前にメロディーの位置と音高を確認したい。

**得られるもの / Outcome**　クリップ内TickとMIDI音高のノート候補を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
MelodyCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `requestId: string` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: readonly MelodyGeneratedNote[]` | — |

**この型を使う操作 / Used by** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[宣言 / Source](../../../sdk/typescript/src/melody-generation.ts#L56)

## MelodyGeneratedNote

**使う場面 / When to use**　適用する前にメロディーの位置と音高を確認したい。

**得られるもの / Outcome**　クリップ内TickとMIDI音高のノート候補を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
MelodyGeneratedNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `start: number` | Clip-local Tick. |
| `duration: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

[宣言 / Source](../../../sdk/typescript/src/melody-generation.ts#L47)

## MelodyGenerationContext

**使う場面 / When to use**　Providerに元バイトと使える音高を示したい。

**得られるもの / Outcome**　位置と許可された3音、PPQ、元Coreの識別が渡る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
MelodyGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `chordPitches: readonly number[]` | — |
| `beatsPerBar?: 2 \| 3` | Two dotted-quarter beats in 6/8, or three quarter beats in 3/4. Omission means four quarter beats. |
| `meter?: "6/8"` | Present for fixed compound meter. |
| `beatTicks?: number` | Dotted-quarter duration in Source Ticks for 6/8. Otherwise use ppq. |

[宣言 / Source](../../../sdk/typescript/src/melody-generation.ts#L22)

## MelodyGenerationRequest

**使う場面 / When to use**　メロディーを入れるクリップ、位置、音域を指定したい。

**得られるもの / Outcome**　トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
MelodyGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `rootPitch: number` | — |
| `velocity?: number` | — |
| `protectedRanges?: readonly Readonly<{ startTick: number; endTick: number }>[]` | — |

**この型を使う操作 / Used by** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[宣言 / Source](../../../sdk/typescript/src/melody-generation.ts#L10)

## MelodyProvider

**使う場面 / When to use**　独自の生成器で小節内の4音を選びたい。

**得られるもの / Outcome**　許可された音高のインデックス4件と生成器の識別を返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
type MelodyProvider = (context: MelodyGenerationContext) => MelodyProviderResult | Promise<MelodyProviderResult>
~~~

**この型を使う操作 / Used by** [generateMelody](generation.md#generatemelody)

[宣言 / Source](../../../sdk/typescript/src/melody-generation.ts#L45)

## MelodyProviderResult

**使う場面 / When to use**　独自の生成器で小節内の4音を選びたい。

**得られるもの / Outcome**　許可された音高のインデックス4件と生成器の識別を返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
MelodyProviderResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | One index into chordPitches per beat. |

[宣言 / Source](../../../sdk/typescript/src/melody-generation.ts#L38)

## PhraseCandidate

**使う場面 / When to use**　反映する前に3つの提案を比べたい。

**得られるもの / Outcome**　元のCoreの識別と、パートごとの候補を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
PhraseCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `requestId: string` | — |
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**この型を使う操作 / Used by** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[宣言 / Source](../../../sdk/typescript/src/phrase-generation.ts#L23)

## PhraseGenerationRequest

**使う場面 / When to use**　同じ小節の3パートの生成対象を設定したい。

**得られるもの / Outcome**　異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
PhraseGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**この型を使う操作 / Used by** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[宣言 / Source](../../../sdk/typescript/src/phrase-generation.ts#L10)

## PhraseProviders

**使う場面 / When to use**　1パートだけ生成器を差し替えたい。

**得られるもの / Outcome**　必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
PhraseProviders
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `melody?: MelodyProvider` | — |
| `bass?: BassProvider` | — |
| `rhythm?: RhythmProvider` | — |

**この型を使う操作 / Used by** [generatePhrase](generation.md#generatephrase)

[宣言 / Source](../../../sdk/typescript/src/phrase-generation.ts#L17)

## projectOstfpMusicalSnapshot

**使う場面 / When to use**　AIへ現在の制作状態から楽曲部分を渡したい。

**得られるもの / Outcome**　譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

Project a fixed 5.4 OSTFP to an independent history-free Score and its musical dependencies.

~~~typescript
projectOstfpMusicalSnapshot(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>
~~~

**呼び出し方 / Call** `await projectOstfpMusicalSnapshot(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/musical-snapshot.ts#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

**使う場面 / When to use**　生成候補の採用を、元の状態から追跡したい。

**得られるもの / Outcome**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
readDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number): Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>
~~~

**呼び出し方 / Call** `await readDraftAdoption(storage, namespace, maxBytes)`

**戻り値 / Returns** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L59)

## readGenerationProviderSubmission

**使う場面 / When to use**　提供元が受理した後に失われた生成依頼の応答を確認したい。

**得られるもの / Outcome**　認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Recover a retained Submission for the authenticated requester without writing or creating work.

~~~typescript
readGenerationProviderSubmission(storage: EfficientCheckpointStorage, storageKey: string, serviceNamespace: string, requester: string, originalSubmit: Uint8Array, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits, authorize?: () => boolean | Promise<boolean>): Promise<ByteSequence | undefined>
~~~

**呼び出し方 / Call** `await readGenerationProviderSubmission(storage, storageKey, serviceNamespace, requester, originalSubmit, responseMessageId, maxBytes, maxMessageBytes, limits, authorize)`

**戻り値 / Returns** `Promise<ByteSequence | undefined>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2393) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L66)

## respondGenerationProviderJob

**使う場面 / When to use**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの / Outcome**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Reply to a job control request using the authenticated host's requester scope.

~~~typescript
respondGenerationProviderJob(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, message: Uint8Array, responseMessageId: string, allowCancel: boolean, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2295) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L75)

## restoreGenerationProviderCheckpoint

**使う場面 / When to use**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの / Outcome**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Restore and recheck the original messages and archives in a joint provider checkpoint.

~~~typescript
restoreGenerationProviderCheckpoint(serviceNamespace: string, source: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...
~~~

**呼び出し方 / Call** `await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2104) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation-ai.mjs#L108)

## RhythmCandidate

**使う場面 / When to use**　適用前にドラムの位置と音色を確認したい。

**得られるもの / Outcome**　生成候補の開始・長さ・Sound Slot IDを確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
RhythmCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `requestId: string` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: readonly RhythmGeneratedNote[]` | — |

**この型を使う操作 / Used by** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L52)

## RhythmGeneratedNote

**使う場面 / When to use**　適用前にドラムの位置と音色を確認したい。

**得られるもの / Outcome**　生成候補の開始・長さ・Sound Slot IDを確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
RhythmGeneratedNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `soundSlotId: string` | — |
| `velocity?: number` | — |

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L44)

## RhythmGenerationContext

**使う場面 / When to use**　外部Providerにリズムの範囲と音色を伝えたい。

**得られるもの / Outcome**　元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
RhythmGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `kitId: string` | — |
| `slotIds: readonly [string, string, string]` | Kick, snare, closed hat in this order. |
| `beatsPerBar?: 3` | Present for 3/4. When both meter fields are absent, the bar is 4/4. |
| `meter?: "6/8"` | A compound bar groups the six eighth-note steps as 3 + 3. |

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L14)

## RhythmGenerationRequest

**使う場面 / When to use**　ドラムのクリップ、小節、キットと音色を指定したい。

**得られるもの / Outcome**　トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
RhythmGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `kitId: string` | — |
| `kickSlotId: string` | — |
| `snareSlotId: string` | — |
| `hatSlotId: string` | — |

**この型を使う操作 / Used by** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L7)

## RhythmHit

**使う場面 / When to use**　別の生成器でキットの発音位置を選びたい。

**得られるもの / Outcome**　各発音の八分音符位置とスロットのインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Select one eighth-note step and a slot index within the three role assignments.

~~~typescript
RhythmHit
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `step: number` | Zero-based eighth-note position within the selected bar. |
| `slotIndex: number` | — |

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L30)

## RhythmProvider

**使う場面 / When to use**　別の生成器でキットの発音位置を選びたい。

**得られるもの / Outcome**　各発音の八分音符位置とスロットのインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
type RhythmProvider = (context: RhythmGenerationContext) => RhythmProviderResult | Promise<RhythmProviderResult>
~~~

**この型を使う操作 / Used by** [generateRhythm](generation.md#generaterhythm)

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L42)

## RhythmProviderResult

**使う場面 / When to use**　別の生成器でキットの発音位置を選びたい。

**得られるもの / Outcome**　各発音の八分音符位置とスロットのインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
RhythmProviderResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `hits: readonly RhythmHit[]` | — |

[宣言 / Source](../../../sdk/typescript/src/rhythm-generation.ts#L36)

## saveGenerationProviderCheckpoint

**使う場面 / When to use**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの / Outcome**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Validate and atomically publish one complete provider checkpoint through revisioned storage.

~~~typescript
saveGenerationProviderCheckpoint(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, ledger: GenerationSubmissionLedger, jobs: readonly GenerationProviderJob[], maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>
~~~

**呼び出し方 / Call** `await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2146) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation-ai.mjs#L111)

## validateBaselineActiveGenerationContext

**使う場面 / When to use**　プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。

**得られるもの / Outcome**　有効なContextの照合結果と、問題が見つかった箇所を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

Validate the selected active context without requiring an exchange request.

~~~typescript
validateBaselineActiveGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L335) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2778)

## validateGenerationCandidate

**使う場面 / When to use**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの / Outcome**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Report local diagnostics from an inspected candidate while retaining its original evidence.

~~~typescript
validateGenerationCandidate(binding: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): readonly GenerationCandidateDiagnostic[]
~~~

**呼び出し方 / Call** `validateGenerationCandidate(binding)`

**戻り値 / Returns** `readonly GenerationCandidateDiagnostic[]`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1859) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

**使う場面 / When to use**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの / Outcome**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

Check independently supplied replacement Render bindings without admitting a Note-only candidate.

~~~typescript
verifyDraftCandidateRenderReplacement(source: Uint8Array, sourceLimits: OstfpLimits, candidate: Uint8Array, candidateLimits: OstfpLimits, proposedScore: Uint8Array, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L386) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3298)

## verifyDraftGenerationNoteScope

**使う場面 / When to use**　部分アレンジが許可した範囲だけを変更したか採用前に確認したい。

**得られるもの / Outcome**　ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Check Score-only Note differences after binding the outcome to the exact artifacts.

~~~typescript
verifyDraftGenerationNoteScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L188) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4922)

## verifyDraftGenerationOutcome

**使う場面 / When to use**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの / Outcome**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Verify a received outcome without applying or adopting the candidate.

~~~typescript
verifyDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...
~~~

**呼び出し方 / Call** `await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L148) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4907)

## verifyDraftGenerationPackageScope

**使う場面 / When to use**　部分アレンジが許可した範囲だけを変更したか採用前に確認したい。

**得られるもの / Outcome**　ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Verify the bounded package delta, including exact dependent digest updates.

~~~typescript
verifyDraftGenerationPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....
~~~

**呼び出し方 / Call** `await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L236) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4508)

## verifyDraftGenerationRequest

**使う場面 / When to use**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの / Outcome**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Verify an external generation request with the supplied context and ZIP.

~~~typescript
verifyDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, request: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>
~~~

**呼び出し方 / Call** `await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L90) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

**使う場面 / When to use**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの / Outcome**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

Verify a single replacement Render package delta and the exact bound generation outcome.

~~~typescript
verifyDraftRenderReplacementPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...
~~~

**呼び出し方 / Call** `await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**戻り値 / Returns** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L424) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3323)

## verifyGenerationRequestMember

**使う場面 / When to use**　別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい。

**得られるもの / Outcome**　明示したメンバーパスでRequestのバイトを照合できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Corroborate the exact Request bytes at a caller-selected package member path.

~~~typescript
verifyGenerationRequestMember(artifact: GenerationProjectArtifactInspection, path: string, requestSha256: unknown, requestByteLength: unknown): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L53) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)
