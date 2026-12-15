<a id="typescript--track-generation-inputs-candidates-and-adoption"></a>
# TypeScript · 生成の入力・候補・採用を追う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](generation.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/generation.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/typescript/generation.md)



生成の入力・候補・採用を追う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [adoptDraftDspFallbackReplacement](#adoptdraftdspfallbackreplacement) | DSPの代替レンダーを用いる生成候補を採用したい。 | 代替素材とその結び付きを確認して、対応する採用処理を進められる。 |
| [adoptDraftGenerationCandidate](#adoptdraftgenerationcandidate) | 確認した生成候補をプロジェクトに採用したい。 | 採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。 |
| [adoptDraftRenderReplacementCandidate](#adoptdraftrenderreplacementcandidate) | 古いレンダーを検査済み候補に差し替えたい。 | 対応するレンダー交換の採用状態を得られる。 |
| [AiConnectionManager](#aiconnectionmanager) | DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい | 接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。 |
| [attachBaselineGenerationContext](#attachbaselinegenerationcontext) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [authorBaselineGenerationContext](#authorbaselinegenerationcontext) | 5.4の生成サービスに、今回の入力曲を明示したい。 | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [authorDraftGenerationCandidate](#authordraftgenerationcandidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [authorDraftGenerationOutcome](#authordraftgenerationoutcome) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [authorDraftGenerationRequest](#authordraftgenerationrequest) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [BassCandidate](#basscandidate) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGeneratedNote](#bassgeneratednote) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGenerationContext](#bassgenerationcontext) | 外部Providerに選べるベース音を渡したい | 元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。 |
| [BassGenerationRequest](#bassgenerationrequest) | ベースを入れる位置とルート音を指定したい | 既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。 |
| [BassProvider](#bassprovider) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [BassProviderResult](#bassproviderresult) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [commitGenerationProviderCandidate](#commitgenerationprovidercandidate) | サービスから返す生成候補をジョブに記録したい。 | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [commitGenerationProviderJobState](#commitgenerationproviderjobstate) | 生成サービスで進捗や終了状態を確定したい。 | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [commitGenerationProviderSubmit](#commitgenerationprovidersubmit) | 生成サービス側で受け付けた依頼を記録したい。 | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [compareCandidateFrameDurationLimit](#comparecandidateframedurationlimit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compareCandidateSourceDurationLimit](#comparecandidatesourcedurationlimit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compareDraftVisitDurationLimit](#comparedraftvisitdurationlimit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [correlateGenerationCandidate](#correlategenerationcandidate) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [correlateGenerationOffer](#correlategenerationoffer) | あるサービスの提示条件が依頼内容と対応するか確かめたい。 | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [createGenerationExchangeAiAdapter](#creategenerationexchangeaiadapter) | 共通AI接続から承認済みのGeneration Exchange依頼を送りたい | 固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。 |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | 差し替えた候補のレポートを再発行できない原因を調べたい。 | 再発行を妨げたエラーを呼び出し側で区別して扱える。 |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationInput](#draftgenerationinput) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [generateBass](#generatebass) | 選んだクリップに1小節のベースを提案したい | 指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。 |
| [generateHarmony](#generateharmony) | 空いている4小節にオフラインでコード進行を提案したい | 明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。 |
| [generateMelody](#generatemelody) | 既存の空のクリップに1小節分のメロディーを提案したい | 指定したコードと音域から四分音符4つの候補を受け取る。 |
| [generatePhrase](#generatephrase) | 1小節に3パートをまとめて提案したい | 同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。 |
| [generateRhythm](#generaterhythm) | 選んだドラムキットで1小節のビートを作りたい | キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。 |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | 生成交換で参照されたプロジェクト資料を確認したい。 | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [GenerationProviderJob](#generationproviderjob) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationSubmissionLedger](#generationsubmissionledger) | 同じ生成依頼が再送された場合に受付の扱いを決めたい。 | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [HarmonyCandidate](#harmonycandidate) | 曲を変える前に提案コードを確認したい | 明示された元スコアと依頼に対応するコード候補を取得する。 |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | 候補のコード名と保存される位置を表示したい | Core形式と同じID、開始位置、長さ、ルートと音程を読む。 |
| [HarmonyGenerationContext](#harmonygenerationcontext) | Providerが依頼された調と拍子、小節位置、終止形を確認したい。 | 元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。 |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | 生成する調、開始位置、保護区間と終止形を指定したい | 長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。 |
| [HarmonyProvider](#harmonyprovider) | 音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい | 共通の入力から4小節の度数候補を返す関数を差し替えられる。 |
| [HarmonyProviderResult](#harmonyproviderresult) | 候補を作ったエンジンとコードの度数を示したい | エンジンID・版・小節順の4つの度数を渡す。 |
| [initializeDraftAdoption](#initializedraftadoption) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [inspectCandidateGenerationInput](#inspectcandidategenerationinput) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspectDraftCandidateRenderDependencies](#inspectdraftcandidaterenderdependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [inspectEditionGenerationContext](#inspecteditiongenerationcontext) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspectGenerationCancellationReply](#inspectgenerationcancellationreply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspectGenerationCandidateBinding](#inspectgenerationcandidatebinding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [inspectGenerationCapabilities](#inspectgenerationcapabilities) | どの生成サービスへ依頼を送れるか判断したい。 | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [inspectGenerationClientJob](#inspectgenerationclientjob) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [inspectGenerationDiagnostic](#inspectgenerationdiagnostic) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [inspectGenerationJobHistory](#inspectgenerationjobhistory) | ジョブでいつどの状態に移ったかを調べたい。 | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [inspectGenerationJobState](#inspectgenerationjobstate) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [inspectGenerationProjectArtifact](#inspectgenerationprojectartifact) | 生成交換で参照されたプロジェクト資料を確認したい。 | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [inspectGenerationStatusReply](#inspectgenerationstatusreply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspectGenerationSubmission](#inspectgenerationsubmission) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [inspectGenerationSubmitBinding](#inspectgenerationsubmitbinding) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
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
| [projectOstfpMusicalSnapshot](#projectostfpmusicalsnapshot) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [readDraftAdoption](#readdraftadoption) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [readGenerationProviderSubmission](#readgenerationprovidersubmission) | 提供元が受理した後に失われた生成依頼の応答を確認したい | 認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。 |
| [respondGenerationProviderJob](#respondgenerationproviderjob) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [restoreGenerationProviderCheckpoint](#restoregenerationprovidercheckpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [RhythmCandidate](#rhythmcandidate) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGeneratedNote](#rhythmgeneratednote) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGenerationContext](#rhythmgenerationcontext) | 外部Providerにリズムの範囲と音色を伝えたい | 元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。 |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | ドラムのクリップ、小節、キットと音色を指定したい | トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。 |
| [RhythmHit](#rhythmhit) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProvider](#rhythmprovider) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProviderResult](#rhythmproviderresult) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [saveGenerationProviderCheckpoint](#savegenerationprovidercheckpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [validateBaselineActiveGenerationContext](#validatebaselineactivegenerationcontext) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [validateGenerationCandidate](#validategenerationcandidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [verifyDraftCandidateRenderReplacement](#verifydraftcandidaterenderreplacement) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verifyDraftGenerationNoteScope](#verifydraftgenerationnotescope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verifyDraftGenerationOutcome](#verifydraftgenerationoutcome) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [verifyDraftGenerationPackageScope](#verifydraftgenerationpackagescope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verifyDraftGenerationRequest](#verifydraftgenerationrequest) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [verifyDraftRenderReplacementPackageScope](#verifydraftrenderreplacementpackagescope) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verifyGenerationRequestMember](#verifygenerationrequestmember) | 別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい。 | 明示したメンバーパスでRequestのバイトを照合できる。 |

## adoptDraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement)

**使う場面**　DSPの代替レンダーを用いる生成候補を採用したい。

**得られるもの**　代替素材とその結び付きを確認して、対応する採用処理を進められる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

原子力的に認証されたポータブルDSPの落下回転置き換えを採用し、その受信を記録します。

~~~typescript
adoptDraftDspFallbackReplacement(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方** `await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/native-adoption.ts#L91) · [操作の契約](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate)

**使う場面**　確認した生成候補をプロジェクトに採用したい。

**得られるもの**　採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
adoptDraftGenerationCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方** `await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/native-adoption.ts#L60) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate)

**使う場面**　古いレンダーを検査済み候補に差し替えたい。

**得られるもの**　対応するレンダー交換の採用状態を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

確認された単一レンダー代替品を含むパッケージの明確な採用。

~~~typescript
adoptDraftRenderReplacementCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方** `await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/native-adoption.ts#L75) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1093)

## AiConnectionManager

[EN](../../../../en/sdk/reference/typescript/generation.md#aiconnectionmanager) · [ES](../../../../es/sdk/reference/typescript/generation.md#aiconnectionmanager) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#aiconnectionmanager)

**使う場面**　DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい。

**得られるもの**　接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [DAW拡張機能](../../../../../OVERVIEW.ja.md#daw-extensions)

信頼できるアプリ側でAI提供元アダプターの接続を管理します。通信と認証情報は連携側が扱います。

~~~typescript
AiConnectionManager
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `connect(grant: Grant, transport: Transport): string` | 認可済みの提供元と利用範囲を登録し、呼び出し元専用の接続IDを取得する。 認可・合意済みの許可と、提供元に結び付け済みのアダプターを登録します。 |
| `disconnect(clientId: string, connectionId: string): void` | 許可を即時失効させます。提供元のジョブは続く場合があります。 |
| `submit(clientId: string, connectionId: string, request: ApprovedRequest, recordAttempt?: (attempt: Attempt) => Promise<boolean>): Promise<Job>` | 承認済みのデータだけを送り、応答したジョブの状態を確認する。 アプリが送信を承認した不変のバイト列を送ります。 |
| `resume(clientId: string, connectionId: string, request: ApprovedRequest, retained: Attempt): Promise<Job>` | 新たに認可した接続で、記録済みの依頼を提供元への読み取り専用照会から復元します。 |
| `status(clientId: string, connectionId: string, requestId: string): Promise<Job>` | 同じ依頼と提供元の仕事を照会し、新たな生成を開始せずに状態を確認する。 同じ呼び出し元・接続経路・範囲に対する有効な許可で、既存のジョブを照会します。 |
| `cancel(clientId: string, connectionId: string, requestId: string): Promise<Job>` | 提供元に取り消しを依頼し、結果が確認できたかを判別する。 取消を要求します。提供元が cancelled を返した時点で取消が確定します。 |

[宣言](../../../../../../sdk/typescript/src/ai-connection.ts#L33) · [操作の契約](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attachBaselineGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext)

**使う場面**　作成した5.4生成Contextをプロジェクトと一緒に渡したい。

**得られるもの**　指定Contextを含むパッケージを得て、他のアプリで読み直せる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

新しく作成されたコンテキストと独立したZIPのスナップショットを 5.4 親に結びつける。

~~~typescript
attachBaselineGenerationContext(parentSource: Uint8Array, parentLimits: OstfpLimits, snapshotSource: Uint8Array, snapshotLimits: OstfpLimits, input: BaselineGenerationContextInput & { readonly documentPath: string; readonly snapshotPath: string; readonly assetId: string }): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>
~~~

**呼び出し方** `await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L287) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3627)

## authorBaselineGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext)

**使う場面**　5.4の生成サービスに、今回の入力曲を明示したい。

**得られるもの**　指定した楽曲スナップショットに結び付くContext文書を作成できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

新鮮なスタンダード・ジェネラティブ・ミュージック・コンテキストを、閉鎖された 5.4 音楽のスナップショットのために作成します。

~~~typescript
authorBaselineGenerationContext(source: Uint8Array, limits: OstfpLimits, input: BaselineGenerationContextInput): Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>
~~~

**呼び出し方** `await authorBaselineGenerationContext(source, limits, input)`

**戻り値** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L259) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3607)

## authorDraftGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationcandidate)

**使う場面**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

提案されたスコアをパッケージし、候補者を返す前にそのノート範囲を確認します。

~~~typescript
authorDraftGenerationCandidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, proposedScore: Uint8Array, input: { contextId: string; outcomeId: string; maxDocumentBytes: number; evidenceIds?: Partial<Record<PackageEvidenceRole, string>>; archiveExpressionReports?: readonly string[] }): Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>
~~~

**呼び出し方** `await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)`

**戻り値** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L520) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationoutcome) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationoutcome)

**使う場面**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

確認されたリクエストを別の生産プロジェクトと文脈に結びつける。

~~~typescript
authorDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, maxDocumentBytes: number, id: string): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>
~~~

**呼び出し方** `await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)`

**戻り値** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L114) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationrequest)

**使う場面**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

単一の Track と Score Tick の間隔を正確なコンテキストバイトに結びつける。

~~~typescript
authorDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, input: DraftGenerationInput): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>
~~~

**呼び出し方** `await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)`

**戻り値** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L54) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/draft-adoption.mjs#L40)

## BassCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#basscandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#basscandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#basscandidate)

**使う場面**　曲に入れる前にベースの位置と音高を確認したい。

**得られるもの**　クリップ内Tickの位置・長さとMIDI音高を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
BassCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `requestId: string` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: readonly BassGeneratedNote[]` | — |

**この型を使う操作** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[宣言](../../../../../../sdk/typescript/src/bass-generation.ts#L35)

## BassGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgeneratednote)

**使う場面**　曲に入れる前にベースの位置と音高を確認したい。

**得られるもの**　クリップ内Tickの位置・長さとMIDI音高を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

開始位置と長さをクリップ内のTickで表すノートです。

~~~typescript
type BassGeneratedNote = MelodyGeneratedNote
~~~

[宣言](../../../../../../sdk/typescript/src/bass-generation.ts#L8)

## BassGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgenerationcontext)

**使う場面**　外部Providerに選べるベース音を渡したい。

**得られるもの**　元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
BassGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `bassPitches: readonly [number, number]` | 指定したルート音の音域でのルートと、コードに記録された第5音です。 |
| `beatsPerBar?: 2 \| 3` | 6/8では付点四分音符が2拍、3/4では四分音符が3拍。省略時は四分音符が4拍。 |
| `meter?: "6/8"` | — |
| `beatTicks?: number` | 6/8では付点四分音符の長さをSource Tickで表す。それ以外はppqを使う。 |

[宣言](../../../../../../sdk/typescript/src/bass-generation.ts#L10)

## BassGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgenerationrequest)

**使う場面**　ベースを入れる位置とルート音を指定したい。

**得られるもの**　既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
type BassGenerationRequest = MelodyGenerationRequest
~~~

**この型を使う操作** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[宣言](../../../../../../sdk/typescript/src/bass-generation.ts#L7)

## BassProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#bassprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassprovider)

**使う場面**　3つのベース音を外部の生成器で選びたい。

**得られるもの**　生成器を識別し、各枠のルートか第5音を表すインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
type BassProvider = (context: BassGenerationContext) => BassProviderResult | Promise<BassProviderResult>
~~~

**この型を使う操作** [generateBass](generation.md#generatebass)

[宣言](../../../../../../sdk/typescript/src/bass-generation.ts#L33)

## BassProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#bassproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassproviderresult)

**使う場面**　3つのベース音を外部の生成器で選びたい。

**得られるもの**　生成器を識別し、各枠のルートか第5音を表すインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
BassProviderResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | 各ノート枠にbassPitchesのインデックスを一つ指定する。固定3/4・6/8の小節には枠が二つある。 |

[宣言](../../../../../../sdk/typescript/src/bass-generation.ts#L26)

## commitGenerationProviderCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate)

**使う場面**　サービスから返す生成候補をジョブに記録したい。

**得られるもの**　確定結果を取得し、依頼と結び付いた候補として受け渡せる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

検証された候補者とその次の実施の雇用状態を一つの修正として任命します。

~~~typescript
commitGenerationProviderCandidate(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, publication: Uint8Array, resultProject: Uint8Array, stateMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>
~~~

**呼び出し方** `await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2249) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate)

**使う場面**　生成サービスで進捗や終了状態を確定したい。

**得られるもの**　状態更新の確定結果を取得し、後続の照会に利用できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

信頼できる労働者更新を出版およびキャンセルフラッグは、彼らの専用作業を使用します。

~~~typescript
commitGenerationProviderJobState(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, message: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>
~~~

**呼び出し方** `await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2356) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L266)

## commitGenerationProviderSubmit

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit)

**使う場面**　生成サービス側で受け付けた依頼を記録したい。

**得られるもの**　受付の確定結果を取得し、その後のジョブ照会に引き継げる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

承認された提出を提出する前に、その受け入れまたは再回答を示す。

~~~typescript
commitGenerationProviderSubmit(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, serviceNamespace: string, requester: string, submit: InspectedSubmit, requestPath: string, proposedJobId: string, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>
~~~

**呼び出し方** `await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2197) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L132)

## compareCandidateFrameDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit)

**使う場面**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

結合されたPCMソースのフレーム時計の範囲を文字通りオファー制限と比較します。

~~~typescript
compareCandidateFrameDurationLimit(archive: Uint8Array, limits: OstfpLimits, offer: Uint8Array, maxDocumentBytes: number, selection: { assetId: string; startFrame: number; frameCount: number }): Promise<"within-limit" | "incompatible">
~~~

**呼び出し方** `await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)`

**戻り値** `Promise<"within-limit" | "incompatible">`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1461) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L153)

## compareCandidateSourceDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit)

**使う場面**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

候補者のスコアのソースティック範囲を文字通り10分のオファー制限と比較します。

~~~typescript
compareCandidateSourceDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**呼び出し方** `compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)`

**戻り値** `"within-limit" | "incompatible"`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1436) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L80)

## compareDraftVisitDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit)

**使う場面**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

プロジェクトの最終訪問範囲をオファーの文字通り十数期限と比較します。

~~~typescript
compareDraftVisitDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { performancePlanId: string; visitId: string; startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**呼び出し方** `compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)`

**戻り値** `"within-limit" | "incompatible"`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1477) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L82)

## correlateGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#correlategenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#correlategenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#correlategenerationcandidate)

**使う場面**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

残された仕事に対して、欠けているスナップショットを発明せずに配達する。

~~~typescript
correlateGenerationCandidate(candidate: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>, job: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>, prior?: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...
~~~

**呼び出し方** `correlateGenerationCandidate(candidate, job, prior)`

**戻り値** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1952) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

[EN](../../../../en/sdk/reference/typescript/generation.md#correlategenerationoffer) · [ES](../../../../es/sdk/reference/typescript/generation.md#correlategenerationoffer) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#correlategenerationoffer)

**使う場面**　あるサービスの提示条件が依頼内容と対応するか確かめたい。

**得られるもの**　依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

正確に選択された能力と発見の証拠に対する1つのオファーを確認します。

~~~typescript
correlateGenerationOffer(discovery: ReturnType<typeof inspectGenerationCapabilities>, submit: InspectedSubmit): Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>
~~~

**呼び出し方** `correlateGenerationOffer(discovery, submit)`

**戻り値** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1333) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## createGenerationExchangeAiAdapter

[EN](../../../../en/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter) · [ES](../../../../es/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter)

**使う場面**　共通AI接続から承認済みのGeneration Exchange依頼を送りたい。

**得られるもの**　固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [DAW拡張機能](../../../../../OVERVIEW.ja.md#daw-extensions)

承認済みの固定SubmitをGeneration Exchange 1.1のAI接続アダプターに結び付けます。

~~~typescript
createGenerationExchangeAiAdapter(binding: Binding, scopeId: string, maxMessageBytes: number, exchange: (message: ByteSequence) => Promise<ByteSequence>, nextMessageId: () => string, recoverSubmission?: (original: ByteSequence) => Promise<ByteSequence | undefined>): Transport
~~~

**呼び出し方** `createGenerationExchangeAiAdapter(binding, scopeId, maxMessageBytes, exchange, nextMessageId, recoverSubmission)`

**戻り値** `Transport`

[宣言](../../../../../../sdk/typescript/src/generation-ai-adapter.ts#L16) · [操作の契約](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L142)

## DraftCandidateReportReissueError

[EN](../../../../en/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror)

**使う場面**　差し替えた候補のレポートを再発行できない原因を調べたい。

**得られるもの**　再発行を妨げたエラーを呼び出し側で区別して扱える。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
DraftCandidateReportReissueError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `documentPath: string` | — |
| `fields: readonly string[]` | — |
| `constructor(documentPath: string, fields: readonly string[]): DraftCandidateReportReissueError` | — |

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L507) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[EN](../../../../en/sdk/reference/typescript/generation.md#draftgenerationartifacts) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftgenerationartifacts) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftgenerationartifacts)

**使う場面**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
DraftGenerationArtifacts
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `project: Uint8Array` | — |
| `context: Uint8Array` | — |

**この型を使う操作** [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) · [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope)

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L109)

## DraftGenerationInput

[EN](../../../../en/sdk/reference/typescript/generation.md#draftgenerationinput) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftgenerationinput) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftgenerationinput)

**使う場面**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
DraftGenerationInput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `startTick: number` | — |
| `durationTicks: number` | — |
| `instruction: string` | — |

**この型を使う操作** [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) · [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest)

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L11)

## generateBass

[EN](../../../../en/sdk/reference/typescript/generation.md#generatebass) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatebass) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatebass)

**使う場面**　選んだクリップに1小節のベースを提案したい。

**得られるもの**　指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

3/4・4/4・6/8の空のBass Clip一つに、ルートと5度のパターンを提案する。

~~~typescript
generateBass(source: Uint8Array, request: BassGenerationRequest, maxByteLength: number, provider?: BassProvider): Promise<BassCandidate>
~~~

**呼び出し方** `await generateBass(source, request, maxByteLength, provider)`

**戻り値** `Promise<BassCandidate>`

[宣言](../../../../../../sdk/typescript/src/bass-generation.ts#L79) · [操作の契約](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-bass.mjs#L18)

## generateHarmony

[EN](../../../../en/sdk/reference/typescript/generation.md#generateharmony) · [ES](../../../../es/sdk/reference/typescript/generation.md#generateharmony) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generateharmony)

**使う場面**　空いている4小節にオフラインでコード進行を提案したい。

**得られるもの**　明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

単体Coreを入力に、内蔵レシピまたは指定のProviderで4つのコードを提案します。

~~~typescript
generateHarmony(source: Uint8Array, request: HarmonyGenerationRequest, maxByteLength: number, provider?: HarmonyProvider): Promise<HarmonyCandidate>
~~~

**呼び出し方** `await generateHarmony(source, request, maxByteLength, provider)`

**戻り値** `Promise<HarmonyCandidate>`

[宣言](../../../../../../sdk/typescript/src/music-generation.ts#L238) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L114)

## generateMelody

[EN](../../../../en/sdk/reference/typescript/generation.md#generatemelody) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatemelody) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatemelody)

**使う場面**　既存の空のクリップに1小節分のメロディーを提案したい。

**得られるもの**　指定したコードと音域から四分音符4つの候補を受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

3/4・4/4・6/8の既存の空メロディーClip一つに、各拍のNoteを一つずつ提案する。

~~~typescript
generateMelody(source: Uint8Array, request: MelodyGenerationRequest, maxByteLength: number, provider?: MelodyProvider): Promise<MelodyCandidate>
~~~

**呼び出し方** `await generateMelody(source, request, maxByteLength, provider)`

**戻り値** `Promise<MelodyCandidate>`

[宣言](../../../../../../sdk/typescript/src/melody-generation.ts#L250) · [操作の契約](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-melody.mjs#L20)

## generatePhrase

[EN](../../../../en/sdk/reference/typescript/generation.md#generatephrase) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatephrase) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatephrase)

**使う場面**　1小節に3パートをまとめて提案したい。

**得られるもの**　同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

同じ小節にMelody、Bass、Rhythmの候補を生成します。

~~~typescript
generatePhrase(source: Uint8Array, request: PhraseGenerationRequest, maxByteLength: number, providers?: PhraseProviders): Promise<PhraseCandidate>
~~~

**呼び出し方** `await generatePhrase(source, request, maxByteLength, providers)`

**戻り値** `Promise<PhraseCandidate>`

[宣言](../../../../../../sdk/typescript/src/phrase-generation.ts#L62) · [操作の契約](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L158)

## generateRhythm

[EN](../../../../en/sdk/reference/typescript/generation.md#generaterhythm) · [ES](../../../../es/sdk/reference/typescript/generation.md#generaterhythm) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generaterhythm)

**使う場面**　選んだドラムキットで1小節のビートを作りたい。

**得られるもの**　キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

明示した3つのキット内スロットで1小節のリズムを提案します。

~~~typescript
generateRhythm(source: Uint8Array, request: RhythmGenerationRequest, maxByteLength: number, provider?: RhythmProvider): Promise<RhythmCandidate>
~~~

**呼び出し方** `await generateRhythm(source, request, maxByteLength, provider)`

**戻り値** `Promise<RhythmCandidate>`

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L134) · [操作の契約](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-rhythm.mjs#L22)

## GenerationCandidateDiagnostic

[EN](../../../../en/sdk/reference/typescript/generation.md#generationcandidatediagnostic) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationcandidatediagnostic) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationcandidatediagnostic)

**使う場面**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
GenerationCandidateDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: "missing-required-output" \| "context-projection" \| "resource-binding" \| "output-selection" \| "output-coverage" \| "audio-dependency" \| "score-dependency"` | — |
| `severity: "error" \| "warning"` | — |
| `status: string` | — |
| `outputId?: unknown` | — |
| `requirementId?: unknown` | — |
| `pointer?: string` | — |
| `evidenceIndex?: number` | — |

**この型を使う操作** [validateGenerationCandidate](generation.md#validategenerationcandidate)

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1097)

## GenerationProjectArtifactInspection

[EN](../../../../en/sdk/reference/typescript/generation.md#generationprojectartifactinspection) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationprojectartifactinspection) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationprojectartifactinspection)

**使う場面**　生成交換で参照されたプロジェクト資料を確認したい。

**得られるもの**　与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
GenerationProjectArtifactInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `archiveIdentity: Readonly<ArtifactIdentity>` | — |
| `project: OstfpInspection` | — |

**この型を使う操作** [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember)

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L23)

## GenerationProviderJob

[EN](../../../../en/sdk/reference/typescript/generation.md#generationproviderjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationproviderjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationproviderjob)

**使う場面**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
GenerationProviderJob
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `requester: string` | — |
| `requestPath: string` | — |
| `submit: InspectedSubmit` | — |
| `history: GenerationHistory` | — |

**この型を使う操作** [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2083)

## GenerationSubmissionLedger

[EN](../../../../en/sdk/reference/typescript/generation.md#generationsubmissionledger) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationsubmissionledger)

**使う場面**　同じ生成依頼が再送された場合に受付の扱いを決めたい。

**得られるもの**　受付履歴と判定から、新規の送信と以前の送信を対応付けられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

1 持続可能なサービス名スペースにおける権限的に承認された提出のためのローカルリーダー。

~~~typescript
GenerationSubmissionLedger
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(readonly serviceNamespace: string): GenerationSubmissionLedger` | — |
| `register(requester: string, submit: InspectedSubmit, newJobId: string): Readonly<{ disposition: "rejected"; code: "SERVICE_STATE_LOST"; }> \| Readonly<{ disposition: "rejected"; code: "IDEMPOTENCY_CONFLICT"; }> \| Readonly<{ disposition: "rejected"; code: "REQUEST_ID_CONFLICT"; }> \| Readonly<...> \| Readonly<...> \| Readonly<...>` | 認証済み依頼者の生成依頼を登録し、重複受付か新しいジョブかを判定する。 承認された提出を記録する。申請者の身元は、認定ホストによって提供されます。 |
| `expire(jobId: string): void` | 指定した生成ジョブを期限切れとして扱う。 |
| `markStateLost(): void` | ジョブの保存状態を失ったことを受付台帳に記録する。 |
| `activeJobIds(): readonly string[]` | 受付台帳から現在有効なジョブのIDを列挙する。 |
| `verifyAdvancesFrom(previous: GenerationSubmissionLedger): void` | 古い台帳から現在の台帳への変化が履歴と整合するか検証する。 |
| `verifyRetainedJob(requester: string, submit: InspectedSubmit, jobId: string): void` | 保存したジョブが依頼者と提出内容に正しく結び付くか確かめる。 |
| `checkpoint(maxBytes: number): ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 |
| `static restore(serviceNamespace: string, source: Uint8Array, maxBytes: number): GenerationSubmissionLedger` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 |

**この型を使う操作** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1121) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## HarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonycandidate)

**使う場面**　曲を変える前に提案コードを確認したい。

**得られるもの**　明示された元スコアと依頼に対応するコード候補を取得する。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
HarmonyCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `requestId: string` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: readonly HarmonyGeneratedChord[]` | — |

**この型を使う操作** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[宣言](../../../../../../sdk/typescript/src/music-generation.ts#L56)

## HarmonyGeneratedChord

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygeneratedchord) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygeneratedchord) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygeneratedchord)

**使う場面**　候補のコード名と保存される位置を表示したい。

**得られるもの**　Core形式と同じID、開始位置、長さ、ルートと音程を読む。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
HarmonyGeneratedChord
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `label: string` | — |
| `root: Pitch` | — |
| `intervals: readonly number[]` | — |

[宣言](../../../../../../sdk/typescript/src/music-generation.ts#L47)

## HarmonyGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygenerationcontext)

**使う場面**　Providerが依頼された調と拍子、小節位置、終止形を確認したい。

**得られるもの**　元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
HarmonyGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `key: string` | — |
| `ppq: number` | — |
| `startTick: number` | — |
| `ticksPerBar: number` | — |
| `meter?: "3/4" \| "4/4" \| "6/8"` | 選択した4小節の拍子。旧版の候補では省略される場合がある。 |
| `mode?: HarmonyGenerationRequest["mode"]` | — |
| `ending?: HarmonyGenerationRequest["ending"]` | — |
| `seed?: number` | — |

[宣言](../../../../../../sdk/typescript/src/music-generation.ts#L25)

## HarmonyGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygenerationrequest)

**使う場面**　生成する調、開始位置、保護区間と終止形を指定したい。

**得られるもの**　長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
HarmonyGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `key: string` | C、F#、Dbのように綴りを指定する主音です。 |
| `mode?: "major" \| "minor" \| "harmonic-minor"` | 既定は長調。自然短音階は "minor"、第7音を上げる和声的短音階は "harmonic-minor" を使います。 |
| `protectedRanges?: readonly Range[]` | — |
| `ending?: "tonic" \| "dominant" \| "plagal"` | 終止形は任意です。tonic は主和音、dominant は第5度、plagal は下属和音から主和音への進行です。 |
| `seed?: number` | レシピを決定的に選ぶための任意の符号なし32ビット整数。 |

**この型を使う操作** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[宣言](../../../../../../sdk/typescript/src/music-generation.ts#L11)

## HarmonyProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonyprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonyprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonyprovider)

**使う場面**　音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい。

**得られるもの**　共通の入力から4小節の度数候補を返す関数を差し替えられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
type HarmonyProvider = (context: HarmonyGenerationContext) => HarmonyProviderResult | Promise<HarmonyProviderResult>
~~~

**この型を使う操作** [generateHarmony](generation.md#generateharmony)

[宣言](../../../../../../sdk/typescript/src/music-generation.ts#L45) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonyproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonyproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonyproviderresult)

**使う場面**　候補を作ったエンジンとコードの度数を示したい。

**得られるもの**　エンジンID・版・小節順の4つの度数を渡す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
HarmonyProviderResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `degrees: readonly number[]` | 小節順の4つのダイアトニック三和音の度数。 |

[宣言](../../../../../../sdk/typescript/src/music-generation.ts#L38)

## initializeDraftAdoption

[EN](../../../../en/sdk/reference/typescript/generation.md#initializedraftadoption) · [ES](../../../../es/sdk/reference/typescript/generation.md#initializedraftadoption) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#initializedraftadoption)

**使う場面**　生成候補の採用を、元の状態から追跡したい。

**得られるもの**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
initializeDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, project: Uint8Array, limits: OstfpLimits, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方** `await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)`

**戻り値** `Promise<EfficientCheckpointWrite>`

[宣言](../../../../../../sdk/typescript/src/native-adoption.ts#L54) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectcandidategenerationinput) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectcandidategenerationinput) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectcandidategenerationinput)

**使う場面**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

アクティブな候補者世代の文脈をチェックし、検証されたパッケージを正確にピンします。

~~~typescript
inspectCandidateGenerationInput(source: Uint8Array, limits: OstfpLimits, contextId: string, expectedArchive?: ArtifactIdentity): Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>
~~~

**呼び出し方** `await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)`

**戻り値** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L27) · [操作の契約](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies)

**使う場面**　生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。

**得られるもの**　候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

インスペクトは、候補者を包装せずに提案されたスコアのレンダー依存を保存しました。

~~~typescript
inspectDraftCandidateRenderDependencies(source: Uint8Array, limits: OstfpLimits, proposedScore: Uint8Array): Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>
~~~

**呼び出し方** `await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)`

**戻り値** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L358) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3279)

## inspectEditionGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext)

**使う場面**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

歴史のない音楽の正確なスナップショットを確認し、完全版のジェネレーションドキュメントで宣言します。

~~~typescript
inspectEditionGenerationContext(project: OstfpInspection<"6.0.0">, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**呼び出し方** `await inspectEditionGenerationContext(project, snapshotLimits)`

**戻り値** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L343) · [操作の契約](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply)

**使う場面**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

最終結果を予測せずにキャンセル認証を結びつける。

~~~typescript
inspectGenerationCancellationReply(cancelRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: ReturnType<typeof jobSnapshot>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**呼び出し方** `inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)`

**戻り値** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1800) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding)

**使う場面**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

候補者通知を関連付け、保存されたコンテキストリソースを解決します。

~~~typescript
inspectGenerationCandidateBinding(message: Uint8Array, maxMessageBytes: number, submit: Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>, expectedJobId: string, projectSource: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...
~~~

**呼び出し方** `await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)`

**戻り値** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1899) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcapabilities) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcapabilities) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcapabilities)

**使う場面**　どの生成サービスへ依頼を送れるか判断したい。

**得られるもの**　プロバイダーが宣言した機能と対応条件を読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

1つの明確な発見交換を読み、その正確な要求と回答を保持します。

~~~typescript
inspectGenerationCapabilities(request: Uint8Array, reply: Uint8Array, maxMessageBytes: number): Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>
~~~

**呼び出し方** `inspectGenerationCapabilities(request, reply, maxMessageBytes)`

**戻り値** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1302) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationclientjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationclientjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationclientjob)

**使う場面**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

現地で提供された仕事の証拠を調和し、国家移行路線の外で診断通知を保持します。

~~~typescript
inspectGenerationClientJob(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[], diagnosticMessages: readonly Uint8Array[], maxDiagnosticBytes: number): Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...
~~~

**呼び出し方** `inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)`

**戻り値** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2070) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic)

**使う場面**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

電線診断を読み、送信者が実際に提供したすべてのアイデンティティを結びつける。

~~~typescript
inspectGenerationDiagnostic(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, expectedJobId?: string, expectedReplyTo?: string): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...
~~~

**呼び出し方** `inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)`

**戻り値** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2034) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationjobhistory) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationjobhistory) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationjobhistory)

**使う場面**　ジョブでいつどの状態に移ったかを調べたい。

**得られるもの**　記録された遷移をたどり、途中の更新や終了結果を追跡できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

欠けている順序を合成せずに利用可能な歴史を確認します。

~~~typescript
inspectGenerationJobHistory(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[] = []): Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......
~~~

**呼び出し方** `inspectGenerationJobHistory(submit, snapshots, publications)`

**戻り値** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1983) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationjobstate) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationjobstate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationjobstate)

**使う場面**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

最も高いバンドの雇用状態を維持し、再生から鋼の配達を区別します。

~~~typescript
inspectGenerationJobState(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...
~~~

**呼び出し方** `inspectGenerationJobState(message, maxMessageBytes, submit, previous)`

**戻り値** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1752) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact)

**使う場面**　生成交換で参照されたプロジェクト資料を確認したい。

**得られるもの**　与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

プロジェクトアーティファクトの説明書を提出または候補出版物からチェックします。

~~~typescript
inspectGenerationProjectArtifact(descriptor: unknown, source: Uint8Array, limits: OstfpLimits): Promise<GenerationProjectArtifactInspection>
~~~

**呼び出し方** `await inspectGenerationProjectArtifact(descriptor, source, limits)`

**戻り値** `Promise<GenerationProjectArtifactInspection>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L29) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationstatusreply) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationstatusreply) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationstatusreply)

**使う場面**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

実際の要請と保存された完全なスナップショットに問い合わせ回答を結びつける。

~~~typescript
inspectGenerationStatusReply(statusRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**呼び出し方** `inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)`

**戻り値** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1832) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationsubmission) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationsubmission) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationsubmission)

**使う場面**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

受け入れ、再生、または拒否された提出を正確な提出と関連付けます。

~~~typescript
inspectGenerationSubmission(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit): Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>
~~~

**呼び出し方** `inspectGenerationSubmission(message, maxMessageBytes, submit)`

**戻り値** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1718) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding)

**使う場面**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

凍結したサインバイトと独立して取得されたリクエストプロジェクトをチェックします。

~~~typescript
inspectGenerationSubmitBinding(message: Uint8Array, maxMessageBytes: number, maxRequestBytes: number, projectSource: Uint8Array, limits: OstfpLimits, requestPath: string): Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...
~~~

**呼び出し方** `await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L65) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L118)

## materializeBassCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializebasscandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializebasscandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializebasscandidate)

**使う場面**　ベースの候補を照合して別のCoreを作りたい。

**得られるもの**　元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

候補を照合し、指定クリップにノートを追加した別のCoreを返します。

~~~typescript
materializeBassCandidate(source: Uint8Array, request: BassGenerationRequest, candidate: BassCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>
~~~

**呼び出し方** `await materializeBassCandidate(source, request, candidate, maxByteLength)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>`

[宣言](../../../../../../sdk/typescript/src/bass-generation.ts#L100) · [操作の契約](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-bass.mjs#L19)

## materializeHarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializeharmonycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializeharmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializeharmonycandidate)

**使う場面**　コード候補を元のスコアと照合し、確認用のCoreを作りたい。

**得られるもの**　対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

権限のある元Coreと候補を照合して、確認用のCoreを返します。

~~~typescript
materializeHarmonyCandidate(source: Uint8Array, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>
~~~

**呼び出し方** `await materializeHarmonyCandidate(source, request, candidate, maxByteLength)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>`

[宣言](../../../../../../sdk/typescript/src/music-generation.ts#L251) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L132)

## materializeMelodyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializemelodycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializemelodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializemelodycandidate)

**使う場面**　メロディーの候補を照合して確認用のCoreを作りたい。

**得られるもの**　元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

候補を再照合し、選択範囲のノートだけを追加した別のCoreを返します。

~~~typescript
materializeMelodyCandidate(source: Uint8Array, request: MelodyGenerationRequest, candidate: MelodyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>
~~~

**呼び出し方** `await materializeMelodyCandidate(source, request, candidate, maxByteLength)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>`

[宣言](../../../../../../sdk/typescript/src/melody-generation.ts#L273) · [操作の契約](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-melody.mjs#L35)

## materializePhraseCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializephrasecandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializephrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializephrasecandidate)

**使う場面**　確認した3パートを一度にスコアへ反映したい。

**得られるもの**　すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

3つの候補を元のCoreと照合して、一つにまとめたCoreを返します。

~~~typescript
materializePhraseCandidate(source: Uint8Array, request: PhraseGenerationRequest, candidate: PhraseCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>
~~~

**呼び出し方** `await materializePhraseCandidate(source, request, candidate, maxByteLength)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/phrase-generation.ts#L79) · [操作の契約](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L167)

## materializeRhythmCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializerhythmcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializerhythmcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializerhythmcandidate)

**使う場面**　ビート候補を照合し指定クリップに反映したい。

**得られるもの**　元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

リズム候補を照合し、選択したクリップを編集した別のCoreを返します。

~~~typescript
materializeRhythmCandidate(source: Uint8Array, request: RhythmGenerationRequest, candidate: RhythmCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>
~~~

**呼び出し方** `await materializeRhythmCandidate(source, request, candidate, maxByteLength)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>`

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L157) · [操作の契約](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-rhythm.mjs#L23)

## MelodyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#melodycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodycandidate)

**使う場面**　適用する前にメロディーの位置と音高を確認したい。

**得られるもの**　クリップ内TickとMIDI音高のノート候補を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
MelodyCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `requestId: string` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: readonly MelodyGeneratedNote[]` | — |

**この型を使う操作** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[宣言](../../../../../../sdk/typescript/src/melody-generation.ts#L56)

## MelodyGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygeneratednote)

**使う場面**　適用する前にメロディーの位置と音高を確認したい。

**得られるもの**　クリップ内TickとMIDI音高のノート候補を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
MelodyGeneratedNote
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `start: number` | クリップ内のTickです。 |
| `duration: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

[宣言](../../../../../../sdk/typescript/src/melody-generation.ts#L47)

## MelodyGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygenerationcontext)

**使う場面**　Providerに元バイトと使える音高を示したい。

**得られるもの**　位置と許可された3音、PPQ、元Coreの識別が渡る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
MelodyGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `chordPitches: readonly number[]` | — |
| `beatsPerBar?: 2 \| 3` | 6/8では付点四分音符が2拍、3/4では四分音符が3拍。省略時は四分音符が4拍。 |
| `meter?: "6/8"` | 固定の複合拍子の場合に入る。 |
| `beatTicks?: number` | 6/8では付点四分音符の長さをSource Tickで表す。それ以外はppqを使う。 |

[宣言](../../../../../../sdk/typescript/src/melody-generation.ts#L22)

## MelodyGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygenerationrequest)

**使う場面**　メロディーを入れるクリップ、位置、音域を指定したい。

**得られるもの**　トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
MelodyGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `rootPitch: number` | — |
| `velocity?: number` | — |
| `protectedRanges?: readonly Readonly<{ startTick: number; endTick: number }>[]` | — |

**この型を使う操作** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[宣言](../../../../../../sdk/typescript/src/melody-generation.ts#L10)

## MelodyProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#melodyprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodyprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodyprovider)

**使う場面**　独自の生成器で小節内の4音を選びたい。

**得られるもの**　許可された音高のインデックス4件と生成器の識別を返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
type MelodyProvider = (context: MelodyGenerationContext) => MelodyProviderResult | Promise<MelodyProviderResult>
~~~

**この型を使う操作** [generateMelody](generation.md#generatemelody)

[宣言](../../../../../../sdk/typescript/src/melody-generation.ts#L45)

## MelodyProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#melodyproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodyproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodyproviderresult)

**使う場面**　独自の生成器で小節内の4音を選びたい。

**得られるもの**　許可された音高のインデックス4件と生成器の識別を返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
MelodyProviderResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | 各拍に対する chordPitches のインデックスです。 |

[宣言](../../../../../../sdk/typescript/src/melody-generation.ts#L38)

## PhraseCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#phrasecandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#phrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phrasecandidate)

**使う場面**　反映する前に3つの提案を比べたい。

**得られるもの**　元のCoreの識別と、パートごとの候補を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
PhraseCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `requestId: string` | — |
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**この型を使う操作** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[宣言](../../../../../../sdk/typescript/src/phrase-generation.ts#L23)

## PhraseGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#phrasegenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#phrasegenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phrasegenerationrequest)

**使う場面**　同じ小節の3パートの生成対象を設定したい。

**得られるもの**　異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
PhraseGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**この型を使う操作** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[宣言](../../../../../../sdk/typescript/src/phrase-generation.ts#L10)

## PhraseProviders

[EN](../../../../en/sdk/reference/typescript/generation.md#phraseproviders) · [ES](../../../../es/sdk/reference/typescript/generation.md#phraseproviders) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phraseproviders)

**使う場面**　1パートだけ生成器を差し替えたい。

**得られるもの**　必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
PhraseProviders
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `melody?: MelodyProvider` | — |
| `bass?: BassProvider` | — |
| `rhythm?: RhythmProvider` | — |

**この型を使う操作** [generatePhrase](generation.md#generatephrase)

[宣言](../../../../../../sdk/typescript/src/phrase-generation.ts#L17)

## projectOstfpMusicalSnapshot

[EN](../../../../en/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot) · [ES](../../../../es/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot)

**使う場面**　AIへ現在の制作状態から楽曲部分を渡したい。

**得られるもの**　譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

5.4 OSTFP を、独立した歴史のないスコアとその音楽依存性に設計する。

~~~typescript
projectOstfpMusicalSnapshot(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>
~~~

**呼び出し方** `await projectOstfpMusicalSnapshot(source, limits)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[宣言](../../../../../../sdk/typescript/src/musical-snapshot.ts#L28) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

[EN](../../../../en/sdk/reference/typescript/generation.md#readdraftadoption) · [ES](../../../../es/sdk/reference/typescript/generation.md#readdraftadoption) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#readdraftadoption)

**使う場面**　生成候補の採用を、元の状態から追跡したい。

**得られるもの**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~typescript
readDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number): Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>
~~~

**呼び出し方** `await readDraftAdoption(storage, namespace, maxBytes)`

**戻り値** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[宣言](../../../../../../sdk/typescript/src/native-adoption.ts#L32) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/draft-adoption.mjs#L59)

## readGenerationProviderSubmission

[EN](../../../../en/sdk/reference/typescript/generation.md#readgenerationprovidersubmission) · [ES](../../../../es/sdk/reference/typescript/generation.md#readgenerationprovidersubmission) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#readgenerationprovidersubmission)

**使う場面**　提供元が受理した後に失われた生成依頼の応答を確認したい。

**得られるもの**　認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

認証済みの依頼者について、書き込みや新規ジョブの作成をせずに保存済みのSubmissionを復元します。

~~~typescript
readGenerationProviderSubmission(storage: EfficientCheckpointStorage, storageKey: string, serviceNamespace: string, requester: string, originalSubmit: Uint8Array, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits, authorize?: () => boolean | Promise<boolean>): Promise<ByteSequence | undefined>
~~~

**呼び出し方** `await readGenerationProviderSubmission(storage, storageKey, serviceNamespace, requester, originalSubmit, responseMessageId, maxBytes, maxMessageBytes, limits, authorize)`

**戻り値** `Promise<ByteSequence | undefined>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2393) · [操作の契約](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L66)

## respondGenerationProviderJob

[EN](../../../../en/sdk/reference/typescript/generation.md#respondgenerationproviderjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#respondgenerationproviderjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#respondgenerationproviderjob)

**使う場面**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

認証されたホストのリクエスト範囲を使用して仕事制御リクエストに回答します。

~~~typescript
respondGenerationProviderJob(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, message: Uint8Array, responseMessageId: string, allowCancel: boolean, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>
~~~

**呼び出し方** `await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2295) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L75)

## restoreGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint) · [ES](../../../../es/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint)

**使う場面**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

オリジナルのメッセージやアーカイブを共同プロバイダーチェックポイントで復元してリクエストします。

~~~typescript
restoreGenerationProviderCheckpoint(serviceNamespace: string, source: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...
~~~

**呼び出し方** `await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)`

**戻り値** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2104) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L108)

## RhythmCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmcandidate)

**使う場面**　適用前にドラムの位置と音色を確認したい。

**得られるもの**　生成候補の開始・長さ・Sound Slot IDを確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
RhythmCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `requestId: string` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: readonly RhythmGeneratedNote[]` | — |

**この型を使う操作** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L52)

## RhythmGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgeneratednote)

**使う場面**　適用前にドラムの位置と音色を確認したい。

**得られるもの**　生成候補の開始・長さ・Sound Slot IDを確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
RhythmGeneratedNote
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `soundSlotId: string` | — |
| `velocity?: number` | — |

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L44)

## RhythmGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgenerationcontext)

**使う場面**　外部Providerにリズムの範囲と音色を伝えたい。

**得られるもの**　元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
RhythmGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `kitId: string` | — |
| `slotIds: readonly [string, string, string]` | 順にキック、スネア、クローズド・ハイハットです。 |
| `beatsPerBar?: 3` | 3/4で指定されます。拍子に関する両方の項目が省略されると4/4です。 |
| `meter?: "6/8"` | 6/8の小節では八分音符6つを3つずつの2組に分けます。 |

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L14)

## RhythmGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgenerationrequest)

**使う場面**　ドラムのクリップ、小節、キットと音色を指定したい。

**得られるもの**　トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
RhythmGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `kitId: string` | — |
| `kickSlotId: string` | — |
| `snareSlotId: string` | — |
| `hatSlotId: string` | — |

**この型を使う操作** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L7)

## RhythmHit

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmhit) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmhit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmhit)

**使う場面**　別の生成器でキットの発音位置を選びたい。

**得られるもの**　各発音の八分音符位置とスロットのインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

八分音符位置と、指定された3つの役割からスロット番号を選びます。

~~~typescript
RhythmHit
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `step: number` | 対象小節内の八分音符位置です。最初の位置は0です。 |
| `slotIndex: number` | — |

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L30)

## RhythmProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmprovider)

**使う場面**　別の生成器でキットの発音位置を選びたい。

**得られるもの**　各発音の八分音符位置とスロットのインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
type RhythmProvider = (context: RhythmGenerationContext) => RhythmProviderResult | Promise<RhythmProviderResult>
~~~

**この型を使う操作** [generateRhythm](generation.md#generaterhythm)

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L42)

## RhythmProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmproviderresult)

**使う場面**　別の生成器でキットの発音位置を選びたい。

**得られるもの**　各発音の八分音符位置とスロットのインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
RhythmProviderResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `hits: readonly RhythmHit[]` | — |

[宣言](../../../../../../sdk/typescript/src/rhythm-generation.ts#L36)

## saveGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint) · [ES](../../../../es/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint)

**使う場面**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

修正されたストレージを通じて1つの完全なプロバイダーチェックポイントを有効にし、原子的に公開します。

~~~typescript
saveGenerationProviderCheckpoint(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, ledger: GenerationSubmissionLedger, jobs: readonly GenerationProviderJob[], maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>
~~~

**呼び出し方** `await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L2146) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L111)

## validateBaselineActiveGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext)

**使う場面**　プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。

**得られるもの**　有効なContextの照合結果と、問題が見つかった箇所を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

選択したアクティブなコンテキストを、交換の要請を必要とせずに確認します。

~~~typescript
validateBaselineActiveGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**呼び出し方** `await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)`

**戻り値** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L335) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2784)

## validateGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#validategenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#validategenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#validategenerationcandidate)

**使う場面**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

検査を受けた候補者の地元の診断を報告し、その元の証拠を保管する。

~~~typescript
validateGenerationCandidate(binding: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): readonly GenerationCandidateDiagnostic[]
~~~

**呼び出し方** `validateGenerationCandidate(binding)`

**戻り値** `readonly GenerationCandidateDiagnostic[]`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L1859) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement)

**使う場面**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

独立して供給された代替レンダーバンドをチェックし、ノートのみ候補者を受け入れることなく。

~~~typescript
verifyDraftCandidateRenderReplacement(source: Uint8Array, sourceLimits: OstfpLimits, candidate: Uint8Array, candidateLimits: OstfpLimits, proposedScore: Uint8Array, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>
~~~

**呼び出し方** `await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)`

**戻り値** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L386) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3304)

## verifyDraftGenerationNoteScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope)

**使う場面**　部分アレンジが許可した範囲だけを変更したか採用前に確認したい。

**得られるもの**　ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

結果を正確なアーティファクトに結びつける後、スコアのみの違いをチェックします。

~~~typescript
verifyDraftGenerationNoteScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>
~~~

**呼び出し方** `await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L188) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4928)

## verifyDraftGenerationOutcome

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome)

**使う場面**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

応募者を申請または採用せずに受領結果を確認する。

~~~typescript
verifyDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...
~~~

**呼び出し方** `await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L148) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4913)

## verifyDraftGenerationPackageScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope)

**使う場面**　部分アレンジが許可した範囲だけを変更したか採用前に確認したい。

**得られるもの**　ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

関連パッケージデルタを確認し、正確な依存性消化更新プログラムを含む。

~~~typescript
verifyDraftGenerationPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....
~~~

**呼び出し方** `await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L236) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4514)

## verifyDraftGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationrequest)

**使う場面**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

供給されたコンテキストとZIPで外部生成リクエストを確認します。

~~~typescript
verifyDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, request: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>
~~~

**呼び出し方** `await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L90) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope)

**使う場面**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

単一の代替レンダーパッケージデルタと正確な結合生産結果を確認します。

~~~typescript
verifyDraftRenderReplacementPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...
~~~

**呼び出し方** `await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**戻り値** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[宣言](../../../../../../sdk/typescript/src/native-generation.ts#L424) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3329)

## verifyGenerationRequestMember

[EN](../../../../en/sdk/reference/typescript/generation.md#verifygenerationrequestmember) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifygenerationrequestmember) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifygenerationrequestmember)

**使う場面**　別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい。

**得られるもの**　明示したメンバーパスでRequestのバイトを照合できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

正確なリクエストバイトを呼び出しによって選択されたパッケージメンバーパスでコロボラする。

~~~typescript
verifyGenerationRequestMember(artifact: GenerationProjectArtifactInspection, path: string, requestSha256: unknown, requestByteLength: unknown): Promise<ByteSequence>
~~~

**呼び出し方** `await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/generation_exchange.ts#L53) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
