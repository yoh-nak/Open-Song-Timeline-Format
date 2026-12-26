<a id="keys-0260-rc1--ホスト間の設定引き継ぎ"></a>
# Keys 0.26.0-rc.1 · Ajuste de transferencia entre hosts

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![Español](../../../../images/nav/lang-es.svg)](STATE_TRANSFER.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/instrument-dsp/STATE_TRANSFER.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/instrument-dsp/STATE_TRANSFER.ja.md)


[Japanese API](../../../../../sdk/instrument-dsp/README.md) · [English](../../../../../sdk/instrument-dsp/START.en.md) · [Español](../../../../../sdk/instrument-dsp/START.es.md) · [简体中文](../../../../../sdk/instrument-dsp/START.zh.md)

<a id="契約の範囲"></a>
## Alcance del contrato

[StateTransfer](../../../../../sdk/instrument-dsp/state_transfer.hpp) es un contrato independiente para jugar la fuente de sonido de dos partes integrada de la fuente C+17 desde la cabeza en la configuración en el momento de guardar.Especificación de puntuación de la puntuación deOSTF, VST3, CLAP, estado binario de AU no será cambiado.Identificar diferentes formatos y plugins del mismo nombre.

|Identificación|El valor que esta versión acepta|
|---|---|
|Formato de intercambio|KeysState 1|
|Formato de aplicación|cpp17-source|
|namespace|org.open-song-timeline-format|
|Plugin ID pluginId|instrument.keys|
|versión|0.26.0-rc.1|
|Guardar configuración|SharedKeys 1 a 4 salida regular y 2 parte de reutilizar bandera|

El espacio de nombres de esta biblioteca es un nombre lógico.Una cadena se combina con un partido sensible a casos.No hay migración implícita al parche, las versiones oficiales y otras RC.Las versiones normales y de alta velocidad usan la misma expresión preservativa.No hay garantía de que coincida con la ronda de cálculo.

Ranuras Salvadas 17 [WriterAdapter](../../../../../sdk/instrument-dsp/save_host.cpp)período de sesiones/B [ConsumerAdapter](../../../../../sdk/instrument-dsp/restore_consumer.cpp) Sólo resuelto.Obtener la identidad de una implementación registrada.No pasar la cadena en el archivo como es, o cargarla como un camino.El receptor mantiene el original desconocido como es, y no selecciona automáticamente la fuente de sonido sustituto.

<a id="バイト表現と互換条件"></a>
## Expresión Byte y condiciones de compatibilidad

[Ejemplos](../../../../../sdk/instrument-dsp/handoff/keys.state) acepta como máximo 2304 ASCII bytes con LF y sin BOM. La primera línea contiene CRC-32/ISO-HDLC de los bytes restantes como ocho dígitos hexadecimales minúsculas. Las siguientes cinco líneas siguen el cuadro desde el formato de intercambio hasta la versión de implementación. La siguiente línea da un dígito por parte en el orden 0, 1. Un valor de 1 permite la reutilización de voz. Los datos restantes son: [SharedSetup](../../../../../sdk/instrument-dsp/shared_setup.hpp) La producción misma contiene la LF del final.CRC detecta cambios accidentales y no se puede utilizar para autenticar el remitente.

Guardar el enrutamiento, ADSR, filtros, rango de curvas, vibrato, recibir canal, portamento y reutilizar ajustes por separado de la posición de reproducción.

<a id="api-と失敗時の扱い"></a>
## API y manejo de fallos

```cpp
static Result StateTransfer::save(const SharedKeys& source, std::string& out);
static Result StateTransfer::restore(SharedKeys& live, double rate, std::string_view bytes,
                                     const Identity* installed, Confirm confirm = nullptr);
using Confirm = bool (*)(const SharedKeys&) noexcept;
```

Use un instrumento preparado en un hilo de control exclusivo o detenga el instrumento primero. Guardar y restaurar asignar cadenas y puede arrojar al fracaso de la asignación. Mantenlos fuera de los callbacks de audio. Inspeccione la instancia temporal sin retener una referencia.

```mermaid
flowchart LR
  A[原本とローカル登録情報] --> B[CRC・識別情報・版を照合]
  B --> C[別インスタンスに適用]
  C --> D[再保存した全バイトとホスト条件を照合]
  D -->|成功| E[切り替え]
  B -->|失敗| F[原本と現行音源を維持]
  C -->|失敗| F
  D -->|失敗| F
```

|Resultado|Juicio y tratamiento|
|---|---|
|Vale.|Guardar éxito o cambiar después de la confirmación|
|sin preparación|Solicitud de almacenamiento no preparada.Mantenga el destino de salida|
|pluginMissing|resultados de la solución local nullptr|
|identityMismatch|Diferentes formatos, espacios de nombres e identificaciones|
|versionMismatch|No hay intercambio, aplicación y versiones de SharedKeys|
|corruptState|Tamaño no autorizado, CRC, estructura, banderas y valores de fijación|
|invalidRate / invalidBlock|Tasa 32000 a 192000 Hz Fuera o anfitriona ejemplo longitud 1 a 512|
|applyFailed|No se pueden aplicar ajustes válidos a la tasa de destino, etc.|
|verificationFailed|Re-salvar después de la solicitud es diferente de la confirmación original, o la confirmación adicional de host es rechazada|

Primero comprueba el tamaño original y CRC.Si hay múltiples causas, devolverá la primera detección.Incluso si se puede convertir en ajustes, si la expresión byte cambia, no cambiará.Mantenga la fuente de sonido y el sonido que se está reproduciendo al fallar.

<a id="独立したオフライン試験"></a>
## Pruebas fuera de línea independientes

[Guardar el host](../../../../../sdk/instrument-dsp/save_host.cpp) 512 marcos son jugados por el renderStereo normal.[Procesos](../../../../../sdk/instrument-dsp/restore_consumer.cpp) devuelve el estado y [MIDI Event Columna](../../../../../sdk/instrument-dsp/handoff/keys.events) Lea sólo y juegue 127 marcos a la versión de alta velocidad renderCombined.Este es un consumidor independiente que incorpora la misma fuente DSP. Comparación de la salida [Python Script](../../../../../sdk/instrument-dsp/verify_handoff.py) se hará más tarde.

- KeysEventos 1 comienza con la versión, 48000 Hz y 72000 marcos. Las siguientes 20 líneas dan marco absoluto, vía cero, estado MIDI 1.0 y dos bytes de datos en decimal. Esta fijación personalizada es distinta de SMF. Ordenar posiciones iguales por pista y retener el orden de archivo dentro de cada pista.
- 48 kHz durante 1,5 segundos, interleaved estereoestereo pequeño-endian flota32, sin cabecera, 576000 bytes. No hay tiempo ni corrección de ganancia. Ambos archivos deben tener muestras finitas, pico 0.01 a 1 y error máximo por canal en la mayoría de errores 1e-6 y RMS en la mayoría 1e-7 relativo a la escala completa 1.
- Windows 11 x64 22621.4317, MSVC 2022/O2, 2026-12-20 resultados son el máximo error y error 0 en ambos lados.Peak 0.272948623.SHA-256 para ambos archivos `9afeb79270d927d68b0524fab4fab2f539535a566d970174e3c38dde79a2f376`。El WAV para la audición se convierte en PCM16 después de la comparación.

Use Visual Studio 2022 x64 Developer Prompt y Python 3.10 o superior en la raíz de una nueva copia de trabajo.La salida está sobrescrito.

```bat
mkdir producer
mkdir consumer
cl /nologo /EHsc /std:c++17 /W4 /O2 /Fe:producer\save_host.exe save_host.cpp
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:consumer\restore_consumer.exe restore_consumer.cpp
cd producer
save_host.exe
cd ..
copy /b producer\keys.state consumer\keys.state
copy /b producer\keys.events consumer\keys.events
cd consumer
restore_consumer.exe
cd ..
python verify_handoff.py
python check_rejections.py consumer\restore_consumer.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 state_tests.cpp && state_tests.exe
```

Copie el archivo handoff 2 al consumidor si quiere jugar sin ejecutar el ahorrador.[Examen denegado](../../../../../sdk/instrument-dsp/check_rejections.py) También comprueba ejemplos inválidos con los CRC recomendados.[Prueba de Estado](../../../../../sdk/instrument-dsp/state_tests.cpp) también compara el audio posterior después de un fallo.

<a id="リアルタイム試験は別判定"></a>
## Las pruebas en tiempo real se determinan por separado

[KeysHost](../../../../../sdk/instrument-dsp/host_example.hpp) Transferencia de llamadas::Resultado preparar Estado(int rate, std::size_t block, std ::string_view bytes, const Transfer::Identity* instalado, transfer::Confirm confirm=nullptr) y Transfer::Result capture(std::string bulb bytes) const en el hilo de control. Comience a restaurar estado preparado y detenga silencios inmediatamente. Discutir eventos mientras se detuvo. Capture vuelve estado preparado mientras se detuvo. Guardar cambios exclusivamente antes de parar. La posición de Playback no es restaurada.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 host_controls.cpp && host_controls.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 wasapi_host.cpp && wasapi_host.exe
wasapi_host.exe --starve
```

- [Prueba de control](../../../../../sdk/instrument-dsp/host_controls.cpp) 12 condiciones de 48/96/192 kHz × 64/127/480/512 marco sucesorio.Llama de prensa verificada, pedal, llave de nuevo acceso, silencio y reiniciar durante la parada.En la prueba del estado, confirmamos la longitud no preparada, no autorizada, el 63 en el bloque, el rechazo final y silencio, y reajuste ajustes restaurar.
- [WASAPI](../../../../../sdk/instrument-dsp/wasapi_host.cpp) comienza por guardar y restaurar una configuración dedicada de cuatro pistas, separada del material sin conexión de tres pistas.

|Número de sonidos|El examen|Mediana µs|p99 µs|Máximo µs|Excesos|Localidad en la notificación|Recargas extra|
|---:|---|---:|---:|---:|---:|---:|---:|
|8|Normal|837.90|6584.30|27609.70|1|0|1|
|32|Normal|1307.20|5720.60|11274.80|1|0|0|
|8|Detención de la oferta|531.25|1898.70|7221.90|0|1|2|
|32|Detención de la oferta|1541.45|10469.10|16239.00|4|1|5|

--starve toma alrededor de 90 ms de la oferta justo antes de esperar la notificación después de 100 bloques de suministro.Esta espera no está incluida en el tiempo de procesamiento.Detecta la cola vacía en ambas condiciones, y la cantidad residual devuelto positivamente después de retargeting.No se confirma que no es compatible con DAW comercial y otros OS.El procesamiento normal también previene horas extras.
