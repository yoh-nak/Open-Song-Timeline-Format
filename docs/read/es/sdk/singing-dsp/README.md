# Singing DSP · C++17 preview

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/singing-dsp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/singing-dsp/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/singing-dsp/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/singing-dsp/README.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Build](#build)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

## en

Use planBreathGate to finish a breath at the next consonant. It keeps an earlier authored ending and reserves the 3 ms fade. Pass host frames after tempo and singer selection.

For chords on one MIDI channel use VocalPolyphony. Up to 16 held notes share the pool. A closure affects one key, bend and expression affect the channel. By default, reject an extra attack if all lanes are held.

After a tempo or singer change, check the gap from vowel closure to the next pickup or release. Leave more than 4 ms. At 48 kHz, 192 frames fail and 193 pass. `validClosureWindow`

VocalFricative holds a host-marked interval of the next recorded onset. Enable it for a closure before a matching consonant. The ordinary closure stays silent.

Enable closures to let っ or ッ silence the preceding vowel before the next pickup. The player retains the note and its pitch controls.

readKanaWord reads Japanese kana directly. timeKanaWord assigns durations without a dictionary. Check the selected bank for each required recording.

timeKatakanaWord allocates elapsed time within a gate using long marks, stress, offglides and support consonants. Explicit host boundaries still take priority.

alignKatakanaWord checks an authored katakana reading against English dictionary syllables. A mismatch leaves the original reading intact and produces no playable prefix.

VocalStress shapes the level of each vowel during held singing. Enable applyStress for dictionary stress in the example. The default keeps previous levels.

splitEnglishWord groups flat English ARPAbet into syllables before lookup. It preserves lexical stress as metadata. The example does not change volume automatically.

reviseWordPronunciation keeps manual syllables separate from a versioned dictionary reading. Re-resolve the original before editing. A changed base rejects the entire edit.

resolveWordPronunciation selects syllables from a versioned host lexicon. Explicit phones take precedence, then the pronunciation lyric, then display text.

timeJapaneseSyllable proposes timing for one explicit English syllable without phone times. Choose the added support vowel and check each recording pickup.

For clusters and final consonants, planJapaneseSyllable lets the host specify each added support vowel and trace every rendered group back to its source phones.

planJapaneseCV proposes Japanese IPA for one explicit English vowel with an optional onset. Inspect onsetChanged and retain the original lyric before accepting a substitution.

For an English diphthong on a five-vowel bank, planVowelGlide proposes two IPA targets without changing the original lyric. Only use the proposal after accepting the approximation.

VowelSpectrum::mode() reports direct, cached or tracking. For tempo-only edits the CLAP example can share a LiveResources reference to compare singer and bank versions, formants, recorded samples, breaths and playback mode before switching. Keep the reference private in memory. Source verification remains with the host.

For short buffers, the CLAP host can precompute outgoing audio at each checkpoint with prepareHandoffs and use handoffPrepared at the cut. VocalRevisionFade::chain keeps a previous fade audible when two edits overlap. The host must prepare both instances before use.

For a tempo change that alters synthesized consonant duration, prepare another instance and switch with LiveTimeline::handoff in the CLAP example. VocalRevisionFade retains about 5 ms of outgoing audio for repeatable seeks. Two instances are needed during preparation.

When tempo changes during a held note, retimeHeldTargets adjusts the remaining vowel targets in output frames. A pickup already playing retains its vowel arrival. The CLAP host example uses LiveTempo::stageHeld for one raw MIDI note with CC22 changes. Rebuild explicitly timed synthesis rows separately.

Use VocalAction::gestureDepth to adjust marked pitch gestures and accents per channel during playback. Keep scaleCurve and scaleAccent false for fixed data. The CLAP example maps CC23 to a 15 ms transition. Rebuild clients.

For recorded vowels with vibrato, select VowelSpectrum::Mode::tracking. The CLAP example uses live-spectrum/3. Keep the mode and phase choice per row in LiveRecall::Slot::delivery and restore them before activation. The default remains ordinary sample playback. Rebuild C++ clients. Processing deadlines are not guaranteed.

Use VowelSpectrum::Mode::cached to reuse cycles while pitch holds. Pitch changes start with direct summation. Direct mode remains available. Two voices using 11 Japanese recordings processed faster with caching, with deadline misses at 96 kHz in 113-frame calls.

Select VowelSpectrum for pitch changes during playback. Analyze a recording and its vowel marker before activation. Bend and pitch curves drive the vowel oscillator while the consonant retains its duration and resonances are sampled at their original frequencies. Singing naturalness has not been evaluated.

Opt in both recordings for phase matching when joining steady vowels. Playback may skip less than one cycle of the incoming vowel without moving the note. Leave it off for consonants, breath or a nonperiodic attack.

To reuse a steady recorded vowel at a different pitch, call transposeRecordedVowel before playback. The prefix and duration are preserved. The host verifies the singer and bank version and supplies measured tuning. Only monophonic material is supported. This operation cannot change pitch during playback.

Layer vibrato, scoop and fall on the same note. Keep all breakpoints, interpolate each lane linearly and sum in cents. Overlap within one kind is rejected. Accent scales gain separately.

Use time windows for scoop, vibrato and fall. Count host frames from the trigger including pickup. The host example rejects conflicts with authored pitch. One accent per note leaves separate breath playback unaffected. Rebuild after tempo edits.

A DAW or instrument can synthesize a lead and harmony with independently selected singers. The [installed consumer](../../../../../sdk/singing-dsp/example/main.cpp) plays a Japanese reading and an explicit IPA vowel. The 20 ms consonant begins at 30 ms and both vowels start at 50 ms. Prepare banks and lyrics off the audio thread. Keep borrowed data alive through reset. The host owns score conversion, device routing and automation. The engine accepts a limited phonetic inventory. It does not infer arbitrary readings or guarantee a real-time deadline.

## ja

次の子音までに息を終えるには planBreathGate を使います。指定した終了位置が早ければそのまま保ち、3 msのフェードを含めます。テンポと歌手を反映した出力フレームを渡します。

同じMIDIチャンネルで和音を歌わせるにはVocalPolyphonyを使います。全チャンネル合計で最大16音を保持します。促音は鍵ごと、ピッチベンドと音量はチャンネルごとに反映し、既定では全音が保持中なら追加の発音を拒否します。

テンポや歌手を変更したら、促音で母音を閉じてから次の子音の先行開始または離鍵までに4 msを超える余裕があるか確認します。48 kHzでは192フレームは不足し、193フレームで通ります。 `validClosureWindow`

VocalFricative は、次の子音の録音からホストが指定した区間を促音の間だけ繰り返します。指定がない閉鎖区間は従来どおり無音です。

促音の処理を有効にすると、「っ」「ッ」で直前の母音を絞り、次の子音が始まるまで無音にします。音符とピッチ制御は維持します。

readKanaWord は日本語のカナを直接読み、timeKanaWord は辞書を使わずに発音時間を配分します。指定した音源に各発音の録音があるかは別に確認します。

timeKatakanaWord は長音・強勢・二重母音の後半・補助子音に応じて、音符の長さを実時間で配分します。ホストが明示した時刻を優先します。

alignKatakanaWord は手入力のカタカナ読みを英語辞書の音節と照合します。一部だけが一致した場合は元の読みを保ち、途中までの再生データを返しません。

VocalStress は、音符を保ったまま母音ごとに強弱を付けます。接続例で辞書の強勢を使う場合は applyStress を有効にします。既定では従来の音量を保ちます。

splitEnglishWord は英語辞書の ARPAbet 音素列を検索前に音節へ分けます。強勢は音節ごとに記録し、接続例では自動で音量を変えません。

reviseWordPronunciation は、辞書から得た元の発音と音節ごとの手修正を分けて保持します。編集時に元の歌詞を再検索し、辞書の版や発音が変わっていたら修正全体を拒否します。

resolveWordPronunciation はホストが指定した版の辞書から音節を取り出します。手入力の音素を優先し、音素がないときは読み、読みもないときは表示歌詞を使います。

timeJapaneseSyllable は音素時刻のない英語1音節を対象に、主母音の開始位置を保って発音時刻を提案します。補助母音はホストが選び、録音ごとの先行時間を反映できます。

planJapaneseSyllable は連続子音と語末子音に補う母音をホストが指定できる機能です。補助母音を明示し、元の音素の位置を保持します。

planJapaneseCV は英語の母音とその前の子音を日本語音源用の IPA に近似します。onsetChanged で子音の変化を確認し、元の歌詞と発音を保持してから適用します。

五母音の音源で英語の二重母音を歌うときは planVowelGlide が2つの IPA 音を提案します。元の歌詞や読みは保持し、近似を許可したときだけ使います。

VowelSpectrum::mode() で direct・cached・tracking を取得できます。テンポのみの編集では、CLAP 例の LiveResources を共有して、歌手・音源の版、フォルマント、録音、ブレス、再生方式を切替前に照合できます。参照データはメモリ内に限定し、音源の出所はホスト側で確認します。

短いバッファでは、CLAP ホスト例の prepareHandoffs で各再開位置の音声を事前計算し、handoffPrepared で切り替えられます。移行が重なるときは VocalRevisionFade::chain で最初のフェードも反映します。両インスタンスの事前準備が必要です。

テンポ変更で合成する子音の長さも変わる場合は、別のインスタンスで再準備し、CLAP 例の LiveTimeline::handoff で切り替えます。VocalRevisionFade は旧音声を約5ミリ秒分保持し、切替区間へのシークでも同じ音を再現します。準備中は2つのインスタンスが必要です。

音を伸ばす途中でテンポが変わったときは、retimeHeldTargets で後続の母音位置を出力フレーム単位で調整できます。子音が鳴り始めたら直後の母音位置も固定します。CLAP ホスト例の LiveTempo::stageHeld は CC22 で発音をつなぐ MIDI 1音が対象です。合成時刻を明示した行は再準備します。

再生中に表情の強さを変えるには、チャンネルごとに VocalAction::gestureDepth を送ります。調整する音程とアクセントだけに scaleCurve と scaleAccent を指定します。CLAP 例では CC23 で約15ミリ秒かけて変化します。再ビルドが必要です。

録音母音にビブラートをかける場合は VowelSpectrum::Mode::tracking を選べます。CLAP 例では live-spectrum/3 を使います。各行のモードと位相合わせをホストの LiveRecall::Slot::delivery に保存し、有効化前に復元します。省略時は通常の録音再生です。C++ 側の再ビルドが必要です。処理期限の保証はありません。

録音母音の音程がしばらく一定なら、VowelSpectrum::Mode::cached で周期波形を再利用できます。音程変更直後は直接計算します。従来の直接計算も選べます。日本語録音11件の2声試験では処理時間が短縮しましたが、96 kHz・113フレームでは処理期限超過がありました。

発声中の音程操作には VowelSpectrum を選べます。ホストが録音と母音開始位置を渡し、再生前に倍音を解析します。再生中は子音の長さを保ち、母音の共鳴を元の周波数に近づけながらベンドや音高カーブを適用します。実際の歌声の自然さは未評価です。

録音母音をつなぐ際は、両方の音で位相合わせを有効にできます。対象は先頭から周期的な母音が続く素材です。次の母音の読み出しを1周期未満進め、音符時刻を保ちます。子音やブレスを含む素材では無効のままにしてください。

録音素材の先行子音と長さを保ったまま母音を別の音高で使うには、再生前に transposeRecordedVowel を呼びます。ホストが歌手と素材の版を照合し、測定済みの基準音高を渡します。持続する単音の母音に限定し、発音途中の移調には使いません。

同じ音符のビブラート、しゃくり、フォールを重ねられます。各奏法の制御点をすべて残し、点の間を線形補間してセント単位で加算します。同じ種類の区間が重なる場合は拒否します。アクセントは独立して音量に掛かります。

音符ごとにしゃくり、ビブラート、フォールの区間を指定できます。開始・終了は先行子音を含む発音開始からのホストフレームです。手入力ピッチとの競合は接続例で拒否します。アクセントは1音符1区間で、別系統の息には掛かりません。テンポ変更後は再準備してください。

DAWやプラグインから主旋律とコーラスに別々の歌手を指定できます。[インストール後の使用例](../../../../../sdk/singing-dsp/example/main.cpp)では主旋律に「さ」の読み、下声にIPAの「i」を指定します。再生開始から30 msで子音が始まり、50 msで両声部の母音がそろいます。音源と発音はオーディオ処理の前に準備し、参照する素材はリセットまで保持します。スコアの変換、機器への出力、オートメーションはホストが担当します。対応音素は限定され、任意の文字列の読み推定や実時間の処理期限は保証しません。

## es

Use planBreathGate para terminar la respiración al empezar la consonante. Conserva un final anterior y reserva 3 ms para el fundido. Indique cuadros de salida tras elegir tempo y voz.

Use VocalPolyphony para acordes en un canal MIDI. Hay 16 voces en total. El cierre afecta a una tecla, la afinación y la expresión al canal. Por defecto se rechaza el nuevo ataque si se sostienen las 16 voces.

Tras cambiar el tempo o la voz, deje más de 4 ms entre el cierre de la vocal y el comienzo de la consonante anticipada o el fin de la nota. A 48 kHz se rechazan 192 cuadros y se aceptan 193. `validClosureWindow`

VocalFricative sostiene un intervalo del ataque siguiente marcado por el anfitrión. Se activa en el cierre antes de la consonante. Sin indicación se conserva el silencio.

Active los cierres para silenciar la vocal anterior a っ o ッ hasta el ataque siguiente. Se conservan la nota y los controles de tono.

readKanaWord lee kana japonés y timeKanaWord distribuye el tiempo sin diccionario. Compruebe cada grabación en el banco seleccionado.

timeKatakanaWord distribuye el tiempo de la nota según el alargamiento, el acento, el final del diptongo y las consonantes. Prevalecen los límites explícitos del anfitrión.

alignKatakanaWord coteja una lectura en katakana con sílabas del diccionario inglés. Si hay discrepancias conserva el original y no entrega un fragmento reproducible.

VocalStress ajusta el nivel de cada vocal durante una nota sostenida. Active applyStress para usar el acento del diccionario en el ejemplo. El nivel anterior se conserva por defecto.

splitEnglishWord separa una secuencia inglesa ARPAbet en sílabas antes de la consulta. Conserva el acento léxico como metadato. El ejemplo no ajusta el volumen automáticamente.

reviseWordPronunciation separa las sílabas editadas de la lectura del diccionario. Vuelva a resolver la palabra antes de editar. Si cambia la base, se rechaza toda la edición.

resolveWordPronunciation selecciona sílabas del diccionario versionado del anfitrión. Se priorizan los fonemas explícitos, después la lectura y finalmente el texto visible.

timeJapaneseSyllable propone tiempos para una sílaba inglesa explícita sin marcas temporales. El anfitrión elige la vocal de apoyo y aporta las anticipaciones de las grabaciones.

Para grupos consonánticos y consonantes finales, planJapaneseSyllable permite especificar cada vocal de apoyo y conservar la posición de los fonemas originales.

planJapaneseCV propone IPA japonés para una vocal inglesa explícita con consonante inicial opcional. Revise onsetChanged y conserve la letra y la pronunciación originales.

Para un diptongo inglés en un banco de cinco vocales, planVowelGlide propone dos sonidos IPA. Conserva la letra y la lectura. Aplique la aproximación solo si se acepta.

VowelSpectrum::mode() indica direct, cached o tracking. Al editar solo el tempo, el ejemplo CLAP permite compartir LiveResources para comparar versiones de voz y banco, formantes, muestras, respiraciones y modo. Mantenga la referencia privada en memoria. El anfitrión verifica el origen.

Para bloques cortos, prepare las continuaciones de cada punto con prepareHandoffs y use handoffPrepared en el ejemplo CLAP. VocalRevisionFade::chain conserva la transición anterior cuando dos cambios se solapan. Prepare ambas instancias antes del uso.

Si el cambio de tempo altera la duración de una consonante sintetizada, prepare otra instancia y use LiveTimeline::handoff en el ejemplo CLAP. VocalRevisionFade conserva unos 5 ms del audio anterior para reproducir la transición al saltar. La preparación requiere dos instancias.

Si cambia el tempo de una nota sostenida, retimeHeldTargets reajusta las vocales restantes en muestras de salida. Una consonante ya iniciada conserva la llegada de su vocal. LiveTempo::stageHeld admite una nota MIDI con CC22 en el ejemplo CLAP. Prepare de nuevo las filas de síntesis con tiempos explícitos.

VocalAction::gestureDepth ajusta por canal los gestos de altura y acentos seleccionados durante la reproducción. Deje scaleCurve y scaleAccent desactivados para datos fijos. El ejemplo CLAP aplica CC23 en unos 15 ms. Recompile el cliente.

Para vocales grabadas con vibrato se puede usar VowelSpectrum::Mode::tracking y live-spectrum/3 en el ejemplo CLAP. Guarde el modo y la alineación de fase por fila en LiveRecall::Slot::delivery y restáurelos antes de activar. Por defecto se reproduce la muestra normal. Recompile el cliente C++. No se garantizan plazos.

VowelSpectrum::Mode::cached reutiliza ciclos al mantener la altura. Al cambiarla se vuelve al cálculo directo, que sigue disponible. En dos voces con 11 grabaciones japonesas bajó el tiempo de proceso. Hubo retrasos a 96 kHz con bloques de 113.

Use VowelSpectrum para cambios de tono durante la reproducción. Analice la grabación con la marca de inicio de vocal antes de activar. Las curvas y la rueda de tono controlan la vocal conservando la duración de la consonante y buscando mantener las resonancias. No se ha evaluado la naturalidad.

Active el ajuste de fase en ambas grabaciones al enlazar vocales periódicas. Se puede omitir menos de un ciclo al inicio de la segunda sin desplazar la nota. Desactívelo para consonantes, respiraciones o ataques no periódicos.

Para reutilizar una vocal estable a otra altura, llame a transposeRecordedVowel antes de reproducir. Se conservan el inicio y la duración. El anfitrión verifica cantante y versión del banco y aporta la afinación medida. Solo admite material monofónico y no cambia la altura durante la reproducción.

Combine vibrato, entrada ascendente y caída en una nota. Se conservan los puntos de cada técnica y se suman los valores en cents tras interpolarlos linealmente. Se rechazan intervalos superpuestos del mismo tipo. El acento regula la ganancia por separado.

Asigne intervalos de entrada ascendente, vibrato y caída en cuadros desde el ataque, incluida la consonante anticipada. El ejemplo rechaza conflictos con el tono escrito. Un acento por nota no altera la respiración separada. Vuelva a preparar al cambiar el tempo.

Una DAW o un instrumento puede elegir cantantes distintos para melodía y armonía. El [ejemplo instalado](../../../../../sdk/singing-dsp/example/main.cpp) combina una lectura japonesa y una vocal IPA. La consonante comienza a los 30 ms y ambas vocales a los 50 ms. Prepare bancos y letras fuera del hilo de audio y conserve los datos hasta el reinicio. La aplicación convierte la partitura, dirige el audio y gestiona la automatización. El inventario fonético es limitado. No se garantizan lecturas arbitrarias ni plazos de tiempo real.

## zh

使用 planBreathGate 让呼吸在下一个辅音起点结束。保留更早的指定终点并预留 3 ms 淡出。请传入已应用速度和歌手设置的输出帧位置。

用 VocalPolyphony 在同一 MIDI 通道演唱和弦。所有通道共享 16 个音位。闭合只作用于指定琴键，弯音与表情作用于整个通道。默认在 16 音全部保持时拒绝新起音。

更改速度或歌手后，从元音闭合到下一个辅音提前起音或松键须超过 4 ms。48 kHz 下拒绝 192 帧，接受 193 帧。 `validClosureWindow`

VocalFricative 在促音期间循环宿主标记的下一辅音录音片段。未指定时闭锁段仍为静音。

启用促音处理后，っ或ッ会使前一元音渐弱至静音，直到下一辅音开始。保留音符和音高控制。

readKanaWord 直接读取日语假名，timeKanaWord 无需词典即可分配时长。请另行检查指定音库中的录音。

timeKatakanaWord 根据长音、重音、双元音后半部及辅助辅音分配音符内的实际时间。宿主指定的边界优先。

alignKatakanaWord 将手写片假名读音与英语词典音节对齐。若仅部分匹配，保留原始读音且不输出可播放的片段。

VocalStress 在持续音符内逐个调整元音强弱。示例中启用 applyStress 可应用词典重音，默认保留原音量。

splitEnglishWord 在查询之前将英语 ARPAbet 音素序列拆分为音节。保留每个音节的重音信息，示例不会自动调整音量。

reviseWordPronunciation 将手动修改的音节与词典原读音分开保存。编辑前请重新查询原词，若基础数据已变更则拒绝整次修改。

resolveWordPronunciation 从宿主提供的指定版本词典中选择音节。优先使用手工音素，其次是读音，最后才是显示歌词。

timeJapaneseSyllable 为没有音素时刻的单个英语音节提议时间，保留主元音起点。宿主选择辅助元音并提供录音提前量。

处理连续辅音和词尾辅音时，planJapaneseSyllable 允许宿主指定每个辅助元音，并保留原始音素位置。

planJapaneseCV 将显式英语元音和可选的起始辅音近似为日语音库的 IPA。应用前检查 onsetChanged，保留原歌词与发音。

用五元音音库唱英语双元音时，planVowelGlide 提议两个 IPA 音。保留原歌词和读音，仅在接受近似发音后使用。

VowelSpectrum::mode() 返回 direct、cached 或 tracking。仅修改速度时，CLAP 示例可共享 LiveResources，在切换前核对歌手和音库版本、共振峰、录音、呼吸及回放模式。参考数据仅在内存中保留，宿主验证来源。

使用短缓冲区时，CLAP 宿主示例可用 prepareHandoffs 预先计算各检查点的延续音，再用 handoffPrepared 切换。两次过渡重叠时，VocalRevisionFade::chain 会保留前一次淡变的效果。须提前准备两个实例。

变速影响合成辅音的长度时，请在另一实例中重新准备，再用 CLAP 示例的 LiveTimeline::handoff 切换。VocalRevisionFade 保留约 5 毫秒的旧音频，跳转到过渡段时可重现相同的声音。准备期间需要两个实例。

长音中变速时，retimeHeldTargets 按输出帧调整后续元音位置。辅音已开始则固定紧随其后的元音时刻。CLAP 宿主示例 LiveTempo::stageHeld 处理一条由 CC22 连接发音的 MIDI 音符。显式定时的合成行须重新准备。

播放时可通过 VocalAction::gestureDepth 逐通道调节指定音高与重音的强度。固定数据保持 scaleCurve 和 scaleAccent 关闭。CLAP 示例用 CC23 在约 15 毫秒内过渡。需重新编译。

带颤音的录音元音可选 VowelSpectrum::Mode::tracking，CLAP 示例使用 live-spectrum/3。宿主用 LiveRecall::Slot::delivery 逐行保存模式和相位对齐选项，在激活前恢复。默认普通采样回放。需重新编译 C++ 客户端，不保证实时期限。

音高稳定时可选 VowelSpectrum::Mode::cached 复用周期波形。变调后先直接计算，仍可选用原直接模式。11 个日语录音的双声部试验中处理时间缩短，但 96 kHz、113 帧时出现超时。

发声中变调可选用 VowelSpectrum。激活前按录音和元音起点分析谐波。播放时弯音和音高曲线控制元音振荡器，保持辅音时长并尽量保留原共鸣频率。尚未评估歌声自然度。

连接稳定的录音元音时，可为前后两音启用相位对齐。后一元音的读取起点可前移不到一个周期，音符时间保持不变。含辅音、呼吸或非周期起音时请保持关闭。

播放前调用 transposeRecordedVowel 可移调平稳的单声部录音元音，保留前导辅音和总时长。宿主核对歌手及音库版本并传入实测音高。此操作不支持在播放中变调。

同一音符可叠加颤音、上滑和下滑。保留各技法的控制点，分别线性插值后按音分相加。同类区间重叠时拒绝处理。重音单独控制增益。

可按音符指定上滑、颤音和下滑区间。从含先行辅音的触发点起算宿主帧。示例拒绝与手动音高冲突的指令。每个音符限一个重音区间，独立呼吸声不受影响。修改速度后需重新准备。

DAW 或插件可以为主旋律与和声分别指定歌手。[安装后示例](../../../../../sdk/singing-dsp/example/main.cpp)使用日语读音和显式 IPA 元音。辅音在 30 ms 开始，两个声部的元音在 50 ms 对齐。在音频线程之外准备音库与歌词，并保留引用的数据直到重置。宿主负责转换歌曲文件、输出和自动化。音素范围有限，不保证任意文本的读音推断或实时处理时限。

## Build

Run in the directory containing this README. Use a C++17 toolchain with lock-free 64-bit atomics and CMake 3.20 or newer. No plugin SDK or Python runtime is required for this consumer.

~~~sh
cmake -S . -B build/lib
cmake --install build/lib --prefix "$PWD/build/install"
cmake -S example -B build/client -DCMAKE_PREFIX_PATH="$PWD/build/install"
cmake --build build/client --config Release
ctest --test-dir build/client -C Release --output-on-failure
~~~

Use find_package(ostf_singing CONFIG REQUIRED), link ostf::singing and include [ostf/singing.hpp](../../../../../sdk/singing-dsp/include/ostf/singing.hpp). All declarations use namespace ostf::singing. Rebuild consumers when changing headers. No stable binary ABI is offered. Existing repository example headers provide source aliases and now require the SDK tree. Use the installed headers for independent products.

## API

### [BreathGate planBreathGate(unsigned rate, std::int64_t start, std::int64_t end, std::int64_t pickup=INT64_MAX) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/held_timing.hpp)

Use a single signed host-frame clock. end is exclusive. pickup is the actual attack after subtracting preutterance. Omit it to allow overlap. This allocation-free helper computes timing only. On BreathGate::Status::ok, send VocalAction::airStop at fade, check that the packet has at least required48 source frames and expect silence from the breath at end. [Executable boundaries](../../../../../sdk/singing-dsp/example/main.cpp).

|48 kHz start|authored end|pickup|fade|end|required48|
|---|---|---|---|---|---|
|600|3600|3000|2856|3000|2400|
|600|2400|3000|2256|2400|1800|

Status::invalid means reversed endpoints or unsupported rate (use 44100, 48000 or 96000). Status::tooShort means no room beyond the rounded fade. Status::limit means the resulting interval exceeds ten seconds. Discard output fields on failure. Existing callers keep their own overlap policy.


### [VocalPolyphony](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp)

Optional C++ source API. Continue using VocalPlayer for single-line, cross-key legato. No heap allocation or locking in playback. Pin sample and expression data through reset. Use exclusive access.

```cpp
ostf::singing::VocalPolyphony player;
if (!player.reset(48000)) return false;
if (!player.dispatch(first) || !player.dispatch(second)) return false;
if (!player.render(mono,256)) return false;
```

Use prepared VocalEvent attacks at offset zero. Split the block at each event, in host order. See [tagged unison and pool tests](../../../../../sdk/singing-dsp/example/main.cpp).

|Call (bool, noexcept)|Use and rejection|
|---|---|
|reset(unsigned hz)|Clear controllers, keys and air. Only 44100, 48000, 96000.|
|dispatch(VocalEvent e)|One-based channel, key and noteId identify an attack. Untagged repeats retrigger. Stale offs are harmless. False on invalid input or no available voice. A release tail may be reused. Controllers reach held notes and future keys. Air plays once per channel.|
|render(float* out,unsigned frames)|Write mono clipped to ±1. Reject null destination and empty span.|
|articulate(VocalEvent phone,bool keepGlide=true)|Change only the addressed held phone. Same constraints as VocalPlayer.|
|closeVowel(unsigned ch,int key,std::int32_t id=-1)|Close one held note. False for missing owner or duplicate.|
|holdFricative(unsigned ch,int key,const VocalFricative& sound,std::int32_t id=-1)|Close with prepared friction. Also reject invalid slice.|
|pitch(unsigned ch,double& midi,uint32_t& remaining) const|Report most recent held pitch and glide frames. False if none.|


[bool validClosureWindow(std::uint64_t vowel, std::uint64_t close, std::uint64_t next, std::uint32_t pickup, unsigned rate) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/held_timing.hpp)

Use absolute frames on one clock at rate Hz. Supply the next vowel and its pickup length, or the release and zero. False for zero rate, closure at or before the current vowel, pickup underflow or insufficient gap. No allocation or mutation. After retimeHeldTargets check a private copy before applying the edit. Existing callers opt in explicitly. [Boundary example](../../../../../sdk/singing-dsp/example/main.cpp).

|48 kHz vowel|close|next|pickup|gap|result|
|---|---|---|---|---|---|
|0|100|492|200|192|false|
|0|100|493|200|193|true|

#### Sustain a fricative until the next recorded onset

[static VocalFricative VocalFricative::prepare(const VocalSample& source, unsigned begin48, unsigned end48, unsigned pickup48) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) borrows an immutable host-verified packet. Select an unvoiced interval [begin48,end48) on the 48 kHz clock of the next onset. Confirm singer, recording identity and sound content on the worker. The SDK bounds the loop and reserves its last frame for interpolation. bool ready() const noexcept is false for missing PCM, a nonzero origin, embedded breath, less than 240 frames, end beyond pickup, pickup beyond the packet or past the start of a sustained vowel loop.

```cpp
auto hold = VocalFricative::prepare(next.sample, first, end, pickup);
if (!hold.ready()) return false;
// Audio thread at closure, using the current note's key and owner
if (!player.holdFricative(1, key, hold, noteId)) return false;
// At the next pickup, use articulate(next) or dispatch the new note.
```

[bool VocalPlayer::holdFricative(unsigned channel, int key, const VocalFricative& sound, std::int32_t noteId = -1) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) uses closeVowel ownership checks. An invalid interval or wrong owner returns false without closing. Noise starts at the held level and follows channel expression at a fixed packet rate. The next attack, articulation or release ends the loop with a short fade. Keep source bytes alive while referenced, including saved checkpoints. Rebuild for the changed player layout. Existing closeVowel calls retain silent closures. See [guarded interval test](../../../../../sdk/singing-dsp/example/main.cpp).


#### Close the vowel inside a held note

[KanaWord readKanaWord(const FormantLyric& input, bool allowClosures)](../../../../../sdk/singing-dsp/include/ostf/singing/kana_word.hpp) adds an opt-in path on the worker. With true, a single small tsu attaches to the preceding unit, extends its byte range and sets closureAfter. Leading or repeated small tsu return closure. A following long mark returns kana. The one-argument API still rejects small tsu. Rebuild the header-only consumer.

```cpp
auto word = readKanaWord({"まっか",{},"ja"},true);
auto timing = timeKanaWord(word,0,2,24800);
auto cut = kanaVowelFrames(word.units[0],timing.edges48[1]);
// Render to cut, close the vowel, then articulate the next packet at its pickup.
```

[uint32_t kanaVowelFrames(const KanaWord::Unit& unit, uint32_t frames48) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/kana_word.hpp) splits one timed interval into voiced and closed portions. Pass the difference of two edges. A closure weighs 0.48 ordinary mora. Returns the whole length without a closure or zero on collapsed timing or invalid mora count. Subtract the next packet pickup from the next target when scheduling the restart.

| まっか | ま | っ | か |
| --- | --- | --- | --- |
| 48 kHz target frames | 0 | 10000 | 14800 |

[bool VocalPlayer::closeVowel(unsigned channel, int key, std::int32_t noteId = -1) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) runs at a frame boundary on the audio thread. Use one-based channel, MIDI key and matching owner. A 3 ms linear ramp silences the sustained lane. Air remains independent. The next articulate or attack opens the lane. No new packet is consumed at closure. False for invalid channel/key, missing or wrong owner, repeated closure, released or deferred voice. Keep borrowed PCM alive while closed. Check [sample-level tests](../../../../../sdk/singing-dsp/example/main.cpp). Isolated fricative holds require separate materials.


#### Prepare a literal Japanese reading

[KanaWord readKanaWord(const FormantLyric& input)](../../../../../sdk/singing-dsp/include/ostf/singing/kana_word.hpp) runs on the preparation worker. For ja or ja-JP choose an explicit pronunciation when present, otherwise display text. Preserve both strings. Explicit phones still use the previous phone path. The new opt-in parser accepts hiragana, katakana, common combining voicing marks, palatalized pairs and selected small vowels. The bank must match each exact IPA onset and nucleus.

```cpp
using namespace ostf::singing;
auto kana = readKanaWord({"愛称","まーな","ja-JP"});
auto gate = timeKanaWord(kana,0,2,57000);
// Successful relative boundaries in 48 kHz frames are 0, 38000, 57000.
```

On Issue::ok, render is a WordPronunciation with one owned Japanese unit per attack or continuation, no lexicon key and a display or reading source. units records byteOffset and bytes in the chosen UTF-8 string, morae including length marks, nasal and support. On failure check byteOffset and issue. input covers missing text, empty reading, NUL in display or explicit phone fields. language rejects other locales. kana identifies unsupported writing or a leading length mark. closure reports small tsu requiring separate closure handling. limit caps 768 bytes and 64 units. No partial result, kanji conversion or recording substitution.

[KatakanaTiming timeKanaWord(const KanaWord& word, unsigned first, unsigned count, uint32_t duration48)](../../../../../sdk/singing-dsp/include/ostf/singing/kana_word.hpp) takes a successful unmodified result and a zero-based slice for one note. edges48 contains count plus one cumulative 48 kHz boundaries rounded to nearest frame, ties upward. Check alignment, range or duration errors and the absolute unit. A nasal has 72 percent weight. In literal katakana with a single extended unit surrounded only by トドスフクグブプムル, support weight increases from 40 to 100 percent between 45 and 115 ms per mora. A distinct reading, hiragana and compound units keep ordinary weighting. [Consumer checks](../../../../../sdk/singing-dsp/example/main.cpp).

| ストリート | ス | ト | リー | ト |
| --- | --- | --- | --- | --- |
| 200 ms | 25 ms | 25 ms | 125 ms | 25 ms |
| 800 ms | 160 ms | 160 ms | 320 ms | 160 ms |


#### Time a written reading across a tempo change

[KatakanaTiming timeKatakanaWord(const KatakanaWord& word, unsigned first, unsigned count, uint32_t duration48)](../../../../../sdk/singing-dsp/include/ostf/singing/katakana_word.hpp) runs on a worker. Pass a successful unmodified alignment, the first zero-based rendered link and the number assigned to this note. Compute duration48 from the difference between tempo-mapped endpoints at 48 kHz.

```cpp
using namespace ostf::singing;
auto flat = splitEnglishWord({"host","1","a"},"en","mama",{"M","AA1","M","AH0"});
auto word = alignKatakanaWord({"mama","マーマ","en"},flat.entry.key,{flat.entry});
auto time = timeKatakanaWord(word,0,2,57000);
// On KatakanaTiming::Issue::ok, edges48 contains 0, 41595, 57000.
```

Each long mark adds one mora. A primary nucleus in a multisyllabic word weighs 1.35 per mora, a written offglide 0.5 and other nuclei 1. Support consonants reserve 32, 49 or 69 ms each according to articulation. The total reserve is capped at 55 percent for mixed gates. A consonant-only slice uses the whole gate. ツ linked to T S receives both durations. For N D Z written ンズ the D has no separate duration. The allocation follows the source alignment even after a bank phone edit. Re-align for a different reading. This option is independent of gain.

On success edges48 contains count plus one relative boundaries including zero and duration48. Round the consonant budget and each cumulative share to nearest frame, ties upward. Map the targets through the tempo clock before subtracting packet pickups. Reject collapsed targets. Issues alignment, range and duration cover unusable alignment data, invalid slices and impossible positive intervals. unit identifies the absolute link when available. Failures return no edges. No score changes. [Consumer checks](../../../../../sdk/singing-dsp/example/main.cpp).


#### Preserve written Japanese vowels with an English dictionary

[KatakanaWord alignKatakanaWord(const FormantLyric& source, const LexiconKey& key, const std::vector<LexiconEntry>& candidates)](../../../../../sdk/singing-dsp/include/ostf/singing/katakana_word.hpp) runs on a worker. Call explicitly when display text supplies the exact English dictionary key and the pronunciation field contains an authored Japanese reading. Ordinary resolveWordPronunciation still looks up a supplied pronunciation first.

```cpp
using namespace ostf::singing;
auto word = splitEnglishWord({"host","1","v"},"en","not",{"N","AA1","T"});
auto plan = alignKatakanaWord({"not","ノット","en"},{"host","1"},{word.entry});
if (plan.issue == KatakanaWord::Issue::ok) {
    // Two Japanese units. The written o survives. No second attack for ッ.
    auto first = resolveLyric(plan.render.syllables.front());
}
```

| Reading | UTF-8 bytes | ARPAbet | Role | Japanese IPA |
| --- | --- | --- | --- | --- |
| ノ | [0,3) | N AA | nucleus | n o |
| ット | [3,9) | T | support | t o |

dictionary retains the resolved English base. render contains explicit Japanese IPA units with original text and full reading, one per link. Link.syllable and firstPhone are zero-based within the dictionary word and syllable. phoneCount counts source tokens. byteOffset and bytes address the original UTF-8 reading. Roles are support, nucleus and offglide. A written second vowel may refer to the same dictionary token. Only nuclei inherit stress. Long marks extend the preceding span. The host supplies timing. A small ッ before a matching final stop belongs to its span. Written ツ may span T S and ズ may span D Z after N. Supports selected precomposed katakana from the single-kana inventory plus ズ, including written o for AA and トル for unstressed T AH L. This is a Japanese approximation. Check bank availability separately.

Check issue before use. input rejects absent readings, explicit phones and languages outside en, en-US and en-GB. limit caps the reading at 192 bytes. lookup exposes dictionary.issue. alphabet requires arpabet. sequence requires one supported nucleus per normalized syllable. kana identifies unsupported writing, mismatch an incomplete match. byteOffset identifies the failing byte or end, syllable the dictionary index during matching. No partial render or links. Preserve both inputs on failure. Existing callers can ignore this opt-in API. See [executable checks](../../../../../sdk/singing-dsp/example/main.cpp).


#### Sing two syllables on a held pitch

[VocalStress](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) is an optional VocalEvent field. Set kind to LexicalStress::primary, secondary or unstressed. begin48 is the target vowel offset from packet attack and duration48 is the intended window length, both in 48 kHz frames, independent of pitch and output rate. bool valid() const noexcept requires at least 1440 frames and an end representable by uint32_t. The default unspecified requires both times zero. double gain(double frame48) const noexcept returns a linear multiplier at the given elapsed frame.

```cpp
// Two prepared sustained packets with the same channel, key and note ID
attack.stress = {LexicalStress::primary, 2400, 24000};
phone.stress = {LexicalStress::unstressed, 960, 12000};
if (!player.dispatch(attack)) return false;
// Render up to the next pickup before calling articulate
if (!player.articulate(phone)) return false;
```

The outgoing packet retains its own envelope during the join. The incoming packet starts its clock at zero. Gain returns to unity over 5 ms at the edges. Primary stress rises to about 1.064 at 24% of the window (minimum reference length 80 ms), secondary uses half the boost, and unstressed settles at 0.94. Leave headroom. These are synthesis choices. They do not alter MIDI velocity or pitch. Both calls return false for invalid stress, an elapsed start, a non-looping packet or a simultaneous VocalAccent. A stressed continuation also rejects an unfinished manual accent. Recompile C++ users for the changed object layouts. Empty stress preserves the previous path. See the [consumer](../../../../../sdk/singing-dsp/example/main.cpp).


#### Supply a dictionary without syllable boundaries

[EnglishWord splitEnglishWord(const LexiconKey& key, const std::string& language, const std::string& spelling, const std::vector<std::string>& tokens)](../../../../../sdk/singing-dsp/include/ostf/singing/word_pronunciation.hpp) prepares one candidate on a worker.

```cpp
using namespace ostf::singing;
auto word = splitEnglishWord({"host","1","a"}, "en", "mama", {"M","AA1","M","AH0"});
if (word.issue == EnglishWord::Issue::ok) {
    auto reading = resolveWordPronunciation({"display","mama","en"}, {"host","1"}, {word.entry});
    // reading.stress has primary and unstressed. Phones are M AA and M AH.
}
```

Use exact uppercase tokens. Nuclei are AA AE AH AO AW AY EH ER EY IH IY OW OY UH UW. Consonants are B CH D DH F G HH JH K L M N NG P R S SH T TH V W Y Z ZH. The last consonant between nuclei starts the next syllable. Adjacent vowels separate directly. Leading and trailing consonants stay in the outer syllables. spans gives zero-based begin, nucleus and exclusive end in the original token list. Keep the source tokens for export. The entry strips vowel suffixes and records LexicalStress per syllable (absent, 0, 1, 2 correspond to unspecified, unstressed, primary, secondary). The resolved base retains stress through phone edits. Changing stress invalidates prior revisions.

Check issue before using entry. invalid covers missing or NUL-containing dictionary ID, version, variant or spelling. language permits en, en-US and en-GB. unknown reports an unrecognized token, stress rejects misplaced or repeated digits and values above 2, noNucleus covers empty and consonant-only words. limit caps 64 syllables, 33 tokens each and 2112 overall. token is zero-based for local failures, otherwise zero. No partial result. A target voice may still lack a recognized consonant. Check renderer diagnostics separately.

Existing pre-split candidates remain valid with an empty stress vector. Optional stress must have one valid value per syllable or lookup returns invalid. Recompile the header-only consumer. No score change or dictionary distribution. [Runnable checks](../../../../../sdk/singing-dsp/example/main.cpp).


#### Correct one syllable without changing the lyrics

[WordRevision reviseWordPronunciation(const WordPronunciation& current, const WordPronunciation& expected, const std::vector<SyllableEdit>& edits)](../../../../../sdk/singing-dsp/include/ostf/singing/word_pronunciation.hpp) runs on a worker. Continue the dictionary example below.

```cpp
auto fresh = resolveWordPronunciation(input, {"host","1"}, {entry});
auto revision = reviseWordPronunciation(fresh, result, {{1,"ipa",{"n","ɑ"}}});
```

Supply two successful resolver outputs. Save expected with the edit and recompute current from the host inputs. Each SyllableEdit replaces the alphabet and all tokens at a zero-based index. On Issue::ok, effective contains all syllables and manual flags mark edited units or originally manual input. Keep the original and the edits separately. Pass an empty list to restore the original. Existing callers need no edits. No persisted score field or ABI change.

Failures return empty vectors. invalid indicates unsuccessful lookup or empty base. stale covers changed source, dictionary identity, version, variant, count, text, reading, language, alphabet or phones. range and duplicate identify bad indices. alphabet and phones use the resolver's structural rules. limit covers more than 64 edits, 64 syllables or 33 phones per edit. syllable identifies the offending index for local failures and defaults to zero for word errors. Target support is checked during rendering. See the [consumer](../../../../../sdk/singing-dsp/example/main.cpp).


#### Resolve host dictionary candidates

[WordPronunciation resolveWordPronunciation(const FormantLyric& input, const LexiconKey& requested, const std::vector<LexiconEntry>& candidates)](../../../../../sdk/singing-dsp/include/ostf/singing/word_pronunciation.hpp) runs on a worker. Supply the host's candidate shortlist. Each entry gives a dictionary ID, version, variant, language, spelling, alphabet and token lists already separated into syllables.

```cpp
using namespace ostf::singing;
FormantLyric input{"display","mama","en"};
LexiconEntry entry{{"host","1","a"},"en","mama","arpabet",{{"M","AA"},{"M","AH"}}};
auto result = resolveWordPronunciation(input, {"host","1"}, {entry});
```

On Issue::ok, source is display, reading or manual. selected identifies the dictionary and variant, or stays empty for manual input. Each owned syllable retains the original text and reading and supplies its own alphabet and tokens. Keep source and provenance separately when editing. A manual sequence is one unit. If either alphabet or symbols is present, no dictionary fallback occurs. A present empty reading cannot trigger display lookup. Match exact UTF-8 bytes without case folding or locale fallback. An omitted requested variant permits only a unique match.

Check issue before using any output. invalid covers absent identifiers, empty lookup text or malformed metadata. missing means no matching spelling, locale and requested variant. version identifies a matching candidate in another version. ambiguous rejects multiple matches. alphabet permits ipa or arpabet. phones rejects missing syllables and empty tokens. limit covers more than 4096 candidates, 64 syllables per word or 33 tokens per syllable. Failures return no partial sequence. This is structural selection. The target renderer checks phone support separately. No bundled lexicon, file parser, implicit transcription or change to existing lyric resolution. See [consumer](../../../../../sdk/singing-dsp/example/main.cpp).


#### One syllable without authored timing

[JapaneseSyllable timeJapaneseSyllable(const FormantLyric& input, const std::string& support, uint64_t duration48, const std::vector<uint32_t>& pickups48 = {})](../../../../../sdk/singing-dsp/include/ostf/singing/japanese_cv.hpp) runs on the worker. Pass explicit English tokens, a simple support vowel in the same alphabet and a positive note length from the main vowel to release at 48 kHz. Existing explicit grouping remains available.

```cpp
using namespace ostf::singing;
FormantLyric input{"unit","reading","en","arpabet",{"S","K","AY","N"}};
auto layout = timeJapaneseSyllable(input,"AA",61500,{1400,2000,1900});
```

One recognized vowel token is required. A diphthong is one token. Its immediate preceding consonant joins it. Every remaining consonant receives the requested audible support vowel. The result is an approximation and requires host acceptance. For a first proposal omit pickups. Resolve the bank and repeat with one pickup per group in source order. The offglide has no separate entry here. Check its pickup and the actual quantized attacks before playback.

| Group | Target relative to main vowel in 48 kHz frames |
|---|---|
| S with AA | −3536 |
| K AY | 0 and 39976 |
| N with AA | 59964 |

Subtract the non-support part's start48 from each part's start48 using signed arithmetic within the host range. Support targets reserve 1536 voiced frames (32 ms) plus the following pickup, where applicable. The final support ends at release. Refuse tails including pickups over 55% of the note. These are preview choices. sequence reports ambiguous segmentation, missing required support or wrong pickup count. nucleus covers an absent vowel or unsuitable support. timing covers short notes and overflow. Other errors follow planJapaneseSyllable. [Consumer test](../../../../../sdk/singing-dsp/example/main.cpp) covers timing, input bounds and refusals.


#### One syllable with explicit support vowels

[JapaneseSyllable planJapaneseSyllable(const FormantLyric& input, const std::vector<SyllableGroup>& groups)](../../../../../sdk/singing-dsp/include/ostf/singing/japanese_cv.hpp) proposes a lossy pronunciation for a bank of consonant-vowel recordings. Worker only. Keep the original notation. Confirm the added vowels with the host before use.

```cpp
using namespace ostf::singing;
FormantLyric input{"unit","reading","en","arpabet",{"S","K","AY","N"}};
auto proposal = planJapaneseSyllable(input, {{1,15000,"AA"},{2,39000},{1,22500,"AA"}});
```

Each SyllableGroup consumes count consecutive source tokens and spans duration48 positive frames at 48 kHz. Exactly one group contains the main V or CV and has an empty support string. Other groups take one consonant each and an explicit simple support vowel in the input alphabet. Up to 32 groups. No automatic segmentation or inserted vowel by default. Existing planJapaneseCV behavior is unchanged.

| Source tokens | Added vowel | Proposed recording targets | Relative 48 kHz frame |
|---|---|---|---|
| S | AA | sa | 0 |
| K AY | — | ka → i | 15000 → 41000 |
| N | AA | na | 54000 |

On JapaneseCV::Issue::approximation, each part retains firstPhone (zero-based), count, support flag, start48 relative to the first target, and target with optional split48 relative to that group. Rejections have no parts. Inspect group (zero-based, or group count at incomplete coverage). sequence covers invalid partitioning, timing covers zero or overflowing duration and short glides, nucleus includes a diphthong used as support. Other diagnostics follow planJapaneseCV. See [consumer](../../../../../sdk/singing-dsp/example/main.cpp).


#### Explicit English phones for Japanese banks

[JapaneseCV planJapaneseCV(const FormantLyric& lyric, uint64_t duration48)](../../../../../sdk/singing-dsp/include/ostf/singing/japanese_cv.hpp) is a worker-side proposal for one vowel or one consonant followed by a vowel. Supply positive vowel duration in 48 kHz frames, excluding the pickup. The host keeps source text, reading, notation and symbols. Check consent and actual bank coverage before applying.

```cpp
using namespace ostf::singing;
FormantLyric source{"display","reading","en-US","arpabet",{"TH","AA"}};
auto cv = planJapaneseCV(source, 12000);
// approximation, onsetChanged true, onset s, first a, no second vowel
```

Only Issue::approximation provides targets. onset is null for a vowel alone. first and optional second are static IPA strings. split48 is zero for one vowel or the relative planVowelGlide boundary. onsetChanged compares the source consonant in IPA with the proposed one. Even an unchanged onset can accompany a changed vowel. This table is a rendering choice. No change to the source or the OSTF schema.

| ARPAbet | IPA input | IPA target in the same order |
|---|---|---|
| B CH D DH F G HH JH | b tʃ d ð f ɡ h dʒ | b t͡ɕ d z ɸ ɡ h d͡ʑ |
| K L M N P R S SH | k l m n p ɹ s ʃ | k ɾ m n p ɾ s ɕ |
| T TH V W Y Z ZH | t θ v w j z ʒ | t s v w j z d͡ʑ |
| AA AE AH AO EH ER IH IY UH UW | ɑ æ ʌ ɔ ɛ ɝ ɪ i ʊ u | a a a o e a i i ɯ ɯ |

Before i, proposed s, t and h become ɕ, t͡ɕ and ç. Before ɯ, h and t become ɸ and t͡s. Diphthongs keep the exact targets below, including u. No alternate spelling, stress digits or automatic bank fallback. Issue::language accepts en, en-US or en-GB. Issue::alphabet requires ipa or arpabet. Issue::sequence rejects empty tokens or more than two phones. onset and nucleus report unsupported tokens. timing rejects zero duration and diphthongs below 1152 frames. [Consumer tests](../../../../../sdk/singing-dsp/example/main.cpp) compare both notations for 23 onsets before AA and check contextual changes. This does not imply a playable sample for every pair.


#### English diphthongs on a five-vowel bank

[VowelGlide planVowelGlide(const FormantLyric& source, uint64_t duration48) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_glide.hpp) proposes a lossy rendering for a single explicit nucleus. No score conversion or alphabet registration. Existing prepareLyric behavior is unchanged.

| IPA | ARPAbet | first → second |
|---|---|---|
| aʊ | AW | a → u |
| aɪ | AY | a → i |
| eɪ | EY | e → i |
| oʊ | OW | o → u |
| ɔɪ | OY | o → i |

```cpp
using namespace ostf::singing;
FormantLyric source{"eye","eye","en-US","arpabet",{"AY"}};
auto proposal = planVowelGlide(source, 7200);
// approximation, a for 4800 source frames, then i for 2400
```

Pass a vowel duration in 48 kHz frames excluding the onset. Only Issue::approximation returns two static IPA strings and split48 at floor(2 × duration48 / 3). Keep source text, pronunciation, language, notation and phones separately. Validate the chosen bank and obtain host consent before using either target. Failures leave both pointers null and split48 zero. Issue::language requires en, en-US or en-GB. Issue::alphabet requires ipa or arpabet. Issue::sequence requires one nonempty string. Issue::unsupported includes stress digits, alternate spellings and other phones. Issue::tooShort rejects less than 1152 frames (24 ms). No dictionary lookup. See [consumer](../../../../../sdk/singing-dsp/example/main.cpp).


[Live vowel](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp) · [Sample](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_sample.hpp) · [Player](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) · [Recording example](../../../../../sdk/singing-dsp/example/main.cpp)

`explicit VowelSpectrum(const VocalSample& sample, unsigned vowel, Mode mode=Mode::direct)` analyzes sustained monophonic PCM on a worker. Use the packet-relative 48 kHz vowel start, before loopStart. The source must be a valid sustained sample without embedded air, at most 192000 frames, with at least 4800 remaining and measured MIDI tuning 36–96. Invalid bounds or insufficient periodic evidence throw std::invalid_argument. Allocation failures propagate. The host verifies tuning and voice identity.

`VowelSpectrum::Mode VowelSpectrum::mode() const noexcept` returns the configured mode without allocating. Include it when comparing render inputs across a tempo revision. The answer remains tracking during a temporary fallback to direct summation. The [example](../../../../../sdk/singing-dsp/example/main.cpp) checks all three modes. This observation does not alter the scheduling diagrams.


#### Seeking through a change of renderer

To switch a second time while the first fade is playing, call
`bool VocalRevisionFade::chain(unsigned hz, int64_t cut, const VocalRevisionFade& prepared, const VocalRevisionFade& preceding) noexcept`.
Prepare the raw continuation of the middle voice at cut, without mixing the first transition into it. Pass that captured object as prepared and the current transition as preceding. On success the destination holds the combined outgoing waveform for the new renderer. Call mix with newly rendered samples as usual. A missing or misaligned preparation or mismatched rate returns false and leaves the destination untouched. Empty preceding is valid. Both inputs can alias the destination.

```cpp
ostf::singing::VocalRevisionFade next;
if (!next.chain(rate, cut, rawContinuation, current)) return false;
next.mix(cut, audio, frames);
```

The same 5 ms weight diagram applies to each join. The [example](../../../../../sdk/singing-dsp/example/main.cpp) checks every sample when the second change starts one third of the way through the first.


`VocalRevisionFade` stores one mono transition in fixed storage. Use a separate object per stem to switch prepared vocal parts. Give the old renderer no further attacks. Capture its continuation at the first frame of the new revision. Then mix each newly rendered block once. Positions are signed absolute output frames, including any preroll. No allocation or old renderer is required to repeat the mix.

```cpp
ostf::singing::VocalRevisionFade fade;
const unsigned n = fade.frames(rate);
if (!fade.capture(rate, cut, outgoing, n)) return false;
fade.mix(blockStart, incoming, frames);
```

`static unsigned frames(unsigned hz)` returns 221, 240 or 480 for 44100, 48000 or 96000 Hz and zero otherwise. `bool capture(unsigned hz, int64_t at, const float* pcm, unsigned n)` copies exactly that many finite samples. A null pointer, unsupported clock, wrong length, nonfinite sample or overflowing final frame returns false without modifying the stored transition. `void mix(int64_t first, float* pcm, unsigned n) const` modifies only the overlapping region. Empty or null output does nothing. `void clear()` discards the transition. `static float blend(float old, float next, unsigned index, unsigned length)` uses smoothstep over indices 0 to length−1 and returns next at or beyond the end or for lengths below two. FormantTransport uses the same weights.

```text
48 kHz output       cut      +119     +120     +239    +240
incoming weight     0        0.497    0.503    1       1
outgoing weight     1        0.503    0.497    0       0
```

The weights above are calculated. The [example](../../../../../sdk/singing-dsp/example/main.cpp) checks split blocks, cue positions before zero, endpoints and invalid captures.

#### Tempo changes inside a held note

`HeldTiming retimeHeldTargets(HeldTarget* rows, std::size_t count, std::uint64_t cut, std::uint64_t oldEnd, std::uint64_t newEnd) noexcept` changes one monophonic note on an exclusive array. All positions are absolute output frames and ends are exclusive. Each row contains a uint64_t vowel target and a uint32_t pickup length in output frames. Dispatch at vowel minus pickup. The function neither allocates nor sends events. Publish the rows and new release together after success.

```cpp
using namespace ostf::singing;
HeldTarget phones[] = {{100,20},{200,40},{300,30}};
auto status = retimeHeldTargets(phones,3,180,400,500);
```

```text
output frame    pickup  vowel    pickup  cut  vowel   pickup  vowel   release
before            80    100       160    180   200     270    300       400
after             80    100       160    180   200     320    350       500
```

The [example](../../../../../sdk/singing-dsp/example/main.cpp) checks these positions. At cut, the frame itself is pending. Scale distances from cut or the already sounding pickup's later vowel to the release, rounding each distance to nearest, ties to even. Preserve pickup lengths. On another edit pass the updated array and end. Use explicit score timing instead for nonuniform tempo maps.

HeldTiming::ok commits. invalid means a missing or malformed line, count outside 1–1024, no prior attack, nonpositive remainder or overlapping units. range means either span from the anchor exceeds UINT32_MAX. collision means a new pickup would move into rendered audio or overlap a previous vowel, or a vowel would reach or exceed release. Errors leave all rows untouched.

#### Live gesture depth

To soften vibrato without moving the note or its MIDI bend, tag the generated curve on the attack and send a channel event through VocalPlayer::process or dispatch. These methods return false for invalid flags (missing curve or accent), a nonfinite or out-of-range depth or a ramp longer than one second. A zero depthFrames sets the value immediately.

```cpp
attack.scaleCurve = true; // requires attack.curve
attack.scaleAccent = true; // requires attack.accent.rate
VocalEvent depth{0, attack.channel, VocalAction::gestureDepth, 0, .5f};
depth.depthFrames = rate * 15 / 1000;
```

Depth starts at 1. The event scales cents and accent gain above unity, independently of level, breath, glides and bend. It applies to the current attack and subsequent marked attacks on the same channel. One curve is scaled as a whole. Keep authored curves unmarked. The first increment occurs at the event sample. Sending an unchanged target during a ramp does not restart it. A different target starts from the current value. Reset and channel stop restore unity. The existing gate diagram still applies. Rebuild all checkpoint users and update exhaustive switches for the new action. No change to vocalMidi mappings.


`VowelSpectrum::Mode::tracking` extends cached playback for linear cents curves. Choose this when a sustained vowel has vibrato. Phase still advances at each sample. The player interpolates waveforms up to the next knot or 2.5 ms, whichever comes first. Prediction requires at least 32 frames and at most 8 cents of motion over that interval. Short or steep sweeps can use direct summation. Bends and sample wraps invalidate predictions. Holds use the existing cache. Retain mode alongside voice, curve and recording when keying renders. The gate diagram is unchanged.

```cpp
using Spectrum = ostf::singing::VowelSpectrum;
const Spectrum vibrato(attack.sample, vowel, Spectrum::Mode::tracking);
attack.spectrum = &vibrato; // retain the spectrum through reset
```


`VowelSpectrum::Mode::direct` preserves the original sum. To reduce the cost of held pitches, select `VowelSpectrum::Mode::cached`. Invalid modes throw std::invalid_argument. The first eight samples at a new frequency use direct summation. Stable frequencies reuse two 512-point waves computed on a 120-source-frame grid (2.5 ms). A packed inverse transform builds each wave. Cubic phase interpolation and linear time interpolation approximate the direct sum. The oscillator and sample timestamps are unchanged. Rapid pitch curves, secondary overlap reads and outgoing tails can still use direct calculation. All modes preserve the existing gate diagram. Rebuild clients. VocalPlayer now occupies 80144 bytes on the tested Windows x64 compiler, including both tables per channel even in direct mode. Allocate players and checkpoints off the callback and keep the complete state for seeks. No rendering-time heap allocation is required for the tables.

```cpp
using Spectrum = ostf::singing::VowelSpectrum;
const Spectrum sustained(attack.sample, vowel, Spectrum::Mode::cached);
attack.spectrum = &sustained; // keep alive through reset
```


```cpp
auto attack = bank->note(1, 1, 110, 960, 48000).on;
const ostf::singing::VowelSpectrum spectrum(attack.sample, vowel);
attack.spectrum = &spectrum;
// Keep bank and spectrum alive through reset and all checkpoint use.
```

`const VowelSpectrum* VocalEvent::spectrum = nullptr` opts in per positive attack. Rebuild all consumers. Ordinary sample playback remains the default. Mismatched PCM, tuning or loop metadata, elapsed offsets, cycle transfer, target-loop morph and overlaps past the marker are rejected. Phase matching additionally requires no prefix. Schedule the prefix at normal speed even under bend. Use the same event for planAttack and dispatch. Curves, glide and MIDI bend control oscillator phase while source time, loop and release follow the host clock. Reset before freeing data. A checkpoint borrows the same analysis. Reprepare if the source changes.

Each 10 ms frame stores up to 127 harmonic amplitudes. Only the live path discards a contiguous upper tail with total power at most 1e-8 of the frame. Synthesis interpolates the measured envelope at current harmonic frequencies and rolls off near the lower Nyquist limit of source and host. The 5 ms transition from a nonempty prefix can still contain source pitch. Additional headroom may be necessary. Sparse or irregular sources and large pitch excursions can lose harmonics. No hard real-time guarantee. The existing timing figure applies because note positions do not move.


[Player](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) · [Runnable phaseJoin](../../../../../sdk/singing-dsp/example/main.cpp)

`bool VocalEvent::alignVowel = false` enables phase comparison for sustained recorded vowels. Set it on **both** positive attacks. Use `join=true` on the second event or pass it to `VocalPlayer::articulate` for the held key. Rebuild consumers for this C++ layout change. No score changes are needed.

```cpp
first.alignVowel = second.alignVowel = true;
second.join = true;
// Dispatch first, process up to the join, then dispatch second.
```

The caller verifies periodic audio from the first sample. The player rejects mismatched key/root, keys outside 36–96, missing loops, loopStart below 1600 source frames, embedded air, explicit overlap, elapsed or fractional offsets, entry or curve source prefixes, cycle transfer and target loops. A released, absent or still fading predecessor, a leap above 12 semitones, low energy or correlation at most 0.5 keeps ordinary joining. The search samples 32 phases from the outgoing loop including wrap, scores 64 incoming offsets plus one interpolation endpoint, and advances the new read cursor by less than one cycle. During the existing 3 ms crossfade the old sample follows the new pitch clock including bend. No heap allocation or locking is added to rendering. The note gate and host clock are unchanged, so the timing figure still applies. This option does not preserve sample-exact source attacks.


[Recorded vowel](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_vowel.hpp) · [Calibration and BankNote example](../../../../../sdk/singing-dsp/example/main.cpp)

`std::vector<unsigned char> transposeRecordedVowel(const std::vector<unsigned char>& packet, double sourceMidi, unsigned vowel, int target)`

Run on a worker before binding a bank row. Supply a verified zero-origin mono OSTFPCM1 packet at 48 kHz, up to 192000 frames. The vowel starts at a packet-relative frame and occupies the rest of the packet (at least 4800 frames). Use a measured fractional MIDI source and integer target, both 36–96 and at most 12 semitones apart. Reject invalid packets, bounds, insufficient periodic evidence and missing target harmonics with std::invalid_argument. Allocation failures propagate. Period checks are local to the supplied tuning and cannot authenticate it. Equal keys return the validated original bytes. The caller retains the input.

```cpp
auto pcm = ostf::singing::transposeRecordedVowel(packet, measuredMidi, vowel, key);
auto note = ostf::singing::BankNote::prepare(std::move(pcm), key, vowel, end, pre, overlap);
```

The 10 ms analysis hop uses local correlation, a three-period Hann window and up to 127 harmonics. Interpolate magnitudes at target harmonic frequencies and retain a common pulse phase through the vowel. A 5 ms crossfade starts at the vowel boundary. The packet keeps the prefix and timing, so the existing timing figure still applies. Validate the loop separately with BankNote. This worker does not estimate the bank tuning, align phases between notes or track a changing target. No CLAP ABI change.


[Pitch gestures](../../../../../sdk/singing-dsp/include/ostf/singing/pitch_gesture.hpp) · [Player](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) · [Runnable consumer](../../../../../sdk/singing-dsp/example/main.cpp)

`GestureIssue preparePitchGestures(VocalPitchCurve& out, uint32_t rate, uint32_t begin, uint32_t end, const std::vector<PitchGesture>& spans)` runs on a worker. The gate and spans use half-open host frames since attack. Pass 44100, 48000 or 96000 Hz and 1–1024 spans ordered by nondecreasing begin. Each has Kind (scoop, vibrato, fall), begin, end and intensity 0–1 (default 0.5, zero disables). Allow 20 ms minimum and more than 90 ms for vibrato with a nonzero point on the 2 ms grid. Results are ok, clock, timing, kind, intensity, overlap, tooShort or limit (including more than 4096 distinct merged points). The overlap result also rejects out-of-order active spans. Errors preserve out. Pin the resulting linear cents curve through reset. Use a fresh destination for each note.

```cpp
using namespace ostf::singing;
VocalPitchCurve curve;
VocalEvent event = upper.on; // prepared sustained note from the example
if (preparePitchGestures(curve,48000,960,24960,
        {{PitchGesture::Kind::vibrato,5760,24960,.6}})==GestureIssue::ok) {
    event.curve=&curve;
    event.curveSource=upper.vowelFrame;
    event.accent={48000,960,5760,.5};
}
```

`VocalAccent{rate,begin,end,intensity}` is copied with VocalEvent. Its `bool valid() const noexcept` checks the same rates, at least 30 ms and intensity 0–1. All zeros disable it. `double gain(uint32_t age) const noexcept` gives unity outside the window, 5 ms smooth edges and 75 ms exponential decay with up to 38% boost. Reserve headroom. The gain affects the voice mix including any embedded air. Use a separate air event for independence. Only attach to a matching-rate sustained attack with zero elapsed source frames. A continuation inherits the accent clock. Rebuild all C++ callers after this layout addition. The example's timing illustration still applies because no note boundaries change.

| Operation | Entry point and result | Contract |
|---|---|---|
| Choose a singer | [FormantInstrument::prepare(const FormantBank&)](../../../../../sdk/singing-dsp/include/ostf/singing/formant_instrument.hpp) → unique_ptr&lt;FormantInstrument&gt; | Provide singer and bank IDs and versions, vowel triples in Hz including a, i, u, e, o, scale 0.8–1.2 and slope 0.8–1.5. Invalid banks throw invalid_argument. midi returns Result and writes one event on success. |
| Preserve display and reading | [resolveLyric(FormantLyric), prepareLyric(bank, input, channel, key, velocity, onsetFrames, seed, gateFrames)](../../../../../sdk/singing-dsp/include/ostf/singing/formant_lyric.hpp) → PreparedLyric | UTF-8 explicit IPA, then reading, then display kana. Channel 1–16, MIDI 36–96, velocity 1–127. Optional onset in 48 kHz frames, 0 for a vowel or 480–14400 with consonant. Check LyricIssue before using on. |
| Connect syllables | [FormantSyllable::prepare, prepareNasalTies](../../../../../sdk/singing-dsp/include/ostf/singing/formant_syllable.hpp) | Worker prepares looped PCM and optional nasal transitions. Keep the owning bank and prepared sound alive. |
| Render MIDI and pitches | [VocalPlayer::reset(rate), dispatch(event), articulate(phone), process(out, frames, events, count)](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) → bool | 44100, 48000 or 96000 Hz, mono float output. Sorted block offsets, up to 4096 events, one main lane per channel. Invalid batches return false. Pin immutable samples and validated curves. Use planAttack or planBentAttack to compute a host-frame attack from a source anchor. |
| Schedule a line | [FormantPhrase::prepare, prepareKana](../../../../../sdk/singing-dsp/include/ostf/singing/formant_phrase.hpp) → PhraseDiagnostic · [VocalPhrase, VocalEnsemble](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_phrase.hpp) | Worker binds ordered lyrics, gates and bends. Inspect diagnostic before publishing. Render consecutive frames or seek on the control thread. |
| Mix recorded and synthesized voices | [BankNote::prepare](../../../../../sdk/singing-dsp/include/ostf/singing/bank_note.hpp) → unique_ptr&lt;BankNote&gt; · [FormantEnsemble::prepareVoices](../../../../../sdk/singing-dsp/include/ostf/singing/formant_ensemble.hpp) → EnsembleDiagnostic | Provide pre-tuned OSTFPCM1 plus vowel, end, pre and overlap in source frames. Invalid markers or unstable loops throw invalid_argument. Host verifies provenance. One source per stem. |
| Replace prepared audio | [VocalHandoff](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_handoff.hpp) · [VocalSchedule and VocalTransport](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_schedule.hpp) | Publish a revision from a worker. Respect ownership and late or stale results. Reclaim retired data off the callback. |
| Switch ensembles | [FormantHandoff](../../../../../sdk/singing-dsp/include/ostf/singing/formant_handoff.hpp) · [FormantTransport](../../../../../sdk/singing-dsp/include/ostf/singing/formant_transport.hpp) | Publish on a worker, render into caller-owned stem buffers, collect after the switch. Do not destroy a bank on the callback. |

VocalEvent::curveSource is an optional packet-relative frame before loopStart and at or after overlap. A pitch curve keeps advancing during this prefix, but transposition from the curve starts at the marker. Set it again on an internal articulation. Independent MIDI bend and sample tuning still apply. A VocalPitchCurve must match the host rate and use strictly increasing frames within its gate and finite offsets within ±2400 cents. The host must validate these before dispatch. Each note has one curve, not one per syllable.

### [GestureIssue joinPitchGestures(VocalPitchCurve& out, const VocalPitchCurve& prior, const VocalPitchCurve& revised, uint32_t cut)](../../../../../sdk/singing-dsp/include/ostf/singing/pitch_gesture.hpp)

When a held note changes length during a fall or vibrato, regenerating the gesture can change pitch before the edit. Join two generated curves on a worker before preparing playback. Keep the original score for other sample rates.

フォールやビブラートの途中で音符を伸縮すると、再計算で編集前のピッチも変わる場合があります。ワーカー上で変更前後の生成カーブを接続してから再生を準備します。別のサンプルレート用に元のスコアも保持してください。

Al cambiar la duración durante una caída o un vibrato, recalcular el gesto puede alterar el tono anterior. Una las dos curvas generadas fuera del hilo de audio antes de preparar la reproducción. Conserve la partitura original para otras frecuencias.

在下滑或颤音过程中修改音长时，重新计算可能改变编辑点前的音高。在工作线程连接两条生成曲线后再准备播放。保留原始歌曲，以便其他采样率重新计算。

```cpp
// prior and revised come from preparePitchGestures at 48000 Hz.
ostf::singing::VocalPitchCurve output;
auto status = ostf::singing::joinPitchGestures(output, prior, revised, 24000);
```

|Trigger-relative frame / 発音からのフレーム / Cuadro relativo / 相对帧|0…24000|24001…24239|24240…|
|---|---|---|---|
|Pitch / 音程 / Tono / 音高|prior|smoothstep|revised|

Use the same trigger, begin frame and rate (44100, 48000 or 96000 Hz). Both linear curves include points at begin and exclusive end. The cut lies inside both gates. The 5 ms transition holds the last sounding pitch if the old gate ends early. It uses linear segments between sampled weights. No pitch analysis or PCM mixing is performed. Pin the new result for playback after ok. See [executable example](../../../../../sdk/singing-dsp/example/main.cpp).

Failures preserve out. clock indicates differing or unsupported rates, timing indicates bad gates, interpolation or point order, intensity indicates offsets outside ±2400 cents or nonfinite values, tooShort requires more than 5 ms of revised audio after the cut, and limit indicates over 4096 points. Existing callers can keep using preparePitchGestures without joining. No compiled ABI.

### [bool VocalAccent::resizeHeld(uint32_t cut, uint32_t newEnd) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp)

When editing a sounding note inside its accent release, preserve the old gain through the cut. Call on a private copy before preparing the replacement voice. Pass trigger-relative host frames including the consonant pickup. The end is exclusive.

アクセントの減衰中に音符の長さを変えるとき、編集位置まで元の音量を保ちます。新しい声を準備する前にコピーを編集します。子音の先行分を含む発声開始からの出力フレームを渡し、終端は含めません。

Al cambiar la duración durante la caída del acento, conserve la ganancia hasta el corte. Edite una copia antes de preparar la nueva voz. Use cuadros desde el disparo, incluida la consonante anticipada. El final es exclusivo.

在强音衰减期间修改音长时，保留到编辑点为止的原增益。在准备新声部前修改副本。使用从触发点开始的输出帧，包含提前发音的辅音，不含结束帧。

```cpp
ostf::singing::VocalAccent accent{48000, 0, 4800, .9};
auto revised = accent;
if (revised.resizeHeld(4704, 9600)) {
    // Assign revised to the replacement VocalEvent before rendering.
}
```

|Frame / フレーム / Cuadro / 帧|0…4704|4705…4943|4944…9599|
|---|---|---|---|
|Gain / 音量 / Ganancia / 增益|original|smoothstep|revised|

True keeps the old gain through cut and joins over 5 ms or until the final sounding frame, whichever comes first. The original envelope goes to unity at its own end. A later cut can overlap the first join. Up to eight changes per accent are copied by value. An unchanged end needs no slot. False leaves the copy unchanged for invalid accents, unordered or out-of-gate cuts, durations below 30 ms, fewer than two remaining frames on change or exhausted capacity. Keep releases and count as playback state. No allocation, file field or new wire dependency. Recompile all consumers together because the C++ preview object size changed. Existing four-field initialization still works. See [example](../../../../../sdk/singing-dsp/example/main.cpp).

### [bool VocalPolyphony::dispatchReplacingFirst(VocalEvent e, Displaced& displaced) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp)

For a live keyboard, opt in to replacing the first lane when all 16 voices are held. The existing dispatch method still refuses a seventeenth key. A retrigger, released lane or free slot takes precedence. A new owner gets its own channel controllers. The previous lane's final sample fades over the 3 ms attack.

ライブ入力で16音を使い切ったときに、先頭の声を入れ替える選択肢です。通常の dispatch は17音目を拒否します。同じ音の再発音、解放中の声、空きがあればそちらを使います。新しい声は自分のチャンネルの制御値で始まり、前の声の最終サンプルを3 msで減衰させます。

Para tocar en directo, puede reemplazar la primera voz si las 16 están ocupadas. dispatch sigue rechazando la nota adicional. Se prefieren las repeticiones y las voces liberadas o libres. La nueva voz usa los controles de su canal y la última muestra anterior se desvanece en 3 ms.

现场演奏时，16 个声部均占用后可选择替换第一个声部。普通 dispatch 仍拒绝第 17 个音。优先使用同音重触发、释放中或空闲的声部。新声部使用自身通道的控制值，旧声部的最后一个采样在 3 ms 内淡出。

```cpp
ostf::singing::VocalPolyphony::Displaced displaced;
bool accepted = player.dispatchReplacingFirst(event, displaced);
// On success, retire the old note if displaced.channel is nonzero.
```

Send one event at its sample boundary with offset zero. False means invalid input, with no voice change. The result clears on every call. A displaced key reports channel 1–16, MIDI key and noteId, including -1 for untagged events. Retire that identity in the host. Use distinct IDs for overlapping repetitions. No allocation. Recompile C++ consumers together. See [example](../../../../../sdk/singing-dsp/example/main.cpp).

For reproducible live and saved key assignment, dispatchReplacingFirst uses the lowest free lane after checking for the same held key. A released key is free even if its sample tail is audible. Sustain retains the lane until pedal release. When every lane is occupied, replace lane zero. Rebuild older replacement plans when upgrading.

ライブ入力と保存スコアで声の割り当てを揃えるため、同じ保持音がなければ番号が最も小さい空きを使います。解放後の余韻は空きとして扱い、ペダルで保持している声は残します。満員なら先頭を入れ替えます。更新後は以前の再生計画を作り直してください。

Para igualar la asignación en directo y al restaurar, se reutiliza la misma tecla sostenida o el primer espacio libre. Una cola de sonido no ocupa espacio, pero el pedal sí. Si no hay espacio se sustituye la primera voz. Vuelva a preparar los planes anteriores.

为使现场和恢复播放的分配一致，先复用同一持续音，再使用编号最小的空位。释放余音不占用声部，踏板保持的音仍占用。满载时替换首个声部。升级后重新准备旧播放计划。

### [static std::unique_ptr<FormantSyllable> FormantSyllable::prepareNasal(const FormantInstrument& bank, unsigned key, std::string_view phone)](../../../../../sdk/singing-dsp/include/ostf/singing/formant_syllable.hpp)

```cpp
auto syllable = ostf::singing::FormantSyllable::prepareNasal(*engine,65,"ŋ");
ostf::singing::VocalEvent event{0,1,ostf::singing::VocalAction::on,65,1.f,syllable->sample()};
```

EN · On a worker, prepare a sustained nasal without a following vowel. The result owns the 48 kHz loop and release. Keep it alive through playback and checkpoints. MIDI 36–96 and one IPA token m, n or ŋ are required. Other inputs throw std::invalid_argument. The existing neutral ɴ and connected CV routes are unchanged.

JA · 後続母音のない鼻音を準備スレッドで作ります。48 kHzのループ音声とリリースは戻り値が所有します。再生やシークに使う間は保持してください。MIDI 36～96 と IPA の m・n・ŋ のいずれか1音を指定します。範囲外や未対応の音は std::invalid_argument になります。従来の「ん」ɴ と子音＋母音の処理は変わりません。

ES · Prepare en un hilo auxiliar una nasal sostenida sin vocal posterior. El resultado conserva el bucle a 48 kHz y la cola. Manténgalo durante reproducción y saltos. Se requiere MIDI 36–96 y un símbolo IPA m, n o ŋ. Otras entradas lanzan std::invalid_argument. Se mantienen ɴ y la ruta CV.

ZH · 在准备线程生成无后续元音的持续鼻音。返回对象持有 48 kHz 循环音频和释音段，播放及使用快照期间需保留。要求 MIDI 36–96 和单个 IPA 符号 m、n 或 ŋ，其他输入抛出 std::invalid_argument。原有 ɴ 与 CV 路径保持不变。

| [Example / 使用例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) | m | n | ŋ |
|---|---|---|---|
| Place / 調音位置 / Lugar / 发音部位 | bilabial / 両唇 / bilabial / 双唇 | alveolar / 歯茎 / alveolar / 齿龈 | velar / 軟口蓋 / velar / 软腭 |
| Pickup / 先行 / Anticipación / 提前量 | 0 | 0 | 0 |

### [JapaneseConsonant planJapaneseConsonant(const FormantLyric& lyric, unsigned index) noexcept](../../../../../sdk/singing-dsp/include/ostf/singing/japanese_cv.hpp)

```cpp
ostf::singing::FormantLyric line{"path","path","en-US","arpabet",{"P","AE","TH"}};
auto p = ostf::singing::planJapaneseConsonant(line,2);
// p.sourceIpa = "θ", p.target = "s", p.issue = approximation
```

EN · Use for a single consonant on a separate gate, including the last phone of a word. Select a zero-based token. Preserve the original lyric and review any approximation before rendering. No following vowel is inferred. The result borrows static tokens and neither edits the score nor checks a bank. CV and syllable APIs are unchanged.

JA · 語末など、単独で鳴らす子音の位置を0始まりで指定します。元の歌詞と発音を保存し、近似は再生前に確認します。後続の母音は推定しません。結果の文字列は静的に保持されます。スコアの変更と音源の確認はホストが担当します。従来の子音＋母音や音節の処理に変更はありません。

ES · Seleccione desde cero una consonante con duración independiente, por ejemplo al final de una palabra. Conserve la letra original y revise cada aproximación antes de reproducir. No se infiere vocal posterior. Las cadenas son estáticas. El anfitrión conserva la partitura y verifica el banco. Las funciones de CV y sílabas no cambian.

ZH · 用从零开始的索引选择独立发音的辅音，例如词尾。保留原歌词和发音，播放前确认近似音。不推断后续元音。返回的字符串具有静态存储期。宿主负责保存歌曲并检查音库。原有 CV 和音节接口不变。

| [Example / 使用例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) | Mode | Issue |
|---|---|---|
| B D G | voicedStop | exact |
| HH K P S T | unvoiced | exact |
| CH F SH TH → t͡ɕ ɸ ɕ s | unvoiced | approximation |
| M N · NG → ɴ | nasal | exact · approximation |
| DH JH L R V W Y Z ZH | none | unsupported |
| en, en-US, en-GB · ipa, arpabet | none | language, alphabet |
| invalid index or empty token · unknown token | none | sequence, unknown |

### [VocalStop::Issue VocalStop::prepareUnvoiced(std::string_view phone, unsigned key, unsigned frames, const Burst& burst)](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_stop.hpp)
### [VocalStop::Issue VocalStop::synthesizeUnvoiced(const FormantInstrument& bank, std::string_view phone, std::string_view nucleus, unsigned key, unsigned frames, uint32_t seed)](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_stop.hpp)

```cpp
ostf::singing::VocalStop phone;
auto status = generated
    ? phone.synthesizeUnvoiced(*engine,"k","a",65,3120,72)
    : phone.prepareUnvoiced("k",65,3120,{source,0,672,pickup,"k"});
if (status == ostf::singing::VocalStop::Issue::applied)
    event.sample = phone.sample();
```

EN · Worker only. The host verifies the recorded interval [begin,end) and selects recording or synthesis explicitly. A short stop ends at the requested boundary. Continuous noise extends by overlapping the selected window. Shortening uses low-pass resampling and shifts the spectrum. For synthesis the vowel selects a filter only. The player borrows the finished one-shot until reset. Failure retains prior PCM. Voiced methods are unchanged.

JA · ホストが録音区間（終端を含まない）を確認し、準備スレッドで録音と合成を明示選択します。短い破裂音は末尾に揃えます。摩擦音は指定区間を重ねて延ばします。短縮時は低域通過フィルターを使って再サンプリングするため音色が変わります。合成時に母音はフィルター選択だけに使います。ループしないPCMの参照元をリセットまで保持します。失敗時は前の出力を保ち、有声用の関数は従来どおりです。

ES · En un hilo auxiliar, elija grabación o síntesis explícitamente. Verifique el intervalo [inicio,fin). Las oclusivas cortas terminan en el límite. El ruido continuo se prolonga solapando la ventana. Acortar con remuestreo y filtro paso bajo cambia el espectro. La vocal solo elige el filtro de síntesis. Conserve la fuente del PCM sin bucle hasta reiniciar. Los errores conservan el resultado anterior. Las funciones sonoras no cambian.

ZH · 宿主核实录音区间（不含结束帧），在准备线程明确选择录音或合成。短塞音对齐末尾，连续摩擦音通过重叠指定窗口延长。缩短时使用低通重采样，会改变频谱。合成时元音仅选择滤波器。保留不循环的 PCM 来源直至重置。失败保留旧结果，原浊音接口不变。

| [Example / 使用例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) · 48 kHz | 0…2447 | 2448…3119 | ≥3120 |
|---|---|---|---|
| k · 672 frames | 0 | burst / 破裂 / explosión / 爆破 | 0 |
| s · 672 frames | overlap / 重ね合わせ / solapamiento / 重叠 | fade / 減衰 / caída / 淡出 | 0 |

| Issue | Bounds / 条件 / Límites / 条件 |
|---|---|
| phone | p t k · s ɕ h ç ɸ t͡s t͡ɕ · exact onset |
| key, duration | MIDI 36…96 · 480…14400 frames |
| window | 144…14400 source frames · begin < end ≤ boundary ≤ source.frames ≤ 192000 · origin 0 · no air · before loop |
| silent, context | mean square < 1e−8 · missing bank vowel |

### [VocalStop::Issue VocalStop::synthesize(const FormantInstrument& bank, std::string_view phone, std::string_view nucleus, unsigned key, unsigned frames, uint32_t seed)](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_stop.hpp)

```cpp
ostf::singing::VocalStop stop;
auto r = stop.synthesize(*engine, "d", "a", 65, 3120, 72);
if (r == ostf::singing::VocalStop::Issue::applied)
    event.sample = stop.sample();
```

EN · Worker only. Choose this operation explicitly for an isolated voiced stop without a recorded release. The vowel selects a filter in the chosen bank and stays silent. The seed controls only the burst. The previous sample survives errors. Keep stop alive and unchanged during playback. Recorded prepare calls are unchanged.

JA · 録音素材を使わずに単独の有声破裂音を作る場合は、準備スレッドでこの関数を明示的に選びます。母音は選んだ歌手のフィルターを指定するために使い、鳴らしません。シードは破裂部分のみに影響します。失敗時は前の音声を維持します。再生中は stop を保持し、変更しないでください。録音用の prepare は従来どおりです。

ES · Elija esta operación en un hilo auxiliar para una oclusiva sonora aislada sin grabación. La vocal selecciona el filtro del banco y no suena. La semilla afecta solo a la explosión. En caso de error se mantiene el resultado anterior. Conserve stop sin cambios durante la reproducción. prepare sigue igual.

ZH · 在准备线程明确选择合成无录音的独立浊塞音。元音仅用于选择音库滤波器，不发声。种子仅影响爆破段。出错保留旧输出。播放期间保留 stop 且不修改。录音用 prepare 保持不变。

| [Example / 使用例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) · 48 kHz | Issue |
|---|---|
| b · d · ɡ (U+0261) | phone |
| bank.bank().vowels[].ipa | context |
| MIDI 36…96 | key |
| 480…14400 frames | duration |
| mean square < 1e−8 | silent |

| /d/ · 65 ms | 0…2669 | 2670…3119 | ≥3120 |
|---|---|---|---|
| PCM | closure / 閉鎖 / cierre / 闭塞 | generated burst / 合成破裂音 / explosión sintética / 合成爆破 | 0 |

### [VocalStop::Issue VocalStop::prepare(std::string_view phone, unsigned key, unsigned frames, const Burst& burst)](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_stop.hpp)

```cpp
ostf::singing::VocalStop stop;
auto r = stop.prepare("b", 65, 3120, {source, begin, end, pickup, "b"});
if (r == ostf::singing::VocalStop::Issue::applied)
    event.sample = stop.sample();
```

EN · Worker only. For an isolated /b d ɡ/ use the approved burst of the same recorded onset. The host checks singer, edition and boundaries. A pitched closure ends in the selected release without an open vowel. VocalSample sample() const noexcept borrows non-looping PCM until replacement or destruction. Keep it alive for all playback and checkpoints. Failure retains prior output. Existing CV rendering stays unchanged.

JA · 準備スレッドで単独の /b d ɡ/ を作ります。ホストで歌手・版・境界を確認し、同じ子音から選んだ破裂部分を指定します。閉鎖中の有声音に破裂音が続き、母音は鳴りません。VocalSample sample() const noexcept はループしないPCMを参照します。再生とシーク用の状態を破棄するまで stop を保持し、再準備しないでください。失敗時は前の結果を維持し、既存の子音＋母音の合成は変わりません。

ES · Hilo auxiliar. Para /b d ɡ/ aisladas, use la explosión verificada del mismo ataque. El anfitrión confirma cantante, versión y límites. Al cierre sonoro le sigue la explosión sin vocal. VocalSample sample() const noexcept referencia PCM sin bucle. Conserve stop sin modificar mientras haya reproducción o puntos de retorno. Los errores conservan el resultado anterior. CV no cambia.

ZH · 在准备线程生成独立的 /b d ɡ/。宿主核对歌手、版本和边界，选取同一辅音的爆破段。带音闭塞之后播放爆破段，不带元音。VocalSample sample() const noexcept 引用不循环的 PCM。播放和快照使用期间应保留 stop 且不可重建。失败时保留旧输出，原 CV 处理不变。

| [Example / 使用例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) · 48 kHz | 0…2687 | 2688…3119 | ≥3120 |
|---|---|---|---|
| PCM | closure / 閉鎖 / cierre / 闭塞 | burst / 破裂 / explosión / 爆破 | 0 |

| Issue | Limits / 条件 / Límites / 限制 |
|---|---|
| phone, key | b, d, ɡ (U+0261) · MIDI 36…96 |
| duration | 480…14400 frames |
| window | 0 ≤ begin < end ≤ boundary ≤ source.frames ≤ 192000 · 48 ≤ end − begin ≤ min(480, frames/3) · origin = 0 · no air · before loop |
| silent | mean square after envelope < 1e−8 |

### [RecordedNasalAttack::Result RecordedNasalAttack::prepare(RecordedNasal& output, const RecordedNasal::Span& body, const Source& source, unsigned frames)](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_nasal.hpp)

```cpp
using A = ostf::singing::RecordedNasalAttack;
ostf::singing::RecordedNasal n;
auto r = A::prepare(n, body, {cv, bytes, 960, 2880}, 1248);
if (r.issue == A::Issue::applied)
    note = ostf::singing::BankNote::prepare(n.packet,n.key,n.vowel,n.end,0,0);
```

EN · Worker only. Use for a host-verified nasal prefix whose pitch was left unchanged during vowel tuning. Confirm singer, version and phone. Source is a local voiced [begin,end) interval before the vowel. Measure three 25 ms windows and resample to the body key. Pitch and formants move together. For a pre-tuned prefix keep using RecordedNasal directly. On failure the output stays intact. measured is the source MIDI estimate when available, detail reports a join error.

JA · 母音の調律後も元の音高が残る鼻音用です。ホストで歌手・版・発音を確認し、準備スレッドで母音に入る前の有声区間を開始から終了直前まで指定します。25 msの窓3個で測定し、持続部のキーへ変換します。フォルマントも移動します。調律済みなら従来の RecordedNasal を使用します。失敗時は前の出力を維持します。測定できた元のMIDI音高を measured、接続エラーの詳細を detail に返します。

ES · En un hilo auxiliar, use el tramo nasal sonoro [inicio,fin) anterior a la vocal si el ataque conserva la afinación original. Verifique cantante, versión y fonema. Se miden tres ventanas de 25 ms y se adapta la altura al cuerpo. También se desplazan los formantes. Si ya está afinado use RecordedNasal. Los errores conservan la salida previa. measured indica la altura MIDI estimada si existe y detail detalla el error de unión.

ZH · 适用于元音调音后仍保留原音高的鼻音起音。宿主确认歌手、版本和音素，在准备线程指定元音前的有声区间（不含结束帧）。测量三个 25 ms 窗口并匹配持续段的音高，共振峰也随之移动。已调音时沿用 RecordedNasal。失败保留原输出。measured 提供已测得的原始 MIDI 音高，detail 说明拼接错误。

| Issue | 48 kHz · [Example / 使用例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) |
|---|---|
| key, packet | MIDI 36…96 · OSTFPCM1 · origin = 0 · ≤192000 frames |
| range | 1440…4800 source frames |
| pitch, unstable | ~100…800 Hz · correlation ≥0.9 · spread ≤50 cents |
| shift, length | ≤501 cents · 480…4800 output frames within source |
| join | RecordedNasal::Issue |

### [RecordedNasal::Issue RecordedNasal::prepare(const Span& body, const Span* attack = nullptr)](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_nasal.hpp)

```cpp
using N = ostf::singing::RecordedNasal;
N n;
N::Span body{bytes, size, 57, 960, 24960};
N::Span attack{other, otherSize, 57, 1007, 2255};
if (n.prepare(body, &attack) == N::Issue::applied)
    note = ostf::singing::BankNote::prepare(n.packet,n.key,n.vowel,n.end,0,0);
```

[Calibration / 校正 / Calibración / 校准](../../../../../sdk/singing-dsp/example/main.cpp) · OSTFPCM1 · 48 kHz · [BankNote](../../../../../sdk/singing-dsp/include/ostf/singing/bank_note.hpp)

| Output frames / 出力フレーム / Tramas / 输出帧 | 0–95 | 96–1007 | 1008–1247 | 1248… |
|---|---|---|---|---|
| PCM | fade in | attack | attack + body | body |

EN · Worker only. The host verifies same singer, bank version, tuning and nasal labels before passing voiced [begin,end) frames. Use body alone for connected ん. Optionally retain 10–100 ms of /m/ or /n/ before opening the mouth. A 5 ms blend starts at vowel, offset skips up to one period for phase matching. Zero pickup. To sustain an attack alone, explicitly supply its stable nasal interval as body. This additive helper leaves previous output intact on error.

JA · 準備スレッド専用。ホストが歌手・音源版・調律・鼻音の一致を確認し、有声部分の開始から終了直前までを渡します。連続する「ん」は body だけを使います。/m/・/n/ は母音に開く前の10～100 msを残せます。vowel から5 ms重ね、位相合わせで最大1周期分を offset として読み飛ばします。先行は0です。立ち上がり素材だけで伸ばす場合は安定した鼻音区間を body に明示します。既存APIに変更はなく、失敗時は前の結果を保ちます。

ES · Hilo de preparación. El anfitrión verifica cantante, versión, afinación y etiqueta nasal de cada tramo sonoro [inicio,fin). Use solo body para ん enlazada. Puede conservar 10–100 ms de /m/ o /n/ antes de la vocal. Mezcla de 5 ms desde vowel, offset de hasta un período para ajustar fase, sin anticipación. Para sostener el ataque solo, indique su tramo nasal estable como body. API adicional, conserva el resultado anterior si falla.

ZH · 仅用于准备线程。宿主核对歌手、音库版本、调音和鼻音标签，传入有声区间（不含结束帧）。连唱「ん」只用 body。可保留元音前 10–100 ms 的 /m/ 或 /n/。从 vowel 开始交叉淡化 5 ms，offset 为对齐相位跳过的帧数，最多一个周期。无提前量。仅用起音素材时需明确将稳定鼻音段作为 body。新增接口，出错保留原结果。

| Issue | Bound / 条件 / Condición / 条件 |
|---|---|
| key | 36…96, body.key = attack.key |
| packet | OSTFPCM1, origin = 0, ≤192000 frames |
| range | 0 ≤ begin < end ≤ frames |
| attack | 480…4800 frames |
| phase | normalized correlation ≥0.25, mean square ≥1e−8 |
| sustain | body ≥4800 frames after offset, VocalSample::sustainVowel |
| limit | output ≤192000 frames |

### [RecordedCV::Issue RecordedCV::prepare(const FormantInstrument& bank, const Source& source, unsigned target, std::string_view onset, std::string_view nucleus, unsigned frames, std::uint32_t seed, bool accept)](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_cv.hpp)

If a singer has a vowel recording but lacks a requested consonant–vowel pair, propose a synthetic onset. Authenticate and tune the recording first. The host selects the singer, version, onset model and exact IPA tokens. Never infer permission from the absence of a recording.

歌手の録音に目的の子音と母音の組がないとき、録音母音の前に合成子音を付ける案を返します。ホストは音源と音程を確認し、歌手、版、子音モデル、IPAを指定します。録音がない場合も代替には明示的な選択が必要です。

Si falta una combinación de consonante y vocal, proponga una consonante sintética antes de la vocal grabada. El anfitrión comprueba la grabación y su afinación, elige cantante, versión, modelo de ataque y símbolos IPA, y debe aceptar la propuesta explícitamente.

缺少辅音和元音组合时，可提议在录制的元音前加合成辅音。宿主验证录音及音高，指定歌手、版本、辅音模型和 IPA，并明确接受替代方案。

```cpp
using CV = ostf::singing::RecordedCV;
CV result;
CV::Source source{bytes.data(),bytes.size(),57,vowelStart,"i"};
auto status = result.prepare(front,source,57,"k","i",2400,19,accept);
if (status == CV::Issue::applied) {
    auto held = ostf::singing::BankNote::prepare(result.packet,result.key,
        result.vowel,result.end,result.vowel,0);
}
```

|48 kHz frame / フレーム / Cuadro / 帧|0…2399|2400…2543|2544…|
|---|---|---|---|
|PCM|Synthetic onset|Recorded fade-in|Exact recording|

Worker only. Source borrows zero-origin mono OSTFPCM1 through the call. Its vowel marker is the first usable recorded frame. The input must already match the requested key (36–96) and nucleus. frames sets the onset duration (480–14400). The last 96 onset frames fade out. The first 144 recorded frames fade in. Source and result each have a 192000-frame limit. Validate the singer and the voiced interval externally. The example uses an integer-tuned recording with no baked breath.

Only applied replaces the output packet, key, vowel boundary and exclusive end. proposed requires opt-in. key, nucleus and onset indicate unsupported or mismatched inputs. timing rejects the requested duration, packet rejects malformed source data, sustain rejects unsuitable loops and limit rejects an oversized result. Allocation errors propagate. The source lyric and recording stay separate from this derived playback asset. [Executable checks](../../../../../sdk/singing-dsp/example/main.cpp) cover /s/, /k/ and /m/ before /a/.

## Verification

Windows x64 LLVM-MinGW 23.1.6, CMake 4.5.1, separate C++17 and C++20 consumers. Output matched between 1-frame and 257-frame calls. The following host positions were checked by the example.

| Hz | Consonant / 子音 / Consonante / 辅音 | Vowels / 母音 / Vocales / 元音 |
|---:|---:|---:|
| 44100 | 1323 | 2205 |
| 48000 | 1440 | 2400 |
| 96000 | 2880 | 4800 |

The SDK implements signal processing. The plugin host, score reader, recording file decoder and device are separate. No commercial DAW, listening test or platform beyond Windows x64 has been verified here. Separate plugin stress runs missed deadlines. See [FEATURES.tsv](../../../../../sdk/singing-dsp/FEATURES.tsv) for scope.

### [FormantSyllable::prepareVoiced](../../../../../sdk/singing-dsp/include/ostf/singing/formant_syllable.hpp) · [planSyntheticConsonant](../../../../../sdk/singing-dsp/include/ostf/singing/japanese_cv.hpp)

```cpp
// Worker, C++17, using namespace ostf::singing
// JapaneseConsonant planSyntheticConsonant(const FormantLyric&, unsigned index) noexcept
// static std::unique_ptr<FormantSyllable> prepareVoiced(const FormantInstrument&, unsigned key,
//                                                     std::string_view phone, std::uint32_t seed)
FormantLyric row{"voice","voice","en","arpabet",{"V","OY","S"}};
auto plan=planSyntheticConsonant(row,0);
if (plan.mode==JapaneseConsonant::Mode::voiced) {
    auto owner=FormantSyllable::prepareVoiced(*engine,65,plan.target,13);
    auto pcm=owner->sample(); // borrow only while owner lives
    (void)pcm;
}
```

EN · A singer can sustain a consonant without adding a vowel. Keep the owner through release. Worker only. The synthetic planner adds nine direct IPA targets and ŋ. Other approximations still need approval. The recording planner stays unchanged. Rebuild consumers and handle the new voiced enum in exhaustive switches.

JA · 歌手の声で子音だけを伸ばせます。準備はワーカースレッドで行い、余韻が終わるまで所有元を保持します。合成用の変換では下記9音と ŋ を直接指定できます。ほかの近似には承認が必要です。録音用の変換は従来どおりです。再ビルドし、列挙値を網羅する分岐に voiced を追加してください。

ES · Permite sostener una consonante sin vocal. Prepare fuera del hilo de audio y conserve el objeto hasta el final. La síntesis admite nueve destinos IPA directos y ŋ. Las aproximaciones requieren aprobación. El plan de grabaciones se conserva. Recompile y añada voiced a las ramas exhaustivas.

ZH · 可单独延长辅音。请在工作线程准备并保留对象直到尾音结束。合成规划可直接指定下列九音及 ŋ，其他近似仍需批准。录音规划不变。请重新编译并在穷举分支中加入 voiced。

| ARPAbet | DH | JH | L | R | V | W | Y | Z | ZH |
|---|---|---|---|---|---|---|---|---|---|
| IPA | ð | dʒ | l | ɹ | v | w | j | z | ʒ |
| loop start · 48 kHz | 480 | 2400 | 480 | 480 | 480 | 480 | 480 | 480 | 480 |

`prepareVoiced` · MIDI 36…96 + IPA above, otherwise `std::invalid_argument`. Seed → friction only. [C++ test](../../../../../sdk/singing-dsp/example/main.cpp)

### [VocalPlayer::articulateStressed](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) · [VocalPolyphony::articulateStressed](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp)

```cpp
// bool VocalPlayer::articulateStressed(const VocalEvent& phone, bool keepGlide=true) noexcept
// bool VocalPolyphony::articulateStressed(VocalEvent phone, bool keepGlide=true) noexcept
// At the second vowel boundary, after rendering the first part.
tail.stress=head.stress; // e.g. {LexicalStress::primary,0,12000}
if (!player.articulateStressed(tail)) return false;
```

EN · Change vowel color inside one stressed nucleus without restarting its gain envelope. Use the same held identity and full stress window on both events. Returns false on a missing, expired or mismatched window or any ordinary articulation rejection. Existing articulate starts a new window. No new event fields.

JA · 二重母音を1つの強勢で発音します。保持中の音と同じ識別子を指定し、前後の音に同じ強勢区間全体を設定します。強勢なし、終了済み、不一致、通常の音素切替ができない場合は false を返します。従来の articulate は強勢を開始し直します。イベントの項目は変わりません。

ES · Cambie el timbre de la vocal manteniendo una sola envolvente de acento. Use la misma identidad y ventana completa en ambos eventos. Devuelve false si falta la ventana, caducó, no coincide o se rechaza la articulación normal. El método articulate reinicia la ventana. No hay campos nuevos.

ZH · 双元音切换音色时沿用同一重音包络。前后事件使用相同的持续音标识和完整重音区间。缺失、过期、不匹配或常规切换失败时返回 false。原 articulate 仍重新开始包络。事件字段不变。

| [C++17](../../../../../sdk/singing-dsp/example/main.cpp) · 48 kHz | 0 | 8000 | 12000 |
|---|---|---|---|
| IPA | o | i | end |
| VocalStress · frames | 0 | 8000 | 12000 |

### [slicePitchCurve](../../../../../sdk/singing-dsp/include/ostf/singing/pitch_gesture.hpp)

```cpp
// GestureIssue slicePitchCurve(VocalPitchCurve& out, const VocalPitchCurve& src,
//                              uint32_t first, uint32_t end)
using namespace ostf::singing;
VocalPitchCurve word{{{0,-100},{9000,80},{18000,10}},48000,0,18000,true};
VocalPitchCurve voiced;
if (slicePitchCurve(voiced,word,2850,18000)!=GestureIssue::ok) return false;
// voiced.points.front().cents == -43
```

EN · On a worker, extract the interval [first,end) in host frames for a new attack after a consonant. Frame zero now carries the original pitch at first. Linear segments interpolate at both cuts. Step curves hold the last point. Outside the points, hold the nearest value. Failure leaves out unchanged.

JA · 子音の後に再発音する区間 [first,end) をホストのフレーム単位でワーカー上で切り出します。先頭は元の first の音程です。直線では両端を補間し、階段状では直前の値を維持します。点列の外側は最寄りの値です。失敗時は出力を変更しません。

ES · En un hilo de trabajo extraiga [first,end) en cuadros del anfitrión para reanudar tras una consonante. El cuadro cero conserva el tono original en first. Se interpolan los extremos lineales. Los escalones mantienen el último valor y fuera de los puntos se conserva el más próximo. Un error deja la salida intacta.

ZH · 在工作线程按宿主帧截取 [first,end)，用于辅音后再次发音。第零帧保留原 first 处的音高。线性段在两端插值，阶梯段保持前值，点列外使用最近值。失败时输出不变。

| [example/main.cpp](../../../../../sdk/singing-dsp/example/main.cpp) · GestureIssue | contract |
|---|---|
| clock | 44100 / 48000 / 96000 Hz |
| timing | begin ≤ first < end ≤ src.end · nonempty, strictly increasing points within source |
| intensity | finite cents in [−2400,2400] |
| limit | ≤4096 points per input and output |
| ok | begin = 0 · duration = end − first |

### [VocalPlayer](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) · [VocalPolyphony](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp) · setNoteAccent / articulateLayered

```cpp
// Both players
// bool setNoteAccent(unsigned channel,int key,std::int32_t id,const VocalAccent& envelope,
//                    uint32_t elapsed,bool scale=false) noexcept
// bool VocalPlayer::articulateLayered(const VocalEvent& phone,bool carryStress,bool keepGlide=true) noexcept
// bool VocalPolyphony::articulateLayered(VocalEvent phone,bool carryStress,bool keepGlide=true) noexcept
// Example at 48 kHz. attack has no event accent. Check each return.
if (!player.dispatch(attack)) return false;
if (!player.setNoteAccent(attack.channel,attack.key,attack.noteId,{48000,0,18000,.85},2850))
    return false;
// After rendering to the next phone, start its own lexical stress.
if (!player.articulateLayered(phone,false)) return false;
```

EN · Immediately after a successful attack, apply the note envelope once with elapsed host frames since note start, including prior consonants. The optional scale follows gesture depth. On a held phone change use true for carryStress only within the same marked nucleus. Existing dispatch and articulate still reject conflicting accents. False from setNoteAccent leaves the already dispatched note sounding.

JA · 発音成功直後、先行する子音を含む音符開始からの経過ホストフレームを指定し、音符のアクセントを一度だけ設定します。scale は表現の深さに追従します。同じ強勢付き母音の途中で切り替えるときだけ carryStress を true にします。従来の dispatch と articulate の競合判定は維持します。setNoteAccent の失敗時も開始した音は鳴り続けます。

ES · Tras un ataque aceptado, aplique una vez la envolvente con los cuadros transcurridos desde el inicio de la nota, incluidas las consonantes. scale sigue la profundidad expresiva. Use carryStress solo dentro del mismo núcleo acentuado. Se mantienen las restricciones de dispatch y articulate. Si setNoteAccent falla, la nota iniciada sigue sonando.

ZH · 起音成功后立即设置一次音符包络，已过宿主帧数从音符起点计算，包括先前的辅音。scale 跟随表现深度。仅同一重读元音内切换时启用 carryStress。原 dispatch 和 articulate 的冲突检查不变。setNoteAccent 失败时已触发的音符仍会发声。

| [example/main.cpp](../../../../../sdk/singing-dsp/example/main.cpp) | false |
|---|---|
| setNoteAccent | invalid rate or envelope · elapsed ≥ end · missing, released, deferred or already accented note |
| articulateLayered | invalid articulation · carryStress without matching active stress |

### [VocalLevelCurve · VocalPlayer::setNoteLevelCurve](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) · [VocalPolyphony::setNoteLevelCurve](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp)

```cpp
// static std::unique_ptr<const VocalLevelCurve> VocalLevelCurve::prepare(
//     uint32_t rate,const std::vector<VocalLevelCurve::Point>& points)
// Both players
// bool setNoteLevelCurve(unsigned channel,int key,std::int32_t id,
//                        const VocalLevelCurve& curve,uint32_t elapsed=0) noexcept
auto levels=ostf::singing::VocalLevelCurve::prepare(48000,{{0,.2},{9000,1},{18000,.35}});
if (!levels) return false;
// At the audio boundary, after dispatching the attack
if (!player.setNoteLevelCurve(attack.channel,attack.key,attack.noteId,*levels,0)) return false;
// Retain levels until reset and retirement of borrowed checkpoints.
```

EN · Fade one held note independently of CC11 and other voices. Prepare linear amplitude points on a worker. Bind immediately after a successful attack. Articulation preserves time. On a retrigger bind again with elapsed host frames. The last gain holds through release. The next note starts without this curve. Rebuild C++ consumers.

JA · CC11 や他の声部とは別に、保持中の1音だけの音量を変えられます。ワーカーで振幅倍率の点列を準備し、発音成功直後に設定します。音素の切替では経過時間が続きます。再発音時は経過ホストフレームを渡し直します。最後の倍率は余韻まで維持し、次の音符には引き継ぎません。C++ 利用側を再ビルドしてください。

ES · Controle la amplitud de una nota independientemente de CC11 y otras voces. Prepare puntos lineales fuera del hilo de audio y asigne la curva tras el ataque. La articulación conserva el tiempo. En otro ataque indique los cuadros transcurridos. La ganancia final se mantiene durante la liberación. La nota siguiente empieza sin curva. Recompile el cliente C++.

ZH · 独立于 CC11 和其他声部调节单个音符的音量。工作线程准备线性振幅点，成功起音后立即绑定。音素切换保持时间，再次起音时传入已过的宿主帧数。末值延续到尾音，下一音符不继承。请重新编译 C++ 调用端。

| [C++ example](../../../../../sdk/singing-dsp/example/main.cpp) | contract |
|---|---|
| prepare → nullptr | rate outside 44100/48000/96000 · count outside 2…4096 · first frame ≠ 0 · unordered or duplicate frames · gain outside [0,1] or nonfinite |
| setNoteLevelCurve → false | rate mismatch · elapsed ≥ final frame · absent, released, deferred or already bound note |
| lifetime | immutable · pin through reset and checkpoints · failed bind does not undo attack |

### [VocalWheel · VocalMidiRun](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp)

```cpp
// bool VocalWheel::decode(VocalEvent& out,unsigned offset,unsigned status,
//                         unsigned low,unsigned high) const noexcept
// bool VocalMidiRun::arm(unsigned first,unsigned count,unsigned midiKey,
//                        unsigned gain,unsigned owner,uint32_t offset,uint32_t delay) noexcept
// bool pending() const noexcept · bool advance(unsigned next,uint32_t delay) noexcept
// bool finishBlock(uint32_t frames) noexcept · unsigned cancel(unsigned cursor) noexcept
using namespace ostf::singing;
VocalWheel wheel{2,true};
VocalEvent bend{};
if (!wheel.decode(bend,0,0xe0,127,127)) return false;
VocalMidiRun run;
if (!run.arm(0,3,65,108,0,0,2850)) return false;
// Consume the next row when due falls inside the block.
if (!run.advance(2,12300)) return false;
auto nextRow=run.cancel(2); // 3
```

EN · For one held gate per lane, keep the pending row deadline with the playback checkpoint. After each transition pass the next unread row and the delay to it. Finish every block after dispatch. A release skips remaining rows. Wheel range is 0…24 semitones. The default reaches both endpoints. Set symmetric for divisor 8192 on both sides.

JA · レーンごとに1つの発音を保持し、次の切替時刻を再生位置とともに保存します。切替後に次の未読行とそこまでの間隔を渡し、イベント処理後にブロックを終了します。離鍵で残りの行を飛ばします。ベンド幅は0～24半音です。既定は両端で指定幅に達し、symmetric では上下とも8192で割ります。

ES · Mantenga una nota por carril y guarde el próximo cambio con el punto de reproducción. Tras cada transición indique la próxima fila y su intervalo. Finalice el bloque después de procesar los eventos. Al soltar la tecla se omiten las filas pendientes. Rango de 0 a 24 semitonos. Por defecto se alcanzan ambos extremos. symmetric usa divisor 8192 para ambos lados.

ZH · 每条通道保持一个音符，并将下次切换时刻随播放位置保存。切换后传入下一未读行和间隔，处理完事件再结束块。松键跳过剩余行。弯音范围为0至24半音，默认两端达到指定值，symmetric 模式两侧除数均为8192。

| [example/main.cpp](../../../../../sdk/singing-dsp/example/main.cpp) | false |
|---|---|
| decode | invalid MIDI wheel or range · preserves out |
| arm | busy, count outside 2…1024, row overflow, key outside 0…127 or velocity outside 1…127, zero delay |
| advance | idle, beyond end, pending delay zero or overflow |
| finishBlock | missed dispatch · due == frames moves to frame 0 of next block |

### [VocalPolyphony::previewReplacement](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp)

```cpp
// bool previewReplacement(const VocalEvent& e,Displaced& displaced) const noexcept
ostf::singing::VocalPolyphony::Displaced old;
if (!player.previewReplacement(attack,old)) return false;
// Check capacity for the pending phonemes before committing the attack.
if (!player.dispatchReplacingFirst(attack,old)) return false;
```

EN · On the audio thread, check whether the next positive note-on would displace a pending articulation. Invalid attacks return false. Channel zero means no displacement. No state changes. Dispatch before the next event or rendered frame.

JA · オーディオスレッドで、次のノートオンにより発音中の鍵が置き換わるかを事前確認します。不正な発音要求は false、置換なしはチャンネル0です。状態は変わりません。次のイベント処理やフレーム出力の前に発音してください。

ES · Consulte en el hilo de audio si el próximo ataque desplazará otra nota. Un ataque inválido devuelve false. El canal cero indica que no hay sustitución. No cambia el estado. Envíe el ataque antes del siguiente evento o cuadro.

ZH · 在音频线程预查下一次起音是否会替换其他音符。无效起音返回 false，通道零表示不替换。查询不改变状态，请在下一事件或输出帧前触发起音。

[example/main.cpp](../../../../../sdk/singing-dsp/example/main.cpp) · 16 held voices → preview → replacement · channel 1 / MIDI 50 / note ID 31

### [VocalKeyMap](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp)

```cpp
// bool append(unsigned key, unsigned count) noexcept
// unsigned first(unsigned key) const noexcept
// unsigned rows() const noexcept
ostf::singing::VocalKeyMap keys;
if (!keys.append(69, 4) || !keys.append(57, 1)) return false;
const unsigned row = keys.first(57); // 4
if (row == ostf::singing::VocalKeyMap::missing) return false;
```

| MIDI | first | rows |
|---|---|---|
| 69 | 0 | 0…3 |
| 57 | 4 | 4 |
| 69 | 0 | 0…3 |

EN · For repeatable syllables, build one table per channel and singer in prepared row order. Each append registers one key (0…127) with a positive row count. Duplicates, invalid keys or totals above 1024 return false without mutation. rows() gives the total. first() returns missing for invalid or unassigned keys. Keep the table immutable during playback. The host owns row storage and checks sample pitches. Existing sequential playback is unchanged.

JA · 同じ鍵で同じ音節を繰り返すには、チャンネルと歌手ごとに準備した行の順で登録します。append は鍵番号0～127と正の行数を受け取り、重複・範囲外・合計1024行超過では変更せず false を返します。rows() は合計行数、first() は先頭行を返し、無効・未登録の鍵では missing を返します。ホストは素材の音程を照合し、行を保持し、再生中は表を変更しません。既存の順送りは変更ありません。

ES · Para repetir sílabas, cree una tabla por canal y cantante en orden de filas. append acepta una tecla de 0 a 127 y una cantidad positiva. Los duplicados, valores inválidos o más de 1024 filas devuelven false sin cambios. rows() indica el total y first() devuelve missing para teclas inválidas o sin asignar. Conserve la tabla sin cambios durante la reproducción. El anfitrión mantiene las filas y verifica las alturas. La lectura secuencial se mantiene.

ZH · 每个通道和歌手按行顺序建表，以便同键重复音节。append 接受0至127的键号和正行数。重复、无效或总数超过1024行时返回 false 并保持原表。rows() 返回总数，first() 对无效或未分配的键返回 missing。宿主保存行并核对音高，播放期间不要更改表。原有顺序播放不变。

[Example · C++17](../../../../../sdk/singing-dsp/example/main.cpp)

### [VocalKeyChoices](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp)

```cpp
// bool append(unsigned key, unsigned count) noexcept
// unsigned keyAt(unsigned row) const noexcept
// bool select(Selection& state, unsigned row) const noexcept
// unsigned first(const Selection& state, unsigned key) const noexcept
ostf::singing::VocalKeyChoices choices;
ostf::singing::VocalKeyChoices::Selection state;
if (!choices.append(60, 2) || !choices.append(60, 1)) return false;
if (!choices.select(state, 2)) return false;
const auto row = choices.first(state, 60); // 2
```

| key | group | default | select(state, 2) |
|---|---|---|---|
| 60 | 0…1 | 0 | — |
| 60 | 2 | — | 2 |

EN · Prepare multiple syllables per MIDI key (0…127). append rejects zero lengths and totals above 1024 rows. keyAt recognizes only group heads. select rejects invalid heads without changing state. first returns the chosen head or the first registered group. Invalid queries return VocalKeyMap::missing. Save Selection per channel with the immutable table's revision. Reset it when rebuilding. VocalKeyMap still rejects duplicates.

JA · MIDI鍵番号0～127ごとに複数の音節を登録できます。append は長さ0や合計1024行超過を拒否します。keyAt は音素群の先頭だけを認識し、select は無効な行では変更せず false を返します。first は選択中の先頭行、未選択なら最初の登録行を返します。無効な参照は VocalKeyMap::missing です。Selection はチャンネルごとに表の版とともに保存し、表を再構築したら初期化します。VocalKeyMap は従来どおり重複を拒否します。

ES · Registre varias sílabas por tecla MIDI (0…127). append rechaza longitud cero o más de 1024 filas en total. keyAt solo reconoce inicios de grupo. select rechaza filas inválidas sin cambios. first devuelve el inicio elegido o el primero registrado. Las consultas inválidas devuelven VocalKeyMap::missing. Guarde Selection por canal con la versión de la tabla y reiníciela al reconstruir. VocalKeyMap sigue rechazando duplicados.

ZH · 每个 MIDI 键（0…127）可注册多个音节。append 拒绝零长度或总计超过1024行。keyAt 仅识别组首行。select 对无效行返回 false 并保留原选择。first 返回已选首行，默认使用首个注册组。无效查询返回 VocalKeyMap::missing。按通道保存 Selection 及表版本，重建表后重置。VocalKeyMap 仍拒绝重复键。

[Example · C++17](../../../../../sdk/singing-dsp/example/main.cpp)

### [VocalPlayer](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) · [VocalPolyphony](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp) · retriggerHeld

```cpp
// bool VocalPlayer::retriggerHeld(const VocalEvent& e) noexcept
// bool VocalPolyphony::retriggerHeld(VocalEvent e) noexcept
// attack is an already prepared positive-velocity note-on.
attack.offset = 0;
attack.join = true;
if (!player.retriggerHeld(attack)) return false;
```

EN · At an audio boundary, start a prepared consonant on the matching channel, key and note ID. The new velocity and attack controls apply. Invalid events, released keys, pedal-only sustain or an absent voice return false without allocating a lane. Use articulate to inherit the old attack controls.

JA · オーディオ処理の区切りで、チャンネル・鍵・ノートIDの一致する押鍵中の声に準備済み子音を発音させます。新しい打鍵強度と発音開始時の設定が適用されます。不正なイベント、離鍵済み、ペダルだけの保持、発音なしの場合は声部を追加せず false を返します。開始時の設定を引き継ぐ場合は articulate を使います。

ES · En el límite de audio, inicie una consonante preparada en el canal, tecla e ID de nota correspondientes. Se aplican los nuevos controles de ataque y velocidad. Un evento inválido, una tecla liberada, sostenida solo por pedal o sin voz devuelve false sin asignar otra voz. Use articulate para conservar los controles anteriores.

ZH · 在音频边界为匹配通道、键和音符 ID 的按键播放准备好的辅音，采用新力度和起音控制。无效事件、已松键、仅踏板保持或没有发声时返回 false，不分配新声部。保留原起音控制请用 articulate。

[Example · C++17](../../../../../sdk/singing-dsp/example/main.cpp)

| key | note ID | pedal | retriggerHeld |
|---|---|---|---|
| 60 down | 31 → 32 | off | false |
| 60 down | 31 → 31 | off | true |
| 60 up | 31 → 31 | on | false |

### [VocalPlayer](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp) · [VocalPolyphony](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp) · retriggerExpressive

```cpp
// bool VocalPlayer::retriggerExpressive(const VocalEvent& e, const VocalAttackControls& controls) noexcept
// bool VocalPolyphony::retriggerExpressive(VocalEvent e, const VocalAttackControls& controls) noexcept
ostf::singing::VocalAttackControls controls{};
controls.level = preparedGain.get();
controls.levelElapsed = 91;
controls.accent = {hz, 0, hz / 10, .5};
controls.accentElapsed = 87;
controls.scaleAccent = false;
if (!player.retriggerExpressive(attack, controls)) return false;
```

EN · Replace a held attack with pitch and entry from the event, an optional borrowed level curve and a copied note accent. Offsets are elapsed host frames, strictly before each end. Pin the curve through playback and checkpoints. The separate accent may overlap stress. Never supply two accents. Invalid controls, a mismatched rate or an unheld note return false without changing playback. Use retriggerHeld for an event alone.

JA · 押鍵中にイベントのピッチと入り方、任意の音量カーブ、音符のアクセントをまとめて設定します。経過時間はホストのフレーム数で、各終了位置未満を指定します。アクセントはコピーし、音量カーブは再生と保存地点の利用が終わるまで保持します。別指定のアクセントは語強勢と併用できます。アクセントの二重指定、設定不正、レート不一致、離鍵時は再生を変えず false を返します。イベントだけの場合は retriggerHeld を使えます。

ES · Cambie una nota sostenida con tono y entrada del evento, curva de nivel prestada y acento copiado. Los tiempos transcurridos son fotogramas del anfitrión anteriores al fin. Mantenga la curva durante la reproducción y los puntos guardados. El acento separado admite énfasis léxico. Un acento duplicado, datos inválidos, frecuencia distinta o tecla liberada devuelven false sin cambios. Para el evento solo use retriggerHeld.

ZH · 按住时同时应用事件音高、起音、借用的音量曲线与复制的音符重音。已过时间以宿主帧计，必须小于各自终点。播放及检查点使用期间保留曲线。单独传入的音符重音可与词重音叠加。重复重音、无效参数、采样率不符或已松键时返回 false，原播放不变。仅传入事件时可用 retriggerHeld。

[Example · C++17](../../../../../sdk/singing-dsp/example/main.cpp)

### [VowelSpectrum · timed sustain](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp)

```cpp
// VowelSpectrum(const VocalSample& sample, unsigned vowel, Mode mode, uint32_t gate48)
// uint32_t sustainEnd48() const noexcept
// double sourceFrame(double elapsed48) const noexcept
using Spectrum = ostf::singing::VowelSpectrum;
Spectrum held(sample, vowel, Spectrum::Mode::tracking, 48000);
attack.spectrum = &held; // retain held and the sample while referenced
```

EN · For a known note duration, give the total 48 kHz frame count from attack. The recorded prefix and the first 240 vowel frames run at normal speed. The remaining first pass reaches loopEnd − blend at the gate. Pitch, release and later loops keep their own clocks. Zero or shorter gates keep native timing and report sustainEnd48() = 0. sourceFrame takes a nonnegative first-pass time before wrapping. Prepare on a worker. An unusable stretch interval throws std::invalid_argument. Send note-off separately.

JA · 長さが決まった音符では打鍵からの総時間を48 kHz換算のフレーム数で指定します。子音と母音冒頭240フレームは元の速さを保ち、最初の再生で指定時刻に loopEnd − blend へ到達します。音程、離鍵後の処理、後続ループの速さは変えません。0または伸長不要の短い指定では従来どおりで sustainEnd48() は0です。sourceFrame はループ折り返し前の非負の経過時間を受け取ります。準備は再生処理の外で行います。伸ばせる区間がないと std::invalid_argument になります。離鍵は別に送ります。

ES · Indique la duración total desde el ataque en fotogramas a 48 kHz. El prefijo y los primeros 240 fotogramas de la vocal mantienen su velocidad. La primera pasada alcanza loopEnd − blend al final indicado. La altura, la liberación y los bucles siguientes no se ralentizan. Cero o duraciones cortas conservan el comportamiento anterior y sustainEnd48() devuelve 0. sourceFrame recibe tiempo no negativo antes del bucle. Prepare fuera del hilo de audio. Un tramo imposible de extender lanza std::invalid_argument. Envíe la liberación por separado.

ZH · 以48 kHz帧数指定从起音起算的总时长。辅音和元音开头240帧保持原速，首次播放在指定时刻到达 loopEnd − blend。音高、释放和后续循环保持原时钟。0或无需延长时保持原行为，sustainEnd48() 返回0。sourceFrame 接收首次循环折返前的非负经过时间。在音频线程外准备。没有可延长区间时抛出 std::invalid_argument。松键需单独发送。

[Example · C++17](../../../../../sdk/singing-dsp/example/main.cpp)

### [VowelSpectrum::Hold](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp) · MIDI

```cpp
// VowelSpectrum(const VocalSample&, unsigned vowel, Mode, Hold)
// uint32_t holdHalf48() const noexcept
using S = ostf::singing::VowelSpectrum;
S open(sample, vowel, S::Mode::tracking, S::Hold{11040});
// Assign &open to the attack spectrum. Keep sample and open alive.
```

EN · Use when note-off time is unknown. After the consonant and 240 vowel frames, position advances by t/(t + half48) of the span left to loopEnd − blend. Both times use 48 kHz frames. Prepare on a worker. A half48 below 480 or an empty span throws std::invalid_argument. holdHalf48() is zero outside this mode. Send note-off separately. Existing constructors retain native or timed playback.

JA · 離鍵時刻が未定の鍵盤演奏用です。子音と母音冒頭240フレームの後、loopEnd − blend までの残り区間を経過時間 t に対して t/(t + half48) の割合で進みます。時間はともに48 kHz換算です。ワーカーで準備し、half48 が480未満か区間が空なら std::invalid_argument になります。他の方式では holdHalf48() は0です。離鍵は別途送ります。既存の原速・長さ指定は変更ありません。

ES · Para teclas sin fin conocido. Tras la consonante y 240 fotogramas de vocal, se recorre la fracción t/(t + half48) del tramo hasta loopEnd − blend. Ambos tiempos usan fotogramas a 48 kHz. Prepare en un hilo auxiliar. half48 inferior a 480 o un tramo vacío lanza std::invalid_argument. holdHalf48() devuelve cero en otros modos. Envíe la liberación aparte. Se conservan los modos anteriores.

ZH · 用于松键时间未知的键盘演奏。辅音及元音起始240帧后，按 t/(t + half48) 的比例向 loopEnd − blend 推进，时间均为48 kHz帧数。在工作线程准备。half48 小于480或区间为空时抛出 std::invalid_argument。其他模式下 holdHalf48() 返回0。松键需单独发送。原速和指定时长方式不变。

| [Example](../../../../../sdk/singing-dsp/example/main.cpp) · half48 = 11040 | t = 0 ms | 230 ms | 690 ms |
|---|---:|---:|---:|
| → loopEnd − blend | 0% | 50% | 75% |

### [VowelSpectrum::Opening](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp) · MIDI

```cpp
// VowelSpectrum(const VocalSample&, unsigned vowel, Mode, Opening)
// uint32_t stableFrame48() const noexcept
// uint32_t arrivalFrame48() const noexcept
using S = ostf::singing::VowelSpectrum;
S shortNote(sample, 2400, S::Mode::tracking, S::Opening{9600,7200,0});
event.spectrum = &shortNote; // keep both sample and shortNote alive
```

EN · A short note can reach a stable vowel early. Set the packet's voiced onset as vowel. Opening{stable48,gate48,half48} uses absolute 48 kHz frames from attack for the stable marker and gate end. Keep 240 voiced frames dry-to-spectral at native speed. Reach the marker by halfway through the voiced gate, then play the stable span at native speed or slower. For unknown duration set gate48 to zero and optionally supply Hold half-time after the marker. Prepare off the audio thread. Existing constructors report zero for both new getters.

JA · 短い音符で安定した母音に早めに移れます。vowel に録音の有声化開始を指定します。Opening{stable48,gate48,half48} の最初の2値は打鍵から安定母音までと離鍵までの48 kHz換算フレーム数です。冒頭240フレームの原音からスペクトルへの移行は原速です。有声区間の前半までに目標位置へ達し、その後は原速以下で進みます。離鍵未定なら gate48 を0にし、必要なら安定母音到達後の Hold の中間点までの時間を指定します。準備は音声処理の外で行い、従来のコンストラクターでは新しい取得関数は両方0を返します。

ES · Para notas breves, indique el inicio sonoro en vowel. stable48 y gate48 cuentan desde el ataque a 48 kHz. Se mantienen los primeros 240 fotogramas y se alcanza la vocal estable en la primera mitad sonora. Después la velocidad no supera la original. Para duración desconocida use gate48 cero y, opcionalmente, half48 desde la vocal estable. Prepare fuera del hilo de audio. Ambos métodos nuevos devuelven cero con los constructores anteriores.

ZH · 短音符可提前到达稳定元音。vowel 表示开始发声的位置，stable48 和 gate48 均从起音按48 kHz帧计。保留前240帧原速过渡，发声区间前半段内到达稳定元音，此后不超过原速。松键时间未知时 gate48 设为0，可选用 half48 控制稳定元音后的速度。请在音频线程外准备，旧构造方式的两个新查询值均为0。

`std::invalid_argument` · require `vowel + 240 < stable48 < loopEnd - blend`, `gate48 == 0 || gate48 >= vowel + 482`, `half48 == 0 || (gate48 == 0 && half48 >= 480)`. stableFrame48() = packet marker, arrivalFrame48() = elapsed frames to reach it. sustainEnd48() = elapsed frames at the blend boundary for a finite scan. Send note-off separately.

| [Example](../../../../../sdk/singing-dsp/example/main.cpp) · 48 kHz | vowel | transition | stable | gate |
|---|---:|---:|---:|---:|
| elapsed | 2400 | 2640 | 4800 | 7200 |
| sourceFrame | 2400 | 2640 | 9600 | 12000 |

### [VowelSpectrum::Opening::last48](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp)

```cpp
// uint32_t lastFrame48() const noexcept
using S = ostf::singing::VowelSpectrum;
S bounded(sample, 2400, S::Mode::tracking, S::Opening{9600,19200,0,14400});
S keyboard(sample, 2400, S::Mode::tracking, S::Opening{9600,0,11040,14400});
```

EN · For a reliable vowel span independent of looping, supply an absolute packet end in 48 kHz frames. Require vowel + 240 < stable48 < last48 < sample.frames or expect std::invalid_argument. lastFrame48() returns the supplied end. Zero keeps the previous loop behavior. For a finite scan, sustainEnd48() gives the arrival time at last48. The spectral envelope stays there while phase and pitch continue. Hold approaches the end asymptotically. Note-off from the stable span crossfades into the original release tail.

JA · ループと独立して母音の安定区間を指定するには、録音内の終端位置を48 kHz換算で渡します。vowel + 240 < stable48 < last48 < sample.frames を満たさない指定は std::invalid_argument です。lastFrame48() で指定値を取得できます。0なら従来のループ動作です。長さ指定では sustainEnd48() の時刻に終端へ達し、音色を保って位相と音程の変化を続けます。Hold では徐々に終端に近づきます。安定区間で離鍵すると元の録音の末尾へクロスフェードします。

ES · lastFrame48() devuelve la posición final a 48 kHz. Cero mantiene el bucle anterior. Se exige vowel + 240 < stable48 < last48 < sample.frames o se lanza std::invalid_argument. Al llegar a sustainEnd48() se mantiene la envolvente y continúan la fase y la altura. Hold se acerca al final gradualmente. Al soltar en el tramo estable se funde con la cola original.

ZH · lastFrame48() 返回48 kHz录音中的终点，0保留原循环。要求 vowel + 240 < stable48 < last48 < sample.frames，否则抛出 std::invalid_argument。到达 sustainEnd48() 后保持频谱包络，继续更新相位和音高。Hold 逐渐趋近终点。稳定区间松键时交叉淡入原录音尾部。

| [Example](../../../../../sdk/singing-dsp/example/main.cpp) · 48 kHz | 400 ms | 1 s | 1 h |
|---|---:|---:|---:|
| bounded.sourceFrame | 14400 | 14400 | 14400 |

### [BankNote::fitPickup](../../../../../sdk/singing-dsp/include/ostf/singing/bank_note.hpp) · 48 kHz

```cpp
// static Pickup fitPickup(const unsigned char* packet, std::size_t bytes,
//     unsigned pre, unsigned vowel, unsigned first, unsigned budget,
//     bool allowCompression=false)
using Note = ostf::singing::BankNote;
auto take = Note::fitPickup(data.data(), data.size(), 800, 960, 200, 300, true);
auto bank = Note::prepare(take.packet, 57, take.vowel, take.end, take.pre, 0);
```

EN · On a worker, fit a trusted zero-origin OSTFPCM1 recording to the time available before the score anchor. first is the host-approved earliest attack, pre the score anchor, vowel the voiced onset. Only discard leading frames up to first. Require explicit permission to compress the remaining pickup by averaging signed PCM over each output interval. Compression changes consonant pitch and timbre. Keep the suffix from pre byte-exact. Rebase absolute markers by the change in pre and verify overlap before preparing the bank.

日本語 · ワーカーで先行時間に収まる録音を準備します。原点0の OSTFPCM1 を渡し、first にホストが確認した発音開始、pre にスコアの基準位置、vowel に有声化開始を指定します。first までの余白を必要な分だけ削ります。明示的に許可した場合のみ、符号付きPCMの区間平均で残る先行部分を短縮します。子音の音高と音色は変化し得ます。元の pre 以降のバイトは保持します。絶対位置は pre の差だけ前に移し、重なり時間も確認してください。

ES · En un hilo auxiliar, use OSTFPCM1 con origen cero. first marca el primer ataque autorizado, pre el anclaje musical y vowel el comienzo sonoro. Quite solo el margen necesario hasta first. Con permiso explícito se promedia el PCM con signo para acortar el resto, lo que puede alterar altura y timbre. Se conservan los bytes desde pre. Reajuste las posiciones absolutas por la diferencia de pre y compruebe el solapamiento.

ZH · 工作线程使用零起点 OSTFPCM1。first 为宿主确认的发音起点，pre 为歌曲对齐点，vowel 为开始发声的位置。先按需去掉 first 前的空白。仅在明确允许时用带符号 PCM 区间平均压缩剩余前缀，可能改变辅音音高和音色。保留原 pre 起的全部字节。按 pre 差值平移绝对标记并检查重叠。

Pickup owns packet and reports pre, vowel, end, trimmed (discarded leading frames), compressed. std::invalid_argument for malformed input, nonzero origin, over 192000 frames, failure of first ≤ pre ≤ vowel < end, or required compression without consent or with budget < 2.

| [Example](../../../../../sdk/singing-dsp/example/main.cpp) | pre | vowel | trimmed | compressed |
|---|---:|---:|---:|---|
| original | 800 | 960 | 0 | false |
| budget 700 | 700 | 860 | 100 | false |
| budget 300 | 300 | 460 | 200 | true |

### [BankNote::planPickups](../../../../../sdk/singing-dsp/include/ostf/singing/bank_note.hpp) · 48 kHz

```cpp
// static PickupPlan planPickups(const std::vector<PickupGate>& gates)
using Note = ostf::singing::BankNote;
auto plan = Note::planPickups({{0,1600,800,960,1000,true},
                               {1600,4000,800,960,1000},
                               {4200,6400,800,960,1000}});
if (plan.failed != SIZE_MAX) return false;
```

EN · Map one monophonic lane to absolute 48 kHz frames before planning. Each row contains anchor48, off48, pre, vowel, minimum48 and linked. The first pickup is unchanged. A linked release at the next anchor may move earlier while retaining the previous vowel lag and minimum voiced duration. A fixed release permits only the gap. Pass each resulting budget to fitPickup on a worker. No implicit compression.

日本語 · 単音声部の各行を48 kHz換算の絶対位置に変換します。順に基準時刻、離鍵時刻、録音内の基準位置、有声化開始位置、最短発声時間、次音との連結指定です。先頭の先行時間は維持します。次の基準時刻に連結する離鍵は、母音までの遅れと最短発声時間を確保して前倒しできます。独立した離鍵では休符の範囲だけを使います。結果をワーカーで fitPickup に渡します。短縮は別途許可します。

ES · En una voz monofónica a 48 kHz, indique anclaje, liberación, posición de anclaje en el audio, comienzo sonoro, duración sonora mínima y enlace. El primer anticipo se conserva. Un enlace permite adelantar la liberación hasta preservar el retraso y el mínimo de la vocal. Sin enlace solo se usa el silencio. Aplique fitPickup en un hilo auxiliar con permiso explícito para comprimir.

中文 · 单音声部按48 kHz帧计，依次提供对齐时间、松键时间、录音对齐位置、发声起点、最短发声时长和连音标记。首音保留原提前量。连音可在保留发声延迟和最短时长后提前松键，否则只使用休止间隔。工作线程调用 fitPickup，压缩需另行允许。

PickupPlan.budgets contains one upper limit per gate. On error budgets is empty and failed gives the zero-based row being checked. Require pre ≤ vowel < 192000, minimum48 > 0, positive nonoverlapping gates covering vowel − pre + minimum48, linked only with off48 equal to the next anchor48. The caller checks actual packet size and host sample rounding.

| [Example](../../../../../sdk/singing-dsp/example/main.cpp) | anchor48 | off48 | linked | budget |
|---|---:|---:|---|---:|
| 1 | 0 | 1600 | true | 800 |
| 2 | 1600 | 4000 | false | 440 |
| 3 | 4200 | 6400 | false | 200 |

### [VocalBreath](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_breath.hpp) · explicit inhalation / exhalation

```cpp
// bool reset(unsigned hz) noexcept
// bool start(double strength, bool inhale, uint64_t frames, uint64_t key,
//            uint64_t elapsed=0) noexcept
// bool active() const noexcept
// float sample() noexcept
// float sampleAt(double progress) noexcept
// void stop() noexcept
ostf::singing::VocalBreath air; // keep one instance per channel
if (!air.reset(48000)) return false; // prepare
if (!air.start(.8,true,12000,0x12345678abcd1234ULL)) return false;
for (unsigned i=0;i<frames;++i) mono[i]+=expression[i]*air.sample();
```

EN · Generate a breath on an explicit marker without loading a recording. Use sample for a fixed gate or sampleAt for externally tracked score progress. Choose one clock per event. Multiply by channel expression once. Save a copy with the playback state for exact seeks. A fresh mid-event start resets filter history. Skip the generator when a packet or a baked layer provides the breath. The three moving resonances use the SDK offline model with streaming gain. Output differs from normalized offline PCM.

日本語 · 明示されたブレスを録音なしで発音します。固定長のときは sample、テンポに追従する場合は sampleAt にスコア上の進行率を渡し、1イベントにつき一方だけを使います。チャンネルの表情音量を1回だけ掛けます。途中再生で波形を一致させるには再生状態と一緒にインスタンスのコピーを保存します。途中位置から新規開始するとフィルター履歴は初期化されます。録音や合成済み音声にブレスがある場合は重ねません。SDKのオフライン方式と同じ3帯域の共鳴を使い、音量は逐次計算するため正規化済みPCMとは異なります。

ES · Genere respiraciones explícitas sin grabaciones. Use sample para duración fija o sampleAt para seguir el avance de la canción. Elija un reloj por evento. Aplique la expresión del canal una sola vez. Guarde una copia para saltos exactos. Un nuevo inicio intermedio reinicia los filtros. Evite sumar la misma respiración grabada. Las tres resonancias usan ganancia en tiempo de ejecución y difieren del PCM normalizado.

中文 · 无需录音即可根据显式标记生成呼吸。固定时长用 sample，跟随歌曲进度用 sampleAt，每个事件选一种时钟。通道表情音量只乘一次。保存实例副本以精确跳转，中途重新开始会重置滤波状态。已有录音或合成呼吸时不要叠加。采用三个动态共鸣频段，实时增益与离线归一化 PCM 不同。

reset accepts 8000–384000 Hz. start requires a configured rate, finite strength in [0,1], frames ≥ 2 and elapsed < frames in host samples. Invalid reset/start returns false without mutation. Zero strength or stop silences immediately. key selects noise, color and crest. sampleAt accepts normalized progress in [0,1), stops on other values and does not advance the fixed gate counter. The first 3 ms blend from the previous sample. No allocation or file access on the render path. [Example and checks](../../../../../sdk/singing-dsp/example/main.cpp).

| 250 ms / inhale / 0.8 / C++17 | 44.1 kHz | 48 kHz | 96 kHz |
|---|---:|---:|---:|
| RMS | 0.004906 | 0.004611 | 0.003983 |

### [VocalPhoneTiming](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_phone_timing.hpp) · [VocalPlayer::splicePhone](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp)

EN · Switch prepared consonant, glide and vowel packets within one held key. Retain the pitch trajectory. Call advance before each sample. Stop the clock on key release.

日本語 · 伸ばした音符のピッチを保ち、準備済みの子音・半母音・母音を切り替えます。各サンプルの直前に advance を呼び、離鍵で時計を止めます。

ES · Cambie consonante, semivocal y vocal preparadas en una tecla sostenida sin reiniciar la curva tonal. Llame a advance antes de cada muestra y detenga el reloj al soltar.

中文 · 在持续按键内切换预备好的辅音、介音和元音，保留音高曲线。每个采样前调用 advance，松键时停止计时。

```cpp
// After dispatching rows[0] on the same player. See internalPhones.
if (clock.advance() && !player.splicePhone(rows[clock.stage()],clock.spliceFrames()))
    return false;
return player.process(output,1,nullptr,0);
```

[Runnable example / 実行例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) · Windows x64 C++17/20 · 44.1, 48, 96 kHz

| m → j → a | m (ms) | j (ms) | a (ms) |
|---|---:|---:|---:|
| 200 ms | 42 | 32 | 126 |
| 2× @ 10 ms | 26 | 16 | 63 |

- `bool set(unsigned rate,const Segment* input,unsigned count)` copies 1–3 {Kind, ms} pairs (1–16383 ms). `bool mora(unsigned rate,unsigned ms,Kind onset,bool glide)` uses 195 ms for zero. Supply vowel for no onset and true only for a distinct glide.
- `bool followTempo(double remainingMs,double ratio)` takes finite nonnegative time left and finite positive old/new BPM. Future durations are rounded to whole ms, current duration includes elapsed time. Invalid configuration leaves the clock unchanged.
- `bool advance()` signals a change only. `unsigned stage()` is zero-based. The final segment waits for host release. `void stop()` cancels pending changes.
- `bool splicePhone(const VocalEvent& phone,unsigned frames,bool newAttack=false)` takes a valid positive note-on at offset 0 with one frame up to 6 ms. Use the same active key and note ID without a new accent, glide or curve, or true for a new attack. Explicit overlap and phase matching are incompatible. Failed calls leave playback unchanged. The clock advances separately. The offset correction acts before channel gain and retains no outgoing sample pointer. Existing dispatch and articulation calls remain available. Rebuild consumers after header changes.

### [VocalNoteEnvelope](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_phone_timing.hpp)

EN · One clock per dry voice. Keep the source running until the tail ends. Apply velocity once, outside the player when using this envelope.

日本語 · 声部ごとに音量を制御します。減衰が終わるまで元の声を鳴らし、ベロシティはこの包絡で一度だけ反映します。ブレスは別に加算します。

ES · Un reloj por voz seca. Mantenga la fuente hasta el final del decaimiento. Aplique la velocidad una sola vez y mezcle la respiración aparte.

中文 · 每个干声声部使用独立时钟。衰减结束前保持声源发音，力度只应用一次，呼吸声另行混入。

```cpp
VocalNoteEnvelope env;
if (!env.reset(48000) || !env.start(.8,300)) return false;
for (unsigned i=0;i<14400;++i) mono[i]*=float(env.next());
const auto tail=env.release(true); // 1728 frames at 48 kHz
for (unsigned i=0;i<tail;++i) mono[14400+i]*=float(env.next());
```

`bool reset(unsigned hz)` accepts 44100, 48000 or 96000. `bool start(double gain,unsigned ms,bool connected=false)` takes gain in (0,1] and 0–16383 ms. Zero means unknown. A connected attack above 1% retains its level and ramps velocity over at most 5 ms. `bool setDuration(unsigned ms,bool newPhone=false)` preserves note age. Set newPhone to restart only the local contour. Invalid inputs return false without mutation. `unsigned release(bool voiced)` returns remaining frames without restarting an active release. `double next()` advances one host frame and returns a multiplier, possibly above unity. Stop the source when `bool active() const` becomes false. Do not also apply the same gain contour via host automation.

[Checks / 検証 / Pruebas / 测试](../../../../../sdk/singing-dsp/example/main.cpp) · voiced 300 ms → 36 ms, 500 ms → 44 ms, unvoiced → 1/36 s, rounded to frames.

### [VocalSample::packet48](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_sample.hpp)

`static std::vector<unsigned char> packet48(const unsigned char* pcm16, std::size_t bytes, unsigned hz)`

EN · On a worker, decode one mono recording to raw signed PCM16LE. Pass 16, 24 or 48 kHz, at most 60 s. Null, empty, odd, oversized or unsupported input returns an empty vector. Keep the resulting OSTFPCM1 bytes alive during playback. The host supplies tuning.

日本語 · ワーカーで展開したモノラル符号付きPCM16LEを渡します。16・24・48 kHz、最長60秒。無効な入力は空配列です。再生中は変換したパケットを保持し、基準音高はホストから指定します。

ES · Pase PCM16LE mono con signo ya decodificado en un hilo auxiliar, a 16, 24 o 48 kHz y hasta 60 s. Una entrada inválida da un vector vacío. Conserve el paquete durante la reproducción e indique la afinación.

中文 · 在工作线程传入已解码的单声道有符号 PCM16LE，支持16、24、48 kHz，最长60秒。无效输入返回空向量。播放期间保留数据包，宿主提供音高。

```cpp
auto packet = VocalSample::packet48(raw, bytes, hz);
auto sample = VocalSample::prepareTuned(packet.data(), packet.size(), rootMidi, false);
if (!sample.pcm) return false;
```

| Hz | source frame i → packet frame | origin |
|---:|---:|---:|
| 16000 | 3i | 0 |
| 24000 | 2i | 0 |
| 48000 | i | 0 |

[Independent fixtures / 独立試験 / Pruebas / 测试](../../../../../sdk/singing-dsp/example/main.cpp) · Centered 16-tap Lanczos interpolation with repeated endpoint samples and signed 16-bit saturation between original frames. No automatic pitch detection, bank selection or container decoding.

### [transposeVariableVowel](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_vowel.hpp) · [VowelSpectrum::PeriodRange](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp)

EN · For a known single vowel with a moving fundamental, opt in during worker preparation. The default still uses a narrow period band. Keep the source packet and spectrum alive during playback. Do not retry rejected input automatically.

日本語 · 単独の母音で音高の揺れが大きい場合に、準備時に明示的に選びます。従来の判定幅は維持します。再生中はパケットと解析結果を保持します。拒否された入力を自動で再試行しません。

ES · Para una vocal aislada con altura variable, active la opción durante la preparación. Se mantiene el intervalo anterior por defecto. Conserve el paquete y el espectro mientras suena. No reintente automáticamente.

中文 · 对已知音高波动的单独元音，在预处理时显式选择。默认仍用原周期范围。播放期间保留数据包和频谱。拒绝后不自动重试。

```cpp
std::vector<unsigned char> transposeVariableVowel(
    const std::vector<unsigned char>& packet, double sourceMidi, unsigned vowel, int target);
VowelSpectrum spec(VowelSpectrum::PeriodRange::variable, loopedSample,
                   vowel, VowelSpectrum::Mode::tracking);
on.spectrum = &spec; // on.sample must match loopedSample
```

Same units and limits as transposeRecordedVowel and the basic VowelSpectrum constructor. Worker only. The analyzed region begins at zero-based frame vowel in 48 kHz mono OSTFPCM1. Supply the source tuning separately. The wider interval can select a harmonic on ambiguous recordings. Both paths throw std::invalid_argument on inadequate periodic evidence. The offline identity request still returns the original packet after validation.

| PeriodRange | local period / nominal | required correlation | required voiced frames |
|---|---|---|---|
| fixed (default) | 0.95–1.05 | > 0.65 | ≥ 50% |
| variable | 0.76–1.32 | > 0.65 | ≥ 50% |

[Independent test / 独立試験 / Prueba / 测试](../../../../../sdk/singing-dsp/example/main.cpp) · 248–272 Hz input with nominal 220 Hz. Check rejection by the fixed band, preservation before the vowel, the 440 Hz output component offline and in 128-frame blocks, and refusal of silence.

### [RecordedArticulation](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_articulation.hpp) · [VowelSpectrum::Opening](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp)

EN · Prepare one isolated consonant and vowel on a worker. Approve the estimated tuning and markers before publishing. A protected prefix stays at native speed. Keep the original packet and spectrum alive until playback releases them.

日本語 · ワーカーで子音付きの単音を解析します。推定した基準音高と境界を確認してから採用します。指定した子音区間は原速を保ちます。再生側が参照を解放するまで録音と解析結果を保持します。

ES · Analice una sílaba aislada en un hilo auxiliar. Revise la afinación y los límites antes de usarlos. El prefijo protegido conserva su velocidad. Mantenga la grabación y el espectro mientras se usen.

中文 · 在工作线程分析单个带辅音的音节。采用前确认估计的音高和边界。受保护的开头保持原速。播放方释放引用前保留录音和频谱。

```cpp
// Worker, packet is a zero-origin mono OSTFPCM1 recording.
auto p = RecordedArticulation::analyze(packet.data(), packet.size(), protected48);
if (p.issue != RecordedArticulation::Issue::none) return false;
// After host approval, retain this spectrum and packet in the prepared bank.
VowelSpectrum spec(VowelSpectrum::PeriodRange::variable, p.sample, p.voiced48,
                   VowelSpectrum::Mode::tracking,
                   VowelSpectrum::Opening{p.stable48, 0, 4800, p.last48});
VocalEvent on{0, 1, VocalAction::on, 60, 1, p.sample};
on.spectrum = &spec;
```

`static RecordedArticulation analyze(const unsigned char* packet, std::size_t bytes, unsigned protected48=0)` borrows 3,600–192,000 frames. All offsets are zero-based 48 kHz frames relative to the original packet. No trimming. The optional lower bound protected48 takes precedence over the detector. Sample root plus rootOffset gives the proposed MIDI pitch. The detector can confuse harmonics and cannot identify a phoneme or singer.

| Marker | Meaning |
|---|---|
| attack48 | First significant prefix energy with up to 2 ms lead |
| voiced48 | Start of the selected periodic run, at or after protected48 |
| stable48 | Sustain entry after the 5 ms dry transition |
| last48 | End of periodic evidence, hold target before the release |

Issue values include packet for invalid format, origin or size, boundary for an impossible prefix, silent for low peak and periodicity for no usable run. On failure no packet is selected. The variable-range Opening overload checks periodicity up to last48 when nonzero and keeps the remaining spectral frames for release. Invalid markers or insufficient periodicity throw std::invalid_argument. Variable mode accepts intervals of at least 2,880 frames and four search radii. Fixed mode retains its 4,800-frame minimum and whole-region checks. Existing callers can continue to provide their own markers.

[Independent example / 実行例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) · recordedArticulation compares one-frame and 128-frame playback with scoop, vibrato and fall. An 80 ms protected pickup leads into a 150 ms calibration tone followed by 300 ms of silence. The new key starts at the previous sample value.

### [VowelSpectrum::Traversal](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp) · [VocalPlayer::spliceTimedPhone](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp)

EN · A pitched sonorant can move linearly through a recording and lead into an eased vowel on the same key. For a consonant that must ignore bend, play a finite packet for exactly the requested number of host frames.

日本語 · 同じ音符で、録音した有声子音の音色を一定の速度で変え、母音の入りと終わりでは変化を緩やかにします。音程に追従させない子音は、ベンドに関係なく指定したフレーム数で再生します。

ES · En una misma tecla, recorra linealmente una consonante sonora y suavice la entrada y salida de la vocal. Una consonante de duración fija ignora la rueda de tono.

中文 · 在同一按键内线性读取响音，平滑改变元音首尾的音色。指定时长的辅音按宿主帧数播放，不受弯音影响。

```cpp
// Worker. A pitched packet with no dry pickup, at least 20641 frames.
VowelSpectrum nucleus(VowelSpectrum::PeriodRange::variable, source,
    VowelSpectrum::Mode::tracking, VowelSpectrum::Traversal{2400,20640,12000,true});
// Audio thread. Use separate pinned events and render between these calls.
if (!player.spliceTimedPhone(noise, 100, hz*55/1000, true)) return false;
// ... render hz*55/1000 frames ...
next.spectrum = &nucleus;
if (!player.splicePhone(next, 100)) return false;
```

`VowelSpectrum(PeriodRange range, const VocalSample& sample, Mode mode, Traversal path)` takes absolute packet frames first48 < last48 < sample.frames, positive duration48, optional ease (default false) and stopAt in (0,1] (default 1). Source and duration units are 48 kHz frames. Position starts at first48. StopAt caps progress before the optional smoothstep. The last selected position is held until release. Invalid paths throw std::invalid_argument.

`bool VocalPlayer::spliceTimedPhone(const VocalEvent& phone,unsigned frames,unsigned duration,bool newAttack=false) noexcept` uses host frames for both the correction and the sound. Supply a positive note-on with a nonlooping packet at frame zero, no built-in breath, spectrum, loop transition or stress. The same owner is required for continuation. Duration must cover the splice and be at most 60 seconds. Invalid input leaves the player untouched. On completion the lane stays silent and retains its packet until the next articulation, release or reset. Always send the matching note-off. Rebuild consumers after header changes.

| [Example / 実行例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) | elapsed48 | source frame |
|---|---:|---:|
| linear 3120 → 19920 | 1200 / 2400 | 11520 |
| eased 2400 → 20640 | 3000 / 12000 | 5250 |
| eased 2400 → 20640 | 12000 / 12000 | 20640 |

### [RecordedArticulation::fitGate](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_articulation.hpp) · [VocalPlayer::retimePhone](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp)

EN · Reserve at least half of a short note for the vowel. Consume padding before shortening a consonant. The worker needs explicit permission for compression. Keep each returned packet pinned separately.

日本語 · 短い音符の少なくとも半分を母音に確保します。まず先頭の余白を除き、明示的に許可した場合だけ子音を短縮します。準備した録音は声ごとに保持します。

ES · Reserve al menos la mitad de la nota para la vocal. Quite primero el margen inicial. La compresión de la consonante requiere autorización explícita. Conserve cada paquete por separado.

中文 · 至少为元音保留一半音符时长。先移除前导空白，只有明确允许时才压缩辅音。分别保留各个数据包。

```cpp
BankNote::Pickup storage;
auto shortNote = p.fitGate(packet.data(), packet.size(), 3456, true, storage, true);
VowelSpectrum spec(VowelSpectrum::PeriodRange::variable, shortNote.sample,
    shortNote.voiced48, VowelSpectrum::Mode::tracking,
    VowelSpectrum::Opening{shortNote.stable48,3456,0,shortNote.last48});
```

`RecordedArticulation fitGate(const unsigned char* packet, std::size_t bytes, unsigned gate48, bool linked, BankNote::Pickup& destination, bool allowCompression=false) const` needs the original approved packet and at least 964 frames at 48 kHz. On linked gates up to 150 ms consume the entire approved pre-attack margin. The sample and markers borrow the new destination. Never reuse it while referenced. Invalid source, boundaries or denied compression throw std::invalid_argument before replacing the destination. Tuning and the suffix starting at voiced48 are preserved.

`bool VocalPlayer::retimePhone(unsigned channel,int key,unsigned remainingFrames,std::int32_t noteId=-1) noexcept` runs between blocks for a finite timed consonant or an active Traversal. Supply 1 frame to 60 seconds at the host rate after a tempo change. For example, `player.retimePhone(1,60,hz/40,18)` gives note 18 another 25 ms. Repeated changes start at the next source sample and preserve phase. Wrong owner, released, finished, unsupported or invalid calls return false. The host still schedules note-off and the other gesture lanes.

[Checks / 検証 / Pruebas / 测试](../../../../../sdk/singing-dsp/example/main.cpp) · 72 ms = 3,456 source frames. Up to 1,728 frames before the voiced entry, then at least 1,728 frames of vowel time. Four attacks separated by 8 ms gaps.

### [planMelisma and planEnglishMelisma](../../../../../sdk/singing-dsp/include/ostf/singing/melisma.hpp)

EN · Project a syllable onto successive notes without repeating the onset or coda. Keep display, reading and source symbols separate. These rows propose sounds for rendering and do not edit the score.

日本語 · 1音節を複数の音符に伸ばし、先頭と末尾の子音を一度だけ歌わせます。表示歌詞・発音歌詞・元の音素列は保持し、再生用の割り当てを別に返します。

ES · Reparta una sílaba entre notas consecutivas sin repetir el ataque ni la coda. Se conservan por separado el texto, la lectura y los símbolos originales. La propuesta no modifica la canción.

中文 · 将单个音节延续到多个音符，只在首尾分别发出声母和韵尾。保留显示歌词、读音和源音素序列，另行返回演唱建议。

```cpp
auto word = splitEnglishWord({"demo","1","a"}, "en", "time", {"T","AY1","M"});
auto plan = planEnglishMelisma(word, 0, {{"c",960},{"a",0},{"b",480}});
if (plan.issue != MelismaPlan::Issue::none) return false;
```

| Note ID | Tick | Render tokens | Original span [begin,end) |
|---|---:|---|---|
| a | 0 | T AA | [0,2) |
| b | 480 | AA | [1,2) |
| c | 960 | AY M | [1,3) |

- `MelismaPlan planMelisma(const FormantLyric& lyric, unsigned nucleus, std::vector<MelismaPlan::Note> notes, std::optional<std::string> opening=std::nullopt)` takes an explicit zero-based nucleus, one monophonic lane, stable note IDs and signed start ticks on one clock. Supply separate tokens for the consonant and glide. An optional approved symbol replaces the nucleus only before the final gate. No automatic alphabet conversion.
- `MelismaPlan planEnglishMelisma(const EnglishWord& word, unsigned syllable, std::vector<MelismaPlan::Note> notes, const std::optional<std::string>& reading=std::nullopt)` takes a zero-based dictionary syllable. Stress stays in plan.stress. AW and AY open on AA, EY on EH, OW and OY on AO. Use the generic call for a different approved mapping. One gate keeps all original tokens.
- Both worker functions sort by time. Row indices refer to plan.source.symbols for this syllable. Bind each note to its own host gate and selected bank. No partial rows on failure. Issues include sequence for invalid tokens or nucleus, note for missing or repeated IDs, ambiguous for equal starts and limit above 4096 notes or 2112 tokens. Bank coverage must still be checked separately.

[Example and checks / 実行例と検証 / Ejemplo y pruebas / 示例与验证](../../../../../sdk/singing-dsp/example/main.cpp)

### [planPhoneFrames and planEnglishPhoneFrames](../../../../../sdk/singing-dsp/include/ostf/singing/melisma.hpp)

EN · Convert the note endpoints through the host tempo map first. Supply the resulting gate in host frames. Complete written boundaries take precedence and are never repaired silently.

日本語 · ホストのテンポマップで音符の開始と終了を変換し、差をフレーム数で渡します。音素境界の明示指定を優先し、不正な場合は自動補正せずエラーを返します。

ES · Convierta los extremos de la nota con el mapa de tempo y pase su duración en muestras del anfitrión. Los límites escritos tienen prioridad. Se rechazan los datos incoherentes.

中文 · 先用宿主速度图换算音符起止位置，再传入帧数。优先采用完整的显式音素边界，拒绝不一致的数据。

```cpp
auto timing = planEnglishPhoneFrames(48000, 24000, plan, 0);
if (timing.issue != PhoneAllocation::Issue::none) return false;
// T AA → [0, 1536), [1536, 24000)
```

- `PhoneAllocation planPhoneFrames(unsigned rate, unsigned frames, const std::vector<PhoneAllocation::Part>& parts, const std::vector<unsigned>& written={})` accepts 44100, 48000 or 96000 Hz, 1–2112 parts with 1–255 morae each. The output edges start at 0 and end at frames. Supply one more boundary than parts when specifying timing. All intervals are half-open and nonempty.
- `PhoneAllocation planEnglishPhoneFrames(unsigned rate, unsigned frames, const MelismaPlan& plan, unsigned row, const std::vector<unsigned>& written={})` classifies one projected ARPAbet row. The host still selects each recording and schedules it. Issues include clock, sequence, timing and tooShort. No partial edges on failure.

| [Automatic timing / 自動配分 / Duración / 时长](../../../../../sdk/singing-dsp/example/main.cpp) | Quantity |
|---|---|
| stop / noisy / other consonant | 32 / 69 / 49 ms, together ≤ 55% when a nucleus exists |
| vowel / stressed / offglide | 1 / 1.35 / 0.5 per mora |
| closure / nasal | 0.48 / 0.72 per mora |
| support | 0.4 → 1 over 45 → 115 ms per mora |

### [VocalLine](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_line.hpp) · [VocalPolyphony](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp)

EN · Prepare an ordered score line with a host-selected bank. A missing phone reports its gate and token. A host-verified complete recording can cover the whole line if its binding and frame range match. No automatic singer substitution.

日本語 · ホストが指定した音源で、スコアの声部を再生します。音素が不足した場合は音符と音素の位置を返します。ホストが検証済みの保存音声は、識別情報とフレーム範囲が一致するときに限り、声部全体の再生に使えます。別の歌手には自動で切り替えません。

ES · Prepare una línea con el banco elegido por el anfitrión. Si falta un sonido se indican la nota y el símbolo. La grabación verificada por el anfitrión solo sustituye la línea completa cuando coinciden el vínculo y el intervalo.

中文 · 用宿主选定的音库准备单声部。缺少音素时返回音符和音素位置。仅在绑定信息与帧范围均匹配时才使用宿主已验证的整段录音，不自动更换歌手。

```cpp
// Worker. Use the three rows of planEnglishMelisma above and a pinned bank.
using Line = ostf::singing::VocalLine;
Line line;
std::vector<Line::Gate> gates;
for (unsigned i=0;i<3;++i)
    gates.push_back({&plan,i,i*24000,(i+1)*24000,60+int(i),.8f,
                     planEnglishPhoneFrames(48000,24000,plan,i)});
auto result = line.prepare(48000,gates,resolve,binding,&verified);
if (!result.playable()) return false;
// Audio callback after publication, once per host span.
return line.render(mono,frames);
```

[Complete runnable resolver and checks / 実行例と検証 / Ejemplo y pruebas / 示例与验证](../../../../../sdk/singing-dsp/example/main.cpp) · vocalLineChecks

| Gate at 48 kHz | Token order | Host frame range |
|---|---|---|
| 0 | T AA | [0, 24000) |
| 1 | AA | [24000, 48000) |
| 2 | AY M | [48000, 72000) |

- `Result prepare(unsigned hz, const std::vector<Gate>& gates, Resolver&& resolve, const std::string& binding={}, const Verified* fallback=nullptr, const std::vector<Breath>& breaths={})` accepts one ordered monophonic lane at 44100, 48000 or 96000 Hz. Use absolute host frames, distinct note IDs, positive velocity up to 1, MIDI keys 0–127, at most 4096 gates, 65536 tokens and 60 seconds. Adjacent gates splice. A rest emits a note-off and allows the natural release. A failed preparation preserves the preceding line.
- `bool resolve(unsigned gateIndex, const Gate& gate, unsigned phoneIndex, Sound& out)` runs on the worker. Look up the exact token in gate.plan->rows[gate.row].symbols. Supply a validated loop for sustain, a Traversal spectrum for traversal, or finite unpitched PCM for timed. False means unavailable. Sound.splice is in host frames, zero selects up to 3 ms. Keep PCM, spectra and curves immutable and alive across playback and seeks. Plans and gates are needed only during preparation.
- Supply a note-relative curve only with the first sound. A timed consonant advances the curve without shifting the recording. The vowel inherits the elapsed clock. Gate.accent starts with the note. Set scaleGestures only for gestures controlled by live depth. Authored pitch and gain stay unscaled by default.
- `Result::playable()` is true for ready or saved. Missing and saved report the first unavailable gate and phone, zero-based. Clock, score, timing and sound errors do not select fallback. Binding and range errors reject a stale substitute. The host must authenticate the OSTFP member, its content digest and dependencies before passing Verified. Use the same nonempty revision binding for the requested and verified performance. The SDK compares the supplied identities and checks OSTFPCM1 origin and exclusive end against the entire span of gates and breath markers, rounding ties to even. It does not authenticate package contents here. Saved playback applies no second pitch or amplitude envelope.
- `bool render(float* out,unsigned frames)` writes mono floats starting at `std::uint64_t frame() const`. `bool control(const VocalEvent& event)` accepts channel 1 bend, expression or gestureDepth between blocks on the synthesis path. `bool seek(std::uint64_t target)` runs on a worker by bounded replay and discards unsaved live control moves. Start at the first gate after prepare. Do not prepare or seek concurrently with playback.
- Live MIDI hosts can call `VocalPolyphony::splicePhone(VocalEvent e,unsigned frames,bool newAttack=false)`, `spliceTimedPhone(VocalEvent e,unsigned frames,unsigned duration,bool newAttack=false)` and `retimePhone(unsigned channel,int key,unsigned frames,std::int32_t id=-1)`. All return bool. Use newAttack for a fresh lane. A continuation needs the same channel, key and instance. A full active pool rejects an extra attack. Timed packets accept note-wide curves and accents only on attack. The existing dispatch contract is unchanged. Rebuild C++ consumers after header updates.

#### Explicit breath markers / 明示ブレス / Respiraciones / 呼吸标记

EN · Schedule one stream per line. A new marker takes over. Zero strength stops it. A packet with baked breath stops the running breath. Saved playback never mixes in another stream.

日本語 · 声部ごとに吸気・呼気を指定します。次の指定で切り替え、強さ0で停止します。ブレス込みの録音では生成中の息を止め、保存音声には重ねません。

ES · La nueva marca sustituye la respiración activa. La intensidad cero la detiene. No se añade una segunda respiración al audio guardado.

中文 · 每个声部同时只有一条呼吸流。新标记接替上一条，强度为零时停止。保存音频不会再次叠加呼吸声。

```cpp
std::vector<VocalLine::Breath> breaths{
    {0, 9600, .7, true, 91},      // inhale
    {24000, 33600, .5, false, 12} // exhale
};
auto result = line.prepare(48000, gates, resolve, binding, &verified, breaths);
```

Use strictly increasing absolute host-frame starts and exclusive ends. Each marker needs at least two frames, strength in [0,1], a direction and a deterministic texture key. Up to 4096 markers. Issue::breath reports the offending marker in gate. The earliest marker can precede the first note. Channel expression also controls breath gain. [Example and checks](../../../../../sdk/singing-dsp/example/main.cpp).

### [ArpabetBank and planArpabetMora](../../../../../sdk/singing-dsp/include/ostf/singing/arpabet_bank.hpp)

EN · Select one versioned singer and reuse its isolated recordings for English words and approved Japanese readings. Preview the target tokens before accepting the approximation. A missing recording stays missing.

日本語 · 外部ホストが指定した1人の歌手の録音で英単語と日本語の読みを歌います。日本語から英語音素への近似は候補を確認して採用します。不足した録音を別の歌手から自動補充しません。

ES · El anfitrión elige una voz y versión para palabras inglesas y lecturas japonesas. Revise los símbolos antes de aceptar la aproximación. Las grabaciones ausentes no se sustituyen por otra voz.

中文 · 宿主选择同一歌手及版本演唱英语单词和日语读音。先核对日语到英语音素的近似方案。缺少的录音不会自动换用其他歌手。

```cpp
ArpabetBank bank("voice-id","revision");
// Worker. Add K and Y without tuning. Supply measured MIDI pitch for AA.
if (bank.add("K", kBytes, kSize) != ArpabetBank::Issue::added) return false;
if (bank.add("Y", yBytes, ySize) != ArpabetBank::Issue::added) return false;
if (bank.add("AA", bytes, size, measuredMidi) != ArpabetBank::Issue::added) return false;
auto proposal = planArpabetMora({"客","きゃ","ja"}, {"a",0}, 48000,9600);
if (proposal.issue != ArpabetMora::Issue::approval) return false;
// After inspecting proposal.tokens and accepting this exact projection
auto unit = planArpabetMora(proposal.source, {"a",0}, 48000,9600,true);
if (unit.issue != ArpabetMora::Issue::ready) return false;
VocalLine line;
auto result = line.prepare(48000,{{&unit.plan,0,0,9600,60,1,unit.timing}},bank);
```

| [Example / 実行例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) | ARPAbet | Frames at 48 kHz |
|---|---|---|
| きゃ | K Y AA | [0,2016), [2016,3552), [3552,9600) |
| くぁ | K W AA | [0,2016), [2016,3552), [3552,9600) |
| ん | NG | [0,9600) |

- `ArpabetMora planArpabetMora(const FormantLyric& input, MelismaPlan::Note note, unsigned rate, unsigned frames, bool approve=false, const std::vector<unsigned>& written={})` accepts one ja or ja-JP kana unit or explicit IPA, one host frame through 60 seconds. Source, IPA and target tokens remain separate. Approval is required for a playable plan. Language, alphabet, reading, onset, nucleus, timing or note errors never produce a partial gate. Unsupported spellings such as くゎ return reading. Separate a glide as j or w, or use ʲ or ʷ. The mappable nucleus set is a, i, ɯ, e, o and isolated ɴ. Complete written edges override the inferred millisecond schedule. A collapsed glide is rejected.
- `ArpabetBank(std::string id,std::string version)` rejects empty or NUL-containing identities with std::invalid_argument. Host authenticates all assets against id() and version(). `Issue add(const std::string& symbol,const unsigned char* packet,std::size_t bytes,std::optional<double> root=std::nullopt)` copies zero-origin mono OSTFPCM1 up to 4 seconds. Use bare uppercase tokens. Vowels and L M N NG require measured fractional MIDI 36–96 and a periodic recording. Omit root for finite consonants. Other results are duplicate, symbol, packet, tuning or spectrum. Keep the prepared bank alive and immutable when publishing.
- `bool resolve(std::string_view symbol,VocalLine::Sound& out) const` returns false without changing out on a miss. Passing the bank as the VocalLine resolver restricts lookup to English ARPAbet rows and applies lexical stress to the vowel. No implicit dictionary lookup. A failed preparation leaves the prior line active. Use the existing verified fallback path when appropriate.
- `VocalLine::Sound::join` selects a default splice up to 6 ms for vowels, 5 ms for sonorants and 3 ms for consonants, limited to 35% of the new phone with a one-frame minimum. Explicit splice wins. The standard policy remains unchanged. Sound.stress defaults to unspecified and uses a minimum 30 ms stress envelope. Rebuild consumers after header changes.

### [RecordedMora](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_mora.hpp) · [VocalLine](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_line.hpp)

EN · Look up a complete recorded syllable in the selected bank. When authorized, a missing onset can come from a formant model while the same bank supplies the vowel. Missing vowels and malformed recordings do not switch singers.

日本語 · 選択中の歌手から子音付きの録音を検索します。録音が不足し、ホストが子音モデルを指定した場合に限り、子音を作って同じ歌手の母音録音につなぎます。母音の不足や録音の破損で歌手を切り替えることはありません。

ES · Busque la sílaba completa en el banco elegido. Si falta y el anfitrión autoriza el modelo, genere solo el ataque y conserve la vocal grabada del mismo banco. No cambie de voz por falta de vocales o datos dañados.

中文 · 优先查找所选歌手的完整音节录音。缺少时，仅在宿主指定模型后合成辅音，并保留同一歌手的元音录音。缺少元音或录音损坏时不自动切换歌手。

```cpp
RecordedMora unit;
RecordedMora::Options opt;
opt.approveMapping = true; // after review of the projected tokens
opt.onsetModel = selectedModel;
auto r = unit.prepare({"kite",{},"en","arpabet",{"K","AY"}},
                      {"a",0},48000,14400,57,lookup,opt);
if (r.issue != RecordedMora::Issue::ready) return false;
VocalLine line;
auto prepared = line.prepare(48000,{unit.gate(0,1)},unit);
```

| [Example / 実行例 / Ejemplo / 示例](../../../../../sdk/singing-dsp/example/main.cpp) | Source | 48 kHz frames |
|---|---|---|
| K AY · recorded | ka + i | [0,9600), [9600,14400) |
| K AY · missing ka | generated k + recorded a + recorded i | [0,3200), [3200,9600), [9600,14400) |

- `RecordedMora::Result prepare(const FormantLyric& input, MelismaPlan::Note note, unsigned hz, unsigned frames, int key, Lookup&& lookup, const Options& options)` prepares one Japanese kana or IPA unit, or one English V/CV projected with planJapaneseCV. Preserve the source via source(). Use the existing supported host rates. Frames denotes the entire gate in host samples. Each recorded part requires at least 964 source frames of gate time. The five-vowel bank uses ɯ for the Japanese offglide of AW and OW. A coda or another consonant needs its own preparation.
- `CVRecording lookup(const std::string& onset,const std::string& vowel)` must restrict the search to the chosen singer and version. Return {packet,bytes,markers} using the approved RecordedArticulation for those exact bytes. Return {} only on absence. The host verifies identity. Original bytes need only survive preparation. The ready unit owns its copies. Retain it without re-preparing until all dependent lines have finished.
- Options defaults deny English mapping, compression and synthetic substitution. Inspect onset, first and second on approval. Set linked for a connected gate. Set onsetModel only to authorize its supported consonants. For a generated onset the dry head uses the supplied seed and the recorded vowel starts at its voiced marker. The result reports generatedOnset and compressed separately. Issues include reading, symbol, timing, missing, recording, onset and spectrum. failedPart is zero-based on a part-specific failure. Rejection retains the previous preparation.
- `VocalLine::Gate gate(std::uint64_t first,float velocity) const` returns a rate-bound gate. An unprepared unit or overflowing end throws std::invalid_argument. VocalLine rejects another rate. Pass the prepared unit as the resolver for its own gate. For several gates dispatch to the corresponding prepared unit by index. Rebuild callers for the added optional Gate.rate field.

### [RecordedEnglishSyllable](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_english.hpp) · [recordedArticulation](../../../../../sdk/singing-dsp/example/main.cpp)

- EN · Prepare a single ARPAbet row on a selected Japanese bank. Keep the source plan for editing. The expanded gate is an approximate performance. Its IPA labels identify the selected sounds. The final stops and fricatives have no vowel loop.
- JA · 日本語音源で英語の音節を一つのノートとして再生します。編集用の原文と音素列を保持し、再生用の近似音だけを展開します。語末の破裂音と摩擦音には母音を付けません。
- ES · Prepare una fila ARPAbet con el banco japonés elegido. Conserve el original para editarlo. La interpretación aproximada separa las oclusivas y fricativas finales sin añadir vocales.
- ZH · 用选定的日语音库播放一个 ARPAbet 音节。保留原始读音用于编辑，仅展开近似的播放序列。词尾塞音和擦音不附加元音。

|48 kHz · lights|L|AY1|T|S|
|---|---|---|---|---|
|Host frames / 指定位置 / fotogramas / 帧|0–2000|2000–10000|10000–11500|11500–14400|
|Playback / 再生 / reproducción / 播放|l|a → i|t|s|

```cpp
// cv and burst are the selected bank callbacks in recordedArticulation().
RecordedEnglishSyllable unit;
RecordedMora::Options policy{true,true,false,engine.get(),42};
auto result=unit.prepare(lights,0,48000,14400,57,cv,burst,policy,{0,2000,10000,11500,14400});
if (result.issue==RecordedEnglishSyllable::Issue::ready) {
    VocalLine line;
    auto prepared=line.prepare(48000,{unit.gate(0,.8f)},unit);
    // Render only when prepared.playable() is true.
    (void)prepared;
}
```

- `Result prepare(const MelismaPlan& plan,unsigned row,unsigned hz,unsigned frames,int key,Lookup&& cv,Release&& burst,const RecordedMora::Options& policy,const std::vector<unsigned>& written={})`. Worker only. Keys 36–96. 44100/48000/96000 Hz, up to 60 s. Use planEnglishPhoneFrames defaults or strictly increasing row-local frame edges including both endpoints. AY expands inside its assigned interval. The first vowel carries stress.
- Use RecordedMora lookup for vowels and ɴ. Supply `std::optional<VocalStop::Burst> burst(unsigned rowLocalIndex,const char* targetIPA)` for isolated releases and optional m/n attacks. Validate singer, symbol, packet lifetime and pre-vowel boundary externally. Keep backing audio alive through playback. Stops/noise use 480–14400 frames at 48 kHz and VocalStop window limits. An already tuned nasal head uses its original samples. A different root or fractional tuning requires 1440–4800 stable input frames, at least 480 output frames, sufficient source extent and a measured shift within five semitones. The worker resamples only inside the verified window or returns recording. The head must cover the smaller of 26 ms and 35% of the token. NG uses only the closed body. Missing heads allow body-only playback. Missing bodies with supplied heads are rejected.
- Explicit approveMapping required. Only onsetModel authorizes generated consonants, using a as tract context for bursts. Missing vowels always fail. Check routes (vowel, release, nasalAttack, nasalBody, generated) against source tokens. On failure check issue (approval, sequence, timing, missing, recording, model), zero-based phone on token errors and detail for mora failures. Rejection retains previous state.
- `VocalLine::Gate gate(std::uint64_t first,float velocity) const` and `bool operator()(unsigned,const VocalLine::Gate&,unsigned,VocalLine::Sound&) const noexcept` follow RecordedMora lifetime and error rules. Keep each unit unchanged until all dependent players stop. This additive C++17 header does not change saved documents or the C ABI.
- JA · 変換は明示許可制です。子音の録音範囲はホストが確認します。m/n の先頭は音高が異なる場合に安定区間だけを実測で約5半音以内まで補正し、最大26 ms・区間の35%以内とし、その後は「ん」を保ちます。失敗時は音素番号と原因を返し、直前の準備結果を残します。
- ES · La conversión requiere permiso. El anfitrión confirma los cortes. El ataque de m/n admite ajuste de hasta cinco semitonos con tono estable y ocupa como máximo 26 ms y el 35 % del intervalo. Un error conserva la preparación anterior.
- ZH · 转换须明确授权。宿主确认录音边界。m/n 起音音高稳定时可校正最多五个半音，最长26毫秒且不超过区间的35%。失败时保留上一次准备结果。

### [LiveFormantVoice](../../../../../sdk/singing-dsp/include/ostf/singing/live_formant_voice.hpp) · [liveResonanceChecks](../../../../../sdk/singing-dsp/example/main.cpp)

- EN · Play a MIDI note with a host-selected vowel and no recording. Change the articulation without a second oscillator. The host owns MIDI routing, note identity, pedal and singer selection.
- JA · 録音素材を使わずに、ホストが指定した母音でMIDI音符を発声します。音素を切り替えても声帯波の位相と表情の時間を保ちます。MIDIの振り分け、音符の識別、ペダルと歌手の選択はホストが担当します。
- ES · Cante una nota MIDI sin grabaciones. Al cambiar de fonema se conservan la fase y el tiempo de expresión. El anfitrión gestiona MIDI, notas, pedal y cantante.
- ZH · 无需录音即可用宿主指定的元音演唱 MIDI 音符。切换音素时保留相位与表情时钟。宿主管理 MIDI 路由、音符、踏板及歌手选择。

```cpp
using Voice = ostf::singing::LiveFormantVoice;
Voice voice;
float pcm[7680];
bool ok = voice.reset(48000) &&
          voice.start(57,.75,{{760,1200,2600},"k",160}) &&
          voice.setDelivery({{.8},{.7,55,310},{.6,180,320,true},{1,0,90},0}) &&
          voice.render(pcm,7680);
// Consume the first block before reusing pcm.
if (ok) ok = voice.articulate({{290,2250,3100},"",160}) && voice.render(pcm,7680);
if (ok) {
    const auto tail=voice.release();
    if (tail) ok=voice.render(pcm,tail);
}
```

|48 kHz|0–7679|7680–15359|15360–16692|
|---|---|---|---|
|Phone / 音素 / fonema / 音素|k → a|i|release / 減衰 / salida / 释放|
|Note clock / 音符内の時刻 / reloj / 音符时钟|0–160 ms|160–320 ms|1333 frames|

- `bool reset(unsigned sampleRate,std::uint32_t seed=1397)` accepts 44100, 48000 or 96000 Hz and clears all history. Use one instance per monophonic lane. Copy it at a frame boundary to checkpoint oscillator, noise, envelope and filter state. Restore at the same rate and replay intervening controls for a sample-identical seek.
- `bool start(int key,double velocity,const Phone& p,bool connected=false)` accepts MIDI 0–127 and linear (0,1]. Pass the selected singer's three integer formants in Hz (180–1100, 550–3300, 1600–4500, adjacent gaps ≥100). These are final frequencies. No implied singer, scale or slope. Use an empty onset for a vowel, ɴ for held nasal or the exact IPA tokens in liveResonanceChecks. An explicit closure takes an empty onset and no glide. Glide values are none, palatal and labial. A connected attack retains established filter state and ramps velocity, then starts a fresh delivery clock.
- `bool articulate(const Phone& p)` changes phone on a held note with a single-source splice. `bool retime(unsigned totalMs)` updates the current phone's total duration, including elapsed time. Phone ms is 0 for unknown or 1–16383 for a timed contour. The host sends release separately.
- `bool setDelivery(const Delivery& d)` replaces note-level scoop, vibrato, fall and accent windows, followed by elapsedMs (0–2097151, expression offset only). Each window uses intensity 0–1 and a whole gesture (both endpoints zero) or increasing millisecond bounds through 2097151. throughEnd keeps the finishing edge open for scoop, fall and accent. Vibrato tapers both edges. Without a window, fall follows the current phone duration. Update explicit windows separately after tempo changes.
- `bool render(float* out,unsigned count,double semitones=0,double level=1,double depth=1)` overwrites nonempty mono blocks. Supply ±48 semitones including wheel and authored curve, linear gain 0–2 and gesture depth 0–1. Split at host events or render single samples for continuous automation. Avoid applying the same gesture twice. `unsigned release()` returns remaining frames, about 1/36 s. Continue rendering until `bool active() const` is false. Calls are noexcept, use fixed state and reject invalid arguments before mutation. No hard deadline guarantee.
- JA · 連続音は connected、同一音符内の変更は articulate を使います。再生位置の復元には状態のコピーと途中の操作の再現が必要です。elapsedMs だけでは波形を復元できません。
- ES · Use connected entre notas y articulate dentro de una nota. Para recuperar la onda restaure el estado y reproduzca los eventos intermedios.
- ZH · 连续音符使用 connected，同音符内的变化使用 articulate。定位时需恢复状态并重放中间事件，仅设置 elapsedMs 无法恢复波形。

### [LiveFormantVoice](../../../../../sdk/singing-dsp/include/ostf/singing/live_formant_voice.hpp) · [VocalLine::Sound](../../../../../sdk/singing-dsp/include/ostf/singing/vocal_line.hpp) · [recordedArticulation](../../../../../sdk/singing-dsp/example/main.cpp)

- EN · Switch a single note between live formants and the chosen singer's prepared sound. Keep its delivery clock and owner. Rebuild consumers because the C++ object now stores playback state and borrowed pointers.
- JA · 一つの音符で、合成声と選択した歌手の録音を切り替えます。音符の識別と表情の時間を維持します。C++オブジェクトに再生状態と参照が加わるため再ビルドが必要です。
- ES · Alterne voz sintética y grabación sin reiniciar el reloj expresivo de la nota. Recompile por el cambio de estado y referencias del objeto C++.
- ZH · 在同一音符中切换合成声与选定歌手的录音，保留音符标识和表情时钟。C++ 对象新增状态和引用，需重新编译。

|48 kHz · frame / 位置 / posición / 位置|0|2400|7200|9600|
|---|---|---|---|---|
|Source / 声源 / fuente / 声源|a|recorded / 録音 / grabación / 录音|i|release / 減衰 / salida / 释放|

```cpp
// A worker has resolved sound from the chosen bank. Pin it through playback.
bool sing(ostf::singing::LiveFormantVoice& v,
          const ostf::singing::VocalLine::Sound& sound, float* pcm) {
    if (!v.reset(48000) || !v.start(65,.75,{{760,1200,2600},"",50})) return false;
    const auto owner=v.attack();
    if (!v.render(pcm,2400) || !v.articulateRecorded(sound,4800) ||
        !v.render(pcm+2400,4800) || !v.articulate({{290,2250,3100},"",50}) ||
        !v.render(pcm+7200,2400)) return false;
    const auto tail=v.release(owner);
    return tail && v.render(pcm+9600,tail); // allocate 11712 mono frames
}
```

- `bool startRecorded(int key,double velocity,const VocalLine::Sound& sound,unsigned frames,bool connected=false)` and `bool articulateRecorded(const VocalLine::Sound& sound,unsigned frames)` take host frames within 1–16383 ms after rounding (sub-ms phones use 1 ms). Use a dry 48 kHz VocalSample. Keep its bytes, matching spectrum and optional pitch curve immutable until all dependent voices and checkpoints are discarded. Supply the first-phone curve only to startRecorded. It follows the note into subsequent live or recorded phones. Use setDelivery after starting a new note.
- `std::uint64_t attack() const` returns zero when inactive. Capture it on note-on. `unsigned release(std::uint64_t owner)` returns zero on a stale or zero token. Tokens belong to one lane and survive phone changes. Reset clears playback and preserves the sequence counter. Restoring a checkpoint also restores its sequence, so invalidate pending host events on seek.
- `bool retimeRecorded(unsigned remainingFrames)` changes the remaining timed or spectral traversal and updates the duration contour. Normal loops keep their pitch clock and adjust only the contour. Use retime(totalMs) on synthetic phones. Invalid packets, mismatched spectra, malformed curves, expired finite windows and changes during release are rejected. Finite sounds wait silently at the end until the next event. Schedule release explicitly.
- With connected=true following a periodic recording, a vowel or sonorant can glide for up to 22 ms or one quarter of the new duration. The maximum gap is 12 ms for notes up to 150 ms and 3 ms otherwise. A new explicit recording curve or immediate scoop takes priority. Recorded voiced tails use 28–44 ms according to held duration. Other releases use 1/36 s.
- JA · 録音と解析データは再生と復元用コピーの終了まで保持します。録音の残り長さはフレーム数で指定します。古い発声番号の停止指示は無視します。シーク時はホストの待機イベントを破棄してください。
- ES · Conserve audio y análisis mientras existan copias. Indique la duración restante en fotogramas. Descarte eventos pendientes al saltar.
- ZH · 回放和状态副本使用期间保留音频与分析数据。剩余时长以帧指定。定位时丢弃待处理的旧事件。

### [LiveVocalMixer](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_mixer.hpp) · [mixedMidiChecks / mixedBankChecks](../../../../../sdk/singing-dsp/example/main.cpp)

- EN · Play 16 simultaneous live or recorded voices across MIDI channels. A three-phone note can change sounds and tempo without retriggering. Select the singer before dispatch.
- JA · MIDIチャンネルをまたいで録音と合成声を最大16声まで混在できます。「きゃ」を子音、滑音、母音の順に再生し、途中でテンポを変えても同じ発声を保ちます。歌手は入力側で選択します。
- ES · Combine hasta 16 voces grabadas o sintéticas en varios canales MIDI. Una nota de tres fonemas conserva su identidad al cambiar el tempo. El anfitrión elige el cantante.
- ZH · 多个 MIDI 通道共享最多16个人声，可混合录音与合成声。一个音符内的三个音素在变速时保持同一发声标识。宿主选择歌手。

|48 kHz · K Y AA|K|Y|AA|
|---|---|---|---|
|Frames / フレーム / muestras / 帧|0–2015|2016–3551|3552–9599|
|After followTempo at 480 / 480で変更 / cambio en 480 / 在480处变速|0–4031|4032–7103|7104–19199|

```cpp
using Mixer = ostf::singing::LiveVocalMixer;
Mixer mix;
Mixer::Source a{{{760,1200,2600},"",150}};
Mixer::Source i{{{290,2250,3100},"n",180}};
Mixer::Event pair[]={{0x90,60,105,&a},{0x91,64,93,&i}};
float block[128];
bool ok=mix.reset(48000) && mix.dispatchFrame(pair,2).issue==Mixer::Issue::ok &&
        mix.render(block,128);
auto owner=mix.attack(1,60);
Mixer::Event off{0x80,60,0,nullptr,nullptr,owner};
if (ok) ok=mix.dispatchFrame(&off,1).issue==Mixer::Issue::ok;
```

- `bool reset(unsigned hz,Overflow policy=Overflow::reject,VocalWheel bend={2,true})` accepts 44100, 48000 or 96000 Hz. Bend range is 0–24 semitones. The symmetric default divides wheel displacement by 8192. Reset clears voices, controls and air but retains the attack counter.
- `Result dispatchFrame(const Event* events,unsigned count)` takes 1–256 simultaneous MIDI messages, each with status, two data bytes and optional source, delivery, note-off owner and sequence. Supply exactly one Source or Sequence on positive note-on. Use Source.phone for live formants or Source.recording and Source.frames for dry recorded sounds. All other messages omit those fields. Split rendering at event frames. The batch commits together. On failure inspect issue (clock, batch, midi, source, delivery, full or exhausted) and zero-based index for message errors. Unmatched releases are harmless.
- Preserve same-key order. After the first attack, release other keys on starting channels before attacks unless channel stops require host order. Reuse the same key, then a sounding release on that channel, then a free lane. Opt into Overflow::replaceFirst to replace slot zero on overflow. Result.replacements counts those takeovers and displaced names the last displaced owner.
- `std::uint64_t attack(unsigned channel,unsigned key) const` returns a held owner or zero (channels 1–16). Pass it to `bool articulate(std::uint64_t owner,const Source& input)`, `bool setDelivery(std::uint64_t owner,const Voice::Delivery& d)`, `bool retime(std::uint64_t owner,unsigned totalMs)` for live phones or `bool retimeRecorded(std::uint64_t owner,unsigned remaining)` for single recordings in frames. A successful manual change cancels queued sounds. Invalidate pending events on checkpoint restore.
- Worker `bool Sequence::prepare(unsigned hz,const VocalLine::Gate& gate,Resolver&& resolve,unsigned index=0)` binds one to three dry recorded sounds, rate, key and increasing frame edges. Use the same resolver as VocalLine. The host sends velocity, note-on, delivery and note-off separately. Pin the immutable sequence and borrowed samples, spectra and curves for playback and checkpoint copies. `bool followTempo(std::uint64_t owner,unsigned remaining,double ratio)` reserves scaled future sounds from the remaining host frames, then retimes the current sound. Too little time or expired traversal fails without changes. The final phone remains selected until release.
- `bool setDepth(float target)` ramps gesture depth 0–1 over 15 ms. CC11 changes over 4 ms on sounding channels. `bool breath(unsigned channel,double strength,bool inhale,std::uint64_t frames,std::uint64_t seed,std::uint64_t elapsed=0)` uses VocalBreath independently on each channel. Zero strength stops the breath. CC120 and CC123 with value zero stop air and release notes on that channel. `bool render(float* out,unsigned frames)` overwrites a nonempty mono buffer with a soft knee above 0.9. No implicit breath. The frame transaction copies the fixed pool on the stack. No host deadline guarantee.
- JA · 同時刻のイベントはまとめて渡し、失敗時は全件を適用しません。既定では満声時に新しい発声を拒否し、replaceFirst 指定時だけ先頭の声を置き換えます。再生・状態復元中は音素列、録音、解析結果、ピッチカーブを変更せず保持します。
- ES · Envíe juntos los eventos simultáneos. Si hay un error se descarta el grupo. Solo replaceFirst permite sustituir la primera voz al llenar el grupo. Mantenga secuencias y datos inmutables durante la reproducción y restauración.
- ZH · 同一时刻的事件一起提交，失败时整组不生效。声部占满后仅在选择 replaceFirst 时替换第一声部。播放及恢复状态时须保留不可变的序列、音频与分析数据。

### [RecordedMora](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_mora.hpp) · [VowelSpectrum::Entry](../../../../../sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp) · [recordedArticulation](../../../../../sdk/singing-dsp/example/main.cpp)

- EN · Keep a singer's recorded vowel when a consonant–vowel recording is missing. The host explicitly chooses an approximate opening. The original pronunciation is retained. No second pitched source is mixed into the vowel.
- JA · 子音付き録音がない場合も、選択中の歌手が持つ母音の録音を使えます。近似した立ち上がりを使うにはホストの明示指定が必要です。元の発音情報は残り、母音の音高を持つ声源は一つです。
- ES · Si falta una grabación con consonante, el anfitrión puede autorizar un ataque aproximado sobre la vocal del cantante elegido. Se conserva la pronunciación original y se usa una sola fuente tonal.
- ZH · 缺少辅音与元音的组合录音时，宿主可明确允许使用近似起音，保留选定歌手的元音录音和原始发音。元音只有一个有音高的声源。

```cpp
// Lookup returns CVRecording{} only for a missing asset in this singer's bank.
template<class Lookup>
auto prepareKa(ostf::singing::RecordedMora& ka,Lookup&& lookup) {
    ostf::singing::RecordedMora::Options options;
    options.shapeMissingOnset=true;
    options.seed=1397;
    return ka.prepare({"歌","か","ja"},{"n1",0},48000,9600,65,lookup,options);
}
```

- `RecordedMora::Options::shapeMissingOnset` defaults to false. If a CV is absent, choose either this option or onsetModel. Both together return Issue::onset on that path. Unknown onsets also return onset. An absent vowel returns missing and invalid bytes return recording. Rejecting a preparation preserves the previous one. Inspect Result.issue before Result.entry. An exact clip takes precedence.
- `RecordedMora::Result::entry` describes the first recorded unit. Splice keeps the pre-voiced attack and then decays its last-sample offset quadratically over 3 ms. The new vowel starts at the approved boundary. A separate model prefix is still indicated by generatedOnset. Soft, stop and fricative mean an approximate opening on a trimmed vowel, with no added phone slot. Soft opens over 25 ms. Stop opens over 32 ms with noise starting at 9 ms. Fricative opens over 55 ms. The seed controls the noise sequence per voice.
- `VowelSpectrum::Opening` appends entry and seed. Existing direct callers default to Entry::crossfade (5 ms). RecordedMora now selects Entry::splice for complete clips. Soft, stop and fricative require a zero vowel marker. Invalid combinations throw std::invalid_argument. Rebuild C++ consumers and refresh cached audio. No file schema or C ABI change.
- JA · 準備結果の issue を確認してから entry を参照します。子音付き録音があればそちらを優先します。近似処理は soft が25 ms、stop が32 ms、fricative が55 msです。C++利用側は再ビルドし、音声キャッシュを更新してください。
- ES · Compruebe issue antes de entry. El clip completo tiene prioridad. Recompile el cliente C++ y renueve la caché de audio.
- ZH · 先检查 issue 再读取 entry。优先使用完整录音。请重新编译 C++ 使用方并刷新音频缓存。

|Host rate / 出力周波数 / frecuencia / 采样率|Peak step at entry / 境界の最大段差 / salto máximo / 边界最大差|5 ms RMS of differences / 5 msの差分実効値 / RMS de diferencias / 5毫秒差分均方根|
|---|---|---|
|44.1 kHz|0.111459 → 0.00001031|0.01809 → 0.01902|
|48 kHz|0.104133 → 0.00000948|0.01705 → 0.01752|
|96 kHz|0.052066 → 0.00000471|0.00855 → 0.00886|

Windows x64 C++17 · 112 nonzero attack offsets from 120 local clips, MIDI 65, gain 0.75, 200 ms per gate. The boundary step fell and the wider RMS rose. These waveform measurements do not establish perceived quality. / 120録音のうち先行区間がある112件。境界の段差は低下し、周辺5 msの差分実効値は増加しました。聴感は未確認です。 / Bajó el salto inicial y subió la diferencia RMS en 5 ms. Sin escucha. / 边界跳变减小，5毫秒差分均方根上升，未做听感验证。

- EN · LiveFormantVoice compares one cycle at the outgoing and incoming spectral positions for connected, prefix-free vowel and sonorant targets. Only the incoming oscillator phase changes. A weak match keeps the default phase. In the 220 Hz calibration test the 48 kHz relative RMS error against uninterrupted playback fell from 1.979 to 0.0213 over 10–20 ms after the change.
- JA · LiveFormantVoice は録音母音から先行区間のない母音・共鳴音への接続時、切替位置の波形を1周期比較します。十分に似ている場合だけ次の声の位相を合わせ、音素の時刻を保ちます。220 Hzの試験信号では、48 kHzで切替後10～20 msの連続発声に対する相対実効誤差が1.979から0.0213に下がりました。
- ES · LiveFormantVoice compara un ciclo en el punto de unión y ajusta la fase de la vocal o sonante entrante solo si hay suficiente correlación. Conserva los tiempos.
- ZH · LiveFormantVoice 在衔接处比较一个周期。仅当相关性足够时调整下一个元音或响音的相位，保留音素时间。

### [RecordedCVBank](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_cv_bank.hpp) · [LiveVocalMixer](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_mixer.hpp) · [selectedBankChecks](../../../../../sdk/singing-dsp/example/main.cpp)

- EN · Load one singer revision from host-decoded recordings. Build a note on a worker and switch only its MIDI channel after success. Keep file decoding, metadata, authentication and UI in the host.
- JA · ホストがデコードした録音を歌手・版ごとに登録します。別スレッドで新しい声の準備に成功してから、指定チャンネルだけ歌手を切り替えます。ファイル形式の解釈、音源の識別と検証、UIはホスト側の処理です。
- ES · Registre las grabaciones decodificadas por cantante y versión. Prepare la nota fuera del hilo de audio y cambie solo el canal elegido tras una preparación válida.
- ZH · 按歌手和版本注册宿主解码的录音。先在音频线程以外准备音符，成功后再切换指定通道。

```cpp
using namespace ostf::singing;
struct Take {
    RecordedCVBank bank{"singer-a","r1"};
    RecordedMora note;
    LiveVocalMixer::Sequence sequence;

    bool prepare(const float* pcm,unsigned frames) { // worker, fresh Take
        auto r=bank.add({"か",{},"ja"},pcm,frames,44100,{20,30,-350});
        if (r.issue!=RecordedCVBank::Issue::added) return false;
        auto n=note.prepare({"歌","か","ja"},{"n1",0},48000,9600,60,bank,{});
        return n.issue==RecordedMora::Issue::ready &&
               sequence.prepare(48000,note.gate(0,1),note);
    }
    bool play(LiveVocalMixer& mixer) const { // after mixer.reset(48000)
        const auto selection=mixer.selectSinger(1);
        LiveVocalMixer::Event e{0x90,60,96,nullptr,nullptr,0,&sequence,selection};
        return selection && mixer.dispatchFrame(&e,1).issue==LiveVocalMixer::Issue::ok;
    }
};
```

|44.1 kHz|Offset / 開始 / inicio / 起点|Length / 長さ / duración / 长度|Protected interval / 子音保護 / protección / 保护区|
|---|---|---|---|
|20, 30, −350 ms|882|15435|1323 source frames before leading trim|

- `RecordedCVBank(std::string id,std::string version)` requires nonempty names without NUL or throws std::invalid_argument. id(), version() and size() expose the labels and count. These labels do not authenticate files. `Result add(const FormantLyric& alias,const float* mono,unsigned frames,unsigned hz,Region region)` accepts normalized mono floats at 8000–192000 Hz. Region is offsetMs, consonantMs from that offset and cutoffMs (positive trims the end, negative specifies length). The worker checks a 75 ms minimum, caps at 4 seconds, trims leading silence with a 3 ms margin, protects the remaining consonant interval and resamples to 48 kHz. first and end are source bounds after trim, end exclusive. Inspect capped and protected48. Total limit is 16777216 stored frames.
- `Result addPacket(const FormantLyric& alias,const unsigned char* packet,std::size_t bytes,unsigned protected48=0)` copies 3600–192000 local 48 kHz OSTFPCM1 frames without trimming. Check Issue::added, duplicate, reading, format, timing, silent, analysis or limit. The analysis field reports RecordedArticulation status when analysis ran. Review the markers before using the bank. Existing entries win on duplicate. No cross-bank search.
- `CVRecording operator()(const std::string& head,const std::string& vowel,const FormantLyric& alias) const` borrows an exact entry or returns empty. Supply one Japanese kana unit or explicit IPA. RecordedMora accepts the bank directly. Two-argument callbacks remain valid. Kana ウォ can use a distinct clip and falls back to を only if missing. The plain reading never borrows ウォ. Extended readings include きぇ, いぇ, すぃ and てゅ. Original text stays untouched.
- `std::uint64_t selectSinger(unsigned channel)` returns zero on failure. Call once per successful change at a block boundary. It retires that channel's voices and breath, retains expression and bend, and fades the last scalar sample over 3 ms. Save the returned token with the selected bank. Set Event.selection on attacks and unguarded note-offs. Mismatched tokens return Issue::stale before reading source objects. `bool articulate(std::uint64_t owner,const Source& input,std::uint64_t selection)` requires the current selection. Untagged channels keep the original API. A token protects ordering only. Hosts must associate it with the correct immutable revision and pin all sequence and checkpoint resources. Discard queued events and checkpoints on timeline reset. Rebuild C++ clients.
- Connected, prefix-free spectral vowels and sonorants can now inherit the last cycle of the outgoing cached or tracking voice. The two timbres share one oscillator for two 5 ms hops. An interruption captures the in-progress blend. LiveVocalMixer and its transactional copy now need one additional 512-float cycle per slot. On the Windows x64 C++17 test build the mixer measured 50608 bytes. Allocate persistent instances off the callback stack and allow for the dispatch copy. Check stack capacity before embedding.
- JA · 同じ発音の重複は先着優先です。「ウォ」と「を」は別録音を選べます。切替番号を発声と停止のイベントに渡します。別の番号の要求は録音を参照する前に拒否します。母音の接続は同じ音高で約10 msかけて音色を移します。C++利用側は再ビルドが必要です。
- ES · Se conserva la primera grabación de cada clave. ウォ y を pueden ser distintas. Use el identificador de selección al iniciar y terminar notas. Se rechazan las selecciones anteriores. La transición de timbre dura unos 10 ms. Recompile el cliente C++.
- ZH · 重复键保留第一条录音。ウォ 与 を 可分别选用不同录音。音符开始和结束时传递选择标识，旧标识会被拒绝。音色过渡约为10毫秒。请重新编译 C++ 客户端。

### [LiveVocalScore](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_score.hpp) · [liveScoreChecks / mixedBankChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · One monophonic lane per cursor. On a worker, call `prepare(rate,ppq,phones,breaths,tempos)` with fractional tick intervals [first,end) or `prepareGates(rate,ppq,gates,resolve,tempos,breaths,deliveries)` with absolute PCM frames and relative phone edges. The latter needs a strictly increasing tempo map starting at tick 0. Breaths always use ticks. Keep the PCM, spectra and pitch curves alive and immutable. The example changes from 120 to 60 BPM after 4800 frames.

JA · 1声部につき1個用意します。準備はワーカーで行います。prepare は小数を含むティック区間、prepareGates は絶対フレーム位置と音符内の相対フレーム境界を受け取り、ティック0から昇順のテンポ表で変換します。ブレスは常にティック指定です。PCM、スペクトル、ピッチカーブは再生中変更せず保持します。例では4800フレーム後に120から60 BPMへ変更します。

ES · Una voz por cursor. Prepare en un hilo auxiliar con intervalos en ticks fraccionarios o con posiciones PCM absolutas y límites relativos mediante prepareGates y tempos crecientes en posición desde el tick 0. La respiración usa ticks. Mantenga intactos PCM, espectros y curvas de tono. El ejemplo pasa de 120 a 60 BPM tras 4800 muestras.

中文 · 每个游标对应一个单声部。在工作线程中使用小数 tick 区间，或通过 prepareGates 传入绝对 PCM 帧和音符内相对帧边界。速度表从 tick 0 开始按位置递增。呼吸始终使用 tick。保持 PCM、频谱及音高曲线有效且不变。示例在 4800 帧后从 120 切换到 60 BPM。

```cpp
#include <ostf/singing.hpp>
using namespace ostf::singing;
struct Take {
    RecordedCVBank bank{"singer-a","r1"};
    RecordedMora note;
    LiveVocalScore score;
    bool prepare(const float* pcm,unsigned frames) {
        auto r=bank.add({"か",{},"ja"},pcm,frames,44100,{20,30,-350});
        if (r.issue!=RecordedCVBank::Issue::added) return false;
        auto n=note.prepare({"歌","か","ja"},{"n1",0},48000,9600,60,bank,{});
        if (n.issue!=RecordedMora::Issue::ready) return false;
        return score.prepareGates(48000,480,{note.gate(0,1)},note,
                   {{0,120},{96,60}}).issue==LiveVocalScore::Issue::ok;
    }
    bool play(float* out) {
        return score.render(out,4800,{0,120}) &&
               score.render(out+4800,4800,{.2,60});
    }
};
```

| API | Contract |
|---|---|
| Result · issue, index, part | ok commits. Failure keeps the previous plan. Zero-based phone or gate and part, breath or tempo index. missing means resolve(index,gate,part,sound) returned false. clock, empty, limit, phone, source, breath and tempo reject invalid inputs. |
| Phone · first, end, note, key, velocity, source, delivery, replaceDelivery | Increasing starts, latest wins. Repeat a nonzero ID only on contiguous phones with identical key and velocity. Default inherits delivery, true replaces it on the same note clock. Duration comes from ticks. No custom recording splice or new curve on a continuation. |
| prepareGates | Unique row IDs. Use Delivery per gate or an empty vector. Gate accent and scaleGestures unsupported. Up to 65536 phones, breaths and tempo points each. Keep individual sounds within 16383 ms and expression offsets within 2097151 ms. |
| bool render(float* out,unsigned count,Block) noexcept | Mono at 44100/48000/96000 Hz. Split at tempo changes. Block holds quarter position, BPM, playing, seek, depth [0,1]. Stop clears and silences. Discard output on false. |
| note(), attack() | Active score ID (gate index + 1) or zero, and voice attack serial including release. |

EN · Seek or drift over two frames restarts the active phone with elapsed gesture time. Copy the cursor at block boundaries for exact replay. Keep plan destruction off the callback.

JA · シークまたは2フレーム超のずれでは、表情の経過時間を反映して現在の音素から再発声します。位相まで再現する場合はブロック境界で保存したコピーを使います。プランの破棄はコールバック外で行います。

ES · Al saltar o desviarse más de dos muestras se reinicia el fonema con el tiempo expresivo transcurrido. Para reproducción exacta guarde una copia entre bloques. Libere el plan fuera del hilo de audio.

中文 · 跳转或偏差超过两帧时，按表情已过时间重新启动当前音素。精确重放需在块边界复制游标，在音频回调外释放计划。

#### [LiveVocalScore::planOnsets](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_score.hpp)

EN · Worker, sorted Entry intervals in ticks including ineligible neighbours. Mark eligible sibilants automatic, matched pairs authored, mismatches suppressed. The 65 ms lead leaves 44 ms after the preceding note and needs at least 30 ms. Authored leads need 1 ms and no overlap. The example crosses a tempo change. Play a separate consonant only on early or inside, then a vowel without its onset. blocked and mismatch keep the original note. On error inspect Result.index and retain the previous output.

JA · ワーカーで、対象外の音符も含めて開始ティック順に渡します。対象の摩擦音は automatic、一致した指定は authored、不一致は suppressed とします。自動先行は最大65 ms、前音後に44 msを残し、30 ms未満なら見送ります。明示先行には重なりのない1 ms以上が必要です。例はテンポ境界をまたぎます。early と inside の場合だけ子音を分け、母音側の子音を外します。blocked と mismatch では原音符を維持します。失敗時は出力を保持し Result.index で位置を確認できます。

ES · En el hilo auxiliar ordene todas las notas por tick. Use automatic para sibilantes, authored para pares coincidentes y suppressed si discrepan. Anticipo de 30 a 65 ms con 44 ms libres tras la nota anterior, o desde 1 ms sin solapamiento si es explícito. El ejemplo cruza un cambio de tempo. Separe la consonante solo para early o inside y quítela de la vocal. Un error conserva la salida e indica Result.index.

中文 · 工作线程按起始 tick 输入所有音符。可提前的擦音用 automatic，匹配的指定用 authored，不匹配用 suppressed。自动提前 30 至 65 ms，与前音保留 44 ms。明确指定时至少提前 1 ms 且不重叠。示例跨越变速点。仅在 early 或 inside 时单独播放辅音，并从元音中去掉该辅音。失败时保留输出并检查 Result.index。

```cpp
#include <ostf/singing.hpp>
using S=ostf::singing::LiveVocalScore;
bool pickup() {
    std::vector<S::Split> positions;
    auto r=S::planOnsets(480,{{0,120},{96,60}},
                         {{0,24},{120,150,S::Lead::automatic}},positions);
    return r.issue==S::Issue::ok && positions[1].placement==S::Placement::early &&
           std::abs(positions[1].first-81.6)<1.e-9 && positions[1].vowel==120;
}
```

### [alignLyricPhrase](../../../../../sdk/singing-dsp/include/ostf/singing/lyric_phrase.hpp) · [lyricPhraseChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · On a worker, supply the phrase, its units in written order, a dictionary key and candidate entries. “O” and “pen” share one dictionary lookup. Read the render for each unit only after checking its word. A mismatched reading leaves the whole word unresolved. Keep the original lyrics and manual symbols.

JA · ワーカーでフレーズ、表記順の歌詞単位、辞書キー、候補を渡します。「O」と「pen」を合わせて辞書を引き、単語の成功を確認してから各単位の render を使います。読みが一致しない場合、その単語全体を未解決として返します。元の歌詞と手入力の音素は保持してください。

ES · En un hilo auxiliar pase la frase, sus unidades en orden escrito, la clave del diccionario y los candidatos. «O» y «pen» comparten una consulta. Compruebe la palabra antes de usar cada render. Una lectura incompatible deja toda la palabra sin resolver. Conserve la letra y los fonemas manuales.

中文 · 在工作线程中传入短语、按书写顺序排列的歌词单元、词典键和候选项。“O”和“pen”合并查词。确认单词成功后再使用各单元的 render。读音不匹配时整个单词保持未解析状态。请保留原歌词与手工音素。

```cpp
#include <ostf/singing.hpp>
int main() {
    using namespace ostf::singing;
    LexiconKey key{"demo","1","main"};
    auto word=splitEnglishWord(key,"en","open",{"OW1","P","AH0","N"});
    auto line=alignLyricPhrase("花 OPEN",{{"花","はな","ja"},
        {"O",{},"en"},{"pen",{},"en"}},key,{word.entry});
    if (line.issue!=LyricPhrase::Issue::ok) return 1;
    return line.units[2].render.syllables.at(0).symbols.at(0)=="P"?0:2;
}
```

`LyricPhrase alignLyricPhrase(std::string_view phrase, const std::vector<FormantLyric>& units, const LexiconKey& key, const std::vector<LexiconEntry>& candidates)`

| Field | Meaning |
|---|---|
| issue | First failure or ok. limit above 65536 phrase bytes, 4096 units or candidates, 768 bytes per display or reading. |
| words[i] | offset and bytes refer to UTF-8 phrase text. first and count refer to zero-based input units. unit locates the failed unit. spelling stops further matching. |
| dictionary | English ARPAbet only. lookup retains missing, version or ambiguous diagnostics. count requires one syllable per split unit. phones rejects invalid sequences. |
| units[i] | render preserves the unit text. kana carries Japanese mora timing inputs. alignment links a matched Katakana reading to the English dictionary phones. reading rejects a mismatch. |
| language / manual | One language per word (ja, ja-JP, en, en-US, en-GB). A single manual unit takes priority. A manual part in a split word prevents redistribution. |

ASCII whitespace and , . ; : ! ? separate words. Match with ASCII case folding, edge punctuation removal and curly apostrophe conversion. No language detection, dictionary files, or score mutation. A standalone English ASCII reading overrides its display spelling. Supply absent readings as std::nullopt. For mixed words within one source unit, segment them before calling this API.

### [assignLyricNotes / planLyricFrames](../../../../../sdk/singing-dsp/include/ostf/singing/lyric_assignment.hpp) · [assignmentChecks / mixedBankChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · On a worker, map resolved units to notes by ID. Equal groups pair in stable time order, separately for notes and lyrics. A list missing a tick keeps its input order. One unit across notes sustains its last nucleus, with the release on the last note. Other groups repeat all units on each note. In the example the second note ends with 1536 frames of T.

JA · ワーカーで読みを確定した歌詞と音符をIDで結びます。同数なら歌詞と音符をそれぞれ時刻順に対応させます。同時刻では指定順を維持し、時刻が欠けた側は指定順のままです。1単位を複数音に伸ばすと最後の母音を保ち、語尾を最終音に置きます。その他は各音符に全単位を割り当てます。例の第2音の末尾は T が1536フレームです。

ES · En un hilo auxiliar vincule unidades y notas por ID. Si las cantidades coinciden, ordene cada lista por tiempo de forma estable. Una lista con tiempos incompletos conserva el orden dado. Una unidad prolonga su último núcleo hasta la última nota, donde termina la palabra. En los demás grupos cada nota recibe todas las unidades. La T ocupa las 1536 muestras finales.

中文 · 在工作线程按 ID 关联歌词和音符。数量相同时分别按时间稳定排序，时间不全的列表保持输入顺序。一个单元跨多音时延续最后的韵核，在最后一个音符唱出韵尾。其他组合在每个音符重复所有单元。示例的 T 占末尾 1536 帧。

```cpp
#include <ostf/singing.hpp>
int main() {
    using namespace ostf::singing;
    LexiconKey key{"demo","1","main"};
    auto word=splitEnglishWord(key,"en","out",{"AW1","T"});
    auto p=alignLyricPhrase("Out",{{"Out",{},"en"}},key,{word.entry});
    auto a=assignLyricNotes(p,{{"u"}},{{"n1",0},{"n2",480}},
                            {{{"u"},{"n2","n1"}}});
    if (a.issue!=LyricAssignment::Issue::ok) return 1;
    auto t=planLyricFrames(48000,9600,p,a.rows[1]);
    if (t.timing.issue!=PhoneAllocation::Issue::none) return 2;
    return a.rows[0].parts[0].symbols.front()=="AA" &&
           t.timing.edges==std::vector<unsigned>{0,8064,9600}?0:3;
}
```

| C++17 | Contract |
|---|---|
| LyricAssignment assignLyricNotes(phrase, units, notes, links) | Item holds unique ID and optional absolute tick. Use a common tick clock. Supply one unit per phrase unit and one note per output row. Link lists IDs. Repeated links append. Use a single voice per call. |
| rows[i].labels / parts | Original zero-based unit indices for display. Each part retains unit and syllable indices for language, alphabet and source spelling. Render only part.symbols. Nonfinal AW/AY, EY, OW/OY use AA, EH, AO respectively. A nasal-only unit repeats. |
| issue / index | unit, note or reading identifies the affected input. link reports duplicate or missing references. nucleus requires a zero-based Link.nucleus {syllable,token} for manual IPA spanning notes. limit covers 4096 units, 65536 notes, links or projected parts. Failure returns no rows. |
| LyricFrames planLyricFrames(rate, frames, phrase, row, written={}) | After tempo conversion, pass the same phrase and its assigned row. timing.edges contains relative PCM frame boundaries at 44100, 48000 or 96000 Hz. Optional written boundaries must start at zero, increase strictly and end at frames. |
| slots[i] | Maps [edges[i],edges[i+1]) to part and symbol range [first,first+count). One ARPAbet phone or Japanese mora per slot. A following closure has count zero. Use timing.issue before access. Invalid sequences, clocks, short gates and invalid timing yield no slots. |

Manual IPA requires separate host timing. For Katakana mapped to English, use [timeKatakanaWord](../../../../../sdk/singing-dsp/include/ostf/singing/katakana_word.hpp) when exact dictionary support-consonant durations are needed. Keep the existing [planMelisma](../../../../../sdk/singing-dsp/include/ostf/singing/melisma.hpp) for a single explicitly indexed sequence.

### [planConnectedLyrics / resolveClosure](../../../../../sdk/singing-dsp/include/ostf/singing/connected_lyrics.hpp) · [connectedChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · Prepare one enabled track on a worker. A written length mark carries the preceding Japanese vowel or nasal across a rest. Only isolated touching notes can share an S or SH attack across their boundary. Preserve the closure slot even if the bank lacks that sound.

JA · ワーカーで有効なトラックを1本ずつ処理します。「ー」は休符を挟んでも直前の日本語の母音または「ん」を引き継ぎます。「っ」の位置で S または SH を出すのは、同じ音符内か、重なりも隙間もない単音同士に限ります。素材がない場合も促音の長さは維持します。

ES · Prepare una pista activa en un hilo auxiliar. La marca ー conserva la vocal o nasal japonesa incluso tras un silencio. La transición S o SH entre notas requiere dos notas aisladas y contiguas. Conserve la duración de っ aunque falte la muestra.

中文 · 在工作线程中逐轨处理启用的音符。长音符号「ー」可跨休止延续前一个日语元音或鼻音。只有相邻且无重叠的单音才能跨音符连接 S 或 SH。缺少录音时仍保留促音时长。

```cpp
#include <ostf/singing.hpp>
using namespace ostf::singing;
ConnectedLyrics line(const std::string& kana) {
    return planConnectedLyrics("っ "+kana+" ー",
        {{"っ",{},"ja"},{kana,{},"ja"},{"ー",{},"ja"}},{},{},
        {{"u1"},{"u2"},{"u3"}},
        {{"a",0,120},{"b",120,240},{"c",240,360}},
        {{{"u1"},{"a"}},{{"u2"},{"b"}},{{"u3"},{"c"}}});
}
```

| C++17 | Contract |
|---|---|
| ConnectedLyrics planConnectedLyrics(text, lyrics, key, candidates, units, notes, links, initial={}) | Same units and links as assignLyricNotes. Note gives ID and absolute [first,end) ticks including unassigned notes. Process by stable start order. Read assignment.rows in the original note order. |
| issue | clock identifies an invalid interval by note index. phrase and assignment retain nested diagnostics. missingVowel means there is no supported preceding nucleus. An explicit initial vowel or ɴ supplies context for a partial track. No implicit vowel after English. |
| mark | A single leading ー, っ or ッ can stand alone or precede a kana reading. Use the resolved part symbols and planLyricFrames. Labels remain indexed to the original lyric. Existing alignLyricPhrase still rejects unresolved standalone marks. |
| ClosureSound resolveClosure(part, bank, sound) | Call for each closure slot. ready borrows the selected ArpabetBank recording for S or SH. Keep the bank alive. silence means a silent closure. missing reports absent material. invalid rejects a nonclosure. All three clear sound. |

The example returns a plan for line("さ") or line("し"). The caller supplies the selected singer, PCM and pitch. Repeated leading marks and arbitrary manual IPA timing are outside this helper.

### [planSungTokens](../../../../../sdk/singing-dsp/include/ostf/singing/connected_lyrics.hpp) · [romanChecks / selectedBankChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · On a worker, resolve several tokens for one note. An authored phone sequence takes priority. Otherwise the explicit reading supplies all tokens. With ja or ja-JP the input “to” means と. With en, en-US or en-GB the matching dictionary must supply the word. Choose und explicitly to try the en dictionary before a Japanese mora. Supply a valid dictionary key even when its candidate list is empty.

JA · 1音符分の読みをワーカーで処理します。手入力の音素が最優先で、次に発音歌詞、最後に表示歌詞を使います。ja と ja-JP の「to」は「と」です。en、en-US、en-GB は同じ言語の辞書を使います。und を明示すると en の辞書を先に検索し、未登録なら日本語の一拍として調べます。候補が空でも辞書キーは指定します。

ES · En un hilo auxiliar resuelva varias unidades de una nota. Se priorizan los fonemas manuales, luego la pronunciación y finalmente la letra. En ja o ja-JP «to» equivale a と. En inglés se exige el diccionario del idioma elegido. Con und se consulta primero en y luego una mora japonesa si falta la palabra. Indique la clave incluso sin candidatos.

中文 · 在工作线程中处理单个音符的多个读音单元。优先使用手工音素，其次是发音歌词，最后是显示歌词。ja 和 ja-JP 将 to 读为「と」。英语需提供对应语言的词典。显式指定 und 时先查 en 词典，未收录时再尝试日语单拍。候选为空也需指定词典键。

```cpp
#include <ostf/singing.hpp>
int main() {
    using namespace ostf::singing;
    LexiconKey key{"demo","1","main"};
    auto entry=splitEnglishWord(key,"en","to",{"T","UW1"}).entry;
    auto plan=planSungTokens({"歌","kya, to ん cl shi ー","und"},
                             key,{entry},{"note",0,480});
    if (plan.issue!=ConnectedLyrics::Issue::ok) return 1;
    const auto& row=plan.assignment.rows.at(0);
    auto frames=planLyricFrames(48000,24000,plan.phrase,row);
    if (frames.timing.issue!=PhoneAllocation::Issue::none) return 2;
    return frames.slots.size()==7 && frames.slots[4].closure &&
           row.parts[3].release==LyricAssignment::Release::sh ? 0 : 3;
}
```

`ConnectedLyrics planSungTokens(const FormantLyric& input, const LexiconKey& key, const std::vector<LexiconEntry>& candidates, const ConnectedLyrics::Note& note, std::string initial={})`

- Inspect issue before using assignment.rows[0]. A failed word produces no playable row. phrase.words contains UTF-8 offsets into the selected text, plus lookup diagnostics. Unknown spelling, ambiguous candidates and edition conflicts never trigger an invented vowel. Supply the complete relevant candidate set.
- Nonmanual tokens split at ASCII space, tab, CR, LF and , . ; : ! ?. The selected text and display each allow 768 bytes. Keep the original lyric. Token indices and offsets are local to this projection.
- One vowel a i u e o follows any of the 34 prefixes including an empty prefix. The consonant prefixes are k g s z t d n h b p m r y w sh j ch ts f v ky gy ny hy by py my ry sy zy ty kw gw. n and nn are nasal. cl and xtsu are closure slots. ASCII case is folded. Use separate tokens for multiple romanized morae.
- [RecordedCVBank](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_cv_bank.hpp), [RecordedMora](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_mora.hpp) and [planArpabetMora](../../../../../sdk/singing-dsp/include/ostf/singing/arpabet_bank.hpp) now accept Japanese single-mora aliases. Existing kana and romanized keys that coincide share a recording. HI and ひ both yield ç i. A closure cannot register as a CV. [readKanaWord](../../../../../sdk/singing-dsp/include/ostf/singing/kana_word.hpp) remains kana-only. For a single unit use [alignLyricPhrase](../../../../../sdk/singing-dsp/include/ostf/singing/lyric_phrase.hpp) or planConnectedLyrics with the same language rules. For English words split across units specify the English locale.

### [LiveVocalKeyboard](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_keyboard.hpp) · [keyboardChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · Use one keyboard per instance when articulation and MIDI arrive separately. Allocate off the audio thread. Bind a long-lived Patch per channel and key, then split playback at each event frame. Rebinding a held note changes its phones and expression without another note-on. Keep the patch and all referenced audio immutable through the last binding, note and checkpoint.

JA · 発音指定とMIDIが別々に届くプラグインでは、インスタンスごとに1個、オーディオスレッド外で用意します。チャンネルとキーに Patch を登録し、イベントの位置で再生を分けます。押鍵中の再登録では音符を鳴らし直さずに発音と表情を切り替えます。登録、再生、保存した状態のすべてが使い終わるまで、Patch と参照先の音源を変更・破棄しないでください。

ES · Prepare un teclado por instancia fuera del hilo de audio cuando la pronunciación y el MIDI lleguen por separado. Asigne un Patch a cada canal y tecla. Divida el audio en cada evento. Una nueva asignación cambia los fonemas y la expresión sin reiniciar la nota. Mantenga el Patch y sus recursos intactos hasta que terminen todas las notas, asignaciones y copias.

中文 · 当发音和 MIDI 分开发送时，在音频线程外为每个实例创建一个键盘，按通道和键位绑定 Patch。在事件帧拆分音频。按键期间重新绑定可以改变音素与表情，不会重新触发音符。所有绑定、音符和状态副本使用完毕前，请保持 Patch 及其引用的素材有效且不变。

```cpp
#include <ostf/singing/live_vocal_keyboard.hpp>
#include <memory>
using namespace ostf::singing;
int main() {
    using K=LiveVocalKeyboard;
    using E=K::Message;
    auto keys=std::make_unique<K>();
    const K::Mixer::Source vowel{{{760,1200,2600},"",200}};
    const K::Patch patch{&vowel};
    if (!keys->reset(48000)) return 1;
    const auto singer=keys->selectSinger(1);
    K::Mixer::Event on{0x90,60,100};
    on.selection=singer;
    const E start[]={E::bind(1,60,patch,singer),E::midi(on)};
    if (keys->dispatchFrame(start,2).issue!=K::Issue::ok) return 2;
    float block[256];
    if (!keys->render(block,256)) return 3;
    const auto release=E::midi({0x80,60,0,nullptr,nullptr,keys->attack(1,60)});
    return keys->dispatchFrame(&release,1).issue==K::Issue::ok ? 0 : 4;
}
```

| C++17 | Contract |
|---|---|
| bool reset(hz, policy, bend) | 44100, 48000 or 96000 Hz. Clears mappings. Same defaults as [LiveVocalMixer](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_mixer.hpp). Use Overflow::replaceFirst for first-slot replacement. |
| Message::bind(channel,key,patch,selection) | Channels 1–16, keys 0–127. Patch holds exactly one borrowed Source or prepared Sequence plus Delivery. A sequence must match rate and key. First-phone pitch curves require a fresh attack. The next bound note-on consumes elapsedMs once. Held notes retain their original offset. |
| Message::unbind(channel,key,selection) | Clear the mapping for future attacks. Current sounds continue. |
| Message::midi(event) | Positive note-on with no source uses the binding. An explicit Source or Sequence plays once without consuming the binding. Other events follow mixer rules. MIDI status uses zero-based channel bits. |
| Message::breath(channel,air,selection) | Air contains strength, inhale, frames, seed and optional elapsed frames. One per channel. |
| Result dispatchFrame(messages,count) | 1–256 simultaneous messages. Same ordering as the mixer. Validate issue before advancing. Failure rolls back bindings, voices and controllers together. index is zero-based. source includes missing mapping, invalid source or breath. delivery rejects invalid windows. stale indicates an obsolete singer. |
| uint64_t selectSinger(channel) | Clears the channel's mapping and releases its old sources. Stamp new bindings, attacks, unguarded releases and breaths with the returned nonzero token. Default selection is zero before switching. |
| attack(channel,key), followTempo(owner,frames,ratio), setDepth(depth), render(out,frames) | Same owner, timing, gesture and mono PCM contracts as the mixer. The host handles message decoding, filtering and duplicate suppression. |

Migration · Existing explicit mixer events still work. [LiveFormantVoice](../../../../../sdk/singing-dsp/include/ostf/singing/live_formant_voice.hpp) and [LiveVocalScore](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_score.hpp) accept gesture windows and seek offsets through 2,097,151 ms. Phone durations retain their 16,383 ms limit. The keyboard keeps a second state for rollback. Local Windows x64 C++17 measured 134,496 bytes per instance. The 2048-key probe observed no ordinary C++ new or new[] calls during dispatch and render. No real-time deadline measurement.

### [LiveVocalScore::planDelivery](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_score.hpp) · [scoreGestureChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · On a worker, translate score gestures to a singer's note clock before prepare. In this example, the tempo halves at tick 96. Vibrato spans 50–200 ms and fall applies to the final phone. Rebuild after editing the tempo map.

JA · prepare の前にワーカーでスコアの歌唱法を音符の先頭からの経過時間に変換します。例では96ティック目でテンポが半分になります。ビブラートは50～200 ms、フォールは最後の音素にかかります。テンポ表を編集したら再計算します。

ES · Antes de prepare, convierta las técnicas en tiempos desde el inicio de la nota en un hilo auxiliar. Al reducir el tempo a la mitad en el tick 96, el vibrato abarca de 50 a 200 ms. La caída se aplica al último fonema. Repita el cálculo al editar el tempo.

中文 · 在工作线程中于 prepare 前将演唱技法换算成从音符起点算起的时间。示例中第96个 tick 的速度减半，颤音覆盖50到200毫秒，尾音下滑作用于最后一个音素。编辑速度表后请重新计算。

```cpp
undefined
```

`static Result planDelivery(unsigned ppq, const std::vector<Tempo>& tempos, std::vector<Phone>& phones, const std::vector<Gesture>& gestures)`

- Gesture contains a nonzero note ID, Technique (scoop, vibrato, fall, accent), intensity 0–1 (default 0.5) and optional absolute tick Range [first,end). The last entry for each note and kind wins. Supply the original phones when rebuilding after removing gestures.
- A whole-note fall uses the final phone's duration. A partial fall follows the specified interval across phones. Ranges are clipped to the note. Disjoint or submillisecond ranges whose rounded endpoints coincide disable that kind. A through-end range keeps its ending edge open except for vibrato.
- Supply a tempo map beginning at tick zero. Limits are 65536 items per vector and 2097151 ms per partial window endpoint. On success only delivery and replaceDelivery are updated. Errors leave phones unchanged. Check issue (clock, tempo, phone, limit or gesture) and the corresponding zero-based index. Source validation remains in prepare.

### [LiveVocalPart](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_part.hpp) · [livePartChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · Prepare one ordered, non-overlapping vocal line per player on a worker. The host selects immutable CV and/or ARPAbet banks and supplies any fallback formants in Hz. Exact Japanese recording → shaped vowel → explicit formants. English uses the English bank first. With only the other bank, cross-language projection requires `approveMapping`. Missing releases and unsupported symbols report failures. Keep the old player on failure. The example displays 歌 and sings か.

JA · ワーカーで重なりのない声部を時刻順に準備します。ホストが変更不可のCV録音・ARPAbet録音と代替フォルマント周波数を指定します。日本語は該当録音、子音を補った母音録音、指定周波数による合成の順です。英語は英語録音を優先します。相手言語の録音だけを使う近似変換には `approveMapping` が必要です。解放音の不足や未対応音素は失敗として返し、前の演奏を維持します。例では「歌」を「か」と発音します。

ES · Prepare cada voz en orden temporal y sin solapamiento fuera del hilo de audio. El anfitrión elige bancos inmutables y formantes en Hz. En japonés se busca la grabación exacta, luego la vocal adaptada y después los formantes indicados. El inglés prioriza su propio banco. Si solo existe el otro banco, la aproximación requiere `approveMapping`. Un fallo por fonema o liberación ausente conserva la voz anterior. El ejemplo muestra 歌 y canta か.

ZH · 在工作线程按时间顺序准备无重叠的单声部。宿主指定只读音库和备用共振峰频率（Hz）。日语依次使用匹配录音、补辅音的元音录音和指定共振峰。英语优先使用英语音库。只有另一语言音库时，近似映射需要 `approveMapping`。缺少释放音或不支持的音素会返回错误并保留之前的演奏。示例显示「歌」，唱「か」。

```cpp
#include <ostf/singing.hpp>
#include <algorithm>
using namespace ostf::singing;

int main() {
    LiveVocalPart player;
    LiveVocalPart::Singer singer;
    singer.fallback={{"a",{780,1200,2600}}};
    LiveVocalPart::Input input{"歌",{{"歌","か","ja"}},{{"u"}},{{{"u"},{"n"}}},
                               {{{"n",0,480},60,.8f}},{{0,120}}};
    const auto result=player.prepare(48000,480,input,singer);
    if (result.issue!=LiveVocalPart::Issue::ok) return 1;
    float pcm[8192]{};
    if (!player.render(pcm,8192,{0,120})) return 2;
    return player.note()==1 && *std::max_element(pcm,pcm+8192)>.0001f ? 0 : 3;
}
```

- `LiveVocalPart::Result prepare(unsigned hz, unsigned ppq, const Input&, const Singer&)` · 44100/48000/96000 Hz. Tempo map starts at tick 0. Notes use tick intervals [first,end), MIDI keys 0–127, velocity (0,1], optional note-relative frame boundaries. Gestures use the one-based note index. Keep stable string IDs for lyric links. Set `Singer::consonants` for generated consonants on English → CV projection. Only explicitly approved compression may shorten recorded attacks.
- `const std::vector<Event>& events() const noexcept` · Worker view until replacement. Each event carries zero-based note, part and slot, absolute ticks and selected route. `compressed` reports direct CV compression only. Check `Result::issue` before publication. For source failures inspect note/slot and mora/mapping/syllable. For score validation inspect the nested score result.
- `bool render(float*, unsigned, const LiveVocalScore::Block&) noexcept` · mono float PCM. Split at tempo changes. `std::uint64_t note() const noexcept` returns the one-based active index or zero. `std::uint64_t attack() const noexcept` returns the current attack serial or zero. Copy, replace and retire snapshots off the callback. Copies retain the selected banks and prepared sounds.
- [Transport and gesture definitions](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_score.hpp) · [Lyric assignment](../../../../../sdk/singing-dsp/include/ostf/singing/connected_lyrics.hpp). Existing low-level calls remain available for custom phone timing, arbitrary IPA and host-specific material. No file schema or stable ABI change. Existing time-axis illustrations still apply because the worker uses the same score cursor.

### [LiveVocalPart::Onset](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_part.hpp) · [sibilantPartChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · To land the vowel on the beat, request automatic placement on a Japanese s or ɕ. Only the first onset moves. A touching っ keeps its own duration and uses S or SH. A rest breaks the link. A pre-beat consonant gets no accent. Inside the note it carries only the accent, and the vowel keeps the note's expression clock.

JA · 日本語の「さ」「し」などで母音を拍に合わせるには、自動配置を指定します。先行するのは最初の子音だけです。直前の「っ」は長さを保って S または SH を使い、休符を挟むと連結しません。拍前の子音はアクセントなし、音符内の子音はアクセントだけを受け継ぎ、母音は元の音符を起点に表情を再生します。

ES · Para que la vocal coincida con el pulso, use la anticipación automática de s o ɕ en japonés. Solo se adelanta el primer ataque. Una っ contigua conserva su duración y usa S o SH. Un silencio rompe el enlace. Antes del pulso no hay acento. Dentro de la nota la consonante hereda solo el acento y la vocal conserva el tiempo expresivo original.

ZH · 要让日语元音对齐节拍，可自动提前 s 或 ɕ。只移动首个辅音。相邻的「っ」保持原时长并使用 S 或 SH，休止会断开连接。拍前辅音不带重音，音符内的辅音仅继承重音，元音沿用原音符的表情时钟。

```cpp
// Set before prepare on a note with the reading し at ticks [480,960).
using Score = ostf::singing::LiveVocalScore;
note.onset.lead = Score::Lead::automatic;
// Alternatively, specify the absolute onset and vowel ticks.
note.onset = {Score::Lead::authored,480,540,"ɕ","i"};
```

`LiveVocalPart::Note::onset` defaults to `Lead::none`. `Event::placement` reports [planOnsets](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_score.hpp) decisions. Automatic lead is at most 65 ms, with 44 ms clearance after a previous note and a 30 ms minimum. Authored pairs require one matching mora. Mismatch or suppression disables anticipation. Inside placement plus explicit frame edges returns `Issue::timing` to avoid two timing authorities. No schema change. Existing timing diagrams apply to the same absolute tick boundaries.

`Route::release` uses the selected isolated S/SH or an approved CV release region. If absent, supply `Singer::consonants` with the target vowel to enable `Route::synthesizedRelease` (material keys 36–96, MIDI 0–127, 10–300 ms source fitted to the gate). Otherwise preparation returns `Issue::missing`. The host supplies the model explicitly. No automatic switch to a different singer.

### [LiveVocalPart::keyboard](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_part.hpp) · [partKeyboardChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · Use the same selected singer for score playback and MIDI. Prepare one patch per attack on the worker. A held key moves through the note's recorded and synthesized phones and expression changes. A pre-beat pickup is a separate attack. Hold the snapshot through all key bindings, voices and checkpoints. Release it outside the callback.

JA · スコア再生とMIDI演奏で同じ歌手を使います。ワーカーで発音開始ごとにパッチを準備すると、押鍵中に音符内の録音・合成音と表情が切り替わります。拍前の子音は独立した発音です。キー割り当て、再生中の声、再開用コピーがすべて不要になるまでスナップショットを保持し、オーディオ処理の外で解放してください。

ES · Use el mismo cantante en la reproducción de la pista y en MIDI. Prepare un parche por ataque fuera del hilo de audio. La tecla sostenida recorre grabaciones, sonidos sintetizados y cambios de expresión. La anticipación tiene un ataque propio. Conserve el plan mientras existan asignaciones, voces o copias de reanudación y libérelo fuera del hilo de audio.

ZH · 时间轴与 MIDI 共用选定的歌手。工作线程为每次起音准备音色，按住琴键即可依次播放录音、合成音及表情变化。拍前辅音独立起音。所有键位绑定、声部和恢复副本用完后，在音频回调之外释放快照。

```cpp
#include <ostf/singing.hpp>
using namespace ostf::singing;
int main() {
    using K=LiveVocalKeyboard;
    using M=K::Message;
    LiveVocalPart part;
    LiveVocalPart::Singer singer;
    singer.fallback={{"a",{780,1200,2600}},{"i",{300,2180,3100}}};
    LiveVocalPart::Input input{"愛",{{"愛","あい","ja"}},{{"u"}},{{{"u"},{"n"}}},
                               {{{"n",0,480},60,100/127.f}},{{0,120}}};
    if (part.prepare(48000,480,input,singer).issue!=LiveVocalPart::Issue::ok) return 1;
    auto plan=part.keyboard();
    if (!plan || plan->size()!=1) return 2;
    const auto& b=plan->front();
    auto keys=std::make_unique<K>();
    if (!keys->reset(48000)) return 3;
    std::vector<float> pcm(b.endFrame-b.firstFrame);
    const M start[]={M::bind(1,b.key,b.patch),M::midi({0x90,b.key,100})};
    const auto stop=M::midi({0x80,b.key,0});
    if (keys->dispatchFrame(start,2).issue!=K::Issue::ok ||
        !keys->render(pcm.data(),unsigned(pcm.size())) ||
        keys->dispatchFrame(&stop,1).issue!=K::Issue::ok) return 4;
    return *std::max_element(pcm.begin(),pcm.end())>.001f ? 0 : 5;
}
```

- Worker `std::shared_ptr<const LiveVocalPart::Bindings> LiveVocalPart::keyboard() const`. The snapshot owns the source plan, IPA and selected banks. A null result indicates no prepared plan, an unrepresentable boundary, a gate over 60 s, a stage over 16383 ms or a voice validation failure. Sub-frame stages that collapse to zero are rejected. Breaths remain separate [keyboard messages](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_keyboard.hpp).
- `Binding::note` is the original zero-based note index. `key` is the MIDI key. `pickup` distinguishes an early attack. `first,end` are absolute ticks. `firstFrame,endFrame` are absolute frames on the prepared tempo map, rounded up with the score cursor's rounding tolerance. Use [firstFrame,endFrame) and allocate the difference. A note-on starts the sequence, the last stage remains selected until note-off. Velocity comes from MIDI. Split the audio block at host events and render release tails after note-off.
- Use [LiveVocalKeyboard::followTempo](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_keyboard.hpp) for a proportional tempo change. It scans remaining stages. Rebuild the snapshot for edits to the tempo map. The three-recording `Sequence::prepare` call stays available. Recompile header consumers for the new sequence layout. No stable ABI or file schema change. Existing note-gate figures still describe these attack boundaries.

### [LiveVocalPart::prepareDefault](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_part.hpp) · [defaultKeyboardChecks / livePartChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · A plug-in can play an ordinary MIDI keyboard before the first lyric arrives. The host picks a vowel and a singer. A key-specific patch takes precedence. Unbinding restores the channel vowel on the next attack. The note-off controls release. Keep the prepared voice alive until all dependent channels, voices and checkpoints are retired.

JA · 歌詞が届く前から、通常のMIDI鍵盤でホストが選んだ歌手と母音を鳴らせます。キー別の指定が優先され、解除後は次の押鍵からチャンネルの初期母音に戻ります。離鍵でリリースを開始します。参照中のチャンネル、声、再開用コピーがすべて不要になるまで準備済みの母音を保持してください。

ES · Antes de recibir la letra, el teclado MIDI utiliza la vocal y el cantante elegidos por el anfitrión. La asignación de tecla tiene prioridad. Al quitarla, la siguiente pulsación recupera la vocal del canal. Al soltar la tecla empieza la liberación. Conserve la vocal preparada hasta retirar todos los canales, voces y copias que la utilizan.

ZH · 收到歌词之前，普通 MIDI 键盘可以使用宿主选定的歌手和元音。单键设置优先，解除后下次按键恢复通道元音。松键时开始释放。请保持已准备好的元音有效，直到所有相关通道、声部和恢复副本都已停用。

```cpp
#include <ostf/singing.hpp>
using namespace ostf::singing;
int main() {
    using K=LiveVocalKeyboard;
    LiveVocalPart::Singer singer;
    singer.fallback={{"a",{780,1200,2600}}};
    std::shared_ptr<const K::DefaultVoice> vowel;
    auto r=LiveVocalPart::prepareDefault(48000,singer,{"あ",{},"ja"},195,vowel);
    if (r.issue!=LiveVocalPart::Issue::ok) return 1;
    auto keys=std::make_unique<K>();
    if (!keys->reset(48000)) return 2;
    const auto token=keys->selectSinger(1,*vowel);
    if (!token) return 3;
    auto send=[&] (unsigned status,unsigned velocity) {
        LiveVocalMixer::Event e{status,60,velocity};
        e.selection=token;
        const auto msg=K::Message::midi(e);
        return keys->dispatchFrame(&msg,1).issue==K::Issue::ok;
    };
    float pcm[4096]{};
    if (!send(0x90,100) || !keys->render(pcm,4096) || !send(0x80,0)) return 4;
    return *std::max_element(pcm,pcm+4096)>.001f ? 0 : 5;
}
```

- Worker `static LiveVocalPart::Result prepareDefault(unsigned hz, const Singer&, const FormantLyric& vowel, unsigned durationMs, std::shared_ptr<const LiveVocalKeyboard::DefaultVoice>& out)`. Supply one Japanese kana vowel or one English ARPAbet vowel, e.g. `{"ah",{},"en","arpabet",{"AA"}}`. Duration 1–16383 ms guides articulation. Recorded gates must also fit the material. A failed preparation leaves the old handle intact. Check lyrics, timing, missing material and mapping errors. A projection requiring multiple stages or a finite source returns `Issue::sourceDefault`. Use [keyboard bindings](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_keyboard.hpp) for such notes instead.
- `std::uint64_t LiveVocalKeyboard::selectSinger(unsigned channel,const DefaultVoice& vowel) noexcept` returns a selection token or zero on failure (invalid channel, sample rate mismatch or exhausted generation). Stamp each note event with this token. Successful selection clears prior key bindings on that channel. The one-argument overload clears the default too. Reset clears all defaults. Prepare and dispose outside audio callbacks.
- `LiveVocalPart::Input::unassigned` is optional. A supplied vowel applies only where the score has no lyric link. `Event::unassigned` records this choice. Invalid linked readings still fail. A breath-only lane may omit all lyrics and banks. No source lyric changes or schema additions. Existing diagrams still apply because note boundaries do not move. Recompile consumers of these preview headers.

### [Direct articulation](../../../../../sdk/singing-dsp/include/ostf/singing/connected_lyrics.hpp) · [directPartChecks / livePartChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · A host can supply phones without display or reading text. Use one Japanese mora per unit or one English syllable or isolated consonant. Keep unit and note IDs. A single key can carry multiple units. The example switches from /ka/ to /ɕi/ at frame 9000. Written manual phones also take precedence over spelling. No dictionary lookup or script conversion is applied to them.

JA · プラグインから表示歌詞や読みを作らずに発音を指定できます。日本語は1モーラ、英語は1音節または単独子音を単位にし、単位IDと音符IDを結びます。例では1回の押鍵で9000フレーム目に「か」から「し」へ移ります。表示歌詞や読みが併記されていても手入力の音素が優先され、辞書で置換されません。

ES · El anfitrión puede indicar fonemas sin texto ni lectura. Use una mora japonesa, una sílaba inglesa o una consonante inglesa aislada por unidad. Vincule los identificadores de unidades y notas. El ejemplo cambia de /ka/ a /ɕi/ en la muestra 9000 de una sola pulsación. Los fonemas explícitos tienen prioridad sobre el texto y el diccionario.

ZH · 宿主可直接给出音素，无需生成显示歌词或读音。每个单元使用一个日语音拍、一个英语音节或一个独立英语辅音，保留单元与音符的标识符。示例在一次按键的第9000帧从 /ka/ 切换到 /ɕi/。手写音素优先于文字和词典。

```cpp
#include <ostf/singing.hpp>
using namespace ostf::singing;
int main() {
    LiveVocalPart player;
    LiveVocalPart::Singer singer;
    singer.fallback={{"a",{780,1200,2600}},{"i",{300,2180,3100}}};
    LiveVocalPart::Input score{"",
        {{"",{},"ja","ipa",{"k","a"}},{"",{},"ja","ipa",{"ɕ","i"}}},
        {{"u"},{"v"}},{{{"u","v"},{"n"}}},
        {{{"n",0,480},60,.8f,{0,9000,24000}}},{{0,120}}};
    auto result=player.prepare(48000,480,score,singer);
    if (result.issue!=LiveVocalPart::Issue::ok) return 1;
    auto patches=player.keyboard();
    if (!patches || patches->size()!=1 || player.events().at(1).first!=180) return 2;
    std::vector<float> pcm(24000);
    if (!player.render(pcm.data(),24000,{0,120})) return 3;
    return *std::max_element(pcm.begin(),pcm.end())>.001f ? 0 : 4;
}
```

- [LiveVocalPart::prepare](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_part.hpp) and `planConnectedLyrics` accept a phone-only lane when the phrase and **all** display strings are empty and all pronunciations absent. Use `ja` or `ja-JP` with `ipa`, a vowel, onset plus vowel, or lone ɴ. A palatalized onset such as kʲ is one token. For English use `en`, `en-US` or `en-GB` with `arpabet` and separate unstressed base symbols. The same direct vowel form works in `prepareDefault`. `Issue::phones` may identify a zero-based `Result::unit` (UINT32_MAX when unknown). The host keeps the original spelling, reading and tokens.
- [planLyricFrames](../../../../../sdk/singing-dsp/include/ostf/singing/lyric_assignment.hpp) accepts one slot per supported manual Japanese mora. Keep explicit `Link::nucleus` for a vowel spanning notes. An isolated English consonant occupies one slot and cannot extend across notes. [RecordedEnglishSyllable::prepare](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_english.hpp) accepts a single unstressed consonant gate with explicit mapping approval. Supply a compatible consonant model or recorded material. No vowel is appended.
- [RecordedCVBank::exact](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_cv_bank.hpp) returns `CVRecording` for an exact alias or an empty descriptor. To distinguish two recordings with identical IPA, set `score.recordingAliases["u"]="うぉ";` on a manual unit **u** with symbols **w o**. This optional playback map uses unit IDs and one kana recording per entry. An invalid ID, inconsistent reading or conflicting authored pickup returns `Issue::alias`. An absent recording returns `Issue::missing`. Automatic pickup is suppressed for a pinned onset. Without an alias, explicit **w o** selects the ordinary recording, and kana input keeps the distinction between を and うぉ, including inside a word.
- Recompile these preview headers. No stable ABI or schema change. Existing timing diagrams still apply to the same host frame boundaries.

### [Independent glide and expression controls](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_part.hpp) · [directExpressionChecks / livePartChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · Keep the entered IPA while a plug-in supplies a glide separately. The example plays /ka/ with a palatal glide, scoop, vibrato, fall and accent. The same workers prepare the MIDI patch and score voice. A score gesture overrides only the corresponding expression kind.

JA · プラグインから、入力済みのIPAを保ったままグライドを別に指定できます。例では「か」に口蓋化の指定を加えて「きゃ」とし、しゃくり、ビブラート、語尾のフォール、アクセントを重ねます。スコアとMIDIパッチに同じ設定を使えます。スコア上で歌唱法を指定すると、同じ種類の表情だけが上書きされます。

ES · El complemento puede indicar el deslizamiento sin cambiar el IPA escrito. El ejemplo añade una transición palatal, una subida inicial, vibrato, caída y acento a /ka/. Se usan los mismos ajustes para la pista y MIDI. Un gesto de la pista sustituye solo la expresión de su tipo.

ZH · 插件可保留输入的 IPA，单独指定滑音。示例在 /ka/ 上加入腭化过渡、起音上滑、颤音、尾音下滑和重音。时间轴和 MIDI 音色使用相同设置。时间轴技法只覆盖同类表情。

```cpp
#include <ostf/singing.hpp>
using namespace ostf::singing;
int main() {
    LiveVocalPart player;
    LiveVocalPart::Singer singer;
    singer.fallback={{"a",{780,1200,2600}}};
    LiveVocalPart::Input input{"",{{"",{},"ja","ipa",{"k","a"}}},
        {{"u"}},{{{"u"},{"n"}}},{{{"n",0,480},60,100/127.f}},{{0,120}}};
    input.articulation["u"].glide=LiveFormantVoice::Glide::palatal;
    auto& d=input.notes[0].delivery;
    d.scoop={.56,0,100};
    d.vibrato={.61,130,340};
    d.fall={.84};
    d.accent={.44,0,180};
    if (player.prepare(48000,480,input,singer).issue!=LiveVocalPart::Issue::ok) return 1;
    auto keys=player.keyboard();
    if (!keys || keys->size()!=1) return 2;
    std::vector<float> pcm(24000);
    if (!player.render(pcm.data(),24000,{0,120})) return 3;
    return *std::max_element(pcm.begin(),pcm.end())>.001f ? 0 : 4;
}
```

- `LiveVocalPart::Input::articulation` maps a manual unit ID to `LiveVocalPart::Articulation`. Use `glide` on a two-token Japanese IPA unit. The palatal heads are k, ɡ, n, m, ɾ, b, p, h, t, d. Labial heads are k and ɡ. Labial w before o selects the loanword recording if present, with ordinary w o as fallback. An exact recording alias has priority. Avoid duplicating a glide already encoded as ʲ or ʷ. A held nucleus does not repeat the glide. An approved ARPAbet projection uses Y or W where distinct.
- `articulation["u"].stress=LexicalStress::primary` assigns stress to a manually entered ARPAbet syllable. It applies to the nucleus, including in timing allocation. An invalid unit ID, glide, stress or incompatible manual unit returns `Issue::articulation`. Check `Result::unit` when available.
- `LiveVocalPart::Note::delivery` uses [LiveFormantVoice::Delivery](../../../../../sdk/singing-dsp/include/ostf/singing/live_formant_voice.hpp). Intensities range from 0 to 1. Windows are relative milliseconds. Zero endpoints mean the entire gesture. `elapsedMs` offsets expression at attack. The keyboard consumes that offset once per binding and preserves the current offset on held changes. Pre-beat consonants stay neutral. Inside the note an isolated pickup inherits the accent. An unwindowed fall targets the last stage. Invalid settings return `Issue::delivery` and the note index. Existing [absolute gesture ranges](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_score.hpp) still use ticks.
- Defaults preserve previous inputs. Recompile preview headers. There is no schema or stable ABI change. The existing timing figures apply because each glide stays inside its mora.

### [CVBankImport](../../../../../sdk/singing-dsp/include/ostf/singing/cv_bank_import.hpp) · [bankImportChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · Load a host-approved Japanese consonant–vowel inventory on a worker. Supply WAV bytes and either the alias table from oto.ini or just the filenames. Keep the active singer on failure. After loading, the host may release the input bytes. The prepared bank owns the analyzed audio.

JA · ホストが選んだ日本語の録音音源をワーカーで読み込みます。WAVのバイト列に加え、oto.ini の設定表またはファイル名から発音を指定します。失敗時は使用中の歌手を維持します。解析後の音声は音源バンクが保持するので、入力バイト列は解放できます。

ES · Cargue en un hilo de trabajo las grabaciones japonesas autorizadas por el anfitrión. Entregue los bytes WAV con la tabla de alias de oto.ini o los nombres de archivo. Conserve el cantante activo si falla la carga. El banco mantiene el audio analizado y permite liberar los bytes originales.

ZH · 在工作线程加载宿主选择的日语录音库。提供 WAV 字节和 oto.ini 别名表，也可以直接使用文件名。加载失败时保留原歌手。音库持有分析后的音频，加载完成后可释放输入字节。

```cpp
#include <ostf/singing/cv_bank_import.hpp>
#include <ostf/singing/live_vocal_part.hpp>
using namespace ostf::singing;
CVBankImport::Report loadSinger(const std::vector<unsigned char>& wave,
                                LiveVocalPart::Singer& singer) {
    auto result=CVBankImport::prepare("singer","1",
        {{"voice.wav",wave.data(),wave.size()}},
        "voice.wav=か,20,60,-240,0,0\n");
    if (result.issue==CVBankImport::Issue::ready) singer.cv=result.bank;
    return result;
}
```

- Worker `static CVBankImport::Report prepare(std::string id, std::string version, const std::vector<File>& files, std::optional<std::string_view> table=std::nullopt, Encoding encoding=Encoding::utf8, bool allowPartial=false)`. No filesystem or archive access. The host authenticates material, enumerates authorized files and handles UI metadata. Pass unique UTF-8 base filenames with .wav extension, matching table names byte for byte. A missing table uses filename stems in input order. An explicitly empty table imports nothing.
- RIFF/WAVE little-endian PCM 8/16/24/32 or IEEE float32 at 8–192 kHz. Uses the first channel. Unsupported headers, truncated chunks and misaligned data fail. For other codecs decode externally and use [RecordedCVBank::add](../../../../../sdk/singing-dsp/include/ostf/singing/recorded_cv_bank.hpp). The existing trim, resampling, analysis and gate illustrations still apply.
- Table `file.wav=alias,offset,consonant,cutoff`. Use decimal milliseconds. Empty alias selects the file stem. Positive cutoff trims the end. Negative cutoff specifies length from the offset. Here [20,260) ms includes a 60 ms consonant. Additional fields are reported in `Row::extraFields` and ignored. UTF-8 accepts a BOM. Explicit `Encoding::kana932` supports ASCII, full-width hiragana and katakana, and the long vowel mark. Convert other legacy characters to UTF-8 in the host. No encoding guessing.
- Limits include 65536 files and nonempty rows each, 2 MiB table, four seconds per region, 16 Mi frames of analyzed bank audio. `Report::rows` carries one-based line or file position, filename, alias, region, issue and optional analysis. Defaults reject the entire bank for any failed entry. Opting into partial loading keeps the first successful recording per key and reports `Issue::partial` when others fail. Identity, encoding, inventory ambiguity and resource limits reject the bank even in partial mode. Only `ready` and `partial` provide a bank. No schema or stable ABI changes.

### [ArpabetBank::addMeasured](../../../../../sdk/singing-dsp/include/ostf/singing/arpabet_bank.hpp) · English phone tuning / 英語音素の基準ピッチ / Afinación de fonemas / 英语音素定音

- EN · On a worker, import one host-selected mono signed 16-bit little-endian clip per ARPAbet symbol. For vowels and L/M/N/NG the default checks a quarter-position estimate against other windows. Review disagreements before explicitly accepting the quarter estimate or providing a manual root via `add`. Other consonants play without tuning. Keep the bank alive during playback.
- JA · ホストが選んだ録音を音素ごとにワーカーで登録します。モノラル符号付き16ビットのリトルエンディアンPCMを渡します。母音と L/M/N/NG は録音の25%位置の推定値を別の区間と照合します。不一致を確認してから25%位置を明示採用するか、`add` で基準音を指定します。他の子音は音高補正なしで再生します。再生中は音源を保持してください。
- ES · En un hilo auxiliar, importe un clip mono PCM de 16 bits con signo, little-endian, por símbolo. Para vocales y L/M/N/NG se contrasta el tono al 25 % con otras ventanas. Revise discrepancias antes de aceptar esa posición o indicar el tono con `add`. Las demás consonantes conservan su tono. Mantenga el banco durante la reproducción.
- 中文 · 在工作线程中为每个音素导入宿主选定的单声道有符号小端 16 位 PCM。元音和 L/M/N/NG 默认对比录音 25% 处和其他窗口的音高。核对差异后可明确选用该位置或通过 `add` 手动指定基准音。其他辅音不变调。播放期间保留音库。

`ArpabetBank::Measurement addMeasured(const std::string& symbol, const unsigned char* pcm16, std::size_t bytes, unsigned hz, PitchPolicy policy=PitchPolicy::consistent)`

- 16000/24000/48000 Hz input, up to four seconds, minimum 60 ms for pitched sounds. Null, empty, odd, constant, out-of-bounds length or unsupported rate returns `Issue::packet`. Pass valid storage covering the byte count. Existing symbol, duplicate and spectrum errors apply.
- `root` is optional fractional MIDI (A4 = 440 Hz). A normalized correlation peak at 25% is required for tuned clips. `measured` counts usable estimates including this one. `agreeing` counts those within two semitones of it at 5/12/25/45/50/55%. Windows may overlap. These are diagnostics, not a confidence probability. Default requires two or more and no disagreements. `PitchPolicy::quarter` skips only this consistency check. Missing pitch, rejected consistency, out-of-range root (36–96) or invalid policy returns `Issue::tuning`. Only `Issue::added` inserts a sound. No guessed pitch. No migration or stable ABI change.

```cpp
#include <ostf/singing.hpp>
#include <cmath>
#include <vector>
using namespace ostf::singing;
int main() {
    ArpabetBank bank("session-en","1");
    std::vector<unsigned char> clip(6400);
    for (unsigned i=0;i<3200;++i) {
        const int v=int(14000*std::sin(6.283185307179586*220*i/16000));
        clip[2*i]=static_cast<unsigned char>(v);
        clip[2*i+1]=static_cast<unsigned char>(unsigned(v)>>8);
    }
    const auto m=bank.addMeasured("AA",clip.data(),clip.size(),16000);
    if (m.issue!=ArpabetBank::Issue::added || !m.root) return 1;
    VocalLine::Sound sound;
    LiveFormantVoice voice;
    std::vector<float> pcm(9600);
    if (!bank.resolve("AA",sound) || !voice.reset(48000) ||
        !voice.startRecorded(60,.8,sound,9600) || !voice.render(pcm.data(),9600)) return 2;
    return *std::max_element(pcm.begin(),pcm.end())>.001f?0:3;
}
```

Windows x64 · C++17/20 `example/main.cpp` → `measuredBankChecks`. Local C++17 comparison at 16 kHz input: 36/39 default, AO/UH/UW held for review. Explicit quarter mode matched 19 reference roots and 20 untuned clips. SDK full buffer vs 257-frame blocks matched 117/117 at 44.1/48/96 kHz. Local recordings are not distributed. No DAW, legacy binary or listening result.

### [LiveVocalPart::Singer::releases](../../../../../sdk/singing-dsp/include/ostf/singing/live_vocal_part.hpp) · [releaseRegionChecks](../../../../../sdk/singing-dsp/example/main.cpp)

EN · Borrow the selected singer's consonant without replaying its vowel. Confirm a region on the worker before creating the part. MIDI pitch remains independent of the key used to prepare consonant material.
JA · 選んだ歌手の録音から子音だけを使います。ワーカーで母音の手前までの区間を確認し、声部を準備します。子音素材の準備に使うキーと演奏キーは別です。
ES · Reutilice solo la consonante de una grabación de la voz elegida. Confirme la región anterior a la vocal fuera del hilo de audio. La nota MIDI se conserva independientemente de la tonalidad de la muestra.
ZH · 从所选歌手的录音中只取辅音。在工作线程中确认元音前的区间。准备素材所用的音高与实际 MIDI 音高分开处理。

`std::map<std::string, LiveVocalPart::ReleaseRegion> LiveVocalPart::Singer::releases` defaults empty. Rebuild consumers after changing the header. No serialized score change. One IPA onset selects one CV vowel and a half-open range in the trimmed 48 kHz clip. Use the singer's analyzed packet, never offsets from the original file. The caller approves the content.

```cpp
// Example only for a bank with a confirmed /sa/ attack at frames 120 through 2399.
LiveVocalPart::Singer singer{cv};
singer.approveMapping=true;
singer.releases["s"]={"a",120,2400};
LiveVocalPart part;
auto result=part.prepare(48000,480,input,singer);
```

- Before synthesis, missing CV, wrong onset, invalid region or end beyond `voiced48` returns `Issue::recording`. Range length 144–14400 frames. Onsets p t k s ɕ h ç ɸ t͡s t͡ɕ b d ɡ m n. The lower layer checks burst energy, duration and nasal retuning when used. A failed mapped syllable reports `Issue::mapping` with `Result::syllable`. A failed sibilant source reports `Issue::missing`. No failed preparation replaces the active part.
- For Japanese sibilant releases the order is isolated English clip, approved CV region, then explicit consonant model. English mapping to a CV bank requires approval and no English bank. For M/N, use a pitched nasal region of 1440–14400 frames as described below. For other mapped phones and generated sibilants the worker uses the nearest available material key within 36–96. Score and keyboard retain MIDI 0–127. No claim of natural timbre at extreme keys.
- For a sustained nasal use `singer.releases["m"]={"a",0,2880};` only when the first 60 ms of /ma/ have been approved as a closed-mouth region. Supply the consonant boundary on import if automatic voicing detection starts inside the nasal. The worker estimates the region's own fractional root at three positions. By default it rejects missing or unstable periodicity (spread over half a semitone). Set the optional fourth field `ReleaseRegion::nasalRoot` (or `VocalStop::Burst::nasalRoot` with sustainNasal) to an approved fractional MIDI root in 36–96 to override that estimate. Nonfinite or out-of-range values and constant loop segments fail. The prefix lasts up to 26 ms or 35% of the phone before an available /ɴ/. Without a separate body it loops only inside the approved region, never reaching the open vowel. The bank must outlive the part and its snapshots. Direct `RecordedEnglishSyllable` callers can opt into this borrowing contract with `VocalStop::Burst::sustainNasal=true` for M/N. Default false keeps the previous finite attack policy. Rebuild all headers together.
- JA · 「ま」「な」の鼻音を使うときは、口が開く前の安定区間を指定します。「ん」があればそこへ接続し、なければ指定区間内だけで持続します。音高が不安定なら登録を保留し、確認済みの基準音を第4引数で指定できます。
- ES · Para M/N indique un intervalo nasal estable anterior a la vocal. Se une a /ɴ/ si existe o se sostiene dentro del intervalo. Si el tono es inestable, indique la nota base verificada en el cuarto campo.
- ZH · 为 M/N 指定元音前稳定的鼻音区间。有 /ɴ/ 时衔接，否则只在该区间内延音。音高不稳定时可在第四个字段明确指定已核实的基准音。
- RecordedEnglishSyllable via live_vocal_part.hpp, recorded_english.hpp, recorded_nasal.hpp and vocal_stop.hpp. Synthetic sustained M/N with and without a body at MIDI 35/57/97. Local C++17 at 48 kHz accepted 2/8 measured M/N windows and played 8/8 with explicit CV roots. This does not validate pitch perception.
- [releaseRegionChecks](../../../../../sdk/singing-dsp/example/main.cpp) verifies M and N with and without a nasal body at MIDI 35, 57 and 97, 48 kHz, using synthetic 200 Hz closures followed by a 220 Hz vowel.
- Windows x64 · `livePartChecks` exercised AA/K/M/L/S at MIDI 0, 35, 97, 127. `sibilantPartChecks` exercised release selection at 0 and 127. `vowelOnlyEntryChecks` measured maximum absolute error 2.98e-8 against the 25 ms opening ramp on samples 520–1023 at 48 kHz. `releaseRegionChecks` exercised isolated S, a Japanese closure, and rejected regions at three rates.

### Plug-in integration / プラグイン接続 / Integración / 插件集成

| Host input / ホスト入力 / Entrada / 输入 | SDK | Example |
|---|---|---|
| Display, reading, dictionary / 歌詞・読み・辞書 / Letra y lectura / 歌词与读音 | splitEnglishWord, ConnectedLyrics, LiveVocalPart::Input | directPartChecks |
| Voice / 音源 / Voz / 音库 | CVBankImport, ArpabetBank, LiveVocalPart::Singer | bankImportChecks, measuredBankChecks |
| Clock, note, onset / 時刻・ノート・発音開始 / Tiempo y ataque / 时钟与起音 | LiveVocalPart::prepare, LiveVocalScore | sibilantPartChecks, livePartChecks |
| MIDI, channel, pedal-free note gates / MIDIと声部 / MIDI y voces / MIDI 与声部 | LiveVocalPart::prepareDefault, keyboard, LiveVocalKeyboard::dispatchFrame, LiveVocalMixer | defaultKeyboardChecks, partKeyboardChecks, mixedMidiChecks |
| Pitch, expression, breath / 音高・表情・息 / Tono, expresión y aire / 音高、表情和气息 | LiveFormantVoice::Delivery, LiveVocalScore::Gesture, VocalBreath | directExpressionChecks, mixedMidiChecks |
| PCM / 音声出力 / Salida / 输出 | LiveVocalPart::render, LiveVocalKeyboard::render | livePartChecks, partKeyboardChecks |

EN · Host owns file/container decoding, dictionary and singer selection, device time, private message decoding, transport, UI and state. Prepare off the audio thread. Keep the selected plan alive until all voices and snapshots are released. Use one rendering path per sounding part.
JA · ホストがファイル展開、辞書・歌手選択、機器時刻、独自メッセージの解釈、再生制御、画面と保存を担当します。準備は音声スレッド外で行い、発声と復元用データの利用が終わるまで音源を保持します。同じ声部の発声経路は一つだけ有効にします。
ES · El host gestiona archivos, diccionario, voz, reloj, mensajes privados, transporte, interfaz y estado. Prepare fuera del hilo de audio. Conserve el plan hasta liberar voces e instantáneas. Use una sola ruta por voz.
ZH · 宿主负责解包、词典与音库选择、设备时钟、私有消息、播放控制、界面和状态。请在音频线程外准备，在所有声部和快照释放前保留方案。每个声部只启用一条播放路径。

Local Windows x64 C++17 checks with external assets, separate from [the portable tests](../../../../../sdk/singing-dsp/example/main.cpp). Of 126052 dictionary entries, 126044 matched reference syllable boundaries. Eight without vowels were rendered using one explicit unit per consonant on the same note. Tested S/SH/K/T/P using attack-to-voiced regions from five Japanese CV clips at 44.1/48/96 kHz. Japanese /ka/ and English S IH NG, explicit inhale, vibrato and fall, 120 → 150 BPM. PCM matched for 127 vs 509 frame blocks (50715/55200/110400 frames). This measures block invariance, not acoustic equivalence to another renderer. No hard real-time deadline measurement.
