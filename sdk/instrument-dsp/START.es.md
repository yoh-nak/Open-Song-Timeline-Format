# Keys 0.27.0 · Tocar un arreglo para teclado a dos partes

[English](START.en.md) · [日本語](START.ja.md) · [Español](START.es.md) · [简体中文](START.zh.md)

[Compatibilidad estable y migración en Windows x64](c-api/STABILITY.md#es) · [C ABI 1 · Compilar la DLL y procesar bloques estéreo desde C](c-api/README.md#es) · [ostf_keys_process](c-api/ostf_keys.h)

Machine-assisted · [日本語 API](README.md) · [C++17](demo.cpp) · [MIT](LICENSE)

Usa una copia nueva de esta carpeta y la consola de desarrollo x64 de Visual Studio 2022. La demo sobrescribe los WAV y los ajustes generados. Compara keys.wav y sustain.wav para oír cómo se prolongan las notas con el pedal.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 demo.cpp && demo.exe
```

Cmaj7 → Am7 → Fmaj7 → G7 · 48 kHz · PCM16 · 10 s

Tres pistas se asignan a dos partes de hasta 16 voces cada una. Tras restaurar los ajustes, vuelve a enviar los eventos. No admite GM ni GM2 y no garantiza los plazos de audio.

En 0.25.0-rc.1, la opción INSTRUMENT_KEYS_FAST_SINE calcula seis armónicos a partir del seno y el coseno de cada voz. Defínala en todas las unidades de compilación. Por defecto se usa std::sin para cada parcial. Puede haber diferencias de redondeo. Compruebe los tiempos con sus propios búferes. No se garantiza el funcionamiento en un DAW ni en tiempo real.

[C++17](minimal_host.cpp) · [A/B](compare_render.cpp) · [Windows](HOST_REALTIME.ja.md)

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE minimal_host.cpp && minimal_host.exe
```

## [StateTransfer](state_transfer.hpp) · KeysState 1

El formato, el espacio de nombres, el ID y la versión deben coincidir. Los adaptadores resuelven identificadores locales. Se verifica la lectura antes de sustituir la instancia. El tiempo real se evalúa por separado.

48 kHz · 512 → 127 frames · max ≤ 1e-6 · RMS ≤ 1e-7

[API / 日本語](STATE_TRANSFER.ja.md) · [Save](save_host.cpp) · [Restore](restore_consumer.cpp) · [Verify](verify_handoff.py) · [KeysState](handoff/keys.state) · [MIDI](handoff/keys.events)
