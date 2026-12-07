<a id="python--track-generation-inputs-candidates-and-adoption"></a>
# Python · 生成の入力・候補・採用を追う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](generation.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/generation.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/generation.md)



生成の入力・候補・採用を追う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](#adopt_draft_dsp_fallback_replacement) | DSPの代替レンダーを用いる生成候補を採用したい。 | 代替素材とその結び付きを確認して、対応する採用処理を進められる。 |
| [adopt_draft_generation_candidate](#adopt_draft_generation_candidate) | 確認した生成候補をプロジェクトに採用したい。 | 採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。 |
| [adopt_draft_render_replacement_candidate](#adopt_draft_render_replacement_candidate) | 古いレンダーを検査済み候補に差し替えたい。 | 対応するレンダー交換の採用状態を得られる。 |
| [AiConnectionManager](#aiconnectionmanager) | DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい | 接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。 |
| [attach_baseline_generation_context](#attach_baseline_generation_context) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [author_baseline_generation_context](#author_baseline_generation_context) | 5.4の生成サービスに、今回の入力曲を明示したい。 | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [author_draft_generation_candidate](#author_draft_generation_candidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [author_draft_generation_outcome](#author_draft_generation_outcome) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [author_draft_generation_request](#author_draft_generation_request) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [BaselineActiveGenerationContextDiagnostic](#baselineactivegenerationcontextdiagnostic) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineActiveGenerationContextValidation](#baselineactivegenerationcontextvalidation) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineGenerationContext](#baselinegenerationcontext) | 5.4の生成サービスに、今回の入力曲を明示したい。 | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [BaselineGenerationContextAttachment](#baselinegenerationcontextattachment) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい。 | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [BassCandidate](#basscandidate) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassCoreOutput](#basscoreoutput) | ベースを反映したCoreと原本を検査したい | 原本、変更後のCore、検査結果、照合済み候補を得る。 |
| [BassGeneratedNote](#bassgeneratednote) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGenerationContext](#bassgenerationcontext) | 外部Providerに選べるベース音を渡したい | 元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。 |
| [BassGenerationRequest](#bassgenerationrequest) | ベースを入れる位置とルート音を指定したい | 既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。 |
| [BassProvider](#bassprovider) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [BassProviderResult](#bassproviderresult) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [CandidateGenerationInput](#candidategenerationinput) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [CandidateRenderDependency](#candidaterenderdependency) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [commit_generation_provider_candidate](#commit_generation_provider_candidate) | サービスから返す生成候補をジョブに記録したい。 | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [commit_generation_provider_job_state](#commit_generation_provider_job_state) | 生成サービスで進捗や終了状態を確定したい。 | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [commit_generation_provider_submit](#commit_generation_provider_submit) | 生成サービス側で受け付けた依頼を記録したい。 | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [compare_candidate_frame_duration_limit](#compare_candidate_frame_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compare_candidate_source_duration_limit](#compare_candidate_source_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compare_draft_visit_duration_limit](#compare_draft_visit_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい。 | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [correlate_generation_candidate](#correlate_generation_candidate) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [correlate_generation_offer](#correlate_generation_offer) | あるサービスの提示条件が依頼内容と対応するか確かめたい。 | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [create_generation_exchange_ai_adapter](#create_generation_exchange_ai_adapter) | 共通AI接続から承認済みのGeneration Exchange依頼を送りたい | 固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。 |
| [DraftAdoptionCheckpoint](#draftadoptioncheckpoint) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [DraftCandidateRenderDependencies](#draftcandidaterenderdependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [DraftCandidateRenderReplacementVerification](#draftcandidaterenderreplacementverification) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | 差し替えた候補のレポートを再発行できない原因を調べたい。 | 再発行を妨げたエラーを呼び出し側で区別して扱える。 |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationCandidate](#draftgenerationcandidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationOutcomeVerification](#draftgenerationoutcomeverification) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [DraftGenerationRequestVerification](#draftgenerationrequestverification) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [generate_bass](#generate_bass) | 選んだクリップに1小節のベースを提案したい | 指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。 |
| [generate_harmony](#generate_harmony) | 空いている4小節にオフラインでコード進行を提案したい | 明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。 |
| [generate_melody](#generate_melody) | 既存の空のクリップに1小節分のメロディーを提案したい | 指定したコードと音域から四分音符4つの候補を受け取る。 |
| [generate_phrase](#generate_phrase) | 1小節に3パートをまとめて提案したい | 同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。 |
| [generate_rhythm](#generate_rhythm) | 選んだドラムキットで1小節のビートを作りたい | キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。 |
| [GenerationCancellationReply](#generationcancellationreply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [GenerationCandidateBinding](#generationcandidatebinding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [GenerationCandidateCorrelation](#generationcandidatecorrelation) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationCapabilities](#generationcapabilities) | どの生成サービスへ依頼を送れるか判断したい。 | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [GenerationClientJob](#generationclientjob) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationDiagnosticNotice](#generationdiagnosticnotice) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationJobHistory](#generationjobhistory) | ジョブでいつどの状態に移ったかを調べたい。 | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [GenerationJobProgress](#generationjobprogress) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationJobSnapshot](#generationjobsnapshot) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationJobUpdate](#generationjobupdate) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationOfferCorrelation](#generationoffercorrelation) | あるサービスの提示条件が依頼内容と対応するか確かめたい。 | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | 生成交換で参照されたプロジェクト資料を確認したい。 | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [GenerationProviderCandidateResult](#generationprovidercandidateresult) | サービスから返す生成候補をジョブに記録したい。 | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [GenerationProviderCheckpoint](#generationprovidercheckpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [GenerationProviderJob](#generationproviderjob) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationProviderJobStateResult](#generationproviderjobstateresult) | 生成サービスで進捗や終了状態を確定したい。 | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [GenerationProviderSubmitResult](#generationprovidersubmitresult) | 生成サービス側で受け付けた依頼を記録したい。 | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [GenerationStatusReply](#generationstatusreply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [GenerationSubmission](#generationsubmission) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [GenerationSubmissionDecision](#generationsubmissiondecision) | 同じ生成依頼が再送された場合に受付の扱いを決めたい。 | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [GenerationSubmissionLedger](#generationsubmissionledger) | 同じ生成依頼が再送された場合に受付の扱いを決めたい。 | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [GenerationSubmitBinding](#generationsubmitbinding) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [HarmonyCandidate](#harmonycandidate) | 曲を変える前に提案コードを確認したい | 明示された元スコアと依頼に対応するコード候補を取得する。 |
| [HarmonyCoreOutput](#harmonycoreoutput) | 変更前と変更後のスコアを確認したい | 元のバイト、和声追加後のバイト、読込結果と候補を取得する。 |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | 候補のコード名と保存される位置を表示したい | Core形式と同じID、開始位置、長さ、ルートと音程を読む。 |
| [HarmonyGenerationContext](#harmonygenerationcontext) | Providerが依頼された調と拍子、小節位置、終止形を確認したい。 | 元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。 |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | 生成する調、開始位置、保護区間と終止形を指定したい | 長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。 |
| [HarmonyProvider](#harmonyprovider) | 音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい | 共通の入力から4小節の度数候補を返す関数を差し替えられる。 |
| [HarmonyProviderResult](#harmonyproviderresult) | 候補を作ったエンジンとコードの度数を示したい | エンジンID・版・小節順の4つの度数を渡す。 |
| [initialize_draft_adoption](#initialize_draft_adoption) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [inspect_candidate_generation_input](#inspect_candidate_generation_input) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspect_draft_candidate_render_dependencies](#inspect_draft_candidate_render_dependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。 | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [inspect_edition_generation_context](#inspect_edition_generation_context) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。 | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspect_generation_cancellation_reply](#inspect_generation_cancellation_reply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspect_generation_candidate_binding](#inspect_generation_candidate_binding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい。 | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [inspect_generation_capabilities](#inspect_generation_capabilities) | どの生成サービスへ依頼を送れるか判断したい。 | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [inspect_generation_client_job](#inspect_generation_client_job) | クライアントまたは生成サービスでジョブを追跡したい。 | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [inspect_generation_diagnostic](#inspect_generation_diagnostic) | 生成の失敗や候補の問題を画面に表示したい。 | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [inspect_generation_job_history](#inspect_generation_job_history) | ジョブでいつどの状態に移ったかを調べたい。 | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [inspect_generation_job_state](#inspect_generation_job_state) | 長い生成処理の進み具合を利用者に表示したい。 | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [inspect_generation_project_artifact](#inspect_generation_project_artifact) | 生成交換で参照されたプロジェクト資料を確認したい。 | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [inspect_generation_status_reply](#inspect_generation_status_reply) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspect_generation_submission](#inspect_generation_submission) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [inspect_generation_submit_binding](#inspect_generation_submit_binding) | 送信済みの生成依頼が何を参照しているか確認したい。 | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [materialize_bass_candidate](#materialize_bass_candidate) | ベースの候補を照合して別のCoreを作りたい | 元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。 |
| [materialize_harmony_candidate](#materialize_harmony_candidate) | コード候補を元のスコアと照合し、確認用のCoreを作りたい | 対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。 |
| [materialize_melody_candidate](#materialize_melody_candidate) | メロディーの候補を照合して確認用のCoreを作りたい | 元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。 |
| [materialize_phrase_candidate](#materialize_phrase_candidate) | 確認した3パートを一度にスコアへ反映したい | すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。 |
| [materialize_rhythm_candidate](#materialize_rhythm_candidate) | ビート候補を照合し指定クリップに反映したい | 元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。 |
| [MelodyCandidate](#melodycandidate) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyCoreOutput](#melodycoreoutput) | メロディー適用結果と元Coreを両方参照したい | 入力、変更後のCore、読込結果と検証済み候補を得る。 |
| [MelodyGeneratedNote](#melodygeneratednote) | 適用する前にメロディーの位置と音高を確認したい | クリップ内TickとMIDI音高のノート候補を確認できる。 |
| [MelodyGenerationContext](#melodygenerationcontext) | Providerに元バイトと使える音高を示したい | 位置と許可された3音、PPQ、元Coreの識別が渡る。 |
| [MelodyGenerationRequest](#melodygenerationrequest) | メロディーを入れるクリップ、位置、音域を指定したい | トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。 |
| [MelodyProvider](#melodyprovider) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [MelodyProviderResult](#melodyproviderresult) | 独自の生成器で小節内の4音を選びたい | 許可された音高のインデックス4件と生成器の識別を返す。 |
| [MusicalSnapshotProjection](#musicalsnapshotprojection) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [PhraseCandidate](#phrasecandidate) | 反映する前に3つの提案を比べたい | 元のCoreの識別と、パートごとの候補を確認できる。 |
| [PhraseCoreOutput](#phrasecoreoutput) | 一括反映したCoreと元のデータを確認したい | 保存用のCore、原本、検査結果と照合済みのPhraseを得る。 |
| [PhraseGenerationRequest](#phrasegenerationrequest) | 同じ小節の3パートの生成対象を設定したい | 異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。 |
| [PhraseProviders](#phraseproviders) | 1パートだけ生成器を差し替えたい | 必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。 |
| [project_ostfp_musical_snapshot](#project_ostfp_musical_snapshot) | AIへ現在の制作状態から楽曲部分を渡したい。 | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [read_draft_adoption](#read_draft_adoption) | 生成候補の採用を、元の状態から追跡したい。 | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [read_generation_provider_submission](#read_generation_provider_submission) | 提供元が受理した後に失われた生成依頼の応答を確認したい | 認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。 |
| [respond_generation_provider_job](#respond_generation_provider_job) | 生成ジョブの状態照会や中止要求に対応したい。 | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [restore_generation_provider_checkpoint](#restore_generation_provider_checkpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [RhythmCandidate](#rhythmcandidate) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmCoreOutput](#rhythmcoreoutput) | ドラムの変更前後と照合結果を確認したい | 原本、変更したCore、検査結果、照合済み候補を得る。 |
| [RhythmGeneratedNote](#rhythmgeneratednote) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGenerationContext](#rhythmgenerationcontext) | 外部Providerにリズムの範囲と音色を伝えたい | 元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。 |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | ドラムのクリップ、小節、キットと音色を指定したい | トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。 |
| [RhythmHit](#rhythmhit) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProvider](#rhythmprovider) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProviderResult](#rhythmproviderresult) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [save_generation_provider_checkpoint](#save_generation_provider_checkpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい。 | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [validate_baseline_active_generation_context](#validate_baseline_active_generation_context) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。 | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [validate_generation_candidate](#validate_generation_candidate) | AIが出した編曲案を、比較や採用のための候補として渡したい。 | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [verify_draft_candidate_render_replacement](#verify_draft_candidate_render_replacement) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_draft_generation_note_scope](#verify_draft_generation_note_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verify_draft_generation_outcome](#verify_draft_generation_outcome) | 生成依頼の結果としてどの候補が返ったか記録したい。 | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [verify_draft_generation_package_scope](#verify_draft_generation_package_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい。 | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verify_draft_generation_request](#verify_draft_generation_request) | ある曲への生成依頼を作り、受信側で元の曲を照合したい。 | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [verify_draft_render_replacement_package_scope](#verify_draft_render_replacement_package_scope) | 提案されたレンダー差し替えの影響を採用前に点検したい。 | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_generation_request_member](#verify_generation_request_member) | 別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい。 | 明示したメンバーパスでRequestのバイトを照合できる。 |

## adopt_draft_dsp_fallback_replacement

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement)

**使う場面**　DSPの代替レンダーを用いる生成候補を採用したい。

**得られるもの**　代替素材とその結び付きを確認して、対応する採用処理を進められる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

原子力的に認証されたポータブルDSPの落下回転置き換えを採用し、その受信を記録します。

~~~python
adopt_draft_dsp_fallback_replacement(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> dict[str, object]
~~~

**呼び出し方** `adopt_draft_dsp_fallback_replacement(storage, namespace, max_bytes, adoption_id, source, expected, candidate, limits, alternative_id)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) · [操作の契約](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adopt_draft_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_generation_candidate)

**使う場面**　確認した生成候補をプロジェクトに採用したい。

**得られるもの**　採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
adopt_draft_generation_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方** `adopt_draft_generation_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/draft_adoption_replay.py#L25)

## adopt_draft_render_replacement_candidate

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate)

**使う場面**　古いレンダーを検査済み候補に差し替えたい。

**得られるもの**　対応するレンダー交換の採用状態を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

確認された単一レンダー代替品を含むパッケージの明確な採用。

~~~python
adopt_draft_render_replacement_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**呼び出し方** `adopt_draft_render_replacement_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1390)

## AiConnectionManager

[EN](../../../../en/sdk/reference/python/generation.md#aiconnectionmanager) · [ES](../../../../es/sdk/reference/python/generation.md#aiconnectionmanager) · [ZH](../../../../zh/sdk/reference/python/generation.md#aiconnectionmanager)

**使う場面**　DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい。

**得られるもの**　接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [DAW拡張機能](../../../../../OVERVIEW.ja.md#daw-extensions)

一つのイベントループ内で、認可済みのAI接続を管理します。

~~~python
AiConnectionManager
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self) -> None` | — |
| `connect(self, grant: _Grant, transport: _Transport) -> str` | 認可済みの提供元と利用範囲を登録し、呼び出し元専用の接続IDを取得する。 認可済みの許可と、対応する提供元に結び付いたアダプターを登録します。 |
| `disconnect(self, client_id: str, connection_id: str) -> None` | 接続を直ちに失効させます。提供元のジョブは続く場合があります。 |
| `submit(self, client_id: str, connection_id: str, request: _Request, record_attempt: Callable[[_Attempt], Awaitable[bool]] \| None=None) -> _Job` | 承認済みのデータだけを送り、応答したジョブの状態を確認する。 アプリが送信を承認した不変のバイト列を送ります。 |
| `resume(self, client_id: str, connection_id: str, request: _Request, retained: _Attempt) -> _Job` | 新たに認可した接続で、Submitを再送せずに記録済みの依頼を復元します。 |
| `status(self, client_id: str, connection_id: str, request_id: str) -> _Job` | 同じ依頼と提供元の仕事を照会し、新たな生成を開始せずに状態を確認する。 提供元への同じ認可済み経路で、記録済みの依頼を照会します。 |
| `cancel(self, client_id: str, connection_id: str, request_id: str) -> _Job` | 提供元に取り消しを依頼し、結果が確認できたかを判別する。 取消を要求します。提供元が cancelled を返した時点で取消が確定します。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_ai_connection.py#L80) · [操作の契約](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attach_baseline_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#attach_baseline_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#attach_baseline_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#attach_baseline_generation_context)

**使う場面**　作成した5.4生成Contextをプロジェクトと一緒に渡したい。

**得られるもの**　指定Contextを含むパッケージを得て、他のアプリで読み直せる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

新しく作成されたコンテキストと独立したZIPのスナップショットを 5.4 親に結びつける。

~~~python
attach_baseline_generation_context(parent_source: bytes | bytearray, parent_limits: OstfpLimits, snapshot_source: bytes | bytearray, snapshot_limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int, document_path: str, snapshot_path: str, asset_id: str) -> BaselineGenerationContextAttachment
~~~

**呼び出し方** `attach_baseline_generation_context(parent_source, parent_limits, snapshot_source, snapshot_limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes, document_path=document_path, snapshot_path=snapshot_path, asset_id=asset_id)`

**戻り値** `BaselineGenerationContextAttachment`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_baseline_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#author_baseline_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#author_baseline_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_baseline_generation_context)

**使う場面**　5.4の生成サービスに、今回の入力曲を明示したい。

**得られるもの**　指定した楽曲スナップショットに結び付くContext文書を作成できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

新鮮なスタンダード・ジェネラティブ・ミュージック・コンテキストを、閉鎖された 5.4 音楽のスナップショットのために作成します。

~~~python
author_baseline_generation_context(source: bytes | bytearray, limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int) -> BaselineGenerationContext
~~~

**呼び出し方** `author_baseline_generation_context(source, limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes)`

**戻り値** `BaselineGenerationContext`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_candidate)

**使う場面**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

提案されたスコアをパッケージし、候補者を返す前にそのノート範囲を確認します。

~~~python
author_draft_generation_candidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, proposed_score: bytes | bytearray, *, context_id: str, outcome_id: str, max_document_bytes: int, evidence_ids: dict[str, str] | None=None, archive_expression_reports: tuple[str, ...]=()) -> DraftGenerationCandidate
~~~

**呼び出し方** `author_draft_generation_candidate(base, limits, request, proposed_score, context_id=context_id, outcome_id=outcome_id, max_document_bytes=max_document_bytes, evidence_ids=evidence_ids, archive_expression_reports=archive_expression_reports)`

**戻り値** `DraftGenerationCandidate`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1260)

## author_draft_generation_outcome

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_outcome) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_outcome) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_outcome)

**使う場面**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

確認されたリクエストを別の生産プロジェクトと文脈に結びつける。

~~~python
author_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, max_document_bytes: int, identifier: str) -> dict[str, object]
~~~

**呼び出し方** `author_draft_generation_outcome(base, output, limits, request, max_document_bytes, identifier)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1490)

## author_draft_generation_request

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_request) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_request) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_request)

**使う場面**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

単一の Track と Score Tick の間隔を正確なコンテキストバイトに結びつける。

~~~python
author_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> dict[str, object]
~~~

**呼び出し方** `author_draft_generation_request(source, limits, context, max_document_bytes, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1312)

## BaselineActiveGenerationContextDiagnostic

[EN](../../../../en/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic)

**使う場面**　プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。

**得られるもの**　有効なContextの照合結果と、問題が見つかった箇所を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
BaselineActiveGenerationContextDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476)

## BaselineActiveGenerationContextValidation

[EN](../../../../en/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [ES](../../../../es/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation)

**使う場面**　プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。

**得られるもの**　有効なContextの照合結果と、問題が見つかった箇所を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
BaselineActiveGenerationContextValidation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `status: str` | — |
| `diagnostics: tuple[BaselineActiveGenerationContextDiagnostic, ...]` | — |
| `document_path: str \| None` | — |
| `context_id: str \| None` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `scope: str` | — |

**この型を使う操作** [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) · [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484)

## BaselineGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#baselinegenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#baselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselinegenerationcontext)

**使う場面**　5.4の生成サービスに、今回の入力曲を明示したい。

**得られるもの**　指定した楽曲スナップショットに結び付くContext文書を作成できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
BaselineGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot: ByteSequence` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**この型を使う操作** [author_baseline_generation_context](generation.md#author_baseline_generation_context)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384)

## BaselineGenerationContextAttachment

[EN](../../../../en/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [ES](../../../../es/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselinegenerationcontextattachment)

**使う場面**　作成した5.4生成Contextをプロジェクトと一緒に渡したい。

**得られるもの**　指定Contextを含むパッケージを得て、他のアプリで読み直せる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
BaselineGenerationContextAttachment
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**この型を使う操作** [attach_baseline_generation_context](generation.md#attach_baseline_generation_context)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420)

## BassCandidate

[EN](../../../../en/sdk/reference/python/generation.md#basscandidate) · [ES](../../../../es/sdk/reference/python/generation.md#basscandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#basscandidate)

**使う場面**　曲に入れる前にベースの位置と音高を確認したい。

**得られるもの**　クリップ内Tickの位置・長さとMIDI音高を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
BassCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `request_id: str` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: tuple[BassGeneratedNote, ...]` | — |

**この型を使う操作** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L56)

## BassCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#basscoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#basscoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#basscoreoutput)

**使う場面**　ベースを反映したCoreと原本を検査したい。

**得られるもの**　原本、変更後のCore、検査結果、照合済み候補を得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
BassCoreOutput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: BassCandidate` | — |

**この型を使う操作** [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L64)

## BassGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#bassgeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#bassgeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgeneratednote)

**使う場面**　曲に入れる前にベースの位置と音高を確認したい。

**得られるもの**　クリップ内Tickの位置・長さとMIDI音高を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

開始位置と長さをクリップ内のTickで表すノートです。

~~~python
BassGeneratedNote
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L51)

## BassGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#bassgenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#bassgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgenerationcontext)

**使う場面**　外部Providerに選べるベース音を渡したい。

**得られるもの**　元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
BassGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `bass_pitches: tuple[int, int]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |
| `beat_ticks: int \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L27)

## BassGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#bassgenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#bassgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgenerationrequest)

**使う場面**　ベースを入れる位置とルート音を指定したい。

**得られるもの**　既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
BassGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**この型を使う操作** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L16)

## BassProvider

[EN](../../../../en/sdk/reference/python/generation.md#bassprovider) · [ES](../../../../es/sdk/reference/python/generation.md#bassprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassprovider)

**使う場面**　3つのベース音を外部の生成器で選びたい。

**得られるもの**　生成器を識別し、各枠のルートか第5音を表すインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
BassProvider = Callable[[BassGenerationContext], BassProviderResult]
~~~

**この型を使う操作** [generate_bass](generation.md#generate_bass)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L47)

## BassProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#bassproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#bassproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassproviderresult)

**使う場面**　3つのベース音を外部の生成器で選びたい。

**得られるもの**　生成器を識別し、各枠のルートか第5音を表すインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
BassProviderResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L41)

## CandidateGenerationInput

[EN](../../../../en/sdk/reference/python/generation.md#candidategenerationinput) · [ES](../../../../es/sdk/reference/python/generation.md#candidategenerationinput) · [ZH](../../../../zh/sdk/reference/python/generation.md#candidategenerationinput)

**使う場面**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
CandidateGenerationInput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `project: OstfpInspection` | — |
| `context_id: str` | — |
| `context_path: str` | — |
| `context: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `context_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**この型を使う操作** [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L32)

## CandidateRenderDependency

[EN](../../../../en/sdk/reference/python/generation.md#candidaterenderdependency) · [ES](../../../../es/sdk/reference/python/generation.md#candidaterenderdependency) · [ZH](../../../../zh/sdk/reference/python/generation.md#candidaterenderdependency)

**使う場面**　生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。

**得られるもの**　候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
CandidateRenderDependency
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `previous_score_sha256: str` | — |
| `candidate_score_sha256: str` | — |
| `output_asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L363)

## commit_generation_provider_candidate

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_candidate)

**使う場面**　サービスから返す生成候補をジョブに記録したい。

**得られるもの**　確定結果を取得し、依頼と結び付いた候補として受け渡せる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

検証された候補者とその次の実施の雇用状態を一つの修正として任命します。

~~~python
commit_generation_provider_candidate(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, publication: bytes | bytearray, result_project: bytes | bytearray, state_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCandidateResult
~~~

**呼び出し方** `commit_generation_provider_candidate(storage, storage_key, expected_revision, service_namespace, requester, job_id, publication, result_project, state_message_id, max_bytes, max_message_bytes, limits)`

**戻り値** `GenerationProviderCandidateResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2657) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## commit_generation_provider_job_state

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_job_state)

**使う場面**　生成サービスで進捗や終了状態を確定したい。

**得られるもの**　状態更新の確定結果を取得し、後続の照会に利用できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

信頼できる労働者更新を公開およびキャンセルは、専用作業を使用します。

~~~python
commit_generation_provider_job_state(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, message: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderJobStateResult
~~~

**呼び出し方** `commit_generation_provider_job_state(storage, storage_key, expected_revision, service_namespace, requester, job_id, message, max_bytes, max_message_bytes, limits)`

**戻り値** `GenerationProviderJobStateResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2813) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L142)

## commit_generation_provider_submit

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_submit) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_submit) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_submit)

**使う場面**　生成サービス側で受け付けた依頼を記録したい。

**得られるもの**　受付の確定結果を取得し、その後のジョブ照会に引き継げる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

承認された提出を提出する前に、その受け入れまたは再回答を示す。

~~~python
commit_generation_provider_submit(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, service_namespace: str, requester: str, submit: GenerationSubmitBinding, request_path: str, proposed_job_id: str, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**呼び出し方** `commit_generation_provider_submit(storage, storage_key, expected_revision, service_namespace, requester, submit, request_path, proposed_job_id, response_message_id, max_bytes, max_message_bytes, limits)`

**戻り値** `GenerationProviderSubmitResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2595) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L58)

## compare_candidate_frame_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit)

**使う場面**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

リンクされたPCMオーディオのソースフレームを、文字通り10分のオファー制限と比較します。

~~~python
compare_candidate_frame_duration_limit(archive: bytes | bytearray, limits: OstfpLimits, offer: bytes | bytearray, max_document_bytes: int, *, asset_id: str, start_frame: int, frame_count: int) -> str
~~~

**呼び出し方** `compare_candidate_frame_duration_limit(archive, limits, offer, max_document_bytes, asset_id=asset_id, start_frame=start_frame, frame_count=frame_count)`

**戻り値** `str`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1851) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L461)

## compare_candidate_source_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_candidate_source_duration_limit)

**使う場面**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

候補者のスコアのソースティック範囲を文字通り10分のオファー制限と比較します。

~~~python
compare_candidate_source_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, start_tick: int, duration_ticks: int) -> str
~~~

**呼び出し方** `compare_candidate_source_duration_limit(score, offer, max_document_bytes, start_tick=start_tick, duration_ticks=duration_ticks)`

**戻り値** `str`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L415)

## compare_draft_visit_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_draft_visit_duration_limit)

**使う場面**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

プロジェクトの最終訪問範囲をオファーの文字通り十数期限と比較します。

~~~python
compare_draft_visit_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, performance_plan_id: str, visit_id: str, start_tick: int, duration_ticks: int) -> str
~~~

**呼び出し方** `compare_draft_visit_duration_limit(score, offer, max_document_bytes, performance_plan_id=performance_plan_id, visit_id=visit_id, start_tick=start_tick, duration_ticks=duration_ticks)`

**戻り値** `str`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1869) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L418)

## correlate_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#correlate_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#correlate_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#correlate_generation_candidate)

**使う場面**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

残された仕事に対して、欠けているスナップショットを発明せずに配達する。

~~~python
correlate_generation_candidate(candidate: GenerationCandidateBinding, job: GenerationJobSnapshot, prior: GenerationCandidateBinding | None=None) -> GenerationCandidateCorrelation
~~~

**呼び出し方** `correlate_generation_candidate(candidate, job, prior)`

**戻り値** `GenerationCandidateCorrelation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2298) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L51)

## correlate_generation_offer

[EN](../../../../en/sdk/reference/python/generation.md#correlate_generation_offer) · [ES](../../../../es/sdk/reference/python/generation.md#correlate_generation_offer) · [ZH](../../../../zh/sdk/reference/python/generation.md#correlate_generation_offer)

**使う場面**　あるサービスの提示条件が依頼内容と対応するか確かめたい。

**得られるもの**　依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

正確に選択された能力と発見の証拠に対する1つのオファーを確認します。

~~~python
correlate_generation_offer(discovery: GenerationCapabilities, submit: GenerationSubmitBinding) -> GenerationOfferCorrelation
~~~

**呼び出し方** `correlate_generation_offer(discovery, submit)`

**戻り値** `GenerationOfferCorrelation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1742) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L42)

## create_generation_exchange_ai_adapter

[EN](../../../../en/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter) · [ES](../../../../es/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter) · [ZH](../../../../zh/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter)

**使う場面**　共通AI接続から承認済みのGeneration Exchange依頼を送りたい。

**得られるもの**　固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [DAW拡張機能](../../../../../OVERVIEW.ja.md#daw-extensions)

承認済みの固定SubmitをGeneration Exchange 1.1のアダプターに結び付けます。

~~~python
create_generation_exchange_ai_adapter(binding: GenerationSubmitBinding, scope_id: str, max_message_bytes: int, exchange: Callable[[ByteSequence], Awaitable[ByteSequence]], next_message_id: Callable[[], str], recover_submission: Callable[[ByteSequence], Awaitable[ByteSequence | None]] | None=None) -> _Transport
~~~

**呼び出し方** `create_generation_exchange_ai_adapter(binding, scope_id, max_message_bytes, exchange, next_message_id, recover_submission)`

**戻り値** `_Transport`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_ai_adapter.py#L20) · [操作の契約](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L90)

## DraftAdoptionCheckpoint

[EN](../../../../en/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [ES](../../../../es/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftadoptioncheckpoint)

**使う場面**　生成候補の採用を、元の状態から追跡したい。

**得られるもの**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
DraftAdoptionCheckpoint
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: str` | — |
| `project: ByteSequence` | — |
| `receipts: tuple[dict[str, object], ...]` | — |

**この型を使う操作** [read_draft_adoption](generation.md#read_draft_adoption)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26)

## DraftCandidateRenderDependencies

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidaterenderdependencies)

**使う場面**　生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。

**得られるもの**　候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftCandidateRenderDependencies
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `original_score_identity: ArtifactIdentity` | — |
| `candidate_score_identity: ArtifactIdentity` | — |
| `dependencies: tuple[CandidateRenderDependency, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L374)

## DraftCandidateRenderReplacementVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification)

**使う場面**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftCandidateRenderReplacementVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `previous_render_id: str` | — |
| `replacement_render_id: str` | — |
| `document_path: str` | — |
| `score_identity: ArtifactIdentity` | — |
| `previous_asset_id: str` | — |
| `previous_identity: ArtifactIdentity` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `source_identity: ArtifactIdentity` | — |
| `candidate_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**この型を使う操作** [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L417)

## DraftCandidateReportReissueError

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidatereportreissueerror)

**使う場面**　差し替えた候補のレポートを再発行できない原因を調べたい。

**得られるもの**　再発行を妨げたエラーを呼び出し側で区別して扱える。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
DraftCandidateReportReissueError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, document_path: str, fields: tuple[str, ...]) -> None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationartifacts) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationartifacts) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationartifacts)

**使う場面**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
DraftGenerationArtifacts
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `project: bytes \| bytearray` | — |
| `context: bytes \| bytearray` | — |

**この型を使う操作** [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) · [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) · [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L127)

## DraftGenerationCandidate

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationcandidate) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationcandidate)

**使う場面**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
DraftGenerationCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `candidate: ByteSequence` | — |
| `context: ByteSequence` | — |
| `outcome: ByteSequence` | — |
| `verification: dict[str, object]` | — |

**この型を使う操作** [author_draft_generation_candidate](generation.md#author_draft_generation_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L355)

## DraftGenerationOutcomeVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationoutcomeverification)

**使う場面**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
DraftGenerationOutcomeVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `verified_request: DraftGenerationRequestVerification` | — |
| `output_project: OstfpInspection` | — |

**この型を使う操作** [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L161)

## DraftGenerationRequestVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationrequestverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationrequestverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationrequestverification)

**使う場面**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
DraftGenerationRequestVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**この型を使う操作** [verify_draft_generation_request](generation.md#verify_draft_generation_request)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L98)

## generate_bass

[EN](../../../../en/sdk/reference/python/generation.md#generate_bass) · [ES](../../../../es/sdk/reference/python/generation.md#generate_bass) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_bass)

**使う場面**　選んだクリップに1小節のベースを提案したい。

**得られるもの**　指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

固定3/4・4/4・6/8の空のBass Clip一つに、ルートと5度のパターンを提案する。

~~~python
generate_bass(source: bytes, request: BassGenerationRequest, max_byte_length: int, provider: BassProvider | None=None) -> BassCandidate
~~~

**呼び出し方** `generate_bass(source, request, max_byte_length, provider)`

**戻り値** `BassCandidate`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L106) · [操作の契約](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-bass.py#L21)

## generate_harmony

[EN](../../../../en/sdk/reference/python/generation.md#generate_harmony) · [ES](../../../../es/sdk/reference/python/generation.md#generate_harmony) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_harmony)

**使う場面**　空いている4小節にオフラインでコード進行を提案したい。

**得られるもの**　明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

内蔵レシピまたは呼び出し側のProviderで4つのコードを提案します。

~~~python
generate_harmony(source: bytes, request: HarmonyGenerationRequest, max_byte_length: int, provider: HarmonyProvider | None=None) -> HarmonyCandidate
~~~

**呼び出し方** `generate_harmony(source, request, max_byte_length, provider)`

**戻り値** `HarmonyCandidate`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L238) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.py#L77)

## generate_melody

[EN](../../../../en/sdk/reference/python/generation.md#generate_melody) · [ES](../../../../es/sdk/reference/python/generation.md#generate_melody) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_melody)

**使う場面**　既存の空のクリップに1小節分のメロディーを提案したい。

**得られるもの**　指定したコードと音域から四分音符4つの候補を受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

固定3/4・4/4・6/8の空のメロディーClip一つに、各拍のNoteを一つずつ提案する。

~~~python
generate_melody(source: bytes, request: MelodyGenerationRequest, max_byte_length: int, provider: MelodyProvider | None=None) -> MelodyCandidate
~~~

**呼び出し方** `generate_melody(source, request, max_byte_length, provider)`

**戻り値** `MelodyCandidate`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L267) · [操作の契約](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-melody.py#L24)

## generate_phrase

[EN](../../../../en/sdk/reference/python/generation.md#generate_phrase) · [ES](../../../../es/sdk/reference/python/generation.md#generate_phrase) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_phrase)

**使う場面**　1小節に3パートをまとめて提案したい。

**得られるもの**　同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

同じ小節にMelody、Bass、Rhythmの候補を生成します。

~~~python
generate_phrase(source: bytes, request: PhraseGenerationRequest, max_byte_length: int, providers: PhraseProviders | None=None) -> PhraseCandidate
~~~

**呼び出し方** `generate_phrase(source, request, max_byte_length, providers)`

**戻り値** `PhraseCandidate`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L69) · [操作の契約](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.py#L108)

## generate_rhythm

[EN](../../../../en/sdk/reference/python/generation.md#generate_rhythm) · [ES](../../../../es/sdk/reference/python/generation.md#generate_rhythm) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_rhythm)

**使う場面**　選んだドラムキットで1小節のビートを作りたい。

**得られるもの**　キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

明示した3つのキット内スロットで1小節のリズムを提案します。

~~~python
generate_rhythm(source: bytes, request: RhythmGenerationRequest, max_byte_length: int, provider: RhythmProvider | None=None) -> RhythmCandidate
~~~

**呼び出し方** `generate_rhythm(source, request, max_byte_length, provider)`

**戻り値** `RhythmCandidate`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L162) · [操作の契約](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-rhythm.py#L21)

## GenerationCancellationReply

[EN](../../../../en/sdk/reference/python/generation.md#generationcancellationreply) · [ES](../../../../es/sdk/reference/python/generation.md#generationcancellationreply) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcancellationreply)

**使う場面**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationCancellationReply
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original_request: ByteSequence` | — |
| `disposition: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**この型を使う操作** [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2212)

## GenerationCandidateBinding

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatebinding) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatebinding) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatebinding)

**使う場面**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationCandidateBinding
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `artifact: GenerationProjectArtifactInspection` | — |
| `published_at_sequence: int` | — |
| `candidate_id: str` | — |
| `job_id: str` | — |
| `request_id: str` | — |
| `request_sha256: str` | — |
| `base_context_bytes: ByteSequence` | — |
| `output_context_bytes: ByteSequence` | — |
| `base_context: OstfpInspection` | — |
| `output_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `base_context_status: str` | — |
| `output_selections: tuple[GenerationOutputSelection, ...]` | — |
| `missing_required_output_ids: tuple[object, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**この型を使う操作** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [validate_generation_candidate](generation.md#validate_generation_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336)

## GenerationCandidateCorrelation

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatecorrelation) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatecorrelation) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatecorrelation)

**使う場面**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationCandidateCorrelation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `status: str` | — |
| `candidate: GenerationCandidateBinding` | — |
| `job: GenerationJobSnapshot` | — |

**この型を使う操作** [correlate_generation_candidate](generation.md#correlate_generation_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2292)

## GenerationCandidateDiagnostic

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatediagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatediagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatediagnostic)

**使う場面**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationCandidateDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: str` | — |
| `severity: str` | — |
| `status: str` | — |
| `output_id: object` | — |
| `requirement_id: object` | — |
| `pointer: str \| None` | — |
| `evidence_index: int \| None` | — |

**この型を使う操作** [validate_generation_candidate](generation.md#validate_generation_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1394)

## GenerationCapabilities

[EN](../../../../en/sdk/reference/python/generation.md#generationcapabilities) · [ES](../../../../es/sdk/reference/python/generation.md#generationcapabilities) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcapabilities)

**使う場面**　どの生成サービスへ依頼を送れるか判断したい。

**得られるもの**　プロバイダーが宣言した機能と対応条件を読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationCapabilities
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original_request: ByteSequence` | — |
| `original_reply: ByteSequence` | — |
| `coverage: str` | — |
| `capability_ids: tuple[str, ...]` | — |

**この型を使う操作** [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_capabilities](generation.md#inspect_generation_capabilities)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1650)

## GenerationClientJob

[EN](../../../../en/sdk/reference/python/generation.md#generationclientjob) · [ES](../../../../es/sdk/reference/python/generation.md#generationclientjob) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationclientjob)

**使う場面**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationClientJob
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `history: GenerationJobHistory` | — |
| `diagnostics: tuple[GenerationDiagnosticNotice, ...]` | — |

**この型を使う操作** [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2444)

## GenerationDiagnosticNotice

[EN](../../../../en/sdk/reference/python/generation.md#generationdiagnosticnotice) · [ES](../../../../es/sdk/reference/python/generation.md#generationdiagnosticnotice) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationdiagnosticnotice)

**使う場面**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationDiagnosticNotice
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `job_id: str \| None` | — |
| `request_sha256: str \| None` | — |
| `diagnostics: tuple[GenerationWireDiagnostic, ...]` | — |

**この型を使う操作** [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2392)

## GenerationJobHistory

[EN](../../../../en/sdk/reference/python/generation.md#generationjobhistory) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobhistory) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobhistory)

**使う場面**　ジョブでいつどの状態に移ったかを調べたい。

**得られるもの**　記録された遷移をたどり、途中の更新や終了結果を追跡できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationJobHistory
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `current: GenerationJobSnapshot` | — |
| `snapshots: tuple[GenerationJobSnapshot, ...]` | — |
| `candidates: tuple[GenerationCandidateCorrelation, ...]` | — |
| `missing_publication_ids: tuple[str, ...]` | — |

**この型を使う操作** [inspect_generation_job_history](generation.md#inspect_generation_job_history)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2325)

## GenerationJobProgress

[EN](../../../../en/sdk/reference/python/generation.md#generationjobprogress) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobprogress) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobprogress)

**使う場面**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationJobProgress
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `phase_id: str` | — |
| `completed_units: int` | — |
| `total_units: int` | — |
| `unit: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1447)

## GenerationJobSnapshot

[EN](../../../../en/sdk/reference/python/generation.md#generationjobsnapshot) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobsnapshot) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobsnapshot)

**使う場面**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationJobSnapshot
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `job_id: str` | — |
| `request_id: str` | — |
| `request_sha256: str` | — |
| `sequence: int` | — |
| `state: str` | — |
| `cancellation_requested: bool` | — |
| `candidate_ids: tuple[str, ...]` | — |
| `progress: GenerationJobProgress \| None` | — |

**この型を使う操作** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1455)

## GenerationJobUpdate

[EN](../../../../en/sdk/reference/python/generation.md#generationjobupdate) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobupdate) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobupdate)

**使う場面**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationJobUpdate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**この型を使う操作** [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1475)

## GenerationOfferCorrelation

[EN](../../../../en/sdk/reference/python/generation.md#generationoffercorrelation) · [ES](../../../../es/sdk/reference/python/generation.md#generationoffercorrelation) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationoffercorrelation)

**使う場面**　あるサービスの提示条件が依頼内容と対応するか確かめたい。

**得られるもの**　依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationOfferCorrelation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `capability_id: object` | — |
| `offer_id: object` | — |
| `status: str` | — |
| `findings: tuple[GenerationOfferFinding, ...]` | — |
| `resource_ids: tuple[str, ...]` | — |

**この型を使う操作** [correlate_generation_offer](generation.md#correlate_generation_offer)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1665)

## GenerationProjectArtifactInspection

[EN](../../../../en/sdk/reference/python/generation.md#generationprojectartifactinspection) · [ES](../../../../es/sdk/reference/python/generation.md#generationprojectartifactinspection) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprojectartifactinspection)

**使う場面**　生成交換で参照されたプロジェクト資料を確認したい。

**得られるもの**　与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationProjectArtifactInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `project: OstfpInspection` | — |

**この型を使う操作** [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) · [verify_generation_request_member](generation.md#verify_generation_request_member)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39)

## GenerationProviderCandidateResult

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidercandidateresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidercandidateresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidercandidateresult)

**使う場面**　サービスから返す生成候補をジョブに記録したい。

**得られるもの**　確定結果を取得し、依頼と結び付いた候補として受け渡せる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationProviderCandidateResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `publication: ByteSequence \| None` | — |
| `job_state: ByteSequence \| None` | — |

**この型を使う操作** [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2649)

## GenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidercheckpoint) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidercheckpoint)

**使う場面**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationProviderCheckpoint
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `ledger: GenerationSubmissionLedger` | — |
| `jobs: tuple[GenerationProviderJob, ...]` | — |

**この型を使う操作** [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472)

## GenerationProviderJob

[EN](../../../../en/sdk/reference/python/generation.md#generationproviderjob) · [ES](../../../../es/sdk/reference/python/generation.md#generationproviderjob) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationproviderjob)

**使う場面**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationProviderJob
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `requester: str` | — |
| `request_path: str` | — |
| `submit: GenerationSubmitBinding` | — |
| `history: GenerationJobHistory` | — |

**この型を使う操作** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2464)

## GenerationProviderJobStateResult

[EN](../../../../en/sdk/reference/python/generation.md#generationproviderjobstateresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationproviderjobstateresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationproviderjobstateresult)

**使う場面**　生成サービスで進捗や終了状態を確定したい。

**得られるもの**　状態更新の確定結果を取得し、後続の照会に利用できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationProviderJobStateResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `job_state: ByteSequence \| None` | — |

**この型を使う操作** [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2806)

## GenerationProviderSubmitResult

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidersubmitresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidersubmitresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidersubmitresult)

**使う場面**　生成サービス側で受け付けた依頼を記録したい。

**得られるもの**　受付の確定結果を取得し、その後のジョブ照会に引き継げる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationProviderSubmitResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `response: ByteSequence \| None` | — |

**この型を使う操作** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [respond_generation_provider_job](generation.md#respond_generation_provider_job)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2588)

## GenerationStatusReply

[EN](../../../../en/sdk/reference/python/generation.md#generationstatusreply) · [ES](../../../../es/sdk/reference/python/generation.md#generationstatusreply) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationstatusreply)

**使う場面**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationStatusReply
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original_request: ByteSequence` | — |
| `reply_binding: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**この型を使う操作** [inspect_generation_status_reply](generation.md#inspect_generation_status_reply)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2254)

## GenerationSubmission

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmission) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmission) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmission)

**使う場面**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationSubmission
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `disposition: str` | — |
| `job: GenerationJobSnapshot \| None` | — |

**この型を使う操作** [inspect_generation_submission](generation.md#inspect_generation_submission)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1468)

## GenerationSubmissionDecision

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmissiondecision) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmissiondecision) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmissiondecision)

**使う場面**　同じ生成依頼が再送された場合に受付の扱いを決めたい。

**得られるもの**　受付履歴と判定から、新規の送信と以前の送信を対応付けられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationSubmissionDecision
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `disposition: str` | — |
| `job_id: str \| None` | — |
| `code: str \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1492)

## GenerationSubmissionLedger

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmissionledger) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmissionledger)

**使う場面**　同じ生成依頼が再送された場合に受付の扱いを決めたい。

**得られるもの**　受付履歴と判定から、新規の送信と以前の送信を対応付けられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

1つのサービス名スペースで認定された提出のためのローカルリーダー。

~~~python
GenerationSubmissionLedger
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, service_namespace: str) -> None` | — |
| `service_namespace: str (property)` | — |
| `register(self, requester: str, submit: GenerationSubmitBinding, new_job_id: str) -> GenerationSubmissionDecision` | 認証済み依頼者の生成依頼を登録し、重複受付か新しいジョブかを判定する。 ホストが認定したアイデンティティのための承認された提出を登録する。 |
| `expire(self, job_id: str) -> None` | 指定した生成ジョブを期限切れとして扱う。 |
| `mark_state_lost(self) -> None` | ジョブの保存状態を失ったことを受付台帳に記録する。 |
| `active_job_ids(self) -> tuple[str, ...]` | 受付台帳から現在有効なジョブのIDを列挙する。 |
| `verify_advances_from(self, previous: 'GenerationSubmissionLedger') -> None` | 古い台帳から現在の台帳への変化が履歴と整合するか検証する。 |
| `verify_retained_job(self, requester: str, submit: GenerationSubmitBinding, job_id: str) -> None` | 保存したジョブが依頼者と提出内容に正しく結び付くか確かめる。 |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 |
| `@classmethod restore(cls, service_namespace: str, source: bytes \| bytearray, max_bytes: int) -> 'GenerationSubmissionLedger'` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 |

**この型を使う操作** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1498) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## GenerationSubmitBinding

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmitbinding) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmitbinding) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmitbinding)

**使う場面**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
GenerationSubmitBinding
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `request_bytes: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |
| `project: GenerationProjectArtifactInspection` | — |
| `base_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `scope_anchors: tuple[GenerationScopeAnchor, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**この型を使う操作** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [correlate_generation_offer](generation.md#correlate_generation_offer) · [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95)

## HarmonyCandidate

[EN](../../../../en/sdk/reference/python/generation.md#harmonycandidate) · [ES](../../../../es/sdk/reference/python/generation.md#harmonycandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonycandidate)

**使う場面**　曲を変える前に提案コードを確認したい。

**得られるもの**　明示された元スコアと依頼に対応するコード候補を取得する。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
HarmonyCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `request_id: str` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: tuple[HarmonyGeneratedChord, ...]` | — |

**この型を使う操作** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L79)

## HarmonyCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#harmonycoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#harmonycoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonycoreoutput)

**使う場面**　変更前と変更後のスコアを確認したい。

**得られるもの**　元のバイト、和声追加後のバイト、読込結果と候補を取得する。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
HarmonyCoreOutput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: HarmonyCandidate` | — |

**この型を使う操作** [materialize_harmony_candidate](generation.md#materialize_harmony_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L87)

## HarmonyGeneratedChord

[EN](../../../../en/sdk/reference/python/generation.md#harmonygeneratedchord) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygeneratedchord) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygeneratedchord)

**使う場面**　候補のコード名と保存される位置を表示したい。

**得られるもの**　Core形式と同じID、開始位置、長さ、ルートと音程を読む。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
HarmonyGeneratedChord
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `label: str` | — |
| `root: tuple[str, int]` | — |
| `intervals: tuple[int, ...]` | — |
| `as_dict(self) -> dict[str, object]` | バイトの識別情報を、他の資料と照合しやすい辞書に変換する。 既存のJSONフィールド名でCoreのChordを返します。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L64)

## HarmonyGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#harmonygenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygenerationcontext)

**使う場面**　Providerが依頼された調と拍子、小節位置、終止形を確認したい。

**得られるもの**　元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
HarmonyGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `key: str` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `ticks_per_bar: int` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |
| `meter: Literal['3/4', '4/4', '6/8'] \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L41)

## HarmonyGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#harmonygenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygenerationrequest)

**使う場面**　生成する調、開始位置、保護区間と終止形を指定したい。

**得られるもの**　長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
HarmonyGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `key: str` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |

**この型を使う操作** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L30)

## HarmonyProvider

[EN](../../../../en/sdk/reference/python/generation.md#harmonyprovider) · [ES](../../../../es/sdk/reference/python/generation.md#harmonyprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonyprovider)

**使う場面**　音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい。

**得られるもの**　共通の入力から4小節の度数候補を返す関数を差し替えられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
HarmonyProvider = Callable[[HarmonyGenerationContext], HarmonyProviderResult]
~~~

**この型を使う操作** [generate_harmony](generation.md#generate_harmony)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L60) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#harmonyproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#harmonyproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonyproviderresult)

**使う場面**　候補を作ったエンジンとコードの度数を示したい。

**得られるもの**　エンジンID・版・小節順の4つの度数を渡す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
HarmonyProviderResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `degrees: tuple[int, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L54)

## initialize_draft_adoption

[EN](../../../../en/sdk/reference/python/generation.md#initialize_draft_adoption) · [ES](../../../../es/sdk/reference/python/generation.md#initialize_draft_adoption) · [ZH](../../../../zh/sdk/reference/python/generation.md#initialize_draft_adoption)

**使う場面**　生成候補の採用を、元の状態から追跡したい。

**得られるもの**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
initialize_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, project: bytes | bytearray, limits: OstfpLimits, max_bytes: int)
~~~

**呼び出し方** `initialize_draft_adoption(storage, namespace, project, limits, max_bytes)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1258)

## inspect_candidate_generation_input

[EN](../../../../en/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_candidate_generation_input)

**使う場面**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

アクティブな候補者世代の文脈をチェックし、検証されたパッケージを正確にピンします。

~~~python
inspect_candidate_generation_input(source: bytes | bytearray, limits: OstfpLimits, context_id: str, expected_archive: ArtifactIdentity | None=None) -> CandidateGenerationInput
~~~

**呼び出し方** `inspect_candidate_generation_input(source, limits, context_id, expected_archive)`

**戻り値** `CandidateGenerationInput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) · [操作の契約](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspect_draft_candidate_render_dependencies

[EN](../../../../en/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies)

**使う場面**　生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。

**得られるもの**　候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

インスペクトは、候補者を包装せずに提案されたスコアのレンダー依存を保存しました。

~~~python
inspect_draft_candidate_render_dependencies(source: bytes | bytearray, limits: OstfpLimits, proposed_score: bytes | bytearray) -> DraftCandidateRenderDependencies
~~~

**呼び出し方** `inspect_draft_candidate_render_dependencies(source, limits, proposed_score)`

**戻り値** `DraftCandidateRenderDependencies`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_edition_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#inspect_edition_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_edition_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_edition_generation_context)

**使う場面**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

歴史のない音楽の正確なスナップショットを確認し、完全版のジェネレーションドキュメントで宣言します。

~~~python
inspect_edition_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**呼び出し方** `inspect_edition_generation_context(project, snapshot_limits)`

**戻り値** `BaselineActiveGenerationContextValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) · [操作の契約](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspect_generation_cancellation_reply

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_cancellation_reply)

**使う場面**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

最終結果を予測せずにキャンセル認証を結びつける。

~~~python
inspect_generation_cancellation_reply(cancel_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationCancellationReply
~~~

**呼び出し方** `inspect_generation_cancellation_reply(cancel_request, reply, max_message_bytes, submit, previous)`

**戻り値** `GenerationCancellationReply`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2220) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L129)

## inspect_generation_candidate_binding

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_candidate_binding)

**使う場面**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

候補者通知を関連付け、保存されたコンテキストリソースを解決します。

~~~python
inspect_generation_candidate_binding(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str, project_source: bytes | bytearray, limits: OstfpLimits) -> GenerationCandidateBinding
~~~

**呼び出し方** `inspect_generation_candidate_binding(message, max_message_bytes, submit, expected_job_id, project_source, limits)`

**戻り値** `GenerationCandidateBinding`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1338) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L46)

## inspect_generation_capabilities

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_capabilities) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_capabilities) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_capabilities)

**使う場面**　どの生成サービスへ依頼を送れるか判断したい。

**得られるもの**　プロバイダーが宣言した機能と対応条件を読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

1つの明確な発見交換を読み、その正確な要求と回答を保持します。

~~~python
inspect_generation_capabilities(request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int) -> GenerationCapabilities
~~~

**呼び出し方** `inspect_generation_capabilities(request, reply, max_message_bytes)`

**戻り値** `GenerationCapabilities`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1707) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L41)

## inspect_generation_client_job

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_client_job) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_client_job) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_client_job)

**使う場面**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

現地で提供された仕事の証拠を調和し、国家移行としての診断を使用しない。

~~~python
inspect_generation_client_job(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...], diagnostic_messages: tuple[bytes | bytearray, ...], max_diagnostic_bytes: int) -> GenerationClientJob
~~~

**呼び出し方** `inspect_generation_client_job(submit, snapshots, publications, diagnostic_messages, max_diagnostic_bytes)`

**戻り値** `GenerationClientJob`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2449) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L54)

## inspect_generation_diagnostic

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_diagnostic)

**使う場面**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

電線診断を読み、送信者が実際に提供したすべてのアイデンティティを結びつける。

~~~python
inspect_generation_diagnostic(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str | None=None, expected_reply_to: str | None=None) -> GenerationDiagnosticNotice
~~~

**呼び出し方** `inspect_generation_diagnostic(message, max_message_bytes, submit, expected_job_id, expected_reply_to)`

**戻り値** `GenerationDiagnosticNotice`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2401) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_job_history

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_job_history) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_job_history) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_job_history)

**使う場面**　ジョブでいつどの状態に移ったかを調べたい。

**得られるもの**　記録された遷移をたどり、途中の更新や終了結果を追跡できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

欠けている順序を合成せずに利用可能な歴史を確認します。

~~~python
inspect_generation_job_history(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...]=()) -> GenerationJobHistory
~~~

**呼び出し方** `inspect_generation_job_history(submit, snapshots, publications)`

**戻り値** `GenerationJobHistory`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2332) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L140)

## inspect_generation_job_state

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_job_state) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_job_state) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_job_state)

**使う場面**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

最も高いバンドの雇用状態を維持し、再生から鋼の配達を区別します。

~~~python
inspect_generation_job_state(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationJobUpdate
~~~

**呼び出し方** `inspect_generation_job_state(message, max_message_bytes, submit, previous)`

**戻り値** `GenerationJobUpdate`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L52)

## inspect_generation_project_artifact

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_project_artifact)

**使う場面**　生成交換で参照されたプロジェクト資料を確認したい。

**得られるもの**　与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

プロジェクトアーティファクトの説明書を提出または候補出版物からチェックします。

~~~python
inspect_generation_project_artifact(descriptor: object, source: bytes | bytearray, limits: OstfpLimits) -> GenerationProjectArtifactInspection
~~~

**呼び出し方** `inspect_generation_project_artifact(descriptor, source, limits)`

**戻り値** `GenerationProjectArtifactInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_status_reply

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_status_reply) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_status_reply) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_status_reply)

**使う場面**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

実際の要請と保存された完全なスナップショットに問い合わせ回答を結びつける。

~~~python
inspect_generation_status_reply(status_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationStatusReply
~~~

**呼び出し方** `inspect_generation_status_reply(status_request, reply, max_message_bytes, submit, previous)`

**戻り値** `GenerationStatusReply`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2262) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L116)

## inspect_generation_submission

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_submission) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_submission) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_submission)

**使う場面**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

受け入れ、再生、または拒否された提出を正確な提出と関連付けます。

~~~python
inspect_generation_submission(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding) -> GenerationSubmission
~~~

**呼び出し方** `inspect_generation_submission(message, max_message_bytes, submit)`

**戻り値** `GenerationSubmission`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2128) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L35)

## inspect_generation_submit_binding

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_submit_binding)

**使う場面**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

凍結したサインバイトと独立して取得されたリクエストプロジェクトをチェックします。

~~~python
inspect_generation_submit_binding(message: bytes | bytearray, max_message_bytes: int, max_request_bytes: int, project_source: bytes | bytearray, limits: OstfpLimits, request_path: str) -> GenerationSubmitBinding
~~~

**呼び出し方** `inspect_generation_submit_binding(message, max_message_bytes, max_request_bytes, project_source, limits, request_path)`

**戻り値** `GenerationSubmitBinding`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L37)

## materialize_bass_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_bass_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_bass_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_bass_candidate)

**使う場面**　ベースの候補を照合して別のCoreを作りたい。

**得られるもの**　元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

候補を照合し、指定クリップにノートを追加した別のCoreを返します。

~~~python
materialize_bass_candidate(source: bytes, request: BassGenerationRequest, candidate: BassCandidate, max_byte_length: int) -> BassCoreOutput
~~~

**呼び出し方** `materialize_bass_candidate(source, request, candidate, max_byte_length)`

**戻り値** `BassCoreOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L126) · [操作の契約](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-bass.py#L22)

## materialize_harmony_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_harmony_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_harmony_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_harmony_candidate)

**使う場面**　コード候補を元のスコアと照合し、確認用のCoreを作りたい。

**得られるもの**　対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

権限を確認した候補を照合して、確認用の単体Coreを返します。

~~~python
materialize_harmony_candidate(source: bytes, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, max_byte_length: int) -> HarmonyCoreOutput
~~~

**呼び出し方** `materialize_harmony_candidate(source, request, candidate, max_byte_length)`

**戻り値** `HarmonyCoreOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L251) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.py#L87)

## materialize_melody_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_melody_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_melody_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_melody_candidate)

**使う場面**　メロディーの候補を照合して確認用のCoreを作りたい。

**得られるもの**　元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

候補を再照合し、選択範囲のノートだけを追加した別のCoreを返します。

~~~python
materialize_melody_candidate(source: bytes, request: MelodyGenerationRequest, candidate: MelodyCandidate, max_byte_length: int) -> MelodyCoreOutput
~~~

**呼び出し方** `materialize_melody_candidate(source, request, candidate, max_byte_length)`

**戻り値** `MelodyCoreOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L291) · [操作の契約](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-melody.py#L37)

## materialize_phrase_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_phrase_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_phrase_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_phrase_candidate)

**使う場面**　確認した3パートを一度にスコアへ反映したい。

**得られるもの**　すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

3つの候補を元のCoreと照合して、一つにまとめたCoreを返します。

~~~python
materialize_phrase_candidate(source: bytes, request: PhraseGenerationRequest, candidate: PhraseCandidate, max_byte_length: int) -> PhraseCoreOutput
~~~

**呼び出し方** `materialize_phrase_candidate(source, request, candidate, max_byte_length)`

**戻り値** `PhraseCoreOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L89) · [操作の契約](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.py#L116)

## materialize_rhythm_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_rhythm_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_rhythm_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_rhythm_candidate)

**使う場面**　ビート候補を照合し指定クリップに反映したい。

**得られるもの**　元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

リズム候補を照合し、選択したクリップを編集した別のCoreを返します。

~~~python
materialize_rhythm_candidate(source: bytes, request: RhythmGenerationRequest, candidate: RhythmCandidate, max_byte_length: int) -> RhythmCoreOutput
~~~

**呼び出し方** `materialize_rhythm_candidate(source, request, candidate, max_byte_length)`

**戻り値** `RhythmCoreOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L183) · [操作の契約](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-rhythm.py#L22)

## MelodyCandidate

[EN](../../../../en/sdk/reference/python/generation.md#melodycandidate) · [ES](../../../../es/sdk/reference/python/generation.md#melodycandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodycandidate)

**使う場面**　適用する前にメロディーの位置と音高を確認したい。

**得られるもの**　クリップ内TickとMIDI音高のノート候補を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
MelodyCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `request_id: str` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: tuple[MelodyGeneratedNote, ...]` | — |

**この型を使う操作** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L71)

## MelodyCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#melodycoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#melodycoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodycoreoutput)

**使う場面**　メロディー適用結果と元Coreを両方参照したい。

**得られるもの**　入力、変更後のCore、読込結果と検証済み候補を得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
MelodyCoreOutput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: MelodyCandidate` | — |

**この型を使う操作** [materialize_melody_candidate](generation.md#materialize_melody_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L79)

## MelodyGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#melodygeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#melodygeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygeneratednote)

**使う場面**　適用する前にメロディーの位置と音高を確認したい。

**得られるもの**　クリップ内TickとMIDI音高のノート候補を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
MelodyGeneratedNote
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | バイトの識別情報を、他の資料と照合しやすい辞書に変換する。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L56)

## MelodyGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#melodygenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#melodygenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygenerationcontext)

**使う場面**　Providerに元バイトと使える音高を示したい。

**得られるもの**　位置と許可された3音、PPQ、元Coreの識別が渡る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
MelodyGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `chord_pitches: tuple[int, ...]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |
| `beat_ticks: int \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L32)

## MelodyGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#melodygenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#melodygenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygenerationrequest)

**使う場面**　メロディーを入れるクリップ、位置、音域を指定したい。

**得られるもの**　トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
MelodyGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**この型を使う操作** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L21)

## MelodyProvider

[EN](../../../../en/sdk/reference/python/generation.md#melodyprovider) · [ES](../../../../es/sdk/reference/python/generation.md#melodyprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodyprovider)

**使う場面**　独自の生成器で小節内の4音を選びたい。

**得られるもの**　許可された音高のインデックス4件と生成器の識別を返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
MelodyProvider = Callable[[MelodyGenerationContext], MelodyProviderResult]
~~~

**この型を使う操作** [generate_melody](generation.md#generate_melody)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L52)

## MelodyProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#melodyproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#melodyproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodyproviderresult)

**使う場面**　独自の生成器で小節内の4音を選びたい。

**得られるもの**　許可された音高のインデックス4件と生成器の識別を返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
MelodyProviderResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L46)

## MusicalSnapshotProjection

[EN](../../../../en/sdk/reference/python/generation.md#musicalsnapshotprojection) · [ES](../../../../es/sdk/reference/python/generation.md#musicalsnapshotprojection) · [ZH](../../../../zh/sdk/reference/python/generation.md#musicalsnapshotprojection)

**使う場面**　AIへ現在の制作状態から楽曲部分を渡したい。

**得られるもの**　譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
MusicalSnapshotProjection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `snapshot: OstfpInspection` | — |
| `omitted_member_paths: tuple[str, ...]` | — |

**この型を使う操作** [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11)

## PhraseCandidate

[EN](../../../../en/sdk/reference/python/generation.md#phrasecandidate) · [ES](../../../../es/sdk/reference/python/generation.md#phrasecandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasecandidate)

**使う場面**　反映する前に3つの提案を比べたい。

**得られるもの**　元のCoreの識別と、パートごとの候補を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
PhraseCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `request_id: str` | — |
| `base_identity: ArtifactIdentity` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**この型を使う操作** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L33)

## PhraseCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#phrasecoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#phrasecoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasecoreoutput)

**使う場面**　一括反映したCoreと元のデータを確認したい。

**得られるもの**　保存用のCore、原本、検査結果と照合済みのPhraseを得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
PhraseCoreOutput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: PhraseCandidate` | — |

**この型を使う操作** [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L42)

## PhraseGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#phrasegenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#phrasegenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasegenerationrequest)

**使う場面**　同じ小節の3パートの生成対象を設定したい。

**得られるもの**　異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
PhraseGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**この型を使う操作** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L18)

## PhraseProviders

[EN](../../../../en/sdk/reference/python/generation.md#phraseproviders) · [ES](../../../../es/sdk/reference/python/generation.md#phraseproviders) · [ZH](../../../../zh/sdk/reference/python/generation.md#phraseproviders)

**使う場面**　1パートだけ生成器を差し替えたい。

**得られるもの**　必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
PhraseProviders
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `melody: MelodyProvider \| None` | — |
| `bass: BassProvider \| None` | — |
| `rhythm: RhythmProvider \| None` | — |

**この型を使う操作** [generate_phrase](generation.md#generate_phrase)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L26)

## project_ostfp_musical_snapshot

[EN](../../../../en/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [ES](../../../../es/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [ZH](../../../../zh/sdk/reference/python/generation.md#project_ostfp_musical_snapshot)

**使う場面**　AIへ現在の制作状態から楽曲部分を渡したい。

**得られるもの**　譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアを保持し、歴史によって使用される資産を含むアクティブな音楽所有者をサポートします。

~~~python
project_ostfp_musical_snapshot(source: bytes | bytearray, limits: OstfpLimits) -> MusicalSnapshotProjection
~~~

**呼び出し方** `project_ostfp_musical_snapshot(source, limits)`

**戻り値** `MusicalSnapshotProjection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4129)

## read_draft_adoption

[EN](../../../../en/sdk/reference/python/generation.md#read_draft_adoption) · [ES](../../../../es/sdk/reference/python/generation.md#read_draft_adoption) · [ZH](../../../../zh/sdk/reference/python/generation.md#read_draft_adoption)

**使う場面**　生成候補の採用を、元の状態から追跡したい。

**得られるもの**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
read_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int) -> DraftAdoptionCheckpoint | None
~~~

**呼び出し方** `read_draft_adoption(storage, namespace, max_bytes)`

**戻り値** `DraftAdoptionCheckpoint | None`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/draft_adoption_replay.py#L28)

## read_generation_provider_submission

[EN](../../../../en/sdk/reference/python/generation.md#read_generation_provider_submission) · [ES](../../../../es/sdk/reference/python/generation.md#read_generation_provider_submission) · [ZH](../../../../zh/sdk/reference/python/generation.md#read_generation_provider_submission)

**使う場面**　提供元が受理した後に失われた生成依頼の応答を確認したい。

**得られるもの**　認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

認証済みの依頼者の保存済みSubmissionを、新しいジョブを作らずに復元します。

~~~python
read_generation_provider_submission(storage: EfficientCheckpointStorage, storage_key: str, service_namespace: str, requester: str, original_submit: bytes | bytearray, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits, *, authorize: Callable[[], bool] | None=None) -> ByteSequence | None
~~~

**呼び出し方** `read_generation_provider_submission(storage, storage_key, service_namespace, requester, original_submit, response_message_id, max_bytes, max_message_bytes, limits, authorize=authorize)`

**戻り値** `ByteSequence | None`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2861) · [操作の契約](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L79)

## respond_generation_provider_job

[EN](../../../../en/sdk/reference/python/generation.md#respond_generation_provider_job) · [ES](../../../../es/sdk/reference/python/generation.md#respond_generation_provider_job) · [ZH](../../../../zh/sdk/reference/python/generation.md#respond_generation_provider_job)

**使う場面**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

認証されたホストのリクエスト範囲を使用して仕事制御リクエストに回答します。

~~~python
respond_generation_provider_job(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, message: bytes | bytearray, response_message_id: str, allow_cancel: bool, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**呼び出し方** `respond_generation_provider_job(storage, storage_key, expected_revision, service_namespace, requester, message, response_message_id, allow_cancel, max_bytes, max_message_bytes, limits)`

**戻り値** `GenerationProviderSubmitResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2723) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L63)

## restore_generation_provider_checkpoint

[EN](../../../../en/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [ES](../../../../es/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#restore_generation_provider_checkpoint)

**使う場面**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

共同プロバイダーチェックポイントで元のメッセージやアーカイブを復元してリクエストします。

~~~python
restore_generation_provider_checkpoint(service_namespace: str, source: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCheckpoint
~~~

**呼び出し方** `restore_generation_provider_checkpoint(service_namespace, source, max_bytes, max_message_bytes, limits)`

**戻り値** `GenerationProviderCheckpoint`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2483) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L150)

## RhythmCandidate

[EN](../../../../en/sdk/reference/python/generation.md#rhythmcandidate) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmcandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmcandidate)

**使う場面**　適用前にドラムの位置と音色を確認したい。

**得られるもの**　生成候補の開始・長さ・Sound Slot IDを確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
RhythmCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `request_id: str` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: tuple[RhythmGeneratedNote, ...]` | — |

**この型を使う操作** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L76)

## RhythmCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#rhythmcoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmcoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmcoreoutput)

**使う場面**　ドラムの変更前後と照合結果を確認したい。

**得られるもの**　原本、変更したCore、検査結果、照合済み候補を得る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
RhythmCoreOutput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: RhythmCandidate` | — |

**この型を使う操作** [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L84)

## RhythmGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgeneratednote)

**使う場面**　適用前にドラムの位置と音色を確認したい。

**得られるもの**　生成候補の開始・長さ・Sound Slot IDを確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
RhythmGeneratedNote
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `sound_slot_id: str` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | バイトの識別情報を、他の資料と照合しやすい辞書に変換する。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L61)

## RhythmGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgenerationcontext)

**使う場面**　外部Providerにリズムの範囲と音色を伝えたい。

**得られるもの**　元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
RhythmGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `kit_id: str` | — |
| `slot_ids: tuple[str, str, str]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L30)

## RhythmGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgenerationrequest)

**使う場面**　ドラムのクリップ、小節、キットと音色を指定したい。

**得られるもの**　トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
RhythmGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `kit_id: str` | — |
| `kick_slot_id: str` | — |
| `snare_slot_id: str` | — |
| `hat_slot_id: str` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**この型を使う操作** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L16)

## RhythmHit

[EN](../../../../en/sdk/reference/python/generation.md#rhythmhit) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmhit) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmhit)

**使う場面**　別の生成器でキットの発音位置を選びたい。

**得られるもの**　各発音の八分音符位置とスロットのインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

八分音符位置と、指定された3つの役割からスロット番号を選びます。

~~~python
RhythmHit
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `step: int` | — |
| `slot_index: int` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L44)

## RhythmProvider

[EN](../../../../en/sdk/reference/python/generation.md#rhythmprovider) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmprovider)

**使う場面**　別の生成器でキットの発音位置を選びたい。

**得られるもの**　各発音の八分音符位置とスロットのインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
RhythmProvider = Callable[[RhythmGenerationContext], RhythmProviderResult]
~~~

**この型を使う操作** [generate_rhythm](generation.md#generate_rhythm)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L57)

## RhythmProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#rhythmproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmproviderresult)

**使う場面**　別の生成器でキットの発音位置を選びたい。

**得られるもの**　各発音の八分音符位置とスロットのインデックスを返す。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
RhythmProviderResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `hits: tuple[RhythmHit, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L51)

## save_generation_provider_checkpoint

[EN](../../../../en/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [ES](../../../../es/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#save_generation_provider_checkpoint)

**使う場面**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

1 完全なプロバイダーチェックポイントを有効にし、原子的に公開します。

~~~python
save_generation_provider_checkpoint(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, ledger: GenerationSubmissionLedger, jobs: tuple[GenerationProviderJob, ...], max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> EfficientCheckpointWrite
~~~

**呼び出し方** `save_generation_provider_checkpoint(storage, storage_key, expected_revision, ledger, jobs, max_bytes, max_message_bytes, limits)`

**戻り値** `EfficientCheckpointWrite`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2531) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L154)

## validate_baseline_active_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#validate_baseline_active_generation_context)

**使う場面**　プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。

**得られるもの**　有効なContextの照合結果と、問題が見つかった箇所を確認できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

選択したアクティブなコンテキストを、交換の要請を必要とせずに確認します。

~~~python
validate_baseline_active_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**呼び出し方** `validate_baseline_active_generation_context(source, limits, snapshot_limits)`

**戻り値** `BaselineActiveGenerationContextValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L961)

## validate_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#validate_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#validate_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#validate_generation_candidate)

**使う場面**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

地元の診断を報告し、候補者とそのオリジナルの証拠を保有する。

~~~python
validate_generation_candidate(binding: GenerationCandidateBinding) -> tuple[GenerationCandidateDiagnostic, ...]
~~~

**呼び出し方** `validate_generation_candidate(binding)`

**戻り値** `tuple[GenerationCandidateDiagnostic, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1404) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_generation_exchange.py#L50)

## verify_draft_candidate_render_replacement

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement)

**使う場面**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

ノートのみ候補者を受け入れることなく、独立して供給された代替リンクをチェックします。

~~~python
verify_draft_candidate_render_replacement(source: bytes | bytearray, source_limits: OstfpLimits, candidate: bytes | bytearray, candidate_limits: OstfpLimits, proposed_score: bytes | bytearray, previous_render_id: str, replacement_render_id: str) -> DraftCandidateRenderReplacementVerification
~~~

**呼び出し方** `verify_draft_candidate_render_replacement(source, source_limits, candidate, candidate_limits, proposed_score, previous_render_id, replacement_render_id)`

**戻り値** `DraftCandidateRenderReplacementVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_draft_generation_note_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_note_scope)

**使う場面**　部分アレンジが許可した範囲だけを変更したか採用前に確認したい。

**得られるもの**　ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

正確な結果検証後、スコアのみの違いを確認します。

~~~python
verify_draft_generation_note_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方** `verify_draft_generation_note_scope(base, output, limits, request, outcome, max_document_bytes)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_generation_outcome

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_outcome)

**使う場面**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

応募者を申請または採用せずに受領結果を確認する。

~~~python
verify_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> DraftGenerationOutcomeVerification
~~~

**呼び出し方** `verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)`

**戻り値** `DraftGenerationOutcomeVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1522)

## verify_draft_generation_package_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_package_scope)

**使う場面**　部分アレンジが許可した範囲だけを変更したか採用前に確認したい。

**得られるもの**　ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

限られたパッケージデルタを確認し、正確な依存性消化更新プログラムを含む。

~~~python
verify_draft_generation_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方** `verify_draft_generation_package_scope(base, output, limits, request, outcome, max_document_bytes)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1545)

## verify_draft_generation_request

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_request) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_request) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_request)

**使う場面**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

供給されたコンテキストとZIPで外部生成リクエストを確認します。

~~~python
verify_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, request: bytes | bytearray, max_document_bytes: int) -> DraftGenerationRequestVerification
~~~

**呼び出し方** `verify_draft_generation_request(source, limits, context, request, max_document_bytes)`

**戻り値** `DraftGenerationRequestVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1247)

## verify_draft_render_replacement_package_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope)

**使う場面**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [制作](../../../../../OVERVIEW.ja.md#production)

単一の代替レンダーパッケージデルタと正確な結合生産結果を確認します。

~~~python
verify_draft_render_replacement_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**呼び出し方** `verify_draft_render_replacement_package_scope(base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_generation_request_member

[EN](../../../../en/sdk/reference/python/generation.md#verify_generation_request_member) · [ES](../../../../es/sdk/reference/python/generation.md#verify_generation_request_member) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_generation_request_member)

**使う場面**　別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい。

**得られるもの**　明示したメンバーパスでRequestのバイトを照合できる。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation)

正確なリクエストバイトを呼び出しによって選択されたパッケージメンバーパスでコロボラする。

~~~python
verify_generation_request_member(artifact: GenerationProjectArtifactInspection, path: str, request_sha256: object, request_byte_length: object) -> ByteSequence
~~~

**呼び出し方** `verify_generation_request_member(artifact, path, request_sha256, request_byte_length)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
