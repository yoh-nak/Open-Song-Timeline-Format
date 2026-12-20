# OSTF 6.0.0 · offline-singing/0.2 · なみのまに、みかづきうかぶ。Mi mano te toca

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/moon.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/moon.md) [![Español](../../../../../images/nav/lang-es.svg)](moon.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/moon.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/moon.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_moon.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Register](waves.md) · [Rest](nasal-reentry.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_moon.py moon-demo
~~~

~~~text
moon.ostf + lead.json · JA/ES · 120 → 100 → 80 BPM
48 kHz · PCM 21600 + 211200 + 480 tail
な み の ま に    | 62.5 ms | み か づ き う か ぶ    | 62.5 ms | Mi ma no te to ca
        39600   67080    70080                  139080   142080
                         /m/ → /i/                       /m/ → /i/
/m/ [40,60) ms − /i/ [0,20) ms · dB · unbalanced → balanced
                      み                 Mi
extended          +0.91 → −0.35      +0.90 → −0.38
compact           +1.34 → +0.05      +1.36 → +0.05
compact-wide      −1.07 → −1.07      −1.10 → −1.10

moon.wav           base → 500 ms → revised (compact lead + compact-wide)
listen/01…04.wav   A → 500 ms → B (balanced order, equal RMS)
~~~

<a id="ja"></a>
## 日本語

先に listen 内の4組を聴き、聞こえた歌詞と自然さを responses.json に記入する。答え合わせには親フォルダーの key.json を使う。試聴結果は未記入。表は二つの補正を併用し、その連動だけを切り替えた測定。moon.wav は変更前後の二声。高い「ま」の響きを支えながら、休符後の「み」「Mi」では共鳴の上乗せを半分に抑える。compact の主旋律だけ、スコアに明記した /ɯ/ の代替 /u/ を3か所で使う。

<a id="en"></a>
## English

Listen to the four pairs in listen before opening key.json. Record heard words and naturalness in responses.json. No ratings are supplied. The table isolates the interaction with both options enabled. The WAV pairs compare both options off with both on. The score provides three explicit /ɯ/ → /u/ alternatives for the compact lead. Only the combination of --nasal-register and --nasal-reentry changes engine identity (nasalRestBalance). The existing attack weight scales the extra resonance shift from 30 Hz down to 15 Hz at A4 after these rests. Connected attacks retain full support. No new checkpoint fields, lookahead or score migration.

<a id="es"></a>
## Español

Escucha los cuatro pares de listen antes de abrir key.json. Anota las palabras y la naturalidad en responses.json. No se han recogido valoraciones. La tabla aísla la interacción entre ambos ajustes. Tras cada pausa, la resonancia adicional de /m/ se reduce a la mitad en la melodía. Solo la voz principal compact usa las tres alternativas /u/ explícitas.

<a id="zh"></a>
## 简体中文

先听 listen 中的四组音频，在 responses.json 记录听到的歌词和自然度，再打开 key.json 核对。尚未收集听感评价。表格仅比较两项处理联动前后的差异。两次休止后，主旋律 /m/ 的额外共振频率偏移减半。只有 compact 主旋律使用了三处明确指定的 /u/ 备选发音。
