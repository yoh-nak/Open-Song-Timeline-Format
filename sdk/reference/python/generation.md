# Python · Track generation inputs, candidates and adoption

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/generation.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/generation.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/generation.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/generation.md)

生成の入力・候補・採用を追う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](#adopt_draft_dsp_fallback_replacement) | DSPの代替レンダーを用いる生成候補を採用したい | 代替素材とその結び付きを確認して、対応する採用処理を進められる。 |
| [adopt_draft_generation_candidate](#adopt_draft_generation_candidate) | 確認した生成候補をプロジェクトに採用したい | 採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。 |
| [adopt_draft_render_replacement_candidate](#adopt_draft_render_replacement_candidate) | 古いレンダーを検査済み候補に差し替えたい | 対応するレンダー交換の採用状態を得られる。 |
| [AiConnectionManager](#aiconnectionmanager) | DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい | 接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。 |
| [attach_baseline_generation_context](#attach_baseline_generation_context) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [author_baseline_generation_context](#author_baseline_generation_context) | 5.4の生成サービスに、今回の入力曲を明示したい | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [author_draft_generation_candidate](#author_draft_generation_candidate) | AIが出した編曲案を、比較や採用のための候補として渡したい | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [author_draft_generation_outcome](#author_draft_generation_outcome) | 生成依頼の結果としてどの候補が返ったか記録したい | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [author_draft_generation_request](#author_draft_generation_request) | ある曲への生成依頼を作り、受信側で元の曲を照合したい | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [BaselineActiveGenerationContextDiagnostic](#baselineactivegenerationcontextdiagnostic) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineActiveGenerationContextValidation](#baselineactivegenerationcontextvalidation) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [BaselineGenerationContext](#baselinegenerationcontext) | 5.4の生成サービスに、今回の入力曲を明示したい | 指定した楽曲スナップショットに結び付くContext文書を作成できる。 |
| [BaselineGenerationContextAttachment](#baselinegenerationcontextattachment) | 作成した5.4生成Contextをプロジェクトと一緒に渡したい | 指定Contextを含むパッケージを得て、他のアプリで読み直せる。 |
| [BassCandidate](#basscandidate) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassCoreOutput](#basscoreoutput) | ベースを反映したCoreと原本を検査したい | 原本、変更後のCore、検査結果、照合済み候補を得る。 |
| [BassGeneratedNote](#bassgeneratednote) | 曲に入れる前にベースの位置と音高を確認したい | クリップ内Tickの位置・長さとMIDI音高を確認できる。 |
| [BassGenerationContext](#bassgenerationcontext) | 外部Providerに選べるベース音を渡したい | 元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。 |
| [BassGenerationRequest](#bassgenerationrequest) | ベースを入れる位置とルート音を指定したい | 既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。 |
| [BassProvider](#bassprovider) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [BassProviderResult](#bassproviderresult) | 3つのベース音を外部の生成器で選びたい | 生成器を識別し、各枠のルートか第5音を表すインデックスを返す。 |
| [CandidateGenerationInput](#candidategenerationinput) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [CandidateRenderDependency](#candidaterenderdependency) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [commit_generation_provider_candidate](#commit_generation_provider_candidate) | サービスから返す生成候補をジョブに記録したい | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [commit_generation_provider_job_state](#commit_generation_provider_job_state) | 生成サービスで進捗や終了状態を確定したい | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [commit_generation_provider_submit](#commit_generation_provider_submit) | 生成サービス側で受け付けた依頼を記録したい | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [compare_candidate_frame_duration_limit](#compare_candidate_frame_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compare_candidate_source_duration_limit](#compare_candidate_source_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [compare_draft_visit_duration_limit](#compare_draft_visit_duration_limit) | 長さ制限のある生成依頼に演奏区間が収まるか調べたい | 対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。 |
| [correlate_generation_candidate](#correlate_generation_candidate) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [correlate_generation_offer](#correlate_generation_offer) | あるサービスの提示条件が依頼内容と対応するか確かめたい | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [create_generation_exchange_ai_adapter](#create_generation_exchange_ai_adapter) | 共通AI接続から承認済みのGeneration Exchange依頼を送りたい | 固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。 |
| [DraftAdoptionCheckpoint](#draftadoptioncheckpoint) | 生成候補の採用を、元の状態から追跡したい | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [DraftCandidateRenderDependencies](#draftcandidaterenderdependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [DraftCandidateRenderReplacementVerification](#draftcandidaterenderreplacementverification) | 提案されたレンダー差し替えの影響を採用前に点検したい | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | 差し替えた候補のレポートを再発行できない原因を調べたい | 再発行を妨げたエラーを呼び出し側で区別して扱える。 |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | AIが出した編曲案を、比較や採用のための候補として渡したい | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationCandidate](#draftgenerationcandidate) | AIが出した編曲案を、比較や採用のための候補として渡したい | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [DraftGenerationOutcomeVerification](#draftgenerationoutcomeverification) | 生成依頼の結果としてどの候補が返ったか記録したい | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [DraftGenerationRequestVerification](#draftgenerationrequestverification) | ある曲への生成依頼を作り、受信側で元の曲を照合したい | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [generate_bass](#generate_bass) | 選んだクリップに1小節のベースを提案したい | 指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。 |
| [generate_harmony](#generate_harmony) | 空いている4小節にオフラインでコード進行を提案したい | 明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。 |
| [generate_melody](#generate_melody) | 既存の空のクリップに1小節分のメロディーを提案したい | 指定したコードと音域から四分音符4つの候補を受け取る。 |
| [generate_phrase](#generate_phrase) | 1小節に3パートをまとめて提案したい | 同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。 |
| [generate_rhythm](#generate_rhythm) | 選んだドラムキットで1小節のビートを作りたい | キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。 |
| [GenerationCancellationReply](#generationcancellationreply) | 生成ジョブの状態照会や中止要求に対応したい | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [GenerationCandidateBinding](#generationcandidatebinding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [GenerationCandidateCorrelation](#generationcandidatecorrelation) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | 生成の失敗や候補の問題を画面に表示したい | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationCapabilities](#generationcapabilities) | どの生成サービスへ依頼を送れるか判断したい | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [GenerationClientJob](#generationclientjob) | クライアントまたは生成サービスでジョブを追跡したい | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationDiagnosticNotice](#generationdiagnosticnotice) | 生成の失敗や候補の問題を画面に表示したい | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [GenerationJobHistory](#generationjobhistory) | ジョブでいつどの状態に移ったかを調べたい | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [GenerationJobProgress](#generationjobprogress) | 長い生成処理の進み具合を利用者に表示したい | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationJobSnapshot](#generationjobsnapshot) | 長い生成処理の進み具合を利用者に表示したい | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationJobUpdate](#generationjobupdate) | 長い生成処理の進み具合を利用者に表示したい | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [GenerationOfferCorrelation](#generationoffercorrelation) | あるサービスの提示条件が依頼内容と対応するか確かめたい | 依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。 |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | 生成交換で参照されたプロジェクト資料を確認したい | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [GenerationProviderCandidateResult](#generationprovidercandidateresult) | サービスから返す生成候補をジョブに記録したい | 確定結果を取得し、依頼と結び付いた候補として受け渡せる。 |
| [GenerationProviderCheckpoint](#generationprovidercheckpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [GenerationProviderJob](#generationproviderjob) | クライアントまたは生成サービスでジョブを追跡したい | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [GenerationProviderJobStateResult](#generationproviderjobstateresult) | 生成サービスで進捗や終了状態を確定したい | 状態更新の確定結果を取得し、後続の照会に利用できる。 |
| [GenerationProviderSubmitResult](#generationprovidersubmitresult) | 生成サービス側で受け付けた依頼を記録したい | 受付の確定結果を取得し、その後のジョブ照会に引き継げる。 |
| [GenerationStatusReply](#generationstatusreply) | 生成ジョブの状態照会や中止要求に対応したい | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [GenerationSubmission](#generationsubmission) | 送信済みの生成依頼が何を参照しているか確認したい | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [GenerationSubmissionDecision](#generationsubmissiondecision) | 同じ生成依頼が再送された場合に受付の扱いを決めたい | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [GenerationSubmissionLedger](#generationsubmissionledger) | 同じ生成依頼が再送された場合に受付の扱いを決めたい | 受付履歴と判定から、新規の送信と以前の送信を対応付けられる。 |
| [GenerationSubmitBinding](#generationsubmitbinding) | 送信済みの生成依頼が何を参照しているか確認したい | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [HarmonyCandidate](#harmonycandidate) | 曲を変える前に提案コードを確認したい | 明示された元スコアと依頼に対応するコード候補を取得する。 |
| [HarmonyCoreOutput](#harmonycoreoutput) | 変更前と変更後のスコアを確認したい | 元のバイト、和声追加後のバイト、読込結果と候補を取得する。 |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | 候補のコード名と保存される位置を表示したい | Core形式と同じID、開始位置、長さ、ルートと音程を読む。 |
| [HarmonyGenerationContext](#harmonygenerationcontext) | Providerが依頼された調と拍子、小節位置、終止形を確認したい | 元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。 |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | 生成する調、開始位置、保護区間と終止形を指定したい | 長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。 |
| [HarmonyProvider](#harmonyprovider) | 音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい | 共通の入力から4小節の度数候補を返す関数を差し替えられる。 |
| [HarmonyProviderResult](#harmonyproviderresult) | 候補を作ったエンジンとコードの度数を示したい | エンジンID・版・小節順の4つの度数を渡す。 |
| [initialize_draft_adoption](#initialize_draft_adoption) | 生成候補の採用を、元の状態から追跡したい | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [inspect_candidate_generation_input](#inspect_candidate_generation_input) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspect_draft_candidate_render_dependencies](#inspect_draft_candidate_render_dependencies) | 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい | 候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。 |
| [inspect_edition_generation_context](#inspect_edition_generation_context) | 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい | 指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。 |
| [inspect_generation_cancellation_reply](#inspect_generation_cancellation_reply) | 生成ジョブの状態照会や中止要求に対応したい | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspect_generation_candidate_binding](#inspect_generation_candidate_binding) | 受け取った編曲候補が、依頼していたジョブから来たものか知りたい | 候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。 |
| [inspect_generation_capabilities](#inspect_generation_capabilities) | どの生成サービスへ依頼を送れるか判断したい | プロバイダーが宣言した機能と対応条件を読み取れる。 |
| [inspect_generation_client_job](#inspect_generation_client_job) | クライアントまたは生成サービスでジョブを追跡したい | 依頼とジョブの対応を保ち、状態や返信を一貫して扱える。 |
| [inspect_generation_diagnostic](#inspect_generation_diagnostic) | 生成の失敗や候補の問題を画面に表示したい | 通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。 |
| [inspect_generation_job_history](#inspect_generation_job_history) | ジョブでいつどの状態に移ったかを調べたい | 記録された遷移をたどり、途中の更新や終了結果を追跡できる。 |
| [inspect_generation_job_state](#inspect_generation_job_state) | 長い生成処理の進み具合を利用者に表示したい | ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。 |
| [inspect_generation_project_artifact](#inspect_generation_project_artifact) | 生成交換で参照されたプロジェクト資料を確認したい | 与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。 |
| [inspect_generation_status_reply](#inspect_generation_status_reply) | 生成ジョブの状態照会や中止要求に対応したい | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [inspect_generation_submission](#inspect_generation_submission) | 送信済みの生成依頼が何を参照しているか確認したい | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
| [inspect_generation_submit_binding](#inspect_generation_submit_binding) | 送信済みの生成依頼が何を参照しているか確認したい | 提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。 |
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
| [MusicalSnapshotProjection](#musicalsnapshotprojection) | AIへ現在の制作状態から楽曲部分を渡したい | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [PhraseCandidate](#phrasecandidate) | 反映する前に3つの提案を比べたい | 元のCoreの識別と、パートごとの候補を確認できる。 |
| [PhraseCoreOutput](#phrasecoreoutput) | 一括反映したCoreと元のデータを確認したい | 保存用のCore、原本、検査結果と照合済みのPhraseを得る。 |
| [PhraseGenerationRequest](#phrasegenerationrequest) | 同じ小節の3パートの生成対象を設定したい | 異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。 |
| [PhraseProviders](#phraseproviders) | 1パートだけ生成器を差し替えたい | 必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。 |
| [project_ostfp_musical_snapshot](#project_ostfp_musical_snapshot) | AIへ現在の制作状態から楽曲部分を渡したい | 譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。 |
| [read_draft_adoption](#read_draft_adoption) | 生成候補の採用を、元の状態から追跡したい | 採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。 |
| [read_generation_provider_submission](#read_generation_provider_submission) | 提供元が受理した後に失われた生成依頼の応答を確認したい | 認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。 |
| [respond_generation_provider_job](#respond_generation_provider_job) | 生成ジョブの状態照会や中止要求に対応したい | サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。 |
| [restore_generation_provider_checkpoint](#restore_generation_provider_checkpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [RhythmCandidate](#rhythmcandidate) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmCoreOutput](#rhythmcoreoutput) | ドラムの変更前後と照合結果を確認したい | 原本、変更したCore、検査結果、照合済み候補を得る。 |
| [RhythmGeneratedNote](#rhythmgeneratednote) | 適用前にドラムの位置と音色を確認したい | 生成候補の開始・長さ・Sound Slot IDを確認できる。 |
| [RhythmGenerationContext](#rhythmgenerationcontext) | 外部Providerにリズムの範囲と音色を伝えたい | 元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。 |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | ドラムのクリップ、小節、キットと音色を指定したい | トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。 |
| [RhythmHit](#rhythmhit) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProvider](#rhythmprovider) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [RhythmProviderResult](#rhythmproviderresult) | 別の生成器でキットの発音位置を選びたい | 各発音の八分音符位置とスロットのインデックスを返す。 |
| [save_generation_provider_checkpoint](#save_generation_provider_checkpoint) | 生成サービスの停止後に受付状態やジョブを引き継ぎたい | チェックポイントを保存し、再開時にサービスの記録を復元できる。 |
| [validate_baseline_active_generation_context](#validate_baseline_active_generation_context) | プロジェクトに保存された生成Contextが今の曲に対応するか確認したい | 有効なContextの照合結果と、問題が見つかった箇所を確認できる。 |
| [validate_generation_candidate](#validate_generation_candidate) | AIが出した編曲案を、比較や採用のための候補として渡したい | 候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。 |
| [verify_draft_candidate_render_replacement](#verify_draft_candidate_render_replacement) | 提案されたレンダー差し替えの影響を採用前に点検したい | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_draft_generation_note_scope](#verify_draft_generation_note_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verify_draft_generation_outcome](#verify_draft_generation_outcome) | 生成依頼の結果としてどの候補が返ったか記録したい | Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。 |
| [verify_draft_generation_package_scope](#verify_draft_generation_package_scope) | 部分アレンジが許可した範囲だけを変更したか採用前に確認したい | ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。 |
| [verify_draft_generation_request](#verify_draft_generation_request) | ある曲への生成依頼を作り、受信側で元の曲を照合したい | 作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。 |
| [verify_draft_render_replacement_package_scope](#verify_draft_render_replacement_package_scope) | 提案されたレンダー差し替えの影響を採用前に点検したい | 対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。 |
| [verify_generation_request_member](#verify_generation_request_member) | 別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい | 明示したメンバーパスでRequestのバイトを照合できる。 |

## adopt_draft_dsp_fallback_replacement

**使う場面 / When to use**　DSPの代替レンダーを用いる生成候補を採用したい。

**得られるもの / Outcome**　代替素材とその結び付きを確認して、対応する採用処理を進められる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Expression & DSP](../../../docs/OVERVIEW.md#sound)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

~~~python
adopt_draft_dsp_fallback_replacement(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `adopt_draft_dsp_fallback_replacement(storage, namespace, max_bytes, adoption_id, source, expected, candidate, limits, alternative_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adopt_draft_generation_candidate

**使う場面 / When to use**　確認した生成候補をプロジェクトに採用したい。

**得られるもの / Outcome**　採用条件を照合し、採用後の状態を得られる。候補を検査するだけなら検証操作を使う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
adopt_draft_generation_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `adopt_draft_generation_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft_adoption_replay.py#L25)

## adopt_draft_render_replacement_candidate

**使う場面 / When to use**　古いレンダーを検査済み候補に差し替えたい。

**得られるもの / Outcome**　対応するレンダー交換の採用状態を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

Explicit adoption for a package with a verified single-Render replacement.

~~~python
adopt_draft_render_replacement_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `adopt_draft_render_replacement_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1516)

## AiConnectionManager

**使う場面 / When to use**　DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい。

**得られるもの / Outcome**　接続元・提供元・送信範囲を照合し、切断後の古い応答や二重送信を防ぐ。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [DAW extensions](../../../docs/OVERVIEW.md#daw-extensions)

Manage authorized AI connections in one application event loop.

~~~python
AiConnectionManager
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self) -> None` | — |
| `connect(self, grant: _Grant, transport: _Transport) -> str` | 認可済みの提供元と利用範囲を登録し、呼び出し元専用の接続IDを取得する。 Register an authorized grant and an adapter bound to its provider. |
| `disconnect(self, client_id: str, connection_id: str) -> None` | Revoke the connection immediately. Provider jobs may continue. |
| `submit(self, client_id: str, connection_id: str, request: _Request, record_attempt: Callable[[_Attempt], Awaitable[bool]] \| None=None) -> _Job` | 承認済みのデータだけを送り、応答したジョブの状態を確認する。 Send immutable bytes whose disclosure the application has approved. |
| `resume(self, client_id: str, connection_id: str, request: _Request, retained: _Attempt) -> _Job` | Recover a journaled request on a newly authorized connection without sending a Submit. |
| `status(self, client_id: str, connection_id: str, request_id: str) -> _Job` | 同じ依頼と提供元の仕事を照会し、新たな生成を開始せずに状態を確認する。 Check the recorded request through the same authorized provider route. |
| `cancel(self, client_id: str, connection_id: str, request_id: str) -> _Job` | 提供元に取り消しを依頼し、結果が確認できたかを判別する。 Request cancellation. Only provider state 'cancelled' confirms it. |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_ai_connection.py#L80) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manage-a-shared-ai-connection)

## attach_baseline_generation_context

**使う場面 / When to use**　作成した5.4生成Contextをプロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定Contextを含むパッケージを得て、他のアプリで読み直せる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~python
attach_baseline_generation_context(parent_source: bytes | bytearray, parent_limits: OstfpLimits, snapshot_source: bytes | bytearray, snapshot_limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int, document_path: str, snapshot_path: str, asset_id: str) -> BaselineGenerationContextAttachment
~~~

**呼び出し方 / Call** `attach_baseline_generation_context(parent_source, parent_limits, snapshot_source, snapshot_limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes, document_path=document_path, snapshot_path=snapshot_path, asset_id=asset_id)`

**戻り値 / Returns** `BaselineGenerationContextAttachment`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## author_baseline_generation_context

**使う場面 / When to use**　5.4の生成サービスに、今回の入力曲を明示したい。

**得られるもの / Outcome**　指定した楽曲スナップショットに結び付くContext文書を作成できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~python
author_baseline_generation_context(source: bytes | bytearray, limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int) -> BaselineGenerationContext
~~~

**呼び出し方 / Call** `author_baseline_generation_context(source, limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes)`

**戻り値 / Returns** `BaselineGenerationContext`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_generation_candidate

**使う場面 / When to use**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの / Outcome**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~python
author_draft_generation_candidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, proposed_score: bytes | bytearray, *, context_id: str, outcome_id: str, max_document_bytes: int, evidence_ids: dict[str, str] | None=None, archive_expression_reports: tuple[str, ...]=()) -> DraftGenerationCandidate
~~~

**呼び出し方 / Call** `author_draft_generation_candidate(base, limits, request, proposed_score, context_id=context_id, outcome_id=outcome_id, max_document_bytes=max_document_bytes, evidence_ids=evidence_ids, archive_expression_reports=archive_expression_reports)`

**戻り値 / Returns** `DraftGenerationCandidate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1386)

## author_draft_generation_outcome

**使う場面 / When to use**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの / Outcome**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Bind a verified request to a distinct output project and context.

~~~python
author_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, max_document_bytes: int, identifier: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `author_draft_generation_outcome(base, output, limits, request, max_document_bytes, identifier)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1616)

## author_draft_generation_request

**使う場面 / When to use**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの / Outcome**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Bind a single Track and Score Tick interval to exact context bytes.

~~~python
author_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `author_draft_generation_request(source, limits, context, max_document_bytes, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1438)

## BaselineActiveGenerationContextDiagnostic

**使う場面 / When to use**　プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。

**得られるもの / Outcome**　有効なContextの照合結果と、問題が見つかった箇所を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
BaselineActiveGenerationContextDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476)

## BaselineActiveGenerationContextValidation

**使う場面 / When to use**　プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。

**得られるもの / Outcome**　有効なContextの照合結果と、問題が見つかった箇所を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
BaselineActiveGenerationContextValidation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `status: str` | — |
| `diagnostics: tuple[BaselineActiveGenerationContextDiagnostic, ...]` | — |
| `document_path: str \| None` | — |
| `context_id: str \| None` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) · [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484)

## BaselineGenerationContext

**使う場面 / When to use**　5.4の生成サービスに、今回の入力曲を明示したい。

**得られるもの / Outcome**　指定した楽曲スナップショットに結び付くContext文書を作成できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
BaselineGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot: ByteSequence` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**この型を使う操作 / Used by** [author_baseline_generation_context](generation.md#author_baseline_generation_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384)

## BaselineGenerationContextAttachment

**使う場面 / When to use**　作成した5.4生成Contextをプロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定Contextを含むパッケージを得て、他のアプリで読み直せる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
BaselineGenerationContextAttachment
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**この型を使う操作 / Used by** [attach_baseline_generation_context](generation.md#attach_baseline_generation_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420)

## BassCandidate

**使う場面 / When to use**　曲に入れる前にベースの位置と音高を確認したい。

**得られるもの / Outcome**　クリップ内Tickの位置・長さとMIDI音高を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
BassCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `request_id: str` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: tuple[BassGeneratedNote, ...]` | — |

**この型を使う操作 / Used by** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L56)

## BassCoreOutput

**使う場面 / When to use**　ベースを反映したCoreと原本を検査したい。

**得られるもの / Outcome**　原本、変更後のCore、検査結果、照合済み候補を得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
BassCoreOutput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: BassCandidate` | — |

**この型を使う操作 / Used by** [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L64)

## BassGeneratedNote

**使う場面 / When to use**　曲に入れる前にベースの位置と音高を確認したい。

**得られるもの / Outcome**　クリップ内Tickの位置・長さとMIDI音高を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

A Note with a Clip-local start and duration in ticks.

~~~python
BassGeneratedNote
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L51)

## BassGenerationContext

**使う場面 / When to use**　外部Providerに選べるベース音を渡したい。

**得られるもの / Outcome**　元スコアの識別と、ルート・第5音の音高、小節、クリップ位置、PPQを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
BassGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L27)

## BassGenerationRequest

**使う場面 / When to use**　ベースを入れる位置とルート音を指定したい。

**得られるもの / Outcome**　既存トラック、空のクリップ、小節の開始、MIDIのルート音を指定する。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
BassGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**この型を使う操作 / Used by** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L16)

## BassProvider

**使う場面 / When to use**　3つのベース音を外部の生成器で選びたい。

**得られるもの / Outcome**　生成器を識別し、各枠のルートか第5音を表すインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
BassProvider = Callable[[BassGenerationContext], BassProviderResult]
~~~

**この型を使う操作 / Used by** [generate_bass](generation.md#generate_bass)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L47)

## BassProviderResult

**使う場面 / When to use**　3つのベース音を外部の生成器で選びたい。

**得られるもの / Outcome**　生成器を識別し、各枠のルートか第5音を表すインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
BassProviderResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L41)

## CandidateGenerationInput

**使う場面 / When to use**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの / Outcome**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
CandidateGenerationInput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `project: OstfpInspection` | — |
| `context_id: str` | — |
| `context_path: str` | — |
| `context: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `context_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L32)

## CandidateRenderDependency

**使う場面 / When to use**　生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。

**得られるもの / Outcome**　候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

~~~python
CandidateRenderDependency
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `previous_score_sha256: str` | — |
| `candidate_score_sha256: str` | — |
| `output_asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L363)

## commit_generation_provider_candidate

**使う場面 / When to use**　サービスから返す生成候補をジョブに記録したい。

**得られるもの / Outcome**　確定結果を取得し、依頼と結び付いた候補として受け渡せる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Commit a verified candidate and its next running Job State as one revision.

~~~python
commit_generation_provider_candidate(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, publication: bytes | bytearray, result_project: bytes | bytearray, state_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCandidateResult
~~~

**呼び出し方 / Call** `commit_generation_provider_candidate(storage, storage_key, expected_revision, service_namespace, requester, job_id, publication, result_project, state_message_id, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderCandidateResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2657) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## commit_generation_provider_job_state

**使う場面 / When to use**　生成サービスで進捗や終了状態を確定したい。

**得られるもの / Outcome**　状態更新の確定結果を取得し、後続の照会に利用できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Commit a trusted worker update. Publication and cancellation use their dedicated operations.

~~~python
commit_generation_provider_job_state(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, message: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderJobStateResult
~~~

**呼び出し方 / Call** `commit_generation_provider_job_state(storage, storage_key, expected_revision, service_namespace, requester, job_id, message, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderJobStateResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2813) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation_ai.py#L142)

## commit_generation_provider_submit

**使う場面 / When to use**　生成サービス側で受け付けた依頼を記録したい。

**得られるもの / Outcome**　受付の確定結果を取得し、その後のジョブ照会に引き継げる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Commit an approved Submit before exposing its acceptance or replay response.

~~~python
commit_generation_provider_submit(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, service_namespace: str, requester: str, submit: GenerationSubmitBinding, request_path: str, proposed_job_id: str, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**呼び出し方 / Call** `commit_generation_provider_submit(storage, storage_key, expected_revision, service_namespace, requester, submit, request_path, proposed_job_id, response_message_id, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderSubmitResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2595) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation_ai.py#L58)

## compare_candidate_frame_duration_limit

**使う場面 / When to use**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの / Outcome**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Compare Source Frames of bound PCM audio with a literal decimal Offer limit.

~~~python
compare_candidate_frame_duration_limit(archive: bytes | bytearray, limits: OstfpLimits, offer: bytes | bytearray, max_document_bytes: int, *, asset_id: str, start_frame: int, frame_count: int) -> str
~~~

**呼び出し方 / Call** `compare_candidate_frame_duration_limit(archive, limits, offer, max_document_bytes, asset_id=asset_id, start_frame=start_frame, frame_count=frame_count)`

**戻り値 / Returns** `str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1851) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L522)

## compare_candidate_source_duration_limit

**使う場面 / When to use**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの / Outcome**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

~~~python
compare_candidate_source_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, start_tick: int, duration_ticks: int) -> str
~~~

**呼び出し方 / Call** `compare_candidate_source_duration_limit(score, offer, max_document_bytes, start_tick=start_tick, duration_ticks=duration_ticks)`

**戻り値 / Returns** `str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L476)

## compare_draft_visit_duration_limit

**使う場面 / When to use**　長さ制限のある生成依頼に演奏区間が収まるか調べたい。

**得られるもの / Outcome**　対応する時間軸のフレーム・元譜面区間・演奏Visitの長さを制限と照合できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

~~~python
compare_draft_visit_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, performance_plan_id: str, visit_id: str, start_tick: int, duration_ticks: int) -> str
~~~

**呼び出し方 / Call** `compare_draft_visit_duration_limit(score, offer, max_document_bytes, performance_plan_id=performance_plan_id, visit_id=visit_id, start_tick=start_tick, duration_ticks=duration_ticks)`

**戻り値 / Returns** `str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1869) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L479)

## correlate_generation_candidate

**使う場面 / When to use**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの / Outcome**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~python
correlate_generation_candidate(candidate: GenerationCandidateBinding, job: GenerationJobSnapshot, prior: GenerationCandidateBinding | None=None) -> GenerationCandidateCorrelation
~~~

**呼び出し方 / Call** `correlate_generation_candidate(candidate, job, prior)`

**戻り値 / Returns** `GenerationCandidateCorrelation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2298) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L51)

## correlate_generation_offer

**使う場面 / When to use**　あるサービスの提示条件が依頼内容と対応するか確かめたい。

**得られるもの / Outcome**　依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~python
correlate_generation_offer(discovery: GenerationCapabilities, submit: GenerationSubmitBinding) -> GenerationOfferCorrelation
~~~

**呼び出し方 / Call** `correlate_generation_offer(discovery, submit)`

**戻り値 / Returns** `GenerationOfferCorrelation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1742) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L42)

## create_generation_exchange_ai_adapter

**使う場面 / When to use**　共通AI接続から承認済みのGeneration Exchange依頼を送りたい。

**得られるもの / Outcome**　固定済みのSubmitを送り、同じ依頼の状態・取消を照合できるアダプターを作る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [DAW extensions](../../../docs/OVERVIEW.md#daw-extensions)

Bind one authorized frozen Generation Exchange 1.1 Submit to an adapter.

~~~python
create_generation_exchange_ai_adapter(binding: GenerationSubmitBinding, scope_id: str, max_message_bytes: int, exchange: Callable[[ByteSequence], Awaitable[ByteSequence]], next_message_id: Callable[[], str], recover_submission: Callable[[ByteSequence], Awaitable[ByteSequence | None]] | None=None) -> _Transport
~~~

**呼び出し方 / Call** `create_generation_exchange_ai_adapter(binding, scope_id, max_message_bytes, exchange, next_message_id, recover_submission)`

**戻り値 / Returns** `_Transport`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_ai_adapter.py#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation_ai.py#L90)

## DraftAdoptionCheckpoint

**使う場面 / When to use**　生成候補の採用を、元の状態から追跡したい。

**得られるもの / Outcome**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
DraftAdoptionCheckpoint
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: str` | — |
| `project: ByteSequence` | — |
| `receipts: tuple[dict[str, object], ...]` | — |

**この型を使う操作 / Used by** [read_draft_adoption](generation.md#read_draft_adoption)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26)

## DraftCandidateRenderDependencies

**使う場面 / When to use**　生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。

**得られるもの / Outcome**　候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

~~~python
DraftCandidateRenderDependencies
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `original_score_identity: ArtifactIdentity` | — |
| `candidate_score_identity: ArtifactIdentity` | — |
| `dependencies: tuple[CandidateRenderDependency, ...]` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L374)

## DraftCandidateRenderReplacementVerification

**使う場面 / When to use**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの / Outcome**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

~~~python
DraftCandidateRenderReplacementVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L417)

## DraftCandidateReportReissueError

**使う場面 / When to use**　差し替えた候補のレポートを再発行できない原因を調べたい。

**得られるもの / Outcome**　再発行を妨げたエラーを呼び出し側で区別して扱える。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
DraftCandidateReportReissueError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, document_path: str, fields: tuple[str, ...]) -> None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

**使う場面 / When to use**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの / Outcome**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
DraftGenerationArtifacts
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `project: bytes \| bytearray` | — |
| `context: bytes \| bytearray` | — |

**この型を使う操作 / Used by** [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) · [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) · [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L127)

## DraftGenerationCandidate

**使う場面 / When to use**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの / Outcome**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
DraftGenerationCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `candidate: ByteSequence` | — |
| `context: ByteSequence` | — |
| `outcome: ByteSequence` | — |
| `verification: dict[str, object]` | — |

**この型を使う操作 / Used by** [author_draft_generation_candidate](generation.md#author_draft_generation_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L355)

## DraftGenerationOutcomeVerification

**使う場面 / When to use**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの / Outcome**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
DraftGenerationOutcomeVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `verified_request: DraftGenerationRequestVerification` | — |
| `output_project: OstfpInspection` | — |

**この型を使う操作 / Used by** [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L161)

## DraftGenerationRequestVerification

**使う場面 / When to use**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの / Outcome**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
DraftGenerationRequestVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**この型を使う操作 / Used by** [verify_draft_generation_request](generation.md#verify_draft_generation_request)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L98)

## generate_bass

**使う場面 / When to use**　選んだクリップに1小節のベースを提案したい。

**得られるもの / Outcome**　指定されたルートとコードの第5音から、二分音符1つと四分音符2つの候補を受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Propose a root and fifth pattern in one empty Bass Clip in a 3/4, 4/4 or 6/8 bar.

~~~python
generate_bass(source: bytes, request: BassGenerationRequest, max_byte_length: int, provider: BassProvider | None=None) -> BassCandidate
~~~

**呼び出し方 / Call** `generate_bass(source, request, max_byte_length, provider)`

**戻り値 / Returns** `BassCandidate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L106) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-bass.py#L21)

## generate_harmony

**使う場面 / When to use**　空いている4小節にオフラインでコード進行を提案したい。

**得られるもの / Outcome**　明示したメジャーキーで4つの和音候補を得る。指定したProviderの候補も同じCore表現になる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Propose four Chords using the built-in offline recipe or a caller's provider.

~~~python
generate_harmony(source: bytes, request: HarmonyGenerationRequest, max_byte_length: int, provider: HarmonyProvider | None=None) -> HarmonyCandidate
~~~

**呼び出し方 / Call** `generate_harmony(source, request, max_byte_length, provider)`

**戻り値 / Returns** `HarmonyCandidate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L229) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.py#L77)

## generate_melody

**使う場面 / When to use**　既存の空のクリップに1小節分のメロディーを提案したい。

**得られるもの / Outcome**　指定したコードと音域から四分音符4つの候補を受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Propose one Note per beat within one empty melodic Clip in a 3/4, 4/4 or 6/8 bar.

~~~python
generate_melody(source: bytes, request: MelodyGenerationRequest, max_byte_length: int, provider: MelodyProvider | None=None) -> MelodyCandidate
~~~

**呼び出し方 / Call** `generate_melody(source, request, max_byte_length, provider)`

**戻り値 / Returns** `MelodyCandidate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L261) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-melody.py#L24)

## generate_phrase

**使う場面 / When to use**　1小節に3パートをまとめて提案したい。

**得られるもの / Outcome**　同じ元Coreに結び付くMelody、Bass、Rhythmの候補を得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Generate Melody, Bass and Rhythm candidates over one shared authored bar.

~~~python
generate_phrase(source: bytes, request: PhraseGenerationRequest, max_byte_length: int, providers: PhraseProviders | None=None) -> PhraseCandidate
~~~

**呼び出し方 / Call** `generate_phrase(source, request, max_byte_length, providers)`

**戻り値 / Returns** `PhraseCandidate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L69) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.py#L108)

## generate_rhythm

**使う場面 / When to use**　選んだドラムキットで1小節のビートを作りたい。

**得られるもの / Outcome**　キック・スネア・ハイハットのSound Slotを指定してノート候補を得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Propose a one-bar Rhythm for three explicit Drum Kit slots.

~~~python
generate_rhythm(source: bytes, request: RhythmGenerationRequest, max_byte_length: int, provider: RhythmProvider | None=None) -> RhythmCandidate
~~~

**呼び出し方 / Call** `generate_rhythm(source, request, max_byte_length, provider)`

**戻り値 / Returns** `RhythmCandidate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L162) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-rhythm.py#L21)

## GenerationCancellationReply

**使う場面 / When to use**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの / Outcome**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationCancellationReply
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original_request: ByteSequence` | — |
| `disposition: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**この型を使う操作 / Used by** [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2212)

## GenerationCandidateBinding

**使う場面 / When to use**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの / Outcome**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationCandidateBinding
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [validate_generation_candidate](generation.md#validate_generation_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336)

## GenerationCandidateCorrelation

**使う場面 / When to use**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの / Outcome**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationCandidateCorrelation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `status: str` | — |
| `candidate: GenerationCandidateBinding` | — |
| `job: GenerationJobSnapshot` | — |

**この型を使う操作 / Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2292)

## GenerationCandidateDiagnostic

**使う場面 / When to use**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの / Outcome**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationCandidateDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: str` | — |
| `severity: str` | — |
| `status: str` | — |
| `output_id: object` | — |
| `requirement_id: object` | — |
| `pointer: str \| None` | — |
| `evidence_index: int \| None` | — |

**この型を使う操作 / Used by** [validate_generation_candidate](generation.md#validate_generation_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1394)

## GenerationCapabilities

**使う場面 / When to use**　どの生成サービスへ依頼を送れるか判断したい。

**得られるもの / Outcome**　プロバイダーが宣言した機能と対応条件を読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationCapabilities
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original_request: ByteSequence` | — |
| `original_reply: ByteSequence` | — |
| `coverage: str` | — |
| `capability_ids: tuple[str, ...]` | — |

**この型を使う操作 / Used by** [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_capabilities](generation.md#inspect_generation_capabilities)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1650)

## GenerationClientJob

**使う場面 / When to use**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの / Outcome**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationClientJob
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `history: GenerationJobHistory` | — |
| `diagnostics: tuple[GenerationDiagnosticNotice, ...]` | — |

**この型を使う操作 / Used by** [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2444)

## GenerationDiagnosticNotice

**使う場面 / When to use**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの / Outcome**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationDiagnosticNotice
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `job_id: str \| None` | — |
| `request_sha256: str \| None` | — |
| `diagnostics: tuple[GenerationWireDiagnostic, ...]` | — |

**この型を使う操作 / Used by** [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2392)

## GenerationJobHistory

**使う場面 / When to use**　ジョブでいつどの状態に移ったかを調べたい。

**得られるもの / Outcome**　記録された遷移をたどり、途中の更新や終了結果を追跡できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationJobHistory
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `current: GenerationJobSnapshot` | — |
| `snapshots: tuple[GenerationJobSnapshot, ...]` | — |
| `candidates: tuple[GenerationCandidateCorrelation, ...]` | — |
| `missing_publication_ids: tuple[str, ...]` | — |

**この型を使う操作 / Used by** [inspect_generation_job_history](generation.md#inspect_generation_job_history)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2325)

## GenerationJobProgress

**使う場面 / When to use**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの / Outcome**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationJobProgress
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `phase_id: str` | — |
| `completed_units: int` | — |
| `total_units: int` | — |
| `unit: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1447)

## GenerationJobSnapshot

**使う場面 / When to use**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの / Outcome**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationJobSnapshot
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1455)

## GenerationJobUpdate

**使う場面 / When to use**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの / Outcome**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationJobUpdate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**この型を使う操作 / Used by** [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1475)

## GenerationOfferCorrelation

**使う場面 / When to use**　あるサービスの提示条件が依頼内容と対応するか確かめたい。

**得られるもの / Outcome**　依頼と能力提示の対応結果を使い、送信先を選ぶ判断ができる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationOfferCorrelation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `capability_id: object` | — |
| `offer_id: object` | — |
| `status: str` | — |
| `findings: tuple[GenerationOfferFinding, ...]` | — |
| `resource_ids: tuple[str, ...]` | — |

**この型を使う操作 / Used by** [correlate_generation_offer](generation.md#correlate_generation_offer)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1665)

## GenerationProjectArtifactInspection

**使う場面 / When to use**　生成交換で参照されたプロジェクト資料を確認したい。

**得られるもの / Outcome**　与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationProjectArtifactInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `project: OstfpInspection` | — |

**この型を使う操作 / Used by** [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) · [verify_generation_request_member](generation.md#verify_generation_request_member)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39)

## GenerationProviderCandidateResult

**使う場面 / When to use**　サービスから返す生成候補をジョブに記録したい。

**得られるもの / Outcome**　確定結果を取得し、依頼と結び付いた候補として受け渡せる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationProviderCandidateResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `publication: ByteSequence \| None` | — |
| `job_state: ByteSequence \| None` | — |

**この型を使う操作 / Used by** [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2649)

## GenerationProviderCheckpoint

**使う場面 / When to use**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの / Outcome**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationProviderCheckpoint
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `ledger: GenerationSubmissionLedger` | — |
| `jobs: tuple[GenerationProviderJob, ...]` | — |

**この型を使う操作 / Used by** [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472)

## GenerationProviderJob

**使う場面 / When to use**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの / Outcome**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationProviderJob
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `requester: str` | — |
| `request_path: str` | — |
| `submit: GenerationSubmitBinding` | — |
| `history: GenerationJobHistory` | — |

**この型を使う操作 / Used by** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2464)

## GenerationProviderJobStateResult

**使う場面 / When to use**　生成サービスで進捗や終了状態を確定したい。

**得られるもの / Outcome**　状態更新の確定結果を取得し、後続の照会に利用できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationProviderJobStateResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `job_state: ByteSequence \| None` | — |

**この型を使う操作 / Used by** [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2806)

## GenerationProviderSubmitResult

**使う場面 / When to use**　生成サービス側で受け付けた依頼を記録したい。

**得られるもの / Outcome**　受付の確定結果を取得し、その後のジョブ照会に引き継げる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationProviderSubmitResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `response: ByteSequence \| None` | — |

**この型を使う操作 / Used by** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [respond_generation_provider_job](generation.md#respond_generation_provider_job)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2588)

## GenerationStatusReply

**使う場面 / When to use**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの / Outcome**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationStatusReply
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original_request: ByteSequence` | — |
| `reply_binding: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**この型を使う操作 / Used by** [inspect_generation_status_reply](generation.md#inspect_generation_status_reply)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2254)

## GenerationSubmission

**使う場面 / When to use**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの / Outcome**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationSubmission
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `disposition: str` | — |
| `job: GenerationJobSnapshot \| None` | — |

**この型を使う操作 / Used by** [inspect_generation_submission](generation.md#inspect_generation_submission)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1468)

## GenerationSubmissionDecision

**使う場面 / When to use**　同じ生成依頼が再送された場合に受付の扱いを決めたい。

**得られるもの / Outcome**　受付履歴と判定から、新規の送信と以前の送信を対応付けられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationSubmissionDecision
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `disposition: str` | — |
| `job_id: str \| None` | — |
| `code: str \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1492)

## GenerationSubmissionLedger

**使う場面 / When to use**　同じ生成依頼が再送された場合に受付の扱いを決めたい。

**得られるもの / Outcome**　受付履歴と判定から、新規の送信と以前の送信を対応付けられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Local ledger for authoritatively approved submissions in one service namespace.

~~~python
GenerationSubmissionLedger
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, service_namespace: str) -> None` | — |
| `service_namespace: str (property)` | — |
| `register(self, requester: str, submit: GenerationSubmitBinding, new_job_id: str) -> GenerationSubmissionDecision` | 認証済み依頼者の生成依頼を登録し、重複受付か新しいジョブかを判定する。 Register an approved Submit for an identity authenticated by the host. |
| `expire(self, job_id: str) -> None` | 指定した生成ジョブを期限切れとして扱う。 |
| `mark_state_lost(self) -> None` | ジョブの保存状態を失ったことを受付台帳に記録する。 |
| `active_job_ids(self) -> tuple[str, ...]` | 受付台帳から現在有効なジョブのIDを列挙する。 |
| `verify_advances_from(self, previous: 'GenerationSubmissionLedger') -> None` | 古い台帳から現在の台帳への変化が履歴と整合するか検証する。 |
| `verify_retained_job(self, requester: str, submit: GenerationSubmitBinding, job_id: str) -> None` | 保存したジョブが依頼者と提出内容に正しく結び付くか確かめる。 |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 |
| `@classmethod restore(cls, service_namespace: str, source: bytes \| bytearray, max_bytes: int) -> 'GenerationSubmissionLedger'` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 |

**この型を使う操作 / Used by** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1498) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## GenerationSubmitBinding

**使う場面 / When to use**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの / Outcome**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
GenerationSubmitBinding
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `request_bytes: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |
| `project: GenerationProjectArtifactInspection` | — |
| `base_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `scope_anchors: tuple[GenerationScopeAnchor, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**この型を使う操作 / Used by** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [correlate_generation_offer](generation.md#correlate_generation_offer) · [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95)

## HarmonyCandidate

**使う場面 / When to use**　曲を変える前に提案コードを確認したい。

**得られるもの / Outcome**　明示された元スコアと依頼に対応するコード候補を取得する。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
HarmonyCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `request_id: str` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: tuple[HarmonyGeneratedChord, ...]` | — |

**この型を使う操作 / Used by** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L80)

## HarmonyCoreOutput

**使う場面 / When to use**　変更前と変更後のスコアを確認したい。

**得られるもの / Outcome**　元のバイト、和声追加後のバイト、読込結果と候補を取得する。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
HarmonyCoreOutput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: HarmonyCandidate` | — |

**この型を使う操作 / Used by** [materialize_harmony_candidate](generation.md#materialize_harmony_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L88)

## HarmonyGeneratedChord

**使う場面 / When to use**　候補のコード名と保存される位置を表示したい。

**得られるもの / Outcome**　Core形式と同じID、開始位置、長さ、ルートと音程を読む。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
HarmonyGeneratedChord
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `label: str` | — |
| `root: tuple[str, int]` | — |
| `intervals: tuple[int, ...]` | — |
| `as_dict(self) -> dict[str, object]` | バイトの識別情報を、他の資料と照合しやすい辞書に変換する。 Return the Core Chord object with its existing JSON field names. |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L65)

## HarmonyGenerationContext

**使う場面 / When to use**　Providerが依頼された調と拍子、小節位置、終止形を確認したい。

**得られるもの / Outcome**　元バイトの識別、調、PPQ、範囲、固定拍子、終止形とシードが渡る。小節長が同じ3/4と6/8を区別できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
HarmonyGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L42)

## HarmonyGenerationRequest

**使う場面 / When to use**　生成する調、開始位置、保護区間と終止形を指定したい。

**得られるもの / Outcome**　長調・自然短音階・和声的短音階から選び、4小節の候補を依頼する。シードで再現可能な進行を選べる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
HarmonyGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `key: str` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |

**この型を使う操作 / Used by** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L31)

## HarmonyProvider

**使う場面 / When to use**　音楽理論エンジンや外部プロバイダーを同じ生成処理で使いたい。

**得られるもの / Outcome**　共通の入力から4小節の度数候補を返す関数を差し替えられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
HarmonyProvider = Callable[[HarmonyGenerationContext], HarmonyProviderResult]
~~~

**この型を使う操作 / Used by** [generate_harmony](generation.md#generate_harmony)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L61) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

**使う場面 / When to use**　候補を作ったエンジンとコードの度数を示したい。

**得られるもの / Outcome**　エンジンID・版・小節順の4つの度数を渡す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
HarmonyProviderResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `degrees: tuple[int, ...]` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L55)

## initialize_draft_adoption

**使う場面 / When to use**　生成候補の採用を、元の状態から追跡したい。

**得られるもの / Outcome**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
initialize_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, project: bytes | bytearray, limits: OstfpLimits, max_bytes: int)
~~~

**呼び出し方 / Call** `initialize_draft_adoption(storage, namespace, project, limits, max_bytes)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1384)

## inspect_candidate_generation_input

**使う場面 / When to use**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの / Outcome**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Inspect the active candidate Generation context and pin the exact package examined.

~~~python
inspect_candidate_generation_input(source: bytes | bytearray, limits: OstfpLimits, context_id: str, expected_archive: ArtifactIdentity | None=None) -> CandidateGenerationInput
~~~

**呼び出し方 / Call** `inspect_candidate_generation_input(source, limits, context_id, expected_archive)`

**戻り値 / Returns** `CandidateGenerationInput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-an-active-generation-input)

## inspect_draft_candidate_render_dependencies

**使う場面 / When to use**　生成したレンダーの採用前に、どの素材や文書に依存するか調べたい。

**得られるもの / Outcome**　候補が参照する依存資料を列挙し、検証時に渡す対象を決められる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

~~~python
inspect_draft_candidate_render_dependencies(source: bytes | bytearray, limits: OstfpLimits, proposed_score: bytes | bytearray) -> DraftCandidateRenderDependencies
~~~

**呼び出し方 / Call** `inspect_draft_candidate_render_dependencies(source, limits, proposed_score)`

**戻り値 / Returns** `DraftCandidateRenderDependencies`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## inspect_edition_generation_context

**使う場面 / When to use**　生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい。

**得られるもの / Outcome**　指定する版の生成Contextや入力の束縛を確認し、参照する楽曲を識別できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Check the exact history-free musical snapshot declared by a full edition Generation document.

~~~python
inspect_edition_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**呼び出し方 / Call** `inspect_edition_generation_context(project, snapshot_limits)`

**戻り値 / Returns** `BaselineActiveGenerationContextValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspect_generation_cancellation_reply

**使う場面 / When to use**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの / Outcome**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

~~~python
inspect_generation_cancellation_reply(cancel_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationCancellationReply
~~~

**呼び出し方 / Call** `inspect_generation_cancellation_reply(cancel_request, reply, max_message_bytes, submit, previous)`

**戻り値 / Returns** `GenerationCancellationReply`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2220) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L129)

## inspect_generation_candidate_binding

**使う場面 / When to use**　受け取った編曲候補が、依頼していたジョブから来たものか知りたい。

**得られるもの / Outcome**　候補の識別情報を読み、元の依頼やジョブとの対応を検査できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Correlate a candidate notification and resolve its stored context resources.

~~~python
inspect_generation_candidate_binding(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str, project_source: bytes | bytearray, limits: OstfpLimits) -> GenerationCandidateBinding
~~~

**呼び出し方 / Call** `inspect_generation_candidate_binding(message, max_message_bytes, submit, expected_job_id, project_source, limits)`

**戻り値 / Returns** `GenerationCandidateBinding`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1338) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L46)

## inspect_generation_capabilities

**使う場面 / When to use**　どの生成サービスへ依頼を送れるか判断したい。

**得られるもの / Outcome**　プロバイダーが宣言した機能と対応条件を読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Read one explicit discovery exchange and retain its exact request and response.

~~~python
inspect_generation_capabilities(request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int) -> GenerationCapabilities
~~~

**呼び出し方 / Call** `inspect_generation_capabilities(request, reply, max_message_bytes)`

**戻り値 / Returns** `GenerationCapabilities`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1707) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L41)

## inspect_generation_client_job

**使う場面 / When to use**　クライアントまたは生成サービスでジョブを追跡したい。

**得られるもの / Outcome**　依頼とジョブの対応を保ち、状態や返信を一貫して扱える。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Reconcile locally supplied job evidence without using diagnostics as state transitions.

~~~python
inspect_generation_client_job(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...], diagnostic_messages: tuple[bytes | bytearray, ...], max_diagnostic_bytes: int) -> GenerationClientJob
~~~

**呼び出し方 / Call** `inspect_generation_client_job(submit, snapshots, publications, diagnostic_messages, max_diagnostic_bytes)`

**戻り値 / Returns** `GenerationClientJob`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2449) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L54)

## inspect_generation_diagnostic

**使う場面 / When to use**　生成の失敗や候補の問題を画面に表示したい。

**得られるもの / Outcome**　通知や候補に結び付いた診断を読み、対象のジョブや候補と一緒に提示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Read a wire diagnostic and bind every identity the sender actually supplied.

~~~python
inspect_generation_diagnostic(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str | None=None, expected_reply_to: str | None=None) -> GenerationDiagnosticNotice
~~~

**呼び出し方 / Call** `inspect_generation_diagnostic(message, max_message_bytes, submit, expected_job_id, expected_reply_to)`

**戻り値 / Returns** `GenerationDiagnosticNotice`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2401) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_job_history

**使う場面 / When to use**　ジョブでいつどの状態に移ったかを調べたい。

**得られるもの / Outcome**　記録された遷移をたどり、途中の更新や終了結果を追跡できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Validate available history without synthesizing missing sequences.

~~~python
inspect_generation_job_history(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...]=()) -> GenerationJobHistory
~~~

**呼び出し方 / Call** `inspect_generation_job_history(submit, snapshots, publications)`

**戻り値 / Returns** `GenerationJobHistory`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2332) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L140)

## inspect_generation_job_state

**使う場面 / When to use**　長い生成処理の進み具合を利用者に表示したい。

**得られるもの / Outcome**　ジョブ状態、進捗、更新内容を読み、現在どの段階かを表示できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Retain the highest bound Job State and distinguish stale delivery from replay.

~~~python
inspect_generation_job_state(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationJobUpdate
~~~

**呼び出し方 / Call** `inspect_generation_job_state(message, max_message_bytes, submit, previous)`

**戻り値 / Returns** `GenerationJobUpdate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L52)

## inspect_generation_project_artifact

**使う場面 / When to use**　生成交換で参照されたプロジェクト資料を確認したい。

**得られるもの / Outcome**　与えられた資料を検査し、候補や依頼の参照先との照合に利用できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

~~~python
inspect_generation_project_artifact(descriptor: object, source: bytes | bytearray, limits: OstfpLimits) -> GenerationProjectArtifactInspection
~~~

**呼び出し方 / Call** `inspect_generation_project_artifact(descriptor, source, limits)`

**戻り値 / Returns** `GenerationProjectArtifactInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_status_reply

**使う場面 / When to use**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの / Outcome**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Correlate a polling reply to its actual request and the retained complete snapshot.

~~~python
inspect_generation_status_reply(status_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationStatusReply
~~~

**呼び出し方 / Call** `inspect_generation_status_reply(status_request, reply, max_message_bytes, submit, previous)`

**戻り値 / Returns** `GenerationStatusReply`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2262) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L116)

## inspect_generation_submission

**使う場面 / When to use**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの / Outcome**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Correlate accepted, replayed or rejected Submission to the exact Submit.

~~~python
inspect_generation_submission(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding) -> GenerationSubmission
~~~

**呼び出し方 / Call** `inspect_generation_submission(message, max_message_bytes, submit)`

**戻り値 / Returns** `GenerationSubmission`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2128) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L35)

## inspect_generation_submit_binding

**使う場面 / When to use**　送信済みの生成依頼が何を参照しているか確認したい。

**得られるもの / Outcome**　提出内容と依頼の識別情報を追い、別の依頼との取り違えを検出する材料を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Check frozen Submit bytes and the independently obtained request project.

~~~python
inspect_generation_submit_binding(message: bytes | bytearray, max_message_bytes: int, max_request_bytes: int, project_source: bytes | bytearray, limits: OstfpLimits, request_path: str) -> GenerationSubmitBinding
~~~

**呼び出し方 / Call** `inspect_generation_submit_binding(message, max_message_bytes, max_request_bytes, project_source, limits, request_path)`

**戻り値 / Returns** `GenerationSubmitBinding`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation_ai.py#L37)

## materialize_bass_candidate

**使う場面 / When to use**　ベースの候補を照合して別のCoreを作りたい。

**得られるもの / Outcome**　元スコアと選択範囲を照合し、対象クリップのノートだけを追加したCoreを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Verify the candidate and return a separate Core with the selected Clip's Notes inserted.

~~~python
materialize_bass_candidate(source: bytes, request: BassGenerationRequest, candidate: BassCandidate, max_byte_length: int) -> BassCoreOutput
~~~

**呼び出し方 / Call** `materialize_bass_candidate(source, request, candidate, max_byte_length)`

**戻り値 / Returns** `BassCoreOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_bass_generation.py#L126) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-bass.py#L22)

## materialize_harmony_candidate

**使う場面 / When to use**　コード候補を元のスコアと照合し、確認用のCoreを作りたい。

**得られるもの / Outcome**　対象範囲・候補・元バイトを検証し、コード配列だけを拡張した別のCoreを受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Revalidate an authorized candidate and return a new standalone Score for review.

~~~python
materialize_harmony_candidate(source: bytes, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, max_byte_length: int) -> HarmonyCoreOutput
~~~

**呼び出し方 / Call** `materialize_harmony_candidate(source, request, candidate, max_byte_length)`

**戻り値 / Returns** `HarmonyCoreOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_music_generation.py#L242) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.py#L87)

## materialize_melody_candidate

**使う場面 / When to use**　メロディーの候補を照合して確認用のCoreを作りたい。

**得られるもの / Outcome**　元バイトと選択範囲・候補を照合し、対象クリップにだけノートを追加したCoreを受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Recheck the candidate and return a separate Core with only the scoped Notes inserted.

~~~python
materialize_melody_candidate(source: bytes, request: MelodyGenerationRequest, candidate: MelodyCandidate, max_byte_length: int) -> MelodyCoreOutput
~~~

**呼び出し方 / Call** `materialize_melody_candidate(source, request, candidate, max_byte_length)`

**戻り値 / Returns** `MelodyCoreOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L285) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-melody.py#L37)

## materialize_phrase_candidate

**使う場面 / When to use**　確認した3パートを一度にスコアへ反映したい。

**得られるもの / Outcome**　すべてを同じ元バイトと照合し、選択クリップ3つのノートを含む別のCoreを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Verify all three candidates against the original Core, then return one combined Core.

~~~python
materialize_phrase_candidate(source: bytes, request: PhraseGenerationRequest, candidate: PhraseCandidate, max_byte_length: int) -> PhraseCoreOutput
~~~

**呼び出し方 / Call** `materialize_phrase_candidate(source, request, candidate, max_byte_length)`

**戻り値 / Returns** `PhraseCoreOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L89) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.py#L116)

## materialize_rhythm_candidate

**使う場面 / When to use**　ビート候補を照合し指定クリップに反映したい。

**得られるもの / Outcome**　元Coreを照合し、指定クリップにスロットを参照するノートを追加した別のCoreを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Verify the Rhythm candidate and return a separate Core with its selected Clip edited.

~~~python
materialize_rhythm_candidate(source: bytes, request: RhythmGenerationRequest, candidate: RhythmCandidate, max_byte_length: int) -> RhythmCoreOutput
~~~

**呼び出し方 / Call** `materialize_rhythm_candidate(source, request, candidate, max_byte_length)`

**戻り値 / Returns** `RhythmCoreOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L183) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-rhythm.py#L22)

## MelodyCandidate

**使う場面 / When to use**　適用する前にメロディーの位置と音高を確認したい。

**得られるもの / Outcome**　クリップ内TickとMIDI音高のノート候補を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
MelodyCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `request_id: str` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: tuple[MelodyGeneratedNote, ...]` | — |

**この型を使う操作 / Used by** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L72)

## MelodyCoreOutput

**使う場面 / When to use**　メロディー適用結果と元Coreを両方参照したい。

**得られるもの / Outcome**　入力、変更後のCore、読込結果と検証済み候補を得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
MelodyCoreOutput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: MelodyCandidate` | — |

**この型を使う操作 / Used by** [materialize_melody_candidate](generation.md#materialize_melody_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L80)

## MelodyGeneratedNote

**使う場面 / When to use**　適用する前にメロディーの位置と音高を確認したい。

**得られるもの / Outcome**　クリップ内TickとMIDI音高のノート候補を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
MelodyGeneratedNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | バイトの識別情報を、他の資料と照合しやすい辞書に変換する。 |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L57)

## MelodyGenerationContext

**使う場面 / When to use**　Providerに元バイトと使える音高を示したい。

**得られるもの / Outcome**　位置と許可された3音、PPQ、元Coreの識別が渡る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
MelodyGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L33)

## MelodyGenerationRequest

**使う場面 / When to use**　メロディーを入れるクリップ、位置、音域を指定したい。

**得られるもの / Outcome**　トラック、クリップ、小節、MIDIのルート音と任意のベロシティー・保護範囲を渡す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
MelodyGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**この型を使う操作 / Used by** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L22)

## MelodyProvider

**使う場面 / When to use**　独自の生成器で小節内の4音を選びたい。

**得られるもの / Outcome**　許可された音高のインデックス4件と生成器の識別を返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
MelodyProvider = Callable[[MelodyGenerationContext], MelodyProviderResult]
~~~

**この型を使う操作 / Used by** [generate_melody](generation.md#generate_melody)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L53)

## MelodyProviderResult

**使う場面 / When to use**　独自の生成器で小節内の4音を選びたい。

**得られるもの / Outcome**　許可された音高のインデックス4件と生成器の識別を返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
MelodyProviderResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_melody_generation.py#L47)

## MusicalSnapshotProjection

**使う場面 / When to use**　AIへ現在の制作状態から楽曲部分を渡したい。

**得られるもの / Outcome**　譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
MusicalSnapshotProjection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `snapshot: OstfpInspection` | — |
| `omitted_member_paths: tuple[str, ...]` | — |

**この型を使う操作 / Used by** [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11)

## PhraseCandidate

**使う場面 / When to use**　反映する前に3つの提案を比べたい。

**得られるもの / Outcome**　元のCoreの識別と、パートごとの候補を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
PhraseCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `request_id: str` | — |
| `base_identity: ArtifactIdentity` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**この型を使う操作 / Used by** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L33)

## PhraseCoreOutput

**使う場面 / When to use**　一括反映したCoreと元のデータを確認したい。

**得られるもの / Outcome**　保存用のCore、原本、検査結果と照合済みのPhraseを得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
PhraseCoreOutput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: PhraseCandidate` | — |

**この型を使う操作 / Used by** [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L42)

## PhraseGenerationRequest

**使う場面 / When to use**　同じ小節の3パートの生成対象を設定したい。

**得られるもの / Outcome**　異なるトラックのMelody、Bass、Rhythmの依頼を1つにまとめる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
PhraseGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**この型を使う操作 / Used by** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L18)

## PhraseProviders

**使う場面 / When to use**　1パートだけ生成器を差し替えたい。

**得られるもの / Outcome**　必要なパートのProviderだけを渡し、それ以外は内蔵の処理を使う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
PhraseProviders
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `melody: MelodyProvider \| None` | — |
| `bass: BassProvider \| None` | — |
| `rhythm: RhythmProvider \| None` | — |

**この型を使う操作 / Used by** [generate_phrase](generation.md#generate_phrase)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L26)

## project_ostfp_musical_snapshot

**使う場面 / When to use**　AIへ現在の制作状態から楽曲部分を渡したい。

**得られるもの / Outcome**　譜面と有効な演奏表現・DSPなどに基づくスナップショットを得られる。プロジェクト全体の転送には全体用の目録を使う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

Keep the Score and supported active musical owners, including assets also used by history.

~~~python
project_ostfp_musical_snapshot(source: bytes | bytearray, limits: OstfpLimits) -> MusicalSnapshotProjection
~~~

**呼び出し方 / Call** `project_ostfp_musical_snapshot(source, limits)`

**戻り値 / Returns** `MusicalSnapshotProjection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4331)

## read_draft_adoption

**使う場面 / When to use**　生成候補の採用を、元の状態から追跡したい。

**得られるもの / Outcome**　採用開始時のチェックポイントを作成し、保存した採用状態を後から読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

~~~python
read_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int) -> DraftAdoptionCheckpoint | None
~~~

**呼び出し方 / Call** `read_draft_adoption(storage, namespace, max_bytes)`

**戻り値 / Returns** `DraftAdoptionCheckpoint | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft_adoption_replay.py#L28)

## read_generation_provider_submission

**使う場面 / When to use**　提供元が受理した後に失われた生成依頼の応答を確認したい。

**得られるもの / Outcome**　認証済みの依頼者と元のSubmitの全バイトが一致する保存済みジョブを読み取り、新しい仕事を作らずに応答を復元する。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Recover the authenticated requester's retained Submission without creating work.

~~~python
read_generation_provider_submission(storage: EfficientCheckpointStorage, storage_key: str, service_namespace: str, requester: str, original_submit: bytes | bytearray, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits, *, authorize: Callable[[], bool] | None=None) -> ByteSequence | None
~~~

**呼び出し方 / Call** `read_generation_provider_submission(storage, storage_key, service_namespace, requester, original_submit, response_message_id, max_bytes, max_message_bytes, limits, authorize=authorize)`

**戻り値 / Returns** `ByteSequence | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2861) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation_ai.py#L79)

## respond_generation_provider_job

**使う場面 / When to use**　生成ジョブの状態照会や中止要求に対応したい。

**得られるもの / Outcome**　サービス側で返信し、呼び出し側では返信の状態や中止の扱いを読み取れる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Reply to a job control request using the authenticated host's requester scope.

~~~python
respond_generation_provider_job(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, message: bytes | bytearray, response_message_id: str, allow_cancel: bool, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**呼び出し方 / Call** `respond_generation_provider_job(storage, storage_key, expected_revision, service_namespace, requester, message, response_message_id, allow_cancel, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderSubmitResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2723) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation_ai.py#L63)

## restore_generation_provider_checkpoint

**使う場面 / When to use**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの / Outcome**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Restore and recheck original messages and archives in a joint provider checkpoint.

~~~python
restore_generation_provider_checkpoint(service_namespace: str, source: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCheckpoint
~~~

**呼び出し方 / Call** `restore_generation_provider_checkpoint(service_namespace, source, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderCheckpoint`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2483) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation_ai.py#L150)

## RhythmCandidate

**使う場面 / When to use**　適用前にドラムの位置と音色を確認したい。

**得られるもの / Outcome**　生成候補の開始・長さ・Sound Slot IDを確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
RhythmCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `request_id: str` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: tuple[RhythmGeneratedNote, ...]` | — |

**この型を使う操作 / Used by** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L76)

## RhythmCoreOutput

**使う場面 / When to use**　ドラムの変更前後と照合結果を確認したい。

**得られるもの / Outcome**　原本、変更したCore、検査結果、照合済み候補を得る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
RhythmCoreOutput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: RhythmCandidate` | — |

**この型を使う操作 / Used by** [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L84)

## RhythmGeneratedNote

**使う場面 / When to use**　適用前にドラムの位置と音色を確認したい。

**得られるもの / Outcome**　生成候補の開始・長さ・Sound Slot IDを確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
RhythmGeneratedNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `sound_slot_id: str` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | バイトの識別情報を、他の資料と照合しやすい辞書に変換する。 |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L61)

## RhythmGenerationContext

**使う場面 / When to use**　外部Providerにリズムの範囲と音色を伝えたい。

**得られるもの / Outcome**　元スコアの識別、時間位置、キットID、許可されたスロットIDを渡す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
RhythmGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L30)

## RhythmGenerationRequest

**使う場面 / When to use**　ドラムのクリップ、小節、キットと音色を指定したい。

**得られるもの / Outcome**　トラックとクリップ、キットID、3つのSound Slot ID、開始位置を渡す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
RhythmGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L16)

## RhythmHit

**使う場面 / When to use**　別の生成器でキットの発音位置を選びたい。

**得られるもの / Outcome**　各発音の八分音符位置とスロットのインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

Select one eighth-note step and a slot index within the three role assignments.

~~~python
RhythmHit
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `step: int` | — |
| `slot_index: int` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L44)

## RhythmProvider

**使う場面 / When to use**　別の生成器でキットの発音位置を選びたい。

**得られるもの / Outcome**　各発音の八分音符位置とスロットのインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
RhythmProvider = Callable[[RhythmGenerationContext], RhythmProviderResult]
~~~

**この型を使う操作 / Used by** [generate_rhythm](generation.md#generate_rhythm)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L57)

## RhythmProviderResult

**使う場面 / When to use**　別の生成器でキットの発音位置を選びたい。

**得られるもの / Outcome**　各発音の八分音符位置とスロットのインデックスを返す。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
RhythmProviderResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `hits: tuple[RhythmHit, ...]` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L51)

## save_generation_provider_checkpoint

**使う場面 / When to use**　生成サービスの停止後に受付状態やジョブを引き継ぎたい。

**得られるもの / Outcome**　チェックポイントを保存し、再開時にサービスの記録を復元できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Validate and atomically publish one complete provider checkpoint.

~~~python
save_generation_provider_checkpoint(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, ledger: GenerationSubmissionLedger, jobs: tuple[GenerationProviderJob, ...], max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> EfficientCheckpointWrite
~~~

**呼び出し方 / Call** `save_generation_provider_checkpoint(storage, storage_key, expected_revision, ledger, jobs, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `EfficientCheckpointWrite`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2531) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/generation_ai.py#L154)

## validate_baseline_active_generation_context

**使う場面 / When to use**　プロジェクトに保存された生成Contextが今の曲に対応するか確認したい。

**得られるもの / Outcome**　有効なContextの照合結果と、問題が見つかった箇所を確認できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [OSTFP](../../../docs/OVERVIEW.md#project)

Validate the selected active context without requiring an exchange request.

~~~python
validate_baseline_active_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**呼び出し方 / Call** `validate_baseline_active_generation_context(source, limits, snapshot_limits)`

**戻り値 / Returns** `BaselineActiveGenerationContextValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1087)

## validate_generation_candidate

**使う場面 / When to use**　AIが出した編曲案を、比較や採用のための候補として渡したい。

**得られるもの / Outcome**　候補文書と関連資料を作成・検査できる。音符や音声の生成自体は呼び出し元が行う。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Report local diagnostics while retaining the candidate and its original evidence.

~~~python
validate_generation_candidate(binding: GenerationCandidateBinding) -> tuple[GenerationCandidateDiagnostic, ...]
~~~

**呼び出し方 / Call** `validate_generation_candidate(binding)`

**戻り値 / Returns** `tuple[GenerationCandidateDiagnostic, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1404) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L50)

## verify_draft_candidate_render_replacement

**使う場面 / When to use**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの / Outcome**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

Check independently supplied replacement bindings without admitting a Note-only candidate.

~~~python
verify_draft_candidate_render_replacement(source: bytes | bytearray, source_limits: OstfpLimits, candidate: bytes | bytearray, candidate_limits: OstfpLimits, proposed_score: bytes | bytearray, previous_render_id: str, replacement_render_id: str) -> DraftCandidateRenderReplacementVerification
~~~

**呼び出し方 / Call** `verify_draft_candidate_render_replacement(source, source_limits, candidate, candidate_limits, proposed_score, previous_render_id, replacement_render_id)`

**戻り値 / Returns** `DraftCandidateRenderReplacementVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## verify_draft_generation_note_scope

**使う場面 / When to use**　部分アレンジが許可した範囲だけを変更したか採用前に確認したい。

**得られるもの / Outcome**　ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Check Score-only Note differences after exact outcome verification.

~~~python
verify_draft_generation_note_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_draft_generation_note_scope(base, output, limits, request, outcome, max_document_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_generation_outcome

**使う場面 / When to use**　生成依頼の結果としてどの候補が返ったか記録したい。

**得られるもの / Outcome**　Outcomeを作成でき、検証時に渡された依頼や候補資料と対応付けられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Verify a received outcome without applying or adopting the candidate.

~~~python
verify_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> DraftGenerationOutcomeVerification
~~~

**呼び出し方 / Call** `verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)`

**戻り値 / Returns** `DraftGenerationOutcomeVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1648)

## verify_draft_generation_package_scope

**使う場面 / When to use**　部分アレンジが許可した範囲だけを変更したか採用前に確認したい。

**得られるもの / Outcome**　ノート範囲またはパッケージ差分を対象に、候補を採用できるか判断する根拠を得られる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Verify a bounded package delta, including exact dependent digest updates.

~~~python
verify_draft_generation_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_draft_generation_package_scope(base, output, limits, request, outcome, max_document_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1671)

## verify_draft_generation_request

**使う場面 / When to use**　ある曲への生成依頼を作り、受信側で元の曲を照合したい。

**得られるもの / Outcome**　作成操作でRequestを得られる。検証操作では提供したContextとZIPに対する依頼の対応を確かめられる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Verify an external generation request with the supplied context and ZIP.

~~~python
verify_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, request: bytes | bytearray, max_document_bytes: int) -> DraftGenerationRequestVerification
~~~

**呼び出し方 / Call** `verify_draft_generation_request(source, limits, context, request, max_document_bytes)`

**戻り値 / Returns** `DraftGenerationRequestVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1373)

## verify_draft_render_replacement_package_scope

**使う場面 / When to use**　提案されたレンダー差し替えの影響を採用前に点検したい。

**得られるもの / Outcome**　対応する依存関係やパッケージ差分を照合できる。保存済みの音声は検査対象となる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Production](../../../docs/OVERVIEW.md#production)

Verify a single replacement Render package delta and the exact bound generation outcome.

~~~python
verify_draft_render_replacement_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_draft_render_replacement_package_scope(base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## verify_generation_request_member

**使う場面 / When to use**　別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい。

**得られるもの / Outcome**　明示したメンバーパスでRequestのバイトを照合できる。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation)

Corroborate the exact Request bytes at a caller-selected package member path.

~~~python
verify_generation_request_member(artifact: GenerationProjectArtifactInspection, path: str, request_sha256: object, request_byte_length: object) -> ByteSequence
~~~

**呼び出し方 / Call** `verify_generation_request_member(artifact, path, request_sha256, request_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)
