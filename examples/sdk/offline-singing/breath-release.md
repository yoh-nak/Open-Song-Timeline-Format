# Offline singing 0.2 · よ → Oh · OSTF 6.0.0

[休符と息継ぎ / Breath recovery / Recuperación del aliento / 休止与换气](wind-breath.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host test](check_breath_release.py) · [Engine](continuous.py) · [Wind song](wind-song.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_breath_release.py release-demo
```

```text
wind.ostf · 48 kHz
よ / o             136320       138960      139200              146400
                    | air        | fade      | 150 ms silence    | Oh
A                   --glottal --phrase-dynamics --soft-ending
B                   A + --breath-release
```

| Voice | Rest (ms) | Final PCM A → B | Last 5 ms RMS A → B (s16) |
|---|---:|---:|---:|
| extended | 90 | 42 → 0 | 590 → 405 |
| extended | 150 | 9 → 0 | 361 → 205 |
| compact-wide | 90 | −188 → 0 | 441 → 262 |
| compact-wide | 150 | −164 → 0 | 276 → 167 |

<a id="ja"></a>
## 日本語

「風の歌」の「よ」から「Oh」までを boundary-ab.wav で聴けます。lead-ab.wav は主旋律、duet-ab.wav は二声です。各組は実効値をそろえ、A、B の順に再生します。表は音量をそろえる前の測定です。

B は休符の前の母音で、長さに応じて最後の最大60 msに息を混ぜ、末尾の最大5 msで振動をゼロにします。休符が20 ms以下なら息は加えません。休符は無音で、次の歌い出しは同一波形でした。語尾の音程編集では差分ミックスが全合成に一致し、休符を消すと主旋律を全合成して下声を再利用しました。周期成分で説明できない信号には減衰や音程変化も含まれます。自然さとリアルタイム動作は未評価です。

<a id="en"></a>
## English

Hear the transition from よ to Oh in boundary-ab.wav, the lead in lead-ab.wav and both voices in duet-ab.wav. Each plays A then B with matched RMS. The table uses samples before matching.

B mixes aspiration into up to the final 60 ms of a vowel before a rest and brings residual vibration to zero over at most 5 ms. Gaps of 20 ms or less receive no extra air. Rests stayed silent and the next onset was identical. A pitch edit matched a fresh mix after partial rendering. Removing the gap rerendered the lead and reused the backing. The one-period residual also reflects decay and pitch motion. Naturalness and real time remain untested.

<a id="es"></a>
## Español

boundary-ab.wav contiene el paso de よ a Oh, lead-ab.wav la melodía y duet-ab.wav ambas voces. Cada archivo presenta A y B con RMS igualado. La tabla usa las muestras previas al ajuste.

B mezcla aire durante los últimos 60 ms como máximo de la vocal antes de una pausa y lleva la vibración a cero en un máximo de 5 ms. En pausas de hasta 20 ms no añade aire. Los silencios y el siguiente ataque se conservaron. Tras editar la altura, la mezcla parcial coincidió con la completa. Al eliminar la pausa se regeneró la melodía y se reutilizó la segunda voz. El residuo de un período también refleja la caída del nivel y los cambios de tono. Faltan pruebas de naturalidad y tiempo real.

<a id="zh"></a>
## 简体中文

boundary-ab.wav 是「よ」到「Oh」的片段，lead-ab.wav 是主旋律，duet-ab.wav 是二重唱。各文件按均方根电平匹配，先播放 A 再播放 B。表中为匹配前的测量结果。

B 在休止前元音的最后最多 60 毫秒混入气声，并在最后最多 5 毫秒将残余振动降至零。休止不超过 20 毫秒时不增加气声。休止保持静音，下一次起声波形完全一致。修改音高后局部混音与完整合成一致。取消休止时重新合成主旋律并复用低声部。一个周期的残差也受到衰减和音高变化影响。尚未评估自然度和实时运行。
