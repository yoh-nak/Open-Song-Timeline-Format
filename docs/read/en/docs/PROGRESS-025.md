<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-025.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-025.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-025.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-025.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 2401–2500

<a id="モノラルトラックからステレオbusへの経路をvisit編集で保持する"></a>
## Preserve a mono track routed to a stereo Bus in Visit edits

We routed a mono and a stereo track to the stereo detector Bus. The Windows JavaScript and Python hosts compared 110 frames from the same OSTFP under unity duplication and equal-power center pan. Save and Undo retained the channel widths and routing. Direct detector port connections still require matching widths.

<a id="モノラルの検出用busをvisit編集で保持する"></a>
## Preserve a mono detector Bus in Visit edits

Two mono tracks were summed on a mono Bus and hard clipped after the sum. JavaScript and Python on Windows compared 110 frames and checked both taps and bypass. Silencing one track on the repeat preserved the other. Save and Undo preserved the WAVs and routing.

<a id="sendのゲインと有効状態をvisit編集で保持する"></a>
## Preserve Send gain and enabled state in Visit edits

We verified a Send that was saved disabled and enabled during playback. At the original Source Ticks, the Send switched on at the source jump and off at repeat entry. The Windows JavaScript and Python references compared 110 stereo frames with step and linear Send gain. Saving the cleared override preserved both lanes, and Undo restored the original OSTFP.

<a id="sendで検出用busへ送る経路をvisit編集で保持する"></a>
## Preserve a Send to the detector Bus in Visit edits

We kept the track’s main output on the master and routed its Send to the detector Bus. The Windows JavaScript and Python references compared 110 stereo frames. Send gain applied at both tap positions. Track gain and pan applied only to the post-fader Send. Muting the track or disabling the Send removed its contribution. Save and Undo for the cleared repeat override preserved the Send and separate main output.

<a id="入れ子のbusを通る検出経路をvisit編集で保持する"></a>
## Preserve nested detector Buses in Visit edits

We summed two tracks through an inner Bus and applied a hard clip, then joined the third track at the outer Bus. The inner fader, pan and mute affected only that branch. The Windows JavaScript and Python references compared 110 stereo frames, Save and Undo, and preserved the inner automation. Feedback routing was rejected.

<a id="3本以上のトラックが入る検出用busをvisit編集で保持する"></a>
## Preserve a detector Bus fed by three or more tracks in Visit edits

We connected three tracks directly to one detector Bus. The third track sent only to the right channel, and muting it restored the two-input reference. The JavaScript and Python hosts on Windows verified explicit silence on the repeat, Save and Undo, and two compressors using different taps on the same Bus. Routes exceeding the check budget were rejected.

<a id="検出用busで合流後にかけるエフェクトをvisit編集で保持する"></a>
## Preserve post-sum detector Bus effects in Visit edits

We applied hard clipping to the detector Bus after summing two tracks. JavaScript and Python on Windows matched 110 stereo frames and showed that the result differs from clipping each input separately. Both taps received the Bus effect. Bus gain and pan affected only the post-fader tap. Saving the cleared override preserved the routing and graph, and Undo restored the original OSTFP.

<a id="bus入力の直列エフェクトをvisit編集で保持する"></a>
## Preserve serial Bus input effects in Visit edits

We placed gain and hard clipping in series on a track that outputs directly to the Bus. Reversing their order changed the detector signal. Bypassing the gain matched the hard-clip-only control. JavaScript and Python on Windows compared 110 stereo frames, preserved the effect order and graphs when saving a cleared repeat override, and restored the original OSTFP with Undo.

<a id="bus入力のfirで参照wavとフィルター履歴を保持する"></a>
## Preserve the bound WAV and filter history for a Bus input FIR

We bound a two-tap WAV with distinct left and right coefficients to the FIR on one Audio Track feeding the Bus. Windows JavaScript and Python references compared 110 stereo frames across the source jump and repeat. When one track fell silent on the repeat, the FIR used its previous sample for one more frame while the other track continued. Clearing the override and undoing the edit preserved the WAV bytes and binding. The edit rejects a missing binding or an exceeded check budget.

<a id="bus入力のエフェクトとフェーダーの順番をvisit編集で保持する"></a>
## Preserve effect and fader order on Bus inputs during Visit edits

An Audio Track that outputs directly to the Bus can use one supported Portable DSP effect. On Windows, JavaScript and Python references compare 110 stereo frames with hard clipping, track gain and pan, and Bus summing in that order. Clearing the repeat override preserves the effect graph and settings. Undo restores the original OSTFP.

<a id="busへ入力するトラックのゲインとパンをvisit編集で保持する"></a>
## Preserve gain and pan on Bus input tracks in Visit edits

We applied stepped and linear Audio Track automation before the Bus sum and verified that only that track’s contribution changed at both detector taps. The Windows JavaScript and Python reference hosts compared 110 stereo frames. Clearing the repeat override produced identical save candidates from both SDKs. Undo restored the original OSTFP byte for byte.

<a id="busのゲインとパンのオートメーションをvisit編集で保持する"></a>
## Preserve Bus gain and pan automation in Visit edits

We checked stepped and linear gain and pan automation on a Bus connected directly to the sidechain using the original Source Ticks. The JavaScript and Python hosts on Windows matched 110 stereo frames and confirmed that the controls apply only to the post-fader signal. Clearing the repeat override produced identical archives with both lanes and assets intact. Undo restored the original bytes.

<a id="busのフェーダー前の信号とミュートの扱いを検証する"></a>
## Verify the Bus pre-fader signal and mute policy

Visit edits can now preserve a pre-fader tap from a Bus fed directly by two Audio Tracks. The Windows JavaScript and Python reference hosts matched all 110 stereo frames and verified that Bus gain and pan affect only the post-fader tap. Muting the Bus cut its master path. The detector signal passed or was cut according to the connection setting. Clearing the repeat override on the connection that retained the signal survived Save and Undo restored the original OSTFP.

<a id="bus経由のサイドチェーンを保ったままvisitのテイクを編集する"></a>
## Edit a Visit take while preserving the Bus sidechain

Visit editing now clears a repeat take override or sets explicit silence when two stereo Audio Tracks output directly to a Bus. The Windows JavaScript and Python candidates match byte for byte. After clearing, the detector and compressor output match the saved default take. Revision-checked Save and Undo restore the exact original OSTFP. Nested Bus inputs are rejected.

<a id="2本のオーディオトラックからbus経由でサイドチェーンへ送る"></a>
## Send two Audio Tracks to a sidechain through a Bus

A saved OSTFP routes two Audio Tracks to a Bus and sends its post-fader signal to the compressor detector. Changing one take on the repeat changes the detector signal. Silencing that take leaves the other track audible at the detector. The Windows JavaScript and Python reference hosts matched the detector and output across all 110 stereo frames. At the time of this test, the Visit edit API refused to clear the selection on this Bus route.[Reproduction test](../../../../tools/check_production_wave_binding.py)

<a id="線形オートメーションの最初と最後の制御点を検証する"></a>
## Verify the first and last points of linear automation

The saved pan applies before the first point, and the final fader value is held after the last point. Across all 110 frames, including a source jump and repeat, the hosts verified that pan does not ramp before the first point and the fader does not change after the last. Save, reopen and Undo preserve both lanes.

<a id="線形フェーダーとパンをvisitのフレームで照合する"></a>
## Verify linear fader and pan at each Visit frame

The hosts mapped each output frame to its original Source Tick and checked the linear gain and pan values. After a source jump, the curve uses the destination time. A repeated Visit resumes at the time of its first output frame. Saving, reopening and undoing the cleared Comp override preserved both lanes.

<a id="段階式フェーダーとパンを同じサイドチェーンで使う"></a>
## The hosts evaluated pan and fader at the original Source Tick in each Visit. Where the fader changes from half gain to unity, the post-fader detector signal reaches twice the amplitude of the pan-only control. The pre-fader signals match. Clearing the override, saving and undoing preserve both lanes.

Use step fader and pan on the same sidechain source

<a id="visitの元の時刻でサイドチェーンのパンを評価する"></a>
## Evaluate sidechain pan at the original Source Tick for each Visit

Step pan was evaluated at the original Source Tick in each pass. A source jump takes the intervening value, and a repeat returns to the initial value. The change affects the post-fader tap. Clearing the override, saving and undoing preserved the automation.

<a id="保存したパンをサイドチェーンの読み取り結果に加える"></a>
## Expose saved pan in sidechain inspection

The sidechain reader exposes the saved source pan. The reference hosts verified that panning right reduces only the left post-fader level and that neither pan nor the fader affects the pre-fader signal. Clearing and undoing the Visit override preserved the saved pan.

<a id="左右別のwav係数でサイドチェーンを処理する"></a>
## Process a sidechain with separate left and right WAV coefficients

The two SDKs read a stereo WAV window as separate FIR coefficients and matched the convolution on each channel and the compressor gain shared by both channels. The checks covered clearing the Visit override, silence, and preserving the WAV and routing through Save and Undo. Editing was refused when a mono WAV was supplied for separate stereo coefficients.

<a id="wavの指定フレームを使うサイドチェーンのfir"></a>
## Use a WAV frame window for a sidechain FIR

Reading two frames from inside an OSTFP WAV as FIR coefficients reproduced the inline output. Saving the cleared Visit override preserved the WAV bytes. The edit was refused when the frame range, sample rate or channel count disagreed with the declaration.

<a id="ostfp内の係数ファイルを使うサイドチェーンのfir"></a>
## Use an OSTFP coefficient file for a sidechain FIR

A coefficient file referenced by the Manifest produced the same detector signal and compressor output as inline coefficients. Saving the Visit override clear preserved the coefficient bytes, and Undo restored the original OSTFP. Editing refused a missing binding, an inconsistent coefficient count and a nonfinite coefficient.

<a id="firを経由するサイドチェーンでvisitの境目を検証する"></a>
## Verify Visit boundaries with FIR in the sidechain source

The two SDKs matched detector audio from a two-tap FIR. The prior sample contributed at the source jump and the repeat boundary. With the second Visit set to silence, that contribution remained for its first frame only. The checks verified saving, reopening and undoing the override clear, and rejection when coefficients exceeded the validation limit.

<a id="送信元のハードクリップとフェーダーの順序を検証する"></a>
## Verify source hard clip and fader order

The verified route applies fixed gain, hard clip and the fader in that order before sending the detector signal to the compressor. Reversing the effects or applying the fader first changes the detector signal. Clearing the Comp override for the second Visit preserves the saved device order and route.

<a id="固定ゲインを通るサイドチェーンのvisit編集"></a>
## Edit a Visit with a fixed-gain sidechain source

The source's fixed gain was applied at both the pre-fader and post-fader taps. The reference hosts checked fourfold gain, a fader set to half gain and effect bypass, then saved, reopened and undid the removal of the second Visit Comp override.

<a id="左右で異なる検出信号を使うサイドチェーンのvisit編集を検証する"></a>
## Verify Visit editing with different left and right sidechain signals

The stereo detector peaks on the left in the first Visit and on the right in the second. Both SDKs matched all 110 frames and applied the same gain, computed from the highest peak in each frame, to both channels. The test covered clearing the second Visit override, silence, Save and Undo. Both SDKs refused the edit when a mono route was connected to the stereo detector.

<a id="サイドチェーン付きのvisit別comp指定を解除する"></a>
## Clear a per-Visit Comp override with a saved sidechain

Clearing the Comp override on the second pass preserves the route from another Audio Track to the compressor. Save and Undo retain the route, and the fixture checks the change to the second pass detector and output. The edit is refused if the required detector connection is disabled.

<a id="外部の検出信号でportable-dspコンプレッサーを実行する"></a>
## Run a Portable DSP compressor with an external detector signal

The serial renderer now accepts a port ID and detector PCM. The reference hosts used a Visit-derived detector signal and compared all 110 compressor output frames between SDKs. Both rejected an incorrect port, a length mismatch and a missing required input. A nonfinite sample returned the complete frames preceding the failure.

<a id="visitごとにサイドチェーンへ送る検出信号を確認する"></a>
## Verify the detector signal sent to a sidechain on each Visit

The reference hosts followed the saved sidechain route to a Portable DSP compressor detector port on another Audio Track. They assembled input from the WAV chosen for each Visit and compared pre- and post-fader taps, source mute handling, a disabled connection and silence on the second Visit. All 110 detector frames matched between SDKs in each state.

<a id="エフェクトチェーン付きのvisit別comp編集を保存undoする"></a>
## Save and undo Visit Comp edits with an effect chain

The reference hosts previewed and saved clearing a Comp override in an OSTFP with a four-slot effect chain, then restored the exact pre-edit OSTFP on Undo. Both hosts reopened each outcome, including when a competing silence edit won, and checked device order, bypass, DSP references and all 110 PCM frames.

<a id="visit再生でエフェクトの順序とバイパスを保持する"></a>
## Preserve effect order and bypass during Visit playback

Editing a Visit Comp on an Audio Track with gain, hard clip and FIR preserved the saved device order and bypass flags. Both reference hosts applied that order and passed audio through the bypassed slot. All 110 frames matched, and the output changed when the order was reversed or the slot was unbypassed.

<a id="繰り返すvisitの全区間を保存済みのfirに通す"></a>
## Run both repeated Visits through the saved FIR

The reference hosts used one continuous output clock for both Visits and ran the selected room take through the saved two-tap FIR. The previous sample contributed to the FIR output at the hard cut and at the repeat boundary. After mixing the dry stereo track, all 110 PCM frames matched between the SDKs for the default take, alternate take, silence and cleared selection.

<a id="audio-trackのportable-dspエフェクトを保持してvisitを編集する"></a>
## Edit a Visit while preserving an Audio Track's Portable DSP effect

Visit Comp set, silence and clear now work with a Portable DSP effect assigned to an Audio Track. The reference hosts resolve the saved device and graph and feed the FIR one frame from the selected WAV at the Visit entry. Both SDKs match the default, alternate and silent outputs and refuse edits if the graph and track channel counts differ.

<a id="fir素材と証跡を保持してvisit別compを保存undoする"></a>
## Save and undo Visit Comp edits while preserving the FIR source and evidence

The reference hosts saved and undid a reviewed Visit Comp edit on an OSTFP with a fixed WAV FIR graph. Both reopened the saved change, the restored archive and the competing edit, and checked the selected Comp, FIR resource and output. An obsolete Production pin in the DSP document prevented reopen even when package evidence was refreshed.

<a id="独立したportable-dspグラフを保持してvisitを編集する"></a>
## Edit a Visit while preserving detached Portable DSP graphs

Visit Comp set and clear now work for OSTFP with a gain or FIR graph that has one main input and no Production device connection. Both SDKs ran a FIR with a fixed WAV kernel and confirmed the same resource reference and output samples before and after the edit. The writer refuses graphs with sidechain inputs or missing required Production pins.

<a id="スコアを対象とするexpressionレーンを保持してvisitを編集する"></a>
## Edit a Visit while preserving Score-scoped Expression lanes

Setting and clearing a Visit Comp now works in OSTFP containing Source Tick Expression lanes that target the song or Core Tracks. Both SDKs read the lanes before and after the edit and found the same targets and interpolated values. Lanes that directly reference audio regions need a separate edit contract to account for their dependence on the active output.

<a id="visit別compの変更を証跡付きで保存undoする"></a>
## Save and undo a Visit Comp edit with package evidence

For OSTFP with package evidence, the SDK keeps the reviewed archive in history and reissues evidence for the Manifest produced by setting or clearing a Comp. The checks verified the Production pin in the companion document and restored the exact pre-edit OSTFP through Save and Undo in both reference hosts. Missing review and incomplete evidence IDs were also tested.

<a id="付随文書を保持してvisit別compを指定解除する"></a>
## Set or clear a Visit Comp while preserving companion documents

Setting and clearing a Visit Comp now works in OSTFP where Expression and Portable DSP declare resources only. Existing Production digest pins are refreshed. Companion documents with no Production pin keep their original bytes. Both SDKs produced identical OSTFP archives and kept the shared resource, Score and WAVs.

<a id="visitの無音指定を保存済みプロジェクトで解除undoする"></a>
## Save and undo clearing a Visit's silence override

The JavaScript and Python reference hosts used the public API to preview clearing an explicit silence override, then saved the candidate in SQLite. The second Visit played its default room take after Save. Undo restored the original OSTFP and the silence override. If an alternate take had already been saved, the hosts rejected stale Save or Undo. Each outcome kept the first Visit's Comp selection and matched all 110 stereo PCM frames.

<a id="sdkからvisit別のcompを指定解除する"></a>
## Set or clear a Visit-specific Comp from the SDK

The public TypeScript and Python APIs stage another Comp or explicit silence for a selected Visit. Clearing the override restores the default Take Group selection. Both SDKs produced identical OSTFP archives and kept the other Visit's selection and the WAVs. Package editing with devices or companion documents and verification in an independent DAW remain open.

<a id="sdk内部でvisit別のcomp選択を書き込む"></a>
## Write a Visit-specific Comp selection within the SDK

The internal TypeScript and Python writers check the reviewed OSTFP and stage a candidate that saves another Comp or explicit silence for a selected Visit. Tests covered the first override, adding one for a different Visit, and replacing a saved override. Selecting the same explicit value returns the original OSTFP. The writer covers Production Session without devices or companion documents. Public APIs and edits involving companion documents remain future work.

<a id="visit別のcomp選択をプレビュー保存undoする"></a>
## Preview, save and undo a Visit-specific Comp selection

The Python reference host staged a candidate that uses a different room take only on the second Visit, starting from an OSTFP that uses the default take on both. SQLite checks confirmed that preview kept the saved state intact, stale Save and Undo were rejected after a concurrent edit, and Undo restored the exact previous archive. JavaScript also reopened the candidate and history, preserved the first Visit playback plan and both WAVs, and matched all 110 PCM frames. The test fixture authors this edit. A general SDK writer and independent DAW verification remain open.

<a id="繰り返しの二回目だけ別のルームテイクを使う"></a>
## Use a different room take on the second Visit only

A saved per-Visit Comp selection played another room take only on the second Visit. Both SDKs preserved the first Visit's output, the default Comp outside the Visit and both WAVs. The reference hosts matched all 110 stereo PCM frames.

<a id="繰り返しの二回目だけルーム音声を無音にする"></a>
## Silence the room source on the second Visit only

The saved per-Visit selection in the Audio Take Group produced stereo and room audio on the first Visit, and stereo audio alone on the second. The first 55 frames matched the ordinary repeat and the room WAV bytes were preserved.

<a id="繰り返すvisitで出力サンプルの時刻を引き継ぐ"></a>
## Keep the sample clock continuous through a repeated Visit

The same two audio intervals were played twice. Both SDKs returned the same source ranges and phases for each Visit. The reference hosts kept one output clock across the Visits. All 110 stereo PCM frames matched, including the fractional start of the second Visit.

<a id="有限visitの途中で飛んでも元のフェードを保持する"></a>
## Preserve the original fade across a finite Visit cut

The PCM was checked after reopening a finite Visit that skips one source Tick. Both reference hosts retained the original region positions and fractional frame phase across the cut and produced the same 55 frames without restarting the fade.

<a id="テンポ変更の途中にあるフェードをサンプル単位で照合する"></a>
## Compare fade samples across a tempo change

Reference hosts using both SDKs rendered a stereo fade-in that crosses from 128 BPM to 96 BPM. All 86 stereo PCM frames matched at 48 kHz. Samples around the tempo boundary, the turn in the fade and the final frame matched expected values.

<a id="重なる音声リージョンのフェードをpcmで照合する"></a>
## Compare overlapping region fades in PCM

The two moved regions were reopened and summed with their saved linear fades. JavaScript and Python matched all 47 stereo PCM frames at 48 kHz. Samples near the fade start, turn and end matched the expected values.

<a id="重なる音声リージョンの移動でフェード設定を保持する"></a>
## Preserve fades when moving overlapping Audio Regions

Both SDKs retained the saved fades and WAVs when two ordinary regions were moved into the same interval. A combined fade longer than its region was rejected with a field pointer. A region managed by an Audio Take Group was also rejected.

<a id="テンポ変更をまたぐリージョン移動を保存してundoする"></a>
## Save and undo a region move across a tempo change

The region was moved across a change from 128 BPM to 96 BPM. Both SDKs agreed on exact timeline frame positions and cropped PCM. The reference hosts tested revision-checked Save, rejection of stale confirmation and restoration through Undo.

<a id="音声リージョンの開始位置を移動する"></a>
## Move the start of an Audio Region

Both SDKs can stage a new start in Source Ticks while preserving the WAV crop and region duration. In the 48 kHz test the mono source moved from frame 11250 to frame 5625, and the stereo output was preserved.

<a id="付随文書の参照更新と証拠の再発行を一度に照合する"></a>
## Verify companion pins and evidence reissue together

A single crop refreshed the Expression reference to Production and preserved the DSP document without a Production pin byte for byte. Both SDKs verified the new evidence against the updated Manifest declarations and recovered the pre-crop OSTFP by history ID.

<a id="切り出し後にexpressionとdspのproduction参照を更新する"></a>
## Update Production references in Expression and DSP after a crop

For Expression and Portable DSP documents with only resource declarations, the crop refreshes the Production references and Manifest digests. Both SDKs reopened the file and checked the shared resource and original WAV bytes. An authored Expression lane requires separate review and is refused by this operation.

<a id="切り出しのプレビューと確定を同じ改訂に結び付ける"></a>
## Tie crop preview and confirmation to the same revision

The reference hosts for both SDKs verified that preview leaves saved data intact. If another edit of the same OSTFP saves first, the stale confirmation is rejected. Replaying a committed request returns its original save receipt without changing the current revision.

<a id="音声リージョンの切り出しを公開sdkから準備する"></a>
## Stage an Audio Region crop through the public SDK

Both SDK package entry points now stage an OSTFP with a changed crop of a bound WAV. The tests cover reviewed evidence and ordinary edits without a new history entry. The host controls accepting the reviewed candidate and Undo.

<a id="音声リージョンの切り出しをsdk内部で保存候補にする"></a>
## Stage an Audio Region crop in the SDK

Both SDKs now stage a crop internally for a bound PCM WAV in device-free Production. They update the two frame fields and their verification data, then reopen the package. A stale source, missing review or out-of-range crop is refused. An unchanged crop returns the original bytes.

<a id="片方の音声リージョンだけを切り詰めて再読込する"></a>
## Shorten one Audio Region crop and reopen the project

The reference host shortened the mono crop from four frames to three. Both SDKs reopened the package and confirmed the stereo placement and PCM were preserved, with the expected change to the start sample and end of the mono output. The Python host also checked Save and Undo by revision.

<a id="再読込した二つのwavから48-khzのpcmを照合する"></a>
## Compare 48 kHz PCM from two reopened WAVs

The OSTFP was reopened with both bindings and the saved crops were rendered. The reference holds the preceding sample during rate conversion and sends mono to both channels. The two SDK runs produced byte-identical stereo PCM, including the silence between sources.

<a id="束縛した二つのwavの配置を再読込する"></a>
## Reopen both bound WAV placements

Both installed SDKs reopened the OSTFP and checked the channel, source crop and timeline placement of a 44.1 kHz stereo source and a 48 kHz mono source in one read. Before the second binding, the same request reported an unresolved source.

<a id="二つのwavを順に束縛して各段階を復元する"></a>
## Bind two WAVs in sequence and restore each stage

On Windows, both distributed SDKs bound two WAVs individually to the same OSTFP. The final evidence covered both bindings, and each pre-edit archive was recovered byte for byte by its history ID.

<a id="wav束縛の保存とundoでホスト改訂を照合する"></a>
## Check host revisions when saving and undoing a WAV binding

On Windows, both distributed SDKs reopened an OSTFP saved in SQLite and restored the pre-edit bytes from history. Late Save or Undo kept the previously committed revision and data. Testing in an actual DAW remains open.

<a id="wav束縛後のostfpを別ファイルに保存して復元する"></a>
## Save and restore the OSTFP after binding a WAV

An external WAV was bound and saved to a separate file. The selected history ID restored the original OSTFP byte for byte. On Windows an existing destination and an unknown history ID were rejected. Next, verify the host's revision-checked Save and Undo.

<a id="元の証拠を履歴に残してwavを束縛する"></a>
## Bind a WAV and retain the original evidence in history

Explicit history and evidence IDs let the candidate retain the pre-edit OSTFP and create package evidence referring to the added WAV. Reproducibility is marked unknown and the original evidence can be restored from history.

<a id="履歴内の証拠を保持してproduction-wavを束縛する"></a>
## Bind a Production WAV while preserving historical evidence

Both SDKs restored the exact historical ZIP including its original evidence after binding a WAV. The operation rejects evidence attached to the current package because it requires separate review.

<a id="expressionとportable-dspを保持してwavを束縛する"></a>
## Bind a WAV while preserving Expression and Portable DSP

An OSTFP containing Musical Expression and Portable DSP can now receive the original Production WAV. The candidate retains both companions, their Production and Score pins, and the shared asset bindings.

<a id="プラグインを使わずにproduction-wavの束縛を検証する"></a>
## Verify Production WAV binding in a plug-in-free project

In an OSTFP with two unbound resources, bind just the 44.1 kHz stereo WAV. The other source stays unbound. After reopening, the Audio Region resolves the saved sample rate and frame count. In the earlier CLAP binding run, the GitHub Linux and Windows outputs matched all 3000 reopened stereo frames for each route state.

<a id="元のproduction-wavを両sdkで再束縛する"></a>
## Bind the original Production WAV in both SDKs

The SDK binds an explicitly supplied original WAV to an unbound Production asset. The CLAP reference compared the candidate members from both SDKs and reopened the original audio.

<a id="clapの検出用wavを明示的に再束縛する"></a>
## Explicitly rebind the CLAP detector WAV

Supply the original WAV explicitly. Check its saved hash and audio metadata before adding the Manifest binding. The disabled route stays disabled and the enabled route plays the original detector audio. In the earlier gain-edit run, Linux and Windows matched after both save and Undo.

<a id="素材がない無効なclap経路のゲインを保存してundoする"></a>
## Save and undo gain on a disabled CLAP route with an unbound source

Preview, save, reopen, and undo a gain change on the disabled detector route. The source remains unbound and the audio matches after save and Undo. In the earlier 44.1 kHz run, the GitHub Linux, macOS, and Windows reopens matched all 3000 stereo frames byte for byte.

<a id="素材がない無効なclap検出経路を再オープンする"></a>
## Reopen a disabled CLAP detector with an unbound source

The OSTFP retains the Region and asset IDs while omitting the detector WAV and its Manifest binding. With the route disabled, the program output matches the case with the WAV present. Enabling the same route refuses playback because the source asset is unbound. In the earlier run with the WAV present, the GitHub Linux and Windows outputs matched over all 3000 frames.

<a id="無効にしたclap検出経路を再オープンする"></a>
## Reopen a disabled CLAP detector route

Save the project with the sidechain route disabled and the source channel unmuted. On reopen, verify the saved route against the live port and pass a silent detector signal to the compressor. The stereo program passes through unchanged. In the earlier mute-policy run, the GitHub artifacts from Linux and Windows matched all 3000 reopened stereo frames byte for byte for each policy.

<a id="clapの検出経路がミュートに追従する設定を検証する"></a>
## Verify whether the CLAP detector follows source mute

Use two OSTFP projects with a muted source channel and toggle only followMute on the post-fader route. Following mute silences the detector. The independent route produces the same stereo output as before the source was muted. In the earlier GitHub tap run, Linux and Windows produced byte-identical output for all 3000 reopened stereo frames per tap.

<a id="clapのプリポストフェーダーを再オープンで照合する"></a>
## Verify CLAP pre-fader and post-fader taps after reopening

Mix the same Regions and halve the amplitude with the route gain. The post-fader tap also applies the source channel gain and halves the amplitude again. The two reference hosts and the separate reopen process verify both outputs. In the earlier 44.1 kHz GitHub run, the Linux and Windows exports matched the reopen request and all 3000 stereo frames byte for byte.

<a id="保存したリージョンゲインでclapを再生する"></a>
## Replay CLAP with saved Region gain

Halve the amplitude of the program Region and the later detector Region, and mix the earlier detector Region at unity. Reopen the project using the saved gains and verify the source crop hashes and the resulting audio.

<a id="441-khzで主入力と検出入力を再生する"></a>
## Play program and detector inputs at 44.1 kHz

Added an OSTFP with 44.1 kHz WAVs. Both reference hosts use the same sample rate for the sources and CLAP processing and compare Region positions and the 50 ms release. The audio reopened in a separate process is also verified. The platform comparison also checks the 44.1 kHz reopen request and output PCM. The earlier GitHub distribution check stopped before the CLAP comparison because the API example link pointed to an old line. The TypeScript and JavaScript references were regenerated.

<a id="別プロセスで開き直したclap出力をos間で照合する"></a>
## Compare CLAP output reopened in separate processes across operating systems

Added the native main and detector inputs reopened in a separate process to the Linux, macOS and Windows comparison. The verifier reconstructs the reopen request from the original OSTFP and checks the request hash, input layouts and output audio.

<a id="音声のレイアウトを明記して別プロセスで開き直す"></a>
## Reopen the project in a separate process with explicit audio layouts

Added sample rate and channel order to the CLAP observation. A separate reference adapter reopens the OSTFP with a request for left-right program audio and a mono detector. The test checks both the returned input observation and output audio and rejects reversed stereo order.

<a id="clapのステレオ主入力を保存した位置に配置する"></a>
## Place the stereo CLAP main input at its saved position

The fractional fixture reads the main input through the same placement API as the detector and renders silence outside the saved range. It records each input crop and mixed signal and verifies both offline along with the output audio.

<a id="ネイティブリージョンの配置を一括で取得する"></a>
## Read native Region placements in a batch

Both SDKs can now read multiple placements in one call. They preserve request order and repeated IDs and calculate each boundary once per sample rate. The CLAP reference hosts fetch several detector Regions at once.

<a id="保存したネイティブリージョンの配置をsdkから読む"></a>
## Read saved native Region placement from the SDK

Both SDKs now read exact start and end positions, sample rate and the source crop by Region ID. The CLAP reference hosts use this query in constant-tempo, tempo-change and fractional-frame tests.

<a id="サンプルの間に始まる検出リージョンを再生する"></a>
## Play detector regions that start between samples

Added a fixture with boundaries between samples. Both reference hosts interpolate at the original phase and avoid reading outside the saved source range at its end. The observation includes the exact boundaries and rendered frame count.

<a id="テンポ変更をまたぐ検出リージョンを照合する"></a>
## Compare detector regions that cross a tempo change

Added an OSTFP that changes from 128 to 96 BPM. At 48 kHz the detector Region starts at frame 750 and ends at 2500, compared with 2250 at constant tempo. The reference hosts for both SDKs and the offline verifier checked that source playback continues at the saved sample rate.

<a id="複数リージョンの検出信号を3つのosで照合する"></a>
## Compare a multi-Region detector signal across three operating systems

Added CLAP exports with overlapping regions to the Linux, macOS and Windows comparison job. It verifies each export offline and compares the source crops and placements, mixed detector signal and stereo output. It records the maximum sample difference for each operating system.

<a id="複数リージョンの実clap出力をオフラインで検証する"></a>
## Verify native CLAP output from multiple regions offline

The exported OSTFP now provides enough information to reconstruct the source crops and detector signal and check the observation and stereo output without running CLAP. Windows verified 3,000 frames and rejected a crop at a different position, a repackaged OSTFP with a region unmuted, and changes to the mixed signal or output audio.

<a id="重なる検出リージョンを2つの参考ホストで照合する"></a>
## Compare overlapping detector regions in two reference hosts

The JavaScript reference host reopens the same OSTFP and resolves the region placements and source crops independently. The test compares crop hashes, the mixed detector signal and native CLAP stereo output with the Python test. It exports the OSTFP, audio and observation JSON for comparison.

<a id="重なるオーディオリージョンをclapの検出入力に送る"></a>
## Send overlapping audio regions to a CLAP detector

The Python reference host mixed overlapping regions using the saved placements and source crops in the OSTFP. Muted regions were excluded, and each region fell silent when its source window ended. Added a test comparing stereo output from the native CLAP plug-in.

<a id="デバイスに接続したサイドチェーンを一覧する"></a>
## List the sidechains connected to a device

Both SDKs can read sidechain connections by saved device ID in document order. The list includes disabled connections, and the CLAP and AU reference hosts select their input from it. Restored the Japanese, Spanish and Simplified Chinese Portable DSP heading links flagged by GitHub CI.

<a id="保存済みサイドチェーンの設定をsdkから読む"></a>
## Read saved sidechain controls from the SDK

Both SDKs gained an API that reads the source, destination, saved gain, tap point and mute settings by connection ID. The Windows CLAP reference checked the tap and mute cases. Windows also rechecked the macOS AU gain edit and both reopen captures.

<a id="auのゲイン変更と元の状態をオフラインで照合する"></a>
## Check an AU gain edit against the original offline

A new command checks both SDK archives, the reopen after the gain edit and the reopen of the original OSTFP without starting an AU. With a simulated probe on Windows, it refused a substituted TypeScript edit and an edited capture used as the original reopen result.

<a id="保存したauの検出ゲインを開き直して比較する"></a>
## Reopen and compare a saved AU detector gain

The separate macOS AU host receipt was downloaded and rechecked on Windows. A new test uses both SDKs to save the same AU connection gain and reopens the edited and original OSTFP files. With the simulated Windows probe, a reduction of about 6.02 dB halved the detector signal while preserving state and WAV bytes. The edited native AU output will be checked on macOS.

<a id="別プロセスで取得したauの音声と接続を照合する"></a>
## Check AU audio and routing from a separate host process

The native AU evidence from macOS CI was downloaded and rechecked on Windows, including the OSTFP, observation and four output samples. A new CLI invokes an adapter in a separate process and can recheck the same files and host receipt. On Windows, a simulated adapter verified rejection of modified input, a different port and an altered receipt.

<a id="auの入力範囲と出力の検証結果を保存する"></a>
## Save evidence of AU input crops and output

On macOS the native AU received program and detector samples cropped from saved WAVs and produced the four expected outputs. A new command exports the OSTFP, output PCM and routing and source observation for offline verification. On Windows the simulated probe path rejected changes to the crop, port, state or output.

<a id="保存済みwavをauのメイン入力と補助入力に渡す"></a>
## Feed saved WAVs to the AU program and auxiliary inputs

macOS CI verified the live AU auxiliary binding and four output samples. The new test reads four samples each from two WAVs saved in OSTFP at different source-frame starts and sends them to the program and auxiliary inputs. On Windows, a simulated probe exercised the cuts and both SDKs. The added native render will be checked in macOS CI.

<a id="auの補助入力を検証する参照試験を追加する"></a>
## Add a reference check for an AU auxiliary input

A separately identified AUv3 auxiliary-input variant was added. macOS CI now runs a test that reopens saved state and checks the binding in both SDKs. On Windows, a simulated probe exercised the Python and JavaScript comparison. The native build and audio comparison are pending on macOS.

<a id="vst3の補助入力を保存済みサイドチェーンと照合する"></a>
## Compare a VST3 auxiliary input with a saved sidechain

The Windows reference reopened VST3 and used both SDKs to check its live mono auxiliary input. They matched a mono source and rejected a stereo source and a main input. Four audio samples with the VST3 auxiliary signal applied and the existing gain test also matched.

<a id="保存済みサイドチェーンを実際の入力ポートと照合する"></a>
## Compare a saved sidechain with a live input port

The TypeScript and Python SDKs compare host-observed plug-in identity, port ID and channel count with a saved connection. On Windows, the live CLAP reference verified matching, channel-count mismatch and disabled connections. Live VST3 and AU inputs remain unverified.

<a id="検出入力のチャンネル数を接続前に確認する"></a>
## Check the detector channel count before binding

The new fixture connects a source declared stereo to a live CLAP mono detector. Windows verified that the Python and JavaScript reference clients refuse it before audio processing and that the offline verifier also rejects it. The valid 4,500-frame playback and saved-project comparisons passed.

<a id="複数のサイドチェーン接続から一つを編集する"></a>
## Edit one of several saved sidechain connections

Two instances of the same CLAP effect each had a saved detector connection. The Windows replay compared the TypeScript and Python results and verified that only the second connection changed. The disabled first connection retained its saved values. After reopening, its detector input was silent and its stereo output matched the dry input.

<a id="サイドチェーンの保存済みゲインを検証する"></a>
## Validate the saved sidechain gain

Both SDKs refuse to edit a saved connection with a nonnumeric or out-of-range gain. The reference replay covers those two malformed saved values alongside a valid edit.
