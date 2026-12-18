# Keys 0.24.0 · Tocar un arreglo para teclado a dos partes

[English](START.en.md) · [日本語](START.ja.md) · [Español](START.es.md) · [简体中文](START.zh.md)

Machine-assisted · [日本語 API](README.md) · [C++17](demo.cpp) · [MIT](LICENSE)

Usa una copia nueva de esta carpeta y la consola de desarrollo x64 de Visual Studio 2022. La demo sobrescribe los WAV y los ajustes generados. Compara keys.wav y sustain.wav para oír cómo se prolongan las notas con el pedal.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 demo.cpp && demo.exe
```

Cmaj7 → Am7 → Fmaj7 → G7 · 48 kHz · PCM16 · 10 s

Tres pistas se asignan a dos partes de hasta 16 voces cada una. Tras restaurar los ajustes, vuelve a enviar los eventos. No admite GM ni GM2 y no garantiza los plazos de audio.
