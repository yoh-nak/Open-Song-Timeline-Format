<a id="sdk-coverage-plan--sdk対応範囲計画"></a>
# Cobertura del SDK por operación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SDK_COVERAGE_PLAN.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SDK_COVERAGE_PLAN.md) [![Español](../../../images/nav/lang-es.svg)](SDK_COVERAGE_PLAN.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SDK_COVERAGE_PLAN.md)

[MusicXML ↔ OSTF](../../../../examples/sdk/musicxml-playback/roundtrip.md#guide.es) · Contrato estable · XML / MXL · CLI Python, 1–8 partes alineadas de 1–2 voces. Verifica notas, ligaduras, silencios, acordes de hasta ocho notas y dos estrofas.

[Reconocimiento · PDF / PNG → OSTF](../../../../sdk/features/conversion.es.md#recognition) · Candidato para revisión. Pueden cambiar el diseño y las alteraciones.

[Exportar partitura · OSTF → PDF](../../../../examples/sdk/score-pdf/README.md#es) · Contrato estable · CLI Python, ReportLab 4.4.9. A4, melodía en clave de sol, 3/4 o 4/4, 1–64 compases. Verifica páginas, posición de referencias y fin de archivo.

[DAWproject](../../../../examples/sdk/dawproject-cli.md#es) · Vista previa CLI Python. Tempo fijo, 4/4, un clip completo por pista, canal 0. Sin audio, dispositivos ni automatización.

[OSTF ↔ SVP / VSQX / VPR / USTX / VSQ / UST](../../../../examples/sdk/vocal-cli.md#guide.es) · Vista previa de CLI Python con LibreSVIP 2.9.3. Se cotejaron altura, tiempos y letra en 3 pistas y 24 notas, incluidas 12 conversiones directas entre cuatro formatos. Vista previa CLI Python, kana Shift_JIS. VSQ 3 pistas/24 notas, UST 1 pista/8 notas. Se probaron las 30 direcciones entre seis formatos con una voz. Solo archivos de confianza. Sin afinación ni prueba de reproducción en editores.

[ostf_separation_planar_v1](../sdk/source-separation/README.md#planar) · [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64, anfitrión C independiente y módulo dinámico con biblioteca compartida o estática. HPSS y pitch-comb en mono y estéreo, progreso y cancelación sin conexión. Sin pruebas en DAW ni VST3.

[separation-host/1](../../../../examples/sdk/separation-host/README.md#es) · Ejemplo C++17 sin conexión con rc.4 en Windows x64. Descarta resultados obsoletos al editar, deshacer, repetir o reabrir. Copia el clip completo. Sin pruebas en DAW.

[separation-host/2](../../../../examples/sdk/separation-host/README.md#blocks) · Ejemplo por bloques con rc.4 en Windows x64. A 8 kHz, 180 s mono y 90 s estéreo más 37 fotogramas. Archivos temporales sin conexión.

[separation-host/3](../../../../examples/sdk/separation-host/README.md#wav) · Windows x64, Python 3.12.14 y rc.4. Dos WAV PCM16 idénticos al proceso completo en 12 pruebas y ocho casos de descarte. Sin importación a DAW.

[separation-host/4](../../../../examples/sdk/separation-host/README.md#import) · Windows x64, Python 3.12.14, rc.4. Ambos métodos colocaron 70 037 fotogramas a 48 kHz en mono y estéreo. Solo en la sesión temporal.

[separation-host/5](../../../../examples/sdk/separation-host/README.md#session) · Windows x64, Python 3.12.14. Cuatro pares conservaron los WAV al mover, reabrir y guardar. Una sesión de referencia, sin DAW ni OSTFP.

[separation-host/6](../../../../examples/sdk/separation-host/README.md#set) · Windows x64, rc.4, Python 3.12.14. Bloques a 8 kHz, 12 comparaciones WAV y 8 descartes. Ambos métodos recuperaron 70 037 fotogramas a 48 kHz. Tres pares y seis pistas, lectura exacta en solapamientos y rechazo de un par dañado. Una frecuencia, sin DAW ni OSTFP.

[separation-host/7](../../../../examples/sdk/separation-host/README.md#remix) · Windows x64 rc.4, Python 3.12.14. Mezcla estéreo WAV float32 sin conexión con nivel y silencio por pista. Coincidieron los 70 140 fotogramas con bloques de 257 y 4093. Un fallo de lectura no dejó salida.

[separation-host/8](../../../../examples/sdk/separation-host/README.md#controls) · Windows x64 rc.4, Python 3.12.14. Nivel y silencio recuperados tras mover y reabrir. Ambos WAV con y sin silencio coincidieron en 70 120 fotogramas. Lectores antiguos sin /2.

[separation-host/9](../../../../examples/sdk/separation-host/README.md#history) · Windows x64 rc.4, Python 3.12.14. Edición de tres salidas. Deshacer y rehacer coincidieron en 70 116 fotogramas cada uno. Un error conservó el historial de 128 pasos en memoria.

[separation-host/10](../../../../examples/sdk/separation-host/README.md#cancel) · Windows x64 rc.4, Python 3.12.14. Mezcla de 60 s en 88 bloques. Cancelar al inicio, durante o al final no dejó WAV. Reintentos API y CLI idénticos en 70 116 fotogramas.

[separation-host/11](../../../../examples/sdk/separation-host/README.md#queue) · Windows x64 rc.4, Python 3.12.14. Un trabajador, 70 116 fotogramas idénticos. Se probaron cambios, cancelación en cola y en ejecución, conflictos y limpieza.

[separation-host/12](../../../../examples/sdk/separation-host/README.md#status) · Windows x64 rc.4, Python 3.12.14. Siete estados en 60 s de audio repetido y tareas cortas. El recuento completo no publicó el WAV. Editar antes de confirmar lo invalidó.

[separation-host/13](../../../../examples/sdk/separation-host/README.md#prepare-cancel) · Windows x64 rc.4, Python 3.12.14. Cancelación en cuatro puntos del segundo par. Se cerraron los temporales. Reintento idéntico en 70 116 fotogramas.

[separation-host/14](../../../../examples/sdk/separation-host/README.md#clip-counts) · Windows x64 rc.4, Python 3.12.14. Cuatro cancelaciones y dos errores de vínculo conservaron 1 de 2 clips verificados y cero fotogramas. Reintento 2 de 2.

[separation-host/15](../../../../examples/sdk/separation-host/README.md#failure) · Windows x64 rc.4, Python 3.12.14. Nueve fallos. Estado con fase, código e índice si se conoce, sin rutas. finish conserva la excepción original.

[separation-host/16](../../../../examples/sdk/separation-host/README.md#finish-result) · Windows x64 rc.4, Python 3.12.14. Resultados sin rutas. Conflicto real y fallos simulados de enlace y limpieza. Se conservó el WAV publicado.

[separation-host/17](../../../../examples/sdk/separation-host/README.md#submit-result) · Windows x64 rc.4, Python 3.12.14. Diez códigos de rechazo, ocho plazas y reintento. WAV idéntico a submit en 70 037 fotogramas. Fallos de E/S simulados.

[separation-host/18](../../../../examples/sdk/separation-host/README.md#queue-status) · Windows x64 rc.4, Python 3.12.14. Ocho plazas, seis categorías simultáneas y recogida fuera de orden. Las tareas acabadas ocupan plaza hasta su recogida.

[separation-host/19](../../../../examples/sdk/separation-host/README.md#cancel-queued) · Windows x64 rc.4, Python 3.12.14. Cuatro trabajos en cola cancelados. Tres WAV idénticos de 70 116 fotogramas, incluso al cambiar de tarea. Recoger libera plazas.

[separation-host/20](../../../../examples/sdk/separation-host/README.md#collect) · Windows x64 rc.4, Python 3.12.14. Consulta sin publicar. Descartar conservó el archivo externo. El WAV elegido coincidió en los 70 037 fotogramas.

[separation-host/21](../../../../examples/sdk/separation-host/README.md#preview) · Windows x64 rc.4, Python 3.12.14. Dos lecturas estéreo coincidieron con 70 140 fotogramas. Descarte y rechazo por cambio de tamaño. Sin reproducción física.

[separation-host/22](../../../../examples/sdk/separation-host/README.md#solo) · Windows x64 rc.4, Python 3.12.14. La mezcla y cuatro pistas individuales coincidieron en 70 140 fotogramas cada una. Con ganancia coincidió el WAV aislado. Sin reproducción física.

[separation-host/23](../../../../examples/sdk/separation-host/README.md#compare) · Windows x64 rc.4, Python 3.12.14. Original y pista coincidieron con sus referencias en 70 140 fotogramas para cada una de cuatro pistas. Reintento verificado. Sin reproducción.

[separation-host/24](../../../../examples/sdk/separation-host/README.md#reconstruction) · Windows x64 rc.4, Python 3.12.14. Original y pista alineados. Reconstrucción PCM16 sintética de 70 037 fotogramas por canal con HPSS mono y pitch-comb estéreo sin superar la tolerancia. No mide filtraciones.

[separation-host/25](../../../../examples/sdk/separation-host/README.md#quality) · Windows x64 rc.4, Python 3.12.14. HPSS mono sintético MIT guardado. H→P −21,03 dB, P→H −10,94 dB. Ocho picos alineados. Pérdida de 1,47–1,98 dB en 10 ms.

[separation-host/26](../../../../examples/sdk/separation-host/README.md#stereo-quality) · Windows x64 rc.4, Python 3.12.14. HPSS estéreo sintético. 16 picos alineados, canales intercambiables, lado mudo a cero. Pérdida de 1,83–4,55 dB en 10 ms.

[separation-host/27](../../../../examples/sdk/separation-host/README.md#interaction) · Windows x64 rc.4, Python 3.12.14. HPSS estéreo sintético, seis casos. Tono opuesto redujo energía de los primeros 10 ms en 0,36–2,52 dB. Picos alineados.

[separation-host/28](../../../../examples/sdk/separation-host/README.md#modes) · Windows x64 rc.4, Python 3.12.14. HPSS sintético vinculado y dos mono. Error L/R con golpes desplazados +1,83 y +0,42 dB. Sin escucha.

[separation-host/29](../../../../examples/sdk/separation-host/README.md#prepare-modes) · Windows x64 rc.4, Python 3.12.14. Un WAV estéreo a HPSS vinculado e independiente. 70 037 cuadros por pasada. Cancelación, reintento y traslado.

[separation-host/30](../../../../examples/sdk/separation-host/README.md#export-modes) · Windows x64 rc.4, Python 3.12.14. HPSS vinculado o independiente a dos WAV estéreo float. 70 037 cuadros idénticos a la vista previa. Inicios en JSON.

[separation-host/31](../../../../examples/sdk/separation-host/README.md#import-modes) · Windows x64 rc.4, Python 3.12.14. Python estándar lee pares HPSS vinculados e independientes. 70 140 cuadros con silencio. Daños y cancelación probados.

[separation-host/32](../../../../examples/sdk/separation-host/README.md#verify-modes) · Windows x64 rc.4, Python 3.12.14. HPSS independiente del SDK. Ambos modos dentro de 0,00004 en 70 037 cuadros sintéticos. Desfase derecho detectado.

[separation-host/33](../../../../examples/sdk/separation-host/README.md#verify-range) · Windows x64 rc.4, Python 3.12.14. HPSS en Python, siete selecciones por modo. Copia reutilizada, cancelación, reintento y pruebas de un fotograma.

[separation-host/34](../../../../examples/sdk/separation-host/README.md#error-spans) · Windows x64 rc.4, Python 3.12.14. HPSS sintético, percusión derecha desplazada un cuadro. Con 0,00004, 236 y 18 intervalos derechos, cero izquierdos. Reanudación exacta.

[separation-host/35](../../../../examples/sdk/separation-host/README.md#error-regions) · Windows x64 rc.4, Python 3.12.14. Navegación HPSS estéreo. Nueve cuadros alterados en cuatro regiones por modo. Picos y reanudación verificados.

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../SDK_COVERAGE_PLAN.md)

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · En el ejemplo Python --refine-harmonics, las correcciones erróneas bajaron de 16 a cero en 64 mezclas sintéticas de 80 a 200 ms. Se corrigieron los desvíos de ±25 cents en los 16 controles de decaimiento aislado.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · El ejemplo Python --refine-harmonics redujo los ajustes falsos de 16 a 0 en 32 mezclas sintéticas. En cuatro tomas de otro cantante, el error bajó en 7 de 8 casos desafinados frente a la guía sin corregir.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · El ejemplo Python añade --refine-harmonics. Bajó el error del objetivo en los 24 casos desafinados con cuatro vocales de VocalSet. La filtración del acompañamiento aumentó hasta 2,49 dB.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · El ejemplo Python steady-phase/3 acepta tonos estables con decaimiento exponencial. La corrección de +25 cents en un tono sintético de 220 Hz pasó de 6 a 12 de 12 casos. No hubo correcciones erróneas en 96 pruebas con tonos cercanos.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · El ejemplo Python usa steady-phase/2 para reducir correcciones erróneas. Al mezclar 220 Hz con 218 o 222 Hz, los cambios de una guía correcta bajaron de 30 a 0 en 48 casos.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Corrección opcional en el ejemplo Python. Con tonos de 220 y 277 Hz bajó el error a ±25 y ±50 cents. El golpe residual mantuvo el 95,83 % del pico en el fotograma 72000. Las cuatro vocales de VocalSet a +25 cents no cambiaron. Sin seguimiento continuo ni identificación instrumental.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [Source Separation 2026.12.20-rc.3 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3). Tres particiones coincidieron en clientes C estático y dinámico en Windows x64. Cuatro muestras de VocalSet. Pasan unísonos y armónicos. Sin validación por instrumento, otro sistema ni DAW.

[Resultados de separación](../sdk/source-separation/README.md#separation-result) · HPSS y pistas por instrumento tienen capacidades distintas. En Windows x64 se verificaron clientes C dinámico y estático, 44 bloques, fallos parciales y entrega o descarte de WAV y JSON en Python. No hay métodos por instrumento disponibles ni evaluados.


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)


> Se conserva el registro original de mediciones. Los enlaces llevan a los procedimientos y condiciones de prueba en cada idioma.

[Dividir un silencio antes del compás actual](../../../../sdk/multi-rests/README.md#split-playhead) · Divida el silencio al inicio del compás en reproducción. Cada lado debe conservar al menos dos compases. 0.25.0-rc.1 · ZIP de la vista previa pública descargado y verificado en ambos extremos de cada compás en las dos pasadas. Una parte y visitas fijas. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Mostrar el compás en reproducción](../../../../sdk/multi-rests/README.md#reveal-playhead) · Abra el compás actual de un silencio guardado. Los tramos de dos o más compases siguen agrupados. 0.23.0-rc.1 · Candidato. Una parte y visitas fijas. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Seguir un silencio de varios compases](../../../../sdk/multi-rests/README.md#rest-playhead) · Localice el compás actual dentro de un silencio guardado a partir del tick de reproducción. [0.22.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.22.0-rc.1) · Versión preliminar pública. Una parte y visitas fijas. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Localizar notas en reproducción](../../../../sdk/multi-rests/README.md#playhead) · Identifique el compás, el pentagrama y el fragmento de cada nota ligada que suena en una voz. [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · Versión preliminar pública. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Consultar notas repetidas](../../../../sdk/multi-rests/README.md#phrase-visits) · Localice cada aparición de las notas de una voz en la reproducción mediante los identificadores de nota y de visita. 0.18.0-rc.1 · Candidato. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Transportar una frase](../../../../sdk/multi-rests/README.md#transpose-phrase) · Transporte los acordes y las notas siguientes de una voz por semitonos. Conserve las ligaduras de prolongación, los matices, las demás voces y la armadura. [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · Versión preliminar pública. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Estirar o comprimir una frase](../../../../sdk/multi-rests/README.md#stretch-phrase) · Ajuste las duraciones y los intervalos de tiempo sin mover el inicio de la selección. Se rechazan los ticks fraccionarios. 0.16.0-rc.1 · Candidato. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Borrar una frase](../../../../sdk/multi-rests/README.md#delete-phrase) · Borre un acorde y notas posteriores de una voz sin desplazar los compases ni las demás voces. Puede agrupar los compases vacíos en silencios de varios compases. 0.15.0-rc.1 · Candidato. Una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Mover una frase](../../../../sdk/multi-rests/README.md#move-phrase) · Candidato 0.14.0-rc.1. Desplace un acorde y la nota siguiente incluso sobre su posición anterior. Se conservan los identificadores, la separación y la voz inferior. Las ligaduras de prolongación se recalculan en las barras de compás. (Python SDK 1.1.27, Windows x64 CLI)

[Copiar una frase](../../../../sdk/multi-rests/README.md#phrase) · Candidato 0.13.0-rc.1. El ejemplo con el SDK de Python 1.1.27 copia una tríada y una nota posterior conservando el silencio inicial y la separación. El bajo se mantiene. Si hay una nota en el intervalo de destino de la misma voz, se rechaza toda la operación. Sin prueba en una DAW.

[Copiar una nota o un acorde](../../../../sdk/multi-rests/README.md#copy) · [versión preliminar pública 0.12.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.12.0-rc.1). El ejemplo con el SDK de Python 1.1.27 copia una tríada sobre una barra de compás con tres ligaduras de prolongación. Las notas originales, el bajo y la dinámica se mantienen en su lugar. Sin prueba en una DAW.

[Mover una nota o un acorde](../../../../sdk/multi-rests/README.md#move) · [versión preliminar pública 0.11.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.11.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, al mover la tríada superior sobre una barra de compás, las tres notas reciben ligaduras de prolongación. El bajo queda en su sitio y los dos compases siguientes siguen agrupados. Sin prueba en una DAW.

[Asignar alturas individuales a un acorde](../../../../sdk/multi-rests/README.md#revoice) · [versión preliminar pública 0.10.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.10.0-rc.1). El ejemplo con el SDK de Python 1.1.27 mantiene mi en do–mi–sol y cambia do por la y sol por fa en una operación. Las ligaduras y la dinámica conservan su vínculo con cada nota aunque cambie el orden de las alturas. Sin prueba en una DAW.

[Transportar notas seleccionadas de un acorde](../../../../sdk/multi-rests/README.md#transpose-tones) · [versión preliminar pública 0.9.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.9.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, subir mi y sol tres semitonos a la vez transforma do–mi–sol en do–sol–la♯. Se conservan las ligaduras, la dinámica y el silencio de varios compases que sigue. Sin prueba en una DAW.

[Eliminar varias notas de un acorde](../../../../sdk/multi-rests/README.md#delete-tones) · [versión preliminar pública 0.8.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.8.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, al borrar mi y sol a la vez se conservan las ligaduras y la dinámica de do. Al borrar todas las notas del acorde, indique un rango para agrupar los compases en silencio en todas las voces. Sin prueba en una DAW.

[Añadir una nota al acorde](../../../../sdk/multi-rests/README.md#add-tone) · [versión preliminar pública 0.7.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.7.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, al añadir fa♯ a un re que cruza la barra de compás, ambas notas quedan ligadas en la misma voz y pentagrama. Se conserva el silencio de varios compases que sigue. Sin prueba en una DAW.

[Transportar un acorde y cambiar su duración](../../../../sdk/multi-rests/README.md#chord) · [versión preliminar pública 0.6.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.6.0-rc.1). En el ejemplo con el SDK de Python 1.1.27, seleccione mi para subir do–mi–sol dos semitonos y prolongar el acorde hasta el compás siguiente. Re, fa♯ y la reciben una ligadura cada uno. Se conservan la voz inferior y el silencio de tres compases. Sin prueba en una DAW.

[Desplegar por Source Tick y modificar una nota](../../../../sdk/multi-rests/README.md#change) · [versión preliminar pública 0.5.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.5.0-rc.1). La herramienta independiente despliega los compases agrupados que toca la selección. El ejemplo con el SDK de Python 1.1.27 cambia la altura y la duración sin mover el inicio. Al prolongar la voz inferior se añade una ligadura de prolongación y quedan dos compases agrupados. Sin prueba en una DAW.

[Reagrupar y borrar](../../../../sdk/multi-rests/README.md#delete) · 0.4.0-rc.1. Con el SDK 1.1.27 quedaron dos grupos de dos compases alrededor de la voz restante. Al borrar la última nota se agruparon cinco compases. Deshacer restauró el original. Sin prueba en DAW. [GitHub · multi-rests-v0.4.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.4.0-rc.1) · [ZIP · 36,277 B](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/multi-rests-v0.4.0-rc.1/multi-rests-0.4.0-rc.1-58fd33e55901.zip)

[Abrir compases e insertar una nota](../../../../sdk/multi-rests/README.md#entry) · 0.3.0-rc.1. Apertura independiente y ejemplo con SDK 1.1.27. Una nota ligada dejó grupos de tres y dos compases. Deshacer recuperó el original. Sin prueba en DAW.

[Edición de silencios 0.2.0-rc.1](../../../../sdk/multi-rests/README.md#edit) · Versión preliminar independiente. Selección, cambio de rango, eliminación y deshacer en dos voces y 11 compases. Cuatro operaciones coincidieron byte a byte con el SDK 1.1.27. Sin prueba en DAW.

[Multi-rests 0.1.0-rc.1](../../../../sdk/multi-rests/README.md#api) · Independent Python and JSON CLI preview for one part. Four groups across 11 measures matched released SDK 1.1.27. OSTF and MusicXML display comparisons report lost ranges and symbol style. Fixture-only round trip, no DAW coverage. [GitHub · multi-rests-v0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.1.0-rc.1) · [ZIP · 18,999 B](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/multi-rests-v0.1.0-rc.1/multi-rests-0.1.0-rc.1-68d9dd36aa3a.zip)

[HPSS 2026.12.20-rc.1](../sdk/source-separation/README.md) · The C ABI and two roles are unchanged. Windows x64 shared and static consumers matched 44 blocks. On four VocalSet vowel excerpts, leakage into percussion fell by 2.46–7.60 dB. No DAW or blind listening test.

[Pitch boundary listening pairs](../sdk/portable-dsp/README.md#pitch-listen) · Windows Python example with four additional singers and a local CSV rating page. Eight pairs matched the measured records after isolated extraction. No human ratings or DAW claims. The existing frame diagrams still apply because the edit and clock are unchanged.

[Single staff CLI](../sdk/score-layout/README.md) · Independent P5 geometry preview. [PDF study](../examples/sdk/score-recognition/README.md) verifies page-relative recognition after translation and scaling. No new SDK exports. Existing review diagrams still apply.

2026-12-20 · develop ebb224a6c · OSTF 6.0.0 offline-singing/0.2 [trio vibrato](../../../../examples/sdk/offline-singing/trio_vibrato.py) tests all three pitch correlations, two assignments, unchanged lead and middle-only partial/full equality. Example host only. Listening, external engines, realtime and conversion untested. Next measure simultaneous consonants and attacks.

2026-12-20 · develop 14d24bed6 · OSTF 6.0.0 offline-singing/0.2 [phrase phase](../../../../examples/sdk/offline-singing/check_phrase_phase.py) tests phrase-specific offsets in a staggered duet, singer swaps, replay and an unchanged earlier phrase after a partial edit. Optional example. Listening, realtime, conversion and external engines untested. Next assess three simultaneous voices.

2026-12-20 · develop d314e66b8 · OSTF 6.0.0 offline-singing/0.2 [staggered vibrato](../../../../examples/sdk/offline-singing/check_staggered_vibrato.py) selects one lower phase for overlapping sustained vowels with independent onset clocks. Aligned regression and edited replay passed with both assignments. Host example only. Listening, external engines, conversion and realtime untested. Next compare phrase-specific offsets.

2026-12-20 · develop 65f4ed679 · OSTF 6.0.0 offline-singing/0.2 [duet phase selection](../../../../examples/sdk/offline-singing/duet_vibrato.py) covers two aligned automatic vibrato windows, explicit control guards, swapped profiles and pinned lower phase during partial edits. Host example only. Listening, staggered gates, conversion, realtime and external engines untested. Next examine partially overlapping vowels.

2026-12-20 · develop f0508d8c9 · OSTF 6.0.0 offline-singing/0.2 [phrase v8](../examples/sdk/offline-singing/phrase-v8.md) bundles optional example controls. Two 36-note lines, Japanese/French IPA choices, swapped profiles, partial lead and reused lower voice matched fresh rendering. Listening, realtime, conversion and external engines untested. Next measure sustained-note variation.

2026-12-20 · develop 9b115df02 · OSTF 6.0.0 offline-singing/0.2 [portamento balance](../../../../examples/sdk/offline-singing/check_portamento_balance.py) covers 12 reduced boundary steps, 75 ms control, unchanged phases and 60 ms checkpoint replay with both assignments. Optional example. Listening, realtime, external engines and conversion untested. Next combine vowel controls across longer phrases and edits.

2026-12-20 · develop 95e5fc141 · OSTF 6.0.0 offline-singing/0.2 [vowel portamento](../../../../examples/sdk/offline-singing/check_vowel_portamento.py) measures seven gates, ascending and descending pitch, curve protection, replay and matched duet mixes. Optional example. Six of twelve affected level steps increased. Next examine the lower voice. Listening, external engines, conversion and realtime untested.

2026-12-20 · develop 6b1f406d4 · OSTF 6.0.0 offline-singing/0.2 [linked nuclei](../../../../examples/sdk/offline-singing/check_linked_nuclei.py) compares consecutive short vowels with sustained references. Two profiles, both voices, replay and matched A/B mixes at 12+12 ms. Optional example only. Listening, realtime, conversion and external engines untested. Next measure 60–150 ms connected vowels.

2026-12-20 · develop c044fb855 · OSTF 6.0.0 offline-singing/0.2 [brief nucleus](../../../../examples/sdk/offline-singing/check_brief_nucleus.py) covers a 12 ms vowel crash, optional preservation of early /e/, spectral distance and replay for a Japanese/Spanish duet. Example only. Intelligibility, external engines, conversion and realtime untested. Next measure consecutive short vowels.

2026-12-20 · develop 3a4810685 · OSTF 6.0.0 offline-singing/0.2 [vowel rise](../../../../examples/sdk/offline-singing/check_vowel_rise.py) measures 20 vowel joins across two assignments. Eight peak rises decreased with unchanged surrounding PCM, replay and partial/full equality. Optional example. Listening, external engines, conversion and realtime untested. Next examine short vowel contrast.

2026-12-20 · develop 4ad8b8e92 · OSTF 6.0.0 offline-singing/0.2 [plain z](../../../../examples/sdk/offline-singing/check_plain_z.py) tests short uncurved joins within one octave, six automatic vibrato probes, replay and adding a curve with partial/full equality in two assignments. Optional example. Listening, external engines, conversion and realtime untested. Next measure voiced joins and levels across the phrase.

2026-12-20 · develop 0a5ded132 · OSTF 6.0.0 offline-singing/0.2 [early z](../../../../examples/sdk/offline-singing/check_early_z.py) tests optional anticipation into an authored bend, both singer assignments, checkpoint replay, partial/full PCM equality and protection of the preceding curve. Example only. Listening, external engines, conversion and realtime untested. Next measure uncurved note pairs.

2026-12-20 · develop 9b13fb137 · OSTF 6.0.0 offline-singing/0.2 [short z](../../../../examples/sdk/offline-singing/check_short_z.py) covers the former 36 ms cutoff, two assignments, 25 ms gate, partial/full and checkpoint replay. A one-frame consonant still leaves a large pitch jump. Example only. Listening, conversion, realtime and external engines untested. Next evaluate anticipation from uncurved vowels.

2026-12-20 · develop c91d1a5b5 · OSTF 6.0.0 offline-singing/0.2 [z into a bend](../../../../examples/sdk/offline-singing/check_z_curve.py) checked both singer assignments, exact partial lead and reused harmony vs full render, minimal Japanese replay and source/PCM pitch probes. Optional example only. Listening, external engines, conversion and realtime untested. Next examine short z near 36 ms.

2026-12-20 · develop 24e108c3d · OSTF 6.0.0 offline-singing/0.2 [short hold between bends](../../../../examples/sdk/offline-singing/check_bend_onset.py) corrects explicit vibrato onset depth. Both profiles passed split replay. The edit rendered the entire lead and reused the lower stem. No SDK or schema changes. Listening, conversion, external engines and realtime untested. Next verify partial lead replay on a longer phrase.

2026-12-20 · develop a6a9437ac · OSTF 6.0.0 offline-singing/0.2 [vibrato onset](../../../../examples/sdk/offline-singing/check_vibrato_onset.py) checked two singer assignments, early pitch variation, curve and zero-depth identity, split sustain and partial/full equivalence. Optional example only. Listening, conversion, realtime and external engines untested. Next check a joined sustain immediately after an authored bend.

2026-12-20 · develop 01f9167b4 · OSTF 6.0.0 offline-singing/0.2 [vibrato depth](../../../../examples/sdk/offline-singing/check_vibrato_depth.py) verified reduced pitch excursions, zero-depth phrase descent, curve bypass, singer swaps, split-note and partial/full identity. Example only. Listening, conversion, realtime and external engines untested. Next inspect pitch during the transition into vibrato.

2026-12-20 · develop 17200af9f · OSTF 6.0.0 offline-singing/0.2 [blind phase comparison](../../../../examples/sdk/offline-singing/blind_phase.py) measures interval variation for three settings in two singer assignments. Verified six comparisons and two identical controls with no listener responses. Browser playback, realtime and third-party engines untested. Example only. Next evaluate independent vibrato depth.

2026-12-20 · develop 711a3cfd2 · OSTF 6.0.0 offline-singing/0.2 [optional vibrato phase](../../../../examples/sdk/offline-singing/check_vibrato_phase.py) checked singer swaps, split and single vowel identity, checkpoint replay, curve bypass and partial/full renders. Example only. No listening, conversion, realtime or third-party tests. Next measure the interval between parts across phase choices.

2026-12-20 · develop 8ad846fa5 · OSTF 6.0.0 offline-singing/0.2 [optional z entry](../../../../examples/sdk/offline-singing/check_z_entry.py) checks vowel and consonant resume, partial/full identity, 4–12 kHz power and unchanged release in both assignments. Example only. Listening, conversion, realtime and external engines untested. Next check the held /i/ into final /k/.

2026-12-20 · develop 58750e3fd · OSTF 6.0.0 offline-singing/0.2 [optional z opening](../../../../examples/sdk/offline-singing/check_z_opening.py) checked /yzi/ and /uzi/ on both parts, 4–12 kHz power, glottal phase, unchanged /i/, checkpoint and partial/full identity. Example only. Listening, conversion, realtime and third-party engines untested. Next examine the preceding vowel closure.

2026-12-20 · develop dcf0fa451 · OSTF 6.0.0 offline-singing/0.2 [phrase v7](../examples/sdk/offline-singing/phrase-v7.md) combines existing example options. Japanese/French two-voice renders checked singer swaps, explicit lossy IPA choices, tempo bend, expanded settings and edited partial/full identity. No SDK or schema change. Listening, conversion, realtime and third-party engines untested. Next measure /my/ and /mu/ into /zik/.

2026-12-20 · develop 6df5156cc · OSTF 6.0.0 offline-singing/0.2 [descending /no/ revision 2](../../../../examples/sdk/offline-singing/check_descending_no.py) compares damping and pressure in two transitions across two assignments. Full PCM agrees with the short probes through 20 ms after release. Partial/full and upper voice identity checked. Optional example only. Listening, realtime and other engines untested. Next check combined settings on independent mixed lyrics.

2026-12-20 · develop dbb2e5bb2 · OSTF 6.0.0 offline-singing/0.2 [descending /no/](../../../../examples/sdk/offline-singing/check_descending_no.py) tests two lower-voice closures, swapped profiles, unchanged upper PCM, explicit curve bypass and partial/full identity. Optional Python example only. No SDK or schema changes. Listening, other engines and realtime remain untested. Next measure early /i/ → /no/ phase drift.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Wide descending m](../examples/sdk/offline-singing/phrase-v6.md) — Optional resonance damping during high descents into open vowels. /ma/ の位相差と音量変化を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Blind high-register phrases](../examples/sdk/offline-singing/blind-ni.md) — Six treatment pairs and two identical controls, scored separately. 日西二声の試聴ページと回答集計を検証。聴感評価は未実施。仕様、SDK API、音声処理の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni range](../examples/sdk/offline-singing/phrase-v6.md) — Optional singer-dependent resonance ceiling and nasal onset smoothing. 高い「に」の音量推移と倍音を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni balance](../examples/sdk/offline-singing/phrase-v6.md) — Optional singer-dependent H3 control with versioned internal resume state. 高い「に」の第3倍音を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni transition](../examples/sdk/offline-singing/phrase-v6.md) — Optional resonator handoff across nasal and vowel checkpoints. 高い「に」の倍音と再開波形を確認。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High n](../examples/sdk/offline-singing/phrase-v6.md) — Optional fundamental support during high /n/ closures, with paired mi and ni probes. 高音の鼻音を比較。音高感と聞き取りは未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pre-note m](../examples/sdk/offline-singing/phrase-v6.md) — Optional nasal resonance support with measured harmonic ratios and matched duet excerpts. /m/ の閉鎖中の響きを調整。聞き取りやすさは未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Balanced breath](../examples/sdk/offline-singing/phrase-v6.md) — Optional release attenuation relative to each sustained vowel. Measured two singer assignments and four pitch targets. 長母音の語尾を実測レベルで調整。聴感未評価。SDK API、既定値、仕様の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Unequal duet endings](../examples/sdk/offline-singing/phrase-v6.md) — Compared offline-mix/1 and /2 on the same score with both singer assignments. 声部別の余韻とミックスの整列を検証。聴感未評価。SDK API、既定値、仕様の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Terminal breath](../examples/sdk/offline-singing/phrase-v6.md) — Optional earlier voicing decay on held final vowels. Measured /o/ with both assignments and two keys. 曲末の声と息の減衰を調整。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Timed vibrato](../examples/sdk/offline-singing/phrase-v6.md) — Optional duration-dependent entrance with phase recovery before release. Checked both assignments, written pitch curves, fixed vibrato rate and incremental output. 長音の揺れ始めを調整。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Held detail preview](../examples/sdk/offline-singing/held-unison.md) — Optional frequency-dependent blend evaluated on eight saved duets. Four smoother attacks with slightly less cancellation recovery. 長音の試聴版で声部の倍音配分を調整。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Held unison preview](../examples/sdk/offline-singing/held-unison.md) — Rebalance long unbent vowels releasing into silence, keeping both stems and the default mix. Verified eight duets and one incremental edit. 長いユニゾンの試聴用処理。声部の比率は変化。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Rising /e/ to /i/](../examples/sdk/offline-singing/phrase-v6.md) — Optional gain carried across the vowel boundary with a distinct checkpoint format. Both fixed and sliding peak steps fell in the transposed duet set. 高音への移行を調整し、後続子音と下声部のPCM保持を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Transposed duets](../examples/sdk/offline-singing/phrase-v6.md) — Optional upper-register /i/ timing. Six lead entries showed smaller sliding rises but a higher maximum at the fixed vowel boundary. 全音符を3〜5半音移調し、歌手交換と高音域の発音を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short high /i/](../examples/sdk/offline-singing/phrase-v6.md) — Optional earlier resonance with --close-support. Checked Japanese and Spanish entries in both singer assignments, including the following consonant and resumed PCM. 高音の短い /i/ の冒頭を補強。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Combined phrase example](../examples/sdk/offline-singing/phrase-v6.md) — Japanese/Spanish duet with nasal, vowel and stop controls, five tempos and two singer assignments. Worker exceptions preserve unsupported event IDs. 日西混在の二重唱で先行子音と差分合成を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Duration-aware vowel recovery](../examples/sdk/offline-singing/phrase-v5.md) — The example's optional voicedrise/2 reduced late level steps versus /1 on a duet. Added a short OSTF score with 50, 60 and 75 ms vowels. 短音の末尾と声部同期を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Voiced rise](../examples/sdk/offline-singing/phrase-v5.md) — Optional short-aspiration envelope. In 16 duet entries the first step shrank while subsequent changes grew. Verified phase, timing and incremental output. 例示エンジンで息から母音への音量変化を調整。聴感は未評価。仕様とSDK APIは変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pre-note stops](../examples/sdk/offline-singing/phrase-v5.md) — Optional vowel decay before /p t k/. Verified /t/ in a Japanese/French duet, /p k/ by substitution, unchanged burst PCM and matching incremental output. 例示エンジンのみ。破裂音の直前で減衰を調整し、歌手交換と途中再開を確認。聴感未評価。仕様とSDK APIは変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal measurement correction](../examples/sdk/offline-singing/phrase-v5.md) — Four example checks now compare local PCM estimates with the phase increment ending on the same frame. Remeasured all four suites, with unchanged WAVs and improvement decisions. 参照位置を1フレーム訂正し比較表を更新。合成器、仕様、SDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Open vowel bridge](../examples/sdk/offline-singing/phrase-v5.md) — Example engine gain across descending /o/ to /a/. Verified both assignments, authored pitch, filtered air residual and restart parity. No SDK or specification change. 気流ノイズを除いた再合成との差は独立した息の音声ではない。聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Open vowel release](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine only. Verified descending /o/ to /a/ across Spanish and Japanese units with a linear incoming curve, two assignments, unchanged phase and noise sequence and checkpoint parity. No API or format change. 声帯音源の息の比率を測定。自然さ、外部製品、リアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Long nasal descents](../examples/sdk/offline-singing/phrase-v5.md) — Example engine only. Measured a modified 70 → 60 score in two assignments and internal 40–90 ms controls. Verified pulse and excitation identity and restart parity. No API or specification change. 長い下行の鼻音を検証。言語全般の聴感やリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Timed nasal crossing](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine, 19 internal pitch pairs per singer plus unchanged controls and two original score assignments. No SDK API or specification change. 62.5 ms の鼻音で38条件を比較。70 → 60 の冒頭に誤差増加あり。聴感、リアルタイム動作は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal crossing](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine damping for a descending /n/. Two assignments, two words, one descending interval. Verified unchanged excitation, lower PCM pitch discrepancy over each sampled segment, resume and partial/full parity. No API or specification change. 鼻音前半の局所的な差と聴感は引き続き評価対象。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal slope](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine timing within pre-note nasals. Verified /n/ rising five and falling seven semitones, unchanged clocks, phase at vowel onset and partial/full parity. No SDK API or specification changes. 鼻音内の局所音程推定と声帯パルスは完全には一致せず、聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Optional no arrival](../examples/sdk/offline-singing/phrase-v5.md) — Two assignments on a Japanese/Spanish fixture, shared lookahead, oscillator phase, 20 vowel restarts and partial/full parity verified. No SDK API or specification changes. 混在スコアで /no/ の音量を実測。鼻音途中の音程推定と聴感評価は未完了。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Optional ma arrival](../examples/sdk/offline-singing/phrase-v5.md) — Engine example only. Verified two assignments, unchanged oscillator phase, restart and partial/full parity, pitch-curve and namespace exclusions. No public SDK or specification changes. 同一音符内の /ma/ を検証。多言語全般の聴感、リアルタイム動作、外部製品の互換性は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Adaptive release](../examples/sdk/offline-singing/phrase-v5.md) — Measured the optional duet preview on /no/ and /mi/ before /m/. Verified fixed versus adaptive gain, unchanged following phones and partial/full parity. No SDK or specification changes. 二声の試聴例で母音末尾の上昇を測定。聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [linked unison](../examples/sdk/offline-singing/phrase-v5.md) — Optional 48 kHz mono two-stem preview after a 1–2880 frame rest. Tested aligned /no/ and /mi/ pickups in both assignments, silence, cancellation, pitch, curve, timing and namespace exclusions and partial/full parity. No SDK API or format changes. 歌い出しの音量を実測。自然さ、多言語全般、外部エンジン、リアルタイム動作は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Sustained duet level / 二声の長音](../examples/sdk/offline-singing/phrase-v5.md).
The optional --sustain-level preview uses verified aligned stems and emits a separate WAV and sustain-level-preview/1 JSON report. check_sustain_level.py verifies moderate cancellation compensation and bypasses deep nulls, written bends and mismatches. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Lip opening / 唇の開き](../examples/sdk/offline-singing/phrase-v5.md).
Optional --mi-arrival adds 4224 frames of lookahead at 48 kHz and a versioned checkpoint byte. check_mi_arrival.py verifies the Spanish /m i/ transition and Japanese control, two singer assignments, vowel resume and pitch edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal pickup pitch / 休符後の鼻音の音程](../examples/sdk/offline-singing/phrase-v5.md).
Optional --pickup-slide uses the example engine's existing checkpoint slide field across short rests between identified phrases. check_pickup_slide.py verifies two Spanish syllables in a bilingual duet, local pitch estimates, checkpoint resume and edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short phrase gaps / 短い休符](../examples/sdk/offline-singing/phrase-v5.md).
Optional --close-phrases in the example engine scales the pre-rest release while keeping written silence. check_close_phrases.py checks two nasal pickups in a bilingual duet, zero-gap and 60 ms boundaries, singer swaps and pitch edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Sustains and releases / 長音と語尾](../examples/sdk/offline-singing/phrase-v5.md).
Optional example --phrase-v5 combines articulation controls with graded vibrato and dynamics for separate vowels. check_phrase_v5.py verifies duration continuity on a mid-song gate, authored linear pitch, local PCM periodicity, two singer assignments and edit reuse. No SDK or format declaration change. Listening, tied vibrato and real time remain outside this check.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short tap timing / 弾き音の時刻編集](../examples/sdk/offline-singing/phrase-v4.md).
Example --tap-arrival now ramps from 28 to 34 ms and coordinates with --tap-approach. check_tap_span.py verifies timing edits with full lead replacement, pitch-only edits with suffix replacement, and unchanged lower-stem reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Tap arrivals / 弾き音後の母音](../examples/sdk/offline-singing/phrase-v4.md).
The optional --tap-arrival example adds 3552 frames of lookahead at 48 kHz and versions its checkpoint state separately. check_tap_arrival.py verifies Spanish and Japanese vowel resumes, two assignments and edit reuse. No format or SDK declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Rising /e i/ / 上行する連続母音](../examples/sdk/offline-singing/phrase-v4.md).
Optional example --ei-level shares the incoming /i/ checkpoint slot with --curved-oi-level. check_me_ire.py verifies level changes, onset resume, phase, two singer assignments and edit reuse on one Spanish/Japanese score. No SDK or format declaration change. Intelligibility and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Adjacent front vowels / 連続する前舌母音](../examples/sdk/offline-singing/phrase-v4.md).
Example --clarify-e now declares at least 320 ms lookahead and uses harmonic support for short uncurved /e/ unless followed directly by /i/. check_front_vowels.py compares spelling へ, pronunciation え and IPA /e/ in two singer assignments. Reverse /e i/ coverage is internal PCM regression only. No SDK or format declaration change. Listening remains open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Vowel contrast / 母音の響き](../examples/sdk/offline-singing/phrase-v4.md).
Optional example --clarify-e in continuous.py. check_vowel_contrast.py measures a single /ne/ context per stem against 20 other vowels with two singer assignments and verifies early and later edit modes. Five-band distance is a signal measurement. Listening and intelligibility remain open. No SDK declaration or format change.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pitch approach / 目標音への移行](../examples/sdk/offline-singing/phrase-v4.md).
The optional example now balances gentle nonzero entries, fading out at 60 cents absolute initial offset. The --scoop fixture checks two singer assignments, phase and local PCM periodicity around the score pitch. This is neither octave detection nor a listening assessment. No schema or SDK API change.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Post-s pitch bends / 子音後の音程変化](../examples/sdk/offline-singing/phrase-v4.md).
Example-only --bent-s-attack uses the first 40 ms of linear bends starting at zero cents. Verified opposite 30-cent excursions in two voice assignments, pre-roll PCM, phase, alignment and edited reuse with check_bent_s_attack.py. No SDK declaration or format change. Listening, general language coverage and real time remain open.

### 2026-12-20 · [Post-s vowel onset / 摩擦音後の母音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 53c236abd. check_s_attack_balance.py verified smaller peak 5 ms changes across four bilingual stems, two mixes and both recovery previews. Eighty internal pitch probes were measured separately. The optional pass excludes authored bends. Phase, resume and edited reuse checks passed. No SDK or format change. Listening pending.

### 2026-12-20 · [Unison crossfades / ユニゾン補正の両端](../examples/sdk/offline-singing/unison-recovery.md)

OSTF 6.0.0 offline-singing/0.2 preview example only, develop 68e5afa8e. Full check_unison_recovery.py and --verify passed. Independent entry and exit shapes reduced seven of eight maximum 5 ms level changes with one unchanged. Central PCM and consonants stayed exact. No SDK or format change. Listening pending.

### 2026-12-20 · [Unison recovery / ユニゾン相殺](../examples/sdk/offline-singing/unison-recovery.md)

OSTF 6.0.0 offline-singing/0.2 preview example only, develop 782acbb44. check_unison_recovery.py --verify and the CLI ran on existing verified bilingual renders. Four matched vowel interiors had reduced cancellation. Consonants, source PCM and the original mix stayed exact. The preview changes local voice weights. No SDK or format change. Listening pending.

### 2026-12-20 · [Nasal release into /a/ / 母音直前の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 17b2d26a8. check_ma_release.py verified smaller peak 5 ms changes in four bilingual stems, and 17 of 32 internal probes with 15 unchanged. Phase, checkpoint and edited reuse checks passed. No SDK or format change. Listening pending.

### 2026-12-20 · [Mid-register /n/ / 中音域の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 9632764c7. Optional --nasal-body records a resonance weight in +nbody/1. check_mano.py verified four bilingual stems, exchanged profiles, phase preservation, checkpoint resumes and edited reuse. Internal pitch probes are separate from host evidence. No SDK or format change. Listening pending.

### 2026-12-20 · [Descending /n/ in bilingual phrases / 混在歌詞の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 10327eb41. check_phrase_v4.py verified four smaller nasal level ranges relative to v3 with falling-n and curve options. Two profile assignments retained exact lead glottal phase and lower PCM. Resume and edited reuse checks passed. No SDK or format change. Listening and intelligibility pending.

### 2026-12-20 · [Unequal /o i/ gates / 異なる母音長](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 0d8b73146. check_unequal_oi.py verified tempo boundaries, six smaller sustained-vowel reversals and six smaller neighboring-vowel dips. Sixteen controls retained exact PCM and checkpoints. check_oi_handoff.py verified host reuse. check_long_oi.py reproduces the historical versions. Listening pending. No SDK or format change.

### 2026-12-20 · [Longer /i/ support / 長めの母音](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 4a46b4745. check_long_oi.py measured smaller dips in 30 upper cases with a slight increase in maximum overshoot. Four controls retained exact PCM and checkpoints. check_oi_handoff.py verified lower stems and host reuse. Engine ID changed, checkpoint layout retained. Listening pending. No SDK or format change.

### 2026-12-20 · [Upper /o i/ transition / 上声の母音接続](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 1b926f6ad. Optional --curved-oi-level uses a distinct +oilevel/1 checkpoint. check_oi_handoff.py matrix and edit cases ran separately. Seven upper dips decreased. All 12 lower stems remained exact. Partial reuse and full fallback agreed with fresh renders. No SDK or format change. Listening pending.

### 2026-12-20 · [Curved /o/ before /i/](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 2a657d809. check_curved_o.py compared 24 cases across two profiles. Four lower voice dips decreased, 20 unchanged. All six changed stems resumed exactly from both vowels. check_rising_curves.py isolates the earlier pitch comparison. No SDK or format change. Listening pending.

### 2026-12-20 · [Short rises / 短い上行](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 922b3cdb6. check_rising_curves.py verified the optional vowelarrival2 engine on two profiles and two voices, 24 short rises and eight unchanged 100 ms controls. Matched duet comparisons and exact suffix checks at 62.5 ms passed. The worst local RMS dip increased slightly. Listening pending. No SDK or format change.

### 2026-12-20 · [Connected vowels / 母音と指定音程](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop f8b6577ad. check_connected_lines.py verified four descending arrivals into linear pitch curves, explicit ja/es IPA, two aligned profiles and swapped routing, anticipatory consonants, tempo changes and partial versus fresh PCM. The measured maximum oscillator step fell below 0.21 cents/sample. No SDK or format change. Listening, rising intervals and real-time use remain open.

[Short vowel level / 短い母音の終端音量](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortoi2 example. Smaller second-half RMS drops in 13 cases, three non-dropping gates and eight controls unchanged. No SDK, default or protocol change. Listening pending.

[Short /o/ before /i/ · 語中の短い「お」](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortOI example. Sixteen 8–14 ms gates, exact surrounding PCM and checkpoints, eight unchanged controls. No SDK, default or wire change. Listening pending.

[Unequal vowels / 長さの異なる母音](../examples/sdk/offline-singing/phrase-v3.md) · Optional quickcore2. Measured 32 unequal joins, 16 controls and 16 resumes. Existing /s/ release adapts within 6 ms. No default, SDK or protocol change. Listening pending.

[Short vowel nucleus / 短い母音の響き](../examples/sdk/offline-singing/phrase-v3.md) · Optional quickVowelCore in phrase-v3. Sixteen shorter /ne/ examples closer to aligned 160 ms reference, four 60 ms controls unchanged. No SDK, protocol or default change. Listening pending.

[Short vowel pitch / 短音の滑音](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortslide2 example. Checked 20 vowel pairs at 25–60 ms and four 62.5 ms controls. Sixteen resumes matched. No SDK, protocol or default change. Listening pending.

[Brief descents / 短い母音の下行](../examples/sdk/offline-singing/phrase-v3.md) · Optional slide and level controls. Verified fifth and octave pitch trajectories through a tempo change, 100 ms controls and 16 resumes. No SDK, protocol or default change. Listening pending.

[Rising vowel / 低声上行](../examples/sdk/offline-singing/phrase-v3.md) · Optional vowellevel4 example. Twelve low-part approaches through one octave reached pitch and resumed exactly. Six smaller envelope steps, six unchanged. No SDK, default or protocol change. Listening pending.

[Vowel level / 母音の音量変化](../examples/sdk/offline-singing/phrase-v3.md) · Optional vowellevel3 example. Smaller maximum envelope steps than prior v3 on 24 e-o transitions. Two rising low cases still exceed v2. No SDK, default or protocol change. Listening pending.

[Connected vowel pitch / 連続母音のレガート](../examples/sdk/offline-singing/phrase-v3.md) · Optional phrase-v3 example bundle, equivalent to explicit options. Checked 24 rising/falling joins and resumes. Four e-o level steps increased. No SDK, wire or default change. Listening pending.

[Direct vowels / 連続母音](../examples/sdk/offline-singing/bilingual-gaps.md) · Optional briefgap2 example. Verified two voices and profiles across six gap lengths and 16 resumes at 10 ms. No SDK, wire or default change. Listening pending.

[Breath noise / 語尾の息](../examples/sdk/offline-singing/rest-e.md) · Optional clearreste3 engine example. Ten comparisons covering MIDI 51–53 at 84 BPM and MIDI 52 at 75/92 BPM. Phase and resume verified, perceptual quality unassessed. SDK and wire unchanged.

[Low /e/ · 低音の語尾](../examples/sdk/offline-singing/rest-e.md) · Optional clearreste2 example, MIDI 52 at three tempos on two voices. Five smaller harmonic rebounds and one larger rebound. Phase and resumed suffix checked. No SDK or wire change. Listening pending.

[Pre-rest /e/ · 休符前の長い /e/](../examples/sdk/offline-singing/rest-e.md) · Optional offline-singing/0.2 engine example. Measured harmonic balance and exact phase and resume behavior on two MIDI 62 stems. No format, SDK, default or adapter change. Perception, external engines and real-time use unverified.

[Sustained accents / 長音のアクセント](../examples/sdk/offline-singing/accent-host.md) · Optional host example. Duration-shaped accents preserve the last 260 ms of vowels longer than 445 ms. Tested 12 endings, s16 peak limits and strength edits. No SDK, wire, converter or format change. Listening, third-party engines and real-time behavior unverified.

[Whole-note accent host / 歌唱アクセント](../examples/sdk/offline-singing/accent-host.md) · Separate offline-singing/0.2 example. Explicit intensity and one timed vowel required. Dry input and source hashes tracked separately. Standard projection still rejects techniques. Two local engines checked for timing, only continuous for bilingual singing. No SDK, conversion or format changes. Listening and real-time operation unverified.

[Phrase vowel levels / 母音の強弱](../examples/sdk/offline-singing/phrase-level.md) · offline-singing/0.2 optional example `--phrase-level`. Two tempo maps, swapped singers, 168 Japanese/Spanish vowel gates and a partial mix verified. The level reference is specific to the example. No SDK, default, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Nasal cycles / 鼻音の発声周期](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `-nasalcurve5-restpitch/1` scales short descending level adjustments by accumulated cycles. Verified 5–30 ms gates, 17 phase variations, 12 renderer transpositions and a lower-voice partial edit. Listening, third-party engines and real-time behavior unverified. No SDK, format or converter change.

[Brief nasal leaps / 短い鼻音の跳躍](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `-nasalcurve4-restpitch/1`. Tested 5–30 ms /m/ in two directions. Pitch followed the written slope, 10 and 15 ms descending levels were moderated. The 5 ms half-gate level rise remains. No SDK, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Connected nasal leaps / 鼻音を挟む跳躍](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `--nasal-curve` preserves both pitch endpoints above an octave for the tested 30 ms nasal. Two directions, 1200/1201/1460 cents, explicit Japanese mapping and partial render checked. No public SDK, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Pre-note nasal pitch / 休符後の先行鼻音](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `--nasal-curve` now keeps the receiving note's initial offset after silence. Tested /m/ with 50 and 200 ms rests and explicit Japanese substitution. Fresh /n/ tested only in the renderer. No SDK, format or converter changes. Listening, third-party engines and real-time operation unverified.

[Bent /mɯ/ and short gates / 短音とピッチカーブ](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional `-nasalcore3/1` example. Verified two native routes, linear arrivals over 20–200 ms notes and an edited mix. No public SDK, converter, format or default changes. Listening, mapped bends, third-party engines and real-time operation unverified.

[Nasal onset energy / 鼻音後の音量](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional `-nasalcore2/1` example, same checkpoint layout. Compared MIDI 69–81 on three routes, A4/D5 resume checked. Harmonic differences measured, perceptual distinction unverified. No public API, converter, format or default changes. Third-party engines and real-time behavior untested.

[High vowels after /m/ · 「む」の立ち上がり](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional example engine state suffix `+nasal-core/1`. A4 and D5, three singer routes, exact vowel resume. H3/H2 contrast decreased slightly. Listening, external engines and real-time rendering unverified. No public SDK, format, default or conversion changes.

[Japanese /ɯ/ release / 日本語の語尾](../examples/sdk/offline-singing/close-tail.md) · offline-singing/0.2 example extension. D5 native release, strict diagnostic, explicit Japanese approximation, route swap and fresh vs reused mix checked. Updated optional engine identity for profiles supporting /ɯ/. No SDK, format, converter or default changes. Listening, third-party engines and real-time behavior unverified.

[High vowel endings / 高音の語尾](../examples/sdk/offline-singing/close-tail.md) · Optional offline-singing/0.2 example. Four D5 releases changed, 20 controls identical. Tested Spanish /u/, not Japanese /ɯ/. No public SDK, default, converter or format changes. Listening, external engines and real-time operation unverified.

[Terminal vibrato / 曲末のビブラート](../examples/sdk/offline-singing/smooth-cadence.md) · Optional offline-singing/0.2 example. Eight terminal /a/ stems, four descending pitch estimates each. Authored pitch curve and incremental PCM verified. No changes to SDK, defaults, converters or format. Perceptual quality, other engines and real-time use unverified.

[Breath before rests / 休符前の息遣い](../examples/sdk/offline-singing/breath-tail.md) · Optional offline-singing/0.2 renderer control. Eight slow pre-rest releases had smaller final level drops, increased air excitation energy and identical glottal phase. Partial lead edit matched fresh. No SDK, default, converter or specification changes. Listening and real-time operation unverified.

[Falling no / 下行する「の」](../examples/sdk/offline-singing/falling-no.md) · Optional offline-singing/0.2 control on top of phrase-v2. Four descending intervals changed and the first-line rise stayed above v1. Unchanged lead and slow PCM, lower edit matched fresh. No SDK, bundle default, converter or specification changes. Listening and real-time operation unverified.

[Three bilingual lines / 3行の混在歌唱](../examples/sdk/offline-singing/phrase-v2.md) · Optional offline-singing/0.2 renderer bundle. Two tempo maps and two route assignments, 12 matched comparisons. Fast lower-voice /n/ entry improved numerically while its internal rise steepened. No SDK, default, format or converter change. Listening, external engines and real-time operation unverified.

[Rising no / 上行する「の」](../examples/sdk/offline-singing/linked-no.md) · Optional offline-singing/0.2 example renderer. Four two-voice cases separated glide and level control. Early full and late incremental lead edits matched fresh output. No SDK, default, converter or format changes. Listening, other engines and real-time operation unverified.

[Lip closure in ma / 「ま」の強弱](../examples/sdk/offline-singing/ma-contrast.md) · Optional offline-singing/0.2 example renderer control. Eight Japanese/Spanish stems verified for unchanged vowel PCM, timing and glottal phase. One incremental lower-voice edit matched fresh output. No default, SDK, converter or format changes. Listening, external engines and real-time processing unverified.

[Shared frication / 摩擦音での接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example. Eight sample-identical /s/ transitions in 16 bilingual cases. Six flagged phone intervals remain. No changes to public SDK, format, converters or default rendering. Listening, external engines and real-time behavior unverified.

[Before release / 破裂前の接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example. Tested /t/ with both profile assignments, 8 transitions in 16 cases. Eight nasal controls retained their whole previews. This supersedes the earlier untested /t/ note for the new closure mode only. SDK, score contracts, defaults and converters unchanged. No external timing, listening or real-time claim.

[Stop transition / 無声破裂音での接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example preview only. Three p/k transitions at 48 kHz, nine unchanged whole-take previews. No remaining flagged intervals in this fixture. No SDK, format, default rendering or converter changes. Listening, /t/ and real-time behavior unverified.

[Harmony transitions / 和声との移行](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 preview guards harmony and pitch curves. Twelve phase/interval cases at 48 kHz left four flagged phone intervals. Incremental edit matched fresh PCM. No public SDK, specification, converter or default synthesis change. Listening and real-time behavior unverified.

[Whole-take phase selection / フレーズ単位の位相選択](../examples/sdk/offline-singing/short-unison.md) · Optional short unison preview chooses among supplied receipts. Seven deliberately offset examples verified. No SDK, format, default rendering or real-time change. Listening pending.

[Short unison / 短いユニゾン](../examples/sdk/offline-singing/short-unison.md) · Optional two-stem preview limits constructive overlap on matching short vowels. Cancellation is reported only. No SDK, format or real-time change. Intelligibility untested.

[Brief /h/ / 短い息](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `--brief-h` changes pressure rise inside short IPA /h/ events. Verified two profiles and 24 entries with exact vowel resume. No intelligibility, real-time or SDK coverage claim.

[Fast phrases / 速い歌詞](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-longair3` decouples gain from shortened aspiration. 24 fast voice renders compared with the option disabled. All vowel resumes matched. No format, SDK or real-time change. Listening pending.

[Onsets by phase / 位相別の発音](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-longair2` balances the first 30 ms of qualifying vowels. Verified 32 phase pairs and 16 direct IPA probes. No SDK, format, real-time or language coverage change. Listening pending.

[Aspirated entries / 息から母音へ](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `--long-air-blend`. Seven of eight /ha, ho/ entries showed smaller peak RMS steps. One lower part worsened. No SDK, real-time or format change. Listening pending.

[Release trajectory / 語尾全体](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare4`. Measured 26 overlapping windows per matched clip, including an edited mixed-language duet. No SDK, format, conversion or real-time change. Listening pending.

[Air and harmonics / 息と倍音](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare3` adjusts mid-register closure timing. Tested periodic, gated and continuous air at MIDI 57 and partial edit at 56. No SDK, format or conversion changes. Listening pending.

[Pulse phase / 声帯の位相](../examples/sdk/offline-singing/first-hearing.md) · Five held /e/ cases at MIDI 55–57 and four pulse offsets. Spectral step decreased in 36/60 comparisons. No synthesis, SDK or format change. Listening pending.

[Middle register / 中間音域](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare2` filters terminal air. 22 suffix pairs include 4 bypass checks and 5 larger spectral changes. No SDK or format changes. Listening pending.

[Held final /e/ / 長い /e/ の音色](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example flag `--clear-final-e`. Two profiles × two parts verified for spectral balance and checkpoint replay. No SDK, format, conversion or real-time change. Listening pending.

[Release air isolation / 語尾の息の分離](../examples/sdk/offline-singing/first-hearing.md) · Offline example only. Three /i/ probes separate periodic source motion, open-phase noise and terminal air. Normal WAV pairs unchanged. No listening verdict or SDK contract change.

[Release pitch audit / 語尾の音程測定](../examples/sdk/offline-singing/first-hearing.md) · OSTF 6.0.0 offline-singing/0.2 example only. Lag and phase trends differ for three of ten matched /i/ pairs. No listening, language or real-time claims. SDK and format unchanged.

[Held release rates](../examples/sdk/offline-singing/first-hearing.md) at 44773de83 covers offline-singing/0.2 control sweeps and 10 PCM rate probes. Two full-depth PCM cases showed larger rebounds. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next compare independent pitch estimates after `check_release_rates.py held rates-next`.

[Held vowel releases](../examples/sdk/offline-singing/first-hearing.md) at e435f548c covers optional offline-singing/0.2 falling endings, 12 stems, exact resumes and partial duet rendering. No public API or format change. Listening, external engines and real-time use remain unverified. Next vary exit phases after `check_held_release.py held-next`.

[Stereo preview](../examples/sdk/offline-singing/first-hearing.md) at 6a9b116da covers optional post-mix stereo PCM in offline-singing/0.2 examples, 522240 exact fold-down frames and 28 nasal transitions. Engine output remains mono. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next inspect longer phrase dynamics after `check_stereo_preview.py sung-n stereo-next`.

[Sung /n/](../examples/sdk/offline-singing/first-hearing.md) at faf91035e covers 28 /n/ gates in offline-singing/0.2 previews, 11 adjusted /ni/ entries and regression checks on /m/. Lower steps decreased, mono 5 ms steps stayed unchanged. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next compare mono and stereo after `check_sung_n.py sung-n-next`.

[Shared nasal focus](../examples/sdk/offline-singing/first-hearing.md) at 76ced49f9 covers offline-singing/0.2 monitor mixes for 11 /m/ releases and byte-identical conventional previews for 16 pairs. Only synthetic gates covered /n/. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next render /n/ controls after `check_nasal_focus.py harmony nasal-next`.

[Optional lead focus](../examples/sdk/offline-singing/first-hearing.md) at 2a114e432 covers offline-singing/0.2 monitor mixes, 16 aligned pairs, 21 attenuated vowels and 91 untouched vowels. No SDK or format changes. Some onset steps increase. Listening, external engines and real-time use remain unverified. Next inspect nasal onset steps after `check_lead_focus.py harmony focus-next`.

[Thirds and fifths](../examples/sdk/offline-singing/first-hearing.md) at 5124f65d2 covers offline-singing/0.2 aligned 3/4/7-semitone pairs with per-vowel guards, 112 interval estimates and exact partial editing. No SDK or specification change. Listening, arbitrary harmonies, external engines and real-time use remain unverified. Next inspect relative vowel levels after `check_thirds_fifths.py harmony-next`.

[Octave vowel bands](../examples/sdk/offline-singing/first-hearing.md) at a83fbf3b6 covers offline-singing/0.2 phase refinement with three equal-power band probes, 16 paired phrases, 112 vowels and exact partial editing. No SDK or format change. Listening, arbitrary harmony, external engines and real-time use remain unverified. Next compare non-octave intervals separately after `check_octave_contour.py hearing-contour octave-next`.

[Octave preview](../examples/sdk/offline-singing/first-hearing.md) at 6c444425b covers offline-singing/0.2 aligned octave receipts without pitch curves. Verified 16 pairs, lower pulse phase selection, rejection of mismatched scores and exact partial mix. No SDK or format change. Listening, arbitrary harmonies, external engines and real-time use remain unverified. Next inspect spectral balance after `check_octave_contour.py hearing-contour octave-next`.

[Optional phrase contour](../examples/sdk/offline-singing/first-hearing.md) at bfd622d61 covers offline-singing/0.2 example PCM, 16 leads, 112 center windows, written bends, exact resumes and partial duet rendering. No SDK or specification change. Listening, external engines and real-time use are unverified. Next measure lower parts and summed releases with `first_hearing.py --phrase-contour hearing-next`.

[Vowel rise after /s/](../examples/sdk/offline-singing/first-hearing.md) at 6a4566cdd covers offline-singing/0.2 example rendering, five window widths on two /se/ entries, 50 vowel/pitch probes and exact resumes. No public API or specification changes. Listening, external engines and real-time use remain unverified. Next measure pitch trajectories on the same eight scores from `first_hearing.py hearing-next`.

[Resonances before vowel onset](../examples/sdk/offline-singing/first-hearing.md) at 89dbf9f9f covers offline-singing/0.2 example PCM. Six of eight /s/ transitions had a smaller maximum 5 ms step. Two /se/ transitions stayed unchanged. Exact resumes and edited duet verified. No public API or specification change. Listening, external engines and real-time use unverified. Next inspect phrase 2 after `check_s_tract.py hearing-next tract-next`.

[Vowel entry comparison](../examples/sdk/offline-singing/first-hearing.md) at 3693d1fb8 covers offline-singing/0.2 example PCM, 112 Japanese/Spanish joins, four exact resumes and one byte-identical partial duet edit. No public API or format change. Human listening, external engines and real-time performance remain unverified. Next inspect residual /s/ steps with `check_air_onset.py hearing-next comparison-next`.

[First-hearing transcription](../examples/sdk/offline-singing/first-hearing.md) at 1419032bc covers two counterbalanced offline-singing/0.2 forms, 16 level-matched leads and separate first and replay answers. PCM and simulated control checks passed. Real browser playback, human intelligibility and naturalness unverified. No SDK or format change. Next measure transitions after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/first_hearing.py hearing-next`.

[Blind expression study](../examples/sdk/offline-singing/blind-expression.md) at b6d0af6e0 covers eight offline-singing/0.2 example pairs with separate preference, paired naturalness and transcription fields. PCM, template syntax and decoding checked. No listener ratings or browser playback verification. No SDK or format change. Next prepare distinct lyrics for first-hearing trials after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/blind_expression.py study-next`.

[Terminal vowel breath](../examples/sdk/offline-singing/breath-release.md) at 5956de019 covers optional --final-breath in the offline-singing/0.2 example. Two profiles, two voices, six vowel lengths, padded silence, resume and edited mix checked. No SDK or format change. Listening and real-time use unverified. Next prepare randomized listening comparisons from `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_breath.py final-next`.

[Falling /n/ in a bilingual duet](../examples/sdk/offline-singing/wave-release.md) at 46ac6c03b covers optional --falling-n in the offline-singing/0.2 example. Two lead profiles, 54 excerpts, tempo change, singer switch, resume and pitch edit verified. Listening, real-time use and broader language coverage unverified. No SDK or format change. Next examine repeated me and the ending after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_falling_n.py falling-n-next`.

[Repeated duet inflection](../examples/sdk/offline-singing/repeated-s.md) at 8d47b6eb6 covers optional --s-inflection in the offline-singing/0.2 example. Two voices, two synthetic profiles, six notes, two rests, tempo change, resume and pitch edit verified. Pitch estimates search near the written period. Listening and real-time operation unverified. No SDK or format change. Next test mixed-language lines after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_s_inflection.py sa-se-next`.

[Brief vowel entries after s](../examples/sdk/offline-singing/s-onset-level.md) at 591b9d345 cover --brief-s with --s-onset-level in the offline-singing/0.2 example. 135 excerpt checks, silence, resumed PCM and an edited mix passed. Listening and real-time use unverified. No SDK or format change. Next compare repeated syllables across a phrase after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_s_onset.py brief-entry-next`.

[Brief /s/ and /z/](../examples/sdk/offline-singing/fricative-z.md) at 05b217944 covers optional --brief-s in the offline-singing/0.2 example. Three profiles, three pitches, seven durations, resume and incremental mix checked. No SDK or specification change. Listening and real-time use remain unverified. Next compare different following vowels and rests after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_s.py brief-s-next`.

[Register and friction](../examples/sdk/offline-singing/wind-song.md) at b90a972e2 covers optional --z-balance in the offline-singing/0.2 example. Three profiles, 48 transpositions, bilingual PCM outside both /z/ intervals, resume and edited mix checked. No SDK or specification change. Listening and real-time use unverified. Next compare /s/ and /z/ on matched notes after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_z_balance.py z-register-next`.

The [brief voiced z level example](../examples/sdk/offline-singing/wind-song.md) at 394629e0d checks PCM descriptors and oscillator pitch in 63 cases. Level range narrowed in 15 cases and the other 48 buffers were unchanged. No SDK or format change. Listening and real-time use remain unverified. Next compare nearby registers after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py brief-z-next`.

[Short /z/ comparison](../examples/sdk/offline-singing/wind-song.md) at ae3eb4c1b covers 63 oscillator trajectories and matched bilingual audio in offline-singing/0.2. Full interval level range rose in the 46.875 ms case. Listening and real-time use remain unverified. No SDK or specification change. Next trace that interval with `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py short-z-next`.

In the [offline-singing/0.2 example](../examples/sdk/offline-singing/wind-song.md) at 24a79693f, joint gain after the first 6 ms of /z/ reduces mean range relative to glide alone across six descents per profile. Target MIDI 62, anticipation 75 ms. No SDK or specification change. Listening pending. Next vary both parameters after running `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py wide-z-next`.

The [wide z comparison](../examples/sdk/offline-singing/wind-song.md) on develop at c494a0e4d covers optional 13–18 semitone descents in the offline-singing/0.2 example. All 18 onset steps decreased, while the mean level range across the consonant increased in each profile. Pitch source, friction band, resume and edited mixes checked. Listening, other engines and real-time use remain unverified. No SDK or format change. Next, repeat `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py wide-z-demo` to evaluate the level trough.

The [rounded vowel level example](../examples/sdk/offline-singing/wind-song.md) on develop at 96a4b9c9b adds optional --rounded-level to continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_rounded_level.py passed across three lead profiles. Six pitches on each native profile retained over 95% of the original /y/ to /u/ harmonic distance. Compact uses an explicit approximation. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rounded_level.py rounded-demo` and measure the following /z/ onset.

The [bilingual descent](../examples/sdk/offline-singing/wind-song.md) at develop cec7d5fbe adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_wind_fall.py and check_falling_nasals.py passed. Mean maximum 2 ms onset changes fell from 2.476 to 1.552 dB on extended and 2.376 to 1.290 dB on compact. The following /y/ remains weak. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wind_fall.py wind-fall-demo` and compare /y/ and /u/ at the same pitch.

The [descending nasal comparison](../examples/sdk/offline-singing/mixed-nasal.md) at develop 0f48ceeab adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_falling_nasals.py, check_bent_closure.py and check_nasal_support.py passed. Mean whole /m/ range fell from 13.045 to 10.130 dB on extended and 11.452 to 8.692 dB on compact. Onset range rose by up to 0.55 dB. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_falling_nasals.py fall-demo` and vary /m/ duration in longer lyrics.

The [pitch curve and nasal example](../examples/sdk/offline-singing/mixed-nasal.md) at develop 39ecade8c adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_bent_closure.py, check_nasal_curve.py and check_upper_n.py passed. Mean largest 2 ms onset change fell from 2.276 to 1.527 dB on extended and 1.557 to 1.060 dB on compact. Whole nasal range rose up to 0.037 dB in individual cases. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_bent_closure.py bend-demo` and measure departing bends before descending /m/ and /n/.

The [high n comparison](../examples/sdk/offline-singing/mixed-nasal.md) at develop aaf30bc4b adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_upper_n.py and check_brief_closure.py passed. The whole nasal range at MIDI 78 fell from 7.274 to 3.182 dB on extended and 9.077 to 3.670 dB on compact. Compact /e/ at MIDI 80 increased by 0.34 dB. Listening, external products and real-time use are untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_upper_n.py upper-demo` and check bends and unequal intervals.

The [mixed nasal example](../examples/sdk/offline-singing/mixed-nasal.md) at develop b73cead45 adjusts continuous.py for OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_brief_closure.py passed with a 120 to 100 BPM change. Mean RMS ranges fell from 1.944 to 1.491 dB on extended and 1.513 to 0.856 dB on compact with explicit IPA mapping. Individual increases reached 0.179 dB. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_closure.py closure-demo` and vary the register before nasal entries.

The [unequal pitch interval example](../examples/sdk/offline-singing/rounded-line.md) on develop at 658e28ea4 adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_back_exit.py, check_back_arrival.py and check_back_step.py passed. Mean exit range fell from 2.450 to 1.606 dB on compact-wide and 2.804 to 1.729 dB on extended. Two individual ranges increased. Harmonic comparisons do not establish intelligibility. External products and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_exit.py exit-demo` and check short vowels before consonants in mixed lyrics.

The [descending i/u example](../examples/sdk/offline-singing/rounded-line.md) on develop at d8aa35f35 adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_back_arrival.py and check_back_step.py passed. The full lead-in reduced the entry range from 3.908 to 1.282 dB on compact-wide and 2.011 to 1.033 dB on extended with short-vowel controls enabled. Exit range increased by up to 0.420 dB in the sweep. Listening, external products and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_arrival.py arrival-demo` and measure unequal intervals around /u/.

The [moving i/u example](../examples/sdk/offline-singing/rounded-line.md) on develop at ef730d2d8 extends continuous.py in offline-singing/0.2 for OSTF 6.0.0. No SDK or format change. check_back_step.py, check_back_join.py and check_front_step.py passed. Mean boundary ranges fell from 5.510 to 2.929 dB (extended) and 5.004 to 2.380 dB (compact-wide). Pitch probes, checkpoint resume and partial mix equality passed. Listening, external engines and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_step.py back-step-demo` and measure individual increases in context.

The [high i/u transition example](../examples/sdk/offline-singing/rounded-line.md) on develop at 46dcf7075 covers examples/sdk/offline-singing/continuous.py backjoin (OSTF 6.0.0, offline-singing/0.2). check_back_join.py and check_rounded_line.py verified level, pitch, control cases, resumed PCM and edited mix equality. No SDK or format changes. Listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_join.py back-demo and compare unequal pitches.

The [brief high pitch steps](../examples/sdk/offline-singing/rounded-line.md) on develop at 54c19a25e cover examples/sdk/offline-singing/continuous.py frontslide (OSTF 6.0.0, offline-singing/0.2). check_front_step.py and separate bypass probes verified level, pitch, controls, exact resume and edited mixes. No SDK or format changes. Listening, external and live use remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_front_step.py step-demo and measure transitions into /u/.

The [high front vowel example](../examples/sdk/offline-singing/rounded-line.md) on develop at 53148de04 covers examples/sdk/offline-singing/continuous.py briefjoin (OSTF 6.0.0, offline-singing/0.2). check_front_join.py and check_rounded_line.py passed for level, pitch, resumed PCM and edited mix. No SDK or format change. Listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_front_join.py front-demo and compare unequal pitches.

The [rounded line](../examples/sdk/offline-singing/rounded-line.md) on develop at 87a55d777 tests examples/sdk/offline-singing/mixed_entries.py --line compact-wide and continuous.py briefcore (OSTF 6.0.0, offline-singing/0.2). check_rounded_line.py and the direct CLI verified three close vowels, resumed PCM, chorus reuse and edited mixes. No SDK or format changes. Tone, listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rounded_line.py demo and measure high-vowel pitch and level transitions.

The [mapped vowel line](../examples/sdk/offline-singing/mixed-entries.md) on develop at ae02af6b6 covers examples/sdk/offline-singing/mixed_entries.py --line (OSTF 6.0.0, offline-singing/0.2). check_mapped_line.py switch and edit checks, separate short probes, both CLI routes and check_mixed_entries.py passed. No SDK or format changes. Compact retains an approximate vowel. Listening, tone, third-party and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_mapped_line.py demo and compare direct rounded vowel support.

The [eight-note line](../examples/sdk/offline-singing/vowel-level.md) on develop at f5037fb55 covers examples/sdk/offline-singing/continuous.py vowellevel2 (OSTF 6.0.0, offline-singing/0.2). check_vowel_line.py verified seven transitions across two profiles, pitch probes, exact resume and edited mix equality. No SDK or format changes. Listening, third-party engines and real-time operation remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_vowel_line.py line-demo and inspect pitch changes where approximations share a vowel.

The [voicing level example](../examples/sdk/offline-singing/rest-entry.md) on develop at ee8a7c6ec covers examples/sdk/offline-singing/continuous.py --rest-entry-level (OSTF 6.0.0, offline-singing/0.2). The 15 check_rest_entry_level.py cases, edited mixes and separate check_curve passed. Additional offline lookahead is 105 ms. No SDK or format changes. Listening, third-party engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_entry_level.py level-demo and compare longer phrases across vowels.

The [rest edge example](../examples/sdk/offline-singing/short-rest.md) on develop at 2b4bdb13b covers examples/sdk/offline-singing/continuous.py shortrest2 (OSTF 6.0.0, offline-singing/0.2). Both check_rest_edge.py sweeps and check_edit(240) ran separately. Silence, next onset, resume and mix equality were verified. Japanese phrase probes ran in memory due to low disk space. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_edge.py edge-demo and inspect post-rest attack levels.

The [pre-rest fall example](../examples/sdk/offline-singing/reattack-core.md) on develop at 86e80b760 covers examples/sdk/offline-singing/continuous.py repeatcore6 (OSTF 6.0.0, offline-singing/0.2). check_rest_fall.py verified rest silence, unchanged following PCM and fresh mix equality after timing and pitch edits. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_fall.py rest-demo and inspect short-gap releases and onsets.

The [short fall example](../examples/sdk/offline-singing/reattack-core.md) on develop at bc70d3cd0 tests examples/sdk/offline-singing/continuous.py repeatcore5 (OSTF 6.0.0, offline-singing/0.2). check_short_fall.py verified early peak reduction in both profiles, unchanged onset and release, exact resume and edited mixes. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_short_fall.py fall-demo and compare pre-rest gates.

The [one-sided slide example](../examples/sdk/offline-singing/reattack-core.md) on develop at d9b420039 covers examples/sdk/offline-singing/continuous.py repeatcore4 (OSTF 6.0.0, offline-singing/0.2). check_single_slide.py and check_reattack_core.py verified central pitch, exact resume and edited mixes. No SDK or format changes. Listening, external and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_single_slide.py slide-demo and inspect boundary levels.

The [equal-pitch example](../examples/sdk/offline-singing/unison-core.md) on develop at 41e3c8df4 tests the optional repeatcore3 renderer in examples/sdk/offline-singing/continuous.py (OSTF 6.0.0, offline-singing/0.2). check_unison_core.py and check_reattack_core.py passed for harmonic variation, resumed PCM and edited mixes. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_unison_core.py unison-demo and vary just one interval.

The [middle vowel comparison](../examples/sdk/offline-singing/reattack-core.md) on develop at bc025cd6e updates the OSTF 6.0.0 offline-singing/0.2 reference engine identity to repeatcore2 for the optional reattack treatment. Five probes measured harmonic and level variation in extended. Compact output was unchanged. Both profiles passed resume and incremental checks. No SDK or format change. Listening, vowel discrimination, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_core.py core-demo` with PYTHONPATH=sdk/python/src and vary vowel duration and register.

The [middle syllable example](../examples/sdk/offline-singing/reattack-core.md) on develop at 1d8872b7f reserves pitch between two marked slides in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified five central pitch probes, four exact resumes and two partial edits. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_core.py core-demo` with PYTHONPATH=sdk/python/src and compare middle vowel levels and contrast.

The [short syllable example](../examples/sdk/offline-singing/brief-reattack.md) on develop at 76dc0a8a4 adds an optional +brief-reattack/1 checkpoint extension to the OSTF 6.0.0 offline-singing/0.2 reference engine. Two singers verified unequal vowel durations, four resumes and two incremental edits. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_brief_reattack.py brief-demo` with PYTHONPATH=sdk/python/src and check three consecutive syllables.

The [close-vowel singer comparison](../examples/sdk/offline-singing/close-reattack.md) on develop at 8cf42b97e retains marked attacks across distinct close vowels in the OSTF 6.0.0 offline-singing/0.2 reference engine. Extended and compact verified fifths both ways, IPA decisions, score timing and four exact resumes. No SDK or format change. Listening, pronunciation accuracy, automatic readings, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_close_reattack.py singer-demo` with PYTHONPATH=sdk/python/src and examine short mixed-language syllables.

The [slide landing example](../examples/sdk/offline-singing/slide-landing.md) on develop at c66b2bdcd trims local vowel peaks in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified octave levels, pitch and resume parity and unaffected fifths. No SDK or format change. Listening, pronunciation, other singers, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_slide_landing.py landing-demo` with PYTHONPATH=sdk/python/src and compare native and approximated vowels in memory.

The [wide slide example](../examples/sdk/offline-singing/wide-reentry.md) on develop at bbbecf90a scales explicit reentry duration in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified fifths and octaves both ways, four exact resumes and three unchanged intervals in memory. No SDK or format change. Listening, pronunciation, other singers, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_wide_reentry.py wide-demo` with PYTHONPATH=sdk/python/src and examine level changes on wide descents.

The [sliding reattack example](../examples/sdk/offline-singing/reattack-slide-support.md) on develop at 6b7796d35 combines explicit slides and close-vowel support in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified two semitone directions, exact resumes and partial parity. No SDK or format change. Listening, pronunciation, other intervals, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_reattack_slide_support.py slide-demo` with PYTHONPATH=sdk/python/src and probe larger intervals in memory.

The [mapped vowel example](../examples/sdk/offline-singing/reattack-support.md) on develop at b253a9650 preserves close-vowel resonance under marked attacks in the OSTF 6.0.0 offline-singing/0.2 reference engine. The five-language IPA fixture verifies compact and extended switching, four explicit approximations, vibrato reset, three resumes and partial parity. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_support.py mapped-demo` with PYTHONPATH=sdk/python/src and probe explicit slides across unequal pitches.

The [short hold example](../examples/sdk/offline-singing/curve-vibrato-exit.md) on develop at c6492ab39 scales vibrato before matching bends in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified a 250 ms Japanese vowel, split and resume parity and full lead regeneration with lower reuse. Compact also covered the 600 ms boundary. No SDK or format change. Listening, other languages, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_curve_vibrato_exit.py exit-demo` with PYTHONPATH=sdk/python/src and compare mixed-language phrases.

The [vibrato entry example](../examples/sdk/offline-singing/curve-vibrato-entry.md) on develop at 7509dfc21 counts connected vowel time after a bend in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified pitch probes, explicit flat curves, reattack and mismatch guards and checkpoint resumes. An extended final-point edit verified partial parity separately. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_curve_vibrato_entry.py vibrato-demo` with PYTHONPATH=sdk/python/src and check short holds before bends.

The [curve swell example](../examples/sdk/offline-singing/curve-swell.md) on develop at 043419f3f shares phrase dynamics across matching bends in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified pitch probes, a deliberate semitone jump, checkpoint resumes and partial parity. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_curve_swell.py curve-demo` with PYTHONPATH=sdk/python/src and compare plain-to-curve transitions.

The [sustained vowel example](../examples/sdk/offline-singing/swell-voice.md) on develop at 73cc626df links pulse closure to existing phrase dynamics in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified one versus three notes, both checkpoint resumes and partial parity across a tempo change. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_swell_voice.py swell-demo` with PYTHONPATH=sdk/python/src and examine holds with authored pitch curves.

The [soft voice example](../examples/sdk/offline-singing/soft-voice.md) on develop at 0b97c2a72 varies glottal closure per singer in the OSTF 6.0.0 offline-singing/0.2 reference engine. The bilingual duet verifies pitch, harmonic balance, cache invalidation and partial rendering. No SDK or format change. Listening, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_soft_voice.py soft-demo` with PYTHONPATH=sdk/python/src and test effort changes during holds.

The optional [inhale level example](../examples/sdk/offline-singing/inhale-level.md) on develop at 78b1afa86 applies host gain to the OSTF 6.0.0 offline-singing/0.2 trio. It verifies local vowel tracking, silence, unchanged consonants and normal-level breaths. No SDK or format change. Listening, vocal effort, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_inhale_level.py quiet-demo` with PYTHONPATH=sdk/python/src and compare vowel harmonics at matched levels.

The [three-part inhale example](../examples/sdk/offline-singing/chorus-inhale.md) on develop at ffa4bfc0e uses OSTF 6.0.0 offline-singing/0.2 host-side layers. The Japanese/Spanish fixture verifies consonant protection, order independence and incremental parity after a middle entrance edit. No SDK or format change. Listening quality, external engines, conversion and real-time use remain unverified. Next run `python examples/sdk/offline-singing/check_chorus_inhale.py chorus-demo` with PYTHONPATH=sdk/python/src and compare soft passages.

### offline-singing/0.2 · develop ee9e9f5c8

[Staggered breathing / 交互の息継ぎ](../examples/sdk/offline-singing/staggered-inhale.md) covers optional --protect-voices in inhale_preview.py. Two stems checked for consonant protection, host recomputation after timing edits and original PCM preservation. Listening and larger ensembles remain open. 公開APIと仕様は変更なし。次は check_staggered_inhale.py を基に三声を検証。

### offline-singing/0.2 · develop bd89d8864

[Inhale stem / 吸気音の別トラック](../examples/sdk/offline-singing/inhale-preview.md) covers an optional host preview in inhale_preview.py. Verified explicit gap selection, separate 48 kHz WAV placement and dry-stem preservation. Listening remains open. 公開APIと仕様に変更なし。次は check_inhale_preview.py を基に他声部と重なる息継ぎを検証。

### offline-singing/0.2 · develop 74c725dc3

[Pitch turns and rests / 音程の折り返しと息継ぎ](../examples/sdk/offline-singing/bend-turn.md) covers bentsustain2 in continuous.py. Verified the 160 ms boundary, exhale duration, silent rest, four resumes and a partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_bend_turn.py を基に休符長と吐息を検証。

### offline-singing/0.2 · develop 2312997bb

[Final bends / 語尾の上行と下行](../examples/sdk/offline-singing/bent-sustain.md) covers optional --bent-sustain in continuous.py. Verified opposite bends, unchanged fast bends, four exact resumes and a partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_bent_sustain.py を基に音程の折り返しと息継ぎを検証。

### offline-singing/0.2 · develop 4cd1430bf

[Pitch bends / 混在歌詞の音程](../examples/sdk/offline-singing/pasito.md) covers optional --bent-air-level for small returning linear curves in continuous.py. Verified glottal pitch through a tempo change, swapped singers, six resumes and a curve-only partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_pasito.py を基に持続母音のカーブを検証。

### offline-singing/0.2 · develop 30f6c68e3

[A little star / きみとちいさなほし](../examples/sdk/offline-singing/little-star.md) covers optional --short-air-level in continuous.py. Measured six vowel attacks, two linked pitch glides, exact resumes and an incremental mix. Listening remains open. 公開APIと仕様は変更なし。次は check_little_star.py を基にピッチカーブと混在言語を検証。

### offline-singing/0.2 · develop 47cabf07d

[Ki, chi, shi / き・ち・し](../examples/sdk/offline-singing/ki-chi-shi.md) covers the dedicated /ɕ/ checkpoint marker and release exclusion in continuous.py. Verified 12 resumes, unchanged consonants, two protected endings and a partial lead edit. Listening remains open. 公開APIと仕様は変更なし。次は check_ki_chi_shi.py を基に旋律のある歌詞を検証。

### offline-singing/0.2 · develop 6989281ca

[Palatal /i/ onset / 「ひ」の強弱](../examples/sdk/offline-singing/palatal-i-level.md) covers optional --palatal-i-level in continuous.py. Measured a Japanese /çi/ duet and eight lower-part excerpt pitches, with suffix and edit checks. Listening and other consonants remain open. 公開APIと仕様は変更なし。次は check_palatal_i_level.py で他の口蓋音との接続を検証。

### offline-singing/0.2 · develop 1b605ef08

[Two sung lines / 二行の歌唱](../examples/sdk/offline-singing/phrase-v1.md) covers continuous.py --phrase-v1 and mirecovery2. Explicit flags and the combined option negotiated identical capabilities on both singers. Six resumes and a partial duet edit matched. Listening remains open. 公開APIと仕様は変更なし。次は check_phrase_v1.py を基に子音の異なる旋律を検証。

### offline-singing/0.2 · develop d53a0239d

[Mi and lead changes / 「み」と主声の切替](../examples/sdk/offline-singing/mi-recovery.md) covers optional --mi-recovery in continuous.py. Four resumed stems, unchanged vowel PCM, a lead-only switch and a repeated CLI render matched. Listening remains open. 公開APIと仕様は変更なし。次は check_mi_recovery.py を基に長い歌唱での併用を検証。

### offline-singing/0.2 · develop 69dbb369c

[Dynamics of me / 「me」の強弱](../examples/sdk/offline-singing/me-recovery.md) covers optional --me-recovery in continuous.py. Checked two /m/ entries per stem, 48 kHz phase and PCM timing, resumes and a compact duet edit. Listening remains open. 公開APIと仕様は変更なし。次は check_me_recovery.py を基に /mi/ とシンガー切替を検証。

### offline-singing/0.2 · develop 93da419a8

[Pitch after rests / 休符後の音程](../examples/sdk/offline-singing/rest-nasal-slide.md) covers optional --rest-nasal-slide in continuous.py. Checked /na/ phase trajectories, vowel PCM, eight resumes and a compact duet edit. Listening and /m/ remain open. 公開APIと仕様は変更なし。次は check_rest_nasal_slide.py を基に言語切替時の /m/ を検証。

### offline-singing/0.2 · develop 386daf953

[Short rests / 短い休符](../examples/sdk/offline-singing/na-attack.md) covers naattack2 in continuous.py. Checked 30–50 ms consonants, unchanged vowels and eight exact resumes at 48 kHz. Listening and pitch changes remain open. 公開APIと仕様に変更なし。次は check_short_na.py を基に休符後の音程移行を検証。

### offline-singing/0.2 · develop edc6deb3a

[Phrase-initial na / 「な」の歌い出し](../examples/sdk/offline-singing/na-attack.md) tests optional --na-attack in continuous.py with 50 and 60 ms nasal leads. Four resumes and the incremental mix matched. Short consonants and listening remain open. 公開APIと仕様は変更なし。次は check_na_attack.py で短い子音を検証。

### offline-singing/0.2 · develop 1c7e34e1e

[Two line endings / 二行の歌い終わり](../examples/sdk/offline-singing/wave-lines.md) covers optional --s-sustain in the example renderer. Checked Japanese/Spanish timing at 120 → 100 → 80 BPM, eight resumed stems and partial/reused mix equality. Listening, external engines, conversions and real-time behavior remain untested here. 公開APIと仕様に変更なし。次は check_wave_lines.py で休符後の母音を測る。

### OSTF 6.0.0 · offline-singing/0.2 · short bilingual gaps

On develop at 8ed199ab4 the [optional example](../examples/sdk/offline-singing/bilingual-gaps.md) adjusts voiced decay before short rests. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_bilingual_gaps.py gap-demo`. Six gap lengths, two profiles and two voices preserved silence and the next consonant. Sixteen resumes and four repeatable WAVs passed. No SDK or score changes. Intelligibility, listening quality, other languages, external engines, conversion and real time remain untested. Next compare connected and separated words in a longer bilingual phrase.

### OSTF 6.0.0 · offline-singing/0.2 · repeated s

On develop at 586c0097e the [optional example](../examples/sdk/offline-singing/repeated-s.md) compares frame-anchored friction with and without interior smoothing. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_repeated_s.py repeated-demo`. Two Japanese profiles and voices preserved articulation edges, vowels and rests with smoothing enabled. Sixteen resumes and eight repeatable WAVs passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next check bilingual lyrics with short gaps.

### OSTF 6.0.0 · offline-singing/0.2 · vowel entry after s

On develop at 00d0c4645 the [example engine](../examples/sdk/offline-singing/s-onset-level.md) optionally eases steep rises in the first 6 ms of a vowel. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_s_onset_level.py onset-demo`. The bilingual fixture preserved consonant PCM, peaks, checkpoints and partial/full equality. In 40 engine probes 39 rises decreased and one stayed unchanged. No SDK or score changes. Listening, external engines, conversion and real time remain untested. Next compare repeated s across rests.

### OSTF 6.0.0 · offline-singing/0.2 · Japanese and Spanish nasal releases

On develop at 8184902dc the [optional example](../examples/sdk/offline-singing/wave-release.md) extends pre-note m and n releases into e. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_wave_release.py wave-demo`. All 48 cycle comparisons improved, while the fixed 5 ms step rose on lower ne. Twelve resumes, a lead switch, lower reuse and partial/full equality passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next measure the final s to e onset.

### OSTF 6.0.0 · offline-singing/0.2 · low nasal release

On develop at 409d955fd the [optional example](../examples/sdk/offline-singing/low-ni.md) adjusts release duration by pitch period. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_low_ni.py low-demo`. Full-cycle steps decreased for five notes, two profiles and four phase origins. Fixed 5 ms steps rose slightly at E3. Resume and previous linked nasal checks passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next compare mixed-language phrases with varied vowels.

### OSTF 6.0.0 · offline-singing/0.2 · connected nasal releases

On develop at 148f5d757 the [optional example](../examples/sdk/offline-singing/linked-nasals.md) scales the n to i transition by register. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_linked_nasals.py linked-demo`. Japanese rising and falling duets passed phase, eight resume and four repeated WAV checks. No SDK or score changes. Listening, other languages, third-party engines, conversion and real time remain untested. Next measure the falling E3 release over whole pitch periods.

### OSTF 6.0.0 · offline-singing/0.2 · pre-note m into i

On develop at 665944c54 the [optional example](../examples/sdk/offline-singing/mi-opening.md) opens the tract over up to 34 ms. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_mi_opening.py mi-demo`. Eight pitches and two profiles showed 14 smaller peak RMS steps, one tie and one increase of about 0.005 dB. G4 glottal phases matched despite differing waveform estimates. Two vowel resumes and repeated WAVs matched. No SDK or score change. Listening, other languages, third-party engines, conversion and real time remain untested. Next compare connected m and n releases into i.

### OSTF 6.0.0 · offline-singing/0.2 · even held accents

On develop at 181d288ce the [optional example](../examples/sdk/offline-singing/even-hold.md) keeps eight lead accents within a 0.14 dB range across 120→60 BPM on Japanese み. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_even_hold.py even-demo`. Two profiles, unequal voice divisions, 16 exact resumes and four repeatable WAVs were checked. No score or SDK contract changes. Listening, other languages, third-party engines, conversion and real time remain untested. Next investigate the unchanged nasal onset pitch estimate against oscillator phase.

### OSTF 6.0.0 · offline-singing/0.2 · short holds

On develop at f1cca8c02 the [offline example](../examples/sdk/offline-singing/short-hold.md) scales a marked pulse with the shorter vowel. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_short_hold.py short-demo`. Six G4 lengths and two profiles passed on Japanese み, including both resumes at 75 ms. Prior long PCM and states matched. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next check alternating durations across tempo changes.

### OSTF 6.0.0 · offline-singing/0.2 · light rearticulation

On develop at 1d4fc718d the [example engine](../examples/sdk/offline-singing/hold-attack.md) supports optional --hold-attack within a held vowel. check_hold_attack.py and check_reattack.py passed after recovering disk space. Lead PCM outside two 46 ms windows, lower PCM, oscillator phase, resumed output and edited partial synthesis matched their respective controls. No SDK or score change. Listening, third-party engines, conversion and real time remain untested. Next reduce intermediate storage and test shorter gates using `python examples/sdk/offline-singing/check_hold_attack.py attack-demo` with PYTHONPATH=sdk/python/src.

### OSTF 6.0.0 · offline-singing/0.2 · split holds

On develop at 445b4b950, [the optional preview](../examples/sdk/offline-singing/phrase-holds.md) joins aligned same-pitch IPA vowels across unequal note counts. Two runs of `python examples/sdk/offline-singing/check_phrase_holds.py hold-demo` with separate destinations and PYTHONPATH=sdk/python/src reproduced both WAV pairs. The four Japanese and Spanish RMS ranges decreased from 3.10–3.50 to 1.45–1.87 dB. Single-note checks and partial/full equality passed. No change to SDK or format contracts. Listening, external engines, conversion and real time remain untested. Next compare rendered reattacks at these boundaries.

[Unison within a phrase](../examples/sdk/offline-singing/phrase-unison.md) in offline-singing/0.2 (develop ba5d00257) tested two aligned single-note vowel holds in connected Japanese and Spanish, tempo changes and one edit out of unison. No public SDK or format change. Multi-note holds, listening, external engines and real-time use remain untested here.

[Joint unison comparison](../examples/sdk/offline-singing/unison-mix.md) in offline-singing/0.2 (develop 3f4941053) compared 60 trusted local renders and remeasured 15 written mixes. Three reduced level range by over 0.1 dB against both earlier methods. No public SDK or format change. Listening, connected lyrics, external engines and real-time use untested here.

[Balanced hold](../examples/sdk/offline-singing/balanced-hold.md) in offline-singing/0.2 (develop a2978cd41) tested a centered shelf for four retained Spanish unisons, 15 zero-offset mixes and an edit out of unison. This is an optional offline preview. No SDK or format change, listening, external engine or real-time evaluation.

[Five sustained vowels](../examples/sdk/offline-singing/unison-vowels.md) in offline-singing/0.2 (develop c8a4e7b07) tested optional three-band selection with 60 Spanish syllable renders and a separate vowel preview. Eleven of fifteen cases reduced level range. No SDK or format change. Continuous Spanish singing, listening, other engines and real-time use remain untested here.

[Sustained unison](../examples/sdk/offline-singing/unison-phase.md) in offline-singing/0.2 (develop c489b85ff) selected a lower oscillator offset on G4 /i/ with three vibrato settings. Minor third and changed final note excluded. Partial and full edits matched. No public SDK or format change. Other vowels, listening, external engines and real-time use untested here.

[Nasal interference](../examples/sdk/offline-singing/nasal-motion.md) in offline-singing/0.2 (develop 41efef77b) reduced measured short rises at a nine-semitone join. The octave control and a pitch edit exercised rejection. Edited and fresh previews matched, including combined consonant modes. No SDK or format change. Listening, external engines and real-time use untested.

[Oral opening](../examples/sdk/offline-singing/oral-opening.md) in offline-singing/0.2 (develop a3222f12c) tested optional pre-note m/n transitions to a/o, six resumes and an edited Spanish ma. Japanese no showed smaller lead rises and larger short-window duet rises. Unchanged defaults. No SDK or format change, listening test, external engine or real-time verification.

[Duet nasals](../examples/sdk/offline-singing/duet-nasals.md) in offline-singing/0.2 (develop b70b85247) tested aligned Japanese and Spanish m/n, combined stop previews and a partial pitch edit. The 3 dB cap left a 2.62 dB onset loss. No public SDK or format changes. Listening, real-time use and external engines untested.

[HPSS harmonic and percussive outputs](../sdk/source-separation/README.md) matched whole-clip processing bit for bit in a separate C host using relocated Windows x64 shared and static installs. Both outputs retained all 2,880,037 stereo frames at 16 kHz across 44 blocks. Three cancellation points, short reads and write rejection passed. Synthetic strike leakage into harmonic was −3.69 dB. Recordings and other systems remain untested.

[Offline pitch-shift v1](../sdk/portable-dsp/README.md#pitch-range-v1) binds a mono PCM16 selection and shared Audio Analysis windows to a WAV digest. Preview returns audition PCM. Apply checks the reviewed result before writing. [Four recorded takes](../../../../sdk/portable-dsp/examples/c-api/pitch_range_voice.json) cover waveform boundaries and pitch accuracy. Host integration and listening tests remain open.

[Score recognition 0.1](../sdk/score-recognition/README.md) · Experimental JSON bridge for one monophonic 4/4 page of quarter beats. Two fixed-layout readers agree on reviewed Core 6.0.0 output. No general OMR, physical scan validation or Notation export. Existing SDK diagrams and public declarations are unchanged.

[Scoped offline generation](../examples/sdk/scoped-generation/README.md) is a development example for Core 6.0.0. Two reference hosts checked chord-only, single, paired and three-part proposals against revision, score bytes and role bindings. Existing SDK diagrams still apply because the adapter composes unchanged public generation and Tools calls. Operation v2 uses [grouped-meter](../sdk/grouped-meter/README.md) for 5/4 and 7/8 part proposals with explicit groups. The standalone timing source ships separately. Public phrase APIs and v1 still use the original meters. [Operation v3](../examples/sdk/scoped-generation/README.md#group-chords) checks existing chord IDs at each group boundary in both hosts. The new MIDI example covers two changes and a held chord. Real DAW Undo and changes inside a group remain open.

[Duet stops](../examples/sdk/offline-singing/duet-bursts.md) in offline-singing/0.2 (develop abc5d7ab5) verified limited burst compensation on aligned JA/ES k and t, a partial edit, dry regions and the vowel preview regression. No SDK or format change. Intelligibility, external engines and real-time use untested.

[Changing harmony](../examples/sdk/offline-singing/harmony-phase.md) in offline-singing/0.2 (develop 98a71f474) selected among 16 lower takes per lead at two silent rests. A switched lead and edited lower take matched fresh synthesis. The assembled preview has no restart state. No listening, real-time or external engine tests. No public SDK or format change.

[Duet phase](../examples/sdk/offline-singing/pulse-phase.md) in offline-singing/0.2 (develop 138ecac4b) tested eight glottal offsets on one JA/ES octave duet. Four resumed renders and a pitch edit matched full output. Zero preserved prior PCM. Listening and real-time use untested. No SDK or format change.

[Rising and falling short i](../examples/sdk/offline-singing/hibiki.md) in offline-singing/0.2 (develop 0ba543dfe) combines periodic and air level control, checking three profiles, pitch changes, curve exclusion and two-voice partial edits. No listening ratings, SDK or format changes.

[Periodic short i](../examples/sdk/offline-singing/periodic-i.md) in offline-singing/0.2 (develop 949656743) tests two JA/ES duets, eight direct attack variations per singer, noise rejection, shared lookahead, phase and restarts. No listener ratings or SDK and format changes.

[Brief bi](../examples/sdk/offline-singing/vida.md) in offline-singing/0.2 (develop bda2a1b4f) adds optional local support with 960 additional lookahead frames. Verified JA/ES singer change, alternate vowel, seven pitches, phase, resumes and partial edit. No listening results or SDK and format changes.

[Short vowels before voiced stops](../examples/sdk/offline-singing/manabi.md) in offline-singing/0.2 (develop 6f3be1cee) checks six Japanese vowels before b/d with optional tract timing, direct ɡ probes, phase, checkpoints and pitch edits. No listener ratings or SDK and format changes.

[Vowel opening after b](../examples/sdk/offline-singing/b-opening.md) in offline-singing/0.2 (develop 459227fc5) adds optional +b-opening/1 with one byte and 2880 extra lookahead frames. Verified two lead profiles, lower voice, short closures, curve guards, partial edits and prior PCM. No listener ratings or SDK and format changes.

[Rested high nasals](../examples/sdk/offline-singing/moon.md) in offline-singing/0.2 (develop 0aa8b6763) adjusts the combined register and rest response. JA/ES singer switch, checkpoints, partial edits, mix and four blind pairs verified. No listener answers, SDK or schema changes.

[Nasal register](../examples/sdk/offline-singing/waves.md) in offline-singing/0.2 (develop 893ab4460) adds optional low resonance adjustment for /m/. Two voices, five fixed pitches per profile, descending melody, phase, restart and partial render checked. No listener scores, SDK or specification changes.

[Nasal re-entry](../examples/sdk/offline-singing/nasal-reentry.md) in offline-singing/0.2 (develop a285ab3ab) reuses rest state for optional m/n attack shaping. Verified two JA/ES stems with /m/, direct m/n probes, pitch-curve exclusion and resume. No listener ratings or SDK and format changes.

[Final tap](../examples/sdk/offline-singing/tide.md) in offline-singing/0.2 (develop 8daa09a89) adds optional vowel taper with one checkpoint byte. Two JA/ES stems passed restart and mix comparisons with a 275 ms rest. No SDK declaration, schema, default or real-time change. No listening ratings.

[JA/ES singer switch](../examples/sdk/offline-singing/ruri.md) in offline-singing/0.2 (develop 0c8b1a8bb) verified explicit per-voice IPA alternatives, missing IPA diagnostics, restored singer, partial mix, authored curves and optional tap correction with 2880 additional lookahead frames and 8 state bytes. No listening ratings, default, SDK API or schema changes.

[Tap entries](../examples/sdk/offline-singing/tap-entry.md) in offline-singing/0.2 (develop 6b94180c2) verified optional phrase-initial attenuation on a Japanese octave duet, 6720 extra lookahead frames, restoration after rest and a partial edit. No listening ratings, default, SDK API or schema changes.

[Repeated taps](../examples/sdk/offline-singing/repeated-taps.md) in offline-singing/0.2 (develop f1f4e59bc) verified optional pre-contact attenuation, 768 extra lookahead frames, one checkpoint byte, pitch controls and partial rendering of an octave duet. No listening ratings, default, SDK API or schema changes.

[Tap release](../examples/sdk/offline-singing/tap-release.md) in offline-singing/0.2 (develop e18e85807) measured optional release attenuation in a JA/ES duet. Verified 2880 extra lookahead frames, unchanged vowel PCM, checkpoints, two restarts and a partial edit. No listening ratings, default, SDK API or schema changes.

[Staggered releases](../examples/sdk/offline-singing/staggered-preview.md) in offline-singing/0.2 (develop bd0326062) verified pre-rest sample preservation with offset JA/ES phonemes, lower-only re-render on timing edits and two partial renders on a fixed-time vowel edit. Optional offline-mix/1 preview only. No listening ratings, default, SDK API or schema changes.

[Vowel-only duet preview](../examples/sdk/offline-singing/vowel-preview.md) in offline-singing/0.2 (develop ad9134383) verified two render receipts, JA/ES consonants, gaps, release and a partial unison edit. Bounded IPA inventory and aligned offline-mix/1 only. No listening ratings, default, SDK API or schema changes.

[Duet vibrato](../examples/sdk/offline-singing/vibrato-duet.md) in offline-singing/0.2 (develop 5f37986af) verified optional voice rates and a separate aligned offline-mix/1 two-stem preview at 48 kHz, across 120 to 60 BPM and a partial edit. Lower pitch correlation did not ensure smaller unison mix swings. No listener ratings, default, SDK API or schema changes.

[Evolving vibrato](../examples/sdk/offline-singing/evolving-vibrato.md) in offline-singing/0.2 (develop a1a40f944) verified optional held-note motion across tempo changes, two profiles, explicit curves, restart and partial mix. [Low vowel probe](../examples/sdk/offline-singing/low-air-flow.md) covers 90 renderer cases including 17 wider initial level gaps. No listener ratings, default, SDK API or schema changes.

[Low-register excitation](../examples/sdk/offline-singing/low-air-flow.md) in offline-singing/0.2 (develop 9e0888f9a) verified an optional renderer ID, partial and fresh PCM, checkpoints and mixes for one JA/ES duet edit. No listener ratings, default, SDK API or schema changes.

[Vowel edits](../examples/sdk/offline-singing/vowel-context.md) in offline-singing/0.2 (develop 64db1e1c7) verified partial and fresh PCM, states and mixes on two explicit JA/ES scores. The 75 contextual probes include the preceding stop and phrase tail. No listener ratings, SDK API or schema changes.

[Air to voice](../examples/sdk/offline-singing/air-handoff.md) in offline-singing/0.2 (develop 82e4f71f6) optionally eases an energy dip during residual air. Six resumes, a partial pa edit, 75 fixed-state probes and four blind pairs checked. A4 /u/ retained a 4.45 dB dip in the probe. No listener ratings, SDK API or schema changes.

[Velar release](../examples/sdk/offline-singing/k-burst.md) in offline-singing/0.2 (develop 593856baf) optionally redistributes a strong /k/ burst into its following air. Fifteen vowel probes, 21 event guards, six resumes, partial ca edit, disabled parity and four blind pairs checked. The duet release fell about 0.20 dB. No listener ratings, SDK API or schema changes.

[Short vowel attacks](../examples/sdk/offline-singing/brief-entry.md) in offline-singing/0.2 (develop c785e39f8) optionally adapts the level reference for vowels between 70 and 125 ms. Six Japanese and Spanish /o/ sites, duration guards, six resumes, partial To edit and four blind pairs checked. No listener ratings, SDK API or schema changes.

[A5 upper resonances](../examples/sdk/offline-singing/high-vowel-level.md) in offline-singing/0.2 (develop 081814721) revises the experimental high vowel engine identity. Two isolated pairs matched stored previous renders. H3 gained about 0.96 dB with H1 within 0.36 dB. Compact-wide maximum 5 ms step rose from 0.31 to 0.42 dB. Ten unaffected mixes unchanged. No listener ratings, SDK API or schema changes.

[Upper vowel levels](../examples/sdk/offline-singing/high-vowel-level.md) in offline-singing/0.2 (develop a47d609fa) optionally smooths wide high rises and extends first-formant tracking for linked /ɯ/ and /u/. Six conditions, 18 controls, 18 resumes, incremental mix and 12 blinded pairs verified. Two G5 spans grew by up to 0.14 dB and two A5 harmonic ratios fell by about 8–10 dB. No listening ratings, SDK API or schema changes.

[Octave rise](../examples/sdk/offline-singing/rising-carry.md) in offline-singing/0.2 (develop 2c6ea3422) optionally extends marked vowel rises above eight through twelve semitones. Three leads, 18 extra intervals, three long gates, 30 controls, nine resumes, incremental mix and disabled-mode parity verified. Four extra rises widened level span by up to 0.27 dB. No listening ratings, SDK API or schema changes.

[Blind turn](../examples/sdk/offline-singing/blind-turn.md) in offline-singing/0.2 (develop 01f0a9848) combines two optional adjustments in a 2 × 2 comparison across three leads. Six balanced pairs, embedded offline playback, response export, independent PCM contrasts, two-part tempo alignment, nine resumes and incremental mix verified. No listening ratings, SDK API or schema changes.

[Palatal onset](../examples/sdk/offline-singing/palatal-rise.md) in offline-singing/0.2 (develop a5ec2a0d1) optionally eases the first 32 ms of close vowels after palatal opening. Three leads × eleven pitches, twelve guards, six resumes and incremental rendering checked. No added lookahead over settle-entry. Listening pending. No SDK API or schema change.

[Curve arrivals](../examples/sdk/offline-singing/carry-arrival.md) in offline-singing/0.2 (develop ab1b716ec) optionally anticipates a linear pitch point at the incoming gate of a marked vowel pair. Three leads, tempo-split bend, six offsets, 21 controls, six resumes, full lead on early edit and partial lead on later edit checked against fresh rendering. Listening pending. No SDK API or schema change.

[Falling sustains](../examples/sdk/offline-singing/falling-carry.md) in offline-singing/0.2 (develop efcfb1317) extends marked high descents by up to 24 ms. Three E5 to F4 leads, 12 extra descents, 21 controls, restart and incremental PCM checked. Five additional cases widened level span by up to 0.094 dB. Listening pending. No SDK API or schema change.

[Harmonic focus at E5](../examples/sdk/offline-singing/carry-focus.md) in offline-singing/0.2 (develop 7fa86d4ed) reduces added emphasis near the second resonance. Three leads, 30 probes, lower reuse, resumes and partial mix verified. Listening pending. No SDK API or schema change.

[Deep upper sustain](../examples/sdk/offline-singing/deep-carry.md) in offline-singing/0.2 (develop bb14d1581) uses optional +upper-carry/2 state. Two leads, lower reuse, 30 pitch probes, 300 ms return, suffixes and incremental mix verified. Raw pitch fit differed by up to 21.53 cents. Listening pending. No SDK API or schema change.

[Upper sustained vowels](../examples/sdk/offline-singing/upper-carry.md) in offline-singing/0.2 (develop 9fcf031cf) adds optional +upper-carry/1 checkpoint gain. Two leads, lower reuse, 30 pitch probes, phase and suffix equality, incremental mix verified. Raw pitch estimates exceeded 3 cents in the slide. Listening pending. No SDK API or schema change.

[Japanese-Spanish comparison](../examples/sdk/offline-singing/blind-phrase.md) in offline-singing/0.2 (develop 7cc41955e) validates four balanced blind pairs, explicit sustains and reattack, a two-event IPA fallback, timing, checkpoints and incremental mix. Listener ratings are empty. No SDK API or schema change.

[Alveolar burst balance](../examples/sdk/offline-singing/t-burst.md) in offline-singing/0.2 (develop 4d911a845) checks /t/ in と, た and tu. Identical closure and vowel PCM, lower voice reuse across lead switches, resumed PCM and incremental mix verified. Listening pending. No SDK API or schema change.

[Connected palatal friction](../examples/sdk/offline-singing/linked-palatal.md) in offline-singing/0.2 (develop 74aad2f65) uses existing tract state and gate length. Three profiles, four seeds each, unchanged timing, suffixes and incremental mix verified. Listening pending. No SDK API or schema change.

[Low-register sustain](../examples/sdk/offline-singing/low-carry.md) in offline-singing/0.2 (develop 51fb38128) saves optional --low-carry gain in +low-carry/1 checkpoints. Two smaller RMS ranges and ten unchanged PCM probes, restarts and partial mix verified. Listening pending. No SDK API or schema change.

[Wind sustained vowels](../examples/sdk/offline-singing/wind-sustain.md) in offline-singing/0.2 (develop f6127a5ec) uses explicit --carry-vowel pairs before IPA substitution. Three lead profiles, lower voice reuse, restarts and partial mix verified. Listening pending. No SDK API or schema change.

[Vowel onset](../examples/sdk/offline-singing/settle-entry.md) in offline-singing/0.2 (develop 0140c3fb9) adds 3840 frames of lookahead to the optional reference renderer. Two voices, eight pitch probes each, unchanged short vowels, identical restarts and incremental mix verified. Listening pending. No SDK API or schema change.

[Wind duet breath recovery](../examples/sdk/offline-singing/wind-breath.md) in offline-singing/0.2 (develop d3bac95f2) integrates short rests and phrase recovery in two parts across authored Japanese and French IPA. Listening pending. No SDK API or schema change.

[Terminal airflow](../examples/sdk/offline-singing/stop-air.md) in offline-singing/0.2 (develop 00a5d6671) covers two clock configurations, a final /k/ in a duet and /p t/ substitutions. Rebuild softend caches. Listening pending. No SDK API or schema change.

[Final stop ending](../examples/sdk/offline-singing/stop-ending.md) in offline-singing/0.2 (develop 8121ea6a7) covers same-note final /k/ in a duet and direct /p t/ probes. Rebuild softend caches. Listening pending. No SDK API or schema change.

[Voiced stop airflow](../examples/sdk/offline-singing/voiced-stop-clock.md) in offline-singing/0.2 (develop 39c27d408) compares vburst and vburst2 across b, d and ɡ in two profiles. Rebuild old burst caches. Listening pending. No SDK API or schema change.

[Velar closure support](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop a632107ae) covers three leads, a lower voice, 44 resumes, repeated stops and a mora nasal join. Rebuild velar-g caches. Listening pending. No SDK API or schema change.

[Voiced z release](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop bb61422bb) measures five window widths in four renders, preserving vowel samples and resume state. Rebuild zblend caches. Listening pending. No SDK API or schema change.

[Wind melody voiced z](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 1cd774005) covers 60 and 75 ms voiced fricatives in both parts, 4–12 kHz power share and pitch estimates. Listening pending. No SDK API or schema change.

[Wind melody pitch](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 24c6d6039) compares isolated nasal slide on three profiles across two 75 ms pre-note intervals. Listening pending. No SDK API or schema change.

[Wind melody nasal comparison](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 91aaba9ee) covers three lead profiles, explicit IPA choices and 20 resumes. High melody only. Listening pending. No SDK API or schema change.

[Tap level](../examples/sdk/offline-singing/tap-level.md) in offline-singing/0.2 (develop d46a9f208) covers connected IPA ɾ in two profiles, 24 probes, six resumes and partial remix. Listening pending. No SDK API or schema change.

[Voiced stop clock](../examples/sdk/offline-singing/voiced-stop-clock.md) in offline-singing/0.2 (develop 70bbb2194) checked b/d/ɡ on two profiles, 54 gate cases, exact closure and vowel PCM, resumes, partial mixes and a connected nasal transition. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Unvoiced stop clock](../examples/sdk/offline-singing/stop-clock.md) in offline-singing/0.2 (develop 8a75b12f5) checked p/t/k on two profiles, 54 gate cases, exact vowel PCM, resumes and partial mixes. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Repeated affricates](../examples/sdk/offline-singing/affricate-clock.md) in offline-singing/0.2 (develop 708d6b569) checked two profiles, four repetitions per phone, negative preroll, closure and vowel PCM, resumes and partial mixes. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Repeated palatal friction](../examples/sdk/offline-singing/sh-clock.md) in offline-singing/0.2 (develop 32a98ca33) checked two profiles, four /ɕ/ entries, cross-voice noise, unchanged vowels, resume, retiming and partial pitch edits. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Fricative lead-in level](../examples/sdk/offline-singing/fricative-level.md) in offline-singing/0.2 (develop 2aac8b21c) tested 36 duration pairs, two profiles, eight bends, exact checkpoints, resumes and partial mixes. Optional example flag only. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Japanese し and Spanish sí](../examples/sdk/offline-singing/shi-entry.md) in offline-singing/0.2 (develop 5a8637b2c) tested 16 fixed and 8 bent explicit IPA probes, spectral contrast, exact resumes and partial mixes. Regenerate example checkpoints for +palatal/2. Listening, general language support, external engines and real time unverified. No SDK API or schema change.

[Resonance and bends](../examples/sdk/offline-singing/s-resonance.md) in offline-singing/0.2 (develop 0f7ad4165) checked 8 sweeps, 30 fixed notes, exact consonant PCM, resume and partial mixes. Whole-window pitch estimates only. Listening, external engines and real time unverified. No SDK API or schema change.

[High vowels after /s/](../examples/sdk/offline-singing/s-entry.md) in offline-singing/0.2 (develop 0f0635594) passed 72 consonant and 30 register probes, exact resume and mix comparisons. Explicit ja/es IPA fixture only. Listening, external engines and real time unverified. No SDK API or schema change.

[High vowel entries](../examples/sdk/offline-singing/voiced-entry.md) in offline-singing/0.2 (develop 69a21ad53) passed 72 probes and exact resume and mix comparisons on two profiles. Listening, language coverage, external engines and real time unverified. No SDK API or schema change.

[Vowel airflow](../examples/sdk/offline-singing/glottal-air.md) in offline-singing/0.2 (develop 1261b8c7d) uses voice and frame to vary turbulence across repeated entries. Verified two profiles, three A4 vowels, 100 ms rests, restart, harmony reuse and partial mix. Listening and real time untested. No SDK API or schema change.

[Long phrase dynamics](../examples/sdk/offline-singing/long-breath.md) in offline-singing/0.2 (develop 87a5e1355) optionally extends breath dynamics to eight seconds. Verified one lead profile, three rest lengths, pitch estimates, two restarts, harmony reuse and partial mix. Listening and real time untested. No SDK API or schema change.

[Breath and pitch](../examples/sdk/offline-singing/breath-curve.md) in offline-singing/0.2 (develop a74ce0171) separates the next curve offset from the current aspiration duration. Verified equivalent absolute pitch over three MIDI spellings, a connected positive offset, two profiles, restart and partial mix. Listening and real time untested. No SDK API or schema change.

[Repeated s](../examples/sdk/offline-singing/s-chain.md) in offline-singing/0.2 (develop 4a2fa81c7) uses the incoming resonance to shorten the friction attack. Verified eight connected boundaries, tempo change, aligned stems, one-frame gap, restart and partial vowel edits on both voices. Listening and real time untested. No SDK API or schema change.

[Quiet vowel onsets](../examples/sdk/offline-singing/s-balance.md) in offline-singing/0.2 (develop 5288eaf7d) limit excess s release energy with 432 extra lookahead frames. Verified 192 probes, unchanged vowel PCM, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Final s airflow](../examples/sdk/offline-singing/s-release.md) in offline-singing/0.2 (develop e2e523db4) optionally shapes up to 6 ms of friction toward the incoming vowel. Verified two profiles, 12 paired pitch/duration probes, gap exclusion, unchanged vowel PCM, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Sibilant shaping with resonance support](../examples/sdk/offline-singing/sibilant-support.md) in offline-singing/0.2 (develop 1e784f926) restores s filtering and onset air when later options extend the engine ID. Verified two profiles, three configurations against the combined lead, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Brief vowel slides](../examples/sdk/offline-singing/brief-slide.md) in offline-singing/0.2 (develop ef5b7d503) scale the approach duration over 40–85 ms. Verified 12 single-frame edits, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Descending and rising close vowels](../examples/sdk/offline-singing/slide-close.md) in offline-singing/0.2 (develop e3e27c43e) carry low resonance during syllable slides. Verified local spectral peaks, RMS, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Short i → u](../examples/sdk/offline-singing/graded-close.md) in offline-singing/0.2 (develop ddd0cde07) grades tract blending on brief close vowels. Verified 12 duration probes, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Brief vowel joins](../examples/sdk/offline-singing/brief-vowel-join.md) in offline-singing/0.2 (develop 6235c6b3f) ease low resonance over 40–85 ms when both join and short support are enabled. Verified two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Equal-pitch close vowels](../examples/sdk/offline-singing/plain-vowel.md) in offline-singing/0.2 (develop e785be9f6) carry low resonance with --close-join on eligible plain notes. Two native inventories and a mapped reattack, boundary resumes, partial mix and zero-curve probes checked. Rebuild old caches. Listening pending. No public SDK or schema change.

[Holding pitch across vowels](../examples/sdk/offline-singing/vowel-hold.md) in offline-singing/0.2 (develop a914e595c) supports one-sided bends across eligible distinct close vowels. Two singers, i to y, i to u renderer probes, boundary resumes and partial mixes checked. Rebuild earlier caches. Listening pending. No public SDK or schema change.

[Matching bends and plain notes](../examples/sdk/offline-singing/bend-hold.md) in offline-singing/0.2 (develop cb6185407) preserve same-unit held close vowels under --curve-join. Two singers, three spellings, two durations, eight resumes and partial mixes checked. Rebuild earlier caches. Listening pending. No public SDK or schema change.

[Short high vowels](../examples/sdk/offline-singing/short-close.md) in offline-singing/0.2 (develop 00ebd8dfe) adapt the support envelope above A4 on request. Two singers, timed i and y or mapped i, eight pitches, eight resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[Mixed nasal releases](../examples/sdk/offline-singing/mixed-nasal.md) in offline-singing/0.2 (develop f159f8a19) balance overlapping resonances on request. Timed ja/es/zh/fr IPA, three explicit approximations, singer round trip, 16 resumes and pitch edit partial mix checked. Listening, automatic reading and tones unverified. No public SDK or schema change.

[High n](../examples/sdk/offline-singing/nasal-n-support.md) in offline-singing/0.2 (develop 83483dda0) adjusts the lowest n resonance above 375 Hz on request. Two Japanese leads, nine pitches, m/n contrast, ten phrase resumes, four synthetic n-m-n resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[High m](../examples/sdk/offline-singing/nasal-support.md) in offline-singing/0.2 (develop 15e6ee9e5) adjusts the lowest m resonance above 350 Hz on request. Two Japanese leads, nine pitches, source phase, ten resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[Rapid nasal entry](../examples/sdk/offline-singing/nasal-entry.md) in offline-singing/0.2 (develop f8867816c) smooths m/n closure. Two Japanese leads, 12 resumes, pitch edit partial mix and timing edit full lead checked. Listening pending. No public SDK or schema change.

[Fast nasal releases](../examples/sdk/offline-singing/nasal-flow.md) in offline-singing/0.2 (develop c3cddc04f) smooth the 10 ms release switch. Two Japanese leads, 16 resumes, pitch edit partial mix and timing edit full lead checked. Listening pending. No public SDK or schema change.

[Short nasals](../examples/sdk/offline-singing/short-nasal.md) in offline-singing/0.2 (develop a599da480) retain target cents with +nasal-curve/2. Regenerate old checkpoints. Two Japanese leads, four resumes and partial mix checked. Listening pending. No public SDK or schema change.

[Nasal pitch](../examples/sdk/offline-singing/nasal-curve.md) in offline-singing/0.2 (develop 769537940) follows authored cents for contiguous pre-note m/n. Two Japanese renders, four resumes and partial mix checked. Listening pending. No public SDK or schema change.

[Tap pitch curves](../examples/sdk/offline-singing/tap-curve.md) in offline-singing/0.2 (develop 993457141) interpolate pre-note taps with an optional eight-byte state extension. Two profiles, Japanese taps, linear and step curves, four resumes and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short voiced taps](../examples/sdk/offline-singing/short-tap.md) in offline-singing/0.2 (develop 7467cd383) adjust pitch carry over 6–12 ms. Two profiles, Japanese taps, a tempo change, four resumes and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[High rounded bends](../examples/sdk/offline-singing/high-round.md) in offline-singing/0.2 (develop cf8655558) blend parallel low resonances. Two profiles, Spanish to French at MIDI 84, 31 local pitch windows, resumes and partial mixes verified. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Rounded vowel bends](../examples/sdk/offline-singing/rounded-bend.md) in offline-singing/0.2 (develop 4b4c1f3c3) adapt the support resonance to the lower second formant. Two profiles, Spanish to French, five pitch windows, H3, resumes and partial mixes verified. Some higher notes still dip. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Vowel harmonics](../examples/sdk/offline-singing/harmonic-blend.md) in offline-singing/0.2 (develop 52a8275a7) blend upper support with both vocal tracts. Two profiles, 21 harmonic windows, reverse probe, checkpoint and partial mixes verified. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Distinct high vowels](../examples/sdk/offline-singing/native-curve.md) in offline-singing/0.2 (develop 39c198211) retain low resonance for eligible close vowels on continuous authored curves. Five-language fixture, two unmapped profiles, seven pitch windows, resumes and partial mixes verified. Pronunciation accuracy, listening and real time remain open. No public SDK or schema change.

[Singer switch and reattack](../examples/sdk/offline-singing/mixed-curve.md) in offline-singing/0.2 (develop bad298b89) retain resonance under a marked cross-unit reattack at matching authored pitch. Five-language fixture, explicit compact IPA approximations, restored mix, resumes and partial edit verified. Pronunciation accuracy, listening and real time remain open. No public SDK or schema change.

[Authored pitch connections](../examples/sdk/offline-singing/curve-join.md) in offline-singing/0.2 (develop d0290666f) optionally preserve close-vowel resonance at matching absolute pitch endpoints. Two profiles, Japanese mi, tempo change, linear bends, step endpoint checks, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short vowel chains](../examples/sdk/offline-singing/vowel-chain.md) in offline-singing/0.2 (develop 5c2d7eff5) use 18-byte +close-join/2 state and at least 100 ms lookahead. Two profiles, Japanese mi, tempo change, vibrato, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short passing notes](../examples/sdk/offline-singing/short-vibrato.md) in offline-singing/0.2 (develop 5393a3dcc) extend --close-join to 50 ms per side with cache invalidation. Japanese mi, two profiles, vibrato, tempo change, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Connected high notes](../examples/sdk/offline-singing/close-join.md) in offline-singing/0.2 (develop 604ea3ae0) carry a pitch-following resonator in an optional 17-byte checkpoint extension. Two profiles, one Japanese vowel, tempo change, two glides, restart and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[High close vowels](../examples/sdk/offline-singing/close-support.md) in offline-singing/0.2 (develop 5f5c8b615) use an optional pitch-following resonance. Two profiles, Japanese i and ɯ, 56 isolated pitch cases and exact incremental mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Syllable levels](../examples/sdk/offline-singing/syllable-balance.md) in offline-singing/0.2 (develop 50b66c48e) add 200 ms of lookahead for an optional same-note breath correction. Two Japanese voices, 54 pitch/position probes and exact incremental mix verified. Listening, multilingual coverage and real time remain open. No public SDK or schema change.

[Air levels](../examples/sdk/offline-singing/jet-balance.md) in offline-singing/0.2 (develop 2ca240b5e) covers bounded gain on h, ç and ɸ at twelve timeline positions. Verified vowel identity, resumes and a partial mix. Lower-part repeat differences increased. Listening remains open. No public API or schema change.

[Repeated words](../examples/sdk/offline-singing/phrase-air.md) in offline-singing/0.2 (develop a3cc0b9a8) varies h, ç and ɸ turbulence by voice and timeline. Verified two profiles, rest response, resumes and a partial mix. Listening remains open. No SDK API or schema change.

[Short vowel endings](../examples/sdk/offline-singing/gradual-release.md) in offline-singing/0.2 (develop cc22f7a7c) covers duration-dependent closure and aspiration. Verified six vowels, two profiles, seven gap lengths, checkpoint resumes and partial pitch editing. Listening remains open. No API or schema change.

[Breath before rests](../examples/sdk/offline-singing/breath-release.md) in offline-singing/0.2 (develop 48a680eb2) covers phrase-final o before two gaps. Silence, subsequent onsets, suffix resumes and pitch-edit mix verified. Event timing changes require full rendering of the affected voice. Listening remains open. No API or schema change.

[Glide level correction](../examples/sdk/offline-singing/carry-balance.md) in offline-singing/0.2 (develop 97274a6f3) covers bounded gain on marked high glides. Exact PCM outside transitions, suffix resumes and partial mix verified. Two direct probes rose under 0.0034 dB. Listening remains open. No API or schema change.

[Blinded vowel trials](../examples/sdk/offline-singing/blind-vowels.md) in offline-singing/0.2 (develop d89031326) covers six vowels, two high pitches, two profiles and three settings. Verified stimulus identity and rendering continuity. No listening scores, public API or schema change.

[High sustained vowels](../examples/sdk/offline-singing/carry-resonance.md) in offline-singing/0.2 (develop 593ec3a83) adjusts first resonance on marked carries. Verified ɯ and u in three profiles, resumes and a partial edit. Listening remains open. No public SDK or schema change.

[Explicit long vowels](../examples/sdk/offline-singing/long-vowel.md) in offline-singing/0.2 (develop 165fe9c94) connects selected event pairs across lyric units in the example engine. Verified ɯ and substitute u, checkpoint resumes and an edited descent. Listening remains open. No public API or schema change.

[Wind song](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 318d8d3a7) exercises ipa-choice/5 on a Japanese and French duet, nine explicit substitutions, singer changes and partial edits. Listening and automatic pronunciation remain open. No public API or schema change.

[Palatal airflow](../examples/sdk/offline-singing/palatal-flow.md) in offline-singing/0.2 (develop 25155ea73) covers 12 host cases and 108 direct renderer probes with timed ç, pitch variation and alternate noise seeds. Listening and cross-language testing remain open. No public API or schema change.

[Palatal opening](../examples/sdk/offline-singing/opening.md) in offline-singing/0.2 (develop c34eac5f4) compares two singers and six timed ç syllables each, vowel resumes and partial pitch editing. Two dips worsened. Listening remains open. No public API or schema change.

[Timed IPA ç](../examples/sdk/offline-singing/palatal-h.md) in offline-singing/0.2 (develop 6a63b3f42) covers two example singers, explicit h mapping, checkpoint resumes and a partial duet edit. Listening and general multilingual coverage remain open. No public SDK or schema change.

[Blue sky duet](../examples/sdk/offline-singing/blue-sky.md) in offline-singing/0.2 (develop 8ea726b9d) combines experimental timing and articulation in 18 notes per voice. Checked three tempos, a pitch curve crossing a tempo change, rests, releases, vibrato, resumes and partial mix. Listening untested. No public SDK or schema change.

[Stop release](../examples/sdk/offline-singing/release-bridge.md) in offline-singing/0.2 (develop 440d0f24b) reduces interior dips in p and t releases. Two singers, ten releases, burst contrast, unchanged vowels, short and gapped controls, exact resumes and partial mix verified. Listening untested. No public SDK or schema change.

[Vowel onset level](../examples/sdk/offline-singing/air-level.md) in offline-singing/0.2 (develop 808dce06c) attenuates early vowel energy in proportion to shortened air. Two singers, four k boundaries, unchanged s syllable, duration controls, exact resumes and partial mix verified. Listening untested. No public SDK or schema change.

[Rapid vowel voicing](../examples/sdk/offline-singing/quick-voicing.md) in offline-singing/0.2 (develop 433b7e6f4) shortens residual air in the experimental renderer. Two singers, six k/s boundaries, duration controls, exact resumes and partial mix verified. Listening and intelligibility remain untested. No public SDK or schema change.

[Short vowel spectra](../examples/sdk/offline-singing/vowel-core.md) in offline-singing/0.2 (develop 6b51fd70f) adds experimental timing for brief nuclei. Checked synthetic harmonic references, two singers, five pitches, four lengths, curve and gap guards, exact resumes and partial mix. Human intelligibility remains untested. No public SDK or schema change.

[Brief vowel overlap](../examples/sdk/offline-singing/brief-overlap.md) in offline-singing/0.2 (develop dab113b18) adjusts experimental overlap using duration and available voiced cycles. Two singers, connected and isolated entries, five pitches, one-frame edits, checkpoint and partial pitch mix checks passed. One local reversal increase remains. No public SDK or schema change.

[Vowel overlap levels](../examples/sdk/offline-singing/vowel-level.md) in offline-singing/0.2 (develop c267cfc40) adds experimental bounded attenuation within an uncurved overlap. Two singers, five pitches, two durations, one-frame edits, checkpoint and partial mix checks passed. No public SDK or schema change.

[Mixed vowels at compact scale](../examples/sdk/offline-singing/compact-wide.md) in offline-singing/0.2 (develop 81bf77d7f) adds the optional compact-wide experimental inventory. Both voices of mixed.ostf render without mapping. Three transitions, lower-only switch, resumes and partial mix verified. No public SDK or schema change.

[Unrounded IPA ɯ](../examples/sdk/offline-singing/unrounded-ku.md) in offline-singing/0.2 (develop 823f6e735) adds an optional compact-unrounded experimental inventory. Strict refusal, explicit Japanese approximation, five-language fixture, exact singer round trip, resumes and partial mix checked. No public SDK or schema change.

[Nasal to voiced stop](../examples/sdk/offline-singing/mora-stop.md) in offline-singing/0.2 (develop e7915a1dc) carries pitch and damping through the ɴ → ɡ boundary with optional +mora-stop/1 checkpoints. Two profiles, curve guards, exact resumes and partial mix checked. No public SDK or schema change.

[Medial nasal release](../examples/sdk/offline-singing/mora-release.md) in offline-singing/0.2 (develop c96d5b67f) balances ɴ before wider vowel openings in the experimental renderer. Two profiles, five vowel probes each, exact resumes and partial mix checked. No public SDK or schema change.

[Timed IPA ɴ](../examples/sdk/offline-singing/mora-nasal.md) in offline-singing/0.2 (develop 5b53e0e90) supports explicit nasal gates in the experimental renderer. Two-voice timing, rejection, resumes and partial mix verified. No automatic transcription, public SDK or schema change.

[Glide level](../examples/sdk/offline-singing/glide-balance.md) in offline-singing/0.2 (develop 0695c8881) blends semivowels with adjacent vowels. check_glide_balance.py verified six transitions, harmonic contrast, short and gapped controls, two profiles, resumes, harmony and partial mix. Some level fluctuation remains. Listening, general language support and real time are open. No public SDK or schema change.

[Semivowels](../examples/sdk/offline-singing/semivowels.md) in offline-singing/0.2 (develop 93377c2ab) independently enable timed j and w. check_semivowels.py verified harmonic contrast, vowel pitch, short timing, two profiles, resumes, harmony and partial mix. Level fluctuations remain. Listening, general language support and real time are open. No public SDK or schema change.

[Bilabial stops](../examples/sdk/offline-singing/lip-stops.md) in offline-singing/0.2 (develop 34571c0cf) independently enable timed p and b. check_lip_stops.py verified closure and release, short timing, two profiles, IPA substitution, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Voiced velar ɡ](../examples/sdk/offline-singing/velar-g.md) in offline-singing/0.2 (develop edfa4db72) supports timed U+0261 with a vowel-dependent release. check_velar_g.py verified closure, release spectrum, short timing, two profiles, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Voiced stop d](../examples/sdk/offline-singing/alveolar-d.md) in offline-singing/0.2 (develop 60e4068b2) retains periodic closure energy and releases within the authored gate. check_alveolar_d.py verified diagnostics, closure and release, short timing, two profiles, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Short vowel transitions](../examples/sdk/offline-singing/short-vowels.md) in offline-singing/0.2 (develop f8e2e785f) interpolate swept and parallel resonance states. check_short_vowels.py verified one-frame edits on both sides, endpoints, silent gap, resume, unchanged harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Vowel resonance](../examples/sdk/offline-singing/vowel-blend.md) in offline-singing/0.2 (develop 06df5d51f) compensates shared excitation energy when blending adjacent vowels. check_vowel_blend.py verified two native vowel transitions, pitch, four resumes, unchanged harmony and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Re-entry pitch](../examples/sdk/offline-singing/reentry-slide.md) in offline-singing/0.2 (develop a9d578381) spans 48 ms at marked vowel boundaries. check_reentry_slide.py verified rising and falling PCM pitch, authored curve guards, exact resumes, unchanged harmony and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Mixed-language re-entry](../examples/sdk/offline-singing/mixed-entries.md) in offline-singing/0.2 (develop 1064590ef) uses explicit IPA substitutions and existing re-entry controls for distinct lyrics. check_mixed_entries.py verified five language tags, four substitutions, tempo, pitch, harmony, resume and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Repeated vowel attacks](../examples/sdk/offline-singing/breath-variation.md) in offline-singing/0.2 (develop 0cfac96f6) vary aspiration by voice and phoneme event ID. check_breath_variation.py verified repeated attacks, pitch, dry entries, two resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Independent friction](../examples/sdk/offline-singing/friction-clock.md) in offline-singing/0.2 (develop 0d83c8350) anchors s and z noise to voice and frame. check_friction_clock.py verified one-frame changes, vowel noise, spectrum, resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Voiced consonant transitions](../examples/sdk/offline-singing/voiced-smooth.md) in offline-singing/0.2 (develop ff4eac022) scale nasal and z slides and pre-z attenuation by duration. check_voiced_smooth.py verified pulse phase, pre-z level, vowel pitch, three resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Tap duration](../examples/sdk/offline-singing/tap-smooth.md) in offline-singing/0.2 (develop c1891730f) scales vowel resonance and incoming pitch by duration. check_tap_smooth.py verified one-frame changes around 36/46 ms, six ramp boundaries, exact resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Vowel before ɾ](../examples/sdk/offline-singing/tap-carry.md) in offline-singing/0.2 (develop 97108c0b4) carries the singer’s vowel into a long voiced tap. check_tap_carry.py verified a sustained vowel control, rising pitch, compact short gate, exact resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Timed IPA ɾ](../examples/sdk/offline-singing/tap-r.md) in offline-singing/0.2 (develop cdc54d055) models a voiced tap with up to 22 ms of contact. check_tap_r.py verified strict diagnostics, two profiles, a short gate, pitch approach, exact resumes, harmony and partial mix. No public SDK or schema change. Listening, general language coverage and real time remain open.

[Phrase dynamics across rests](../examples/sdk/offline-singing/rest-dynamics.md) in offline-singing/0.2 (develop 1a472f6c7) preserve a weighted breath envelope within a lyric phrase. check_rest_dynamics.py verified 0/25/125/250 ms rests, different phrase control, exact silence, repeated-gap resumes, lower PCM and partial mix. Listening, general language coverage, real time and external engines remain open. No public SDK or schema change.

[Vowel entry after rests](../examples/sdk/offline-singing/rest-entry.md) in offline-singing/0.2 (develop 221f99001) blends aspiration over 20–100 ms rests and 50–125 ms vowels. check_rest_entry.py covered adjacent samples, five IPA vowels across two profiles, silence, exact resumes, harmony and incremental mix. Listening, general language coverage, external engines and real time remain open. No public SDK or schema change.

[Short-rest release](../examples/sdk/offline-singing/short-rest.md) in offline-singing/0.2 (develop 2609758b6) adjusts voiced release before supported IPA with 510 ms lookahead. check_short_rest.py verified 0/25/125/250 ms gaps, silence, unchanged suffix, resumes, full lead invalidation on timing edits and exact incremental mix after pitch edits. A 50 ms post-gap attack discontinuity remains. Listening, external engines and real time remain open. No public SDK or schema change.

[Held vowel dynamics](../examples/sdk/offline-singing/phrase-join.md) in offline-singing/0.2 (develop 3295b5acc) apply a shared swell and release with 1.5 s lookahead. check_phrase_join.py verified split and single PCM with vibrato, two profiles, 200 ms final notes, resumes, harmony and partial mix. The option also limits long single-note swell shoulders to 750 ms. Listening, external engines and real time remain open. No public SDK or schema change.

[Continuous vibrato](../examples/sdk/offline-singing/vibrato-join.md) in offline-singing/0.2 (develop 1da3c093a) carries phase and level followers across uncurved notes in one lyric unit. check_vibrato_join.py verified two profiles, the 600 ms threshold, single versus split PCM with matching first vowel ID and no phrase dynamics, resumes, reattack and curve guards, harmony and partial mix. Listening, external engines and real time remain open. No public SDK or schema change.

[Held high vowels](../examples/sdk/offline-singing/high-join.md) in offline-singing/0.2 (develop dd3f968ed) carry low resonance across eligible notes within one lyric unit. check_high_join.py verified single versus split PCM without vibrato, rising and falling joins, reattack and curve controls, resumes and incremental mix on both profiles. Continuous vibrato, listening, external engines and real time remain open. No public SDK or schema change.

[High-register vowel support](../examples/sdk/offline-singing/high-vowels.md) in offline-singing/0.2 (develop 2c838d3f0) mixes a glottal-driven low resonance between widely spaced formants. check_high_vowels.py measured harmonic levels on two synthetic profiles and verified low notes, four unchanged isolated vowels at MIDI 79, exact harmony, resumed PCM and incremental mix. Intelligibility, listening, external engines and real time remain unverified. No public SDK or schema change.

[Vibrato level correction](../examples/sdk/offline-singing/vibrato-level.md) in offline-singing/0.2 (develop 3cba2bc58) reduces excess sustained-vowel level modulation before phrase dynamics. check_vibrato_level.py compared two synthetic profiles and four notes. Fitted pitch differences stayed below 0.21 cents with identical attacks, curve-protected PCM, harmony and checkpoints. Incremental mix matched a fresh render. Listening, external engines and real time remain unverified. No public SDK or schema change.

[Voiced z level transitions](../examples/sdk/offline-singing/z-blend.md) in offline-singing/0.2 (develop a6a94798d) soften voiced gain independently of friction. check_z_blend.py verified reduced adjacent RMS differences at both boundaries with 5 and 1 ms strides, unchanged central PCM, harmony, vowel, resumes and incremental mix. No perceptual, external engine or real-time claims. No public SDK or schema change.

[Pre-note IPA z glide](../examples/sdk/offline-singing/z-slide.md) in offline-singing/0.2 (develop 31f8932b1) uses the preceding vowel pitch for up to 90 ms. check_z_slide.py measured both directions and verified exact resumed audio, unchanged harmony, incremental mix and authored curve protection. Perceptual quality, external engines and real time remain unverified. No public SDK or schema change.

[Timed IPA z](../examples/sdk/offline-singing/fricative-z.md) in offline-singing/0.2 (develop 4da852fc4) combines friction and voicing. check_fricative_z.py verified a 200-frame gate, 349.23 Hz energy, unsupported diagnostic, exact vowel resumes, partial mix and unchanged lower PCM. No listening, real-time or external engine claims. No SDK API or schema change.

[Timed IPA ɕ](../examples/sdk/offline-singing/fricative-sh.md) in the offline-singing/0.2 example (develop 99f181f90) adds sustained friction. check_fricative_sh.py verified contrast with s and t͡ɕ, diagnostic, resumes and exact partial mix. Two singers retained ɕ/s and timing on a five-language fixture with explicit approximations. Listening, free text and real time remain open. No SDK API or schema change.

[Timed IPA t͡ɕ](../examples/sdk/offline-singing/affricate-tch.md) in the offline-singing/0.2 example (develop 242dba087) uses a palatal release. check_affricate_tch.py verified contrast with t͡s, compact short gates, diagnostic and checkpoint behavior, exact partial mix and unchanged five-language fixture PCM. Listening, kana inference and real time remain open. No SDK API or schema change.

[Timed IPA t͡s](../examples/sdk/offline-singing/affricate-ts.md) in the offline-singing/0.2 example (develop a7e968123) treats the affricate as one event. check_affricate_ts.py verified closure and friction, strict diagnostics, compact mapping, vowel resume and exact partial mix. Listening, kana conversion and real time remain open. No SDK API or schema change.

[Timed IPA t](../examples/sdk/offline-singing/alveolar-t.md) in the offline-singing/0.2 example (develop 5e3f37876) shares stop timing logic with k. check_alveolar_t.py verified distinct burst spectra, short gates, strict diagnostics, vowel resumes and exact partial mix. Listening, affricates and real time remain open. No SDK API or schema change.

[Explicit IPA kʲ](../examples/sdk/offline-singing/palatal-k.md) in the offline-singing/0.2 example (develop dfe74d9ee) carries the palatal release into a resumed vowel. check_palatal_k.py verified diagnostics, ordinary k identity, two singer profiles, early harmonics and exact incremental mix. Listening, kana inference and real time remain open. No SDK API or schema change.

[Timed IPA k](../examples/sdk/offline-singing/velar-k.md) in the offline-singing/0.2 example (develop fc5459441) adds closure, burst and breath release. check_velar_k.py verified strict diagnostics, short compact gates, vowel resumes and incremental mix equality. Listening, palatalization and real time remain open. No SDK API or schema change.

[Parallel nasal closure](../examples/sdk/offline-singing/nasal-closure.md) in the offline-singing/0.2 example (develop d1ff2de71) blends into fixed nasal resonances over up to 24 ms. check_nasal_closure.py verified ten vowel probes and exact two-voice partial rendering after a shared lyric edit. Listening and real time remain open. No SDK API or schema change.

[Parallel nasal release](../examples/sdk/offline-singing/nasal-blend.md) in the offline-singing/0.2 example (develop 7d29918bd) uses two fixed resonator banks for up to 24 ms. check_nasal_blend.py verified source phase, ten vowel level probes, lower PCM and exact incremental mix. PCM period excursions decreased in two measured joins. Listening and real time remain open. No SDK API or schema change.

[Pre-note nasal pitch](../examples/sdk/offline-singing/nasal-slide.md) in the offline-singing/0.2 example (develop a39f9a737) carries pitch into m/n. check_nasal_slide.py verified 90 ms contours, timing, curves, resumes and incremental mix. Both controls and slides exhibit elevated period-based estimates at 110 ms. Transition accuracy and listening remain open. No SDK API or schema change.

[Pitch between distinct vowels](../examples/sdk/offline-singing/syllable-slide.md) in the offline-singing/0.2 example (develop a6d56d528) uses at most 72 ms of anticipation. check_syllable_slide.py verified rising and falling PCM pitch, curve protection, unchanged lower voice and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Repeated vowel articulation](../examples/sdk/offline-singing/reattack.md) in the offline-singing/0.2 example (develop 8b6de7024) uses per-voice event IDs and glottal-repeat-state-le/1. check_reattack.py verified bounded PCM change, preserved held lyric, restart and incremental mix equality. Listening and real time remain unverified. No SDK API or schema change.

[Vowel entry](../examples/sdk/offline-singing/vowel-entry.md) in the offline-singing/0.2 example (develop 75dc52e05) uses glottal-entry-state-le/1 for bare vowels. check_vowel_entry.py verified 125 ms and 25 ms gaps, consonant bypass, origin, two resumes and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Soft endings](../examples/sdk/offline-singing/soft-ending.md) in the offline-singing/0.2 example (develop 6570711e5) change closure duration and aspiration on final vowels. check_soft_ending.py verified six level and pitch windows, three vowel spectra, 75 ms bypass and incremental mix equality. Listening and real time remain unverified. No SDK API or schema change.

[Phrase dynamics](../examples/sdk/offline-singing/dynamics.md) in the offline-singing/0.2 example (develop a66e3a3f3) adds glottal-phrase-state-le/1 and 260 ms lookahead. check_dynamics.py verified five pitch and level windows, gap reset, unchanged lower PCM, origin invariance and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Timed IPA ɸ](../examples/sdk/offline-singing/bilabial.md) in the offline-singing/0.2 example (develop 43add5755) uses lip friction with an airflow transition. check_bilabial.py verified strict diagnostics, explicit compact ɯ → u approximation, legacy h, vowel resumes and exact incremental mix. No automatic pronunciation, listening validation, SDK API or schema change.

[Timed IPA h](../examples/sdk/offline-singing/aspirate.md) in the offline-singing/0.2 example (develop ebed26b10) adds glottal-air-state-le/1 for up to 18 ms of airflow into the vowel. check_aspirate.py verified strict diagnostics, compact and extended timing, two exact checkpoint resumes and incremental mix equality. No automatic allophones, listening validation, SDK API or schema change.

[Delayed vibrato](../examples/sdk/offline-singing/vibrato.md) in the offline-singing/0.2 example (develop 1ad1c651f) preserves authored curves and requires 600 ms of vowel/note overlap. check_vibrato.py verified delayed PCM motion, origin independence, lower reuse and exact incremental mix. Listening, external engines, multilingual generalization and real time remain unverified. SDK API and score schema unchanged.

[Voiced n and m](../examples/sdk/offline-singing/nasal-n.md) adds optional timed IPA n and independent m/n inventory switches in the experimental Python engine. Windows checks covered spectral contrast at fixed pitch, timing, prior m-only audio, incremental restoration and lower reuse. No score schema or transport change.

[Voiced m](../examples/sdk/offline-singing/nasal.md) optionally adds timed IPA m to the Python glottal engine inventory. Two singer profiles, strict refusal on the original inventory, nasal pitch, rest reset and resume points were checked on Windows. No automatic text conversion, score schema or transport change.

[Sibilant onset](../examples/sdk/offline-singing/sibilant.md) adds optional s friction bands and vowel airflow to the glottal example engine. Windows checks covered spectral distribution, two onset lengths, rest reset and exact resumed PCM. No schema, IPA inventory or transport change.

[Legato](../examples/sdk/offline-singing/legato.md) optionally eases a repeated vowel across adjacent note gates in the Python glottal engine. Windows tests verified ascending and descending joins, protection of multi-point pitch curves and exact checkpoint recovery. Listening evaluation pending. No schema or transport change.

[Glottal excitation](../examples/sdk/offline-singing/glottal.md) is opt-in in the Python example engine. A distinct engine identity and opaque state support aspiration, smoothed dynamics and phrase-end release. Windows tests verified note targets, unchanged baseline WAV and exact partial PCM/state restoration. No score schema or engine transport change.

[Vowel level dips](../examples/sdk/offline-singing/vowel-gaps.md#levels) adds optional --level-dips to the offline-vowel-gaps/1 reader. Windows tests covered 5–40 ms block runs, quiet references, DC offset, note joins and exact gap precedence. Default output, engine protocol and score schema unchanged.

[Vowel gaps](../examples/sdk/offline-singing/vowel-gaps.md) reports exact zero runs of at least 96 frames on supported 48 kHz vowel spans. Windows checks covered note joins, exclusions and withholding overlapping pitch estimates. The experimental reader changes neither the score schema nor the engine protocol.

[Pitch uncertainty](../examples/sdk/offline-singing/compare-pitch.md#confidence) adds optional reasons to uncertain results in offline-pitch-comparison/1. Windows checks covered DC offset, shorter periods, tied minima and unsupported vowels. Six previous engine comparisons reproduced. No score schema or engine transport change.

[Two-engine pitch comparison](../examples/sdk/offline-singing/compare-pitch.md) reads trusted offline-singing/0.2 stems by voice ID and absolute frame. Windows checks verified six 250–500 Hz target-relative estimates, distinct origins, latency compensation, silence and lower reuse. No schema or engine transport change.

[Pitch plan](../examples/sdk/offline-singing/pitch-plan.md) adds optional offline-pitch-plan/1 per voice to the Python example host inspection and render reports. Windows checks measured a rising and falling vowel at six positions and verified exact mix equality after curve edits. No engine transport or schema change.

[Multi-note vowel reselection](../examples/sdk/offline-singing/melisma.md#reselect) supports explicit ipa-choice/3 noteIds and symbolIndices in offline-selection/1. Windows tests measured three pitches and verified stale choice refusal, lower reuse and exact mix equality. No schema or engine transport change.

[Unavailable alternatives](../examples/sdk/offline-singing/preflight.md#timing-recovery) add noAlternativeReason and, for retimed groups, the full timingChange to preflight and selection recovery. Windows tests covered partial split failure, merged pre-roll, a tempo crossing and explicit retry. No score schema or engine protocol change.

[Offline selection recovery](../examples/sdk/offline-singing/selection.md#recovery) adds optional offline-selection-recovery/1 data to conflicting selection errors. Windows tests verified a two-engine retry without another preflight, changed tempo, resolved units and duplicate rejection. Unselected means absent from the file. No score schema or engine protocol change.

[Rerouted selections](../examples/sdk/offline-singing/selection.md) report all conflicting saved rows in a structurally valid offline-selection/1 batch. A second inspection finds newly unsupported units. Windows Python and Node.js probes verified unchanged lead reuse, 256-frame latency compensation, unequal tails and exact restoration. No schema change.

[Explicit selections](../examples/sdk/offline-singing/selection.md) in the Python offline-singing/0.2 example bind offline-selection/1 rows to fresh voice requests and offered IPA sequences. Windows tests covered held vowels, stale input refusal and partial/full PCM equality. Engine identity relies on declared capabilities. No public SDK or score schema change.

[Offline preflight](../examples/sdk/offline-singing/preflight.md) aggregates unresolved phonemes after mapping across valid offline-singing/0.2 routes. Strict CLI failures return offline-preflight/1 JSON and status 2 before any render. Same-language suggestions remain advisory. Malformed input and other capability errors are not aggregated. No public SDK, score or engine protocol change.

[Voice-specific IPA files](../examples/sdk/offline-singing/voice-choices.md) bind independent ipa-choice/5 policies to voice IDs and report missing IPA for every candidate in the experimental offline-singing/0.2 host. A five-tag synthetic duet verified singer switching, isolated preference edits and agreement with shared policy inspection. No public SDK, score or engine protocol change.

[Ranked IPA](../examples/sdk/offline-singing/ranked.md) in experimental ipa-choice/5 selects the first complete authored same-language candidate supported by a singer before trying explicit approximation on the primary. Two synthetic singers, an incremental vowel edit and restoration passed on a Japanese example. Held-note selection was inspected. No public SDK, score or engine protocol change.

[Post-s vowel onset](../examples/sdk/offline-singing/onset.md) adds optional --soft-onset to the experimental Python example engine. The profile saves the leading s duration in an opaque checkpoint. Three s lengths, a short vowel, a gap and a causal resume were tested. No public SDK, score or host protocol change. Perceived quality remains unverified.

[Leading s transition](../examples/sdk/offline-singing/join.md) adds optional --soft-s to the experimental Python formant engine. A bounded release before the next lyric preserved timed gates and matched fresh rendering after edits. Only the example engine changed. No new score, SDK API or process requirement. Perceptual quality is untested.

[Pitch after note-off](../examples/sdk/offline-singing/coda.md) adds optional hold-last-frame/1 negotiation to the experimental offline-singing/0.2 process examples. Two independent engines retained the final in-gate pitch for a crossing phoneme. The downstream s was separately timed and diagnosed on the limited engine. No score or public SDK declaration change. General pronunciation quality remains untested.

[Per-voice endings](../examples/sdk/offline-singing/voice-ends.md) in the experimental offline-singing/0.2 host use optional --voice-ends and offline-mix/2 to preserve individual tails. Five synthetic voices matched the sample reference and a fresh mix. A later note with a shorter release did not truncate the lower voice. Six to eight voices remain untested. No public SDK, score or engine wire change.

[Fixed WAV origin](../examples/sdk/offline-singing/origin.md) adds --start-frame and planned body and stem lengths to the experimental offline-singing/0.2 host. An earlier fourth consonant and three retained voices matched full rendering. The separate per-voice ending example covers five voices. No public SDK, score or wire change.

[Three voices](../examples/sdk/offline-singing/trio.md) in the offline-singing/0.2 example host match prior verified stems by voice ID. Added, removed and reordered voices, a lower engine switch and a middle partial edit passed with synthetic engines. The separate start-frame example covers four voices. No public SDK or wire change.

[Aligned voice mix](../examples/sdk/offline-singing/held-duet.md) adds optional --mix to the offline-singing/0.2 example host. The offline-mix/1 sidecar records common placement and individual tail lengths. Two independent synthetic engines matched the full signed PCM reference and incremental edit. No public SDK, score or wire change. The separate trio example extends this check to three voices.

[Singer switching](../examples/sdk/offline-singing/switch.md) in experimental ipa-choice/4 selects one IPA per original event before repeating the held vowel across notes. Explicit compact mapping, unsupported diagnostics, harmony reuse and exact WAV restoration passed with two synthetic profiles. No change to the score, public SDK or engine protocol. Language quality remains untested.

[Held vowels](../examples/sdk/offline-singing/sustain.md) in the experimental offline-singing/0.2 host project a selected unassigned IPA vowel onto consecutive notes in one alignment. Both engines matched their own split-event WAV references on two voices. The harmonic probe silenced and reported s. No public API, schema or wire change. General pronunciation and real-time operation remain unverified.

[Melisma](../examples/sdk/offline-singing/melisma.md) in ipa-choice/3 binds a selected IPA sequence to contiguous, explicitly owned note events. The Extended example sustained the vowel across two joins. Gaps and unresolved note ownership remain unsupported.

[Per-voice IPA alternatives](../examples/sdk/offline-singing/choices.md) select written, equal-length token sequences before singer mapping. Version 1 retains its original boundaries. [Explicit single-note timing](../examples/sdk/offline-singing/timing.md) in ipa-choice/2 allows unequal counts with authored tick boundaries. It rejects gaps and multi-note partitions.

[Singer switching](../examples/sdk/offline-singing/mapping.md) projects timed IPA through optional exact engine and language rules. The two synthetic profiles preserved all 12 event intervals. Existing placement diagrams remain valid. Language inference and tone synthesis are outside this experiment.

[Partial singing renders](../examples/sdk/offline-singing/range.md) reuse checked local PCM for deterministic independent phonemes. Five edits matched ten reference WAVs on Windows. [Causal engines without lookahead](../examples/sdk/offline-singing/continuous.md) can opt into checkpoint restoration. A formant example matched six full stems and their states across three edits. [Bounded lookahead](../examples/sdk/offline-singing/lookahead.md) adds opt-in vowel transitions and prefix verification. Four WAVs and states matched full renders. The original placement diagram still describes whole stems.

[Offline singing 0.2 experiment](../examples/sdk/offline-singing/negotiation.md) adds per-voice capability queries, preflight refusal, synthetic delay compensation and retained tails. Source-clock figures still apply. Placement is measured with probes only.

[Offline singing I/O draft](../examples/sdk/offline-singing/README.md) covers timed phonemes, pitch curves and placed PCM for two test engines. It leaves the earlier preview and its figures unchanged. No stable API or specification change.

[Internal Python singing preview](../examples/sdk/singing/README.md) renders a bounded constant-tempo IPA subset to PCM and writes a lyric SMF example. Timed vocal performances, full language coverage, live switching and native project conversion remain open. Existing window diagrams still describe the unchanged SDK readers.



Los informes de apertura de C, Python y TypeScript devuelven verifiedExternalAssets si los bytes autorizados coinciden con el Manifest. Para escuchar el audio conservado se comprueban también el render seleccionado y el decodificador.

La vista previa de restauración de la API Plugin vincula el motor observado con un OSTFP revisado, un dispositivo activo seleccionado y la identidad del estado guardado. Si el proyecto guarda un espacio de nombres, la observación debe coincidir. El host comprueba por separado la compatibilidad de versiones y la restauración efectiva. [Comprobación previa a la restauración nativa](SDK_ADOPTION.md#check-native-restore-before-loading-a-plug-in)

La prueba de SDK 1.1.27 coteja estados por operación y ubicaciones de diagnóstico en Python, JavaScript y Package C. La coincidencia del receptor, la aplicación nativa, la verificación de salida estática y la reproducción del WAV conservado tienen pruebas separadas.

El analizador C++17 de Portable DSP procesa un canal en ventanas de 1024 muestras con salto de 256. Quedan por verificar los tiempos en el host y la sincronización multicanal.

El perfil espectral C++17 mide potencia media y máxima por celda y compara bandas entre pasajes. No clasifica ni elimina ruido.

El ejemplo WAV de Python sitúa candidatos de voz en fotogramas originales con un proveedor local de Windows. Quedan fuera la separación de hablantes, las letras cantadas y la incorporación a la partitura.

La vista de letras WAV acepta estimaciones de habla o líneas asignadas a regiones separadas. JSON conserva posiciones. LRC omite finales y palabras temporizadas. Falta validar canto y adopción en Core.

El ejemplo Python PCM16 mide regiones y subidas rápidas por separado. Las letras suministradas comparten umbral de salida y duración activa mínima. No clasifica ni repara sonidos.

El analizador estéreo C++17 recibe pares sincronizados y mide correlación sin retardo, valor eficaz Mid y Side, potencia y fase por frecuencia. Quedan por verificar los plazos del host y la sincronización entre dispositivos.

El medidor C++17 suma potencias de celdas contiguas en mono, Mid, Side o estéreo. Ajusta ataque, caída y retención del máximo eficaz cada 256 muestras.

Portable DSP 2026.12.20-rc.2 incorpora una referencia Python PCM16 de sonoridad v1 y una prueba C++ de 32 a 512 fotogramas. Queda pendiente la verificación en un DAW.

El ejemplo audio-analysis compara ataques por RMS y espectro en cuatro solos de MusicNet. El detector experimental solo genera métricas.

El estudio temporal de audio-analysis mide el desfase en fotogramas y separa los pares fijos de los nuevos emparejamientos. No modifica las guías.

El ejemplo audio-analysis compara la estimación individual por forma de onda y espectro con picos originales y adelanto fijo. Devuelve fotogramas y evidencia sin editar el audio.

El ejemplo audio-analysis registra las decisiones de umbral y separación por pico, clasifica las omisiones y detecciones adicionales y compara dos métodos sin conexión. Las guías no cambian.

El ejemplo audio-analysis mide aumentos espectrales sostenidos y sigue coincidencias de bajo nivel por fotograma de origen. No modifica las guías.

El ejemplo audio-analysis mide primeras diferencias cerca de picos espectrales y registra inicios breves perdidos y recuperados. La comparación no modifica las guías.

El ejemplo audio-analysis mide variación de frecuencia dominante, armónicos comunes y caídas de nivel. Sigue ataques repetidos sin modificar las guías.

El ejemplo audio-analysis rastrea las repeticiones omitidas hasta los fotogramas de origen y compara ajustes de tiempo y picos débiles sin modificar las guías.

El ejemplo audio-analysis compara igual número de picos por cambio de fase o altura relativa y sigue repeticiones con pequeñas caídas de nivel. No modifica las guías.

El ejemplo audio-analysis compara cambios de fase en distintas bandas durante el mismo intervalo con una selección de igual tamaño. Las guías no cambian.

El ejemplo audio-analysis compara seis tomas de piano con cuatro repeticiones cada una e informa recuentos por intérprete, F1 medio por toma y resultados al excluir cada grabación.

El ejemplo audio-analysis mide el nivel local y las primeras diferencias y contrasta los candidatos de fase con notas activas sin cambiar las guías.

El ejemplo audio-analysis mide el crecimiento de parciales en bandas fijas y compara aciertos y candidatos sin coincidencia en cada toma.

El ejemplo audio-analysis mide picos emergentes en detecciones base y candidatos de fase con las mismas ventanas.

El ejemplo audio-analysis compara el contraste y el aumento de transitorios en candidatos y picos de flujo sin mover eventos.

El ejemplo audio-analysis compara ataques con desplazamientos fijos e informa nuevas coincidencias y errores de los pares originales.

El ejemplo audio-analysis sigue aciertos ganados, perdidos y reasignados al desplazar los ataques de piano, incluidas las repeticiones.

El ejemplo audio-analysis compara retrasos selectivos y uniformes mediante el nivel eficaz previo y distingue detecciones tardías y anticipadas.

El ejemplo audio-analysis compara el inicio de piano, flauta, violín y violonchelo por grabación e intervalo con errores de pares fijos.

El ejemplo audio-analysis sigue repeticiones de cuerda y errores con signo antes y después de adelantar 10 ms en otros fragmentos.

El ejemplo audio-analysis sigue repeticiones de cuerda y compara las clases de picos rechazados a 20 y 50 ms.

El ejemplo audio-analysis compara cuatro métodos de selección de picos débiles en cuerdas con igual número de adiciones por fragmento.

El ejemplo audio-analysis compara cantidades iguales de picos débiles a tres distancias mínimas de los ataques de cuerda conservados.

El ejemplo audio-analysis compara el filtrado de picos débiles con cero o cinco adiciones fijas en otros fragmentos de cuerda.

El ejemplo sin conexión onset-pitch-ceiling/1 comparó cuatro límites en 519 ventanas de flauta y violonchelo. Con 1400 Hz se ganaron 66 aciertos y se perdió uno frente a 700 Hz. El control armónico perdió otro acierto agudo. Sin cambiar el límite inicial.

El ejemplo sin conexión onset-ceiling-context/1 encontró 104 conflictos de octava en 643 ventanas. Conservar la opción baja en caso de duda recuperó dos aciertos y perdió 29 agudos. Sin cambios automáticos.

El ejemplo sin conexión onset-adjacent-period/1 comprobó seis centros. Exigir menor diferencia en ambos lados conservó una corrección y redujo los descensos erróneos de cuatro a dos. Hubo 427 aciertos frente a 428 originales.

El ejemplo sin conexión onset-period-transfer/1 comparó 544 centros de flauta y 99 de violonchelo. Ningún fallo elegible era recuperable. Las cinco comparaciones bilaterales perdieron el mismo acierto de flauta. Dos aciertos del límite bajo quedaron fuera.

El ejemplo sin conexión onset-shared-drift/1 conservó la razón de frecuencias con tres desplazamientos comunes en 12 ventanas. Todos coincidieron con las decisiones independientes, recuperando un acierto y perdiendo tres al comparar ambos lados.

El ejemplo sin conexión onset-period-drift/1 encontró ambos candidatos en las 12 ventanas vecinas. Exigir menor diferencia en ambos lados mantuvo una corrección y perdió tres aciertos frente a dos con periodos fijos.

El ejemplo sin conexión onset-double-period/1 encontró 545 mínimos cercanos entre 596 estimaciones iguales. Con apoyo armónico corrigió un error de octava y perdió cuatro aciertos en los mismos pasajes. Sin corrección automática.

El ejemplo sin conexión onset-band-validation/1 conservó 96 aciertos agudos en 1087 centros de otros pasajes. Ninguno de los 135 conflictos permitía recuperar un acierto. Ambas búsquedas erraron una octava en el violín 2659.

El ejemplo sin conexión onset-octave-bands/1 midió 2184 columnas en 104 conflictos. La votación de 21 ventanas perdió cinco aciertos agudos. En los mismos pasajes la prueba posterior de extremos recuperó uno sin pérdidas.

El diagnóstico sin conexión onset-half-period/1 encontró dos mínimos de flauta apenas por encima de 700 Hz. Residuo y armónicos recuperaron cinco octavas bajas sin perder los 135 aciertos aptos. Otros tres casos marcados siguieron fuera de margen. Sin cambios predeterminados.

El estudio sin conexión onset-signed-offsets/1 estimó 153 de 345 ventanas de flauta y violonchelo. En 151 con contexto, limitar la revisión a cambios evitó dos falsas alarmas y omitió 41 de 42 desviaciones. Sin aplicación automática.

El ejemplo sin conexión onset-boundary-validation/1 evaluó 571 ventanas en otros pasajes de las mismas cuatro grabaciones. La regla omitió ambas desviaciones y marcó un acierto. Sin aplicación automática.

El ejemplo sin conexión onset-period-harmonics/1 repitió 12 casos de violonchelo. La revisión exploratoria de notas y picos vecinos marcó dos de tres errores y ninguno de nueve aciertos. Sin edición automática.

El ejemplo sin conexión onset-period-context/1 cotejó ambos lados en 476 ausencias de 786 ventanas de cuerdas. Al comprobar también el pico quedaron 12 casos, nueve a ±25 cents y tres con diferencias superiores a 100 cents.

El ejemplo sin conexión onset-period-limits/1 compara umbrales en 786 ventanas originales de violín y violonchelo. Reintentar con 0,3 recuperó 133 aciertos y añadió 15 errores de octava. Se mantiene el valor inicial.

El ejemplo sin conexión onset-search-transfer/1 compara límites de búsqueda en 458 notas aisladas de seis grabaciones de flauta, violín y violonchelo. Ninguna toma de piano cumplió el criterio. Las alturas son nominales.

La comparación sin conexión onset-octave-boundary/1 mantuvo la regresión desde 5 kHz. Con 294 Hz sintéticos e interferencia desde 4704 Hz, buscar desde 4,5 kHz recuperó los 72 casos aplazados dentro de 25 cents. Sin cambios predeterminados.

El ejemplo sin conexión onset-octave-probe/1 comparó el pico y su suboctava aparte del estimador habitual. Quedaron sin decidir todas las transiciones, incluidos 176 errores en notas altas breves.

El ejemplo sin conexión onset-octave-context/1 reutilizó 19 centros sintéticos. Tras comprobar el espectro central, 27 de 38 tonos estables quedaron dentro de 25 cents y las 114 transiciones quedaron sin decidir.

En el ejemplo sin conexión onset-noise-phase/1 con amplitud y fase variables, 833 de 1152 ventanas sintéticas quedaron dentro de 25 cents frente a 599 con el método secuencial. Las alertas incluyeron 17 mejoras y dos pérdidas.

En el ejemplo sin conexión onset-noise-joint/1, el ajuste conjunto elevó de 16 a 183 los aciertos dentro de 25 cents en 216 pares sintéticos de igual amplitud y fase inicial.

El ejemplo sin conexión onset-noise-multi/1 alcanzó un error de hasta 25 cents en 285 de 324 ventanas con dos o tres armónicos añadidos y 16 de 216 pares cercanos. Los 216 controles reprodujeron el análisis anterior.

En el ejemplo sin conexión onset-noise-peaks/1, la mediana del error absoluto de potencia del ruido bajó de 9,37 a 0,16 dB. Repetir el análisis en una copia elevó de 96 a 288 los aciertos dentro de 25 cents en 324 ventanas sintéticas.

En el ejemplo sin conexión onset-noise-covariance/1, la corrección condicional elevó de 477 a 585 los casos dentro de 25 cents entre 648 ventanas sintéticas con dos grupos de semillas de ruido.

En el ejemplo sin conexión onset-noise-shapes/1, 237 de 324 ventanas sintéticas quedaron dentro de 25 cents. El ruido de sumas adyacentes no mejoró. El acceso desde dispositivos y LLM está en planificación.

En el ejemplo sin conexión onset-noise-grid/1, la compensación del ruido blanco elevó de 108 a 129 los aciertos dentro de 25 cents entre 285 casos sintéticos. Faltó el periodo inicial en los 45 casos a −6 dB.

En el ejemplo sin conexión onset-tone-controls/1, verificar el doble del periodo elevó de 62 a 75 los casos dentro de 25 cents entre 75 pruebas sintéticas. Otra fundamental débil produjo un error de octava.

El ejemplo sin conexión onset-string-ranks/1 comparó 130 de 154 pares. Tres de siete cambios superiores a 50 cents invirtieron el orden en una toma. Cuatro quedaron en la misma celda o la contigua.

El ejemplo sin conexión onset-string-boundary/1 conservó 39 casos de orden común al silenciar 142 muestras y 35 al desplazar ventanas. Los tres métodos conservaron los mismos 58 conjuntos completos.

El ejemplo sin conexión onset-string-windows/1 conservó 32 conjuntos completos y recuperó 27 de 45 con un mínimo de 60 Hz y una ventana larga de respaldo. Solo mide cobertura.

En el ejemplo sin conexión onset-string-harmonics/1, 45 de 77 candidatos no tenían picos dominantes completos y otros 12 carecían de orden armónico común. Dos de los tres casos continuos coincidieron con ataques. No se aplicó veto.

El ejemplo sin conexión onset-string-audit/1 evaluó 24 tramos mono de cuerda. A 20 ms, 44 de los 61 falsos positivos adicionales estaban en notas sostenidas a más de 50 ms del inicio evaluado más cercano. Sin edición automática.

El ejemplo sin conexión audio-analysis/2 admite hasta 1920000 fotogramas por solicitud. Conserva ventanas de tono e historial de ataques entre lecturas y los reinicia en cada solicitud.

El ejemplo audio-analysis/1 vincula altura, ataques, tempo y sonoridad integrada a fotogramas originales, evidencias e intervalos sin analizar. La partitura y la posición explícita permiten Source Ticks racionales. Las guías aprobadas se separan del renderizado WAV y la edición de la partitura.

El contrato portable-dsp.loudness/1 cubre mono y estéreo a 44,1 y 48 kHz, selección, fotogramas procesados, unidades y ausencias. En directo ofrece picos, M, S y máximos. La integrada y LRA se calculan fuera de línea. El informe WAV incluye el SHA-256 del PCM seleccionado.

Los ejemplos de Python sin conexión permiten reutilizar ventanas de tono según el resumen del PCM decodificado y los ajustes. La caché limitada en memoria no verifica la identidad del archivo completo.

El prototipo de Audio Analysis en Python mide pico, valor eficaz y tono dominante en una ventana PCM. El análisis WAV y la transposición sin conexión comparten el estimador. Se mantienen la API instalada y el formato de archivo.

Un pentagrama en clave de sol, de 1 a 64 compases de 4/4 por defecto, 120 BPM y 480 PPQ. Cada voz admite hasta 512 notas MIDI (0–127) en una rejilla de 240 ticks. Activa los acordes al crear y volver a abrir para agrupar de 2 a 8 alturas distintas con idénticos extremos en una voz. Añade la voz inferior para superponer ritmos independientes en dos pistas. Entrega ambas listas completas en cada edición. Omitir la voz inferior existente da error. Una lista inferior vacía escribe silencios. No se admite la edición directa de OSTFP.

Escribe un sistema de piano con una voz por mano. Indica todas las notas de ambas manos y la lista completa de identificadores que se mostrarán en el pentagrama opuesto. Una lista vacía restablece la posición original. Se mueven todos los segmentos ligados sin cambiar la mano, la pista, la altura ni el tiempo. Cada mano admite acordes en la misma rejilla que la melodía. Solo se reabren resultados exactos de las funciones de melodía y piano del SDK. Se devuelve un archivo independiente. No se dibuja la partitura ni se modifica un OSTFP existente.

En la edición de melodía y piano, activa el puntillo para usar pasos de 120 ticks. La duración restante en el compás debe coincidir exactamente con la figura. La corchea con puntillo comienza en una división de corchea. Las negras y blancas con uno o dos puntillos comienzan en un pulso. Los silencios no llevan puntillo. Al reabrir se mantiene este modo si hay puntillos o semicorcheas. En otro caso se usan 240 ticks. Desactivarlo recupera las ligaduras de la rejilla original y rechaza posiciones fuera de ella.

Cada pulso seleccionado abarca 480 ticks en una pista. Escribe tres corcheas en lugar de dos o cinco semicorcheas en lugar de cuatro. Cada división dura 160 o 96 ticks, respectivamente. Los huecos se rellenan con silencios. Las notas de un acorde comparten posición y las sostenidas se ligan sin nuevos ataques. Omite la lista para mantener los grupos o entrega la lista completa para sustituirlos. Una lista vacía los elimina. Se rechazan notas fuera de la nueva rejilla, pulsos duplicados en una pista, grupos anidados y otras proporciones.

Reemplaza las armaduras y los nombres de notas en un archivo exacto del editor del SDK. Empieza en el compás cero y ordena los cambios de forma ascendente. Los valores positivos indican sostenidos y los negativos bemoles. Indica una letra solo para las notas que quieras escribir de una forma concreta. La altura MIDI determina la octava y la alteración. Las alteraciones se comparten entre voces en el mismo compás, pentagrama, octava y letra. Una ligadura conserva la escritura sin repetir la alteración. Las ediciones posteriores conservan el nombre si se mantienen el identificador y la altura. Dos listas vacías restauran las reglas originales.

Para melodía y piano, indica ternas ordenadas de índice de compás, numerador y denominador desde el compás cero. Sin meters, se usa 4/4 al crear o se conserva el mapa anterior al editar. Las notas mantienen sus ticks absolutos. Se rechaza acortar la partitura si queda alguna nota fuera. Los grupos irregulares requieren pulsos de negra en 3/4 o 4/4. Vuelve a generar las barras tras cambiar el compás.

Sustituye las repeticiones de una melodía o partitura de piano del SDK. Numera desde cero y excluye el compás de fin. Ordena los intervalos sin solaparlos y elige de dos a ocho pasadas. Con casillas, la primera pasada incluye la primera casilla y la segunda salta de la parte común a la segunda casilla.

Usa el plan finito para escuchar las repeticiones. Las notas originales conservan el orden escrito. Los compases continuos comparten una Visit. Un salto corta las notas sostenidas sin repetir ataques anteriores. No se admiten repeticiones anidadas.

Agrupe al menos dos compases completos con silencios de compás en todas las voces. Use intervalos ordenados sin solapamiento, desde cero y con fin exclusivo. Separe los cambios de armadura, compás y navegación. Excluya anacrusas y compases finales abreviados. Quite la agrupación antes de insertar notas o silencios manuales.

El SDK en desarrollo puede proponer más silencios de varios compases. Por defecto solo devuelve grupos guardados. Con true añade los tramos máximos de al menos dos compases completos en silencio en todas las voces. Mantiene los límites guardados. Revise la lista conjunta antes de aplicarla. La lectura no modifica la partitura.

OSTF 6.0.0 no garantiza la agrupación de silencios. El SDK publicado 1.1.25 lee D6-113 en desarrollo y migra los grupos antiguos al editar. La copia de desarrollo del SDK 1.1.26 conserva la codificación hasta la migración explícita. La exportación a la edición publicada exige permiso para perder la agrupación visual.

~~~text
examples/sdk/notation-melody/compatibility.py
PPQ 480    | 4/4 × 5 (twice) | 3/4 × 3 |
written      0 480 9600 12480
performed    0 480 9600 10080 19200 22080     end 23520
~~~

Elija una voz y un compás contado desde cero. Indique la posición dentro del compás y la duración en ticks. Cada fila escribe un silencio. Use filas contiguas para dividirlo o una fila más larga para unir varios. En compases con denominador ocho cada silencio debe caber en un grupo de pulsos.

Sustituya todos los silencios manuales a la vez. Una lista vacía restaura la agrupación automática y los silencios de compás completo. Quite las filas afectadas antes de insertar notas o grupos irregulares. No hace falta convertir las partituras existentes. Los editores anteriores pueden rechazar silencios manuales.

Indique el ID de nota de Core y la distancia desde su inicio a 480 ticks por negra. Elija una posición interior en la rejilla de semicorcheas o una división de un grupo irregular existente. Se divide todo el acorde de esa voz. El SDK puede añadir ligaduras según el compás.

Sustituya todas las divisiones manuales a la vez. Una lista vacía restaura la agrupación automática. Quite las alteraciones de cortesía antes de eliminar sus posiciones. Las partituras existentes no requieren conversión. Los editores anteriores pueden rechazar las divisiones manuales.

Seleccione el ID de nota de Core para el primer segmento ligado o el ID de un adorno individual. Muestre la alteración sola, entre paréntesis o entre corchetes. El signo sigue la escritura y la transposición sin cambiar la reproducción.

Para una ligadura de prolongación entre compases, indique el ID de nota de Core y el índice del compás de llegada desde cero. La anacrusa cuenta como cero. El signo permanece al inicio de ese compás aunque cambien las divisiones anteriores. Quite el signo antes de eliminar la continuación. Las filas de tres campos siguen siendo válidas.

Para marcar una continuación ligada dentro del compás, añada su posición en ticks desde el inicio del compás. Una negra equivale a 480 ticks. Si omite la posición, se usa el inicio del compás. Debe existir una continuación de esa nota en dicha posición. Quite el signo antes de reagrupar si la continuación va a desaparecer.

Sustituya todos los signos de cortesía a la vez. Una lista vacía restaura la visualización automática. Quite el signo antes de eliminar su nota. No hace falta convertir las partituras existentes.

Use los ID de nota de Core para colocar adornos antes del primer segmento ligado o después del último. Se respeta el orden de entrada a cada lado de cada nota. Cada adorno hereda el pentagrama, la voz y la posición de su ancla.

Sustituya todos los adornos o elimínelos con una lista vacía. La figura y la barra no consumen tiempo. Las notas de reproducción de Core se conservan. El anfitrión decide cuándo tocar los adornos.

En partituras con adornos, las alteraciones siguen la altura escrita por pentagrama y octava, partiendo de la armadura en cada compás. En un mismo instante se leen los adornos posteriores de la nota anterior, los anteriores de la siguiente y luego su ataque. Las prolongaciones ligadas no reinician la alteración. Las partituras anteriores se actualizan al editarlas.

Usa los ID de notas de Core en una melodía o partitura de piano del SDK. Cada ligadura de expresión con ID va desde el primer ataque hasta el final de una nota posterior de la misma voz. Puede anidarse o cruzar pentagramas. Las ligaduras de prolongación se conservan por separado. Elige la posición automática, superior o inferior.

Los adornos se anclan al ataque. Los calderones, las respiraciones y las cesuras se sitúan al final del último segmento ligado. Sustituye ambas listas juntas. Dos listas vacías eliminan solo el fraseo. Se conservan las dinámicas, los reguladores y las notas de reproducción. La aplicación decide cómo tocar los adornos y cuánto duran las pausas.

Sustituye ambas listas en una melodía o partitura de piano del SDK mediante los ID de notas de Core. Las dinámicas y articulaciones se anclan al primer ataque escrito. El regulador llega hasta el ataque posterior indicado en la misma voz. Repite el mismo ID para llegar al final de una nota con todas sus ligaduras de prolongación.

Usa una dinámica por voz en cada inicio. Los reguladores de una voz pueden compartir extremos sin solaparse. Quita las marcas antes de eliminar sus notas. Dos listas vacías eliminan solo las dinámicas, articulaciones y reguladores. El SDK conserva la velocidad y los tiempos de las notas. La aplicación decide cómo interpretar la notación.

Indica un retorno en una barra de compás de una melodía o partitura de piano del SDK. Cuenta desde cero, incluida la anacrusa. El salto y la parada indican límites exclusivos. Segno y Coda indican compases de destino. Sin Segno se vuelve al inicio. Sin parada se continúa hasta el final. Una parada sola indica Fine y con Coda indica To Coda.

Completa las repeticiones antes del salto. Al volver, omite las primeras casillas y no repitas de nuevo. Fine y To Coda solo se aplican al volver. Eliminar un salto conserva las repeticiones y viceversa.

Acorta el último compás de una melodía o partitura de piano creada por el SDK desde su primer pulso. Indica un múltiplo positivo de 240 ticks inferior al compás completo o cero para restaurarlo. La anacrusa y el compás final deben ser distintos. Por defecto se dibuja una barra final. Los clips y la línea de tiempo terminan en el nuevo punto. Las notas conservan sus ticks.

Coloca los grupos irregulares en pulsos completos de compás simple. Se rechaza el cambio si una nota o un grupo irregular sobrepasa el nuevo final. Las ediciones posteriores conservan la duración y la barra final. No hace falta migrar partituras existentes.

En melodías y partituras de piano, 5/8 se agrupa por defecto en 3+2 y 7/8 en 2+2+3. Para 5/8, 6/8, 7/8, 9/8 o 12/8, añade grupos de dos o tres corcheas que sumen el numerador. Se muestran en la indicación de compás y guían las barras automáticas.

Cuenta la anacrusa como compás cero. Su duración debe ser un múltiplo positivo de 240 ticks menor que el compás inicial completo. Ocupa los últimos pulsos de ese compás. El primer compás completo lleva el número 1. Omite la duración para conservarla o indica cero para quitarla. No se admiten grupos irregulares en la anacrusa.

Agrupa corcheas y semicorcheas por negras en 3/4 y 4/4 o por negras con puntillo en 6/8, 9/8 y 12/8. Los silencios y cambios de voz cortan el grupo. Cada acorde ocupa una posición. Indica los ID de eventos de notación sin repetir para cortar antes de esas posiciones. Una lista vacía restablece los grupos automáticos. Las notas de Core se conservan.

Define para toda la parte el intervalo que se suma a la nota escrita para obtener el sonido real. El intervalo sustituye al anterior. Separa los pasos diatónicos y los semitonos de las octavas. Se actualizan las armaduras existentes y las notas ligadas sin deducir armaduras ausentes ni cambiar la reproducción. Las ediciones posteriores usan nombres y armaduras escritos. Los ceros restauran el sonido real. Se admiten dobles sostenidos y dobles bemoles. Se rechazan armaduras con más de siete alteraciones y notas que requieran alteraciones triples o mayores.

La versión preliminar independiente de la ABI C ostf_hpss_v1 divide PCM mono o estéreo en dos estimaciones sin conexión. La prueba C en Windows x64 midió un error máximo de 2.98e-8 con un tono de 440 Hz y ocho impulsos. Quedan pendientes la música real, el flujo continuo y otros sistemas.

El ejemplo de Python sin conexión transpone hasta ±600 cents una selección mono PCM16 a 16–48 kHz. Selecciona entre 50 ms y un segundo con una fundamental estable de 80–1000 Hz. Rechaza ventanas poco fiables y desviaciones de la mediana superiores a 15 cents. Conserva la duración en fotogramas y las muestras externas. No copia bloques auxiliares, conserva formantes ni ejecuta planes de Audio Model. [WAV](../sdk/portable-dsp/README.md#shift-a-steady-note-in-a-wav)

El ejemplo de Python sin conexión estima el contorno de altura en ventanas acotadas de un canal seleccionado de WAV PCM. Conserva las ventanas sin voz y agrupa ventanas consecutivas en notas MIDI candidatas con límites en los marcos de origen. TypeScript, JavaScript y la ABI C aún carecen de una entrada equivalente. [Ejemplo de contorno de altura en WAV](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

El ejemplo de Python convierte los límites en el WAV a ticks de origen exactos mediante el mapa de tempo y un origen explícito. La vista previa de cuantización indica el error y las notas que colapsan. La CLI se verificó con la rueda publicada de Python 1.0.0. [Ejemplo de alineación de notas WAV](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

El ejemplo de Python prepara las notas WAV revisadas en un clip melódico vacío y activo. Vuelve a comprobar el score y el análisis, conserva los bytes fuera de la lista de notas y rechaza los solapamientos y las notas de duración nula. Se verificó con la rueda de Python 1.0.0 publicada. [Ejemplo de preparación de WAV a Core](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

Los ejemplos en JavaScript y Python intercambian revisiones de alineación WAV a Core y preparan bytes Core idénticos. En Windows, los paquetes publicados del SDK 1.0.0 verificaron el tempo decimal, la vigencia de las revisiones y el rechazo de candidatos de duración nula. [Ejemplo de WAV a Core en JavaScript](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

La API de Core convierte posiciones de audio ordenadas en ticks de origen fraccionarios exactos a partir de un tick de inicio y una frecuencia de muestreo explícitos. TypeScript, JavaScript y Python usan el mapa de tempo escrito. Los ejemplos WAV invocan ahora esta API pública. [Ejemplo de ticks de origen para audio](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

La API de colocación de notas de Core prepara hasta 64 notas melódicas ordenadas y sin solapamientos en un clip vacío y activo de un score Core 6.0 revisado. El llamante indica los identificadores de pista, clip y notas, el SHA-256 exacto del score y los límites enteros de ticks de origen. El SDK conserva los bytes ajenos a la lista de notas y rechaza solapamientos en la pista destino. [Ejemplo de WAV a Core](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

Ejecuta las pruebas de adopción independientes del producto para comparar hallazgos de capacidades, salida DSP exacta y el límite de un anfitrión de Tools independiente. [Adopción y aceptación del SDK](SDK_ADOPTION.md)

Ejecute la matriz de aceptación para guardar resultados por prueba, entorno y resúmenes de artefactos. Las capacidades nativas requieren los binarios locales correspondientes. [Matriz de aceptación de referencia](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

El ejemplo opcional de ganancia CLAP para Windows añade mediciones calibradas de recursos durante la reproducción del estado guardado. Verifica por separado el PCM a la salida del efecto. Quedan por verificar las esperas bloqueantes y el procesamiento con dispositivos físicos. [Reproducción de ganancia restaurada](SDK_ADOPTION.md#verify-the-restored-gain-during-playback)

La prueba de inicio de Tools puede cotejar el registro del anfitrión con los artefactos de vista previa, guardado, reapertura y deshacer para Core y OSTFP. [Auditoría de transacciones de un anfitrión independiente](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

La prueba de aceptación de edición de archivos cubre ambos modos de guardado de OSTFP con almacenamiento de referencia, una herramienta local con comunicación enmarcada y los SDK de Python y JavaScript. Compara la partitura guardada y los bytes de los recursos conservados, y rechaza perfiles y revisiones obsoletos. [Prueba de referencia de edición de archivos](SDK_ADOPTION.md#hand-off-a-draft-tool-reference-in-ostfp)

El flujo de distribución está configurado para registrar y comparar resultados portátiles en Linux, macOS y Windows. [Comparación entre plataformas](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

La prueba opcional del dispositivo Windows registra la salida compartida basada en eventos y compara las muestras nativas de ganancia, filtro y retardo con los valores esperados antes de enviarlas como silencio. [Observación del dispositivo de audio de Windows](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

La prueba opcional de salida de Windows también verifica el detector mono independiente, la reducción estéreo enlazada y la conservación de las muestras del detector antes de enviar silencio.

La validación independiente de CLAP puede vincularse al módulo de reproducción de cadena lateral y conservarse junto a las evidencias OSTFP y PCM de referencia. [Validación independiente de CLAP](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

El ejemplo de distribución de cadena lateral puede exportar WAV comprobados de programa y detector y validar muestra a muestra el WAV estéreo de otro anfitrión. [Comprobación de la exportación WAV del DAW](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

Un ejemplo de OSTFP comparte un detector entre tres vinculaciones nativas y comprueba que cada edición de ganancia conserve las otras rutas y los estados guardados. El informe distingue las nuevas capturas nativas de los resultados de referencia. [Prueba de aceptación de cadena lateral en tres formatos](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

El material de aceptación del preset obligatorio contiene dos capturas maestras de hosts distintos en Windows x64 y una exportación independiente sin conexión del segundo host. El replay comprueba la restauración, la retirada, la reapertura en otro proceso, el evento de activación real y una activación deliberadamente tardía frente al audio recuperado. También conserva el rechazo de la apertura directa de OSTFP en el segundo host. Quedan pendientes la importación nativa directa, la salida física y la verificación de recursos del callback. [Aceptación de reproducción del preset recuperado](SDK_ADOPTION.md#check-recovered-preset-playback-at-the-host-master)

El ejemplo de transferencia verifica los resúmenes del estado nativo vinculado y de un preset externo opcional, y distingue un instrumento no disponible de un estado rechazado. [Prueba de transferencia del instrumento](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

El receptor de referencia vincula una selección exacta de Bank y Program con un estado local fijado por resumen e informa de asignaciones ausentes o ambiguas antes de la escucha. [Prueba de aceptación de la asignación MIDI](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

El borrador Instrument Preset Map incluye una comprobación previa en Python y una verificación del comprobante en JavaScript con el SDK 1.0. La prueba reproducible cubre un Program Change de una Visit fija y dos asignaciones de destino. Las pruebas de referencia con CLAP y FluidSynth en Windows x64 aplican el estado vinculado o eligen el preset del banco autorizado tras repetir la comprobación previa. La integración con un DAW es una capacidad independiente. [Borrador del mapa de presets](SDK_ADOPTION.md#instrument-preset-map-draft-v1)

La prueba nativa verifica a dos frecuencias la reconstrucción exacta al buscar, la búsqueda con estado reiniciado, el bypass con latencia alineada y la cola del retardo con los procesadores ABI 1 existentes. [Prueba de aceptación de búsqueda](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

Las compilaciones de desarrollo exponen la versión 1 de la comprobación previa de OSTFP en TypeScript y Python. Distingue los bytes originales capturados de una validación satisfactoria de la edición e indica verificaciones adicionales para la preescucha guardada, el renderizado sin conexión y la ejecución en tiempo real del host. [Comprobación previa para abrir OSTFP](SDK_ADOPTION.md#ostfp-opening-preflight)

Ambas implementaciones aceptan bytes externos autorizados por el host en la inspección, validación y comprobación previa. Un recurso obligatorio se resuelve mediante su SHA-256 declarado. El SDK conserva los bytes originales y sus vínculos en el ZIP. El acceso, el uso y el renderizado se verifican por separado. [Entrada de recursos externos](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

El host puede pasar el SHA-256 registrado al revisar el OSTFP con expectedArchiveSha256 en JavaScript o expected_archive_sha256 en Python. El SDK calcula el hash del archivo capturado antes de analizar el ZIP o consultar los recursos proporcionados. Si el archivo ha cambiado, el informe conserva su identidad observada y devuelve SDK.STALE_ARTIFACT en /originalIdentity/sha256. La apertura queda bloqueada hasta que el host revise el archivo nuevo.

Los anfitriones de referencia de JavaScript y Python pueden volver a evaluar el mismo archivo cuando reciben archivos locales autorizados. Ambos verifican la identidad del archivo seleccionado y devuelven la decisión actual por operación. [Recuperación y reevaluación](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 Distribuciones independientes

[Lista de publicación](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

<a id="sdk-1-0-stability-scope"></a>

<a id="sdk-10-proposed-stable-operations"></a>
## Operaciones candidatas a estabilidad en el SDK 1.0

Cada fila describe las entradas y el comportamiento comprobados para la estabilidad propuesta. Los enlaces abren la referencia de la API pública correspondiente. Los puntos de entrada TypeScript también funcionan en JavaScript.

| ID de operación | Entradas y comportamiento cubiertos | Título / JavaScript | Python |
| --- | --- | --- | --- |
| `project-byte-preservation` | Abre Core 5.4.0 o 6.0.0 y OSTFP 1.4 o 2.0 con límites y conserva los bytes originales. Empaqueta un Score independiente con la edición de Manifest correspondiente. | [openProject](../sdk/reference/typescript/archive.md#openproject) · [packageScore](../sdk/reference/typescript/archive.md#packagescore) | [open_project](../sdk/reference/python/archive.md#open_project) · [package_score](../sdk/reference/python/archive.md#package_score) |
| `bounded-lite-conversion` | Expande Lite 1.0.0 y proyecta a Lite las entradas Core u OSTFP admitidas. Las API de resultados indican conversión completa, parcial o rechazada y las pérdidas aplicables. | [convertLiteToCore](../sdk/reference/typescript/migrate.md#convertlitetocore) · [convertCoreToLiteResult](../sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](../sdk/reference/typescript/migrate.md#convertostfptoliteresult) | [convert_lite_to_core](../sdk/reference/python/migrate.md#convert_lite_to_core) · [convert_core_to_lite_result](../sdk/reference/python/migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](../sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) |
| `core-resource-migration` | Migra un Score Core 5.4.0 independiente a 6.0.0 con todos los bytes de recursos referenciados suministrados por el llamador. Conserva los URI guardados. | [migrateCoreWithSuppliedResources](../sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) | [migrate_core_with_supplied_resources](../sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) |
| `musicxml-opening-tempo` | Previsualiza y prepara el tempo inicial de MusicXML 4.0 sin comprimir sobre un Score Core 6.0.0 independiente existente. | [previewMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [stageMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) | [preview_musicxml_initial_tempo](../sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [stage_musicxml_initial_tempo](../sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) |
| `musicxml-repeat` | Previsualiza y prepara la repetición finita admitida con un mapa explícito de compases en Core 6.0.0 u OSTFP 2.0. | [previewMusicXmlRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [stageMusicXmlRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [previewMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [stageMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) | [preview_musicxml_repeat](../sdk/reference/python/migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](../sdk/reference/python/migrate.md#stage_musicxml_repeat) · [preview_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) |
| `ostfp-diagnostics` | Comprueba las estructuras y referencias OSTFP admitidas con límites del llamador. Conserva los códigos y las ubicaciones de diagnóstico documentados. | [validateOstfp](../sdk/reference/typescript/archive.md#validateostfp) · [validateEditionOstfp](../sdk/reference/typescript/archive.md#validateeditionostfp) | [validate_ostfp](../sdk/reference/python/archive.md#validate_ostfp) · [validate_edition_ostfp](../sdk/reference/python/archive.md#validate_edition_ostfp) |
| `serial-dsp-hard-clip` | Renderiza un grafo DSP en serie independiente y acotado con recorte duro a partir de una entrada PCM explícita. | [renderPortableDspSerial](../sdk/reference/typescript/audio.md#renderportabledspserial) | [render_portable_dsp_serial](../sdk/reference/python/audio.md#render_portable_dsp_serial) |
| `wave-pcm-comparison` | Recalcula las mediciones comparativas de grabaciones RIFF/WAVE PCM16 y PCM24 admitidas con umbrales explícitos. | [recomputeImplementationObservationPcm](../sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) | [recompute_implementation_observation_pcm](../sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) |
| `offline-phrase` | Genera una frase de un compás sin conexión y adopta los candidatos de melodía principal, bajo y batería comprobados mediante una llamada explícita. | [generatePhrase](../sdk/reference/typescript/generation.md#generatephrase) · [materializePhraseCandidate](../sdk/reference/typescript/generation.md#materializephrasecandidate) | [generate_phrase](../sdk/reference/python/generation.md#generate_phrase) · [materialize_phrase_candidate](../sdk/reference/python/generation.md#materialize_phrase_candidate) |

La comprobación previa de DSP en serie está en desarrollo para Python y JavaScript. Comprueba una ejecución offline propuesta con canales y límites de fotogramas antes de leer el PCM.

La versión en desarrollo acepta la declaración estándar opcional de MusicXML 4.0 Partwise `PUBLIC` en estas operaciones. Los bytes XML que se revisan y se usan para calcular el hash incluyen la declaración. Consulta el [Ejemplo de MusicXML y límites de entrada](../examples/sdk/musicxml-playback/README.md).

El exportador de referencia de DAWproject usa el SDK público de Python para transferir clips MIDI medidos en pulsos a partir de un plan Visit finito y revisado. Admite un OSTFP que contiene solo el score, con reproducción fija. La prueba de adopción opcional verifica las observaciones de notas y reloj del proyecto de dos hosts independientes. [Ejemplo de intercambio mediante DAWproject](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

El SDK 0.15.0 publicado pasó las pruebas de las nueve operaciones en Windows, Ubuntu y macOS con Node.js 22.0.0 y Python 3.11.0. Un candidato a 1.0 requiere probar sus propios paquetes aislados frente a la versión publicada y vincular las comprobaciones de operaciones y entornos a su commit. El almacenamiento SQLite tiene requisitos propios. Los lectores nativos y las integraciones preliminares de Tools y plug-ins siguen en vista previa. La cobertura de Portable DSP C ABI se comprueba por plataforma y compilación. [Alcance legible por máquina](../../../../sdk/SCOPE.json) · [Verificación publicada](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json) · [Revisión de compatibilidad](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

Las dos API de repetición OSTFP de TypeScript y JavaScript se proponen para el alcance de estabilidad. Sus declaraciones se verifican en el paquete candidato. Con las versiones mínimas, el ejemplo compartido verifica el enrutamiento estático y las ventanas de grabación PCM nativa y compara el ZIP candidato con Python. [Ejemplo OSTFP](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="global-mix-control-development-plan"></a>
## Plan de desarrollo de Global Mix Control

Parameter Catalog describe una instancia autorizada, Project Sync aporta la revisión del proyecto y Production Session describe las rutas guardadas. La fase 1 recibe una captura del anfitrión en una única revisión. La referencia Python proyecta las pistas, plug-ins y conexiones permitidos y valida los catálogos existentes. El anfitrión real debe capturar pistas, rutas y orden de la cadena en su ruta de control y obtener catálogos con los mismos permisos. El siguiente paso es conectar un adaptador de referencia y una RPC de lectura opcional, con comprobaciones posteriores en TypeScript, anfitriones nativos y MCP. El esquema y los nombres de las capacidades siguen en borrador.

La referencia Python ofrece un inventario de solo lectura en el canal local de parámetros. Captura el diseño y los catálogos autorizados en la misma ruta de control serializada que las ediciones. La prueba con subproceso usa efectos en memoria. La captura en DAW nativos y otros transportes siguen en la fase 1.

La fase 2 añade selección por tipo de pista y rol musical, y prepara lotes con revisiones explícitas de la instancia y del catálogo. La propuesta contiene valores anteriores y nuevos, motivo, evidencia y diagnósticos por destino. La vista previa es de solo lectura. El anfitrión vuelve a validar al aplicar e informa del éxito completo, rechazo o resultado parcial con las restauraciones fallidas. Un lote confirmado ocupa una sola entrada de Deshacer. Los ID semánticos compartidos requieren tipos, unidades y conversiones compatibles. Los roles declarados tienen prioridad sobre las inferencias registradas con fuente y confianza.

La referencia de fase 2 para Windows verifica Apply y Undo por lotes con VST3 y CLAP mediante el canal JSON y MCP, con o sin guardado de OSTFP. Las pruebas en proceso recuperan desde SQLite las respuestas de guardado perdidas. La prueba con guardado verifica que se conserva el archivo ganador, se restauran ambos dispositivos tras el conflicto y no se emite un recibo para la solicitud perdedora. El host de confianza puede recargar el siguiente punto guardado y distribuir las vistas con una sola revisión de Project Sync.

La fase 3 negocia la inserción, eliminación, reordenación, bypass, presets y restauración como capacidades independientes de la escritura de parámetros. Portable DSP puede ofrecer un procesador mediante un adaptador compatible. La fase 4 utiliza evidencia de Score, MIDI, audio y rutas para sugerir roles y mezclas. Studio y los DAW independientes controlan la enumeración, las rutas, el procesamiento, la aprobación, la reproducción y Deshacer. El SDK comparte los contratos de intercambio y validación. Las identidades VST3, CLAP y AU de la prueba no acreditan capacidades nativas. AAX queda fuera de este alcance.

La referencia de fase 3 permite leer los efectos visibles en una pista para una revisión concreta. El canal y MCP comparten el esquema de respuesta, que devuelve los ID de efecto y su estado de bypass en orden. La lista supportedOperations está vacía mientras la edición de cadenas siga sin implementarse.

La previsualización compara el orden anterior y posterior con la cadena autorizada completa de una revisión. Rechaza permisos incompletos, un orden obsoleto o cambios de integrantes. Un adaptador opcional verifica Apply, lectura posterior, reversión y Undo. El canal y MCP ofrecen la edición cuando el host proporciona el adaptador y concede acceso. La referencia comprueba los recibos limitados a una conexión con una disposición en memoria. La persistencia y el procesamiento de audio se verifican por separado.

El adaptador de referencia con persistencia reordena los efectos de un canal de Production vinculado, reabre el orden guardado y restaura el archivo anterior exacto con Undo. La prueba de Windows usa estados nativos de VST3 y CLAP y verifica el almacenamiento SQLite. Queda pendiente el procesamiento de audio con el orden nuevo.

Un host MCP nuevo puede cargar el orden guardado de Production y los estados nativos vinculados antes de servir el proyecto activo. Usa permisos, recibos y Undo de la sesión nueva. La prueba en Windows verifica el orden reabierto y una nueva operación Apply con Undo.

La vista previa de inserción usa el catálogo del host filtrado por los permisos de pista. Comprueba el formato y el ID exactos en la revisión del catálogo y el orden completo en la revisión del proyecto. El canal de comunicación y MCP admiten inserción confirmada y Undo con un adaptador de referencia activo y resultados limitados a cada conexión. La prueba de Windows guarda un CLAP nativo junto a un VST3 en un canal vinculado de OSTFP. Un host MCP nuevo restaura el orden y la ganancia mediante una lista local de identidades aprobadas. La sesión original restaura el paquete exacto con Undo. Quedan pendientes la recuperación general de plug-ins y el soporte en DAW independientes.

La prueba de inserción guardada en Windows cubre la cancelación desde un cliente MCP independiente justo antes y después de guardar tanto la inserción como Undo. Antes de guardar, el proyecto y el paquete conservan su revisión. Después, la conexión original puede recuperar el resultado. La prueba se ejecuta en los modos DELETE y WAL de SQLite.

La prueba de Windows procesa cuatro muestras Float32 en el orden publicado de los efectos. La salida de VST3 alimenta los canales izquierdo y derecho del CLAP insertado. Se comparan las muestras antes de insertar, después de guardar, en un host MCP nuevo y después de Undo. La prueba cubre una cadena de ganancia de mono a estéreo.

El host de referencia en Python y sus adaptadores de canal y MCP permiten previsualizar la retirada de un efecto nativo en la revisión actual de un canal de Production vinculado. La vista previa informa de referencias de automatización y cadena lateral. Apply retira una ranura sin dependencias y actualiza el catálogo activo y Project Sync. Undo desde la conexión original recupera la instancia y el paquete exacto. El canal y MCP devuelven el resultado original para el mismo ID y propuesta o revisión de Undo. Queda pendiente la compatibilidad con DAW independientes.

El cliente de audición puede devolver mediciones de MCP sin guardar un WAV ni llamar al inspector separado. El filtro de paso bajo y la ganancia guardada admiten ventanas opcionales.

La audición con una curva de ganancia guardada verifica la vista previa MCP y la exportación WAV igual que los planes de corte. El cliente devuelve el pico y el RMS junto al plan guardado.

El cliente de audición de frases descubre la vista previa del filtro de paso bajo y vincula la exportación al WAV de audición, al plan de corte convertido a fotogramas y al rango efectivo.

Los trabajos de distribución del SDK guardan el WAV de entrada, el plan y el informe de paso bajo para su reproducción. Una compilación independiente de Linux verifica los tres informes con PCM vuelto a generar y niveles recalculados.

La comparación independiente de paso bajo recalcula las medidas a partir de muestras WAV y comprueba que el PCM seleccionado coincida con una exportación completa separada. Puede usar otra compilación de la biblioteca C ABI para el WAV completo.

Las vistas previas de paso bajo y ganancia identifican el contenedor de 32 bits con 24 bits válidos. En Windows se compararon niveles y exportaciones PCM24 con ambas codificaciones de entrada y se rechazó el relleno no válido tras la selección.

Una exportación de paso bajo puede comprobar el WAV, el plan de corte normalizado y el rango efectivo de la vista previa. En Windows, las exportaciones de la CLI y MCP local coincidieron y se descartó la salida cuando el WAV cambió durante una exportación comprobada.

La vista previa del plan de corte del filtro de paso bajo mide el pico y el RMS de cada canal por rango y ventana sin guardar un WAV. En Windows, los resultados de la CLI y de MCP local coincidieron con la entrada y la salida PCM16.

Un plan de paso bajo WAV puede renderizar un intervalo absoluto de fotogramas. El historial del filtro y los cambios siguen la línea de tiempo original. En Windows el PCM coincidió con el extracto del renderizado completo.

El verificador comprueba las sumas del manifiesto, los extractos PCM y los niveles medidos. También puede repetir el plan guardado. La comparación de distribución lo ejecuta para las capturas de Linux, macOS y Windows con una compilación Linux independiente.

Las pruebas de distribución conservan el extracto de ganancia del OSTFP como archivo reproducible con el plan exportado, los WAV, la vista previa medida, el resultado y el SHA-256 de cada archivo.

La vista previa de ganancia puede vincular un renderizado a un WAV, plan e intervalo concretos. El renderizado comprueba las identidades y vuelve a comprobar el archivo antes de publicar. Windows verificó el rechazo de cambios y la limpieza del archivo temporal.

La prueba exporta el plan de ganancia de 268 fotogramas del OSTFP y lo envía a un adaptador MCP de WAV independiente. En Windows, el extracto y tres ventanas de pico y RMS alrededor del cambio de tempo coincidieron con el renderizado PCM24 completo.

El renderizado del plan de ganancia puede guardar un intervalo de fotogramas de origen conservando el estado anterior de la ganancia. Se comprueba el recorte de las muestras escritas. En Windows, los extractos PCM24 coincidieron con el renderizado completo y se rechazó una entrada truncada tras la selección.

La vista previa admite un intervalo absoluto de fotogramas de origen y conserva el estado de las rampas anteriores. En Windows se comparó una vista previa PCM24 que empezaba dentro de una rampa con el WAV renderizado y se rechazó una selección fuera de la entrada.

La comparación estricta de cadena lateral pasó en Linux, macOS y Windows en la ejecución 48075718493. Una compilación independiente del ABI de C para Windows reprodujo los 87 renderizados de las capturas descargadas y coincidió con la comparación alojada. [Comparación de GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

El renderizado de un plan de ganancia puede rechazar muestras que se recortarían al cuantizar a PCM. La opción detiene la operación antes de publicar el WAV. En Windows se verificaron el recorte tardío y el guardado de PCM16 y PCM24 a escala completa dentro del intervalo.

La vista previa de ganancia puede contar las muestras de salida redondeadas que se limitan al intervalo PCM con signo. Los recuentos son por canal, para todo el archivo y para cada ventana. En Windows se verificaron la escala completa y el recorte real en PCM16 y PCM24.

La vista previa del plan de ganancia puede devolver hasta 256 ventanas consecutivas además de los valores globales. En Windows se compararon las ventanas de PCM16 y PCM24, incluida una última ventana más corta, con las muestras renderizadas.

La vista previa ejecuta el procesamiento nativo sin crear un archivo. El pico y el RMS por canal reflejan el redondeo y el recorte PCM del escritor WAV. En Windows coincidieron con las muestras renderizadas en PCM16 y PCM24.

La comprobación previa de ganancia valida el PCM y el plan contra el número de fotogramas de entrada. Informa del límite final exclusivo del último evento. En Windows coincidieron los resúmenes de CLI y MCP y se rechazó una rampa fuera del archivo.

El adaptador MCP de WAV ofrece cambios y rampas de ganancia por fotogramas cuando está disponible el suavizador. En Windows, la CLI y MCP produjeron el mismo WAV y rechazaron las dimensiones y posiciones no válidas.

Las pruebas de distribución exigen sumas de curva en todos los informes automatizados, incluidas las capturas anidadas de profundidad de bits, cambio de detector y ganancia. La comparación predeterminada sigue aceptando informes históricos sin la suma.

Las nuevas mediciones automatizadas incluyen el SHA-256 del plan de curva en su orden original. La verificación rechaza los cambios de curva que no coinciden con la suma. Los informes anteriores aún se pueden verificar y reproducir con sus WAV guardados.

Las nuevas capturas de cadena lateral de CI conservan la biblioteca y el inspector WAV utilizados. La comparación entre plataformas comprueba cada binario con el registro del productor y vuelve a renderizar los WAV con una biblioteca C ABI local independiente.

El cliente de medición pasa al motor las identidades originales de los WAV en los modos fijo y con curva. En una prueba MCP en Windows, sustituir el detector antes de renderizar impidió que se publicara la salida.

La comprobación previa de la cadena lateral fija valida ambos flujos PCM, exige que coincidan las frecuencias y el número de fotogramas, y devuelve las identidades WAV sin renderizar. En Windows coincidieron la CLI y MCP, y el renderizado aceptó las identidades devueltas.

Los renderizados de cadena lateral con ajustes fijos o automatizados pueden comprobar las identidades WAV registradas. El modo fijo acepta los registros de programa y detección. El modo con curva también exige su suma de comprobación. Las salidas de CLI y MCP coincidieron en Windows y se reprodujeron los 58 renderizados de Linux y Windows.

Al repetir el renderizado de una curva de cadena lateral, se pasan al motor las identidades registradas de los WAV de programa y detección. La identidad de la curva se calcula a partir del informe guardado. El motor rechaza una entrada que haya cambiado tras la verificación. Los 58 renderizados de las capturas de Linux y Windows coincidieron en Windows con una compilación independiente.

La referencia nativa de Windows con un mismo producto VST3 usa dos instancias en un solo canal guardado de Production. Pasaron la ejecución y la verificación sin anfitrión de ocho exportaciones OSTFP. El verificador sin anfitrión rechazó el intercambio de vinculaciones pese a que el informe lo mantenía tras cada reinicio.

El flujo nativo con dos AUv3 del mismo producto solicita los ocho OSTFP para verificar el aislamiento de estados. Una prueba local con un paquete sintético puso ambos dispositivos en un canal y rechazó el intercambio de vinculaciones de instancia a dispositivo pese a que compartían el ID de producto.

El flujo mixto AUv3 y CLAP en macOS está configurado para exportar ocho OSTFP y exigir el aislamiento del estado nativo por dispositivo tanto en ejecución como en la verificación externa en Linux. El resultado se registra en CI.

El verificador nativo puede comprobar que cada aplicación modifica solo los bytes de estado vinculados al dispositivo objetivo. VST3 y CLAP en Windows superaron la secuencia SQLite y la verificación sin anfitrión con las dos exportaciones OSTFP intermedias.

El verificador externo puede conservar las seis exportaciones OSTFP de un almacén opaco y verificar sin anfitrión sus bytes y vinculaciones de dispositivos. Pasó la secuencia SQLite de VST3 y CLAP en Windows, y se rechazaron una exportación ausente y un OSTFP válido de otra etapa.

El verificador externo abre de forma independiente los checkpoints OSTFP directos si se exigen el archivo guardado y las vinculaciones de dispositivos. Localiza los dos dispositivos en los canales guardados de Production y verifica la identidad del producto y el estado del plug-in vinculado. La prueba con archivos directos VST3 y CLAP en Windows pasó.

El verificador externo comprueba las respuestas de catálogo del anfitrión en ejecución y de las evidencias registradas. Una respuesta inválida detiene la secuencia antes de la siguiente solicitud. VST3 y CLAP en Windows superaron la ejecución y la verificación sin anfitrión.

El verificador nativo comprueba ambos catálogos de ganancia guardada y una identidad de proyecto nueva antes de reintentar una propuesta sobre el mismo OSTFP sin cambios. VST3 y CLAP en Windows superaron la secuencia en ejecución y la verificación sin anfitrión.

El verificador de checkpoints comprueba los catálogos de ganancia guardada de los dos dispositivos al reabrir y tras deshacer, antes de consultar un comprobante o enviar otra edición. Las referencias VST3 y CLAP de Windows superaron la prueba OSTFP del anfitrión y la verificación de evidencias sin ejecutarlo.

El verificador de checkpoints de OSTF Tools comprueba ambos catálogos iniciales antes de enviar la primera edición en un nuevo proceso anfitrión. La referencia de Windows con VST3 y CLAP superó la prueba de guardado OSTFP y la verificación sin ejecutar el anfitrión. Queda pendiente una prueba en una DAW independiente.

La prueba autónoma de Windows pasa un WAV PCM24 recortado por CLI a las operaciones de corrección DC, ganancia e inspección de MCP. El cliente independiente valida los esquemas de entrada y salida, sigue los nombres de archivo devueltos y coteja el pico, RMS y desplazamiento finales con muestras preparadas de forma independiente. [Herramientas WAV autónomas](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Los hosts de edición inmediata Python y JavaScript comparten los esquemas de salida. En Windows, un cliente Python independiente cotejó las declaraciones del host Node y las respuestas reales para dispositivos editables y uno de solo lectura. La CI de macOS verificó el cliente MCP de guardado con AUv3 nativo frente a los cinco esquemas de respuesta inmediata. [Respuestas de catálogo y edición](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

El canal de referencia y MCP anuncian un esquema de respuesta para descubrir instancias. La lista incluye el ID de cada instancia visible, su formato nativo y el ID del complemento. Una lista vacía es una respuesta válida. El verificador externo también acepta anfitriones anteriores que omitan este esquema.

Antes de pedir una edición, la prueba de referencia comprueba que el ID de instancia, el formato nativo y el ID de complemento de cada catálogo coincidan con el descubrimiento. En la prueba con dos dispositivos, ambos catálogos iniciales deben describir el mismo proyecto y su misma revisión.

El canal de referencia y el adaptador MCP opcional publican esquemas de salida para el catálogo autorizado, Preview, Apply, consulta de recibos y deshacer. Clientes Windows independientes validaron respuestas de VST3 y CLAP nativos, incluidas instancias de solo lectura y no disponibles, y resultados OSTFP guardados con ambos modos de diario de SQLite. La CI de macOS verificó la consulta del catálogo AUv3. El analizador SDK sigue validando restricciones entre campos. [Consulta de esquemas de respuesta](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

Las pruebas de checkpoints de Distributed Session 0.7 fijo en los SDK instalados incluyen recuperación tras perder una confirmación de SQLite. Reenviar JSON equivalente recupera el resultado original; cambiar la asignación con el mismo ID de evento se rechaza. Dos procesos compiten con checkpoints válidos distintos en la misma revisión y solo se guardan los bytes del ganador. Se verificaron npm y wheel de la CI macOS y se instalaron sin conexión en Windows. Ambos conservaron las identidades originales y pasaron reenvío exacto, relevo, escrituras en conflicto, pérdida de respuesta y eventos de ciclo de vida desordenados. [Recuperación de guardado](../../../guides/es/sessions.md#session-save-recovery) · [Paquetes candidatos de macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

Los módulos CLAP opcionales compilados con MinGW en Windows enlazan estáticamente el entorno de ejecución del compilador. Los efectos de ganancia y limitación, los instrumentos de una y ocho voces y los tres plug-ins de prueba pasaron clap-validator 0.4.1 con solo directorios de sistema de Windows en `PATH`. [Compilación y distribución](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

El anfitrión de referencia compilado con MinGW también enlaza estáticamente el entorno de ejecución del compilador. Sus cuatro pruebas se ejecutaron con solo los directorios de sistema de Windows en la ruta de búsqueda de ejecutables.

El host de referencia OSTF Tools en el mismo proceso vuelve a comprobar permisos después de leer el estado nativo. Las pruebas VST3 y CLAP de Windows verifican desconectar durante lectura de catálogo, Preview, Apply, recuperación de recibo y deshacer. Mientras la publicación Project Sync está pendiente, un reenvío autorizado recupera el resultado confirmado e informa la espera. Las nuevas escrituras y el deshacer confirmado esperan la publicación. No se verificaron DAW independientes ni transporte externo. [Reproducción con plugins nativos](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Las cuatro ediciones conectan la primera edición simulada de parámetros con la reproducción en VST3 y CLAP nativos de Windows. El recorrido incluye propuestas obsoletas tras cambios de catálogo, recibos separados por llamante y recuperación de la publicación Project Sync. [Guía del cliente común](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

La inspección WAV y la comparación alineada de Portable DSP autónomo admiten RIFF WAVE PCM24 empaquetado mono o estéreo. CLI y MCP en Windows verifican decodificación con signo, mediciones normalizadas de intervalos y ventanas y comparación PCM16 con PCM24. El recuento de extremos PCM16 requiere entrada PCM16. [Inspección WAV](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

La ganancia WAV autónoma usa la misma etapa Float32 de Portable DSP antes de redondear y saturar. Acepta PCM24 empaquetado y WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 y relleno inferior cero. Ambas entradas producen PCM24 empaquetado. Las pruebas Windows CLI y MCP cotejaron anchos, ganancia unitaria, empates de redondeo, recorte y límites de bloque. [Ganancia WAV](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

La normalización autónoma acepta PCM24 empaquetado y 24 bits válidos en un contenedor de 32 y escribe PCM24 empaquetado. CLI y MCP en Windows cotejan picos solicitados y medidos, incluido un pico de dos pasos PCM24 menor que un paso PCM16. CLI también cubre extremos asimétricos, silencio, WAV vacíos y un pico estéreo en un bloque posterior. [Normalización WAV](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Los fundidos autónomos aceptan PCM24 empaquetado y 24 bits válidos en un contenedor de 32. Ambas entradas producen PCM24 empaquetado con la misma progresión. CLI Windows comprueba ambos extremos y todas las muestras de un fundido estéreo que cruza bloques. MCP valida el pico comunicado y el ancho del contenedor de entrada. [Fundidos WAV](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

El recorte de extremos admite PCM24 empaquetado y 24 bits válidos en un contenedor de 32. Ambas entradas escriben PCM24 empaquetado e informan inicio en origen y número de cuadros. CLI Windows verifica el umbral estricto y conserva cuadros silenciosos dentro del intervalo; MCP verifica la salida empaquetada en una cadena de recorte y fundido. [Recorte WAV](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

La mezcla a mono y la selección de canal leen estéreo PCM24 empaquetado o 24 bits válidos en un contenedor de 32, y escriben PCM24 mono empaquetado. CLI Windows comprueba los empates de ambos signos, muestras seleccionadas exactas, extremos, límites de bloque y audio vacío. MCP verifica muestras mono, pico y ancho del contenedor de origen. [Mezcla WAV a mono](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [Selección de canal](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

La inversión de polaridad autónoma lee PCM24 empaquetado o 24 bits válidos en un contenedor de 32 bits, actúa en todos los canales o en un canal estéreo y escribe PCM24 empaquetado. La CLI Windows verifica saturación del valor mínimo, reversibilidad sin saturación y rechazo de relleno inválido en cualquiera de los canales. MCP verifica el residuo de un paso tras invertir el canal derecho y mezclar a mono. [Inversión de polaridad WAV](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

La eliminación autónoma de desplazamiento DC lee PCM24 empaquetado o 24 bits válidos en 32 bits, resta la media exacta de cada canal antes de redondear y limitar y escribe PCM24 empaquetado. CLI Windows verifica ambos extremos, los empates de redondeo y el estéreo de varios bloques. MCP comprueba el desplazamiento de entrada e inspecciona de forma independiente el WAV corregido. [Eliminación de desplazamiento DC](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

El descubrimiento de WAV independiente publica las máscaras de canal WAVE_FORMAT_EXTENSIBLE admitidas por número de canales en los metadatos de entrada de CLI y MCP.

Para PCM entero extensible, el CLI WAV independiente y MCP también publican los bits válidos por ancho de contenedor: 16 en 16, 24 en 24 y 24 en 32.

Los descriptores de escritura WAV publican la etiqueta de formato, el mapa de codificaciones de entrada a salida y las cantidades de canales posibles en el CLI, la herramienta JSON local y MCP.

Los efectos WAV de la ABI de C publican etiquetas de salida y mapas de codificación en CLI y MCP, y los bits válidos extensibles con Python 3.12 o posterior.

Los descriptores WAV de voz sinusoidal, envío con retardo y grupo de voces publican la etiqueta PCM clásica y la codificación seleccionada por el ancho de muestra.

La unión estéreo y la concatenación publican los requisitos de igualdad entre entradas en el CLI, la herramienta JSON local y MCP.

El adaptador WAV local ofrece `compare` y `describe-comparison` para comparar picos y RMS alineados y consultar las capacidades. Ambos reutilizan los contratos de entrada y resultado del JSON local.

La CLI de comparación divide rangos largos según el límite nativo de ventanas y conserva las posiciones absolutas de los cuadros al unirlos. El RMS se mide con la inspección nativa sobre toda la selección.

La comparación por lotes de la CLI coteja la identidad, el tamaño y las marcas de tiempo de ambas entradas tras la inspección del rango completo y tras cada lote. Si detecta un cambio, devuelve `input_changed`.

La CLI de comparación WAV independiente puede devolver un resumen versionado con diferencias de pico y RMS por canal usando inspecciones nativas sin ventanas.

El resumen de rango de WAV está disponible mediante el adaptador JSON local y como herramienta MCP de solo lectura. Ambos devuelven la misma comparación versionada que la CLI.

El modo resumen del cliente planar usa la herramienta de resumen WAV si se anuncia. Con inspectores anteriores compara el rango en una sola ventana. En ambos casos verifica los picos medidos contra los valores reportados al exportar.

Las herramientas WAV autónomas también leen PCM16 y PCM24 empaquetado en WAVE_FORMAT_EXTENSIBLE cuando los bits válidos coinciden con el ancho del contenedor y la máscara indica mono frontal central o estéreo frontal izquierdo y derecho. CLI Windows verifica ambos anchos y disposiciones. MCP procesa PCM24 mono extensible. La escritura usa cabeceras PCM clásicas. [Formatos de entrada WAV](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

La inspección y la extracción autónomas admiten 24 bits válidos en un contenedor PCM extensible de 32 bits. La extracción conserva las muestras válidas en PCM24 empaquetado. CLI y MCP en Windows verifican metadatos, extremos con signo, intervalos e igualdad de bytes. CLI rechaza bytes bajos distintos de cero y elimina la salida interrumpida. [Importación PCM24](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Ubuntu 24.04 también pasó las pruebas WAV de CLI y MCP desde la distribución fuente autónoma de 3ea4320c, con PCM24 empaquetado y PCM24 en contenedor de 32 bits. [Prueba autónoma en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

La extracción WAV autónoma conserva los bytes PCM24 empaquetados y el formato de origen en el intervalo seleccionado. CLI Windows verifica relleno mono impar, extracción vacía y un intervalo estéreo que abarca varios bloques de copia. La respuesta MCP valida y el WAV escrito coincide byte a byte con CLI. [Extracción WAV](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

La inversión autónoma reordena cuadros de PCM24 empaquetado o 24 bits válidos en 32 y escribe PCM24 empaquetado. CLI Windows comprueba mono, archivos vacíos y estéreo de varios bloques, incluido un error de relleno detectado tras preparar parte de la salida. CLI y MCP verifican recuperación exacta de muestras tras invertir dos veces. [Inversión temporal WAV](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Añadir silencio admite PCM24 empaquetado y 24 bits válidos en 32 bits y escribe PCM24 empaquetado. CLI Windows verifica el límite de tamaño RIFF con el byte de alineación. CLI y MCP cotejan cuadros silenciosos, ancho del contenedor de origen y recuperación exacta de muestras al extraerlas de nuevo. [Añadir silencio a WAV](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

La herramienta WAV autónoma concatena PCM24 compatible en formato empaquetado o contenedores de 32 bits. CLI y MCP en Windows verifican el orden de muestras, los cuadros de cada fuente, el rechazo de mezclar PCM16 y PCM24 o de relleno inválido detectado tarde, y la extracción exacta en el punto de unión. [Concatenación WAV](../sdk/portable-dsp/README.md#append-one-wav-after-another)

La unión estéreo autónoma admite fuentes mono compatibles en PCM24 empaquetado o con 24 bits válidos en 32 bits. Los lados pueden tener anchos de contenedor distintos y la salida emplea PCM24 empaquetado. CLI y MCP en Windows verificaron el entrelazado exacto y el ancho comunicado para cada entrada con relleno. CLI también comprobó mono de bytes impares, límites de bytes por segundo, recuento de cuadros distinto y rechazo de PCM16 mezclado con PCM24. [Unión estéreo](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

La inspección WAV de Portable DSP autónomo puede informar del factor de cresta por canal para un intervalo y ventanas consecutivas. Los informes de CLI Windows y MCP coinciden. Canales silenciosos o vacíos usan null. [Medición del factor de cresta](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

La comparación WAV alineada de Portable DSP puede incluir el factor de cresta antes y después y su diferencia para el intervalo completo y ventanas individuales. CLI y MCP en Windows comprobaron cambios de ganancia, recorte y diferencias indefinidas en silencio. [Comparación del factor de cresta](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)


[Leer los mensajes MIDI durante una nota sostenida](../../../guides/es/score.md#midi-messages) · [Leer la consonante que precede a una nota](../../../guides/es/score.md#phoneme-window) · [Leer la letra de un pasaje vocal](../../../guides/es/score.md#lyric-window)

Los ejemplos opcionales de seno CLAP de Portable DSP autónomo admiten expresión de volumen para una nota MIDI sostenida identificada explícitamente. Los hosts Windows verifican aislamiento por nota, igualdad entre procesar un bloque entero o dividido y salida y estado receptor intactos tras rechazar un evento. [Volumen por nota en CLAP](../sdk/portable-dsp/README.md#clap-sine-note-volume)

Los ejemplos de sintetizador senoidal CLAP admiten la afinación relativa de una nota MIDI sostenida identificada por canal y tecla. Las pruebas de Windows comprueban la combinación con la inflexión de canal, el aislamiento de la misma tecla en otro canal, el reinicio al iniciar la nota y el rechazo del bloque sin aplicar un cambio inválido. [Afinación por nota en CLAP](../sdk/portable-dsp/README.md#clap-sine-note-tuning)

El instrumento de ejemplo admite ocho voces simultáneas y distingue las notas superpuestas mediante los IDs del host. El host de referencia verifica afinación y ganancia independientes, liberación y corte, y la dirección original cuando se difiere una notificación. [IDs de nota nativos de CLAP](../sdk/portable-dsp/README.md#clap-native-note-id)

El ejemplo de notas nativas inicializa el tono y el nivel de ataque con los valores de expresión que coinciden en el cuadro de inicio. El host de referencia compara el renderizado con los eventos antes y después del inicio, con un corte de bloque en ese cuadro y dos finales de nota en el mismo cuadro posterior.

El host de referencia CLAP reproduce una secuencia nativa de 640 cuadros con tres divisiones de bloque. Compara ambos canales con cinco voces independientes y verifica las direcciones y posiciones de muestra de cinco finales de nota. Una cuarta ejecución rechaza una de dos notificaciones simultáneas y verifica que solo esa se entregue más tarde.

El host de referencia CLAP nativo y el renderizador WAV de la ABI de C instalada reproducen la misma interpretación de 640 cuadros con distintos tamaños de bloque. En Windows coinciden todas las muestras de ambos canales en PCM16 y PCM24 empaquetado. La comparación se ejecuta en los flujos CLAP de Linux y Windows.

La comparación incluye una escucha de 1,408 segundos que alarga los tiempos de las notas. En Windows, los WAV de CLAP y de la ABI de C con 67 584 cuadros coincidieron en ambas profundidades PCM, incluido el silencio antes de la última nota y después de su corte.

La comparación CLAP genera una línea temporal de notas a partir del mismo programa que envía al renderizador de la ABI de C. El diagrama sitúa los cambios de afinación y ganancia en el eje de cuadros de origen y distingue las colas de liberación de los cortes. Los flujos CLAP de Linux y Windows comparan el diagrama regenerado con la figura del manual.

La línea temporal de la escucha muestra el pico medido del PCM24 de CLAP en el mismo eje. La comparación conserva el código PCM de mayor valor absoluto de ambos canales en cada ventana de 384 cuadros. Las 176 ventanas de Windows coincidieron con un inspector WAV independiente.

La escucha CLAP se puede procesar con el filtro paso alto de la ABI de C y la herramienta WAV de ganancia independiente. El ejemplo de Windows verificó la igualdad del filtrado con dos tamaños de bloque, el redondeo PCM exacto con ganancia 0,5 y la medición alineada de entrada y salida. [Cadena de efectos de la escucha](../sdk/portable-dsp/README.md#clap-audition-effects)

Un ejemplo comparativo de OSTFP guarda el WAV de audición y el mismo grafo de filtrado y ganancia. En Windows, ambos SDK produjeron audio Float64 idéntico y las dos comprobaciones del paquete terminaron sin diagnósticos. Al redondear a PCM24, la salida del grafo quedó a un código de muestra como máximo del procesamiento independiente en dos archivos. [Grafo de audición guardado](../sdk/portable-dsp/README.md#clap-audition-ostfp)

Ambos SDK decodifican de forma independiente el WAV PCM24 vinculado antes de ejecutar el grafo. La comparación rechaza PCM intermedio modificado, un WAV PCM16 vinculado y un vínculo de Core ausente. [Comparación de la audición](../sdk/portable-dsp/README.md#clap-audition-ostfp)

La comparación exporta la salida del grafo guardado como `output.wav`. JavaScript contrasta cada muestra PCM24 con su propia salida y el inspector WAV independiente comprueba los picos. [Salida de audición](../sdk/portable-dsp/README.md#clap-audition-ostfp)

La vista previa compara el WAV de origen vinculado y el WAV renderizado en ventanas alineadas de 384 cuadros. En Windows se cotejaron los picos y el RMS de cada canal de ambas grabaciones en las 176 ventanas. [Comparación de niveles del proyecto guardado](../sdk/portable-dsp/README.md#clap-audition-ostfp-levels)

La prueba opcional de ocho voces verifica muestras idénticas entre procesamiento directo y CLAP en 128 bloques estéreo consecutivos, con 128 eventos de volumen dirigidos por bloque. Los tiempos documentados para Windows incluyen la planificación del sistema operativo. [Medición de volumen por nota con alta densidad](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

El host de referencia de OSTF Tools para Node.js verifica la edición y el deshacer de un parámetro con un backend simulado. El ejemplo reutiliza el formato de la propuesta del SDK. Quedan pendientes los adaptadores nativos y la interoperabilidad de proyectos guardados. [Alcance y ejemplo](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

Los hosts JavaScript y Python reproducen los mismos 19 pasos de edición simulada de reverberación y obtienen los mismos bytes de solicitud y resultados observados. [Casos compartidos](../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

El VST3 de prueba en Windows verifica un parámetro público de ganancia con controlador y procesador nativos. Una escritura al inicio del bloque afecta cuatro muestras mono Float32. La prueba nativa y las de los hosts JavaScript y Python se ejecutan por separado. [Comprobador nativo](../sdk/cpp/README.md#windows-native-module-smoke-test)

El host Python también puede controlar el VST3 nativo de prueba con la propuesta idéntica que producen los codificadores JavaScript y Python. Windows comprueba Apply, deshacer y conservación de una edición manual posterior en una instancia real. [Puente nativo](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

El mismo host controla el VST3 de prueba y la ganancia CLAP de Portable DSP compilada por separado. En Windows coincidieron la solicitud, el cambio inmediato al inicio del bloque, la lectura nativa, el audio y deshacer. La sesión de lectura exacta rechaza porcentajes que la ganancia Float32 de CLAP no puede reproducir al releer. [Comparación de VST3 y CLAP](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Una sola sesión Python de referencia expone ambos módulos Windows al cliente JavaScript de propuestas. Enumera instancias permitidas y comparte la revisión del proyecto. Preview, Apply nativo, lectura y deshacer usan el mismo contrato de propuesta tipada para ambos destinos. Es una referencia en el mismo proceso para edición numérica inmediata. [Ejemplo con dos instancias](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Los clientes locales de una sesión de referencia reciben descubrimiento acotado y recibos por solicitud. Windows rechaza deshacer de otro cliente, escritura en solo lectura, ediciones obsoletas y operaciones tras desconectar. El cliente restante puede seguir editando, leyendo y deshaciendo. [Reproducción multicliente](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

La referencia de dos dispositivos vincula descubrimiento, edición y deshacer a suscripciones Project Sync y comprueba reemplazo, reconexión, desconexión explícita y cierre. Apply o deshacer publica una sola vez en el recorrido serializado del host. Un fallo al capturar deja una revisión pendiente que el host puede publicar sin otra escritura nativa. [Conexión de clientes y recuperación](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

El adaptador de tuberías JSON comprueba que la conexión siga activa antes de procesar una solicitud y justo antes de escribir. También lo hace cuando el llamador proporciona el estado a la tubería y deja los permisos del cliente separados. Las solicitudes en búfer y las desconexiones durante la confirmación conservan el valor y la revisión. Una escritura confirmada antes de la desconexión sigue visible para el cliente nuevo, mientras que el recibo y la entrada de Deshacer pertenecen a la conexión cerrada. [Prueba del adaptador de tuberías](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

La referencia Windows abre un VST3 y un CLAP desde un punto de control OSTFP común. Ambos SDK resuelven las mismas asignaciones después de ediciones intercaladas. El último deshacer restaura exactamente el ZIP anterior, incluido el estado guardado del otro dispositivo. La reapertura restaura ambos. [Punto de control compartido](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

El punto de guardado compartido admite dos instancias del mismo producto VST3 en un canal de Production. La referencia enruta por ID de canal y dispositivo, rechaza vínculos duplicados y conserva la otra instancia al guardar, deshacer y volver a abrir. [Prueba con el mismo producto](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

El verificador externo acepta dos ID de instancia emitidos por el anfitrión y registra sus roles para la revisión sin conexión. En Windows, el anfitrión JavaScript separado verificó los ID personalizados durante Apply, reinicio y deshacer. El verificador rechazó una asignación intercambiada. Sigue pendiente la evidencia de un DAW independiente. [Reproducción del punto de guardado externo](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

La opción `--require-instance-scope` comprueba que el anfitrión solo enumere las dos instancias autorizadas de prueba. La reproducción del punto de control de JavaScript pasó. La verificación sin conexión rechazó una instancia adicional tanto en el descubrimiento inicial como tras reiniciar después de deshacer. Sigue pendiente la evidencia de un DAW independiente.

Las pruebas de guardado de revisión 6 pasaron en CI las verificaciones de guardado, reapertura y deshacer con VST3 y CLAP en Windows y con AUv3 y CLAP en macOS. La guía para anfitriones independientes documenta las rutas, los datos de prueba y las evidencias. Sigue pendiente la evidencia de un DAW independiente.

La revisión 2 registra el listado autorizado al abrir y después de cada reinicio. Antes de enviar la solicitud, el verificador contrasta el formato y la identidad del producto con el catálogo. En Windows, la revisión de evidencia JavaScript rechaza ID duplicados, discrepancias con el catálogo y la sustitución de productos entre reinicios. Los informes de revisión 1 conservan su secuencia de reproducción. [Revisión de evidencias](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

La referencia nativa VST3 y CLAP reconstruida en Windows pasó el descubrimiento y la comprobación de PCM y OSTFP de revisión 2 con `--require-saved-ostfp`. Este modo exige observaciones en todas las etapas y comprueba que el primer Apply cambie la identidad del archivo y avance una vez la revisión de guardado. La ejecución anterior de AUv3 en macOS pasó la revisión 2. Los DAW independientes siguen pendientes. [Revisión de evidencias](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Resultado en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

La CI de distribución de Windows compila los módulos nativos con interfaces de Steinberg VST3 y CLAP de versiones fijadas, verifica el perfil estricto y conserva `windows-tools-checkpoint`. La misma configuración Release de Visual Studio pasó localmente con ambos flujos PCM, la comprobación del OSTFP guardado y las cuatro identidades binarias. macOS superó el perfil estricto de AUv3. [Reproducción en Windows](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Prueba en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

La revisión en Linux alojado coteja los artefactos de Windows VST3/CLAP y macOS AUv3, el commit registrado y la identidad del verificador. Ambas trazas pasaron con `--require-device-bindings`. La prueba de Windows rechazó dispositivos guardados ausentes, duplicados o intercambiados tras reiniciar aun con ID de producto iguales. Sigue pendiente la evidencia de un DAW independiente. [Comprobación de vínculos en CI alojada](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969) · [Verificación de evidencias](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

La sesión compartida restaura ambos dispositivos desde el siguiente punto externo antes de publicar la nueva vista. La prueba nativa fuerza un fallo en el segundo dispositivo, observa la reversión sin aviso y verifica que el reintento funcione. [Recarga de varios dispositivos](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

En las pruebas de Windows VST3/CLAP y VST3/VST3, otro proceso guarda un ZIP más reciente entre las dos restauraciones nativas. Los estados en vivo revierten sin publicación y la sesión reabierta continúa editando desde la revisión persistente que prevaleció. [Guardado concurrente durante la recarga](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

Si un dispositivo rechaza el estado guardado y el primero rechaza la reversión, la referencia cierra la sesión. Las pruebas de Windows verifican la revocación de suscripciones, lecturas locales directas, propuestas, deshacer y recibos previos. Una instancia nueva restaura el ZIP persistente y reanuda la edición. [Fallo de reversión](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

Ambos módulos nativos de ganancia restauran su propio estado capturado en instancias nuevas en Windows. La referencia verifica la lectura nativa, las muestras renderizadas, los bytes originales y el rechazo de estados inválidos o ajenos. La prueba usa archivos temporales separados. [Restauración del estado](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

La referencia de dos formatos crea un OSTFP con ambos estados nativos. JavaScript y Python vuelven a abrir las cadenas de dispositivos y resuelven los vínculos declarados antes de restaurar instancias nuevas en Windows. Se comprueban los vínculos intercambiados o ausentes y un miembro modificado antes de restaurar. [Restauración de estado en OSTFP](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

TypeScript y Python preparan el reemplazo del estado de un solo dispositivo VST3, CLAP o AU, vinculado en exclusiva, en un OSTFP 2.0.0 con un único documento Production. La referencia nativa de Windows reemplaza el estado VST3, conserva el estado CLAP y el WAV ajeno y restaura ambos estados en instancias nuevas. En macOS, ambos SDK generan el mismo OSTFP al reemplazar un estado de dos AUv3 del mismo producto y verifican los parámetros seleccionados y el PCM en un proceso nuevo. [Parámetros y códigos de error](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [Reproducción nativa en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

La referencia de Windows prueba el almacenamiento SQLite existente con un deshacer preparado, un recibo persistente y un escritor concurrente. El diario de reversión y WAL producen los mismos bytes al reabrir. Otro proceso puede deshacer una edición confirmada, y las solicitudes de guardado o deshacer obsoletas conservan los puntos posteriores. [Diagrama de guardado y deshacer](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

Los anfitriones de referencia de Project Sync en JavaScript y Python reproducen ocho puntos de estado nativo. El editor actualiza un valor VST3 autorizado mientras CLAP sigue seleccionado. Se verifican dentro del proceso la reducción del alcance y el rechazo de entregas obsoletas. [Reproducción de vistas de plug-ins](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

La comparación de edición de partituras comprueba OSTF autónomo y OSTFP por entrada y salida estándar y por la interfaz nativa de propuestas VST3. Ejemplos separados de Project Sync en JavaScript y Python mantienen la nota seleccionada al publicar la nueva armonía en la revisión 2 y deshacerla en la 3. [Edición de la partitura y armonía en segundo plano](../examples/sdk/tools-editing/README.md#compare-score-edits)

La sonda ABI VST3 de Windows reproduce las vistas exportadas por cada SDK en dos instancias activas de Tool. Rechaza respuestas de revisiones antiguas y avisos anteriores a la reducción del alcance. Los avisos duplicados y las escrituras rechazadas no consumen instantáneas adicionales. [Reproducción nativa](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

TypeScript y Python interpretan el borrador del catálogo tipado. Los casos comunes cubren números, booleanos, opciones, permisos efectivos, revisiones y catálogos inválidos. En Windows ambos SDK leen la ganancia VST3 y CLAP antes y después de Apply y después de deshacer. Las escrituras inmediatas de booleanos y opciones tienen pruebas nativas propias. En macOS se verifican la edición inmediata y la restauración del valor inicial de OSTFP con Apple Multichannel Mixer. El cambio programado para la muestra 375 se aceptó y la salida PCM varió gradualmente desde la 376. Quedan pendientes los pasos AU exactos a nivel de muestra, AU de terceros, y modulación. [Catálogo de parámetros](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [Medición en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

El anfitrión común de referencia en Python aplica y deshace cambios de booleanos y opciones. El adaptador nativo convierte los valores. El cliente envía un booleano JSON o el ID de la opción del catálogo, sin unidad. En Windows las pruebas VST3 y CLAP ejercitan ambos tipos por el canal JSON, con relectura, reintentos de recibos y reversión.

La referencia AUv3 puede probar los mismos dos tipos discretos asignando valores de ganancia conocidos en su adaptador. Ejecuta el comprobador del árbol de parámetros AU con `--discrete` y la sonda compilada. La secuencia mide las dos instancias, comprueba la reversión y restaura el estado editado en una instancia nueva.

La prueba de guardado reproduce cambios de booleanos y opciones con dos instancias del mismo producto. El anfitrión guarda el estado editado en OSTFP, publica los valores tipados mediante Project Sync y reabre ambos dispositivos en instancias nuevas. Deshacer restaura los bytes del OSTFP original. Los bytes del otro dispositivo, la partitura y el WAV fuente se conservan durante la edición.

La prueba de guardado también confirma un cambio en el otro dispositivo desde un segundo anfitrión mientras el primero espera confirmación. La primera propuesta caduca sin dejar recibo ni escritura nativa. Tras la conciliación explícita, el OSTFP guardado y la vista tipada de Project Sync coinciden. Una reversión con una revisión antigua conserva el archivo que ganó el guardado.

La referencia también comprueba un conflicto después de escribir un valor tipado en el plug-in. Si otro anfitrión guarda primero, el anfitrión original restaura el estado exacto del plug-in y conserva la vista actual de Project Sync. La edición rechazada carece de recibo y no se puede deshacer. Una conciliación explícita carga el estado guardado.

La referencia simula que el adaptador del plug-in informa de un fallo tras cargar el estado guardado. El anfitrión restaura el estado activo anterior y conserva la revisión publicada. Un reintento correcto carga el estado guardado y publica una sola revisión nueva.

Si un segundo guardado adelanta al punto de control tipado durante la restauración nativa, el anfitrión de referencia restaura el estado activo anterior y conserva la revisión actual de Project Sync. Al reabrir, carga el archivo guardado más reciente y publica los valores tipados restaurados en una nueva sesión.

Si fallan tanto la restauración nativa como su reversión, la referencia cierra la sesión del proyecto afectado. Los clientes de catálogo y edición pierden el acceso, y las suscripciones de Project Sync existentes dejan de leerla. Una nueva sesión puede cargar el último OSTFP confirmado.

Tras cerrar la sesión, un cliente ya conectado por tubería JSON recibe una lista de instancias vacía, un catálogo nulo y denegaciones para vista previa, aplicación, consulta de recibos y reversión. Las respuestas usan los esquemas de salida publicados.

Una aplicación o reversión cuyo guardado falla puede dejar un cambio provisional en el plug-in nativo. Si no se puede revertir, el anfitrión de referencia devuelve reopen-required, cierra el acceso de clientes y Project Sync y permite que una sesión nueva cargue el último OSTFP confirmado.

Revocar el permiso de escritura de un cliente tras preparar el cambio nativo también puede requerir una reversión. Si falla, se cierra la sesión y se devuelve reopen-required.

La prueba de guardado por MCP reinicia el proceso anfitrión tras una aplicación interrumpida que no se puede revertir. La sesión reabierta carga el último OSTFP confirmado, comprueba que la escritura interrumpida carece de recibo de éxito y rechaza propuestas destinadas a la sesión cerrada. Una propuesta dirigida a la nueva sesión puede guardarse y deshacerse tomando como base el mismo archivo confirmado.

Una reversión interrumpida tiene su propia identidad de recibo persistente. Si nunca se confirma, el anfitrión reabierto conserva la aplicación anterior y su punto de control. El recibo de la aplicación permanece en el almacenamiento, mientras que los dos ID de solicitud de la sesión MCP cerrada no aparecen en la conexión nueva.

Un guardado posterior puede adelantar a una aplicación confirmada antes de que llegue su respuesta. La referencia MCP conserva los recibos persistentes exactos de ambos guardados. Si falla también la restauración del dispositivo nativo, el cliente debe reabrir. La reversión de la aplicación anterior no puede sobrescribir el punto de control más reciente.

Si la recuperación exige reabrir el proyecto y la restauración nativa se completa, la referencia conserva el último catálogo publicado y rechaza escrituras y vistas previas nuevas en todas las instancias del proyecto. Al reabrir se puede leer el último punto de control y crear propuestas para su revisión actual.

Un verificador sin conexión comprueba la traza MCP de reapertura externa y el OSTFP exportado en ambas fases. La referencia de Windows cubre los modos de diario de reversión SQLite y WAL.

El mismo verificador sin conexión comprueba una sesión MCP cerrada tras un fallo irrecuperable, incluidas las solicitudes revocadas y el archivo ganador al reabrir.

El verificador MCP externo distingue un guardado ganador de un guardado interrumpido que nunca se confirma. Para este último compara los OSTFP bloqueado y reabierto con una exportación previa a la edición.

La evidencia MCP opcional de reintento verifica los recibos de aplicación y reversión en la sesión reabierta, un cambio aislado en el estado guardado del dispositivo objetivo y la restauración exacta del OSTFP reabierto.

El verificador de reintentos externo también comprueba que todos los miembros OSTFP ajenos a una aplicación sean idénticos byte por byte.

La prueba de reintento de estado nativo también comprueba que los cambios del manifiesto y de la sesión de producción se limiten a la suma de comprobación y longitud del estado seleccionado y a la suma del documento actualizado.

Ambos SDK permiten comprobar propuestas tipadas antes de enviarlas al código nativo. Las pruebas compartidas comparan 23 decisiones inmediatas y 26 por bloque, incluidos el orden de permisos, los datos obsoletos del catálogo, los valores tipados y el límite de fotogramas. [API del SDK](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [Prueba de referencia](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

Si el anfitrión construye la solicitud directamente, la revisión debe ser el número 1. Ambos SDK devuelven `invalid-proposal` si es un booleano.

La referencia de macOS registra una subclase AUv3 en el proceso con un árbol de parámetros agrupado. El SDK TypeScript en Node.js y Python generaron propuestas inmediatas equivalentes para dos direcciones distintas con los mismos 32 bits bajos. Aplicar y deshacer el cambio de Node.js en `9007199254740993` dejó intacta la dirección `1`. El alcance es el control inmediato de la unidad de prueba registrada. [Prueba en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

Dos instancias nativas de prueba AUv3 tienen el mismo producto, ID y valores iniciales. El anfitrión rechaza propuestas dirigidas a la otra instancia y aísla el recibo y deshacer. La salida sin conexión mono Float32 a 48 kHz sigue Apply y deshacer en la instancia elegida. La vista previa y la otra instancia conservan su PCM original. [Reproducción con dos instancias](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374)

Dos puntos iniciales de Production de dispositivos distintos usan la misma dirección AUv3 completa en un OSTFP. La referencia actualiza un punto, vuelve a abrir el paquete y aplica explícitamente el 25 % tras deshacer. Solo cambia la salida sin conexión de la instancia vinculada. [Reproducción AUv3 en OSTFP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

Una prueba separada de macOS captura el estado binario de documento de la unidad AUv3 registrada y lee los bytes exactos del miembro OSTFP vinculado. Al restaurarlo en un proceso nuevo se reprodujeron los parámetros guardados y el PCM de la instancia seleccionada. Quedan pendientes los AUv3 externos y la migración del estado. [Restauración nativa de estado AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211)

El anfitrión compartido aplica y deshace ediciones AUv3 con SQLite DELETE y WAL. Una conexión SQLite independiente comprueba el proyecto actualizado y el archivo original exacto tras deshacer. Project Sync coteja ambas salidas PCM nativas al preparar la vista. Interrumpir antes del commit preserva los bytes y el audio confirmados. Si se pierde la respuesta después del commit, se recupera el recibo persistente y repetir la misma solicitud deja intactos la revisión y el PCM. [Reproducción AUv3 con SQLite](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

La prueba de guardado AUv3 por MCP usa en la misma conexión una mezcla editable y una copia de solo lectura. Comprueba la edición rechazada y la ausencia de recibo, coteja la copia entre puntos de guardado y verifica el PCM en las dos confirmaciones del anfitrión. Pasaron tanto la simulación local de ganancia como la prueba nativa de macOS en CI, incluidas la restauración exacta de OSTFP, el PCM, la recuperación de recibos dentro del alcance y la reapertura. [Evidencia nativa de AUv3 por MCP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501) [Prueba AUv3 por MCP](../../../../examples/sdk/tools-editing/check_saved_au_mcp.py)

Un cliente MCP por entrada y salida estándar cancela las respuestas de Apply y deshacer de AUv3 después del commit de SQLite y recupera ambos resultados en la misma conexión. Revocar un dispositivo bloquea sus recibos anteriores mientras el otro sigue visible. El proyecto reabierto no hereda recibos ni deshacer de la conexión cerrada. La reproducción comprueba la identidad del archivo y el PCM nativo. [Reproducción AUv3 por MCP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

El módulo AUv3 de ganancia preparado para la prueba renderiza los pasos guardados en los fotogramas 188 y 375 y coincide en las 512 muestras del bloque negociado. Un cliente Node.js genera la propuesta con el SDK TypeScript. El anfitrión sin conexión permite un solo renderizado, revalida el permiso tras la confirmación y rechaza listas de pasos inválidas. Apple Multichannel Mixer aplica suavizado al evento de ganancia programado. [Pasos AUv3 negociados sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105) · [Medición del mezclador Apple](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

El siguiente bloque AUv3 sin conexión toma como base el 50 % leído del árbol de parámetros nativo y rechaza el 75 % obsoleto. Dos propuestas de TypeScript coinciden en las 1024 muestras, incluidos cuatro pasos entre bloques. Una prueba separada de cambio de tempo verifica pasos adyacentes en las muestras 511 y 512 y rechaza Source Ticks que coinciden en una muestra tras redondear. [Bloques AUv3 consecutivos](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317) · [Reproducción del límite](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

El módulo AUv3 de prueba también procesa una rampa de ganancia nativa desde el fotograma 508 hasta el 516 en dos bloques sin conexión. Las 1024 muestras PCM y el valor final leído del árbol coinciden al actualizar la caché en el hilo responsable del procesamiento sin conexión. La propuesta común de automatización tipada sigue transportando puntos discretos. [Rampa AUv3 nativa](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727)

La prueba AUv3 lee una pista lineal de Production guardada y la convierte en rampas nativas sin conexión. Verifica los cambios de tempo tanto en el límite como dentro del bloque, en 1024 muestras de las dos salidas. La sonda valida ambas entradas antes de programarlas y rechaza rampas superpuestas o inicios fuera del bloque. Los puntos finales fraccionarios quedan fuera del alcance verificado. [Separación de tempo en el límite](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873) · [Separación de tempo dentro del bloque](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

TypeScript y Python comprueban la operación de rampa en borrador, negociada por separado para un bloque emitido. Los casos comunes cubren permisos explícitos sobre valores numéricos, duración, solapamiento y compatibilidad con propuestas de pasos. El anfitrión revalida la solicitud tras confirmar y usa la oferta una sola vez. Windows reprodujo tres planes guardados con un procesador simulado. La prueba AUv3 de macOS aceptó las propuestas comunes y coincidió en las 1024 muestras por plan. Otras pruebas nativas rechazaron el despacho tras revocar permisos durante la confirmación y los pasos y rampas antes del final de una rampa activa en el siguiente bloque. En esta fase, las ofertas de renderizado temporizado son internas al anfitrión de referencia sin conexión. [Borrador de operación de rampa](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [Propuestas comunes en la prueba nativa](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450) · [Prueba de revocación](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465) · [Reserva entre bloques](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

La ruta opcional por canal local y MCP ofrece un bloque con alcance y reloj definidos. Permite una vista previa y renderiza tras la confirmación del anfitrión. La prueba AUv3 en macOS verificó el descubrimiento y la expiración por entrada y salida estándar. Una prueba posterior coincidió en 512 muestras PCM por MCP y rechazó otra instancia y la repetición. En Windows, VST3 y CLAP coincidieron mediante el canal local en los cambios de los fotogramas 1 y 3 y la ganancia final del 25 %, y rechazaron conexiones no autorizadas y repeticiones. La evidencia cubre los plug-ins de referencia y el procesamiento sin conexión. [Descubrimiento y renderizado temporizados](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [Descubrimiento nativo AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263) · [Renderizado nativo AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [Reproducción VST3 y CLAP](../../../../examples/sdk/tools-editing/check_native_automation.py)

Subprocesos MCP por entrada y salida estándar verifican los pasos nativos VST3 y CLAP en Windows. Ambos renderizan cuatro fotogramas a 48 kHz para preescucha, devuelven la ganancia sostenida y rechazan reutilizar la oferta. VST3 comprueba un canal y CLAP comprueba ambos. [Reproducción de pasos por MCP](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py)

La oferta y el resultado de referencia indican la frecuencia de muestreo PCM, los fotogramas, los canales y la disposición. Las pruebas MCP nativas de Windows comprobaron mono y estéreo planar. En macOS se verificó la salida mono AUv3. Las pruebas locales cubrieron también estéreo intercalado y rechazo de PCM inválido. El descriptor del canal temporizado y el registro MCP publican los mismos esquemas de salida. Los clientes VST3 y CLAP de Windows validaron con ellos las respuestas nativas. [Contrato PCM](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [Metadatos y PCM de AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

La referencia devuelve PCM temporizado que supera el límite de respuesta como una instantánea acotada a la conexión. MCP en Windows y macOS reensambló los 768000 bytes de un resultado estéreo sintético y verificó SHA-256. Ambos cancelaron la respuesta del renderizado completo y recuperaron el descriptor original por ID de instancia y bloque sin volver a renderizar. Las pruebas locales cubren el rechazo desde otra conexión, revocación, caducidad y lecturas repetidas de rangos. AUv3 nativo en macOS renderizó 49152 fotogramas mono en 96 bloques y recuperó los 393216 bytes tras cancelar la respuesta. La segunda instancia conservó su ganancia. [Contrato PCM por fragmentos](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [Reproducción nativa de audio largo](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

La referencia MCP externa también usa la ABI C instalada de Portable DSP sin anfitrión de plug-ins. Windows y Linux recuperaron los 768000 bytes de estéreo intercalado tras dos pasos de ganancia fija en una preescucha de 48000 fotogramas, comprobaron el resumen y rechazaron la repetición. [Reproducción de preescucha con Portable DSP](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Verificación en Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

La reproducción de rampas del anfitrión usa el ejemplo autónomo C++ GainTimeline. Windows y Linux comprobaron rampas adyacentes con bloques de 511 y 512 fotogramas y todos los bytes PCM estéreo tras cancelar la respuesta MCP. La prueba autónoma compara también 1, 257, 1024 y 48000 fotogramas. El adaptador asigna el fotograma inicial mantenido de OSTF al primer fotograma interpolado de Portable DSP. [Ejemplo de rampa autónoma](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Verificación del tamaño de bloque en Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

La ABI 1 opcional de Portable DSP ofrece rampas de ganancia con estado para audio intercalado. Los consumidores C instalados en Windows y Linux comprobaron una rampa entre bloques, el rechazo sin modificar audio ni estado, la entrada vacía y el reinicio. El enlace Python de Windows detecta los cuatro símbolos opcionales. La ABI C nueva renderizó una preescucha MCP con particiones de 511 fotogramas y recuperó los 768000 bytes PCM estéreo tras cancelar. Las pruebas dinámicas de ganancia fija siguen pasando con ambas bibliotecas compartidas. [Rampa de ganancia en C](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [Rampa de ganancia en Python](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks)

En Windows se ejecutó el mismo binario C histórico con estado con las bibliotecas ABI 1 original y de sustitución. Sus comprobaciones abarcan ganancia con estado, retardo, filtros planares, cadena lateral del compresor, limitación con anticipación y voces sinusoidales. [Procedimiento de sustitución de la ABI](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

La entrada C planar opcional acepta un búfer de entrada y otro de salida por canal. Windows y Linux verificaron escrituras en el mismo búfer o en uno separado, incluso combinadas, y una rampa que continúa desde una entrada intercalada. Los solapamientos inválidos y los recuentos de canales incorrectos preservaron las muestras y el historial. En Windows, el adaptador de Python usó planos Float32 escribibles sin copiarlos, gestionó la ausencia del símbolo planar y recuperó 768000 bytes de PCM planar por MCP después de cancelar. [Consumidor en C](../../../../sdk/portable-dsp/examples/c-api/main.c) · [Consumidor en Python](../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_gain_smoother.py)

La referencia MCP temporizada acepta una señal estéreo del anfitrión en el renderizador de la ABI C. La prueba `--dsp-vary-input` da a cada canal una señal repetida distinta con silencio y amplitudes de ambos signos. Windows y Linux cotejaron los 768000 bytes recuperados con la ganancia esperada muestra a muestra en ambas disposiciones. [Referencia MCP temporizada](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py)

Las cuatro ediciones describen la revisión del catálogo de VST3 y CLAP en Windows antes de Apply, después de Apply y después de deshacer, incluidos los recibos limitados al solicitante y las vistas nativas de Project Sync. [Reproducción del catálogo tipado](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

El anfitrión de referencia en Python recibe los mismos bytes de propuesta tipada de ambos SDK y dirige una propuesta numérica confirmada a la ganancia VST3 o CLAP de Windows. Los adaptadores ofrecen la misma interfaz de lectura del estado y actualización condicionada al valor previo. Rechaza ID no publicados, unidades incorrectas, permisos revocados y reenvíos obsoletos. Verifica el audio real y deshacer. [Reproducción nativa](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

Los adaptadores de referencia VST3 y CLAP en Windows también publican el significado de la ganancia con su procedencia y la unidad porcentual. El cliente busca la entrada en el catálogo autorizado y propone una edición para el ID devuelto. Ambos SDK coinciden antes de Apply, tras la lectura y después de deshacer. Es un mapeo de prueba. [Ejemplo de búsqueda semántica](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

La misma reproducción encuentra dos coincidencias semánticas editables en un proyecto. El cliente no propone cambios hasta que se elige una instancia y conserva ambos estados nativos y la revisión. Un cliente de solo lectura o sin acceso al dispositivo elegido tampoco genera propuestas. [Ejemplo con varios dispositivos](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

La prueba con ambos plug-ins activos simula cambios de revisión del catálogo después de la vista previa y al despachar en el adaptador. Se rechazan tanto una revisión antigua como un ID retirado del catálogo autorizado. Al leer el catálogo actualizado, el cliente puede aplicar y deshacer la edición. [Reproducción de actualización del catálogo](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Un cambio de correspondencia simulado tras confirmar una edición también bloquea el deshacer anterior sin escritura nativa ni cambio de revisión del proyecto. Una edición nueva tiene su propio deshacer y restaura exactamente el estado nativo anterior a ella en ambos formatos. [Deshacer tras cambiar la correspondencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

La referencia CLAP en Windows observa callbacks reales de reescaneo solo de valores al restaurar el estado. Volver a leer el catálogo autorizado conserva su revisión y se rechaza una propuesta basada en el valor anterior. Un nuevo Apply seguido de deshacer restaura los bytes del estado recuperado. [Reproducción del reescaneo CLAP](../examples/sdk/tools-editing/README.md#clap-value-rescan)

La prueba de metadatos CLAP de Windows emite una notificación combinada de información y valor al cambiar la etiqueta. Releer el descriptor avanza la revisión del catálogo autorizado y conserva la revisión del proyecto y el valor. Se rechaza la propuesta antigua y la siguiente notificación solo de valor no altera la revisión del catálogo. [Reproducción de metadatos CLAP](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

La prueba específica de VST3 en Windows conecta el callback nativo de cambio de título con la ruta común del catálogo. La referencia valida el título nuevo, rechaza la propuesta anterior y confirma la recuperación exacta del estado nativo tras una edición nueva y deshacer. [Reproducción de metadatos VST3](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

Los dos módulos nativos de metadatos también comparten un proyecto de referencia. Cada callback de título invalida solo su catálogo y deja aplicable una propuesta ya previsualizada para el otro dispositivo. Confirmar una edición avanza la revisión común del proyecto. [Prueba de metadatos con varios dispositivos](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

El proyecto de referencia ofrece consultas periódicas del catálogo limitadas a la suscripción. Los cambios reales de título de VST3 y CLAP llegaron solo a los clientes con permiso de lectura y no publicaron una revisión de Project Sync. Sustituir la vinculación cierra las consultas anteriores y la reconexión parte de una nueva base autorizada. [Prueba de consulta periódica del catálogo](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

Si un dispositivo deja de estar disponible durante una consulta del catálogo, la referencia conserva la última lectura correcta como base y devuelve el cambio pendiente al recuperarse. La revocación prevalece aunque falle la lectura en curso. [Recuperación de la consulta](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

La guía distingue la recuperación CLAP que solo cambia valores y mantiene ambas revisiones de los avisos de metadatos o título que solo avanzan la revisión del catálogo del dispositivo que notifica. [Comprobación de avisos nativos](../examples/sdk/tools-editing/README.md#clap-value-rescan)

La prueba CLAP rechaza una propuesta tipada confirmada del 25,5 % cuando no puede confirmar el mismo valor al leerlo de forma nativa. La vista previa acepta el valor dentro del intervalo publicado. El rechazo nativo conserva la ganancia confirmada del 25 %, la revisión, los bytes de estado y el deshacer pendiente. [Caso de precisión nativa](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

El anfitrión de referencia conserva durante una sesión los recibos de Apply confirmados. En Windows, ambos formatos devuelven el recibo original ante un reintento autorizado con bytes idénticos, incluso después de deshacer. Reutilizar un ID con bytes distintos genera un conflicto y revocar el acceso bloquea la recuperación. Al mantener en curso la primera escritura nativa mientras llegan dos solicitudes más, ambos adaptadores confirman un solo Apply y conservan un deshacer. [Ejemplo de recibos](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

El anfitrión aísla los recibos por ámbito del solicitante local. VST3 y CLAP en Windows verifican el uso independiente del mismo ID, la denegación para un solicitante de solo lectura o revocado y el deshacer exacto de las dos ediciones. Los identificadores de ámbito son locales al proceso. [Ejemplo de ámbito del solicitante](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

La vinculación de parámetros de Python liga el acceso del solicitante a una suscripción de Project Sync. Las pruebas VST3 y CLAP en Windows verifican que desvincular, sustituir la suscripción o cerrar el proyecto revoca la ruta anterior. Al desvincular al primer cliente, la suscripción y el recibo del segundo siguen disponibles. [Ejemplo de vinculación a la suscripción](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

Los clientes de referencia VST3, CLAP y AUv3 comparten una reproducción numérica inmediata para descubrimiento, rechazo del destino incorrecto, vista previa, Apply, recuperación del recibo y deshacer. Windows verificó la lectura nativa, el estado intacto del otro dispositivo y exactamente dos escrituras nativas por destino, también por un canal JSON con otro proceso. En macOS, las pruebas AUv3 dentro del proceso y por canal JSON separado cotejaron el PCM de ambos dispositivos antes y después de Apply y después de deshacer. [Reproducción con cliente común](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [Verificación AUv3 en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

El cliente del canal JSON local valida los catálogos devueltos. La reproducción común coteja la revisión del proyecto y los valores legibles de ambas instancias durante Apply, la recuperación del recibo y deshacer. Pasaron las pruebas VST3/CLAP y JavaScript de Windows. JavaScript aceptó un descriptor adicional sin permiso de lectura y rechazó respuestas inyectadas que revelaban su valor o indicaban una revisión obsoleta del otro dispositivo. En macOS pasaron las pruebas nativas AUv3 y MCP con las mismas comprobaciones. [Verificador de anfitrión externo](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Resultados en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

Antes del descubrimiento, el verificador del canal de edición inmediata negocia mediante el SDK la revisión 1 y la operación tipada entre las capacidades anunciadas por el anfitrión. Las pruebas locales rechazan revisiones no admitidas, operaciones ausentes, destinos distintos o requisitos no disponibles antes de leer el catálogo. JavaScript y los módulos nativos de Windows pasaron la misma comprobación. En CI de macOS pasaron la prueba externa actualizada y los casos nativos AUv3. [Negociación y reproducción de operaciones](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Resultados en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834785)

El borrador opcional de edición inmediata entre formatos define el contrato del anfitrión y exige evidencia nativa para declarar un formato compatible. La referencia cubre VST3, CLAP y AUv3 dentro de las pruebas descritas. El verificador externo del canal también prueba una conexión con dos ganancias legibles y solo una editable. En Windows, el CLAP de solo lectura rechazó la vista previa y Apply sin recibo, cambio de revisión, escritura nativa ni solicitud de confirmación, y conservó su estado exacto durante la edición VST3 y su deshacer. En CI de macOS, la prueba nativa AUv3 con dos instancias, una de solo lectura, cotejó ambas salidas PCM antes y después de deshacer. El verificador externo usa el SDK para validar las capacidades antes de negociar y rechaza respuestas incompletas o demasiado grandes, claves JSON duplicadas y constantes numéricas ajenas a JSON. [Evidencia nativa de AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) Queda pendiente la ejecución en DAW independientes. [Perfil de edición inmediata entre formatos](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile) · [Reproducción con permisos distintos](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Una sesión de referencia dirige una edición inmediata a cualquiera de dos formatos nativos distintos. Las reproducciones VST3 y CLAP en Windows y AUv3 y CLAP en macOS compararon cada PCM con sus muestras de referencia y verificaron que el otro dispositivo conserve el estado exacto durante la vista previa, Apply, el reintento y deshacer. Windows también pasó por un canal JSON local, con mediciones nativas al confirmar y tras salir el cliente separado. La prueba del canal JSON en macOS está incluida en CI. [Reproducción nativa entre formatos](../../../../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [Resultados en proceso en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

La prueba MCP por entrada y salida estándar en Windows también usa una conexión con VST3 editable y CLAP visible de solo lectura. En CLAP se denegaron la vista previa y Apply sin recibo. Sus valores del catálogo y su estado nativo se conservaron durante Apply y deshacer de VST3. [Prueba MCP](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

La pareja AUv3 y CLAP de macOS pasó la edición inmediata por canal JSON y la prueba independiente de guardado OSTFP. Esta verificó el PCM de cada dispositivo y sus vínculos de guardado tras reiniciar el proceso y deshacer. El trabajo CI revalidó la identidad del punto guardado y de los módulos de prueba antes de publicar la evidencia. [Prueba de guardado en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [Adaptador de guardado de referencia](../../../../examples/sdk/tools-editing/au_clap_checkpoint_adapter.py)

La reproducción MCP nativa de Windows revoca permisos de escritura mientras el anfitrión confirma Apply en VST3 y deshacer en CLAP. Ambas operaciones se deniegan y el reintento no vuelve a solicitar confirmación. La edición CLAP confirmada antes del deshacer denegado conserva su estado nativo exacto y ambos catálogos siguen legibles. [Prueba MCP](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

Después de preparar el cambio nativo, el anfitrión de referencia vuelve a comprobar los permisos efectivos de lectura y escritura antes de confirmar el punto de guardado. En Windows con VST3 y CLAP reales, la prueba MCP con el diario de reversión y WAL de SQLite verificó la denegación, la reversión nativa y un OSTFP idéntico al revocar el permiso durante la preparación. Al restablecerlo, deshacer se completó. [Reproducción de guardado por MCP](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py)

La prueba nativa de guardado en Windows también revoca la escritura cuando ya existe un plan persistente de deshacer pero aún no el recibo correspondiente de guardado. Un lector SQLite independiente comprueba que el plan por sí solo no confirma el deshacer. Si la revisión permanece estable, la misma solicitud puede confirmarse tras restaurar el permiso y su recibo coincide con la operación preparada. [Reproducción de guardado por MCP](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py) · [Evidencia de DELETE y WAL en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553)

Las pruebas VST3 y CLAP en Windows por canal JSON y MCP recuperan un deshacer completado y lo reintentan con su revisión de proyecto e ID originales. La respuesta y la revisión coinciden con el primer deshacer, sin una segunda aprobación ni escritura. El mismo reintento pasó con AUv3 por canal JSON en macOS. [Reproducción con cliente MCP](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [Verificación AUv3 en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

El verificador externo admite un ejecutable anfitrión y argumentos aportados por el solicitante. En Windows comprobó el descubrimiento de ganancia por ID semántico y la selección por ID público explícito con VST3 y CLAP nativos. Otro anfitrión JavaScript usa el SDK TypeScript y renderiza la ganancia en memoria. Cotejó ambos flujos PCM Float32 después de cada escritura y registró dos escrituras por dispositivo, mientras el cliente Python verificaba recibos y deshacer. El audio nativo y el guardado de un DAW independiente requieren una prueba aparte. [Instrucciones para un anfitrión externo](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

La prueba del anfitrión JavaScript guarda una instantánea JSON interna antes de publicar cada edición. Windows y macOS verificaron la ganancia y el PCM en un proceso nuevo tras Apply y deshacer, el guardado rechazado antes de modificar, el rechazo de propuestas obsoletas y la caducidad de recibos al cerrar la sesión. El verificador acepta un comando externo y descubre las identidades del proyecto y los parámetros. Windows probó esta entrada con otro ID de proyecto, dos ID de ganancia distintos y una revisión inicial diferente. [Reproducción del punto de guardado](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [Verificación en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

El adaptador AUv3 conecta el verificador externo con un OSTFP guardado en SQLite, reabre en una sesión Project Sync nueva e informa del PCM después de cada guardado exitoso y al reabrir. macOS verificó dos instancias AUv3 nativas, el rechazo de solicitudes de sesiones obsoletas y el deshacer byte por byte del OSTFP. Windows verificó el almacenamiento y el protocolo con un DSP sustituto, incluida la comparación PCM inmediatamente después de un guardado fallido. [Adaptador AUv3](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [Verificación de AUv3 nativo en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

Windows también verificó OSTFP con respaldo SQLite para VST3 y CLAP activos. Las sondas nativas exponen cuatro fotogramas Float32 renderizados para VST3 mono y ambos canales de CLAP. El verificador cotejó el PCM al reabrir, después de Apply y después de deshacer. El adaptador comprobó el PCM intacto tras un guardado rechazado y el OSTFP idéntico byte por byte al deshacer. [Adaptador de guardado VST3 y CLAP](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

El verificador puede escribir evidencia JSON tras superar todas las comprobaciones. En Windows se cotejaron las respuestas de protocolo, el PCM, las identidades de archivo y las identidades OSTFP del adaptador nativo VST3/CLAP, además de la identidad del archivo de guardado de la prueba JavaScript. Si una ejecución falla, no genera informe ni reemplaza uno existente. [Verificador de evidencia del punto de guardado](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

La revisión sin conexión usa las mismas expectativas de prueba sin iniciar un anfitrión. Windows verificó los informes VST3/CLAP y JavaScript y rechazó cambios en solicitudes, respuestas, PCM, identidades del punto de guardado, orden de etapas o discrepancias en los archivos de entrada aportados. macOS verificó la generación de evidencia nativa AUv3. [Generación de evidencia en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

La evidencia estricta exige un archivo guardado no vacío tras cada etapa persistente y ningún punto de guardado en la ruta del guardado fallido. Si se guarda directamente en OSTFP, compara la identidad del archivo con la última identidad informada del paquete. Windows verificó evidencia VST3/CLAP activa con SQLite y la revisión sin conexión de archivo directo con un informe simulado. [Reproducción del punto de guardado](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

El adaptador nativo VST3/CLAP de Windows también completó la prueba real con archivo directo. Restaura el estado desde el OSTFP tras cotejarlo con un diario SQLite adyacente y rechazó un archivo cambiado o un diario ausente. La prueba usa un solo escritor y queda pendiente la captura en un DAW independiente. [Reproducción con archivo directo](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

La prueba de archivo directo puede reanudar de forma explícita una escritura interrumpida si el archivo coincide exactamente con el antecesor registrado y el diario contiene el recibo de la revisión guardada actual. VST3/CLAP en Windows verificaron la recuperación tras interrumpir después del commit de Apply, la lectura del destino y el PCM intacto del otro dispositivo. Las pruebas específicas también cubren interrumpir antes del commit y rechazar la sustitución de bytes ajenos. [Opción de recuperación](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

La prueba nativa de deshacer en Windows interrumpe el reemplazo de archivo después del commit de deshacer en el diario. Tras una recuperación explícita vuelven los dos flujos PCM y el OSTFP exacto anterior a la edición. La sesión nueva rechaza propuestas antiguas e inicia un ámbito de recibos y un historial de deshacer nuevos. [Reproducción de interrupción al deshacer](../../../../examples/sdk/tools-editing/test_direct_checkpoint_publication.py)

El adaptador de referencia AUv3 expone las mismas operaciones de archivo directo y recuperación. CI de macOS superó las pruebas AUv3 de archivo directo e interrupción de deshacer. CI de Linux revisó los informes de archivo directo de ambas plataformas junto con sus informes SQLite. [Resultados del punto de guardado](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

La prueba con un solo escritor recupera la primera publicación interrumpida si el recibo confirmado coincide con el archivo provisional aún pendiente. CI de Windows y macOS recuperó el PCM original del plug-in. Se rechazaron un archivo provisional que no coincidía, uno sin commit y la eliminación después de publicar correctamente. [CI de primera publicación](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

La prueba externa permite seleccionar por ID público una ganancia porcentual legible y editable para cada instancia. Windows verificó la reproducción en vivo y sin conexión con la prueba JavaScript sin etiqueta semántica y con ID explícitos en VST3/CLAP nativos. El verificador rechazó valores intercambiados e ID ajenos a las instancias configuradas. [Reproducción del punto de guardado externo](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

La referencia de edición tipada aplica un valor numérico a un dispositivo activo y guarda su estado nativo en OSTFP antes de publicar la vista Project Sync. VST3 y CLAP en Windows verificaron las ganancias guardadas vistas por el observador y la restauración exacta del ZIP al deshacer. La vista previa, el rechazo y la repetición de recibos no emiten avisos nuevos. [Ejemplo de edición con guardado](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Las cuatro guías de edición de Tools documentan la edición de referencia y los nueve pasos para un DAW externo. El generador conserva los campos de evidencia y los comandos en los cuatro idiomas. Las pruebas del verificador cubren el alcance y la evidencia de guardado con un adaptador de prueba. Para obtener resultados de un DAW independiente hay que ejecutar el anfitrión real. [Procedimiento para un DAW externo](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

La prueba de referencia con SQLite en Windows puede conservar el descriptor, la solicitud y la propuesta nativos de VST3 y cotejarlos con la edición confirmada. El mismo procedimiento comprueba un VST3 con estado y una sola nota seleccionada. [Procedimiento para un DAW externo](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

También se pueden importar evidencias de Project Sync desde un directorio de exportación del DAW. El comprobador valida la traza, los OSTFP guardados y los mensajes capturados con el mismo caso de prueba. El informe registra el modo de captura. [Procedimiento para un DAW externo](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

El verificador del perfil de edición puede conservar solicitudes, propuestas, proyectos guardados, partituras reabiertas y exportaciones finales. La verificación sin conexión contrasta los bytes con sus huellas y revisa la edición y el estado final a partir de los archivos. [Evidencia del adaptador externo](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

El verificador del perfil de edición también comprueba la solicitud y la propuesta esperadas de cada caso durante la ejecución y sin conexión. Verifica el orden y la selección de notas, los Source Ticks absolutos, los límites armónicos y los casos con propuestas deliberadamente no válidas.

Los casos opcionales de vista previa del perfil de edición comparan un candidato válido con la edición esperada y verifican que el proyecto persistido y la profundidad de Deshacer declarada se mantienen durante la cancelación. Abarcan Core y OSTFP.

Los casos opcionales de vista previa y aplicación del perfil de edición registran el candidato y el proyecto de trabajo antes de aplicar, y luego comprueban la partitura guardada y reabierta y el resultado de Deshacer. Comparan la profundidad durante la vista previa con la inicial, de forma independiente de los recuentos posteriores.

La CI de distribución del SDK incluye las pruebas del perfil de edición por entrada y salida estándar en Linux, Windows y macOS, con ambas comprobaciones de vista previa. Otro trabajo de Linux comprueba sin conexión los tres informes y sus exportaciones.

En la prueba opcional con oferta previa, ambos anfitriones rechazan una descripción en ejecución que añade una operación no anunciada antes de pedir una propuesta. Un control comprueba que una restricción legítima permite Aplicar y Deshacer.

La comprobación opcional del perfil de edición evalúa una regla propuesta de restricción. Detecta revisiones y pares añadidos, requisitos relajados y pares duplicados sin iniciar la herramienta.

La prueba del perfil de edición por entrada y salida estándar guarda una oferta previa con revisión 1 y una descripción en ejecución que la retira. Ambos anfitriones omiten la solicitud y conservan Core, OSTFP y Deshacer.

La comprobación previa del perfil de edición lee el JSON de capacidades de ambos componentes sin iniciarlos. Evalúa la operación en la revisión 1 y puede compararla con una descripción de ejecución capturada.

La evidencia del perfil de edición por entrada y salida estándar puede conservar cada respuesta describe. La verificación sin conexión coteja los bytes y vuelve a determinar si la operación solicitada era posible.

El perfil de edición por entrada y salida estándar rechaza un descriptor estructuralmente no válido antes de editar Core u OSTFP. Ambos anfitriones devuelven el mismo diagnóstico estructurado y conservan el proyecto y Deshacer.

El comparador de Editing Profile verifica dos capturas de entrada y salida estándar y contrasta las solicitudes y propuestas JSON, el contenido musical guardado y Deshacer de ambos anfitriones de referencia.

El verificador del perfil de edición puede ejecutar un script de herramienta local con ambos anfitriones de referencia. La evidencia identifica el script y el intérprete por separado y permite comprobar el resultado sin conexión.

El verificador del perfil de edición admite herramientas JavaScript y Python. Los mismos anfitriones JavaScript y Python verifican negociación, vista previa, Aplicar, guardado y Deshacer en ambas herramientas.

La prueba del perfil de edición por entrada y salida estándar incluye una herramienta sin revisión común y otra con un destino de operación distinto. Ambos anfitriones deben conservar los bytes del proyecto y Deshacer, y omitir la solicitud de propuesta en Core y OSTFP.

La evidencia del perfil de edición por entrada y salida estándar puede identificar tanto el script que inicia el adaptador como el ejecutable del intérprete. La verificación de distribución coteja el script del adaptador de referencia de Python con el hash guardado.

El ejecutor del perfil de edición por entrada y salida estándar también admite un adaptador externo y le pasa el punto de entrada de la herramienta de prueba. La CI de distribución del SDK utiliza este punto de entrada para iniciar el adaptador de referencia de Python y conserva sus proyectos guardados y observaciones de Deshacer para la verificación sin conexión.

Un caso opcional de entrada y salida estándar guarda un proyecto competidor después de guardar y reabrir la edición de la herramienta. El verificador confirma que un Deshacer obsoleto conserva el proyecto más reciente y la profundidad de Deshacer informada. La matriz portable de CI cubre Core y OSTFP.

El adaptador de referencia de Python por entrada y salida estándar puede guardar su proyecto en SQLite. La prueba observa la revisión guardada durante la vista previa y comprueba la revisión antes de reemplazar el contenido al aplicar o deshacer. El adaptador exporta el punto de control final para la comparación de ambos anfitriones.

La referencia portátil de SQLite admite una comprobación opcional de la base de datos cerrada. Tanto en la ejecución como sin conexión se revisan la revisión final, los bytes exactos del proyecto y el segundo espacio de nombres, que debe conservarse. Cada ejecutor de CI verifica sus archivos antes de publicarlos.

El verificador de evidencia de edición también acepta el anfitrión de referencia Node.js como adaptador. Windows verificó los 30 casos nativos VST3, sus tres niveles de deshacer y las exportaciones esperadas. El informe identifica la compilación de referencia. [Comando del adaptador de referencia](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

En los dos formatos de Windows, otro escritor SQLite gana la carrera por guardar el punto. La edición tipada que pierde restaura el estado activo y no crea aviso ni deshacer. El anfitrión carga el sucesor ganador, publica sus valores guardados una vez y acepta una edición nueva y un deshacer exacto del ZIP. Si se omitieron varias revisiones, exige reabrir. [Ejemplo de guardado concurrente y recarga](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Apply tipado con guardado se recupera de una respuesta SQLite descartada a propósito mediante el recibo exacto del punto de guardado. VST3 y CLAP en Windows verifican una escritura y una revisión publicada para el intento confirmado. Interrumpir antes del commit restaura el estado nativo sin crear deshacer ni aviso. [Ejemplo de recuperación del guardado](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

El deshacer tipado con guardado usa la misma recuperación por recibo exacto. VST3 y CLAP en Windows verifican una única publicación de la restauración tras perder la respuesta de guardado, con los recibos de Apply y del deshacer persistido aún disponibles. Otro proceso recupera la revisión de deshacer sin escribir un punto adicional. [Ejemplo de recuperación de deshacer](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Los dos formatos de Windows también verifican recuperar un Apply anterior superado por otro proceso SQLite. El ZIP más reciente sigue guardado, se suprime el aviso antiguo y la referencia exige reabrir antes de previsualizar o aplicar otro cambio. [Ejemplo de guardado superado](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Procesos nuevos de VST3 y CLAP reabren la revisión 8 de SQLite, inician instancias nuevas de Project Sync en la revisión 1 de vista y siguen guardando en las revisiones 9 y 10 de SQLite. El anfitrión reabierto rechaza propuestas de la instancia anterior. Deshacer restaura byte por byte el archivo reabierto. [Ejemplo de reapertura](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

El verificador de guardado tipado reproduce en JavaScript los archivos de puntos de VST3 y CLAP. Para cada dispositivo, las 17 etapas ejecutadas en Python coinciden en identidades de archivo, valores, revisiones de vista y avisos con JavaScript, incluida una nueva vinculación tras reabrir. [Reproducción entre lenguajes](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

La sonda nativa VST3 de Project Sync en Windows reproduce los bytes de vista de ambos lenguajes para cada historial tipado de 17 etapas. Dos Tools activos sustituyen sus suscripciones al reabrir y rechazan avisos retirados y respuestas por debajo de la revisión solicitada. Las solicitudes duplicadas o rechazadas no añaden lecturas de instantáneas. [Prueba nativa de guardado tipado](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Los ejemplos de partitura guardada y proyecto con audio usan la sonda nativa VST3 Project Sync y comparan vistas registradas por los anfitriones JavaScript y Python. Windows verificó una reapertura independiente con suscripciones nuevas, la conservación del archivo y el WAV y el rechazo de permisos retirados. [Compilación y pruebas de Project Sync nativo](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

La prueba de proyecto guardado con audio documenta respuestas tardías tras deshacer, un intento fallido de generar la vista autorizada seguido de un reintento exitoso, y la reapertura de la variante con edición de velocidad en ambos SDK. La referencia verifica la restauración exacta de los puntos y una sola captura por suscripción nueva al reabrir. [Recuperación y reapertura](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo)

La prueba del interruptor CLAP en Windows comprueba las decisiones de ambos SDK para un parámetro booleano activo. Las ediciones confirmadas silencian la salida estéreo. Deshacer restaura los bytes y muestras originales, y una instancia nueva reabre el estado silenciado guardado. [Reproducción de booleanos](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

La prueba del interruptor VST3 en Windows usa la misma propuesta booleana y comprueba el audio mono. Su identidad de clase y estado binario son específicos de VST3. [Reproducción booleana en dos formatos](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

Las pruebas de opciones CLAP y VST3 en Windows asignan los mismos tres ID estables a sus valores nativos enumerados. Ambos SDK comprueban las decisiones. Las sondas nativas verifican salida estéreo en CLAP y mono en VST3, deshacer y restauración del estado guardado. [Reproducción de opciones](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

Las cuatro ediciones mantienen los mismos comandos, opciones de compilación VST3 e ID de propuestas para las pruebas de booleanos y opciones. En Windows la referencia verificó ganancia cero tras restaurar el interruptor y 200 % tras restaurar la opción guardada. [Reproducción localizada](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

Ambos SDK validan automatización tipada por pasos en un bloque de renderizado otorgado por el anfitrión. Los 26 casos comunes cubren desplazamientos, revisión e identidad del bloque y un permiso de automatización independiente del de escritura. La comprobación precede al envío al procesador nativo. [Propuesta de automatización](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

La prueba de ganancia CLAP envía un plan confirmado de dos puntos a un bloque estéreo de cuatro fotogramas. Verifica los desplazamientos y la ganancia final. La referencia también comprueba permiso revocado, reutilización del bloque y ganancia nativa obsoleta. [Reproducción nativa de automatización](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

La prueba de automatización VST3 carga el mismo plan validado en una cola nativa de parámetros y coincide con el canal izquierdo de CLAP. La sonda comprueba la ganancia mantenida del bloque anterior y rechaza un punto posterior inválido antes de modificar la salida. El comportamiento nativo en otros plug-ins y anfitriones queda pendiente. [Prueba de automatización en dos formatos](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

La prueba del carril guardado reabre el mismo OSTFP con ambos SDK, evalúa los valores normalizados de paso para los ID de dispositivo nativos y calcula las posiciones exactas al cruzar un cambio de tempo. Los adaptadores generan el mismo plan de ganancia. El punto del fotograma final se excluye de ese bloque y se rechazan las colisiones por redondeo. [Reproducción del carril guardado](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

Ambos SDK insertan un punto normalizado en un Source Tick libre y conservan los puntos existentes y los bytes de miembros ajenos. Windows verifica el valor insertado en el fotograma 2, el carril CLAP intacto y el deshacer exacto antes y después de un guardado concurrente. [Ejemplo de inserción](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

Los dos SDK eliminan un punto existente de paso numérico y conservan los tokens adyacentes. En Windows, VST3 y CLAP mantienen la ganancia anterior al eliminarlo, y deshacer restaura el ZIP original y el sonido VST3. El escritor rechaza eliminar el último punto del carril. [Ejemplo de eliminación](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

La prueba de VST3 Tool en Windows negocia la eliminación de un punto guardado y devuelve la misma oferta acotada que ambos SDK. Una modificación concurrente del punto gana frente a la eliminación ya revisada. Una nueva eliminación puede confirmarse y deshacer restaura exactamente el ZIP ganador. [Reproducción de la propuesta de eliminación](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

Ambos SDK y dos módulos VST3 Tool en Windows reprodujeron las vistas acotadas de puntos en 12 puntos de guardado persistentes de eliminación. La vista previa y las propuestas rechazadas no causaron lecturas adicionales. [Reproducción de sincronización al eliminar](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

El verificador de automatización guardada en Windows usa el módulo VST3 de ganancia con automatización, el módulo de ganancia CLAP y, de forma opcional, sondas nativas VST3 de propuestas y de Project Sync. Las cuatro ediciones mantienen el comando exacto y distinguen audio activo, ZIP guardado y vistas de suscriptores. [Guía de automatización guardada](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

La referencia de inserción negocia una capacidad de anfitrión distinta y exige un tick libre en el ZIP fijado. TypeScript y Python generan los mismos bytes de propuesta. Otro escritor SQLite que inserta en el mismo tick gana sin habilitar deshacer para la inserción que pierde. Una nueva solicitud para el tick ocupado es rechazada. [Reproducción de la propuesta de inserción](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

La prueba VST3 Tool en Windows anuncia la inserción y devuelve los mismos bytes de propuesta acotada que ambos SDK. El anfitrión usa esa oferta nativa para confirmar en SQLite, probar conflictos y deshacer. El Tool rechaza un carril ajeno o un contexto de reemplazo. [Oferta nativa de inserción](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

Ambos SDK reproducen 13 etapas de inserción guardada, incluidas las de confirmación y las que dejan intacto el estado. Dos Tools VST3 en Windows leen las mismas vistas acotadas, con una posición explícitamente vacía tras deshacer y el valor ganador tras un guardado en el mismo tick. Las propuestas rechazadas y avisos duplicados no añaden lecturas. [Sincronización al insertar](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

La misma prueba compara cinco orígenes de bloque entre ambos SDK. Cubre ganancia mantenida, cambios en el límite izquierdo y una ventana vacía. La primera ventana se renderiza en los módulos nativos. [Comparación de bloques](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

La prueba de ventanas adyacentes renderiza tres bloques en la misma instancia nativa de cada formato y verifica el valor que mantiene el procesador. Incluye un evento en el límite, un bloque sin eventos y el rechazo de una ganancia obsoleta en el segundo bloque. [Ventanas adyacentes](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

La reproducción de carril guardado en Windows también comienza en la muestra 2 de una instancia nueva tras restaurar un estado preparado al 50 %. Ambos formatos verifican el audio y rechazan estados sin preparar, obsoletos o ajenos antes de renderizar. La prueba cubre la ganancia de prueba que no depende del historial de la señal. [Reproducción desde otra posición](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

Las cuatro ediciones explican las distintas líneas de tiempo de la propuesta y de las muestras nativas, el cambio de tempo en Source Tick 2 y la reproducción desde otra posición del carril guardado. [Guía de automatización](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

TypeScript y Python preparan cambios de un punto existente en la automatización numérica por pasos del dispositivo. La referencia verifica los bytes intactos de otros miembros, el audio nativo actualizado, la lectura del valor confirmado y la restauración de los bytes originales mediante deshacer en otro proceso. [API y ejemplo de punto guardado](../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

La referencia del punto guardado negocia una operación persistente aparte, compara bytes de los codificadores, comprueba permisos y revisiones vigentes y prueba un guardado concurrente. El anfitrión Python controla la confirmación condicional y deshacer. [Negociación de la edición persistente](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

Las referencias Project Sync de ambos SDK reproducen las vistas de puntos guardados autorizadas de puntos SQLite confirmados. El editor puede mantener la selección CLAP, actualizar en segundo plano un punto VST3 y revocar esa vista. Confirmar y deshacer notifican, y una edición que pierde no emite aviso adicional. [Sincronización del punto guardado](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

El comando de referencia de Windows ejecuta juntas las sondas nativas de propuestas VST3 y Project Sync. Las cuatro ediciones muestran las revisiones y ganancias guardadas por separado de los avisos Project Sync observados. [Comando de verificación conjunta](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

La sonda ABI VST3 de Windows reproduce en dos instancias de Tool la traza de siete etapas de cada SDK para un punto guardado. Verifica los bytes exactos de la vista, la revocación del alcance, las respuestas tardías y el número de lecturas de instantáneas. [Sincronización nativa de puntos guardados](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

La prueba de perfil de Windows genera una propuesta de edición con guardado por la ABI compartida de VST3 Tools. Su respuesta coincide con los codificadores de ambos SDK y se usa en las pruebas de guardado, audio y deshacer del anfitrión. [Reproducción de propuestas VST3](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

La prueba del punto guardado actualiza las propuestas nativas después de un guardado concurrente de CLAP y un deshacer exacto en bytes. Ambos SDK comparan siete estados, entre confirmados y rechazados, y el audio nativo confirma que se preserva el otro carril. [Comparación de revisiones y audio](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

La sonda VST3 de Windows reproduce la traza independiente de actualización de siete etapas de cada SDK. Los conflictos y reintentos obsoletos no añaden lecturas de instantáneas. Las revisiones confirmadas 2 a 5 actualizan las dos instancias de Tool. [Reproducción nativa de conflicto y actualización](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

El SDK 0.5.0 amplió las consultas de orden de reproducción finito de Core 6.0.0 para incluir reproducción fija y silencio explícito por pista. Se documentan los diagnósticos de Part abierto sin resolver, pista sin especificar y consultas con Clip Choices, junto con los lenguajes y versiones compatibles. [Contrato de API](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [Partitura y diagramas](../../../guides/es/score.md#visit-parts)

En el SDK 0.4.0, TypeScript/JavaScript y Python vinculan las notas que se solapan con la posición de reproducción con sus notas de origen en un plan fijo y finito de Core 6.0.0. Cubren Comp por Visit, silencio explícito y Sections adyacentes con cortes. Quedan pendientes la realización por Part, Clip Choices, reproducción en vivo, motores externos y API equivalentes en C++ y Rust. [Alcance y diagnósticos](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

El índice por objetivos de cada lenguaje permite encontrar las API públicas. Los diagramas ilustran el intervalo elegido, el sonido de las notas, la velocidad, los acordes, el tempo y los cambios en PCM. [Referencia de API por objetivos de SDK 0.3.0](../../../../sdk/reference/README.es.md)

TypeScript y Python del SDK 0.3.0 extraen por Source Tick las notas guardadas de un Core 6.0.0 independiente. La partitura común cubre 24 casos. Las versiones preliminares de C++ y Rust tienen ámbitos de compatibilidad propios. [API por lenguaje](../../../../sdk/reference/README.es.md) · [Contrato](../sdk/API_REFERENCE.md#read-a-core-note-window)

Los dos lenguajes del SDK 0.2.0 obtienen las notas de un Lite 1.0.0 independiente que se solapan con el intervalo elegido. Expanden la canción con un límite y devuelven inicio y fin en Source Tick, ID de clip y nota, altura MIDI y velocidad opcional. Las pistas múltiples de Core, la selección de Comp y el orden de reproducción quedan fuera de este alcance. [Diagramas](../../../guides/es/score.md#note-window) · [API](../sdk/API_REFERENCE.md#read-a-lite-note-window)

La lectura en 6.0 de Distributed Session 0.8, Generation 1.2.0 y Reproducibility 1.1.0 comprueba roles, versiones, vínculos con Score, ID activos de generación, declaraciones de materiales, autoridad de Snapshot y vinculaciones explícitas de materiales. Las opciones `--auto` y `--candidate` de ambos validadores abren nuevas combinaciones de roles y comprueban el estado musical y el grafo de referencias de reproducibilidad en un ZIP de generación sin historial. La prueba de lectura deja fuera un motor que aplique todos los eventos, la ejecución de modelos y la medición de todas las afirmaciones. [Ejemplo independiente de creación](../../../../examples/sdk/full_companions.py)

Si falla la comprobación de una declaración de Generation Context o de una instantánea, el validador devuelve el archivo interno y su JSON Pointer cuando puede identificarlos. [Ejemplos de diagnóstico de instantáneas de generación](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

Las versiones de desarrollo preliminares de C++ y Rust identifican recursos de Core 5.4.0 y 6.0.0 independientes. El anfitrión puede cotejar una grabación elegida por el usuario con la huella guardada o conservar la identidad calculada si no hay huella registrada. [C++](../sdk/cpp/README.md) · [Rust](../sdk/rust/README.md)

Las compilaciones de desarrollo de los SDK JavaScript y Python renderizan saturación tanh estática de Portable DSP 1.0.0 y 1.1.0. Once casos cubren ambas ediciones, incluida la curva de transferencia, los canales estéreo separados, la mezcla seca/procesada y el renderizado parcial. La automatización y el sobremuestreo quedan fuera de esta operación. [PCM](../../../guides/es/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json)

Los SDK de desarrollo de TypeScript/JavaScript y Python renderizan biquads normalizados estáticos en grafos en serie de Portable DSP 1.0.0 y 1.1.0. Las pruebas comunes de impulso, estéreo, valores subnormales y fallos numéricos comparan la salida float64 exacta de ambas ediciones. [Respuesta al impulso](../../../guides/es/audio.md#biquad) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

La importación de Rendering de cada SDK ofrece el renderizador PCM en serie existente. El ejemplo FIR usa ambas importaciones y reproduce la misma respuesta al impulso con instalaciones aisladas de npm y wheel. [Puntos de entrada de Rendering](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

Los mismos renderizadores en serie admiten convolución FIR con un núcleo en línea compartido en ambos perfiles. Las pruebas comunes comprueban salida float64 exacta, orden de los coeficientes, historiales por canal intercalado y límites exactos del presupuesto. [Respuesta impulsional FIR](../../../guides/es/audio.md#inline-fir) · [Vectores de prueba](../../../../sdk/fixtures/serial-inline-fir.json)

En ambos perfiles los renderizadores en serie también admiten recursos FIR de valores binary64 finitos vinculados mediante OSTFP. Antes de renderizar comprueban el tipo declarado, la cantidad de coeficientes y los bytes reales. [Vinculación de recursos](../../../guides/es/audio.md#resource-fir) · [Vectores de prueba](../../../../sdk/fixtures/serial-resource-fir.json)

Ambos perfiles admiten ventanas WAV PCM16 vinculadas a materiales audioSource en una Production Session fijada. El renderizador comprueba la frecuencia de muestreo, la asignación de canales y los fotogramas disponibles antes de convolucionar. [Diagrama de la ventana WAV](../../../guides/es/audio.md#wav-fir) · [Vectores de prueba](../../../../sdk/fixtures/serial-wav-fir.json)

Los ejemplos FIR basados en WAV pueden abrir explícitamente un OSTFP candidato 6.0 con `--candidate`. En Windows, los dos SDK instalados devolvieron las mismas muestras Float64, incluida la cola, para el OSTFP 5.4 original, el candidato y su proyección a 5.4. Ambos renderizadores devolvieron `SDK.UNSUPPORTED_FORMAT` para un grafo distinto de realimentación con parámetros. [Proyección y reproducción](../../../guides/es/audio.md#wav-fir-projection)

Los dos perfiles leen ventanas WAV PCM24 empaquetadas, incluido PCM extensible con tantos bits válidos como el ancho de contenedor. Las pruebas comparan respuestas equivalentes PCM16 y PCM24, extremos con signo y anchuras válidas no admitidas. [Ejemplo PCM24](../../../guides/es/audio.md#wav24-fir) · [Vectores de prueba](../../../../sdk/fixtures/serial-wav24-fir.json)

Ambos perfiles leen ventanas WAV PCM32 de enteros con signo. El ejemplo compara ventanas equivalentes de PCM16, PCM24 y PCM32 e ilustra los extremos de PCM32 con signo. [Ejemplo PCM32](../../../guides/es/audio.md#wav32-fir) · [Vectores de prueba](../../../../sdk/fixtures/serial-wav32-fir.json)

Ambos renderizadores FIR también leen ventanas WAV IEEE Float32 finitas con metadatos clásicos o extensibles. Las comprobaciones cubren amplitudes superiores a uno y valores no finitos en los desplazamientos seleccionados. [Ejemplo Float32](../../../guides/es/audio.md#float32-fir) · [Vectores de prueba](../../../../sdk/fixtures/serial-wav-float-fir.json)

La ruta FIR de recursos de audio también lee WAV PCM8 sin signo. El ejemplo comprueba el sesgo sin signo, un núcleo mono compartido por dos canales y la distinción entre un bloque de datos de tamaño impar y su byte de relleno RIFF. [Ejemplo PCM8](../../../guides/es/audio.md#pcm8-fir) · [Vectores de prueba](../../../../sdk/fixtures/serial-wav8-fir.json)

El renderizador en serie aplica a todos los canales una única ganancia de limitación de picos de muestras por fotograma. Los vectores comunes prueban anticipación cero, liberación, combinación de ganancia y retardo y salida de fotogramas completos tras un fallo numérico. [Portable DSP](../../../guides/es/audio.md#sample-peak-limiter)

Renderiza con limitación enlazada de picos de muestras y anticipación positiva acotada.

Renderiza con un compresor enlazado estático que usa su entrada como señal de detección. [Portable DSP](../../../guides/es/audio.md#linked-compressor)

Diseña un filtro paso alto de primer orden para eliminar DC en flujo continuo y procesa con el Biquad C++ instalado. [Portable DSP autónomo](../sdk/portable-dsp/README.md#streaming-dc-block)

La prueba de memoria de C++ observa asignaciones y liberaciones durante la preparación del retardo y luego comprueba la ganancia, el retardo, los filtros biquad y FIR, el compresor, el limitador anticipado y las voces sinusoidales en el hilo de procesamiento. [Compilación y pruebas independientes](../sdk/portable-dsp/README.md#build-and-run)

La biblioteca C++ independiente de Portable DSP y la vista previa de la ABI C compartida diseñan un ecualizador de campana a partir de frecuencia central, Q y ganancia en dB con signo. El ejemplo autónomo Python aplica los coeficientes con la biblioteca C instalada. Windows verificó la respuesta central, los coeficientes exactos de bypass a 0 dB, el tratamiento de diseños inválidos y la invariancia Float32 al cambiar el tamaño de bloque. [Ejemplo de ecualizador de campana](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band)

La biblioteca autónoma también diseña un filtro de muesca a partir de frecuencia central y Q en C++ y en la vista previa compartida de C. Windows probó el consumidor Python con tonos de 60 Hz y 120 Hz, con ganancias estabilizadas de −153,6281 dB y −0,0765 dB. La salida Float32 coincidió entre tamaños de bloque. [Ejemplo de filtro de muesca](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter)

La CLI autónoma para WAV PCM16 y el adaptador MCP local opcional también ofrecen el filtro de muesca. En Windows, la prueba estéreo a 48 kHz midió más de 75 dB de reducción de RMS estabilizado en el canal de 60 Hz y −0,076 dB en el de 120 Hz. La CLI y MCP produjeron archivos WAV idénticos entre tamaños de bloque. MCP omitió la operación si la DLL instalada no exponía el punto de entrada. [Ejemplo de WAV y MCP](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp)

La comparación OSTFP puede guardar coeficientes de muesca autónomos en el Serial Biquad existente. En Windows, ambos SDK renderizaron Float64 idéntico y coincidieron con la ABI C autónoma al redondear a Float32. Los dos validadores devolvieron cero diagnósticos. [Comparación OSTFP](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

La biblioteca C++ autónoma y la vista previa de la ABI C también diseñan un filtro paso banda de pico unitario a partir de frecuencia central y Q. Las pruebas nativas de Windows verificaron respuesta cero en DC y Nyquist. El consumidor Python comprobó el paso a 1200 Hz, la atenuación a 6000 Hz y la invariancia al tamaño de bloque. La CLI PCM16 WAV y MCP local produjeron archivos idénticos en Windows, con 0,000 dB a 1200 Hz y −28,099 dB a 6000 Hz. MCP omite la operación si no está disponible la nueva función de diseño. [Ejemplo de filtro paso banda](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [WAV y MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

La comparación OSTFP también guarda en Serial Biquad un diseño con 1200 Hz y Q 5. En Windows, la salida Float64 de ambos SDK coincidió y, tras redondear a Float32, también coincidió con la ABI C autónoma. Los dos validadores devolvieron cero diagnósticos. [Ejemplo OSTFP de paso banda](../sdk/portable-dsp/README.md#band-pass-biquad-project)

Los comandos WAV y las operaciones MCP locales de ecualización de campana, muesca y paso banda también aceptan PCM24 empaquetado, conservan el ancho de entrada e informan `sampleBits: 24`. La prueba mono de Windows verificó bytes idénticos de paso banda en CLI y MCP, niveles inferiores a un paso PCM16, relleno RIFF impar, bypass con ganancia cero, atenuación de muesca y rechazo a publicar una salida truncada. [Uso con WAV](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

Las operaciones WAV de paso alto y bajo en CLI y MCP conservan PCM24 empaquetado. La prueba estéreo de Windows obtuvo la misma salida para distintos bloques. El paso bajo mantuvo la DC con signo inferior a un paso PCM16 y el paso alto la eliminó. [Uso de filtros de corte con WAV](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

A partir de Python 3.12, los cinco filtros WAV autónomos aceptan PCM extensible de 24 bits válidos en un contenedor de 32 bits y escriben PCM24 empaquetado. En Windows, la salida de paso banda coincidió con la de una fuente empaquetada equivalente en CLI y MCP. Se rechazaron PCM32 de ancho completo, bits no utilizados distintos de cero y entradas truncadas sin publicar salida. [Entrada WAV de 24 en 32 bits](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

Los adaptadores MCP de filtros y WAV autónomo exponen la codificación de entrada y salida como metadatos opcionales de la herramienta. Las comprobaciones de protocolo en Windows verificaron los formatos empaquetados, la codificación de 24 en 32 bits solo de entrada y los metadatos de inspección de solo lectura. [Descubrir formatos WAV](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats)

La ruta autónoma PCM16 WAV y MCP local aplican el mismo diseño e informan el centro, Q y ganancia solicitados. Windows midió +6,000 dB a 1200 Hz y +0,241 dB a 6000 Hz y verificó salidas CLI y MCP idénticas para distintos bloques. El adaptador descubre el ecualizador solo si la biblioteca C instalada exporta las funciones de diseño y procesamiento. [EQ de WAV y MCP](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav)

Los coeficientes nativos normalizados se reutilizan en un nodo `biquad` de un documento OSTF existente. Para la misma entrada finita, Windows verificó bytes Float64 idénticos entre ambos SDK y bytes Float32 idénticos tras redondear frente al entorno independiente. [Comparación del Biquad del proyecto](../sdk/portable-dsp/README.md#high-pass-biquad-project)

La misma comparación guarda un ecualizador de campana nativo en un nodo `biquad` existente y lo vuelve a abrir con ambos SDK. Windows verificó cero diagnósticos de los validadores, salida en serie Float64 coincidente y los mismos bytes Float32 que el entorno nativo independiente. La prueba midió +6,000 dB en el centro de 1200 Hz y +0,241 dB a 6000 Hz. [Proyecto de ecualizador de campana](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

Las cuatro ediciones incluyen la preparación de la ABI C, el procesamiento en Python, el comando WAV, la solicitud MCP local y los intervalos PCM16 medidos para el mismo filtro paso alto. [Guía de lectura](../sdk/portable-dsp/README.md#streaming-dc-block)

La primera implementación aprobada del SDK genera armonía de cuatro compases sin conexión en Core 6.0.0 independiente con TypeScript/JavaScript y Python. La misma comprobación de candidatos acepta un Provider del solicitante y puede crear una partitura aparte para revisión. Una edición acotada de un OSTFP existente comprueba las identidades de ambas entradas, actualiza referencias compatibles de Production Session y conserva sus adjuntos. El transporte con IA en vivo queda para otra etapa. [API y ejemplos de armonía sin conexión](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

La generación de cuatro compases de Harmony usa el tramo seleccionado en 3/4, 4/4 o 6/8. Admite un compás distinto antes o después de la selección y conserva el tempo y los compases al escribir Core y OSTFP.

Ambos SDK resuelven la cuadrícula de compases en Source Ticks a partir del cambio de compás activo para Harmony, Melody, Bass, Rhythm y Phrase. `timeline.barOrigin` ajusta la numeración visible y se conserva al aplicar el resultado. El ejemplo de tres partes a 480 PPQ usa un compás de 6/8 desde el tick 1920 hasta el 3360 tras una introducción en 4/4.

La oferta `offline-harmony-3-4` declara un compás fijo de 3/4 en Source Tick 0 y coloca un acorde por compás. Ambos ejemplos aceptan `--waltz` y vuelven a abrir el proyecto generado.

La oferta `offline-rhythm-6-8` cubre un compás compuesto. El patrón predeterminado sitúa bombo y caja en las corcheas 0 y 3 y el charles en los pasos 0 a 5. Los Providers personalizados reciben el compás explícito de 6/8 y la misma rejilla de seis pasos.

La oferta `offline-harmony-6-8` cubre cuatro acordes de un compás en 6/8 fijo. Los Providers reciben para cada compás los Source Ticks de tres negras. El compás guardado sigue siendo 6/8.

La oferta `offline-harmony-ending` admite un final en la tónica, en el quinto grado o con cadencia plagal en cuatro compases. Ambos SDK pasan el final solicitado a un Provider personalizado y verifican los grados requeridos al generar y al materializar.

La oferta `offline-harmony-seed` selecciona una receta reproducible a partir de una semilla de 32 bits sin signo. La semilla está disponible en el contexto del Provider y se comprueba al materializar. Las recetas incorporadas devuelven la versión de motor `2` para solicitudes con semilla.

La oferta `offline-harmony-minor` genera armonía de menor natural para una tónica con grafía explícita. El SDK deriva los intervalos de acordes diatónicos y coteja el modo solicitado con la Key escrita y la Harmony Scale que intersecta la región. El acorde de quinto grado es menor.

La oferta `offline-harmony-harmonic-minor` usa el séptimo grado elevado y un acorde mayor en el quinto. Comparte la materialización de cuatro compases en Core y el contrato Provider. La Key escrita sigue siendo menor y las declaraciones Harmony Scale que intersectan la región deben coincidir con la colección de alturas solicitada.

La oferta `offline-melody` cubre un Clip melódico existente y vacío en un compás fijo de 4/4 con una tríada estructurada. Los SDK TypeScript y Python usan selecciones de altura incorporadas o aportadas por el solicitante. Verifican el Core exacto y conservan byte por byte los datos fuera de la matriz Note elegida. [API y ejemplos ejecutables de melodía](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

La oferta `offline-melody-3-4` aplica las mismas comprobaciones de Clip y Chord a un compás fijo de 3/4 y devuelve tres negras. El recuento opcional de tiempos para el Provider es 3.

La oferta `offline-melody-6-8` devuelve dos negras con puntillo, con una tríada estructurada que cubre el compás y un PPQ par. Un Provider personalizado recibe el compás y la duración exacta del pulso. La prueba a 960 PPQ conserva el 6/8 escrito y genera bytes idénticos en ambos SDK, incluida la partitura reabierta de un OSTFP que solo la contiene. [API de melodía](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

Ambos SDK pueden materializar el mismo candidato en un OSTFP 2.0 existente con un documento Production de solo enrutamiento. En Windows se verificaron las dos comprobaciones de artefactos, bytes de archivo idénticos entre SDK, conservación del enrutamiento acotado y los adjuntos y rechazo si Audio Model requiere revisión. [Ejemplo de proyecto existente](../../../../examples/sdk/melody-routing.ostfp)

La oferta `offline-bass` genera y materializa tres Note en un Clip melódico existente y vacío de un Core 6.0 independiente. Ambos SDK verifican la fundamental y la quinta escritas y comparten la prueba de salida a 480 PPQ. Un Provider aportado por el solicitante puede elegir esas alturas para las mismas tres posiciones. [API y ejemplos ejecutables de bajo](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

La oferta `offline-bass-3-4` genera dos Note en 3/4 fijo. El Provider incorporado usa dos tiempos en la fundamental y uno en la quinta. Un Provider personalizado puede elegir dos alturas para esas posiciones.

La oferta `offline-bass-6-8` coloca la fundamental y la quinta escrita en dos posiciones de negra con puntillo. Ambos SDK aceptan un Provider inyectado para esas posiciones. El PPQ debe ser par.

La oferta `offline-rhythm` genera y materializa golpes para tres ID de Sound Slot declarados en una Drum Track existente y un Clip vacío. Ambos SDK verifican pertenencia al kit, unicidad y vigencia del candidato. El ejemplo compartido tiene 12 eventos, incluidos golpes simultáneos en distintas posiciones del kit. [API y ejemplos ejecutables de ritmo](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

La oferta `offline-rhythm-3-4` usa seis pasos de corchea y hasta 18 golpes distintos. El Provider incorporado distribuye nueve golpes en las tres posiciones del kit.

Los ejemplos Harmony de JavaScript y Python llaman al mismo proceso de trabajo independiente por un intercambio JSON local acotado. Ambos conservan el Core original en el anfitrión y verifican los grados devueltos mediante la ruta Provider existente. Windows verificó hashes de Core idénticos y las mismas cuatro condiciones de fallo. [Ejemplo de Provider local de armonía](../../../MUSIC_GENERATION_ENGINE.es.md#local-harmony-provider)

El ejemplo local puede enviar el compás fijo en la versión 2 del protocolo; ambos anfitriones mantienen la versión 1 por defecto. Un proceso de trabajo independiente distinguió 3/4 de 6/8 con la misma duración de compás. El proceso incluido produjo una partitura con la misma identidad en ambas versiones. [Intercambio con información de compás](../../../MUSIC_GENERATION_ENGINE.es.md#local-harmony-provider)

El ejemplo de preescucha convierte los acordes Core aprobados en eventos de nota por fotograma absoluto mediante un script de aplicación y usa el renderizador polifónico independiente. Windows confirmó los fotogramas exactos de inicio, los límites de liberación y la identidad WAV entre particiones de bloques, tanto a tempo fijo como con un cambio dentro del compás. [Ejemplo de preescucha de armonía](../../../MUSIC_GENERATION_ENGINE.es.md#audition-generated-harmony)

La oferta `offline-phrase` genera tres candidatos de Melody, Bass y Rhythm en distintas Tracks de un compás escrito y los materializa juntos. Ambos SDK verifican cada candidato contra el mismo Core original y devuelven un resultado conjunto. Si falla una comprobación o se excede el límite de bytes, el original queda intacto. [API y ejemplos ejecutables de frase](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

La oferta `offline-phrase-3-4` combina las recetas de 3/4 fijo en un compás. El ejemplo independiente vuelve a leer 14 notas entre las tres partes.

La oferta `offline-phrase-6-8` combina dos notas de melodía, dos de bajo y ocho golpes de batería con un PPQ divisible por cuatro. Ambos SDK generaron los mismos bytes de Core independiente y reabrieron la misma partitura desde un OSTFP que solo la contiene.

La secuencia de dos compases y la preescucha de Portable DSP independiente también cubren 6/8 fijo. Ambos SDK generan los mismos bytes de Core para cuatro notas de melodía, cuatro de bajo y 16 golpes de batería. Los eventos con altura y los disparos de batería produjeron WAV estéreo idénticos con dos tamaños de bloque. [Preescucha en 6/8](../../../MUSIC_GENERATION_ENGINE.es.md)

El compositor de cuatro compases también acepta una plantilla Core en 6/8 fijo. Ambos SDK generan y organizan los mismos cuatro acordes a partir de la semilla. La preescucha independiente renderiza 288000 fotogramas estéreo a 48 kHz y los bytes WAV coinciden con dos tamaños de bloque. [Ejemplo de cuatro compases en 6/8](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-bars-in-68)

Con una introducción en 4/4 y una sección posterior en 3/4, el ejemplo escribe cuatro compases completos de 6/8 entre los Source Ticks 1920 y 7680. En Windows, ambos OSTFP reabrieron los mismos bytes de Core y conservaron las rutas de Production y el adjunto. También se cotejaron las sumas de verificación actualizadas. [Ejemplo con cambios de compás](../../../../examples/sdk/composition-mixed-meter.ostf)

El contexto del Harmony Provider en proceso incluye el compás fijo de origen en ambos SDK. Los candidatos anteriores sin compás siguen siendo compatibles. Si declaran uno distinto, se rechazan al aplicar. [API de armonía](../sdk/API_REFERENCE.md)

El ejemplo de cuatro compases pasa cada Harmony Chord a la operación Phrase de un compás. Con los dos SDK instalados se prueba composición predeterminada y con semilla, igualdad de bytes y fallo en el último compás. También admite un Source Tick no nulo en un límite preparado. Ambos SDK produjeron los mismos cuatro acordes y partes después de la introducción, conservaron su acorde y nota, y rechazaron solapamientos o inicios a mitad de compás. Un Clip preparado apto puede tener un ID propio y empezar antes del compás. Ambos SDK conservaron su tiempo local y no emitieron partitura ante un destino ambiguo. El compositor acepta ID de Track y ranuras de batería elegidos por el solicitante y conserva el kit asignado. Los dos SDK pasaron la prueba de enrutamiento personalizado y rechazaron ranuras ajenas al kit o ID de Track repetidos. La CLI autónoma de preescucha y el ejemplo MCP comparten el mapeo. Windows verificó el programa de notas y los bytes exactos del WAV en ambas rutas tras renombrar todas las Track y ranuras de batería. [Composición sin conexión](../../../MUSIC_GENERATION_ENGINE.es.md#compose-four-bars-offline) · [Componer después de una introducción](../../../MUSIC_GENERATION_ENGINE.es.md#compose-after-an-intro)

El compositor aplica las mismas condiciones de clip activo, vacío y con el compás completo al preferido y a las alternativas. Solo usa una alternativa si es única, y el SDK rechaza un compás ocupado en la pista seleccionada.

El compositor de cuatro compases acepta identificadores de clip por compás para melodía, bajo y batería mediante `--clip-map`. Los compases sin selección usan las reglas normales. Los ejemplos validan que los destinos explícitos pertenezcan a la pista y al compás autorizados.

El compositor de cuatro compases detecta los identificadores de clip duplicados dentro de un mismo instrumento antes de generar y señala los dos compases afectados.

La selección automática reserva los clips asignados explícitamente a compases posteriores de una misma parte.

La prueba de regresión de escucha de Portable DSP vuelve a abrir un OSTFP cuyo clip de melodía abarca dos compases y se reserva para el segundo. Su programa de eventos y WAV PCM24 del segundo compás coinciden con la disposición habitual de clips. La prueba también comprueba el enrutamiento guardado, el resumen criptográfico de la partitura y el adjunto.

Antes de confirmar el resultado, el cliente de escucha comprueba que el recibo del WAV coincida con el nombre de archivo, número de fotogramas, frecuencia de muestreo, número de canales y profundidad PCM solicitados. Si se omite la profundidad de bits, se interpreta como PCM16, igual que en el recibo anterior.

El cliente de escucha también abre el WAV guardado, comprueba la cabecera frente a la misma solicitud y lee el último fotograma PCM para detectar truncamientos. La comprobación forma parte del renderizado habitual y funciona sin el inspector WAV opcional.

Las escuchas directas y mediante MCP aceptan un intervalo semiabierto de ticks de origen en Core y OSTFP. Esta selección usa el mapa de tempo para situar las notas y admite cambios de compás.

La escucha por número de compás sigue el mapa métrico cuando los cambios coinciden con los límites de compás. Los cambios dentro de un compás requieren seleccionar un intervalo de ticks de origen.

El reloj opcional de la partitura informa de los cambios de compás dentro del fragmento con sus posiciones exactas en fotogramas. Los SVG de medición indican la nueva métrica y agrupan los cambios de tempo y compás que coinciden.

Ambos ejemplos aceptan `--list-clips` para listar los identificadores de clip aptos en las pistas elegidas y los rangos de ticks de origen de cada compás. La lista se obtiene de la entrada antes de aplicar la generación.

El ejemplo de composición sin conexión de cuatro compases también aplica Harmony y Phrase a un OSTFP existente. Ambas versiones usan las operaciones acotadas del SDK, vuelven a abrir cada etapa y emiten el archivo final al completar los cuatro compases.

Ambos ejemplos de composición pueden guardar el Core u OSTFP final mediante `--output` en una ruta nueva. El OSTFP generado se puede usar directamente en la escucha de fragmentos.

La prueba de composición en 6/8 vuelve a abrir el OSTFP de enrutamiento, comprueba el recurso adjunto y el documento Production, y coteja los eventos de escucha del compás 2 y el WAV PCM24 con el Score independiente.

En la composición con cambios de compás, los compases 2–5 del Core independiente y los Source Ticks 1920–7680 del OSTFP producen los mismos 96 eventos. En Windows coincidieron los bytes del WAV estéreo PCM24 de 308 571 tramas en el renderizado directo con bloques de 4096 y en MCP con bloques de 257. Los datos del gráfico sitúan el 6/8 en la trama 0 y excluyen el compás que empieza en el límite final.

El inspector WAV nativo y el generador de SVG verificaron el mismo fragmento con cambios de compás en 13 ventanas. El gráfico tiene dos paneles de canal y marca el 6/8 en la trama 0 y el límite del fragmento en la trama 308 571.

El cliente mide la misma mezcla temporal antes y después de un plan de paso bajo programado por Source Tick. El ejemplo con cambio de compás marca la entrada en 6/8 y el primer corte en la trama 102857. [Comparar un filtro programado en el tiempo de la partitura](../../../MUSIC_GENERATION_ENGINE.es.md#compare-a-filter-scheduled-in-score-time)

Una prueba de audición con un cambio de 120 a 90 BPM compara las 90 ventanas con los mismos cortes definidos por trama de audio. Un retraso deliberado de una trama cambia el RMS medido cerca del cambio de tempo.

El mismo plan en ticks de la partitura permite guardar un WAV PCM16 o PCM24 filtrado en una ruta nueva. El PCM16 guardado coincide byte por byte con el plan definido por tramas. Un fragmento PCM24 guardado coincide con la medición del audio filtrado. [Guardar la audición filtrada](../../../MUSIC_GENERATION_ENGINE.es.md#save-the-filtered-audition-as-a-wav)

Durante la consulta de capacidades, el cliente comprueba si la biblioteca instalada admite planes de cortes. En Windows, la biblioteca anterior rechazó la exportación filtrada y su descripción, pero guardó 102857 tramas PCM16 en una audición normal.

Una prueba de regresión de exportación por Source Tick crea un WAV competidor después del filtrado y antes de publicar la salida. El cliente informa del fallo, conserva el WAV competidor byte por byte y elimina los archivos temporales.

Una posición exacta de media muestra en el reloj de audición se redondea a la trama par más cercana. La prueba compara el resultado con tramas pares explícitas y comprueba los diagnósticos cuando dos cambios caen en la misma trama o cuando uno se redondea al extremo final excluido del WAV.

Para un fragmento cuyo inicio exacto es 5/8 de trama, la prueba coincide byte por byte con las tramas locales 0, 2 y 8. Redondear las posiciones absolutas antes de restar el inicio produce un PCM distinto.

El ejemplo resuelve una pista por pasos de Production, convierte los valores normalizados mediante el grafo vinculado y produce eventos en tramas relativas al fragmento. En Windows, las 482 tramas estéreo coincidieron con tres tamaños de bloque en el suavizador de ganancia independiente en C. [Plan de ganancia guardado](../../../MUSIC_GENERATION_ENGINE.es.md#prepare-portable-gain-events)

El mismo planificador convierte una pista de ganancia lineal en rampas por trama de audio, separadas en los cambios de tempo. En Windows, el ejemplo de 514 tramas coincidió con un cálculo independiente basado en Source Tick con un error máximo Float32 por muestra inferior a 1e-7.

Al comenzar dentro de la rampa en el Source Tick 3, se conserva la ganancia y la posición de muestreo en el origen fraccionario. En Windows se compararon 268 tramas con un cálculo independiente y se detectó la diferencia al redondear primero el origen.

La herramienta WAV independiente aplica pasos y rampas por trama con la biblioteca Portable DSP en C instalada. Windows verificó PCM16 y PCM24 con varios tamaños de bloque y renderizó a PCM24 el plan de 268 tramas de la partitura guardada. [Aplicar un plan de ganancia por tramas](../sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav)

El ejemplo de filtro pasaaltos para WAV permite seleccionar un intervalo de fotogramas de origen desde Python, la CLI y MCP local. El filtro procesa las muestras anteriores para conservar su estado. En Windows, el PCM seleccionado coincidió con el mismo fotograma de un renderizado completo. [Filtros WAV](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

El filtro pasabajos de frecuencia de corte fija acepta el mismo intervalo. Las pruebas en Windows comparan ambos filtros con varios tamaños de bloque, PCM24 empaquetado y 24 bits válidos en un contenedor WAV de 32 bits. La salida es PCM24 empaquetado y coincide con los fotogramas seleccionados del renderizado completo. [Filtros WAV](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

Las vistas previas de los filtros pasabajos y pasaaltos fijos miden el pico y RMS antes y después del procesamiento, con ventanas de fotogramas y recuentos de recorte opcionales. Python, la CLI y MCP local pueden solicitar la vista previa sin indicar un destino. [Medir un filtro fijo antes de exportar](../sdk/portable-dsp/README.md#measure-a-fixed-filter-before-export)

La exportación puede exigir la identidad del WAV de origen, el filtro, la frecuencia de corte y el intervalo de una vista previa de filtro fijo. La CLI, Python y MCP local aplican las mismas comprobaciones. El escritor comprueba de nuevo el archivo de origen antes de publicar la salida.

Un comando independiente comprueba los niveles guardados de la vista previa del filtro fijo con el PCM de entrada y salida. Una repetición opcional renderiza con una biblioteca C instalada y compara todos los bytes del WAV, incluso ante cambios que conservan el pico y RMS.

El flujo de distribución guarda el WAV de origen, ambas vistas previas de filtro fijo y los dos fragmentos renderizados en Linux, Windows y macOS. La repetición comprueba y compara las capturas con una biblioteca compilada por separado. Las dos bibliotecas instaladas coincidieron en la prueba local de Windows. Los resultados del entorno alojado están pendientes.

La exportación WAV con filtros pasabajos y pasaaltos de Portable DSP puede rechazar el recorte desde la CLI, Python y MCP local. La comprobación se aplica a los fotogramas que se escriben. El filtro sigue procesando las muestras anteriores para conservar su estado.

Las mismas exportaciones pueden informar cuántas muestras se limitaron al rango PCM en cada canal. El recuento se calcula después del redondeo y solo abarca los fotogramas escritos. Puede solicitarse independientemente del rechazo de recorte.

Los filtros de rechazo de banda, pasabanda y ecualizador de campana admiten intervalos de la fuente y ambas opciones de recorte en la CLI, Python y MCP local. El filtro conserva su estado procesando los fotogramas anteriores.

Las vistas previas de solo lectura de los tres filtros miden el pico y RMS cuantizados en el intervalo seleccionado o en sus ventanas. Los recuentos opcionales indican cuántas muestras se limitarían al exportar.

Las tres vistas previas pueden devolver identificadores de entrada para una exportación verificada. Antes de procesar, la exportación comprueba el WAV, el filtro, la frecuencia central, Q, la ganancia cuando corresponda y el intervalo de origen. Vuelve a comprobar el WAV antes de publicar la salida.

La vista previa del plan de ganancia mide el pico y el RMS antes y después del procesamiento y marca las tramas exactas de los pasos y de las rampas completadas. En Windows se verificó el SVG medido con distintos tamaños de bloque. [Audio y mediciones del plan de ganancia](../sdk/portable-dsp/README.md#listen-to-and-measure-a-gain-plan)

El ejemplo de escucha aplica la curva de ganancia de Portable DSP guardada a una sola pista seleccionada. Comprueba a qué canal de Production Session pertenece el dispositivo y permite renderizar el audio seco. [Escuchar una pista con su curva de ganancia guardada](../../../MUSIC_GENERATION_ENGINE.es.md#audition-a-track-with-its-saved-gain-lane)

Se pueden comparar los picos y el RMS de la misma escucha antes y después de aplicar la curva de ganancia guardada. Las dos mediciones usan una misma copia de la fuente. El SVG indica el tiempo del Score arriba y los eventos de ganancia abajo. [Comparar los niveles antes y después de la ganancia guardada](../../../MUSIC_GENERATION_ENGINE.es.md#compare-a-tracks-saved-gain-levels)

El ejemplo también procesa una Audio Region nativa vinculada desde su recorte guardado. Comprueba la pista de audio propietaria y la frecuencia y el número de canales del grafo, y devuelve el recorte WAV con sus límites en la línea de tiempo del Score. [Aplicar la ganancia guardada a un clip grabado](../../../MUSIC_GENERATION_ENGINE.es.md#apply-saved-gain-to-an-audio-region)

La colocación fraccionaria de un clip nativo comienza en el primer fotograma entero dentro del clip, interpola dentro del recorte guardado y evalúa la ganancia en la misma cuadrícula. El recibo incluye los límites exactos y la fase de interpolación.

La prueba verifica que una curva de ganancia lineal presenta pendientes distintas por muestra cuando cambia el tempo dentro de un clip nativo con colocación fraccionaria. Un cálculo racional independiente coincidió con los 375 fotogramas PCM16 estéreo con un error máximo de media unidad PCM.

Se puede exportar un intervalo de Source Ticks dentro de una Audio Region. Se conserva la fase de interpolación del clip completo y se devuelve la posición real de lectura en la fuente. [Exportar una parte del clip](../../../MUSIC_GENERATION_ENGINE.es.md#export-part-of-a-native-audio-region)

En el ejemplo de Audio Region, la ganancia guardada del clip se aplica antes de la curva del dispositivo. Las muestras intermedias se conservan en coma flotante durante ambas etapas. [Aplicar la ganancia del clip antes del dispositivo](../../../MUSIC_GENERATION_ENGINE.es.md#apply-the-recorded-clip-level-before-the-device)

Los fundidos guardados usan una curva lineal de amplitud en los Source Ticks del clip original. Una exportación parcial conserva sus niveles incluso si el fundido atraviesa un cambio de tempo. [Conservar los fundidos al exportar una selección](../../../MUSIC_GENERATION_ENGINE.es.md#keep-clip-fades-when-exporting-a-selection)

La exportación de un clip nativo se detiene en el primer extremo entre la línea de tiempo y el recorte guardado de la fuente. El resultado indica ambos límites y el final real de la exportación. [Detenerse en el primero de los dos extremos](../../../MUSIC_GENERATION_ENGINE.es.md#stop-at-the-earlier-native-clip-endpoint)

La escucha de una pista de audio suma en coma flotante los clips nativos ordinarios con sus respectivas fases de interpolación, niveles y fundidos. Una etapa de ganancia guardada procesa la suma, incluidos los huecos en silencio, antes de exportar a PCM24. [Mezclar clips nativos antes del dispositivo de pista](../../../MUSIC_GENERATION_ENGINE.es.md#mix-native-clips-before-the-track-device)

La escucha posfader opcional aplica la ganancia, la panoramización y el silencio del canal tras la ganancia del dispositivo y antes de convertir a PCM24. En estéreo usa balance lineal y en mono requiere panoramización centrada. [Escuchar después del fader y la panoramización guardados](../../../MUSIC_GENERATION_ENGINE.es.md#listen-after-the-saved-fader-and-pan)

La automatización guardada usa el reloj original del Score para la ganancia en dB, la panoramización y el silencio por pasos. La escucha prefader conserva la salida del dispositivo en el mismo intervalo. [Aplicar la automatización guardada de la pista](../../../MUSIC_GENERATION_ENGINE.es.md#follow-saved-track-automation)

Se puede escuchar un envío guardado en la entrada de su bus de destino aplicando la toma prefader o posfader, la automatización guardada de ganancia y activación, y el silencio del canal de origen. El envío seleccionado sigue una ruta separada de la salida directa de la pista. [Escuchar un envío guardado en la entrada del bus](../../../MUSIC_GENERATION_ENGINE.es.md#preview-a-saved-send-at-the-bus-input)

Se pueden escuchar juntos varios envíos de una misma pista de audio al mismo bus. La escucha suma las contribuciones habilitadas antes de convertir a PCM24. [Combinar los envíos de la pista en una entrada de bus](../../../MUSIC_GENERATION_ENGINE.es.md#combine-sends-at-one-bus-input)

La escucha en la entrada del bus también combina pistas de audio seleccionadas explícitamente. Cada fuente aplica su propio dispositivo de ganancia y sus controles de envío en el reloj de fotogramas común del Score. Las señales alineadas se suman antes de una única conversión a PCM24. [Mezclar envíos de varias pistas de audio](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

El mismo ejemplo puede exportar los envíos seleccionados después del nivel, balance estéreo y silencio del bus mediante `--post-fader`. Aplica la automatización guardada del bus a la suma en el reloj común de Source Ticks. La escucha termina antes del canal de destino. [Mezclar envíos de varias pistas de audio](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

Uso `--bus-gain-lane` para procesar la suma con un dispositivo de ganancia Portable DSP guardado antes del fader. La pista de automatización debe estar vinculada al único dispositivo del bus, con la misma cuadrícula de fotogramas y número de canales que los envíos seleccionados. [Ejemplo con dispositivo de bus](../../../../examples/sdk/portable-gain-bus-device.ostfp)

Uso `--bus-direct-source` para incluir la salida posfader guardada de una pista de audio hacia el bus seleccionado. Si la pista se selecciona por salida y por envíos, ambas rutas comparten un procesador de ganancia. [Ejemplo de ruta directa](../../../../examples/sdk/portable-gain-bus-direct.ostfp)

Uso `--master-output` para seguir la ruta directa del bus seleccionado a un máster sin dispositivos y con el mismo número de canales. La escucha aplica los controles de ambos canales y exporta la contribución del bus en la salida máster. [Ejemplo de salida máster](../../../../examples/sdk/portable-gain-bus-master.ostfp)

La escucha puede combinar varios buses seleccionados que desembocan directamente en el mismo máster. Cada bus conserva su dispositivo y fader. Sus salidas se alinean y suman antes de aplicar los controles de máster y convertir a PCM. [Ejemplo con dos buses](../../../../examples/sdk/portable-gain-master-two-buses.ostfp)

La escucha agrupada del máster puede seguir las salidas guardadas entre buses. El bus padre suma la salida del hijo con las entradas locales seleccionadas y procesa la suma con su dispositivo y mezclador. Solo contribuyen las rutas de pista seleccionadas explícitamente. [Ejemplo con buses anidados](../../../../examples/sdk/portable-gain-nested-buses.ostfp)

Uso `--master-gain-lane` para aplicar un dispositivo de ganancia Portable DSP guardado después de sumar las salidas de bus y antes de los controles máster. La automatización pertenece al máster y comparte la cuadrícula y el número de canales de la mezcla. [Ejemplo con dispositivo máster](../../../../examples/sdk/portable-gain-master-device.ostfp)

Uso `--master-track-source` para incluir la salida directa posfader guardada de una pista hacia el máster. Se puede escuchar sola o junto a rutas de bus de la misma pista o de otras. [Ejemplo de rutas al máster](../../../../examples/sdk/portable-gain-master-device.ostfp)

Selecciona una pista de audio mono o estéreo sin dispositivos con `-` en lugar de una pista de ganancia y usa `--native-sample-rate` para indicar la frecuencia del WAV de origen. La escucha conserva los controles guardados de clips y mezclador y combina pistas nativas y procesadas en una cuadrícula común. [Ejemplo de pista sin dispositivos](../../../../examples/sdk/portable-gain-master-native-track.ostfp)

Las rutas sin dispositivos se pueden escuchar desde una Production Session y archivos de audio sin un documento Portable DSP ni biblioteca compartida. Si se selecciona un dispositivo de ganancia, la biblioteca es obligatoria antes de abrir cualquier salida. [Ejemplo con solo Production Session](../../../../examples/sdk/portable-gain-production-only.ostfp)

Uso `--list-mixer-routes` para consultar las salidas, envíos, frecuencias nativas y rutas candidatas al máster sin exportar audio. Cada ruta indica cómo seleccionar la fuente y las automatizaciones guardadas del mezclador. El intervalo y el audio se comprueban durante la exportación. [Guía de escucha del mezclador](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

Uso `--check-mix` en lugar del destino WAV para preparar el intervalo con las mismas comprobaciones de clips, recortes PCM y mezclador que al exportar e inicializar los dispositivos de ganancia seleccionados. El informe indica los fotogramas previstos y el formato antes de procesar el audio. [Guía de escucha del mezclador](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

La comprobación previa informa por clip de los intervalos de la línea de tiempo y del WAV de origen, incluida la posición inicial fraccionaria exacta. Marca los clips excluidos por silencio y los huecos antes del mezclador. [Guía de escucha del mezclador](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

Para las etapas seleccionadas, la comprobación informa cuándo actúa el silencio de canal y cuándo un envío está desactivado. Ambos informes usan la automatización escalonada del render y la misma cuadrícula que los clips. [Guía de escucha del mezclador](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

La comprobación cruza los clips y controles de ruta para mostrar posibles intervalos de contribución en la pista, bus o máster seleccionado. Cada fila conserva la ruta y el ID del envío si corresponde. El nivel depende del PCM y de la ganancia. [Guía de escucha del mezclador](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

Uso `--measure-output` al exportar el WAV de pista, bus o máster para contar fotogramas nulos en todos los canales y obtener el pico absoluto PCM por canal y la extensión de fotogramas no nulos. Se miden las muestras cuantizadas que se escriben en el WAV. [Guía de escucha del mezclador](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

La medición también compara las muestras PCM no nulas por fotograma con la unión de los intervalos en los que puede llegar señal al mismo punto. Cuenta los fotogramas no nulos dentro y fuera de esos intervalos y los fotogramas nulos dentro. [Guía de escucha del mezclador](../../../MUSIC_GENERATION_ENGINE.es.md#mix-sends-from-multiple-audio-tracks)

La exportación medida registra el SHA-256 y el tamaño en bytes del WAV terminado, incluidos la cabecera y el relleno, para poder cotejar una copia con su informe.

La herramienta independiente coteja la identidad, los metadatos y la medición PCM con el informe del mezclador usando únicamente el WAV y el JSON.

La descripción de la CLI de solo lectura enumera los dos archivos de entrada, el orden de los argumentos y el esquema del resultado antes de abrir los archivos.

El adaptador MCP local opcional reutiliza el esquema de éxito y lee el informe y el WAV seleccionados al inicio. Acepta un objeto de argumentos vacío.

Al registrar varios pares al inicio, la consulta MCP enumera los identificadores aprobados y la llamada selecciona uno por su identificador.

El verificador MCP devuelve un motivo legible por máquinas e identifica informes inválidos, discrepancias del archivo o sus metadatos y discrepancias de PCM o de los intervalos.

La preescucha de Phrase admite Source Bar numerado desde uno al comienzo del Core. La aplicación vuelve a anclar el reloj racional de tempo en ese compás antes de redondear a fotogramas y rechaza notas que cruzan el intervalo. Windows verificó un compás de 6/8 con cambio de tempo, con el mismo WAV estéreo de 90000 fotogramas a 257 y 4096 por bloque. [Instrucciones de preescucha](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars)

La aplicación puede enviar los mismos eventos del compás seleccionado al conjunto local de voces sinusoidales Portable DSP por MCP. Windows verificó igualdad exacta de WAV entre MCP y el renderizador directo, conservación de la Score y el WAV existentes y ausencia de salida para una selección vacía. [Ejemplo de preescucha por MCP](../../../../examples/sdk/render-phrase-excerpt-mcp.py)

La preescucha directa y el cliente MCP resuelven `--display-bar` a partir del `timeline.barOrigin` guardado. Windows verificó la numeración mostrada desde cero y orígenes no nulos. El WAV nativo por MCP seleccionado por número visible coincidió con el resultado del renderizador directo seleccionado por Source Bar. [Pruebas de preescucha de frase](../../../../examples/sdk/test_preview_generated_phrase.py)

Ambas rutas aceptan `--note-velocity` para usar la velocidad guardada y multiplican cada ganancia por `velocity / 127`. Windows comprobó velocidades 1, 64 y 127 y valores omitidos. MCP local y la ABI C directa produjeron el mismo WAV modificado de 90000 fotogramas y conservaron la identidad del WAV por defecto. [Preescucha con velocidad](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars)

Ambas rutas admiten repetir `--part` para elegir melodía, bajo o disparos de batería. Windows cotejó los 90000 fotogramas del extracto de solo bajo con velocidad activada entre la ABI C directa y MCP local. Se conservaron los hashes de la mezcla completa. [Preescucha por parte](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars)

El cliente MCP de extractos acepta `--sample-bits 24` si el conjunto de voces anuncia PCM24. Windows cotejó con la ABI C directa los 90000 fotogramas WAV de un extracto de solo bajo con ganancia escalada por velocidad. Conservó las muestras menores que un paso PCM16 y la posición del extracto. PCM16 sigue siendo el valor por defecto. [Preescucha PCM24](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars)

La escucha de frases por MCP puede describir el fragmento y el WAV de salida sin renderizar. El cliente también admite adaptadores antiguos que solo publican el esquema sampleBits.

El ejemplo de escucha de frases por MCP puede medir una escucha temporal con el inspector WAV y devolver duración, pico y RMS sin guardar el archivo.

Las mediciones temporales de frases pueden informar el pico, su fotograma y RMS por ventana con el límite del inspector nativo.

La medición de frases puede guardar un SVG con barras de pico y líneas RMS mediante la vista WAV independiente.

La medición de frases por ventanas compara dos archivos Core u OSTFP con la misma frecuencia, canales y fotogramas. Informa las diferencias de pico y RMS y puede dibujar ambas escuchas con las mismas escalas.

El ejemplo MCP de fragmentos puede comparar pico y RMS de dos escuchas temporales mediante el adaptador local de resumen WAV. Devuelve ambos informes de renderizado y el resumen versionado.

La comparación de fragmentos MCP usa una sesión con un grupo de voces negociado para ambas escuchas y envía programas y nombres WAV independientes.

La escucha de frases expone los fotogramas relativos exactos en los límites de Source Tick. Cada partitura comparada tiene su propio reloj y el programa DSP se conserva.

Los SVG de frases pueden marcar los límites de Source Tick de ambas partituras sobre la misma escala de fotogramas WAV.

Los informes por ventanas de frases pueden incluir el Source Tick fraccionario exacto de cada pico medido con el mapa de tempo de cada partitura.

El ejemplo abre un OSTFP 2.0 dentro de límites definidos para preescuchar la partitura Core declarada por el Manifest. Windows verificó una ruta de partitura no predeterminada, rechazó bytes de partitura alterados y obtuvo por MCP un WAV PCM24 idéntico al del Core independiente. [Preescucha de la partitura en OSTFP](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars)

Ambos ejemplos de Phrase sin conexión pueden guardar el OSTFP verificado con sus rutas si se indica una ruta de salida nueva. En Windows, los archivos de JavaScript y Python coincidieron byte por byte, conservaron las rutas de producción y un adjunto, y la escucha en PCM24 del proyecto generado coincidió con la del Score extraído. [Ejemplo de Phrase con enrutamiento](../../../MUSIC_GENERATION_ENGINE.es.md) · [Importaciones de Generation y ejemplo de Phrase](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

Con notas cortas, la preescucha ajusta el ataque y la liberación comunes a los fotogramas proyectados de la nota más corta. Windows verificó la nota de bajo de 200 fotogramas, el silencio después de ella y PCM16 idéntico entre renderizado directo y MCP. Se rechazan las notas de menos de tres fotogramas. Los extractos compatibles con la envolvente habitual conservaron la identidad WAV original. [Envolvente en la preescucha](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars)

Ambos SDK materializan las tres partes en un OSTFP existente de formato publicado, con un documento Production opcional de solo enrutamiento. Las identidades fijadas del archivo y el Core incorporado se comprueban por separado. El SDK actualiza los vínculos afectados de Score y Production y conserva ajustes de mezcla y adjuntos. [Datos de prueba de frase con enrutamiento](../../../../examples/sdk/phrase-routing.ostfp)

El ejemplo de dos compases encadena la API de un compás usando Clips de destino distintos. Cada candidato nuevo se vincula al Core verificado inmediatamente anterior. La aplicación emite un resultado completo cuando los dos compases pasan la verificación. [Ejemplo Core de dos compases](../../../MUSIC_GENERATION_ENGINE.es.md#sequence-two-phrase-bars)

La biblioteca C++ Portable DSP, instalable de forma independiente, también proporciona un compresor enlazado para búferes Float32. Mantiene la envolvente del detector entre bloques y publica la salida solo cuando se completa el bloque entero. [Portable DSP en C++](../sdk/portable-dsp/README.md#stereo-compression)

El compresor independiente de C++ puede reducir el audio intercalado del programa con una cadena lateral mono o estéreo. La envolvente continúa al cambiar la disposición del detector y un bloque rechazado conserva las muestras del programa y el estado. [Cadena lateral independiente](../sdk/portable-dsp/README.md#standalone-sidechain)

El compresor C++ admite también búferes por canal para el programa y el detector. En Windows se comprobó el cambio de disposición en una misma señal y se verificó que un detector inválido o solapado deja intactos el audio y la envolvente. [Cadena lateral por canal](../sdk/portable-dsp/README.md#standalone-planar-sidechain)

La ABI 1 de C opcional ofrece llamadas de cadena lateral intercaladas y planares con identificadores de capacidad. Windows verificó el ejemplo C instalado, la envolvente compartida, el encaminamiento inválido y los errores numéricos. [Cadena lateral en C](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

El compresor independiente de Python utiliza las mismas funciones opcionales e informa de la disponibilidad por disposición. En Windows se verificaron las dos disposiciones, la validación de búferes y la compresión ordinaria con una biblioteca ABI 1 anterior. [Cadena lateral desde Python](../sdk/portable-dsp/README.md#python-compressor-sidechain)

El compresor WAV independiente admite un WAV detector separado con la misma frecuencia y el mismo número de cuadros. En Windows se verificaron entradas PCM16 y PCM24 mezcladas, la igualdad exacta con distintos tamaños de bloque y el rechazo sin publicar una salida parcial. [Cadena lateral con archivos](../sdk/portable-dsp/README.md#compress-wav-with-sidechain)

Un ejemplo opcional de CLAP ofrece una entrada principal estéreo y un puerto detector mono. El host de referencia coteja los metadatos del puerto, el procesamiento in situ, los bloques divididos y las rutas rechazadas con el compresor independiente en C++. [Cadena lateral CLAP](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

La cadena lateral CLAP ofrece umbral y relación en unidades físicas. El host de referencia verifica cambios en posiciones de muestreo, envolvente compartida, recuperación del estado y rechazo de un estado truncado o un bloque inválido. [Controles de cadena lateral CLAP](../sdk/portable-dsp/README.md#clap-sidechain-controls)

El host de referencia de Windows carga los ajustes de cadena lateral guardados antes de activar una instancia nueva. Con la misma entrada principal estéreo y señal de detección mono, ambas instancias coinciden muestra a muestra con el procesamiento directo en C++, en bloques completos y divididos.

En el host de referencia de Windows, volver a cargar la misma curva mientras se procesa un bloque protege los ajustes recuperados de la automatización de ese bloque. El host comprueba las reducciones de 3 y 6 dB en los bloques consecutivos y el aviso para volver a consultar los valores.

El ejercicio de OSTF Tools publica en un catálogo tipado el umbral y la relación del compresor CLAP cargado. El host de Windows comprueba la vista previa, la aplicación y la reversión en ambas muestras estéreo con el detector en silencio o activo. Rechaza una propuesta obsoleta y una relación que no coincide con la resolución del parámetro sin cambiar los ajustes.

La prueba de guardado de cadena lateral CLAP guarda una de dos instancias del mismo complemento en un canal de mezcla. Restaura cada instancia por su ID de dispositivo en un proceso nuevo, comprueba la salida estéreo, conserva byte a byte la partitura, el WAV y el estado de la otra instancia, y recupera el OSTFP original al deshacer. La prueba proporciona la señal de detección al volver a abrir.

Al reabrir el proyecto de prueba, el host de Windows sigue la conexión de cadena lateral de Production desde el canal de origen hasta un cuadro de un WAV mono vinculado. Comprueba la identidad del puerto CLAP, rechaza las discrepancias y envía silencio a la instancia sin conexión. La salida medida cubre una toma previa al fader a 0 dB.

Seis archivos de prueba guardados comparan una muestra previa al fader de menos un medio, una muestra posterior a la mitad de ese nivel y la recuperación mediante la ganancia de la conexión. Ambos canales de la salida CLAP concuerdan con el procesamiento esperado. Un origen silenciado conserva su señal de detección cuando el seguimiento del silencio está desactivado, y una conexión inactiva envía silencio.

Una prueba de recuperación abre una región de detección de 4.500 cuadros, excluye los cuadros del WAV fuera del recorte guardado y compara ambos canales con un solo bloque y con bloques de recuperación de 127 cuadros. La salida de Windows coincide con un cálculo independiente de la envolvente y vuelve al nivel original.

La referencia de CLAP en Python también mezcla regiones PCM16 mono superpuestas y sin silenciar en reproducción nativa. Convierte los límites en ticks de origen mediante el integrador de tempo del SDK, reproduce cada recorte hasta el final del origen guardado o de la línea temporal y envía la suma al detector. La prueba usa audio a 48 kHz, ganancia unitaria de región y ningún fundido. [Prueba de regiones nativas del detector](../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

La referencia de JavaScript reabre el mismo OSTFP con varias regiones mediante el SDK de TypeScript y envía la señal del detector, mezclada de forma independiente, a un proceso CLAP separado. La prueba compara el hash y la posición temporal de cada recorte, el hash del detector mezclado y las 3000 tramas de salida estéreo. La exportación incluye el OSTFP, el audio Float32 observado y un registro de observación para varias regiones. [Reproducción de CLAP con JavaScript](../../../../examples/sdk/tools-editing/replay-clap-sidechain.mjs)

Para verificar la observación exportada sin conexión, indica al verificador el directorio con varias regiones. Resuelve la ruta guardada y el estado nativo vinculado, reconstruye las entradas a partir de sus recortes y comprueba el audio estéreo guardado con la respuesta del compresor de referencia. La prueba de distribución rechaza cambios en un desplazamiento de recorte o en el hash del detector, un proyecto reempaquetado con una región reactivada y una salida alterada incluso si se actualiza su hash estéreo.

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py REPLAY_DIR/native-detector-regions --verify-native-regions
```

La comparación entre plataformas ahora requiere una exportación con varias regiones de Linux, macOS y Windows. Comprueba cada exportación sin conexión y compara los miembros del proyecto guardado, las identidades y posiciones de los recortes, la identidad de la señal mezclada del detector y el PCM estéreo. El informe conserva los resultados de una sola región y añade las entradas verificadas de varias regiones y la diferencia máxima de salida por plataforma. [Comparación entre plataformas](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

La prueba con cambio de tempo coloca la misma región del detector entre los ticks de origen 32 y 96 y cambia de 128 a 96 BPM en el tick 64. A 48 kHz, la región empieza en la trama 750 en ambos casos y termina en la trama 2500 con el cambio, frente a la 2250 con tempo constante. El recorte nativo se sigue reproduciendo a su frecuencia de muestreo guardada. Los dos anfitriones de referencia y el verificador sin conexión comprueban las 3000 tramas. La tarea multiplataforma exige ambas exportaciones.

Cuando hay posiciones fraccionarias, el anfitrión de referencia renderiza en tramas enteras dentro de los intervalos semiabiertos exactos de la línea temporal y del origen. Empieza en el entero superior a la posición de inicio exacta e interpola linealmente en la posición fraccionaria original del origen. Si la muestra siguiente queda fuera del recorte guardado, mantiene la última disponible hasta el final del recorte. El registro incluye las fracciones exactas de los límites y el número de tramas renderizadas junto con el hash del recorte. La interpolación es una política del anfitrión de referencia.

Ambos SDK exponen las posiciones guardadas de las regiones de audio nativas, incluidos los límites exactos a la frecuencia del origen vinculado y el recorte guardado. Las referencias CLAP consultan este API en los casos de tempo constante, cambio de tempo y posiciones fraccionarias. [Posición de una región de audio nativa](../sdk/API_REFERENCE.md#read-a-saved-native-audio-region-placement)

La consulta por lotes devuelve los mismos registros en el orden solicitado. La referencia de CLAP lee todas las posiciones del detector con una sola búsqueda acotada y agrupa el cálculo exacto de los extremos por frecuencia de muestreo del origen.

La prueba de posiciones fraccionarias también coloca la entrada principal estéreo mediante la posición nativa de la región. A 48 kHz reproduce desde la trama 399 hasta la 1898 del recorte guardado, con silencio fuera de la región. El detector empieza más tarde. Los registros identifican los recortes y las señales mezcladas Float32 de ambas entradas. El verificador comprueba la posición de la entrada principal antes de validar la salida del compresor.

La observación nativa registra la frecuencia de muestreo y el orden de los canales de ambas entradas y la salida. Un adaptador separado reabre el OSTFP fraccionario verificado mediante una solicitud a 48 kHz con entrada principal estéreo izquierda-derecha y detector mono. La herramienta verifica el archivo guardado y que la solicitud quede intacta, además del PCM capturado y las observaciones de entrada devueltas. El adaptador rechaza el orden estéreo invertido antes de renderizar. [Herramienta de reapertura nativa](../../../../examples/sdk/tools-editing/run_clap_sidechain_host.py)

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR/native-detector-fractional HOST_RUN --native-regions --host-name "CLAP reference" --host-build BUILD_ID --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_PROBE CLAP_MODULE
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py HOST_RUN --verify-native-regions
```

La tarea multiplataforma también verifica la captura del adaptador nativo de cada sistema. Reconstruye la solicitud de reapertura esperada a partir de la exportación fraccionaria verificada, valida el hash de la solicitud guardada y las observaciones de entrada, y compara el PCM estéreo del adaptador. El informe conserva el hash de la solicitud de cada plataforma y registra la diferencia máxima por muestra. [Comparación entre plataformas](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

La prueba de distribución CLAP conserva el ejecutable nativo de prueba y el módulo en `sidechain-replay/reference-binaries`. Uso `--require-reference-binaries` para comprobar su tamaño y sus hashes frente al registro de reproducción. La comparación registra esa verificación por separado de la solicitud del adaptador de host y de los resultados PCM.

La prueba de 44,1 kHz usa WAV nativos y activa el compresor CLAP de referencia a la misma frecuencia. La región principal comienza en la trama exacta 367,5, la región posterior del detector comienza en la trama 735 y la liberación de 50 ms abarca 2205 tramas. Los dos anfitriones de referencia y el adaptador que reabre el archivo comprueban la salida estéreo. El verificador sin conexión rechaza una observación que indique 48 kHz para este archivo. La comparación entre plataformas exige la prueba de reapertura a 44,1 kHz y coteja la solicitud, los miembros del paquete y el PCM estéreo en Linux, macOS y Windows.

La prueba de ganancia de región nativa reduce a la mitad la amplitud de la señal principal estéreo y de la región mono posterior del detector antes de mezclarlas. La región anterior mantiene su nivel original. La captura registra por separado la ganancia guardada y el hash del recorte original. La verificación sin conexión reconstruye las entradas y comprueba la salida del compresor, incluida la del adaptador de reapertura.

Las pruebas de toma nativa usan las mismas regiones de audio y comparan las capturas pre-fader y post-fader. La observación registra por separado los hashes de la mezcla de regiones y la señal enrutada al detector. La verificación sin conexión reconstruye ambas señales desde el OSTFP, rechaza cambios de toma en la observación y comprueba el estéreo al reabrir.

Las pruebas nativas de silencio reabren la ruta post-fader con el canal de origen silenciado. Con followMute activado, el detector enrutado queda en silencio y el compresor deja pasar la señal principal. Con followMute desactivado, la salida coincide con el caso sin silenciar. Ambas conservan la mezcla original de regiones en la observación y verifican por separado la señal enrutada.

La prueba de una ruta nativa desactivada usa un canal de origen sin silenciar. El anfitrión restaura el efecto y comprueba la ruta guardada con el puerto activo antes de proporcionar un detector silencioso. La observación conserva la mezcla de regiones e identifica la ruta desactivada. La verificación sin conexión rechaza una observación que marque la ruta como activa.

Un detector nativo desactivado puede reabrirse con un recurso de origen guardado sin vincular. La observación identifica el recurso y registra el hash de la señal silenciosa enrutada. Se conservan el paquete original y la ruta guardada. La prueba habilita la misma ruta y comprueba que no se escribe una captura.

La prueba prepara un cambio de ganancia en una ruta nativa desactivada con un WAV sin vincular. TypeScript y Python producen los mismos miembros del paquete. La confirmación cambia la ganancia y el hash de Production, y conserva la referencia sin vincular. La reapertura tras guardar y deshacer conserva la salida estéreo. Deshacer restaura el archivo original byte a byte.

La prueba de referencia recibe el WAV original del detector para un OSTFP con un recurso Production sin vincular. Comprueba la identidad del paquete revisado, el hash del WAV, su longitud y su disposición de audio. El candidato añade el WAV y su vínculo del manifiesto y conserva los bytes de Production y Score. Windows verifica ambos estados de la ruta y rechaza proyectos obsoletos, archivos WAV distintos y orígenes ya vinculados.

TypeScript, JavaScript y Python vinculan el WAV original a un recurso de audio Production sin vincular seleccionado en OSTFP 2.0.0. Musical Expression y Portable DSP conservan sus bytes, anclajes de Production y Score y vínculos existentes. El historial preserva los bytes originales del proyecto y su evidencia. Las pruebas CLAP y de distribución cotejan los candidatos de ambos SDK. [Contrato de API](../sdk/API_REFERENCE.md#bind-the-original-production-wav)

La prueba de distribución vincula también una grabación estéreo en un OSTFP sin complementos. Verifica la posición de la región de audio seleccionada, que el otro recurso sigue sin vincular y la igualdad de los miembros en ambos SDK. Rechaza cambios de proyecto, discrepancias de audio o diseño, vínculos duplicados, conflictos de ruta y excesos de tamaño del archivo.

La revisión explícita conserva el OSTFP anterior y reemite la evidencia del paquete para el Manifest con el nuevo vínculo WAV. Las pruebas restauran el ZIP con la evidencia original y comprueban que la nueva afirmación de reproducibilidad es desconocida. Los SDK producen documentos equivalentes aunque el formato de sus números JSON difiera.

En Windows, el ejemplo leyó un WAV externo, guardó el OSTFP enlazado en un archivo nuevo y recuperó el ZIP original en otro archivo nuevo. Rechazó una salida existente y un ID de historial desconocido. Se verificaron la exportación y la recuperación de archivos. Queda validar el guardado y deshacer del DAW con la transacción del anfitrión que comprueba la revisión.

Las pruebas de los SDK instalados de TypeScript y Python también comprueban con SQLite el guardado y deshacer con control de revisión. Ambos vuelven a abrir el archivo guardado, restauran los bytes originales y conservan la revisión que se confirmó primero cuando llega tarde un guardado o un deshacer.

Ambos SDK también enlazan dos WAV al mismo OSTFP en dos ediciones revisadas. La evidencia final hace referencia a ambos enlaces. Cada archivo histórico se puede recuperar byte por byte mediante su propio ID.

Al reabrir el proyecto, una sola lectura devuelve las posiciones de ambas regiones de audio nativas. La prueba verifica el canal, el recorte y la posición temporal a la frecuencia de cada WAV. Antes del segundo enlace, una lectura conjunta informa de una fuente sin resolver.

La prueba sin dispositivo renderiza los recortes reabiertos a PCM estéreo con signo de 16 bits a 48 kHz. Su política de referencia mantiene la muestra anterior durante la conversión de frecuencia y envía el recorte mono a ambos canales. Ambas ejecuciones coinciden byte por byte, incluido el silencio entre regiones. La política es específica de esta prueba.

Una prueba preparada por el anfitrión acorta únicamente el recorte mono. Ambos SDK vuelven a abrir el paquete y el PCM de referencia confirma que la parte estéreo y el silencio anterior se conservan con exactitud. Se guardan ambos WAV y el paquete original en el historial. El anfitrión de Python verifica el guardado y deshacer de este recorte con control de revisión.

El mismo recorte utiliza ahora funciones internas de TypeScript y Python para Production sin dispositivos y un WAV PCM nativo enlazado. Las funciones modifican solo los dos campos de cuadros de la fuente, actualizan la huella de Production y vuelven a emitir la evidencia revisada para el nuevo estado. La prueba comprueba la conservación de bytes, la recuperación exacta, las solicitudes sin cambios, una identidad obsoleta, la falta de revisión y los recortes de longitud cero o fuera de rango.

Los puntos de entrada de TypeScript y Python preparan recortes de regiones de audio nativas. La prueba cubre la evidencia revisada y los paquetes simples sin entradas de historial. El anfitrión controla la vista previa, el guardado condicionado y deshacer.

Los anfitriones de referencia de SQLite preparan el recorte a partir de los bytes y la revisión del punto de control leído para la vista previa. La vista previa conserva la revisión y los recibos. Si gana otro recorte del mismo proyecto, falla la confirmación anterior y no se genera recibo. Un reintento de guardado confirmado devuelve el recibo original sin sobrescribir un cambio o deshacer posterior.

Ambos SDK actualizan las huellas de Production y las entradas del Manifest para documentos Expression y DSP con solo declaraciones de recursos. Al reabrir el paquete se comprueban el mismo recurso compartido y los bytes WAV originales. Se rechaza una pista de expresión escrita porque requiere una revisión más amplia.

La prueba combinada coloca las declaraciones adjuntas antes de Production en el Manifest. En un solo recorte, ambos SDK actualizan la referencia de Expression, conservan byte por byte el documento DSP sin referencia a Production, vuelven a emitir la evidencia con las declaraciones actualizadas y recuperan el archivo exacto anterior al recorte mediante el ID de historial.

Ambos SDK preparan un movimiento de región de audio nativa en Ticks de origen con la misma política de dependencias y evidencia. El PCM de referencia a 48 kHz confirma que el recorte mono pasa del cuadro de salida 11250 al 5625 y que el recorte estéreo permanece intacto. La prueba rechaza un inicio negativo y un final fuera del rango seguro de Ticks.

Una segunda prueba desplaza la región a través de un cambio de 128 a 96 BPM. Ambos SDK calculan las mismas fracciones exactas y los mismos índices con redondeo al par a 48 kHz, conservando el recorte nativo. Los dos anfitriones SQLite verifican la vista previa, guardado, confirmación obsoleta, deshacer y recuperación del recibo original.

La prueba de solapamiento coloca dos regiones ordinarias en el mismo intervalo de Ticks y conserva los WAV y los campos de fundido. Ambos SDK devuelven los mismos bytes del paquete. La validación de Production rechaza una suma de fundidos mayor que la duración y también se rechaza un movimiento en un proyecto con un grupo de tomas gestionado.

La prueba de solapamiento sin dispositivo renderiza ambas regiones reabiertas a 48 kHz con sus fundidos lineales en Ticks. Suma las dos contribuciones y redondea una vez a PCM de 16 bits con signo. Las referencias JavaScript y Python coinciden en los 47 cuadros estéreo, incluidas las muestras comprobadas en los límites de los fundidos. La conversión de frecuencia mantiene la muestra anterior.

Una variante cambia de 128 a 96 BPM en mitad del fundido de entrada estéreo. Ambas referencias calculan el fundido en cada muestra a partir del cuadro exacto de cada límite de Tick. Los 86 cuadros de PCM estéreo coinciden byte por byte, incluidas las muestras a ambos lados del cambio.

La visita finita selecciona los intervalos de origen [0, 1) y [2, 3), con un corte entre ambos. Las dos referencias usan los desplazamientos originales de la región y la posición fraccionaria de reproducción en el corte. Los 55 cuadros PCM coinciden byte por byte, incluida la entrada en el fundido de salida guardado.

Una segunda visita repite ambos intervalos de origen en el siguiente Tick de interpretación. Ambos SDK devuelven los mismos segmentos locales y la misma fase nativa para las dos visitas. Los anfitriones de referencia mantienen un solo reloj de salida, por lo que la repetición comienza con una fase de cuadro fraccionaria distinta. Los 110 cuadros PCM estéreo coinciden byte por byte.

Una sustitución guardada en el grupo de tomas selecciona silencio explícito para la compilación ambiente solo en la segunda visita. Ambos anfitriones de referencia usan los segmentos activos devueltos por el SDK. Los primeros 55 cuadros PCM coinciden con la repetición ordinaria y en la segunda visita solo queda la fuente estéreo. El WAV ambiente original sigue enlazado y sus bytes se conservan.

Otra prueba selecciona una compilación ambiente distinta solo en la segunda visita. Ambos SDK indican que su salida enlazada es audible allí y conservan la selección predeterminada guardada en el mismo Tick de origen fuera de la visita. Los anfitriones de referencia coinciden en los 110 cuadros PCM, incluida la primera visita original, y conservan ambos WAV ambiente.

El caso de Windows también prepara la selección de la segunda Visit a partir del OSTFP exacto revisado y conserva ese archivo en el historial del paquete. Python comprueba la vista previa, el guardado, el rechazo de guardados y deshacer obsoletos, la restauración y la repetición del recibo con SQLite. JavaScript abre el candidato y restaura su entrada de historial, y compara cada miembro restaurado con sus propias vinculaciones WAV. El caso de prueba escribe la selección en Production. Quedan pendientes un escritor general en el SDK y la validación en un DAW independiente.

Las API públicas de TypeScript y Python preparan un Comp o un silencio explícito para una Visit finita. Quitar esa selección hace que la reproducción use la selección guardada del Audio Take Group. Si la Visit carece de selección específica, se devuelve el archivo original exacto. Las demás selecciones se conservan. El OSTFP puede incluir documentos Expression y Portable DSP que solo declaren recursos, y debe carecer de dispositivos. El SDK actualiza los hashes de referencia a Production y conserva los documentos sin esa referencia y los recursos compartidos. El ejemplo crea un archivo nuevo para cada resultado.

Los anfitriones de referencia en JavaScript y Python previsualizan quitar el silencio explícito de la segunda Visit y guardan la edición con control de revisión en SQLite. Deshacer restaura la copia exacta del OSTFP que conserva el anfitrión. Si ya se guardó una edición que selecciona otro Comp, los guardados y las solicitudes de deshacer obsoletos conservan esa edición. Ambos anfitriones reabren el proyecto de cada resultado, comprueban la selección explícita de la primera Visit y cotejan los 110 cuadros PCM estéreo con la reproducción predeterminada, en silencio o alternativa. Queda pendiente la verificación en un DAW independiente.

Los escritores de Comp por Visit también aceptan la revisión explícita de la evidencia del paquete. Actualizan las referencias admitidas en los documentos adjuntos, archivan los bytes exactos de entrada y vuelven a emitir la evidencia para el Manifest actualizado. Los anfitriones de referencia comprueban dos ediciones revisadas y el guardado y deshacer con control de revisión. Cada anfitrión restaura sus dos archivos originales exactos. Entre lenguajes, los miembros conservados coinciden byte por byte y la nueva evidencia describe contenidos equivalentes. Las identidades del historial corresponden a los bytes del archivo de cada anfitrión.

Las ediciones de Comp por Visit conservan las pistas Expression escritas que usan dimensiones básicas en línea, Source Ticks y destinos de canción o pista Core. Ambos SDK comprueban los mismos destinos y valores interpolados tras asignar y quitar un Comp. Los destinos de Production requieren un contrato de edición específico.

Las ediciones de Comp por Visit también conservan efectos o utilidades independientes de ganancia y FIR con una entrada principal requerida y sin parámetros de grafo. La prueba usa un WAV inmutable de Production como núcleo fijo del FIR y cambia si la salida del Comp vinculado a ese WAV suena en la Visit repetida. Las ejecuciones explícitas del grafo producen el mismo resultado antes y después de ambas ediciones. El escritor verifica las dependencias vinculadas del núcleo y solo actualiza la referencia existente a Production. Las entradas de cadena lateral y las alternativas renderizadas quedan fuera del alcance.

Las ediciones de Comp por Visit admiten efectos Portable DSP activos en ranuras asignadas de forma única a Audio Tracks para el mismo subconjunto de grafos fijos. Un anfitrión de referencia resuelve la pista, el dispositivo, el grafo y la ruta al máster guardados. Lee un cuadro de entrada de la región de audio nativa seleccionada al inicio de la Visit y ejecuta el grafo explícitamente. El Comp predeterminado, el alternativo, el silencio y la eliminación de la selección producen las muestras esperadas en ambos SDK. Se rechaza una ranura con un ancho de canal incompatible. Quedan pendientes la mezcla completa y las rutas de complementos nativos.

La prueba con enrutamiento envía toda la señal de ambiente de ambas Visit a un FIR de dos coeficientes en una sola ejecución con reloj continuo de 48 kHz. Una convolución directa verifica la contribución de la muestra anterior en el corte y el punto de repetición. Ambos anfitriones mezclan el ambiente filtrado con la pista estéreo sin procesar antes de cuantizar en PCM16 y obtienen los mismos 110 cuadros estéreo para el Comp predeterminado, el alternativo, el silencio y la selección eliminada. La primera Visit coincide en los cuatro resultados. La prueba abarca el efecto de pista guardado con una entrada fija. Queda pendiente el enrutamiento general del mezclador.

La prueba usa un Audio Track de cuatro ranuras para aplicar ganancia, recorte duro y FIR en el orden guardado, con un segundo dispositivo de ganancia en bypass. Ambos SDK reproducen los mismos 110 cuadros PCM tras cambiar el Comp en la segunda Visit. Invertir la ganancia y el recorte cambia la salida, y desactivar el bypass del dispositivo de ganancia cero produce un tercer resultado. La primera Visit se conserva y las salidas de control confirman que los anfitriones respetan el orden y el bypass guardados.

La prueba revisada de cuatro ranuras previsualiza y guarda la eliminación de la selección específica. Al deshacer, restaura el archivo exacto con el Comp alternativo y conserva el silencio explícito si prevalece la edición concurrente. Los dos anfitriones de referencia con SQLite reabren y reproducen los 110 cuadros de cada resultado. La evidencia reemitida referencia el documento DSP actualizado. La cadena conserva el orden, el bypass y el WAV del núcleo. Esta prueba usa una entrada principal explícita.

La prueba conecta la pista de ambiente repetida a un puerto detector de compresor en otro Audio Track. Los anfitriones combinan la vinculación del puerto guardado, el estado de paso de la Visit y los tramos de las regiones de audio vinculadas para preparar la señal. Ambos obtienen los mismos 110 cuadros del detector. La toma posterior al fader reduce la señal a la mitad; seguir el silencio del canal o desactivar la conexión produce entrada cero. El silencio explícito solo afecta a la segunda Visit. Si el detector ignora el silencio del canal de origen, la salida al máster se bloquea y la señal del detector sigue disponible.

El renderizador Portable DSP en serie recibe una señal de cadena lateral explícita identificada por el ID del puerto. Ambos SDK comprueban la salida del compresor de la Visit de 110 tramas, el silencio opcional, la falta de una señal obligatoria, un puerto o longitud incorrectos, la cola con ceros, el límite de trabajo y una muestra no finita del detector. El anfitrión construye y suministra la señal.

La edición Comp por Visit admite rutas directas mono y estéreo guardadas de un Audio Track a un grafo Portable DSP con un solo compresor. La prueba estéreo desplaza el pico del detector de izquierda a derecha en la segunda Visit y verifica la ganancia compartida de ambos canales de salida. Ambos SDK quitan la selección específica, comparan los 110 cuadros reabiertos a 48 kHz, verifican Guardar y Deshacer con control de revisión y rechazan una fuente mono conectada al detector estéreo. Queda por verificar la conformidad con DAW independientes.

Los anfitriones de referencia también reproducen una fuente de detector con una inserción de ganancia fija guardada. Su ganancia de 4× llega a ambas tomas, y la posterior al fader aplica también la ganancia del canal guardada de 0,5×. El bypass restablece el nivel original del detector. La prueba verifica los 110 cuadros mono y conserva la inserción, la toma y la ruta durante la edición por Visit, el guardado y la operación Deshacer.

Una segunda prueba de la fuente aplica la ganancia y el recorte duro guardados en orden antes de la toma posterior al fader. Invertir el orden de los dispositivos o aplicar primero el fader cambia la señal del detector. Ambos SDK comprueban los 110 cuadros mono y conservan la cadena de dos ranuras al eliminar la selección de la segunda Visit, guardar y deshacer.

Un FIR en línea de dos coeficientes en la fuente del detector continúa a través del salto de reproducción y el límite de la Visit repetida. Al silenciar la segunda Visit, solo su primer cuadro conserva una contribución de la anterior. Ambos SDK comparan la señal del detector y la salida del compresor con el cálculo directo, conservan el núcleo en la edición y rechazan los coeficientes que superan el límite de verificación de dependencias.

El mismo FIR de dos coeficientes puede leer un archivo mediante su enlace explícito en el Manifest. Ambos SDK verifican los mismos 110 cuadros del detector y el compresor que en la prueba en línea, con la segunda Visit seleccionada, silenciada o sin selección específica. El guardado conserva los bytes. Se rechazan los enlaces ausentes, las cantidades de coeficientes incorrectas y los coeficientes no finitos.

Ambos SDK verifican también una ventana FIR de dos cuadros de un WAV Float32 enlazado con la misma referencia en línea. La ventana empieza después del primer cuadro WAV y la edición guardada conserva todo el recurso. Las pruebas rechazan ventanas fuera de rango, frecuencias de muestreo incompatibles y números de canales incorrectos.

La prueba WAV estéreo usa coeficientes distintos a izquierda y derecha con asignación parallel y verifica que el compresor aplica una misma ganancia a ambos canales de salida. La prueba equivalente con mono-shared cambia el detector derecho y conserva el izquierdo. Ambos SDK preservan el WAV y la ruta durante la edición por Visit, Guardar y Deshacer, y rechazan un WAV mono como núcleo estéreo parallel.

Las API de inspección de la cadena lateral devuelven el panorama guardado de origen. Los anfitriones de referencia usan balance estéreo lineal para comparar una fuente centrada con un panorama de +0,5. Ni el fader ni el panorama afectan a la señal anterior al fader. En la señal posterior, la izquierda queda a la mitad del nivel centrado y la derecha coincide con su nivel centrado. Las pruebas conservan el panorama al editar una Visit, guardar y deshacer. Esta política de balance la aplican los anfitriones de referencia.

La prueba de panorama por pasos lee el valor mantenido en los Source Ticks originales de cada Visit tras un salto. Empieza en +0,5 guardado y usa −0,5 en el Source Tick 2 tras un cambio en el Tick 1 saltado. La segunda pasada repite la transición. Ambos anfitriones de referencia verifican el cambio de la toma posterior al fader, la coincidencia de la anterior y la conservación de la pista al editar la Visit, guardar y deshacer.

Con pistas de fader y panorama por pasos en la misma fuente del detector, la señal posterior al fader duplica la amplitud del control con solo panorama al pasar el fader de media ganancia a ganancia unitaria. Ambos anfitriones verifican el cambio en cada Visit y comprueban que las señales anteriores al fader coinciden. Guardar y Deshacer conservan ambas pistas.

La prueba de ganancia y panorama lineales obtiene los Source Ticks fraccionarios de los 110 cuadros de salida a partir del tempo y los segmentos de Visit. Los anfitriones de referencia interpolan evaluaciones de ticks enteros en una rampa continua y comparan el resultado con la fórmula directa. Ambos conservan las rampas tras el salto, la repetición y el guardado de la edición Comp. La política de muestreo es propia de los anfitriones de referencia.

Otra prueba de automatización lineal mantiene el panorama guardado antes de su primer punto y mantiene el último valor del fader después del salto de origen. Ambos anfitriones verifican los 110 cuadros contra la curva por tramos y preservan ambas pistas al guardar y deshacer. En cada Visit repetida se aplica el tramo correspondiente al Source Tick original.

Un OSTFP dirige dos pistas estéreo sin efectos directamente a un bus sin efectos y envía la mezcla posterior al fader al detector. Los hosts de referencia JavaScript y Python en Windows cotejan 110 fotogramas y preparan archivos idénticos al borrar la selección de la repetición y establecer silencio explícito. Si una pista queda en silencio, la otra sigue enviando señal. Guardar con control de revisión y deshacer de forma exacta preserva la ruta y los WAV. Se rechazan los buses anidados. [Fixture](../../../../tools/check_production_wave_binding.py)

El mismo bus puede alimentar la toma anterior al fader. Los hosts JavaScript y Python en Windows cotejan 110 fotogramas con la atenuación y el balance a la derecha guardados, y las dos políticas de silencio. Silenciar el bus corta su ruta al máster. La mezcla del detector sigue disponible si la conexión ignora el silencio de origen. Borrar la selección de la repetición conserva la toma y la política durante el guardado y la reversión exacta.

Los editores de Visit conservan la ganancia y el paneo escalonados y lineales del bus detector y de sus dos pistas de entrada directas. Los hosts JavaScript y Python en Windows cotejan 110 fotogramas estéreo en sus Source Ticks originales. La automatización de cada pista afecta a su propia señal antes de la suma y llega a ambas tomas del bus. Los controles del bus solo afectan a la toma posterior al fader. Guardar y deshacer preservan las líneas de entrada y los WAV. Se rechaza una línea dirigida al canal que contiene el compresor en esta prueba. [Fixture](../../../../tools/check_production_wave_binding.py)

La prueba de Windows con un solo efecto aplica el recorte a una entrada antes del fader automatizado y de la suma en el bus. Ambos hosts cotejan 110 fotogramas estéreo del detector y del compresor, distinguen el orden inverso y obtienen el resultado sin efecto con bypass. Borrar la selección de la repetición preserva el grafo y deshacer restaura el archivo exacto. La misma ranura rechaza la saturación tanh.

Otra prueba enlaza un kernel WAV de dos coeficientes distintos por canal a una pista de audio que alimenta el bus. Ambos hosts comprueban el historial continuo del FIR a través del salto y la repetición. Si esa pista selecciona silencio explícito durante la repetición, su muestra anterior aporta señal durante un fotograma más y la otra pista sigue sonando. Guardar y deshacer preservan los bytes y el enlace del WAV. Se rechaza un enlace ausente o un kernel estéreo que exceda el presupuesto de comprobación DSP.

Una entrada directa al bus admite una cadena en serie de efectos de origen compatibles. Los dos hosts en Windows verifican que la ganancia seguida del recorte duro difiere del orden inverso antes de la suma. El bypass de la ganancia coincide con el control de un único recorte. Guardar el cambio de selección en la repetición conserva ambos grafos y el orden de las ranuras, y deshacer restaura el archivo exacto.

El propio bus detector admite los mismos efectos de origen. Ambas referencias en Windows aplican recorte duro a la suma estéreo antes de las tomas y lo distinguen del recorte de las entradas por separado. El fader y el paneo del bus solo afectan a la toma posterior. El bypass restaura la suma sin procesar. Guardar y deshacer al borrar la selección de la repetición preserva el grafo y la ruta. El editor no admite efectos en un bus ajeno a ese detector.

Los editores de Visit admiten más de dos pistas estéreo que alimentan directamente al bus detector. En la prueba de tres entradas, la tercera pista solo contribuye al canal derecho y silenciarla restaura el control de dos entradas. Ambas tomas conservan las otras pistas al definir silencio explícito en la repetición. Dos compresores pueden usar tomas distintas del mismo bus. La ruta que supera el presupuesto se rechaza antes de preparar la edición.

Los editores de Visit preservan las salidas de buses estéreo anidados en la ruta del detector. En Windows, un bus interno recorta las dos primeras pistas y aplica su silencio, ganancia y paneo antes de que el bus detector añada la tercera pista. Ambos SDK verifican las dos tomas, la automatización escalonada del bus interno, el silencio explícito de la repetición, el guardado con revisión y la reversión exacta. Rechazan un ciclo y un bus interno de una sola entrada en este subconjunto.

La ruta del detector también admite un envío estéreo habilitado. Las dos referencias en Windows verifican la ganancia guardada y la toma anterior o posterior al fader de una pista cuya salida principal va por separado al máster. Silenciar el origen o deshabilitar el envío retira su contribución al detector. Guardar y deshacer al borrar la selección de la repetición preserva el envío y la salida independiente.

Los editores de Visit conservan la automatización escalonada de silencio en los buses de la ruta de detección. En la prueba de Windows, el bus corta su salida ordinaria tras un salto en la posición de origen. La señal de detección sigue el silencio cuando se solicita y se reanuda al inicio de la repetición. JavaScript y Python comparan 110 fotogramas y comprueban el guardado con control de revisión y la restitución exacta al deshacer.

La prueba de buses encadenados también verifica el silencio escalonado del bus anterior mientras el bus detector está silenciado con `followMute` desactivado. El detector conserva la tercera pista durante cada silencio del bus anterior y recupera su aporte al comenzar la repetición. La misma comparación se realiza tras borrar la selección de Visit guardada y comprueba el guardado con control de revisión y la restitución exacta al deshacer.

La edición de Visit también conserva el silencio escalonado en las pistas de audio de origen de la ruta de detección validada. Los hosts de referencia en Windows comparan la entrada directa con ambas políticas de silencio y los aportes de la salida del mezclador y del envío prefader durante un salto y una repetición. Al borrar la selección, guardar y deshacer conservan la automatización. Se rechaza una pista de silencio en una pista de audio ajena a la ruta.

La prueba de una Visit continua sitúa un punto de silencio escalonado dentro del segmento de origen. A 48 kHz, la entrada directa del detector y la entrada por bus cambian en los fotogramas 24 y 79, numerados desde cero, y recuperan el estado sin silencio en el fotograma 55. Los hosts de referencia en Windows comparan los controles con y sin silencio y comprueban que borrar la selección de Visit conserva la transición y permite deshacerla de forma exacta.

Los hosts de referencia en Windows también verifican un envío prefader que se activa en el mismo Source Tick en que se silencia su pista. El envío contribuye solo después de levantar el silencio de la pista. Las demás entradas del bus se mantienen. La comparación de 110 fotogramas incluye la primera Visit, su repetición y la selección borrada, con guardado sujeto a revisión y deshacer exacto.

El editor de Visit también conserva la automatización de ganancia y silencio de las regiones de audio nativas ordinarias con fuentes enlazadas en la ruta del detector. Los hosts de referencia de Windows comparan 110 fotogramas con una región automatizada de forma independiente y dos entradas intactas. Comprueban que el valor final no prolonga la región, que guardar y deshacer preservan la automatización y que se rechazan los destinos gestionados o ajenos a la ruta.

En una conexión directa al detector con un efecto FIR en el origen, las referencias de Windows también comparan la ganancia lineal de la región en 110 fotogramas estéreo a Source Ticks fraccionarios. Comprueban que aplicar la ganancia después del FIR cambia las muestras, que la ganancia termina en el límite excluido de la región y que borrar la selección de Visit de otra pista conserva la entrada renderizada del detector.

La misma edición de Visit admite regiones ordinarias con audio enlazado en modo fit y con la política de tono followRate. Los hosts de referencia de Windows asignan Source Ticks fraccionarios a un recorte de 63 fotogramas con desplazamiento distinto de cero, comparan la ganancia lineal en 110 fotogramas estéreo de entrada directa al detector y verifican que borrar la selección de Visit conserva el recorte y la política. Esta edición rechaza el fit que conserva el tono y los recortes que exceden la fuente.

Cuando ambos hosts convierten de forma independiente la ganancia interpolada de la región de dB a amplitud, la prueba del detector compara las muestras con una tolerancia absoluta de 1e-14. Cada host verifica el resumen exacto de su propia entrada de sidechain. Las demás pruebas del detector mantienen sus reglas y el proyecto guardado, los WAV vinculados y los bytes de deshacer se comparan exactamente.

Las referencias de Windows también mezclan una región nativa y otra fit superpuestas en una misma pista de origen del detector antes de un FIR compartido. Silenciar la región fit corta su nueva entrada al FIR, que conserva el fotograma anterior en el estado del filtro. La región nativa sigue activa. La comparación cubre la Visit repetida, la selección borrada, el guardado y la acción de deshacer.

Los lectores de paquetes de TypeScript y Python consultan el fotograma de origen de regiones fit con audio enlazado. Devuelven la posición racional exacta y la política de tono guardada para un Source Tick entero dentro del intervalo. La prueba de Windows verifica desplazamientos no nulos del recorte y de la región, el final excluido, ambas políticas de tono y los errores de búsqueda.

La consulta por lotes de fotogramas fit convierte Source Ticks enteros o racionales con una sola búsqueda de región. Los hosts de referencia en Windows la usan para 110 fotogramas del detector y comparan las posiciones PCM seleccionadas con las de la prueba. Los valores desordenados o repetidos conservan el orden de entrada. Los pares inválidos, las posiciones fuera de rango y agotar el límite de comprobación hacen fallar toda la consulta.

La consulta de Source Tick del Plan ubica los fotogramas de salida según las Visit ordenadas y el mapa de tempo guardado. Las pruebas de Windows verifican límites de tempo y Visit enteros y fraccionarios, solicitudes repetidas y desordenadas y 110 fotogramas pasados a la consulta por lotes de una región fit.

Una prueba con un OSTFP que solo contiene la partitura verifica los valores decimales exactos 96.100000000000001 y 96.1. Los hosts de Windows distinguen los resultados racionales aunque los valores se redondeen al mismo número de coma flotante. Invertir la lista de Visit guardada conserva el resultado si los ordinales se mantienen. Se rechazan los ordinales duplicados.

Las consultas por lotes de regiones fit en TypeScript y Python aceptan las fracciones exactas de Source Tick devueltas por la consulta de cuadros de salida del Plan. Cada parte de la entrada y del resultado reducido admite hasta 4096 bits.

La consulta por lotes de regiones nativas integra el tiempo de la partitura desde el inicio guardado de la región a la frecuencia del recurso. Devuelve el cuadro exacto dentro del recorte y una posición vacía fuera de la región o al agotarse el recorte.

El ejercicio de la región nativa lee 110 cuadros PCM16 estéreo reales con un Plan a 48 kHz y un WAV vinculado a 44,1 kHz. JavaScript y Python comparan la lectura continua con bloques solicitados por separado, a través del final del recorte y de la Visit repetida.

Un envío a la ruta de origen del detector puede comenzar deshabilitado y activarse con automatización escalonada. Ambas referencias Windows verifican la ganancia escalonada y lineal del envío tras el salto y la repetición. El editor comprueba el envío que puede activarse y su fuente como dependencias, conserva las líneas al guardar y al deshacer de forma exacta, y rechaza la automatización de envíos fuera de la ruta.

Un bus detector mono recibe entradas mono compatibles. Las pruebas JavaScript y Python en Windows usan dos WAV mono, cotejan la suma con cada entrada y verifican ambas tomas con recorte duro y bypass. El silencio explícito en la repetición conserva la otra pista. Guardar y deshacer de forma exacta preservan los WAV y la ruta.

Los editores de Visit preservan la conexión de una pista mono y otra estéreo independiente a un bus detector estéreo. Las referencias Windows cotejan 110 fotogramas del mismo proyecto con duplicación unitaria y paneo central de potencia constante. El detector recibe señales diferentes según la política del host. Ambos SDK preservan las rutas y los recursos al guardar y deshacer, y rechazan la conexión mono directa al puerto detector estéreo.

También se preserva la ruta inversa del mezclador. Una pista estéreo y otra mono alimentan un bus detector mono. Las referencias Windows cotejan 110 fotogramas del mismo proyecto con mezcla descendente por promedio y por potencia constante. Borrar y deshacer preservan la ruta y los bytes WAV. Se rechaza conectar estéreo directamente al puerto detector mono.

La prueba de guardado y deshacer con revisión también incluye ese grafo FIR con referencia a Production. Ambos anfitriones reabren el cambio guardado, el archivo exacto recuperado al deshacer y la edición concurrente, y ejecutan el FIR con la misma entrada explícita. Verifican que la nueva evidencia referencia al documento DSP actualizado y que una referencia DSP obsoleta a Production impide reabrir el paquete aunque coincidan los hashes del Manifest y de la evidencia.

La prueba de recuperación resuelve la entrada principal estéreo y el detector mono mediante vínculos WAV separados con distintos desplazamientos guardados. El host de Windows comprueba los recortes, compara la salida muestra a muestra entre tamaños de bloque y verifica la recuperación exacta de la entrada estéreo guardada.

Los SDK de JavaScript y Python reabren de forma independiente la misma conexión guardada y los recortes WAV. La prueba de Windows verifica la identidad de los recortes y compara byte a byte los 4.500 cuadros de salida estéreo Float32 de dos procesos CLAP nativos.

El host de referencia de Windows comprueba la política guardada cuando su inventario carece del efecto CLAP correspondiente. Informa de la ausencia y reproduce la entrada sin procesar. La edición del título sin el complemento conserva ambos WAV y los estados opacos byte a byte, así como la conexión de cadena lateral. Un proceso CLAP nuevo reproduce la salida procesada original desde el OSTFP editado.

La prueba amplía la edición sin el complemento y la reproducción posterior a las vistas previas de silencio y de solo aviso. Incluye entradas con el mismo nombre visible y otro ID o formato. El host de referencia selecciona el motor mediante el formato y el ID exactos e informa de la ausencia del efecto con las tres políticas guardadas.

La exportación de la prueba CLAP contiene el OSTFP guardado, el PCM Float32 observado y un recibo. Un verificador separado comprueba el estado y la ruta guardados, los dos recortes WAV vinculados y la respuesta calculada a partir de las muestras de detección. También puede comprobar PCM estéreo de otro host sin cargar un complemento.

El verificador puede registrar el nombre y la compilación declarados, la identidad del OSTFP de entrada y la identidad del PCM en un recibo nuevo. Comprueba el PCM frente a la prueba original y marca la restauración del enrutamiento como no verificada. En Windows comprueba una captura real del host de referencia y rechaza otro archivo de entrada o una afirmación de enrutamiento alterada.

La observación opcional vincula el puerto de detección activo, el canal de origen, el estado del dispositivo y los dos recortes WAV con el archivo y el PCM capturado. La prueba de referencia en Windows comprueba el registro y rechaza otro puerto, origen, recorte, dispositivo o identidad de captura. El recibo registra la coincidencia con la prueba y mantiene separado el estado de restauración en el DAW.

El par antes y después cubre una edición del umbral y la relación mediante OSTF Tools guardada en un estado CLAP vinculado. Un proceso nuevo reabre el archivo editado. El verificador compara las dos capturas estéreo y la conservación de la ruta, los recortes de entrada, el estado de la otra instancia y el resto de archivos del paquete. Rechaza la captura original presentada como el resultado guardado.

Los recibos de captura pueden verificar el OSTFP guardado que se entrega y el PCM obtenido al reabrirlo. El verificador compara el cambio de estado previsto y los contenidos conservados con independencia del orden del ZIP, y vincula la observación opcional de enrutamiento con el archivo entregado. La prueba de Windows rechaza PCM anterior y una edición de mezcla ajena.

El ejecutor de referencia llama al adaptador en procesos separados para guardar y reabrir. El adaptador JavaScript de Windows usa el CLAP de prueba real y el SDK de TypeScript para escribir el OSTFP editado, después lo lee en una invocación nueva y exporta el PCM estéreo y la observación de ruta. El ejecutor verifica estos resultados y rechaza cambios en el archivo de entrada suministrado.

Las tareas de Linux, macOS y Windows usan una sola verificación de distribución para la reproducción OSTFP, las capturas externas y las operaciones separadas de guardar y reabrir del adaptador. Los artefactos de macOS y Windows incluyen las mismas clases de pruebas que Linux. La verificación compartida se ejecutó localmente en Windows.

Una tarea de comparación sin conexión revalida cada exportación, compara los archivos guardados y los vínculos de entradas, y mide las diferencias PCM estéreo en las tres capturas. La exportación de Linux en GitHub y la de Windows local produjeron PCM idéntico byte a byte en 4.500 cuadros por captura. El informe conserva las identidades de los binarios nativos de cada plataforma.

TypeScript y Python pueden preparar una edición de ganancia del detector en una Production Session de alcance limitado. La prueba de Windows compara los miembros editados de ambos SDK. La prueba con CLAP nativo verifica que una reducción de unos 6.02 dB divide por dos la amplitud del detector y que la salida estéreo coincide con un cálculo independiente. Se conservan los bytes de Score, WAV y del estado nativo y se rechazan un ZIP obsoleto, un destino incorrecto o una ganancia fuera del intervalo. [Contrato de API](../sdk/API_REFERENCE.md#edit-a-saved-sidechain-connection-gain)

La prueba de edición guarda dos conexiones de detector hacia instancias separadas del mismo efecto CLAP. Al editar la segunda se conservan los campos y el estado desactivado de la primera. Al reabrir ambas instancias, el primer detector recibe silencio y su salida estéreo coincide con la entrada sin procesar.

La referencia de Windows rechaza una fuente declarada como estéreo para un detector mono activo antes de enviar audio. La comprobación del número de canales también se aplica cuando el WAV asociado es mono y el ID de puerto coincide. Python, JavaScript y el verificador de evidencias sin conexión rechazan el mismo archivo guardado.

TypeScript y Python comparan una cadena lateral guardada con los metadatos de entrada nativa del anfitrión. Las referencias de Windows verificaron CLAP y VST3. La referencia AUv3 de macOS reabrió el estado guardado, validó la entrada auxiliar mono y rechazó la fuente estéreo y la conexión a la entrada principal. Su procesamiento nativo coincidió con las cuatro muestras esperadas. [Comprobación de entrada nativa](../sdk/API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input) · [Resultado de macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47809251715/job/146595111651)

Tras volver a preparar el procesador VST3 de referencia en Windows x64, el PCM de la cadena lateral coincidió exactamente entre dos particiones a 44.1 y 48 kHz. No se observó actividad del CRT de depuración compartido ni de E/S del proceso durante las llamadas. El resultado cubre el procesador de referencia. La planificación en el DAW y la salida del dispositivo se miden por separado.

La prueba de AU en macOS pasó con distintos fotogramas de inicio en los WAV del programa y el detector. El verificador de referencia reconstruye los recortes de entrada a partir del OSTFP suministrado y vuelve a comprobar sin conexión la observación de ruta y la captura PCM guardadas. [Resultado con WAV guardados](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47810291366/job/146598630208)

La captura AU de referencia de macOS se descargó y volvió a comprobar en Windows. El verificador de anfitrión separado usa el mismo orden de argumentos de reapertura que el adaptador CLAP. Comprueba el OSTFP de entrada, el dispositivo, el puerto, los recortes de origen y el PCM. El resultado guardado se puede comprobar sin conexión. [Artefacto de captura de AU](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47811280069/artifacts/16056556104)

El recibo de la ejecución separada del anfitrión AU nativo también superó la comprobación sin conexión en Windows. La comparación de ganancia guardada usa las mismas API de escritura de TypeScript y Python que el ejemplo CLAP y conserva el estado AU y los recortes de origen. [Artefacto del anfitrión AU nativo](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47812604346/artifacts/16055952336)

El verificador de ganancia guardada comprueba conjuntamente y sin conexión la edición y la reapertura original. Con una sonda AU simulada en Windows, rechazó un resultado distinto de TypeScript y una captura editada presentada como reapertura original. [Verificación de la ganancia guardada en AU](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

TypeScript y Python exponen por ID los controles guardados de la cadena lateral. La referencia CLAP usa el resultado compartido para el punto de toma, la ganancia y el seguimiento del silencio. La comprobación AU lo usa para la alimentación del detector guardada. [Controles guardados de cadena lateral](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

El anfitrión también puede listar las rutas guardadas por ID de dispositivo en el orden de Production, incluidas las desactivadas. La reproducción de CLAP y el adaptador de reapertura de AU consultan así la conexión del detector en el dispositivo seleccionado. [Buscar cadenas laterales de un dispositivo](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

El cambio de ganancia nativo de AU en macOS y ambas capturas tras reabrir pasaron la verificación independiente en Windows. Los archivos generados por TypeScript y Python tenían los mismos bytes de miembros, y solo cambiaron la ganancia seleccionada y el hash de Production. [Artefacto nativo de ganancia guardada en AU](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47814767167/artifacts/16057582836)

El servidor MCP local opcional para PCM16 ofrece el compresor autónomo instalado y devuelve el nombre del WAV nuevo y los metadatos de procesamiento. La comprobación por entrada y salida estándar en Windows coincidió con toda la salida de la CLI directa para distintos tamaños de bloque y verificó que las bibliotecas antiguas omiten la operación. [Compresor PCM16 local](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

Las herramientas WAV de cadena lateral de Portable DSP admiten ganancia del detector antes de medir el pico enlazado. La CLI, MCP y la repetición de la medición comparten el ajuste. Las pruebas de Windows cubren atenuación, amplificación del detector PCM24 empaquetado sin recorte y repetición con automatización de umbral y relación.

[Prueba de detector compartido](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

Los eventos de cadena lateral WAV pueden compartir trama cuando cambian controles diferentes. El adaptador WAV los combina antes de llamar al compresor nativo. Rechaza cambios repetidos al mismo control en una trama y conserva el número de eventos de entrada en el informe.

La comprobación de la curva de cadena lateral valida los WAV sincronizados y la automatización sin renderizar. La CLI no necesita la biblioteca nativa. La operación MCP de solo lectura devuelve el mismo intervalo y los recuentos de eventos originales y de tramas distintas.

La comprobación de solo lectura de la CLI y MCP puede devolver un plan agrupado con una entrada por trama modificada. Conserva los valores declarados en dB y los parámetros omitidos. La referencia de Windows volvió a renderizar el plan devuelto y verificó una salida idéntica.

La comprobación de solo lectura puede informar del SHA-256 de ambos WAV y de la curva original serializada como JSON UTF-8 compacto con claves ordenadas. Las pruebas de Windows comprueban las huellas con cálculos independientes y rechazan un WAV que cambia durante la inspección.

El renderizado de la curva puede exigir las identidades obtenidas en la comprobación de solo lectura. La CLI y MCP verifican los WAV y la curva antes de renderizar, y comprueban los metadatos de los archivos WAV antes de publicar. Las pruebas de Windows cubren entradas antiguas y un detector modificado antes de la publicación.

La curva de cadena lateral WAV puede cambiar la ganancia del detector en una trama absoluta junto con el umbral y la relación. Los eventos anteriores mantienen la ganancia previa. Las pruebas de Windows cubren un detector PCM24 estéreo empaquetado, el cambio y mantenimiento de ganancia, y la reproducción exacta con CLI, MCP y mediciones guardadas.

La automatización de cadena lateral WAV acepta eventos que actualizan solo los controles que cambian. Cada trama absoluta requiere al menos el umbral, la relación o la ganancia del detector. Los eventos explícitos y parciales producen WAV idénticos cuando sus valores efectivos son iguales.

El cliente del flujo puede pasar el artefacto comprimido al inspector local independiente. Alinea los intervalos original y procesado y devuelve pico y RMS por canal. En Windows los valores se verificaron de forma independiente con PCM decodificado, incluida una última ventana corta y una salida vacía. [Comparación medida](../sdk/portable-dsp/README.md#measure-wav-compression)

La biblioteca C++ autónoma aplica limitación de picos de muestra sin anticipación a búferes Float32 intercalados o planares. La ganancia compartida y la liberación se mantienen entre bloques válidos. Las pruebas nativas y del consumidor instalado en Windows cubren el techo de muestra, distintas disposiciones de bloque, reinicio y rechazo de bloques inválidos. [Limitador autónomo y parámetros](../sdk/portable-dsp/README.md#sample-peak-limiter)

Ambos SDK convierten Source Ticks no decrecientes de Core 5.4.0 o 6.0.0 en fracciones exactas reducidas de fotograma e índices de muestra con empate al par. Usan los valores BPM guardados de tempo por pasos y la misma integración que la fase de audio nativa. Windows verificó BPM fraccionario, empates de medio fotograma e idéntica preescucha Portable DSP en ambos lenguajes. [API de Source Tick a fotograma](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

El verificador de distribución prueba el contrato Source Frame en ambos SDK instalados. Incluye posiciones distintas de cero en Core 5.4, BPM decimal exacto al cruzar un cambio de tempo en Core 6.0, empates de redondeo y relojes o límites inválidos.

Los casos compartidos de Source Frame prueban los cuatro lenguajes con los mismos bytes de Core. Comparan fracciones exactas en el rango común, rechazo de un componente nativo de más de 64 bits y rechazo de posiciones redondeadas fuera del rango de enteros seguros en TypeScript y Python. [Casos compartidos](../../../../sdk/fixtures/core-source-frame-interop.json)

El recorte duro C++ autónomo aplica excitación, techo simétrico a la señal procesada y mezcla seca/procesada a búferes Float32. Acepta búferes intercalados y planares, no conserva estado de flujo y rechaza muestras no finitas antes de escribir. Windows prueba umbrales exactos, particiones e integración con la biblioteca instalada. [Recorte duro autónomo](../sdk/portable-dsp/README.md#standalone-hard-clip)

El saturador tanh C++ autónomo usa los mismos controles y contrato de búfer con una transferencia suave independiente. Windows comprueba los valores de transferencia, la igualdad exacta al cambiar la partición con la misma compilación y el uso desde C++ instalado. [Saturación tanh autónoma](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

La biblioteca C++ autónoma admite anticipación positiva con presupuesto de memoria del solicitante y vaciado acotado al final del flujo. Windows comprueba el prefijo retrasado, la cola, las particiones, las entradas inválidas y el reinicio. Este ensayo no verifica el informe de latencia del plug-in. [Ejemplo de anticipación](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

La ABI C opcional expone el limitador independiente para búferes intercalados. Un consumidor C instalado comprueba la configuración sin anticipación, la latencia con anticipación positiva, el vaciado y el reinicio. La comprobación de la DLL de Windows confirmó tres símbolos nuevos y los 26 símbolos previos de la ABI 1. [Limitador desde C](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

El ejemplo Python autónomo usa la misma biblioteca instalada mediante ctypes. Windows verifica la liberación entre búferes sucesivos, el reinicio, errores numéricos tardíos y el uso con una biblioteca anterior de la ABI 1 sin las funciones de limitador. [Ejemplo Python de limitador](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

El ejemplo Python autónomo también puede informar la latencia inicial y extraer la cola en búferes Float32 del solicitante. Las pruebas de Windows cubren el vaciado parcial, reinicio, capacidades inválidas y una biblioteca previa de ABI 1 que aún admite anticipación cero. [Ejemplo Python de anticipación](../sdk/portable-dsp/README.md#python-limiter-lookahead)

El limitador WAV también aplica el techo después de cuantificar a PCM16. Windows verificó el techo de −1 dBFS situado entre valores PCM16, salidas idénticas entre bloques, entradas vacías y truncadas y protección de archivos existentes. [Comando WAV y descriptor](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

El comando WAV opcional con anticipación elimina el retardo inicial nativo y usa las muestras del vaciado para conservar la duración. Windows verificó igualdad exacta entre tamaños de bloque, entradas cortas y el respeto del techo elegido después de cuantificar a PCM16. Su descriptor JSON indica el número positivo de fotogramas y el presupuesto de bytes para el historial. [Comando WAV con compensación](../sdk/portable-dsp/README.md#limit-wav-lookahead)

El servidor MCP local opcional descubre el limitador WAV en bibliotecas que exportan su ABI C. Windows cotejó bytes de salida idénticos con la CLI directa y la ausencia de la herramienta con bibliotecas anteriores. [Argumentos y resultado en MCP](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

El servidor MCP local descubre por separado la herramienta WAV con anticipación compensada. Windows verificó bytes idénticos de CLI y MCP, el tratamiento de destinos y presupuestos de memoria no válidos y la diferencia de descubrimiento entre bibliotecas con y sin anticipación. [Llamada y resultado MCP con anticipación](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

El limitador CLAP independiente opcional informa su anticipación configurada mediante la extensión de latencia de CLAP. La prueba con anfitrión en Windows comprobó 48 y 45 fotogramas en dos frecuencias, la alineación del audio y la reactivación. El validador independiente superó todas las comprobaciones aplicables a esta vista previa de ajustes fijos. Falta verificar la compensación de latencia en un DAW de producción. [Latencia y código fuente de CLAP](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

La prueba de regresión del host CLAP compara la salida estéreo exacta del limitador con anticipación en bloques regulares e irregulares, con procesamiento en el mismo búfer y con ambas frecuencias de muestreo de activación.

El adaptador x86-64 restringe el vaciado a cero de valores subnormales al procesamiento de audio. El anfitrión de Windows verifica que el estado original del hilo se restaure tras bloques correctos y rechazados. El limitador Portable DSP, utilizable de forma independiente, mantiene su contrato numérico.

El componente instrumental C++ autónomo renderiza una voz senoidal a partir de eventos de nota relativos al bloque en Float32 intercalado o planar. Windows verificó el orden de eventos, ataque y liberación entre bloques, ID de nota independientes y salidas coincidentes al cambiar la disposición. [API y ejemplo ejecutable de SineVoice](../sdk/portable-dsp/README.md#standalone-sine-voice)

El consumidor C++ de la biblioteca instalada envía un instrumento estéreo por una ruta directa y otra con retardo, con ganancias independientes. La aplicación suma ambas rutas y verifica la misma salida Float32 entre particiones. [Enrutamiento de instrumento y efecto](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

La voz senoidal independiente y el conjunto de voces pueden cambiar la afinación de una nota sostenida en un fotograma sin interrumpir la fase del oscilador ni la envolvente. Windows verificó enrutamiento independiente de voces, igualdad entre particiones y muestras de un consumidor C++ instalado. [Frecuencia de nota senoidal](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

El ZIP de fuentes de Portable DSP puede prepararse por separado a partir de fuentes registradas. Incluye el commit de origen, sumas de comprobación, instrucciones de compilación, licencia MIT y adaptadores opcionales. En Windows se extrajo fuera del repositorio y se compilaron la biblioteca y consumidores C++ y C independientes. [Compilación y empaquetado autónomos](../sdk/portable-dsp/README.md)

El paquete CMake de Portable DSP expone Core y la ABI de C opcional, y avisa al configurar si falta un componente obligatorio.

La instalación de la ABI de C de Portable DSP proporciona metadatos pkg-config para clientes sin CMake. El módulo informa la versión de la ABI de C y localiza cabeceras y bibliotecas en rutas relativas al prefijo.

La ABI C de Portable DSP cargada enumera los ID de procesadores, disposiciones, diseños y tipos de evento con `portable_dsp_c_capability_id`. Un cliente dinámico comprueba los símbolos para bibliotecas ABI 1 antiguas y trata como desconocido el soporte para tipos de evento nuevos si no hay descubrimiento.

Los ejemplos de CLI WAV y MCP local consultan el tipo de instrumento y los ID de evento para anunciar el corte y los ajustes de ganancia y frecuencia por nota. Las bibliotecas ABI 1 que carecen de enumeración usan sus pruebas de audio aisladas.

En plataformas Apple, la biblioteca compartida de Portable DSP obtiene los símbolos C exportados de la cabecera pública durante la configuración de CMake. Las pruebas de instalación resuelven cada declaración pública en el binario compilado.

La ABI C de Portable DSP renderiza la voz sinusoidal y el conjunto de voces directamente en búferes Float32 separados por canal. Ambas funciones usan el mismo estado y los mismos tiempos de evento que la salida entrelazada y anuncian identificadores de capacidad distintos.

El retardo fijo de la ABI C admite entradas y salidas Float32 por canal mediante `delay-planar`. Un canal puede compartir exactamente su búfer de entrada y salida. Las llamadas por canal y entrelazadas comparten el historial del retardo.

El ejemplo autónomo de Python `FixedDelay` expone `supports_planar` y toma prestados los búferes Float32 por canal mediante `process_planar`. Su procesamiento entrelazado funciona también con bibliotecas ABI 1 anteriores.

El compresor de la ABI C de Portable DSP acepta búferes Float32 separados mediante `compressor-planar`. Ambas disposiciones comparten el estado del detector vinculado y conservan la salida y la envolvente si el audio no es válido.

El ejemplo autónomo de Python `Compressor` toma prestados búferes Float32 separados mediante `process_planar` e indica su disponibilidad con `supports_planar`. Las bibliotecas anteriores admiten audio entrelazado mediante `process`.

El limitador C de Portable DSP procesa canales Float32 separados, y las API C y C++ extraen la cola anticipada en planos. Ambas disposiciones comparten la salida pendiente y la latencia, y requieren reiniciar el limitador tras extraer fotogramas.

Los ejemplos autónomos de Python toman prestados búferes Float32 por canal mediante `process_planar`. `LookaheadSamplePeakLimiter.drain_planar` informa los fotogramas escritos. Las bibliotecas ABI 1 anteriores con anticipación conservan el procesamiento y la extracción entrelazados mediante `process` y `drain`.

Los filtros paso bajo, biquad y FIR de la ABI C admiten canales Float32 separados y conservan su historial entre disposiciones. El biquad y el FIR distinguen el enrutamiento inválido de los errores numéricos.

Los ejemplos autónomos de Python `OnePoleLowPass`, `Biquad` y `Fir` usan búferes Float32 por canal mediante `process_planar` e indican si la biblioteca instalada lo admite. Las bibliotecas ABI 1 anteriores conservan el procesamiento entrelazado mediante `process`.

La cadena autónoma de Python aplica paso bajo y anticipación a búferes izquierdo y derecho compartidos. Compensa la latencia inicial y escribe la cola pendiente para conservar el número de fotogramas, incluso si la entrada es más corta que la anticipación.

El filtro paso bajo de C++ cambia el corte entre llamadas de procesamiento sin reasignar memoria ni perder el historial de cada canal. La prueba coteja los formatos entrelazado y planar con distintos bloques, comprueba el rechazo de valores no válidos y confirma que el reinicio conserva el nuevo corte. [Ejemplo de cambio de corte](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-while-processing-a-stream)

Las aplicaciones en C y Python pueden cambiar el corte del mismo filtro preparado cuando la ABI 1 anuncia la capacidad opcional. La prueba de Python también usa una biblioteca anterior que conserva el filtrado con corte fijo. [Cambio de corte en C y Python](../sdk/portable-dsp/README.md#change-the-cutoff-through-c-and-python)

Cambio de corte en WAV [La herramienta WAV independiente cambia el corte en una trama exacta de entrada y conserva el historial del filtro. En Windows se cotejaron PCM16 con distintos bloques, CLI y MCP, y PCM24 empaquetado con cambio en la trama cero. El servidor MCP local anuncia la función cuando existe el punto de entrada nativo.](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-at-a-wav-frame)

Un plan JSON admite varios cambios en tramas de origen estrictamente crecientes. En Windows se verificó la continuidad del historial con tres cambios en el mismo bloque y que la CLI y MCP produjeron bytes idénticos a partir del mismo plan. Las tramas duplicadas o fuera del rango impiden publicar el resultado. [Programar cambios de corte en WAV](../sdk/portable-dsp/README.md#schedule-cutoff-changes-in-a-wav)

El ejemplo independiente dibuja los niveles de pico y RMS medidos antes y después del proceso y marca las tramas exactas de cada cambio. En Windows, distintos tamaños de bloque produjeron el mismo SVG. [Medir un plan de cortes](../sdk/portable-dsp/README.md#measure-a-cutoff-plan-and-plot-the-result)

El ejemplo con la biblioteca C++ instalada también encadena un paso bajo por canales y un limitador anticipado. Usa los búferes del anfitrión, vacía la salida pendiente y coincide con la referencia intercalada alineada en varios tamaños de bloque.

La API C++ independiente ofrece descriptores tipados para el corte del paso bajo y el techo, la recuperación y la anticipación del limitador. La preparación usa esos límites numéricos y comprueba la configuración del flujo y los límites de memoria.

El ejemplo C++ instalado también muestra los rangos tipados para la frecuencia de muestreo elegida por el anfitrión antes de preparar los procesadores.

El limitador C++ consulta el máximo de anticipación para el flujo y el presupuesto sin reservar memoria. La preparación usa el mismo límite.

La capacidad opcional de la ABI de C 1, `sample-peak-limiter-lookahead-budget`, ofrece a anfitriones C la misma consulta, sin reservar memoria.

Python independiente ofrece la misma consulta. Si falta el símbolo opcional de la ABI 1 devuelve `None`; la consulta disponible puede devolver cero cuando no se permite anticipación.

La cadena WAV permite elegir la anticipación y el presupuesto de historial, compensa la latencia y comprueba el presupuesto antes de publicar el archivo.

El cliente de comparación independiente transmite la anticipación y el presupuesto elegidos y mide el WAV resultante por ventanas o con un resumen de todo el archivo.

La CLI y el ejemplo Python de WAV planar pueden validar la entrada y consultar el límite de anticipación con un presupuesto de memoria dado sin exportar audio. El resultado distingue una consulta nativa no disponible de un límite de cero cuadros.

Cuando el procesador planar está disponible, el adaptador opcional MCP local anuncia la comprobación de presupuesto para WAV como herramienta de solo lectura. Acepta el nombre de un archivo del directorio de audio configurado y devuelve el mismo informe estructurado que la CLI.

Con opciones explícitas de anticipación o memoria, el cliente de comparación consulta el presupuesto por MCP antes de pedir la exportación. Si la consulta nativa no está disponible, el procesador verifica el presupuesto durante la preparación.

La comprobación del presupuesto valida los datos PCM en bloques de tamaño acotado. El procesador usa las mismas verificaciones de longitud y relleno de PCM de 24 en 32 antes de convertir a coma flotante.

La comparación planar de WAV coteja la identidad, el tamaño y las marcas de tiempo del archivo local antes y después de exportar y tras la inspección. Un cambio detectado en la entrada impide devolver el resultado comparativo.

El ejemplo WAV independiente pasa PCM mono o estéreo en bloques por el paso bajo y el limitador. Conserva la frecuencia de muestreo, el número de canales y la duración de la entrada. El techo de muestras admite valores de −120 a 0 dBFS y su valor predeterminado es −6 dBFS.

El ejemplo WAV por canales informa el pico realmente escrito en cada canal como fracción lineal de la escala completa del PCM entero. Las entradas vacías devuelven cero en cada canal.

El adaptador MCP local opcional comparte con la CLI el descriptor y el procesador WAV por canales. El descubrimiento requiere el paso bajo, la limitación anticipada y el vaciado por canales. El resultado identifica el nuevo WAV e incluye sus picos de muestras en el orden de los canales.

El cliente MCP de ejemplo compara el WAV guardado con su entrada mediante un servidor de análisis separado y coteja los picos de cada canal con el informe de procesamiento.

El cliente de comparación divide los rangos grandes según el límite de ventanas anunciado por el servidor de inspección. Comprueba que las ventanas recibidas cubren los cuadros solicitados en orden y las combina en un solo informe.

El cliente puede devolver solo el pico y RMS del archivo completo para cada canal, sin la tabla de ventanas.

El ejemplo C++ de acordes con la biblioteca instalada da a tres voces monofónicas ID de nota y tiempos de liberación distintos. La aplicación suma sus salidas estéreo y comprueba el silencio después de la última liberación y la igualdad entre particiones. [Combinar voces independientes](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

El mismo ejemplo de acordes en C++ entrega los eventos ordenados al banco de voces en un bloque y en bloques de 8 y 17 cuadros. Compara cada resultado con la mezcla de voces individuales.

El ejemplo C++ de acordes también puede escribir un WAV PCM16 estéreo reproducible en una ruta sin usar. La prueba lee el archivo de forma independiente, comprueba las posiciones de las notas y sus envolventes, verifica el silencio tras la liberación y confirma que un segundo intento conserva el archivo.

El mismo ejemplo de acordes acepta PCM24 empaquetado. La prueba comprueba los mismos tiempos de evento y número de fotogramas en ambas profundidades y verifica una muestra PCM24 distinta de cero que se redondea a cero en PCM16.

En Windows, las salidas del acorde en C++ y mediante la ABI de C coincidieron en todos los cuadros estéreo de PCM16 y PCM24 con una diferencia máxima de un paso de cuantización. La comparación forma parte de las pruebas del ZIP de código fuente en Linux, macOS y Windows.

El ejemplo reduce a la mitad la ganancia lineal de la nota central en el cuadro 8192 y la cambia de E4 a F4 en el 8224. La comparación en Windows verificó ambas profundidades de PCM con distintos límites de bloque y contrastó la continuidad de fase en el cambio de afinación con un cálculo independiente.

Los trabajos del ZIP de código fuente requieren que las pruebas del WAV de acordes y de la herramienta WAV se registren en el consumidor independiente de la biblioteca instalada en Linux, macOS y Windows.

El `SineVoicePool` de C++ asigna notas hasta una capacidad reservada. La aplicación fija los presupuestos de eventos y almacenamiento. Las posiciones de voz siguen ocupadas durante la liberación. El solicitante puede rechazar el bloque completo o descartar solo los eventos de inicio de nota no admitidos y leer su número. Windows comprobó ambas políticas, reutilización, redisparo, salida planar e igualdad exacta con voces independientes. [API de asignación de voces](../sdk/portable-dsp/README.md#sine-voice-pool)

El conjunto de voces de la ABI C 1 usa el formato de eventos senoidales existente para Float32 intercalado. El ejemplo C instalado comprueba el agotamiento de voces, la reutilización en el límite de liberación, el rechazo por presupuesto y el reinicio. La DLL de Windows conserva todos los símbolos previos de ABI 1. [Conjunto de voces en C](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

El ejemplo Python opcional con ctypes usa el mismo conjunto de voces y tipo de evento sinusoidal existente. Windows comprobó el límite de funciones de una DLL anterior de una sola voz, notas simultáneas, reutilización en el límite de liberación y rechazo atómico. [Conjunto de voces en Python](../sdk/portable-dsp/README.md#python-sine-voice-pool)

El renderizador autónomo acepta notas superpuestas en el mismo programa JSON de fotogramas absolutos. Windows verificó PCM exacto entre tamaños de bloque y publicación atómica aunque un bloque posterior supere la capacidad. [Ejemplo de WAV polifónico](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

El adaptador MCP local opcional anuncia el conjunto de voces como herramienta propia en función de la biblioteca C instalada. Windows verificó igualdad de bytes con la CLI y que una DLL anterior de una sola voz no anuncia la herramienta. [WAV polifónico por MCP](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

El ejemplo Python de WAV también combina la voz senoidal y el retardo fijo opcionales de la ABI C. Suma las dos rutas antes de cuantificar una sola vez a PCM16, informa los parámetros de enrutamiento y conserva la duración declarada del programa. [Envío de instrumento autónomo a PCM16](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

El adaptador local por entrada y salida estándar ofrece el renderizador combinado como herramienta propia, con un programa en línea y ajustes de envío acotados. La sonda de Windows confirmó la validación del descriptor, la igualdad de bytes con la CLI y la ausencia en bibliotecas antiguas sin símbolos de voz. [Renderizado combinado por MCP](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

La ABI C opcional ofrece el mismo instrumento para Float32 intercalado. El consumidor C instalado verificó la capacidad de eventos reservada, la temporización de notas, el reinicio y el rechazo del bloque completo. Windows conservó los 29 símbolos previos de ABI 1 y añadió cuatro funciones de voz. [ABI C del instrumento](../sdk/portable-dsp/README.md#c-abi-sine-voice)

El ejemplo Python autónomo opcional renderiza el instrumento instalado mediante ctypes. Windows verificó las notas repartidas entre bloques, la reversión de eventos inválidos, los límites de parámetros y la detección de una biblioteca anterior de ABI 1 sin símbolos de voz. [Ejemplo Python del instrumento](../sdk/portable-dsp/README.md#python-sine-voice)

Un comando WAV PCM16 autónomo lee un programa JSON con eventos de nota en fotogramas absolutos y publica su descripción de entrada y salida sin cargar la biblioteca. Windows verificó igualdad byte por byte entre particiones, validación estricta del programa y ausencia de salida parcial. [Programa JSON y comando WAV](../sdk/portable-dsp/README.md#sine-voice-program-wav)

El adaptador MCP local opcional acepta el mismo programa en línea cuando la biblioteca exporta la API del instrumento. Windows verificó que los bytes coinciden con el renderizado directo y que dos bibliotecas anteriores de ABI 1 no anuncian la herramienta. [Programas de notas por MCP](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

El cliente MCP autónomo puede enviar el nombre base del WAV generado a un inspector WAV independiente. Devuelve el pico medido por canal, su posición e intervalos RMS junto con los metadatos del instrumento. [Renderizado e inspección de un programa de notas](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

El módulo senoidal CLAP independiente opcional acepta Note On y Note Off de MIDI 1.0 y usa la salida planar de Portable DSP. El anfitrión de Windows y el validador independiente verificaron las frecuencias de muestreo, la temporización MIDI y el renderizado estéreo. La integración en un DAW de producción sigue sin verificarse. [Instrumento senoidal CLAP](../sdk/portable-dsp/README.md#clap-sine-instrument)

El instrumento expone una ganancia lineal global de salida. El anfitrión puede automatizarla en desplazamientos de muestra o fijar el valor del siguiente bloque mediante el vaciado de parámetros. Windows verificó el orden de los cambios de ganancia y un registro de estado CLAP independiente, con lecturas y escrituras parciales, recuperación en una instancia nueva, rechazo de entradas inválidas y recuperación durante la automatización de audio. La integración con anfitriones de producción queda pendiente.

El instrumento CLAP de ocho voces usa el conjunto instalado y solo descarta las notas nuevas que exceden su capacidad. Windows verificó notas superpuestas, liberaciones independientes, el límite en la novena nota y la recuperación del estado de ganancia. [Vista previa CLAP polifónica](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

La sonda opcional de tiempos compara el DSP instalado de forma directa con el módulo CLAP usando búferes de 256 fotogramas. Informa percentiles del tiempo transcurrido y el número de llamadas que exceden el periodo del búfer. Algunas llamadas del anfitrión de referencia de Windows excedieron ese periodo. [Carga registrada y sonda de tiempos](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

<a id="ai-connection-for-ostf-clients"></a>
## Conexión de IA para clientes OSTF

El [borrador de conexión de IA](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) define autorización, envío acotado, desconexión, cancelación y reconexión para DAW y extensiones. TypeScript/JavaScript y Python ofrecen el gestor y un adaptador de Generation Exchange 1.1 para un Submit inspeccionado. Un diario de escritura anticipada y una consulta de solo lectura al Provider permiten recuperar tras reiniciar el cliente. Ambas implementaciones comprueban autorización antes de leer y de devolver el recibo. El ejemplo SQLite en JavaScript prueba permisos nuevos, revocación y aislamiento por proveedor, ámbito de partitura y solicitante mediante HTTP de bucle local. La autenticación con proveedores reales y la integración nativa en DAW quedan pendientes. [API y ejemplo](../sdk/API_REFERENCE.md#resume-an-ai-job-after-restarting-the-client)

El transporte de referencia JavaScript también lleva consultas de estado y solicitudes de cancelación. Vuelve a comprobar los permisos en el límite de escritura síncrona en SQLite y verifica que solo una actualización del proceso de trabajo confirma la cancelación solicitada. Este avance añade evidencia de integración para las llamadas públicas existentes. [Secuencia del transporte de referencia](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

Las instantáneas de trabajos de TypeScript/JavaScript y Python exponen el indicador de cancelación registrado. Los dos ejemplos de reinicio descartan la respuesta después del commit de SQLite y recuperan el indicador por consulta de estado sin volver a cancelar. [Secuencia de recuperación](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="ostf-interoperability-for-daw-extensions"></a>
## Interoperabilidad OSTF para extensiones de DAW

El [borrador de archivos externos y sesión compartida](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) está implementado como gestor en proceso en TypeScript/JavaScript y Python. Los [ejemplos de referencia](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session) prueban permisos separados, sincronización acotada, propuestas obsoletas, deshacer y rehacer, una escritura concurrente desde otra conexión SQLite y exportación a Core independiente. El ejemplo IPC de JavaScript conecta a dos participantes independientes y verifica suscripciones vinculadas al canal, rechazo de respuestas obsoletas y reconexión explícita a una sesión nueva. El solicitante aporta proyectores que conocen el formato, manejadores de operaciones, transporte autenticado y escritura condicional. Quedan pendientes el transporte entre productos, los enlaces nativos a DAW y la sustitución segura de archivos OSTF ordinarios. [Diagrama del proceso](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

En el ejemplo de reinicio JavaScript, un gestor independiente abre la partitura exacta que su antecesor guardó en SQLite. La nueva sesión excluye ediciones sin guardar y rechaza suscripciones anteriores. La referencia comprueba la recuperación de bytes e inicia una nueva secuencia de revisiones. [Diagrama de reinicio](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

El mismo ejemplo verifica que un gestor obsoleto no pueda sobrescribir el punto de guardado SQLite actualizado por gestores independientes, incluso si sus escrituras restablecen los bytes originales. Se conservan la edición de trabajo local y la revisión persistente más reciente. [Diagrama de conflicto al guardar](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

Los adaptadores SQLite de JavaScript y Python guardan atómicamente el recibo de operación y la escritura condicional. Ambas pruebas comprueban reproducción exacta, rechazo de entradas distintas bajo un ID de operación ya confirmado y reversión si falla la creación del recibo. El ejemplo JavaScript descarta una respuesta ya confirmada y recupera la revisión original con una consulta de solo lectura. [Diagrama de confirmación de guardado](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

El ejemplo entre lenguajes lee los recibos creados por ambas implementaciones desde el mismo archivo SQLite y verifica su reproducción exacta en las dos direcciones sin avanzar la revisión de almacenamiento. [Diagrama entre lenguajes](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

Ambas implementaciones SQLite aceptan la identidad exacta retenida de los bytes para consultar un recibo. La prueba JavaScript detiene el gestor antes y después de confirmar el guardado de un Core independiente o un OSTFP con audio. Un proceso independiente lee el recibo original, distingue su ausencia de un guardado de bytes idénticos por otro escritor y vuelve a abrir el paquete actual con el WAV original. [Diagrama de guardado interrumpido](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

Con `--python` se prueba cada SDK por separado: escribe el diario del OSTFP con audio y se detiene. Los lectores independientes de JavaScript y Python coinciden en los ocho informes de recuperación, incluidos el recibo original y las identidades actuales del archivo y del WAV. [Ejercicio de recuperación](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

Ambas implementaciones reproducen expresamente la propuesta OSTFP conservada por separado. Los ejemplos cubren confirmación condicional, recibo existente, conflicto, ZIP ausente y otro ZIP válido. Ambas preservan el punto de guardado si faltan los bytes o no coinciden. Los cinco informes coinciden en las identidades del archivo y del WAV actuales. [Diagrama de reintento](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

Dos guardados registrados por separado pueden proponer los mismos bytes ZIP desde una revisión. En ambos órdenes de reintento solo se confirma la operación que guarda y la segunda entra en conflicto. La opción Python lo prueba tanto al confirmar como al perder la carrera. [Diagrama de reintento](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

El [borrador de extensiones DAW](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) define la importación de archivos, lectura de proyectos, sincronización de revisiones confirmadas y propuestas de edición opcionales para instrumentos, efectos y otras extensiones. El [ejemplo de lectura y sincronización](../../../../examples/sdk/daw-extensions/README.md) usa las API existentes de Project Sync y ventanas de letra de TypeScript para verificar vistas con permisos separados, confirmación y deshacer, respuestas obsoletas y revocación en un proceso. Quedan pendientes los enlaces específicos de VST3 y M4L y las transacciones de edición del anfitrión.

<a id="ostf-tools-project-sync"></a>
## Project Sync de OSTF Tools

La [especificación de Project Sync](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) define la actualización automática de instantáneas fuera de la ventana del Tool. TypeScript y Python ofrecen suscripciones acotadas en proceso, comprobaciones de revisión y un cliente Tool que rechaza respuestas tardías y oculta una vista invalidada. Dos instancias nativas de prueba en Windows verificaron notificación, captura de instantáneas y deshacer mediante el borrador de ABI. La integración en un DAW independiente sigue pendiente.

La prueba de Windows también verifica sustituir el permiso de lectura mientras el anfitrión tiene un aviso pendiente para la vinculación anterior. La fuente anterior rechaza la captura y la vista nueva sigue las revisiones de sección del proyecto nuevo. [Secuencia y prueba nativas](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

TypeScript/JavaScript y Python ofrecen una operación de anfitrión para sustituir una suscripción Project Sync activa. Los gestores externos pueden sustituir los manejadores de edición autorizados en la misma operación. Los ejemplos SQLite verifican la sustitución y el rechazo de lecturas, avisos y propuestas anteriores durante guardado, reapertura y deshacer. [Ejemplo de sustitución de permisos](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

La referencia IPC de JavaScript reasigna la suscripción mientras el proceso participante sigue conectado. Verifica que otros canales no puedan usar el reemplazo y que el cliente rechace una respuesta tardía del ámbito anterior después de deshacer. [Ejemplo de participantes independientes](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

La referencia Windows recibe una edición de escala mediante la interfaz común de propuestas VST3 y rechaza su reaplicación obsoleta. Dos componentes de prueba activos leen vistas de la edición Core guardada en SQLite y de su deshacer guardado. Un Tool conserva la nota elegida al reducir su permiso y el otro sigue la armonía guardada y su restauración. [Diagrama de edición guardada y deshacer](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

La misma prueba Windows usa un OSTFP con un WAV vinculado y Production Session. Coteja los hashes de Score y Production guardados, conserva el miembro de audio y los ajustes de producción y restaura el ZIP original al deshacer. Con el anfitrión Python opcional, ambos anfitriones obtienen la misma propuesta nativa, producen los mismos bytes de los miembros guardados y deshacen sus guardados SQLite separados. [Prueba con OSTFP](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

Ante una escritura SQLite concurrente, la referencia OSTFP comprueba que un guardado fallido, su reintento y un intento de guardar el deshacer local preserven el punto más reciente. Solo el rehacer y deshacer locales avanzan la revisión de Project Sync. Las comprobaciones de conflicto y aviso ejercitan el SDK JavaScript del anfitrión.

Los gestores externos de JavaScript y Python pueden cargar expresamente un artefacto almacenado y verificado en una revisión sin cambios pendientes. Los ejemplos SQLite comprueban rechazo si hay cambios sin guardar, recarga sin cambios de bytes idénticos, suscriptores intactos tras fallar la proyección y el siguiente guardado condicional contra la nueva base. [Ejemplo de recarga](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

La sesión de TypeScript/JavaScript comprueba la igualdad exacta del artefacto sin copiar ninguno de los archivos completos. Compara las instantáneas propias en tramos de hasta 64 KiB al recargar y para las ediciones que dejarían intacto el artefacto. Python compara directamente sus bytes inmutables.

Las referencias JavaScript y Python de OSTFP con audio arrastran la revisión SQLite de la recarga aceptada. Ambas prueban un guardado exitoso, una recarga de bytes idénticos con revisión más reciente y una escritura concurrente posterior. Los nombres y contenidos de los miembros ZIP coinciden entre implementaciones para los paquetes guardado, local sin guardar y concurrente. [Prueba de revisión de almacenamiento OSTFP](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

Ambas referencias recuperan por una conexión SQLite independiente el recibo del primer guardado tras recargar, después de que una confirmación posterior guarde otro título. Recuperar el recibo preserva el paquete más reciente y los suscriptores ven su título tras una recarga explícita. [Secuencia de recuperación del recibo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

Ambas referencias prueban el reintento tras fallar la proyección de la vista. La revisión del proyecto, la vista suscrita y el token de guardado condicional conservan la base anterior hasta que la recarga tenga éxito. [Prueba de revisión de almacenamiento de OSTFP](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

Ambas referencias verifican que guardar los mismos bytes con otro ID no confirma una operación que nunca llegó a SQLite. El reintento da conflicto y deshacer publica una revisión nueva del proyecto bajo la condición de recarga existente. [Secuencia de comprobación del recibo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

En ambas implementaciones, descartar y recargar con confirmación explícita del gestor puede sustituir la revisión sin guardar que se revisó. La referencia OSTFP con audio verifica que se mantienen las suscripciones, se limpia el historial y el siguiente guardado condicional usa el token resultante. [Ejemplo de descarte y recarga](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

La prueba VST3 de Windows usa instantáneas OSTFP acotadas antes y después de descartar y recargar. Ambas instancias rechazan respuestas obsoletas. Al sustituir el permiso de notas por el de secciones, el anfitrión descarta un aviso pendiente de la vinculación anterior y el cliente SDK rechaza la instantánea antigua. La suscripción al título sigue activa. La edición siguiente actualiza ambos Tools una vez y guardar no causa nuevas capturas. [Verificación nativa VST3](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

Al reabrir el OSTFP guardado, la referencia vuelve a vincular el Tool de secciones a una sesión nueva en revisión 1. Descarta el aviso pendiente de revisión 9 de la sesión anterior y el primer Tool conserva su conexión original. [Verificación nativa VST3](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

El anfitrión C++ de referencia usa un enrutador de avisos por Tool. Rechaza tokens de otro Tool, conserva el token de vinculación anterior si se deniega un cambio y descarta avisos de vinculaciones retiradas. [Componente auxiliar del anfitrión](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

La prueba Windows incorpora un tercer Tool en otra sesión OSTFP. Ambas sesiones rechazan avisos del otro proyecto. Cada Tool vuelve a capturar su vista solo tras un aviso para su propia vinculación. [Prueba con proyectos separados](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Ambas sesiones OSTFP generan dos revisiones de edición. La prueba Windows mezcla avisos nuevos, antiguos, duplicados, ajenos y retirados, y verifica una sola captura de la última revisión de cada Tool. El cliente JavaScript rechaza instantáneas obsoletas o ajenas mientras espera esa revisión. [Prueba con avisos mezclados](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

En Windows se mantiene una fuente en revisión 2 mientras su Tool solicita la 3. El otro Tool puede actualizarse. Al alcanzar la revisión 3, el Tool de la fuente retrasada la lee sin otro aviso para esa revisión. [Prueba de fuente con retraso](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

La sonda nativa se desvincula mientras espera la revisión 4 y vincula el mismo Tool a una suscripción de título nueva en revisión 1. La fuente anterior no puede entregar una captura nueva y el cliente SDK rechaza una vista tardía de la sesión retirada. [Prueba de reconexión con lectura pendiente](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

El Tool nativo recibe también la primera edición de la suscripción nueva y captura su revisión 2 una sola vez. Un aviso tardío de la sesión anterior y otro duplicado de la revisión nueva no añaden capturas. [Primera edición tras reconectar](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

La sonda de Windows obtiene propuestas de escala idénticas del mismo Tool antes y después de sustituir el permiso en la revisión 1 del proyecto. Rechazar una propuesta de la suscripción revocada mantiene el almacenamiento y los avisos. El anfitrión acepta y guarda la propuesta nueva y conserva el WAV y el punto de guardado original. [Propuesta tras reconectar](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

Ambas implementaciones procesan propuestas idénticas de vinculaciones nativas retiradas, de solo lectura y editables. La propuesta de solo lectura no se aplica antes ni después de sustituir el permiso. Solo se guarda la obtenida con la suscripción editable. Ambas rechazan la repetición, coinciden en cada miembro OSTFP guardado y restauran el ZIP original al guardar el deshacer. [Comprobación de deshacer y repetición](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

Ambas implementaciones rechazan una propuesta pendiente si una edición del título en el anfitrión avanza la revisión bajo la misma suscripción editable. Una solicitud VST3 para la partitura actual produce los mismos bytes de propuesta. Aplicar esa respuesta nueva conserva el título guardado. Dos operaciones de deshacer guardadas restauran primero el ZIP con solo el título cambiado y luego el ZIP original.

Tras restaurar el ZIP original exacto, la propuesta de revisión 1 que nunca se aplicó sigue obsoleta. Ambas implementaciones restauran los dos puntos mediante rehacer y verifican las vistas acotadas del título y de la armonía, así como los bytes guardados exactos.

Un escritor SQLite independiente gana un guardado mientras la escala recuperada mediante rehacer aún no está guardada. Ambos anfitriones rechazan el guardado y su reintento, conservan los bytes y vistas locales y cotejan todos los miembros del OSTFP ganador. [Diagrama de conflicto tras rehacer](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

El descarte y recarga confirmados adoptan el token de almacenamiento ganador, conservan las suscripciones y limpian el historial anterior. Una propuesta nativa nueva se guarda en ambas implementaciones y el deshacer guardado restaura byte por byte el ZIP ganador.

Dos instancias VST3 de prueba en Windows reproducen por separado los avisos y vistas acotadas de los anfitriones JavaScript y Python. Las 44 etapas coinciden entre SDK. Cada instancia obtiene una vista por edición confirmada, recarga, deshacer o rehacer. Las operaciones rechazadas y los guardados no requieren capturas.

Otra reproducción entrega el aviso de la edición de escala antes del aviso pendiente de recarga y repite ambos. Cada instancia obtiene su vista de revisión 11 una sola vez y omite la revisión intermedia.

Si solo va retrasada la vista de armonía, el Tool de título obtiene igualmente la revisión 11. El Tool de armonía mantiene pendiente la revisión 11 pese a un aviso anterior y la captura una vez cuando su fuente se pone al día, sin un aviso adicional.

La prueba nativa también revoca la vinculación de armonía pendiente. Ambos anfitriones emiten un permiso de secciones sustitutivo en la misma revisión y deniegan lecturas con el permiso retirado. El Tool nativo lee la vista registrada de secciones al vincularse y tras deshacer. El Tool de título existente sigue el proyecto con su permiso original.

Al recuperarse de un conflicto, ambos ejemplos rechazan una propuesta de escala VST3 sin confirmar cuando el permiso de edición se sustituye por lectura de secciones en la misma revisión. Nunca se llama al manejador anterior. Los anfitriones conservan los artefactos de trabajo y guardados y no emiten avisos.

Si un ámbito de lectura desconocido impide la sustitución, ambos ejemplos conservan el permiso original. La edición VST3 pendiente se guarda una sola vez con ese permiso, se rechaza el duplicado y deshacer restaura el OSTFP guardado exactamente.

La reproducción nativa conserva las vinculaciones de Tool tras rechazar el cambio de ámbito. Obtiene una vista en la siguiente edición confirmada y otra al deshacer. El cambio rechazado y los dos guardados no generan capturas.

Si el aviso de deshacer de revisión 14 llega antes del aviso de edición de revisión 13, los Tools capturan la revisión 14 una vez, aunque la vista coincida con la de revisión 12. Los avisos tardíos de revisión 13 no añaden capturas.

Los Tools de Windows rechazan tanto la instantánea tardía de revisión 13 como una respuesta etiquetada con revisión 13 que contenga los datos restaurados. El mínimo exigido sigue en 14 hasta recibir una instantánea autorizada y etiquetada correctamente.

Los clientes SDK JavaScript y Python aplican directamente las mismas comprobaciones de respuestas obsoletas a título, armonía y secciones. También rechazan una respuesta de revisión 14 de otra suscripción. La actualización queda resuelta al aceptar su propia vista de revisión 14.

Ambos anfitriones rechazan una propuesta VST3 de revisión 12 nunca aplicada después de que deshacer restaure exactamente el mismo OSTFP en revisión 14. Una propuesta nueva con el mismo permiso se guarda en revisión 15 y un deshacer posterior restaura el ZIP externo exactamente.

Si al preparar la edición falta una vista obligatoria, ambos anfitriones preservan el proyecto, el paquete almacenado y todas las vistas actuales. El mismo ID de propuesta y revisión base se confirma una sola vez al reintentar con todas las vistas disponibles.

La reproducción nativa no captura una vista al fallar la proyección ni en ninguno de los dos guardados. Ambos Tools capturan una vez al confirmar la edición en revisión 15 y otra al deshacer en revisión 16.

Antes de publicar el candidato preparado para el reintento, JavaScript comprueba una edición asíncrona en curso y Python la reentrada en el manejador síncrono. La lectura devuelve solo la revisión confirmada. Otra edición, guardado, sustitución de permisos y deshacer se rechazan hasta completar la publicación.

Ambos anfitriones también prueban fallos de proyección de vista al deshacer y rehacer. La operación fallida conserva historial, vistas y almacenamiento. Cada reintento guarda el paquete anterior exacto correspondiente. [Publicación de vistas y reintento](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated)

La prueba Windows verifica que ninguna de las dos restauraciones fallidas ni su guardado provoquen capturas. Cada Tool obtiene una vista al tener éxito los reintentos de deshacer y rehacer y en el deshacer posterior.

Los dos anfitriones conservan el rehacer pendiente de la escala tras un fallo al editar velocidad por VST3. Una edición de velocidad exitosa desde el mismo ZIP restaurado elimina el historial anterior de rehacer. En ambos anfitriones se guarda el cambio, se conserva el WAV y se puede deshacer.

En las nueve etapas de la nueva rama de historial, un Tool nativo lee el título y el otro la nota elegida. La edición fallida, el rehacer rechazado y el guardado no causan lecturas. La vista de nota muestra velocidad 90 en la revisión 21 y 100 al deshacer en la 22.

Un anfitrión Node independiente abre directamente desde SQLite la edición de velocidad guardada. Verifica la identidad del paquete y del WAV resuelto, inicia ambas vistas en revisión 1 y rechaza solicitudes de lectura y avisos de las suscripciones del anfitrión que guardó.

Los dos SDK también reabren en procesos independientes la edición de velocidad guardada por el otro. El título, la nota elegida, las identidades del ZIP y el WAV y la revisión guardada de SQLite coinciden en ambos traspasos.

La sonda Windows reproduce las dos vistas independientes de lectura en revisión 1. En cada vinculación nueva descarta un aviso pendiente de revisión 21 tanto antes como después de la primera captura.

Cada anfitrión reabierto edita después el título localmente en revisión 2. Cambia la vista del título, la nota conserva la velocidad 90 y el WAV y el punto SQLite guardado no cambian. Los Tools nativos capturan la revisión 2 una vez cada uno en la nueva vinculación.

En otra ruta, el anfitrión reabierto guarda el título condicionalmente contra el punto de velocidad. Ambos anfitriones originales rechazan un guardado obsoleto después de un deshacer local. Un lector independiente confirma el título, la nota guardada y el WAV intacto.

Los anfitriones originales descartan expresamente el deshacer sin guardar, conservan las dos suscripciones acotadas y adoptan la nueva revisión de almacenamiento. Una edición posterior del título se guarda contra esa revisión en ambos SDK. Lecturas independientes y comparaciones de miembros confirman el título, la velocidad y el WAV tras reanudar.

La reproducción Windows cubre la recuperación del anfitrión original. Los Tools conservan sus vistas locales durante los intentos rechazados de guardar y recargar. Cada Tool captura una vez el título y la nota adoptados en revisión 25 y una vez la edición posterior en revisión 26.

El anfitrión reabierto registra su recibo de guardado en SQLite. Tras otro guardado, un lector independiente recupera el recibo anterior con la revisión esperada original, el ID de operación y la identidad exacta del paquete. El OSTFP más reciente y la consulta que usa sus bytes se comprueban por separado.

El traspaso registra además la identidad propuesta antes de escribir. Ambos escritores confirman y salen sin responder al guardado. El anfitrión original recupera el recibo con la identidad preparada, sin otra solicitud de guardado, y puede seguir editando.

Si esos escritores salen antes de escribir en SQLite, la consulta no encuentra recibo y se conservan los bytes y la revisión del punto original. Un reintento explícito puede confirmarse contra esa revisión. Ambos SDK verifican que otro escritor puede guardar el mismo OSTFP con otro ID de operación. La operación interrumpida sigue sin recibo y reintentar con la revisión anterior produce conflicto.

La referencia OSTFP en Windows mantiene abierta una transacción de lectura mientras el escritor de cada SDK llega al bloqueo de commit de SQLite. El lector existente ve el OSTFP anterior y ningún recibo nuevo. Las lecturas nuevas confirman el paquete nuevo y su recibo tras el commit, o el paquete original sin recibo nuevo tras el tiempo de espera y la reversión.

En otra base SQLite en modo WAL, los escritores de ambos SDK confirman mientras sigue abierta una lectura anterior. Una conexión nueva ve el OSTFP confirmado exacto y el recibo correspondiente. El lector existente ve ambos al terminar su transacción anterior.

La prueba nativa de Project Sync en Windows también pasó con paquetes npm y wheel de Ubuntu CI instalados de forma independiente. El consumidor aislado reprodujo lecturas VST3 acotadas, avisos y propuestas obsoletos, reconexión, recuperación de recibos y deshacer y rehacer guardados exactos en Core independiente y OSTFP con audio. Ambas implementaciones reabrieron los puntos WAL y conservaron el audio. Un informe Windows CI descargado por separado pasó nueve etapas y la verificación de exportaciones en un consumidor Windows. Rechazó un commit de origen sustituido y un cambio de un byte en la exportación reabierta. [Paquetes instalados](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [Informe de reproducción nativa](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

Un fallo inducido al insertar el recibo en modo WAL revierte también la actualización del punto de guardado. Los lectores existentes y nuevos ven exactamente el OSTFP anterior y ningún recibo nuevo. Retirar el fallo y repetir el mismo guardado avanza una sola revisión en cada SDK.

Las cuatro ediciones documentan la recuperación de solo lectura por ID de operación y las diferencias verificadas de visibilidad para lectores entre el diario de reversión predeterminado y WAL. [Recibos de guardado y aislamiento de SQLite](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [Reapertura del anfitrión Project Sync y guardados concurrentes](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening)

Las cuatro ediciones también cubren la restauración en instancias nuevas de VST3 y CLAP, la sustitución de solo el estado VST3 en un OSTFP compartido y la conservación del punto ganador cuando un deshacer antiguo entra en conflicto con un guardado concurrente. [Guía de estado nativo](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

El cliente Python de referencia en proceso descubre y edita la ganancia de VST3 y CLAP en Windows con los mismos métodos acotados. El anfitrión confirma la propuesta y comprueba la revisión revisada al deshacer. El cliente original conectado recupera el resultado de Apply sin escribir ni pedir confirmación de nuevo. El transporte externo y la recuperación tras reiniciar quedan pendientes en esta prueba. [Cliente de referencia con confirmación del anfitrión](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Un proceso hijo gestionado por el anfitrión usa las mismas operaciones por canales binarios locales acotados. Windows prueba Python y Node.js en la misma sesión nativa VST3 y CLAP. Node.js prepara propuestas y analiza catálogos con el SDK TypeScript. Las pruebas cubren deshacer exacto, aislamiento de recibos, rechazo de confirmaciones aportadas por el cliente y cierre del proceso durante la aprobación. El transporte en red y la adopción por DAW independientes quedan pendientes. [Reproducción por canal local](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

El método `describe` del canal de referencia informa del límite de trama, los JSON Schemas de solicitudes y la negociación de propuestas independientemente de los permisos del cliente. En Windows, el cliente de solo lectura descubre Apply, pero el anfitrión deniega la edición antes de solicitar confirmación. [Descubrimiento del protocolo](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Un adaptador opcional MCP por entrada y salida estándar usa los mismos esquemas de entrada y comprobaciones para el cliente autorizado por el anfitrión. Un cliente JSON-RPC independiente verificó ambos módulos nativos de Windows, confirmación por el anfitrión, recibos estructurados, deshacer y denegación en solo lectura. Quedan pendientes DAW de producción e integración con agentes alojados. [Reproducción de referencia MCP](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

La prueba de ciclo MCP en Windows comprueba cancelación y desconexión antes de escribir, recuperación del recibo al cancelar la respuesta de una edición confirmada y solicitudes Apply superpuestas con los mismos ID y bytes. La referencia evita escrituras nativas y respuestas MCP duplicadas. [Reproducción de cancelación](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

El anfitrión consumidor puede aportar un ejecutor en el hilo de control para la referencia MCP. Las pruebas Windows verifican que lecturas y escrituras nativas, confirmación y cierre de conexión ocurren en ese hilo. Los mismos casos de ciclo pasan con el trabajador predeterminado. [Prueba del ciclo en el hilo de control](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

La prueba MCP de guardado en Windows ejercita ese ejecutor con el almacenamiento de puntos OSTFP. La cancelación observada antes del guardado condicional revierte cambios nativos preparados y, tras confirmar, deja recuperable el resultado de Apply. Los dos modos de diario SQLite reabren el mismo estado nativo y permiten deshacer restaurando exactamente el archivo. [Reproducción de guardado por MCP](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Los clientes locales y MCP también pueden adjuntar un ID de operación y una revisión esperada a deshacer. Tras cancelar la respuesta de un deshacer confirmado, consultar el recibo o repetir la solicitud idéntica recupera el resultado anterior y conserva una edición guardada más tarde. Ese resultado se limita a la conexión original activa. [Reproducción de recibos de deshacer](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

El trabajo macOS `tools-au-reference` verificó el descubrimiento del catálogo, una edición de volumen al 25 %, la reaplicación explícita de ese valor en un Apple Multichannel Mixer nuevo y deshacer por el anfitrión común. Mono Float32 sin conexión a 48 kHz confirmó que la salida editada y reproducida coincide y que deshacer restaura las muestras originales. Cargar solo la lista nativa de propiedades dejó ese mezclador al 100 %. Quedan pendientes AU de terceros y automatización temporizada. [Procedimiento de referencia AU](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [Trabajo de audio en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

La referencia AU también guarda la ganancia del 25 % como un punto de paso normalizado de dispositivo Production en Source Tick 0. La reproducción de macOS restaura las muestras esperadas desde el OSTFP reabierto y rechaza discrepancias de producto o parámetro acotado. Esto cubre el punto inicial; la automatización AU temporizada queda pendiente. [Trabajo OSTFP en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

El lector original sigue abierto durante una segunda edición confirmada del título. Una conexión SDK nueva verifica ambos recibos con sus identidades exactas y lee el OSTFP más reciente. Rechaza cada consulta de recibo que use la identidad del otro paquete.

En el caso WAL separado de deshacer, cada anfitrión reabierto restaura sus vistas de título y nota y guarda un OSTFP idéntico byte a byte al punto anterior. El primer guardado y el deshacer guardado tienen ID de operación y revisiones de almacenamiento distintos. Una escritura condicional contra la revisión anterior entra en conflicto aunque sus bytes OSTFP coincidan con el archivo actual.

Los anfitriones reabiertos rehacen la edición del título, actualizan las vistas de título y nota del SDK y guardan una copia exacta del segundo ZIP bajo un cuarto ID. Los cuatro recibos siguen disponibles. Una escritura condicional que usa la segunda revisión sigue en conflicto después de rehacer.

La prueba VST3 de Windows reproduce las siete etapas registradas de la ejecución WAL de cada SDK en los Tools de título y nota. Cada Tool captura una vez al abrir, editar, deshacer y rehacer. Los tres guardados no provocan capturas adicionales. [Diagramas de guardado WAL y notificación de Tool](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo)

La prueba de avisos tardíos retiene el aviso de deshacer mientras avanzan las fuentes. Ambos Tools conservan sus vistas de revisión 2 hasta que llega rehacer, capturan la revisión 4 una vez y la mantienen al recibir deshacer demorado y rehacer duplicado.

Otra prueba WAL mantiene solo la fuente de notas en revisión 3 tras rehacer. El Tool de título lee inmediatamente la revisión 4. El Tool de notas mantiene pendiente su petición de revisión 4 y captura una vez al ponerse al día su fuente, sin otro aviso.

La prueba también devuelve una vista de nota etiquetada como revisión 3 con los bytes exactos esperados en revisión 4. El Tool rechaza la vista, mantiene pendiente la petición de revisión 4 y solo acepta la respuesta etiquetada correctamente. El Tool de título no vuelve a capturar.

Ambos SDK sustituyen la suscripción de notas por un ámbito de solo altura en revisión 4. En Windows la lectura de notas más amplia sigue pendiente cuando se vincula la fuente de alturas. La fuente retirada no recibe nuevas solicitudes y el Tool de título conserva su vista de revisión 4 sin volver a capturar.

El permiso de título existente permite publicar y guardar un título nuevo en revisión 5. Los Tools nativos de título y solo altura leen una vez la nueva revisión. El guardado genera el recibo correspondiente sin más capturas ni solicitudes a la fuente retirada.

Ambos anfitriones SDK deniegan primero la misma propuesta de título presentada con el permiso retirado de nota completa y con el de solo lectura de altura. No se llama al manejador de edición ni cambian la revisión, las vistas, el punto de guardado o el recibo. Enviarla después con el permiso de título existente confirma una sola vez.

Las cuatro ediciones cubren los avisos tardíos de deshacer en WAL, la sustitución de una lectura pendiente de notas por una suscripción de solo altura y el rechazo de un permiso retirado tras reabrir. [Reproducción de avisos y permisos con WAL](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [Diagrama de cambio de ámbito y conflicto al guardar](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening)

Las cuatro ediciones de Project Sync incluyen comandos de guardado de ediciones, el traspaso de notas a solo altura y los 36 diagramas originales. Windows verificó primero la ruta Core independiente y luego la de OSTFP con ambos SDK hasta la edición de velocidad posterior a rehacer. [Edición de notas y vistas de solo altura](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views)

Tras guardar, ambos anfitriones repiten esa propuesta con el permiso de título autorizado y la revisión actual. Devuelven `SDK.IDEMPOTENCY_CONFLICT` y conservan el recibo nuevo, el OSTFP exacto y las vistas acotadas. La prueba VST3 no obtiene ninguna vista adicional.

El mismo permiso de título permite aplicar otro título con un ID de propuesta nuevo. Ambos SDK guardan la revisión 6, conservan el recibo anterior y devuelven otro para el OSTFP exacto. Las dos vistas activas VST3 se actualizan una vez al editar y siguen en caché al guardar.

Un proceso independiente con el otro SDK reabre el punto WAL, verifica el OSTFP, el WAV y los dos recibos de título, y abre suscripciones de título y solo altura en revisión 1. Rechaza avisos e ID de lectura anteriores. La prueba nativa descarta avisos de la vinculación anterior antes y después de una captura por Tool nuevo.

El anfitrión reabierto rechaza el permiso de título anterior aunque la propuesta indique la revisión actual. La misma propuesta con el permiso nuevo se aplica una vez en revisión 2 y se guarda contra la revisión de almacenamiento reabierta. Las dos vistas nativas nuevas capturan una vez al editar. Ni la denegación ni el guardado añaden capturas.

Otro proceso gana un guardado WAL concurrente mientras el anfitrión reabierto tiene un título sin guardar. Ambos SDK conservan la edición local y el permiso de solo altura cuando hay conflicto. Los Tools nativos capturan durante la edición local y el descarte con recarga explícitos, sin añadir capturas al denegar el guardado.

Los anfitriones publican otra edición de título con el permiso existente y guardan contra la revisión adoptada al recargar. El WAV exacto y la vista de solo altura siguen intactos. Se pueden leer los recibos del guardado reanudado y del concurrente, y no existe recibo para el guardado denegado.

La referencia induce un fallo de inserción del recibo y revierte así la primera escritura reanudada. La edición activa y el punto adoptado siguen intactos. Un reintento explícito con el mismo ID guarda una sola vez y ninguno de los intentos genera una captura nativa.

En otro punto WAL, un guardado independiente avanza la revisión entre la reversión y el reintento. Ambos SDK rechazan el reintento obsoleto, mantienen las vistas activas de título y solo altura y preservan el OSTFP y el recibo concurrentes. La operación original no tiene recibo.

Ambos anfitriones descartan expresamente el borrador obsoleto, recargan el OSTFP que se guardó entretanto y guardan una edición nueva contra su revisión. Los Tools nativos leen una vez cada vista autorizada al recargar y al editar, sin captura extra al guardar.

Deshacer la edición nueva restaura byte por byte el OSTFP intermedio y lo guarda con otro recibo. El recibo original sigue disponible. Una escritura basada en la revisión anterior entra en conflicto aunque coincidan los bytes. Los Tools nativos leen una vez al deshacer y mantienen la caché al guardar.

Guardar rehacer restaura el ZIP de la edición posterior a la recuperación con una revisión nueva. Los dos recibos del mismo ZIP siguen siendo válidos. Una escritura condicional con la revisión anterior de la edición original entra en conflicto aunque coincidan sus bytes. Windows registra una captura por Tool al rehacer y ninguna al guardar.

Ambos anfitriones SDK usan un permiso nuevo de edición de notas después de rehacer. Verifican la velocidad cambiada en la vista completa, la misma altura en la vista de solo altura y bytes OSTFP guardados idénticos. Se preservan el WAV exacto y las vinculaciones válidas de Score. La prueba Windows comprueba una actualización al editar y ninguna al guardar.

Enviar primero la misma propuesta con el permiso de solo altura no invoca el manejador, preserva el punto de guardado y no crea recibo. La prueba Windows no registra una captura extra al denegar. El editor autorizado todavía puede aplicar y guardar esa propuesta.

Cada SDK abre de forma independiente el punto de velocidad guardado por el otro. Las suscripciones nuevas de título, solo altura y nota comienzan en revisión 1 y rechazan avisos e ID de lectura de la sesión que guardó. El lector verifica la nota guardada, el WAV exacto y los recibos de guardado de rehacer y velocidad.

La sonda VST3 de referencia en Windows también reproduce las vistas reabiertas de notas y solo altura. Ambas instancias capturan una vez en revisión 1 y rechazan avisos tardíos de revisión 10 de las vinculaciones anteriores.

El Tool nuevo de solo altura captura mientras la instantánea de notas no está disponible. El Tool de notas sigue solicitando la revisión 1 y captura una vez al actualizar cuando su instantánea ya está disponible.

El anfitrión reabierto guarda un título con el permiso nuevo. Ambos SDK generan el mismo OSTFP y conservan la velocidad y el audio. Cada Tool VST3 captura la revisión 2 una vez pese al aviso duplicado. Se pueden leer tanto el recibo nuevo como el anterior de velocidad.

Los mismos anfitriones guardan el deshacer y restauran byte por byte el OSTFP de la edición de velocidad. Los recibos de velocidad original y de deshacer apuntan a los mismos bytes con revisiones de almacenamiento distintas. Cada Tool VST3 captura una vez en revisión 3 del proyecto y mantiene la caché al guardar.

Guardar rehacer restaura el ZIP con el título editado mediante un recibo distinto. Una escritura condicional con la revisión anterior del mismo título entra en conflicto y no crea recibo. Los dos Tools VST3 de Windows leen una vez en revisión 4 y mantienen la caché al guardar.

VST3 en Windows devuelve una propuesta nueva de velocidad tras rehacer, tanto al cargar directamente como en la prueba conectada. Node y Python la rechazan con el permiso de solo altura y guardan el mismo OSTFP editado con el permiso de notas. Solo la vista de notas muestra velocidad 65. Se conservan el WAV original y los recibos anteriores.

El verificador externo de Project Sync valida la traza observada del DAW por separado del verificador de Editing Profile. Su adaptador cubre dos suscripciones activas, cambio de ámbito, repetición de la vinculación antigua, guardado, deshacer, rehacer y reapertura. Comprueba Score, WAV vinculado y hashes de Manifest y Production en ambas exportaciones. Hay pruebas de regresión con adaptador simulado. Falta ejecutarlo en un DAW independiente. [Verificador externo](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

El verificador retiene las exportaciones exactas y las comprueba sin conexión contra el informe y la prueba de referencia. En Windows, las pruebas con adaptador simulado rechazan un hash de exportación alterado, un WAV vinculado modificado aunque se actualice su hash en el informe y una traza distinta de la copia incorporada. La aprobación sin conexión verifica los artefactos entregados; declarar compatibilidad con un DAW de terceros exige la ejecución y los registros originales. [Procedimiento de verificación sin conexión](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

El anfitrión SDK de referencia en Windows completó el escenario del verificador externo con una propuesta de velocidad real de Editing Profile VST3, dos clientes TypeScript Project Sync y persistencia SQLite. Pasaron las nueve etapas observadas y se revalidaron sin conexión ambas exportaciones OSTFP reales. Es evidencia de referencia y todavía falta una ejecución en un DAW independiente. [Anfitrión de referencia para evidencias](../../../../examples/sdk/tools-editing/project-sync-evidence-host.mjs)

CI de Windows compila el módulo Editing Profile y publica el informe y las exportaciones de Project Sync para comprobarlos sin conexión en Linux. El adaptador de referencia reabre SQLite en otro proceso al terminar el editor. La captura y reproducción en CI verificaron suscripciones nuevas, exportaciones OSTFP guardadas y reabiertas idénticas byte por byte e identidades del commit de origen y del verificador. [Reproducción en GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/job/145958325014)

La traza de Project Sync versión 4 comprueba que una suscripción de edición de la instancia cerrada no pueda editar la instancia reabierta. Ambas sesiones comienzan en la revisión 1. El anfitrión de referencia en Windows rechazó una propuesta con el valor actual de la nota guardada y un identificador de propuesta nuevo, preservó el punto de guardado de SQLite y la partitura visible, y no emitió notificaciones ni lecturas nuevas. La captura y la verificación sin conexión pasaron localmente. Queda pendiente probar una DAW independiente. [Procedimiento de aislamiento al volver a abrir](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

La traza de versión 5 vincula el hash de cada OSTFP exportado con la revisión de almacenamiento que leyó el adaptador. Comprueba que los puntos de guardado de Guardar, Deshacer y Rehacer sean distintos. También detecta cambios de revisión tras rechazar una propuesta obsoleta, no autorizada o de una suscripción retirada, incluso si el archivo conserva los mismos bytes. El anfitrión de referencia en Windows leyó las revisiones de SQLite. El verificador también acepta identificadores opacos de otros adaptadores de almacenamiento. [Procedimiento de verificación de revisiones almacenadas](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Dos escritores independientes anuncian su disponibilidad y envían el mismo ID de operación, revisión esperada y bytes OSTFP. La revisión avanza una vez y ambos reciben la misma revisión guardada. Reusar el ID con otros bytes OSTFP válidos devuelve `SDK.IDEMPOTENCY_CONFLICT` en ambos SDK y preserva el punto y su recibo.

Si los escritores preparados envían bytes OSTFP distintos bajo un ID nuevo compartido, exactamente un guardado avanza la revisión. El otro falla con el mismo diagnóstico. También falla consultar el recibo con los bytes rechazados y el ZIP guardado coincide byte por byte con la solicitud ganadora.

Las cuatro ediciones cubren reintento tras reversión WAL, deshacer y rehacer guardados exactos y los dos casos de ID de operación concurrentes. [Guía de guardados concurrentes](../examples/sdk/tools-editing/README.md#resolve-concurrent-saves-using-the-same-operation-id)

El ejemplo IPC local de Node.js verifica que los clientes independientes de edición y efecto rechazan vistas antiguas y conservan sus ámbitos de lectura. Tras el guardado condicional, un gestor nuevo reabre el OSTFP exacto con audio y crea suscripciones nuevas. [Ejemplo de participantes independientes](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

El ejercicio opcional entre lenguajes abre en Python el punto de JavaScript. Un guardado concurrente de JavaScript impide que Python guarde desde una revisión obsoleta. Python descarta y recarga tras la aprobación del gestor y guarda contra la revisión de almacenamiento nueva. Un gestor JavaScript nuevo comprueba los tres recibos confirmados, la ausencia de recibo para el guardado denegado, vistas de título y tiempo y las identidades del archivo y del WAV resuelto. [Traspaso entre lenguajes](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

<a id="ostf-tools-editing-profile"></a>
## Perfil de edición de OSTF Tools

El SDK en desarrollo ofrece la misma revisión de dependencias para solicitudes de velocidad, escala y división de notas. Los hosts de referencia comprueban el OSTFP capturado antes de contactar con la herramienta. Para la división, también comprueban el origen con una propuesta vacía en memoria. La verificación en DAW independientes se registra por separado.

La [especificación de interoperabilidad de edición](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) define operaciones requeridas del DAW y equivalencia musical guardada. La referencia ejecuta el mismo Tool en anfitriones JavaScript y Python sobre Core independiente y OSTFP con solo Score. En Windows también usa VST3 nativo y prueba confirmación SQLite con control de revisión, reapertura y deshacer en Python. La prueba de adaptador externo valida la interfaz con una conexión local de referencia. Un DAW de terceros debe ejecutar los mismos casos con sus operaciones reales de guardado y deshacer.

El borrador de descubrimiento independiente de VST3 cuenta con pruebas de rutas de búsqueda, descriptores, preparación de la instalación y autorización local. La prueba del adaptador por tramas incluye rechazos de inicio y edición, conflictos de guardado y deshacer, y reinicio con el mismo almacén SQLite. Una DAW independiente aún debe probar su búsqueda, su inicio de herramientas y sus transacciones reales. [Evidencia de integración con la DAW](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

Los adaptadores de referencia de JavaScript y Python que tramitan una propuesta exigen que la herramienta finalice correctamente antes de usar su respuesta. La herramienta puede declarar durante la inicialización que confirma el cierre. Las herramientas anteriores siguen cerrándose al final de la entrada. Las pruebas de Windows cubren tramas de propuesta interrumpidas, fallos del proceso hijo, rechazo del cierre, identificadores de respuesta que no coinciden y vencimiento del plazo. Estos fallos conservan el proyecto independiente o el punto de control OSTFP existente y no generan artefactos de previsualización, guardado ni de deshacer. [Ejemplo del adaptador con tramas](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

El verificador de arranque externo puede conservar y verificar el intercambio de cierre del lado de la herramienta para ambos formatos. El caso correcto comprueba la edición guardada y la acción de deshacer. Los casos de ID incorrecto y rechazo comprueban que se conserva el estado original, incluido el punto de control si se solicita verificar SQLite. [Captura y verificación posterior](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="track-freeze"></a>
## Congelación de pistas

El [borrador de congelación de pistas](../spec/6.0/TRACK_FREEZE_DRAFT.md) define inspección de estado, congelación, descongelación y reproducción de render. TypeScript/JavaScript y Python inspeccionan declaraciones, verifican el PCM WAVE vinculado y preparan ZIP completos. Ambos anfitriones prueban guardado SQLite condicional, reapertura y deshacer, con un guardado concurrente del mezclador. Una prueba de región única verifica la muestra PCM prefader elegida. La prueba MIDI comprueba el cambio de instrumento e inserto y mide los envíos pre y posfader. Ambos SDK informan el punto de toma guardado de cada envío mediante la inspección de reproducción. El renderizado nativo y la reproducción en dispositivos de audio corresponden al anfitrión. [Prueba de señal MIDI](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

El verificador de capturas sin conexión comprueba seis archivos guardados y 24 WAV para MIDI o una sola región de audio nativa. El perfil de audio resuelve el WAV vinculado original y comprueba desplazamiento de origen, colocación y silencio fuera de la región independientemente de la captura del anfitrión. Las pruebas sintéticas cubren evidencia válida, archivos obsoletos modificados, tomas de envío incorrectas, reproducción doble, desplazamientos incorrectos y cambios de región al descongelar. Faltan capturas de DAW independientes. [Procedimiento de captura de DAW](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

Antes de preparar la congelación o descongelación, ambos SDK verifican las ventanas de fotogramas y fundidos declarados en las regiones originales, así como los vínculos de medios. Para PCM WAVE entero reconocido, cotejan los fotogramas, frecuencia de muestreo y canales reales con los metadatos guardados. El inspector común acepta PCM estándar y WAVE_FORMAT_EXTENSIBLE de subtipo PCM entero con igual profundidad válida y de contenedor y uno o dos canales. [Restricciones de preparación](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

Las posiciones Portable DSP activas del canal de destino se comprueban por mapeo del grafo y vínculos de medios requeridos. La automatización booleana del dispositivo interviene en esa comprobación y en la del estado nativo a lo largo del render al congelar o de la línea de tiempo activa al descongelar. La preparación actualiza la referencia fijada de Portable DSP en Production y su huella de Manifest y conserva los bytes del grafo y los recursos. [Ejemplo de dependencias de Portable DSP](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

Las cuatro ediciones cubren declaraciones, inspección del render vinculado, preparación, reemplazo, descongelación, guardado y deshacer de referencia, enrutamiento MIDI y los cuatro perfiles de captura de DAW. Los 28 diagramas y bloques de código coinciden con el original. La verificación local abarcó 360,000 fotogramas PCM y 29 pruebas de regresión con capturas sintéticas. [Guía en japonés](../examples/sdk/track-freeze/README.md)

Los anfitriones de referencia JavaScript y Python rechazan la edición de automatización del dispositivo original durante la congelación. También demuestran que se puede descongelar y editar el origen en una sola revisión guardada con deshacer y rehacer. Los manejadores del anfitrión aplican esta regla. [Prueba de edición durante la congelación](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

El perfil opcional de captura sin conexión verifica las mismas ediciones con 11 checkpoints OSTFP, 44 WAV PCM y un registro de revisiones. El perfil básico de seis checkpoints sigue disponible. Queda pendiente la captura en una DAW independiente. [Captura ampliada de DAW](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

El verificador puede ejecutar un adaptador de DAW con un caso legible por máquina para cualquiera de las dos versiones de captura y validar su salida. Las pruebas de subprocesos usan archivos simulados. [Ejecución del adaptador y campos del caso](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

Ambos SDK preparan un candidato que reemplaza explícitamente una congelación guardada con un WAVE recién renderizado por el anfitrión. Conserva el WAVE anterior, las demás congelaciones y las ediciones del mezclador. [Preparación del reemplazo](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

Los anfitriones de referencia Node.js y Python comparan guardados de rerenderizado en conflicto y rechazan una huella anterior tras recargar. Verifican el WAV seleccionado después del guardado y comprueban la restauración exacta con deshacer y rehacer. [Reemplazo y deshacer en el anfitrión de referencia](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

El perfil opcional de captura de rerenderizado verifica la misma secuencia con 12 checkpoints OSTFP, 48 WAV y las revisiones registradas. Los perfiles existentes siguen disponibles. [Procedimiento de captura de rerenderizado](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

Ambos SDK pueden validar y eliminar todos los registros de congelación guardados en un solo candidato. La operación conserva los recursos renderizados, sus vínculos y la configuración del mezclador. Si faltan entradas en vivo, falla la operación completa. [Descongelación de todas las pistas](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

Ambos anfitriones de referencia verifican un guardado condicional y una operación de deshacer en un proyecto con pistas MIDI y de audio congeladas. Un guardado del mezclador en conflicto conserva ambas congelaciones. Tras un reintento exitoso, el lector de paquetes publicado vuelve a abrir el proyecto. [Guardado y deshacer de todas las pistas](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

El perfil opcional de captura de todas las pistas comprueba esa secuencia con 13 checkpoints OSTFP, 59 WAV y las revisiones registradas. Compara los envíos y la salida maestra del audio aislado, y la entrada MIDI pre-fader por separado. Queda pendiente la captura en una DAW independiente. [Procedimiento de captura de todas las pistas](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## Situar un límite de audio con el tempo guardado

Para alinear la onda con la versión guardada, pasa los bytes originales de Core a ostfElapsedSourceSampleFrames. A 480 ticks por negra, 120,1 BPM y 44 100 Hz, el primer tick dura exactamente 55125/1201 fotogramas de audio. En Rust, elapsed_sample_frames da la misma fracción. Si el editor C++ ya cambió el tempo en memoria, usa ostfElapsedSampleFrames con ese resumen para medir el valor editado.

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## Medir una selección en tramas de audio

A 44.100 Hz el primer pulso de este archivo dura 42.336 tramas y el segundo 21.168. Juntos ocupan 63.504 tramas. El primer tick abarca 441/10 tramas (44,1). El anfitrión puede conservar la fracción hasta que necesite un límite entero para la forma de onda o el búfer.

<a id="liteの曲を-ostfl-で保存する"></a>
## Guardar una canción Lite como .ostfl

En la rama develop de 6.0 las canciones Lite nuevas se guardan con `.ostfl`. Los ejemplos de 5.4 con `.ostfl.json` se siguen abriendo. Solo cambia el nombre del archivo.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Mostrar la duración de una selección en un editor Rust

El archivo usa 960 ticks por negra. El primer pulso a 62,5 BPM dura 0,96 segundos y el siguiente a 125 BPM dura 0,48 segundos. Al seleccionar ambos, la vista previa de Rust devuelve 1,44 segundos. El cálculo utiliza posiciones del score de origen. Las repeticiones del plan tienen posiciones de reproducción propias.

`elapsed_score_seconds(&score, start_tick, end_tick)`

Indica un ScoreOverview leído y los ticks de inicio y fin. El cambio de tempo en el inicio se aplica de inmediato y el del final corresponde a la siguiente selección. Un intervalo vacío dura cero. Si el intervalo tiene longitud, debe haber un tempo activo al inicio. Los intervalos invertidos, las tablas inválidas y los resultados no finitos producen un diagnóstico.

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

<a id="try-a-two-bar-song-in-34"></a>
## Probar dos compases en 3/4

Ambos SDK instalados expandieron los dos compases ilustrados en 3/4 y recuperaron los mismos datos musicales. El informe de la CLI de Python coincidió con los bytes de entrada y salida. Nueve casos por implementación cubrieron claves duplicadas, redondeo, ID modificados, notas que sobrepasan la sección y las diferencias entre el idioma de la canción y el de la letra.

[practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="keep-the-source-uri-when-the-musician-switches-songs"></a>
## Conservar el URI de origen al cambiar de canción

En un editor JavaScript, el músico puede abrir otra canción durante una conversión a Lite. El informe conserva los URI de entrada y salida del inicio de la exportación, aunque el host los proporcione mediante getters. La huella de origen indica a qué canción corresponde la secuencia resultante.

<a id="choose-an-export-by-its-input-file"></a>
## Elegir la exportación según el archivo abierto

Antes de mostrar la opción de exportar, lee el perfil de capacidades del SDK instalado. Elige la oferta Core para un score independiente y la oferta OSTFP para un proyecto. Ambas tienen un alcance limitado. Comprueba la entrada seleccionada y el informe de conversión antes de compartir los acordes.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="export-four-chords-from-a-score-only-project"></a>
## Exportar cuatro acordes desde un proyecto que solo contiene el score

`projectOstfpToLite` · `project_ostfp_to_lite`

El grupo necesita los cuatro acordes del proyecto. Abre el ejemplo y autoriza la omisión del subtítulo y la lista de idiomas. El SDK devuelve la secuencia en Lite e indica en qué parte del score estaban ambos campos. La huella de origen identifica el proyecto entero. Si contiene una grabación o un documento de producción, conserva el proyecto y consulta el informe de rechazo.

<a id="keep-the-original-song-when-a-lite-export-is-refused"></a>
## Conservar la canción original si se rechaza la exportación Lite

Si se rechaza la proyección, captura LiteCollapseError y lee su informe. La identidad de origen abarca todo el Core, incluidos los campos cuya omisión se autorizó. Las pérdidas señalan el contenido restante que no se puede representar. No se declara salida. Las selecciones de omisión inválidas y los límites de bytes o eventos conservan su propio diagnóstico.

[De Core a Lite](../../../guides/es/score.md#lite-projection)

La API de Core a Lite devuelve resultados completos, parciales o rechazados con el informe existente. La comprobación de los paquetes instalados compara los resultados, las ubicaciones de pérdidas y los datos Lite y verifica cada resumen con los bytes de salida de su SDK. [API de resultados y ejemplos](../sdk/API_REFERENCE.md#core-to-lite-result)

El mismo contrato de resultados cubre OSTFP a Lite. Las comprobaciones localizan cada rechazo en el miembro real de Manifest o Score y verifican la identidad del archivo de entrada exacto. [API de resultados de OSTFP](../sdk/API_REFERENCE.md#ostfp-to-lite-result)

<a id="2つの録音の振幅差を照合"></a>
## Comprobar diferencias de amplitud entre dos grabaciones

Proporciona los argumentos de verificación de enlaces y un límite positivo de cuadros. Entrega cada archivo RIFF/WAVE de formato 1 completo y declara el decodificador little-endian con signo de 16 o 24 bits empaquetados. Los operandos pueden tener profundidades distintas. Compara la misma cantidad de cuadros con idéntica frecuencia y número de canales. Usa una ventana común o dos selectores de cuadros para limitar la comparación.

[PCM](../../../guides/es/audio.md#pcm-depth) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [Importaciones de Audio Analysis y comparación PCM](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

<a id="sdk-090のハードクリップ"></a>
## Recorte duro en el SDK 0.9.0

JavaScript y Python produjeron los bytes PCM esperados con las dos ediciones de DSP. Cada implementación pasó ocho casos de señal y diecisiete de parámetros o encadenamiento, con mono, estéreo y un retardo después del recorte. Los fallos numéricos conservan solo fotogramas completos. La nueva oferta abarca el recorte duro fijo. La automatización y tanh quedan pendientes.

[PCM](../../../guides/es/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="ハードクリップの適合試験を準備"></a>
## Prueba de referencia del recorte duro

Ambas implementaciones instaladas del SDK 0.8.0 abrieron el ejemplo estéreo e indicaron que el grafo no era compatible en las dos ediciones de DSP y los ocho casos de señal. Los vectores especifican la salida esperada y el primer fallo numérico para la siguiente implementación.

[PCM](../../../guides/es/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

<a id="javascriptとpythonでプロジェクトを受け渡す"></a>
## Intercambiar un proyecto entre JavaScript y Python

Las cuatro combinaciones de los SDK instalados, público y en desarrollo, restauraron el mismo proyecto de 7116 bytes en ambos sentidos. Cada receptor aceptó orden inverso y una retransmisión idéntica. Detectó un intervalo ausente, una respuesta para otra solicitud y un contenido modificado. La prueba usa una tubería local. El transporte en red y la autenticación se verifican por separado.

[Daybreak](../../../guides/es/workshop.md#exchange)

<a id="daybreakのスコアと録音を一緒に移行する"></a>
## Migrar Daybreak con su WAV

En desarrollo, JavaScript, TypeScript y Python pueden migrar un Core 5.4 independiente a Core 6.0 si reciben todos los archivos por ID. El anfitrión conserva las URI de los recursos.

[API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Daybreak](../../../OVERVIEW.es.md#standalone-media)

<a id="check-a-supplied-core-resource-by-id"></a>
## Comprobar por ID un recurso recibido con un archivo Core

Una DAW puede comprobar la grabación elegida antes de asociarla a una canción. Selecciona el recurso por su ID y proporciona todos los bytes del archivo. Se admiten los cuatro tipos de recurso de Core 5.4.0 y 6.0.0. La URI se devuelve tal como está escrita. El anfitrión controla el acceso a los archivos y a la red.

[API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [JSON](../../../../sdk/fixtures/core-supplied-resource.json)

<a id="読み込み時の版の識別"></a>
## Identificar la versión de la lectura.

La lectura general de OSTFP fue añadida por terceros. `supplement` y `metadata` El documento se incluye como un documento no interpretado y se informa de lo necesario. Se puede comprobar el hash y el ZIP de los documentos adicionales. Asegúrese de que cada operación de redacción que corresponda mantenga la dependencia de los documentos.[Normas de los documentos adicionales.](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

Para crear un nuevo paquete. `packageScore` / `package_score` Utilice el . Almacenar un solo puntuación de 5.4 y 6.0 fija en el mismo byte y comprobar el nuevo diagrama de puntuación de Manifest, ZIP límite y reabierto.[Conservación de nuevos proyectos.](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)

En la entrada común de ambos SDK se abre la versión fija y el 6.0 Score OSTFP. El usuario especifica el tamaño de la entrada, el número de miembros y el límite superior de los trabajos de distribución. Se examinó en un caso común la separación de los cambios de entrada después de la retención del antiguo empleo, la versión desconocida y el diagnóstico del proyecto inicial.[Exemplos de SDK](../sdk/DEVELOPER_GUIDE.ja.md)

<a id="portable-dspの単体c実行"></a>
## Ejecutar Portable DSP desde C++ independiente

El ejemplo independiente `portable_dsp_wav_gain` aplica ganancia lineal a WAV PCM entero de 16 bits mono o estéreo y genera un WAV nuevo y un resultado legible por máquina. En Windows se verificaron el PCM de salida, el resultado JSON, el recorte y el rechazo de la sobrescritura de la entrada. [Ejemplo WAV independiente](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`--describe` devuelve en JSON la operación, los formatos de audio, la unidad y el intervalo de ganancia y la versión del resultado. En Windows se verificaron las salidas WAV en ambos extremos declarados y la versión del resultado.

Un cliente opcional en Python consulta las capacidades de la CLI WAV, ejecuta el procesamiento en otro proceso y recibe el resultado. En Windows se verificaron la correspondencia entre el PCM y el JSON, los códigos de error y la conservación de archivos existentes. [Uso del cliente Python](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

El adaptador JSON local devuelve un esquema de entrada basado en los formatos y el rango de ganancia admitidos. Procesa archivos WAV en la carpeta de audio indicada al iniciarlo. En Windows se verificaron los nombres de archivo en japonés, el PCM procesado y el rechazo de rutas externas y sobrescrituras. [Uso del adaptador JSON local](../sdk/portable-dsp/README.md#use-the-local-json-tool)

Un adaptador MCP opcional mediante entrada y salida estándar expone la misma operación de ganancia. En Windows, un cliente JSON-RPC independiente comprobó el descubrimiento de herramientas, la salida PCM, los resultados estructurados y los errores. [Uso del adaptador MCP](../sdk/portable-dsp/README.md#connect-a-local-mcp-client)

El análisis WAV de solo lectura devuelve el pico lineal y el RMS por canal para PCM16 mono o estéreo. En Windows se verificaron los valores y la conservación de la entrada mediante la CLI y un cliente MCP independiente. [Uso del análisis WAV](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

La inspección WAV mediante CLI, JSON local o MCP por entrada y salida estándar puede contar por canal los valores en los límites positivo y negativo de PCM16 dentro del intervalo seleccionado. En Windows se probaron intervalos completos, parciales y vacíos y el uso conjunto con otras mediciones. [Recuento de muestras en los límites PCM16](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

La inspección WAV mediante CLI, JSON local o MCP por entrada y salida estándar puede devolver el producto escalar normalizado de las muestras PCM16 izquierda y derecha en el intervalo seleccionado. En Windows se verificaron señales idénticas, polaridad invertida, producto nulo, un canal en silencio, mono e intervalos vacíos. [Comparar los canales WAV izquierdo y derecho](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

El JSON de comparación independiente, el JSON local y MCP por entrada y salida estándar devuelven la similitud estéreo antes y después y su diferencia con signo para cada ventana alineada. En Windows se verificaron una diferencia de −2, producto escalar cero, un valor nulo en mono o con un canal en silencio y una última ventana corta. [Comparar similitud estéreo por ventana](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

Las mismas vías de comparación devuelven los valores RMS Mid/Side antes y después y sus diferencias con signo para cada ventana alineada. En Windows se verificaron la polaridad, el silencio, el audio mono y los valores PCM16 previos al redondeo a enteros. [Comparar RMS Mid/Side por ventana](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

La versión preliminar opcional de la ABI de C indica la versión de la ABI y aplica ganancia fija a búferes Float32 del llamador. En Windows se comprobó un consumidor C independiente tras la instalación, los símbolos exportados y la conservación de los búferes al recibir argumentos no válidos. [Ganancia fija mediante la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

La misma versión preliminar de la ABI de C permite preparar, procesar, reiniciar y liberar un retardo fijo mediante un identificador opaco. El ejemplo independiente en C para Windows comprobó el historial entre bloques, el rechazo de tamaños no válidos y el silencio tras el reinicio. [Retardo fijo mediante la ABI de C](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

El filtro pasa bajos de un polo del entorno independiente de C++ conserva el historial de cada canal para búferes Float32 entrelazados y planares. En Windows se comprobaron las respuestas al impulso entre bloques, las respuestas en frecuencia a 48 kHz y 96 kHz y el rechazo de búferes superpuestos. [Filtro pasa bajos de un polo para flujos Float32](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

El filtro bicuadrático independiente de C++ procesa Float32 con coeficientes normalizados e historial en binary64. En Windows se comprobaron un impulso, el procesamiento en bloques divididos y la conservación del estado al rechazar un bloque con valores fuera de rango. [Filtro bicuadrático normalizado](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

El filtro FIR independiente de C++ copia los coeficientes suministrados por la aplicación y procesa Float32 entrelazado y planar. Un proyecto C++ independiente en Windows enlazado con la biblioteca instalada verificó una respuesta al impulso de tres coeficientes. [Respuesta al impulso fija](../sdk/portable-dsp/README.md#standalone-fir)

La ABI opcional de C aplica el mismo filtro bicuadrático a Float32 entrelazado. En Windows, las pruebas independientes en C comprobaron códigos de estado distintos para tamaños no válidos y errores numéricos, y la conservación de muestras e historial después de un fallo. [Filtro bicuadrático mediante la ABI de C](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

El ejemplo independiente de Python pasa coeficientes normalizados al mismo filtro bicuadrático de la ABI de C. En Windows se comprobó un impulso entre bloques, la distinción de errores numéricos y la conservación de la entrada y el historial. [Filtro bicuadrático normalizado desde Python](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

La ABI opcional de C permite preparar, reiniciar y liberar el mismo filtro pasa bajos de un polo y procesar Float32 entrelazado. En Windows se ejecutó un ejemplo en C con la biblioteca instalada y se comprobaron las funciones existentes de ganancia y retardo desde Python. [Filtro pasa bajos de un polo mediante la ABI de C](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

El ejemplo independiente de Python aplica el filtro pasa bajos de un polo de la ABI de C a bloques consecutivos. En Windows se comprobaron la respuesta al impulso, la conservación de bloques no válidos, la validación de la frecuencia de corte y la liberación. [Filtro pasa bajos de un polo desde Python](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

El ejemplo de filtro pasa bajos para WAV PCM16 usa el filtro instalado para procesar audio mono y estéreo. En Windows se comprobaron la coincidencia de resultados con distintos tamaños de bloque, el redondeo y la protección de archivos existentes. [Aplicar un filtro pasa bajos a un WAV](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

Cuando la biblioteca ofrece las funciones de C necesarias, el MCP local puede descubrir y ejecutar el filtrado pasa bajos de WAV. En Windows se comprobó la detección con DLL antiguas y nuevas, y que una DLL anterior dedicada al retardo aún admite esa operación. [Filtro pasa bajos de WAV mediante MCP](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

Otra conexión MCP puede comparar el resultado del filtro pasa bajos con su WAV original. En Windows se cotejaron el pico y el RMS de salida de cada ventana con los valores calculados a partir de PCM16. [Pico y RMS antes y después del filtro pasa bajos](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

El ejemplo independiente de Python usa solo la biblioteca estándar para aplicar ganancia fija mediante la ABI de C instalada. En Windows se verificaron la versión de la ABI, la disposición del búfer y el procesamiento en el mismo búfer. [Ganancia fija desde Python](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

El mismo ejemplo de Python gestiona un identificador de retardo fijo, procesa bloques y puede reiniciarlo y liberarlo. En Windows se comprobaron el rechazo de bloques inválidos, el historial entre bloques y la liberación tras excepciones. [Retardo fijo desde Python](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

El ejemplo WAV independiente de Python aplica un retardo fijo a PCM16 por bloques y permite mantener la duración original o incluir la cola. En Windows se comprobaron los límites de PCM16, entradas mono cortas, entradas vacías y la conservación de salidas existentes. [Aplicar un retardo fijo a WAV desde Python](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

Los clientes externos pueden consultar en la descripción del retardo WAV la ABI requerida, las unidades y los valores de entrada predeterminados y los recuentos de fotogramas del resultado. En Windows se verificaron el descubrimiento sin la biblioteca y la salida generada. [Descripción de capacidades del retardo WAV](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

El adaptador MCP opcional mediante entrada y salida estándar aplica retardo a WAV PCM16 con la biblioteca C instalada, dentro de una carpeta de audio seleccionada. Un cliente independiente en Windows verificó el descubrimiento, la salida estructurada, la cola del retardo y la protección de salidas existentes. [Retardo WAV mediante MCP local](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

El ejemplo de cliente puede inspeccionar el archivo devuelto por el retardo con una segunda herramienta MCP. En Windows se verificaron el desplazamiento del pico en ambos canales y el resultado nulo para una entrada vacía. [Medir el desplazamiento de picos tras el retardo](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

También es posible comparar las amplitudes absolutas máximas de Mid/Side por ventana. Una prueba MCP independiente en Windows y el ejemplo en cuatro idiomas obtuvieron RMS y pico en una sola solicitud y comprobaron que los valores difieren en una ventana con silencio. [Comparar pico y RMS de Mid/Side](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

La inspección WAV mediante CLI, JSON local o MCP por entrada y salida estándar devuelve RMS Mid/Side usando la mitad de la suma y de la diferencia entre los canales izquierdo y derecho. En Windows se probaron medios pasos antes del redondeo, valores cerca de escala completa, silencio, rangos vacíos, mono y rangos explícitos. [RMS de Mid/Side](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

La CLI, el JSON local y MCP por entrada y salida estándar también devuelven las amplitudes absolutas máximas Mid/Side. En Windows se cotejaron valores de referencia independientes para picos aislados, escala completa, medios pasos, silencio y rangos vacíos. [Picos de Mid/Side](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

Al indicar la longitud de ventana, la inspección también devuelve los picos Mid/Side de cada ventana sucesiva. En Windows se comprobaron el inicio desplazado, una última ventana corta, rangos vacíos y ventanas mono. [Picos Mid/Side por ventana](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

Las mismas ventanas pueden devolver el RMS Mid/Side antes del redondeo para compararlo con los picos. En Windows se verificaron el RMS de una última ventana corta y ventanas con el mismo pico y un RMS diferente. [RMS Mid/Side por ventana](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

La CLI, el JSON local y MCP por entrada y salida estándar devuelven similitud estéreo por ventana. En Windows se comprobaron un archivo con formas de onda idénticas y de polaridad opuesta, producto escalar cero, un canal en silencio, una última ventana corta y un rango vacío. [Similitud estéreo por ventana](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

El ejemplo MCP extrae una ventana con similitud negativa y la mezcla a mono. En Windows se comprobaron el PCM de salida y la conservación de la entrada. [Escuchar en mono una ventana de polaridad opuesta](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

La CLI, el JSON local y MCP por entrada y salida estándar devuelven el desplazamiento de CC por ventana. En Windows se comprobaron la cancelación de muestras positivas y negativas, un inicio desplazado, una ventana corta, mono y un rango vacío. [Desplazamiento de CC por ventana](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

El ejemplo MCP extrae solo una ventana con sesgo, elimina su desplazamiento de CC y vuelve a inspeccionarla. En Windows se comprobaron el PCM corregido y la conservación del original. [Corregir el desplazamiento de CC en un fragmento](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

La CLI, el JSON local y MCP por entrada y salida estándar devuelven el RMS por canal en cada ventana. En Windows se comprobaron mono, cambios en los niveles izquierdo y derecho, una última ventana corta y un rango vacío. [RMS por canal en cada ventana](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

El ejemplo MCP compara la ventana con el pico más alto con la de mayor RMS y extrae audio según el RMS. Una prueba MCP independiente en Windows y el ejemplo en cuatro idiomas comprobaron el PCM de salida. [Extraer la ventana con el mayor RMS de canal](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

La CLI, el JSON local y MCP por entrada y salida estándar cuentan las muestras que alcanzan los límites de PCM16 en cada ventana. En Windows se excluyeron los valores contiguos a los límites y se comprobaron ventanas cortas, rangos vacíos y mono. [Recuento de límites PCM16 por ventana](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

El JSON de comparación independiente, el JSON local y MCP por entrada y salida estándar devuelven el recuento por canal en los límites antes y después del procesamiento y su diferencia con signo para ventanas alineadas. En Windows se comprobaron un inicio desplazado, una última ventana de un fotograma, un rango vacío y la exclusión de valores contiguos a los límites. [Comparar recuentos en los límites por ventana](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

El ejemplo MCP pasa el nombre del archivo de salida de la ganancia a una comparación por ventanas del recuento en los límites. Una prueba MCP independiente en Windows y el ejemplo en cuatro idiomas verificaron dos recortes durante el procesamiento y tres muestras de salida en los límites. [Comparar límites PCM16 tras aplicar ganancia](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

La CLI, el JSON local y MCP por entrada y salida estándar devuelven el fotograma de pico de cada canal en cada ventana. En Windows se comprobaron la primera coincidencia cuando empatan valores positivos y negativos, los inicios desplazados, el silencio, los rangos vacíos y la escala completa de PCM16. [Fotogramas de pico por canal y ventana](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

El JSON de comparación independiente, el JSON local y MCP por entrada y salida estándar devuelven las posiciones de pico antes y después y sus diferencias con signo para cada ventana alineada. En Windows se verificaron los inicios desplazados, la primera coincidencia en caso de empate, el valor nulo cuando un lado está en silencio y una última ventana corta. [Comparar posiciones de los fotogramas de pico](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

El ejemplo de extracción mediante MCP toma tres fotogramas estéreo centrados en cada pico del canal izquierdo encontrado antes y después del procesamiento. Una prueba MCP independiente en Windows y el ejemplo en cuatro idiomas comprobaron el PCM de salida. [Extraer fragmentos centrados en ambos picos](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

El ejemplo MCP extrae audio estéreo alrededor del pico de un canal y después exporta ese canal a mono. En Windows se comprobaron el PCM de salida y la conservación del original. [Exportar audio alrededor del pico de un canal](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

Un ejemplo MCP elige la ventana con el pico Side más fuerte y usa la posición medida para extraerla. En Windows se comprobaron una última ventana corta y el PCM de salida, y se ejecutaron los ejemplos de los cuatro idiomas. [Extraer el pico Side más fuerte](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

La misma inspección devuelve el primer fotograma de cada pico, medido desde el inicio del archivo. En Windows se verificaron el rango seleccionado y la posición absoluta, los empates y `null` en caso de silencio. [Posiciones de los picos](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

El ejemplo MCP extrae audio alrededor de la posición detectada sin rebasar los límites del archivo. En Windows se ejecutó una prueba MCP independiente con picos al inicio y al final, además de los ejemplos de los cuatro idiomas. [Extraer audio alrededor de un pico](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

El ejemplo con herramientas MCP encadenadas compara el RMS Mid, incluidos los valores de medio paso, con el RMS del audio mono exportado. En Windows se verificaron el redondeo PCM y el RMS, y se ejecutaron los ejemplos de los cuatro idiomas. [Comparar antes y después de exportar](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

MCP puede invertir un canal seleccionado y comparar la similitud y las salidas mono en las mismas ventanas antes y después. Una prueba MCP independiente en Windows y el ejemplo en cuatro idiomas comprobaron una diferencia de 2 en la primera ventana, silencio al final y el PCM de ambas salidas mono. [Ejemplo de corrección de polaridad](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

El ejemplo MCP inspecciona WAV antes y después de aplicar ganancia y compara las tres muestras de salida en los límites de PCM16 con las dos que sufrieron recorte durante el procesamiento. En Windows se ejecutaron los ejemplos de los cuatro idiomas. [Inspeccionar antes y después de aplicar ganancia](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

El rango de inspección se indica mediante el fotograma inicial y el número de fotogramas. En Windows se comprobaron los valores de referencia al cruzar límites de bloques de procesamiento, un rango vacío al final y el rechazo de solicitudes fuera de rango.

La misma inspección puede añadir picos por canal en cada ventana. La CLI de Windows y un cliente MCP independiente verificaron la última ventana parcial, el orden de ventanas y canales y los límites máximos. [Datos para la vista previa de la forma de onda](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

El ejemplo independiente de Python dibuja los picos por ventana en SVG. En Windows se comprobaron el ancho de las barras proporcional al número de fotogramas, la altura por canal y la regeneración de la figura publicada. [Ejemplo de dibujo](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

El mismo ejemplo dibuja dos resultados en un eje de fotogramas y una escala de amplitud comunes. En Windows se compararon el PCM con ganancia de 0.5 y la altura de las barras, y se verificó el rechazo de comparaciones con ajustes distintos. [Comparar formas de onda originales y procesadas](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

Se pueden comparar dos resultados JSON de inspección y exportar los picos lineales de antes y después y su diferencia con signo para cada ventana. En Windows se comprobaron referencias PCM independientes, entradas intercambiadas y ventanas en silencio. [Diferencias de pico en JSON](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

Los adaptadores JSON local y MCP obtienen la misma comparación directamente de dos archivos WAV. En Windows se comprobaron el acceso de solo lectura, las diferencias con signo, el esquema de salida MCP y el rechazo de entradas incompatibles.

Con RMS habilitado, la comparación devuelve el RMS por canal antes y después del procesamiento y la diferencia en todo el rango seleccionado. En Windows se cotejaron los valores con PCM independiente y se comprobaron los rangos vacíos y el esquema de salida MCP. [Comparación de RMS](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

La comparación también devuelve el RMS antes y después y la diferencia para cada ventana. En Windows se cotejaron el JSON independiente, las salidas JSON local y MCP y el resultado de una última ventana corta. [Comparación de RMS por ventana](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

Las comparaciones alineadas antes y después pueden devolver el desplazamiento de CC por canal y sus diferencias con signo para cada ventana. En Windows se comprobaron diferencias entre valores límite, ventanas cortas y la solicitud conjunta con RMS. [Comparación del desplazamiento de CC por ventana](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

Un ejemplo MCP elimina el desplazamiento de CC de todo el WAV y después compara ventanas para mostrar que puede quedar un sesgo local cuando la media global es cero. La prueba MCP independiente de Windows y los ejemplos de los cuatro idiomas pasaron. [Comparar ventanas tras eliminar la CC global](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

El ejemplo MCP encadena la ganancia y la comparación RMS para ventanas de 2, 2 y 1 fotogramas que empiezan en un punto intermedio del archivo. En Windows pasaron los ejemplos de los cuatro idiomas y una prueba independiente que comprobó el PCM de salida y la conservación de archivos. [Comparar un rango seleccionado tras aplicar ganancia](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

La CLI independiente extrae un rango seleccionado de fotogramas PCM16 a un WAV nuevo. En Windows se verificaron la igualdad byte a byte con un WAV de referencia independiente, los rangos vacíos y el rechazo de sobrescrituras. [Extracción de fotogramas PCM16](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

Los adaptadores JSON local y MCP también extraen rangos dentro de la carpeta seleccionada. En Windows se comprobaron el PCM de salida, el esquema MCP y el rechazo de solicitudes fuera de rango y sobrescrituras.

La CLI independiente normaliza WAV PCM16 mono o estéreo a un pico objetivo y devuelve los picos medidos de entrada y salida y el recuento de recortes. En Windows y Ubuntu se comprobaron el PCM de referencia, el silencio y ambos límites PCM16. JSON local y MCP pueden crear un WAV normalizado en la carpeta configurada. En Windows se verificaron las solicitudes y resultados de ambos adaptadores, el PCM de salida y el rechazo de sobrescrituras. [Normalización de pico](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Un cliente MCP independiente usó el nombre devuelto por la normalización para comparar los WAV de entrada y salida. Verificó los picos de cada ventana y el RMS del archivo completo. [Comparar niveles después de normalizar](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

La CLI independiente aplica fundidos lineales al inicio y al final de WAV PCM16 mono o estéreo. En Windows y Ubuntu se comprobaron el PCM al cruzar un límite de procesamiento de 4,096 fotogramas, los extremos de los fundidos y la conservación de archivos. JSON local y MCP también generan un WAV nuevo en la carpeta configurada. En Windows se verificaron el PCM de ambos adaptadores y el rechazo de sobrescrituras. [Fundidos WAV](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Un cliente MCP independiente pasó al fundido el nombre devuelto por la extracción. La salida coincidió con el PCM esperado y se conservaron el WAV original y el archivo extraído. [Extraer un clip y aplicar fundidos](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

La CLI independiente convierte WAV PCM16 estéreo a WAV PCM16 mono promediando ambos canales. En Windows y Ubuntu se comprobaron el PCM, incluida la cancelación, el redondeo y los límites de procesamiento, la frecuencia de muestreo y el número de fotogramas. JSON local y MCP también convierten WAV. En Windows se verificaron el número de canales, el PCM de salida y el rechazo de sobrescrituras. [Convertir estéreo a mono](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Un cliente MCP independiente envió el archivo convertido a inspección y verificó los picos mono por ventana y el RMS del archivo completo. [Medir después de la conversión](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

La inspección de la CLI independiente puede medir de forma opcional el desplazamiento de CC de cada canal. En Windows y Ubuntu se comprobaron valores positivos y negativos en todo el archivo y en rangos seleccionados, rangos vacíos y límites PCM16. JSON local y MCP pueden solicitar el desplazamiento con `includeDcOffset`. En Windows y Ubuntu se verificaron esquemas, inspección normal y comparación de picos. [Medir el desplazamiento de CC](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

La CLI independiente corrige el desplazamiento de CC de un WAV PCM16 y crea otro WAV. En Windows y Ubuntu se verificaron el PCM mono y estéreo de referencia, los desplazamientos medidos antes y después, los recortes y la conservación de la entrada. JSON local y MCP también lo corrigen. En ambos sistemas se comprobaron el PCM de salida, la nueva medición y el rechazo de sobrescrituras. [Corregir el desplazamiento de CC](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

La CLI independiente recorta los extremos según un umbral de pico explícito, inclusive, y devuelve el PCM conservado y su fotograma inicial original. En Windows y Ubuntu se verificaron los límites de procesamiento, los fotogramas iguales al umbral, la salida de cero fotogramas y el rechazo de sobrescrituras. JSON local y MCP también recortan. En ambos sistemas se verificaron los metadatos y la inspección de WAV de cero fotogramas. [Recortar los extremos de bajo nivel de un WAV](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Un cliente puede pasar al fundido el nombre devuelto por el recorte y conservar el fotograma inicial original y el número de fotogramas de salida. Clientes MCP independientes en Windows y Ubuntu verificaron el PCM final y el rechazo de un rango de fundido no válido. [Aplicar fundidos a un clip recortado](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

La CLI independiente puede exportar cualquiera de los dos canales de un WAV PCM16 estéreo a un WAV mono. En Windows y Ubuntu se verificaron el PCM de referencia, la entrada vacía y el rechazo de sobrescrituras. JSON local y MCP también exportan canales por separado. En ambos sistemas se comprobaron las salidas izquierda y derecha. [Exportar un solo canal](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

La CLI independiente une dos WAV PCM16 mono con la misma frecuencia de muestreo y longitud en un archivo estéreo. En Windows y Ubuntu se comprobaron el orden de canales, el PCM de referencia y el rechazo de entradas incompatibles y de sobrescrituras. JSON local y MCP también los unen. En ambos sistemas se verificó que separar y volver a unir los canales conserva el PCM. [Unir WAV mono como estéreo](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Un cliente MCP independiente identificó los archivos extraídos de izquierda y derecha por su nombre y metadatos de canal. Al unirlos se recuperó el PCM original, y al intercambiar las entradas se intercambiaron los canales de salida. [Separar y volver a unir estéreo](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

La CLI independiente concatena WAV PCM16 con la misma frecuencia de muestreo y cantidad de canales en orden de reproducción. En Windows y Ubuntu se comprobó el PCM, la unión, las entradas vacías y el rechazo de incompatibilidades. JSON local y MCP también concatenan WAV. En ambos sistemas se verificaron la concatenación de fragmentos extraídos, el orden de entrada y las entradas vacías. [Concatenar archivos WAV](../sdk/portable-dsp/README.md#append-one-wav-after-another)

La CLI independiente invierte el orden de los fotogramas de un WAV PCM16. En Windows y Ubuntu se verificaron los límites de procesamiento, el orden de canales y la entrada vacía. JSON local y MCP también invierten WAV. En ambos sistemas se comprobaron dos inversiones y la conservación de archivos para entradas mono, estéreo y vacías. [Invertir un WAV en el tiempo](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

La CLI independiente añade una cantidad indicada de fotogramas silenciosos antes y después de un WAV PCM16. En Windows y Ubuntu se verificaron el PCM, la posición de inicio de los fotogramas originales, la entrada vacía y el rechazo de solicitudes que superan el límite. JSON local y MCP también añaden silencio. En ambos sistemas se usaron los metadatos devueltos para extraer el PCM original. [Añadir silencio a un WAV](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

El inicio y la longitud que devuelve el relleno con silencio permiten extraer el audio original con sus silencios intactos. Pruebas MCP independientes en Windows y Ubuntu verificaron los metadatos de fotogramas y la coincidencia con el PCM original. [Recuperar los fotogramas originales con MCP](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

La CLI independiente invierte la polaridad de todos los canales de un WAV PCM16 o de un canal estéreo. En Windows se verificaron por separado el PCM de salida izquierdo y derecho, los límites de procesamiento y los recuentos de saturación. [Invertir la polaridad de un WAV](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

JSON local y MCP por entrada y salida estándar ofrecen la misma inversión de polaridad. Una prueba MCP independiente en Windows verificó los esquemas de entrada y salida, el PCM generado, los recuentos de saturación y la conservación del WAV de entrada. [Invertir la polaridad de un WAV](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

MCP puede invertir un canal y después mezclarlo a mono. En Windows se comprobó la cancelación de formas de onda idénticas y el residuo en el límite de PCM16. [Cancelación tras una inversión](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

MCP proporciona esquemas de salida para los resultados correctos de inspección WAV y ganancia. Un cliente independiente en Windows verificó que coinciden con los resultados reales.

El ejemplo opcional CLAP usa la biblioteca Portable DSP instalada y los encabezados oficiales de CLAP 1.2.7 para cambiar la ganancia estéreo Float32 en fotogramas específicos. En Windows, el anfitrión de prueba cargó el `.clap`, verificó la salida separada y en el mismo búfer, y restauró en una instancia nueva la ganancia guardada con la extensión de estado de CLAP. Las pruebas en una DAW independiente y la integración con VST3 y AU se dejaron para etapas posteriores del ejemplo. [Ejemplo CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) · [Guardar y restaurar el estado](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

En Windows, el `clap-validator` 0.4.1 independiente superó 32 pruebas y omitió otras 12 que no eran aplicables. Cubrió la igualdad de estado byte a byte, bloques cortos, automatización y búferes de entrada y salida. [Comando de validación independiente](../sdk/portable-dsp/README.md#run-independent-clap-validation)

En el anfitrión de prueba de Windows, la automatización de un bloque en curso conservó la ganancia restaurada en paralelo para el bloque siguiente. Queda pendiente verificar la reapertura de un proyecto en una DAW real. [Verificación de la restauración de estado](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

`process_planar` en `GainSmoother` y `Delay` puede conservar los búferes de entrada y escribir en salidas separadas. La coincidencia exacta entre entrada y salida de un mismo canal se procesa en el mismo búfer. Se rechazan las superposiciones parciales y entre canales antes de procesar. En Windows coincidieron las muestras de ambos modos. [Búferes de entrada y salida](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

`GainSmoother::process_planar` y `Delay::process_planar` procesan directamente matrices Float32 por canal. En Windows se compararon con el procesamiento entrelazado los bloques divididos, los cambios de disposición a mitad del flujo y el estado tras rechazar canales nulos o disposiciones inválidas. [Búferes por canal](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

`portable_dsp::GainTimeline` asigna la planificación del anfitrión en fotogramas absolutos a entradas `GainRampEvent` de cada bloque. El llamador indica la capacidad del arreglo de salida. Si falta espacio, recibe el recuento requerido y el arreglo se conserva. `restore_before` restaura el estado de `GainSmoother` justo antes del fotograma sin reprocesar audio. En Windows, la salida tras un salto coincidió con la reproducción continua. La restauración del historial del retardo y la integración con formatos de plug-ins se dejaron para etapas posteriores. [Asignar la planificación a bloques de audio](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks) · [Restaurar la ganancia tras un salto](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

`portable_dsp::process_gain_events` cambia la ganancia fija según desplazamientos en fotogramas y conserva el último valor para el bloque siguiente. `portable_dsp::GainSmoother` usa la misma convención para rampas lineales de amplitud de duración indicada en fotogramas que pueden cruzar bloques. Ambos se pueden usar desde aplicaciones C++ independientes. La transferencia de eventos para formatos anfitriones específicos se dejó para una etapa posterior. [Cambiar la ganancia en un fotograma](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block) · [Aplicar una rampa de ganancia entre bloques](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

`sdk/portable-dsp` comenzó como una versión preliminar en código fuente C++17 para aplicar ganancia lineal fija y retardo de longitud fija directamente a búferes Float32, de forma independiente de la lectura de documentos OSTF. Las entradas públicas eran `portable_dsp::process_gain` y `portable_dsp::Delay`. En Windows se compiló e instaló una copia aislada del directorio, y otro proyecto CMake se enlazó con `PortableDSP::portable_dsp`. Al dividir bloques estéreo coincidieron la salida y la cola del retardo, y el reinicio devolvió silencio. En esa etapa, los grafos, los instrumentos y los adaptadores de formatos anfitriones eran trabajo posterior. [Compilación independiente y API](../sdk/portable-dsp/README.md)

<a id="portable-dspの音声出力"></a>
## La salida de audio portable DSP.

En ambos SDK se puede ejecutar un gráfico de genes rectos y retrasos de la posición inicial. Comparación de unidades de muestra por señales estereóticas conocidas, examinar el rango de salida cuando se interrumpe con el tel y la cantidad de corrección de 2 frame, entrada no limitada y sobreflujo de carga. El caso fijo 04 de los instrumentos y los efectos complejos, la expresión y la mezcla de Production en general, la realización del flujo de parámetros es el trabajo que queda.[Condiciones de SDK.](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="再現性の観測記録"></a>
## Recuerdo de observación de la reproducción.

La creación de observaciones en Reproducibility 1.0.0 está relacionada con la comparación entre los bajos de almacenamiento de un activo local y los valores JSON. Las reivindicaciones condicionadas, la reexecución del proceso y la reedición de observaciones para la versión candidata de Package Evidence se rastrean como una ruta diferente.[Creación de API](../sdk/API_REFERENCE.md#record-a-packaged-equality-observation)

<a id="expressionの数値処理"></a>
## Procesamiento de la expresión.

Para las versiones fiestas y candidatas, ambos SDK pueden crear un informe de ejecución a partir de una interpretación. Se trata de la desacuerda de las líneas obligatorias, la competencia de la máxima prioridad, el promedio de peso, el círculo de pares y la determinación de los límites del anfitrión. Varios mapas, visitas en el juego, producciones y canciones, la contratación de la edición sigue siendo rastreada individualmente.[APIs que se responden.](../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity)

Si usted lee las líneas individuales, también puede tratar la versión fija y el código Tick candidato 6.0 en tanto SDK. Examinar las líneas, las fases, los extremos de rango, el límite superior de puntos y el vocabulario básico equivocado y la línea de puntos con entrada común.[El fuego y las limitaciones](../sdk/API_REFERENCE.md#sample-an-expression-source-lane)

<a id="固定版交換形式と60候補の境界"></a>
## Formato de intercambio de versión fija y límite de los candidatos 6.0

17 operaciones de la versión fija del SDK. `sdk/SCOPE.json` y `STATUS.json` y rastrearlos. En realidad, hay un proceso que se puede realizar por parte de la empresa. Por ejemplo, los receptores de la edición distribuida pueden utilizar el registro original, la preparación, el registro, la verificación y la destrucción, y el anfitrión es responsable de la autorización y la sustentabilidad. El proceso de creación de una propuesta de edición completa en el lado del remitente se rastreará independientemente de la verificación del receptor. El alcance de cada operación. [Título del contrato SDK](../sdk/API_REFERENCE.md#sdk-contract-coverage) Ver el .

La comparación de los límites de segundos de la versión candidata se refiere a Source Tick, Performance Tick de Limited Visit y Source Frame de los activos PCM. En Source Frame, se soluciona el código de activo de Production y la vinculación del paquete para comprobar la coherencia con el número de cuadros, el número de canales y la tasa de WAVE. La simulación correspondiente es 8/16/24/32 bits monoral estero de PCM.[Exemplos de activo](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)

La prueba de entrada de producción está dirigida a la OSTFP activa Package Evidence 0.1.0 del candidato. Ambos SDK devolverán el identificador de ZIP de la identidad de contexto, el bit original y completo, y devolverán el diagnóstico cuando los recursos dependientes no se resuelven o no son los mismos que los ZIP registrados.[El uso de ejemplo](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

El candidato Expression/DSP heredará una estructura de versión fija sobre la base del informe de interpretación y la relación y la base de las fuentes alternativas de sonido. Cuando se abre una fuente de audio alternativo almacenada de 5.4, ambos SDK devolverán individualmente la declaración del autor y la selección de Production. La reedición de los informes de ejecución y la comparación sonora requerirán pruebas de ejecución para cada objeto.[Reglas de herencia](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)

TypeScript y Python pueden ser obtenidos de la OSTFP de los proyectos fija, primera y candidato, con una serie de bites de los documentos de puntuación o de paquete que se han declarado por unanimidad en SHA-256. Si hay una extensión con un espacio de nombre desconocido en el candidato Expression y Portable DSP, obtendrá el documento original con esta operación y la modificación de los puntuaciones requiere la confirmación de la dependencia separada.[Obtener documentos API](../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

En el formato de informe distribuido 2 se almacenan las declaraciones obtenidas de npm y wheel como JSON individuales. Encontrar el control que corresponde a esta declaración.[Procedimiento de verificación de la versión de desarrollo del distribuidor.](RELEASE_POLICY.ja.md)Ver el .

TypeScript y Python devolverán el propio Implementation Profile 1.0.0 del SDK en curso. La declaración inicial se encargará de la conversión doble de un solo Lite 1.0.0 y Core 5.4.0, que permite obtener el rango de respuesta y la identificación funcional.[API y el alcance del objeto.](../sdk/API_REFERENCE.md#describe-this-implementation)

En el catálogo de candidatos v3, los anfitriones pueden identificar el código original necesario para la verificación de cada versión fija de los registros y cerraduras de un mismo paquete. El examen de compatibilidad de Windows descarga directamente los esquemas necesarios desde el 5.4.0 ZIP estándar.[Composición de la distribución.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

Se han registrado siete tipos de documentos para la aplicación del esquema fijo. La herramienta de prueba del esquema candidato verifica el informe de ejecución de las API de conversión de Lite fija con la definición de los informes de conversión. También se inspecciona la estructura y la versión para las solicitudes de generación, mensajes de intercambio, inventarios, perfiles de ejecución y plugin context. Las operaciones que el SDK puede realizar se ajustan a la gama de adaptación de cada API.[Identificar y respaldar las normas.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

<a id="候補midi-take-groupの検査"></a>
## Exámenes de MIDI Take Group

En la transición de la versión fija, ambos SDK utilizan el mismo diagnóstico. Los resultados seleccionados por la Compa sin sonido se vuelven al trabajo original con el candidato → fijo → proyecto → candidato, y los puntos de referencia permanecen ubicados en el plan de transición de la OSTFP. En el examen de fuente de Windows se confirmó que se negó a escribir y viajar.

El test Core de TypeScript y Python comparte el test de Take Group y Clip Choice en una versión fija. El Validator aplica las mismas reglas a los miembros de los Score individuales y Manifest. Utilizando el clip de candidato almacenado y la compa sin sonido en la elección para verificar las referencias de compa no resuelto, el límite de la prueba y el tratamiento de la versión de entrada en ambos SDK.[API Referencia](../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [Diagnóstico ejemplo](../examples/sdk/validator-diagnostics.ja.md#midiテイクの選択を確認する)

<a id="候補ostfpのc同梱文書照合"></a>
## C++ de la OSTFP con el documento de presentación.

La API de verificación expresa de C++ combina las versiones de la Sesión de Producción, la Expresión Musical y el DSP Portable de los candidatos de OSTFP y las referencias de puntuación, así como la dependencia de Producción declarada. A pesar de aceptar el caso normal de la generación de TypeScript en Windows y actualizar el hash de Manifest, la modificación de referencia de Expresión rechazó el caso antiguo. La desacuerda de la versión de DSP Portable y la desacuerda de la dependencia de Production se examinan en el caso de rechazo del candidato compartido. En el trabajo nativo de Ubuntu y macOS de CI 46263010073, Python obtuvo un bit completo de los factores vinculados y rechazó la discrepancia de longitud, mientras que C++ obtuvo el SHA-256 del mismo factor de la versión de almacenamiento de Deflate. En las entradas sin vinculación expresa, se confirmó que el TypeScript, Python y C++ de Windows no resolveron las referencias a los documentos. También pasó el trabajo nativo de Ubuntu y macOS de CI 46263123489, y Rust confirmó la existencia de un activo y devolvió el activo vinculado sin. La longitud y el tipo de medios confirmaron que la vinculación errónea a los mismos activos separados se negó en Windows TypeScript, Python y C++.

<a id="cの和声読み取り検査"></a>
## C++ Harmonía de lectura y análisis

En el examen OSTFP candidato de Ubuntu y macOS, se confirmó la rechazo de repetición del ID de Chord (46243278644), la aceptación de los objetos de escala que designaron el mismo ID como Chord y la rechazo de los casos de nota (46243354963), la rechazo de la falta de pitch 0 en la escala de armonía (46243414264) y el caso normal de la escala de toda la canción, el conflicto de ID y la decisión de repetición de pitch (46243474208). El resumen de harmony devuelve el nombre de voz y las referencias claras entre el ID de la escala y la zona de Tick, que se describen en el pitch. En ambos sistemas operativos, la salida del objeto (46243741183) , el sonido principal y la raíz y el pitch (46243805162) , el chord vocing (46243873243) y la salida de la escala de la canción en general (46243959419) se unieron a los primeros candidatos. La secuencia de múltiples objetos y la secuencia de velocidad se han confirmado en ambos sistemas operativos (46244373067). Scale, originario de la clave efectiva en la CI, confirmó la recuperación por el cambio de tiempo, el modo desconocido, la competición simultánea no resuelta y los cambios posteriores. 7 Modo: Todas las fuentes de pitch están conectadas en ambos sistemas operativos (46244442985). Improvisation Direction Harmony Scale Reference, Reproduction Refusal dentro de la gama y Reproduction Acceptance fuera de la gama (46244669035) y Canción completa y Escalera clara referencia (46244741717) se han confirmado en ambos sistemas operativos. El examen interregional de la clave efectiva (46244803566) también pasó en ambos sistemas operativos, y el final sólo aceptó los cambios a cualquier inconveniente y se negó si entró dentro de la zona. La selección automática de la escala de armonía general no se ha implementado.

<a id="cのtrack-direction読み取り検査"></a>
## C++ Track Direction de la lectura.

En los exámenes nativos de Ubuntu y macOS de OSTFP, el candidato confirmó la longitud del frases (46245115825), el vocalFreedom Voice Reference (46245173810) y la letra alternativa de Phrase (46245224766) que pertenecían al documento. Los valores de la lista de phrasing también se han confirmado en ambos sistemas operativos (46245289218). Los parámetros de resumen público, el área de roles y sonido de juego y la improvisación están conectados en ambos sistemas operativos (46245508808, 46245577466). Las fuentes de frases y vocalFreedom, incluyendo la densidad de un conjunto de números pequeños, incluidas las columnas alternativas de frases, también se conectan con el MacOS de Ubuntu (46245654255, 46245732533). La prueba de identificación de vendor está confirmada. La generación de frases de Direction, la elección de lyrics y el rendering están fuera del objeto de esta lectura.

<a id="cのmidi読み取り検査"></a>
## Test de lectura MIDI en C++

Los resultados se han realizado en Ubuntu y MacOS. El rango de la zona de autobús lógico y de modo MPE (46242525094) , el Tick absoluto del evento (46242582254) , el Pitch Bend (46242641234) , la referencia de la nota (46242707208) y el canal de la nota clara (46242779192) pasaron. En la zona MPE superior, los miembros aceptaron los canales de notas y rechazaron el maestro (46242855732 y ambos OS). La distribución de los puertos físicos y la reproducción MIDI no están incluidos en este rango.

<a id="候補scoreproduction編集の検証範囲"></a>
## La evaluación de los resultados de la producción.

La versión de destino es Core 6.0.0 candidato, Manifest 2.0.0 candidato, y Production 0.8.0 candidato si está equipado. Se muestra la operación que se ha realizado en el SDK de desarrollo de TypeScript y Python.

| operaciones | Unidad OSTF | OSTFP | El examen realizado. |
|---|---|---|---|
| Cambios de velocidad | Notas directas, múltiples clips, notas de salida del Comp especificado | El mismo objeto. Pre-examinar el paquete y obtener el identificador ZIP. | Respeta los valores de la hora de elección y de la hora de almacenamiento y se niega a competir con Notas fuera de la gama. Conserva el estado de la herramienta en la configuración de activo, referencia de producción y contenido. |
| Escala adicional | Lea el código creado por el anfitrión y agregue al rango especificado. | Conservar la misma propuesta. Refugiados en la competencia de los anfitriones y Undo | Confirmar y re-codificar las propuestas obtenidas de VST3 anónimas en ambos SDK distribuidos. Recuperar el ZIP original en Undo |
| Notas de división | Dividir directamente las notas y agregar una referencia de la escala de armonía para indicar un conjunto adicional. | Mantener un Plan de Producción, Activo y Performance Limitado | Los dos SDK distribuidos reciben las fuentes de la salida y los bites de puntuación coinciden. Mantener las selecciones de Comp y las especificaciones sin sonido de los tres Visit y rechazar la reemplaza de dirección no resuelta |
| Extensión de la producción | La producción está en el paquete. | Lectura, registro, reemplazo, eliminación y transferencia de datos revisados de los datos existentes | Conexión de los identificadores de ZIP y ZIP de transición, manteniendo el Score. Los documentos dependientes con referencia Production se niegan a actualizar en la configuración |

El comité 0c7b444, que ha eliminado las secciones de auditoría de productos, ha superado la evaluación de distribución npm y de ruedas aisladas de Ubuntu y macOS y ha superado el resultado de la distribución. Los exámenes de escala anteriores de VST3 anónimos de Windows se registraron en sdk-distribution-P8Oao1, y los exámenes adicionales de LimitedVisit se registraron en sdk-distribution-THIOzk. Dependencias de cada operación. [API Referencia](../sdk/API_REFERENCE.md) Ver el . [Auditoría de distribución 46239525070](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46239525070)

**Documento de Planificación · Starter 0.1.0 · 2026-11-26**

<a id="固定54から継承する系列と候補検査"></a>
### 5.4 Seria y exámenes de candidatos heredados.

| Una serie de registros adecuados. | Formato y rango de verificación de los candidatos. |
|---|---|
| El Manifiesto OSTFP | Candidato Core `6.0.0` y Manifest `2.0.0`y El candidato Reader se adaptará a la versión de los miembros reales, SHA-256 y la vinculación del activo explícito. |
| Producción, Modelo de audio y Plugin Contexto | Producción `0.8.0` Es un modelo de audio. Verificar el estado y el estado local. La ejecución de los plugins y la reproducción del sonido requieren un nuevo ensayo de la parte del producto. |
| Expresión Musical Portable DSP | Candidato `1.1.0` En el documento de paquete, se verifica la referencia de puntuación y la vinculación de activos. El proceso de procesamiento de sonido y la expresión es otro elemento de adaptación. |
| Sesión distribuida | Preparación de los Snips. `0.1.0` Examinar el resultado y la vinculación con el plan. La serie de eventos de 0.7 estándar tiene una conexión de versiones diferentes. |
| Música y reproducción. | La evidencia del candidato. `0.1.0` Verificar el registro de los documentos fiables. No se expresa toda la actividad del perfil fijo en la lectura de las pruebas del candidato. |
| Common, Musical Model, Notation, Interchange y Tracks Especiales | 5.4 El esquema de dependencia está compuesto por el plan público del candidato. El proceso de verificación de la conexión varía por serie. El Candidato Score, que incluye Interchange 1.0, coincide con el ID de la fuente de Source y la Declaración SHA-256. En el examen de la base de la SDK, se confirmó la desacuerda de referencia, la falta y la discreción. El candidato Reader examinará las referencias de las letras de Special Tracks, las referencias de la corona vocal, el punto final del reloj del Musical Model y las referencias de la notación. El punto del reloj y el Span Anker han confirmado la aceptación y rechazo de los únicos resultados y OSTFP en el Validator de distribución aislada de ambos SDK. La identificación expresa y el diagnóstico automático de JSON y el código final se han conformado. |
| Generation Exchange, Eficiente Exchange y Implementation Profile | Seguimos los estándares fiables, los esquemas y las pruebas de implementación de cada serie en el registro de conformidad. No se puede determinar la conformidad de los protocolos de intercambio y la conversión Lite en su totalidad a partir de la aprobación del validador del candidato Core/OSTFP. |

[19 Sesión de registros adecuados.](../../../../registry/conformance-inventory.json) · [El sistema de dependencia y la dependencia constante.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

La verificación independiente de la Sesión Distribuida Fasta 0.7 incluye los documentos preparados fiables y los eventos en orden. En ambos SDK de distribución aislada, se produjo la misma situación, visidad y modificación, y el bit completo recibió la misma reenviada sólo una vez. Los puntos de control comunes se conservan en ambos exámenes de fuente. Los documentos preparados en el paquete de candidatos y la verificación y almacenamiento de un historial fijo de 0.7 serán tratados por otro contrato API.

En el experimento de distribución local SQLite, se reabrió el DB cerrado por TypeScript en Python y se reabrió el evento identificado por Python en TypeScript. El ID de los participantes y el ancar del reloj que el anfitrión entrega se introducen en la verificación SDK. La certificación de los participantes, la sincronización del reloj, la entrega de comunicaciones y el restablecimiento de obstáculos específicos del producto requieren un examen individual de adecuación.

Rust SDK se refiere a los activos, el resumen de los resultados, la sesión preparada y la evidencia del paquete. `rustReaderEvidence`. La cobertura actual se indica en el [Catálogo de funciones del SDK](../../../../sdk/features/README.es.md).

Esta tabla muestra los setenta puntos de entrada conceptuales en el Acuerdo OSTF 5.4 SDK adoptado para el trabajo de ejecución. No es un perfil de implementación y no es prueba de que estas APIs ejecuten. Los nombres de métodos son conceptuales; Python, TypeScript y los vínculos posteriores pueden utilizar sus convenciones lingüísticas mientras conservan semánticas observables.

El [SDK alcance](../../../../sdk/SCOPE.json) Los registros observaron las versiones de Windows x64, las versiones Core y Manifest, y las operaciones limitadas cubiertas por la auditoría del paquete instalado. El alcance no incluye las reclamaciones de conformidad de los módulos nativos. El [El estado de desarrollo](../../../../STATUS.json) Los registros funcionan más allá de esos casos de auditoría.

<a id="1-seventeen-entry-points"></a>
## 1 . Sete puntos de entrada

La verificación local de 2026-11-28 llevó a cabo la construcción formal de TypeScript 5.9.3 y 45 pruebas de salida integradas, más 36 pruebas de Python 3.13.9. Instalados localmente npm y los edificios de ruedas tanto pasaron los test de fumaje de Validator y Converter, incluyendo el exitoso caso de auditoría PCM y seis casos compartidos de diagnóstico CLI. Estos resultados cubren las acciones realizadas y se registran en `STATUS.json`.

Ambos SDK leen Implementation Profile 1.0, cotejan una oferta y resuelven afirmaciones y observaciones de Reproducibility 1.0. Verifican los bytes de los recursos, la igualdad de bytes o valores JSON y el error máximo absoluto o RMS de WAVE PCM con signo de 16 o 24 bits empaquetados en intervalos compatibles. El estado declarado se contrasta por separado de los valores y dominios de medición. Las verificaciones opcionales cubren bytes y enlaces de dependencias, referencias de procesos y entornos, artefactos de entorno y bytes de métodos o protocolos externos. Quedan pendientes otros decodificadores PCM y la negociación en ejecución.

La inspección de referencia de Baseline Special Tracks 1.0 se autoriza en ambos SDKs, comparte los controles de propiedad vocal con el proyecto Core y se conecta a la validación de OSTFP y CLI de base. TypeScript verifica las referencias de letras/voice/chorus, las colisiones con los IDs de nota y alternado-título, una nota de rendimiento no resuelta y la preservación exacta del puntuación en un viaje redondo de OSTFP. La revisión de los resultados del candidato C++ también rechaza las colisiones de identificación especial de rasgos con declaraciones de núcleo seleccionadas. Ubuntu y macOS CI 46239525070 confirmaron la rechazo cuando un título alternativo de la canción reutilizó el ID de perfil. El seguidor CI 46239773895 también confirmó que el mismo ID en un campo de puntuación opaco no cambia la visión general de ningún sistema operativo. CI 46240003804 confirmó que se rechaza un ID de candidato de Clip Choice y que un ID distinto permite leer la misma revisión en ambas plataformas. El candidato nativo C++ CI 46240211757 también confirmó la rechazo de duplicados Note IDs a través de los clips en Ubuntu y macOS. El seguimiento ronda 46240352954, 46240419559 y 46240480301 verificados duplicados Clip IDs a través de las pistas, Clip-Track colisiones y Section-Track colisiones en ambas plataformas. C++ CI 46240620609 confirmado rechazo de las colisiones de Voice-Track ID en ambas plataformas en el Paseo de lectura de Tracks Especial. CI 46240737614 confirmó la rechazo de una referencia explicita no resuelta de Performance Vocal en un candidato con Tracks Especial en ambas plataformas. En Ubuntu y macOS, CI 46241157184 verificó las referencias líricas y alineaciones y una puntuación positiva sin perfil; CI 46241230316 y 46241314997 verificó la propiedad vocal explícita y la rechaza de las notas fonémicas. Ubuntu y macOS nativo CI 46241702278 verificaron tanto los puntos finales de la puerta de la pista como la intensidad respiratoria normalizada. Ubuntu y macOS CI 46241791277 han confirmado el rechazo de una voz de rendimiento vocal no resuelta cuando el bloque de letras está ausente. Ubuntu y macOS CI 46241991617 confirmado aceptación en el máximo seguro Clip final tick y rechaza un tick más allá de él. La cobertura exhaustiva del nombre del espacio heredado de ID Core permanece abierta.

La etapa 5.4 OSTFP Validator ahora invoca la comparación de contexto de generación activa limitada después de los controles de intercambio. Compara documentos musicales exactos y dependencias resueltas bajo los límites de paquete existentes. Esta cobertura se aplica a la frescura parental/snapshot y deja abierta la completa conformación de cambio de generación.

| Punto de entrada conceptual | Etapa Planificada | Primera implementación limitada | Evidencia/comportamiento necesario antes de anunciar la acción correspondiente |
|---|---|---|---|
| `openProject` | M1 | Partial: Metadatos de núcleo 5.4.0 y bajetas originales; conectados ZIP32 y ZIP64 con descriptores de datos, hashes de miembros Manifest 1.4.0 y enlaces de recursos locales explícitos. Se autorizan las formas cerradas manifiestas, las identidades complementarias reconocidas y la verificación de la colisión de carretera Unicode 15 ZIP. Las declaraciones de recursos, las omisiones vinculantes explícitas y el gráfico de dependencia de los recursos de reproductividad son autorizados. Los sitios de referencia seleccionados Expresión y DSP reportan el estado vinculante local. Las referencias de DSP también reportan problemas de coeficiente de longitud y metadatos de muestreo-venda declarados para la inspección gráfica directa. La selección estática de dispositivos portátiles, los puertos tipados, los ciclos instantáneos, la ancestración de producción autorizada y las ramas de los loop están cubiertos por informes limitados. La propiedad de la slot de producción, la anchura de efecto/utilidad y las entradas de cadena lateral requeridas se inspeccionan estatisticamente. El gráfico declarado de ruta de producción informa de enlaces no resueltos y ciclos combinados. La Selección de la Región de audio salvada informa de los requisitos de fuente directa y separa a los candidatos y los resultados de comp inactivos. Los cheques de la asociación de rendimiento nativo y retenidos preservan su disponibilidad y selección independientes. Finite Audio Visits han descubierto la selección de Comp, los rasgos Tick relacionados con la fuente y la visita, los marcadores fronterizos y las coordenadas del marco ideal y nativo, y la exhausción de la ventana declarada nativa. Los lanzamientos de audio en vivo gratuitos soportan las entradas de selección que se suministran por el llamador y los fallback explicitamente salvos. La automatización de la producción se puede solicitar en Ticks de fuente original y combinada con la selección de Audio Region y dispositivo salvado para inspección previa de reproducción local, incluyendo puertas limitadas de salida/envio/sidechain, accesibilidad maestra y selección de fuente Solo/SoloSafe. Una consulta de visita final limitada combina la elección Comp, la fase original y el estado de producción en el Tick mapeado, con una elegibilidad separada de Core Track. Los esquemas de carga completa, el estado de reproducción temporal combinado y la lectura semántica más amplia permanecen abiertos. | Retener originales, diagnosticar combinaciones familiares no apoyadas y recursos desaparecidos, impide la mutación de caller del estado congelado; no hay reproducción implícita. |
| `describeCapabilities` | M1 | Ambos SDKs declaran ofertas limitadas para la conversión Lite independiente, la muestra de expresión de fuente-horario, las propuestas de velocidad, la rendición de ganancias / retrasos en serie y las observaciones de igualdad envasadas. | Compare la familia, versión, acción y limitaciones de la oferta elegida contra la entrada real. |
| `selectOffer` | M1 → M4 | Selecciona un encuentro declarado y informes de ofertas examinadas, versiones de módulo y familia exactas, direcciones Lite fixas, límites declarados y disponibilidad de dependencia. | Resuelve vocabularios adicionales de características y dependencias externas en vivo dentro del alcance apoyado real del host. |
| `makeInventory` | M4 y Eficiente Exchange 1.0.0 | Crear un catálogo y un original de BoundInventory de todos los proyectos fija 5.4 y snapshots de música. Además de la historia conocida de los padres, las proyecciones también se ofrecen en ambos SDK. | Confianza con todos los miembros. En la proyección se mantienen los activos que pertenecen a Score, Production, Expression y DSP. La extensión que puede depender de otros roles y historias es una revisión. |
| `readBlobRange` | M4 y Eficiente Exchange 1.0.0 | Conexión de las solicitudes de recepción de TypeScript/Python y el suministro de bits permitido del anfitrión para responder a las solicitudes `blobChunk` Creación de . | Identificar el activo completo con los hashes de la zona, el respaldo y la zona. Los derechos de acceso y almacenamiento son gestionados por el anfitrión. |
| `readFragment` | M4 | Explicar las selecciones JSON de un inventario pintado. | Valores seleccionados exactamente y cobertura honesta de omisión/dependencia; fragmentos nunca se mascaran como proyectos completos. |
| `makeProposal` | M4 y Eficiente Exchange 1.0.0 | Crea un original de propuesta que puede ser reexaminado en el lado del receptor desde dos snapshots musicales cerrados. Cambios en los documentos y activos, permiso y protección de los indicadores. | Los catálogos se entregan por separado y los activos necesarios se transferirán con un trabajo completo. La receta de la parte de envío no se ha implementado. |
| `stageProposal` | M4 | Local limitado estancamiento bajo la autoridad de alojamiento. | Reconstruye el estado completo propuesto, distingue esperado / pronto / rechazado, mantiene la identidad de la transacción y deja la música activa sin cambios. |
| `queryTransaction` | M4 | La tienda de transacciones / ingresos local. | Estado monotónico, identidad exacta de la propuesta, expiración explícita / resultado desconocido; una consulta nunca crea un nuevo edito. |
| `commitProposal` | M4 | Compromiso atómico de una propuesta local totalmente estándar. | Recoge la base actual, el alcance y los vínculos; se aplica una vez con un resultado duradero; la base antigua y la identidad duplicada/conflictante son explícitas. |
| `discardProposal` | M4 | Cancelar/Redirigir las etapas no confirmadas. | No descarta un estado aplicado o elimina los activos en vivo compartidos; actúa con la carrera de compromiso / discard y el resultado desconocido de acuerdo con el protocolo. |
| `expandLite` | M3 | Exact Lite 1.0 para adoptar el mapa de Core 5.4. | Identificaciones prescritas, defectos, conversión de tick, orden de arrendamiento, secciones/cordos y omisiones; no se inventó nota vocing o phoneme timing. Un futuro objetivo 6.0 necesita su propio mapa definido. |
| `collapseToLite` | M3 | Subset representable estricto y modo de proyección/perdición explícito. | El informe de dirección y pérdida cubre datos musicales/proyectos no apoyados; mantener el anexo original no hace que la proyección sea sin pérdida. |
| `interpretExpression` | M4 después de M2 | Un vocabulario/mapping explicitamente identificado y su propuesta numérica. | Unidades, escapes, visitas de actuación y conflictos de igualdad de prioridad resueltos según se especifica; no hay reescritura canónica-música oculta o escala emocional universal. |
| `renderPortableDsp` | M6 o un milenio posterior seleccionado por separado | Comenzar con el soporte primitivo/dominio nombrado y un contrato numérico/tempo explícito. | Procesamiento compatible actual, entradas/estado, latencia/tila y renderizador seleccionado; leer un gráfico o devolver un WAV almacenado no es una implementación de renderización. |
| `submitGeneration` | M4 | Cliente de intercambio de empleo/candidato para un protocolo/oferta exactamente apoyado. | Solicitud/capacidad/identidad del proyecto, reglas de estado y cancelación, cierre del candidato y separación clara de la adopción. Un cliente no es un motor local. |
| `recordObservation` | M2 gestión de registros; M4/M6 integración de curso real | Conservar/leer registros y proporcionar un camino de autorización para recibir datos reales observados. | El origen, los artefactos, el medio ambiente y el resultado real son explícitos. Las fiestas esperadas permanecen `not-run`Los llamadores no pueden silenciosamente relabelarlos como observaciones medidas. |

El contrato original de SDK no requiere todos estos puntos de entrada en una biblioteca o todos a la vez. Los asistentes idiomáticos adicionales, como el ahorro/exportación, pueden introducirse con un comportamiento documentado; no deben cambiar el contrato nativo ni implicar operaciones no apoyadas.

<a id="2-moduleaction-matrix"></a>
## 2 . Modulo / Matriz de acción

El siguiente es un mapa de prioridad de desarrollo, no un informe de capacidades apoyadas. Las acciones nativas permanecen independientes: `read`, `preserve`, `write`, `edit`, `render`, `generate`, `convert`, `exchange`.

| Módulo | Primer objetivo de desarrollo útil | Trabajo que permanece independiente |
|---|---|---|
| `basic` | M1 limitada inspección y exportación de original-byte; M2 descubierto canción-referencia validación comenzó. | Interpretación de módulo completo, versiones exactas y límites de entrada más grandes. |
| `midi` | M2 Nota explícita/evento/tempo de interpretación y ediciones descontadas. | MIDI dirección de importación/exportación, realización de rendimiento y selección de sonido-motor. |
| `notation` | Conservar desde el inicio los datos y referencias intactos e interpretar lo que requiera cada edición. Los [anfitriones de referencia MusicXML](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save) coinciden en guardados en conflicto, deshacer y rehacer exactos y comprobantes SQLite para Core independiente y OSTFP con enrutamiento estático. Los [ejemplos de guardado con varias regiones](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save) verifican una nueva revisión tras guardar solo el manifiesto, sustituir un WAV o mover una región. La [verificación sin conexión de capturas de DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture) comprueba cinco estados OSTFP y diez WAV previos al fader a 12 kHz o 48 kHz, con sus muestras PCM y su estructura RIFF. Los [casos de diagnóstico y la guía en cuatro idiomas](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture) se prueban a 12 kHz y 48 kHz en la verificación de develop para Ubuntu, con un informe por frecuencia. El adaptador local puede exigir el historial de guardado y ambas aprobaciones de temporización con `--require-evidence`. | Captura y salida de audio de una DAW independiente, otros estados de Production dependientes del tiempo, conversión automática de MusicXML y desarrollo de visualización y maquetación de partituras. |

La API Conversion de TypeScript, JavaScript y Python ofrece la vista previa y prepara el tempo inicial de MusicXML 4.0 sin comprimir para un score Core 6.0.0 existente. La prueba de distribución compara los informes, los bytes exactos de los candidatos y las ubicaciones de las omisiones. [API de tempo inicial](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

Los paquetes instalados comparan el rechazo estricto de la dinámica de reproducción y el candidato de tempo parcial cuando se permite omitir el pedal en el elemento sound seleccionado. [Guía de conversión](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

TypeScript, JavaScript y Python permiten preparar y previsualizar una repetición finita de MusicXML en Core independiente o en un OSTFP acotado con un mapa explícito de compases. Para el enrutamiento estático y el caso de grabación PCM nativa, las instalaciones aisladas coinciden en la vista previa y los bytes del ZIP candidato. [API de importación de repeticiones](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

El lector de repeticiones de MusicXML deriva un orden de reproducción acotado para una repetición explícita con primera y segunda volta opcionales. La prueba comprueba que el orden calculado concuerda con las posiciones de notas reproducidas mediante las visitas de Core. Quedan por convertir las repeticiones múltiples o anidadas, los saltos y la concordancia parcial entre partes. [Lector del orden de repetición](../examples/sdk/musicxml-playback/README.md#repeat-order-reader)

El lector MusicXML también construye un plan de visitas de Core con ticks exactos al indicar el PPQ de destino. La referencia verifica el comportamiento del cursor con acordes y notas de adorno, backup y forward entre voces, cambios de divisions entre compases, la coincidencia de las partes y el rechazo de longitudes de compás en ticks fraccionarios. [Rangos de origen de las visitas de Core](../examples/sdk/musicxml-playback/README.md#repeat-order-core-visits)

La referencia para Core independiente prepara un plan aprobado con los ID explícitos de compás de Notation y sección de la línea de tiempo. Verifica los rangos de origen y los tres resúmenes de entrada, conserva los demás bytes de la partitura y comprueba el resultado con el lector de visitas de Core. [Previsualizar y preparar una repetición](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)
| `vocal` | Conserva las voces, las voces y las referencias de la pista especial. | Ediciones líricas/fonémicas alineadas, motores de canto externos y resíntesis real. |
| `audio` | Conserva los bajos de fuente y los descriptores sin decodificarlos o ejecutarlos. | Ejecución de la región/plano de edición, operaciones de plazas, aislamiento de fuentes y dominios explícitos ejecutables. |
| `production` | Conserva los canales, dispositivos, rutas, automatización y alternativas inactivas. | Redes de orientación, selección Take/Comp, procesadores reales y reproducción. |
| `generative` | M4 solicitud/candidato lectura/escritura/intercambio cliente. | Ejecución del proveedor, generación real, evaluaciones de resultados y adopción autorizada de host. |
| `expression` | Conserva las dependencias de la compañía y vocabulario exactas. | M4 Interpretación limitada y edición concreta aceptada. |
| `portable-dsp` | Conserva el gráfico/resources y la selección explícita. | M6 ejecución real por dominio primitivo, condiciones numéricas y alternativas de rendimiento retenido. |
| `reproducibility` | Conservar la distinción de reclamación/observacin y las identidades de evidencia exactas. | Recuerda los rayos reales o las comparaciones sólo cuando ocurren. |
| `lite` | M3 expansión, luego colapso independientemente vinculado. La proyección independiente Score-único ya está escrita. | Versiones de destino nativas adicionales sólo después de que se haya definido su mapeo. |
| `efficient-exchange` | M4 Recursos locales / inventario / implementación de transacciones. | Adaptadores de transporte de red, implementación y interoperabilidad real multiparty. |

Preservar un compañero opaco no establece semántica `read` de ese módulo. La edición de una referencia de núcleo puede requerir la comprensión de un compañero incluso si el UI sólo cambia una nota. Cuando esa relación no se apoya, un SDK limitado rechaza o engrandece la operación con explícito tratamiento de pérdidas en lugar de silenciosamente borrar datos.

<a id="候補coreの曲名副題編集と54互換投影"></a>
### El nombre de la canción y el título secundario del candidato Core y la proyección 5.4 compatible

| Entrada | Operaciones de TypeScript y Python. | Condiciones de respuesta |
|---|---|---|
| Candidato único OSTF | Substituir el nombre de la canción, añadir, reemplazar y eliminar los subtitulos, y responder a la proyección en 5.4 de un solo core. | Para editar el SDK se requiere el SHA-256 y el director de trabajo. El convertidor devolve los identificadores de entrada y salida y se niega a escribir sobre las fuentes existentes. La proyección requiere la total coherencia entre el rango de respuesta de 5.4 fijo y la reintervención. |
| Candidato OSTFP | Cambiar el nombre de la canción de Score en el paquete y añadir, sustituir o eliminar los subtitulos. Actualizar la vinculación de los documentos dependientes y proyectar los activos y documentos correspondientes a 5.4. | Para las condiciones de los documentos dependientes de cada operación, consulte la referencia API. Render de almacenamiento, pruebas y sesiones preparadas tienen condiciones individuales. |

En el examen de adecuación de los candidatos, los documentos complementarios arbitrarios de la declaración Manifest de DSP portátil fijo 04 y el trabajo completo se conformaron después de la edición de los candidatos y después de la proyección a 5.4. En Windows, los dos SDK ZIP de proyección SHA-256 coincidieron. El test de regreso también ha sido exitoso con la distribución aislada CI 46255458309 de Ubuntu 24.04 y macOS 15. El camino para recuperar completamente el ZIP original de los candidatos, evitando la adición arbitraria no respondiente en la historia, también se confirmó en la distribución de la separación de ambos sistemas operativos CI 46256197194. Eliminar los documentos de evacuación de la salida 5.4 en su estado actual y devolver el ID de la historia se verificó en ambos SDK de Windows. La entrada que añade solo la modificación a JSON y anuncia el SHA-256 antiguo, ambos SDK `SDK.INVALID_MANIFEST` y se negó. El caso de rechazo también pasó a través de la distribución aislada de Ubuntu 24.04 y macOS 15 CI 46255726775 .

En el examen de distribución CLI, que utiliza el ejemplo de DSP portátil fija 04 se compara con un bit completo el resultado de 5.4 proyectado por OSTF y OSTFP para la edición de los nombres en el mismo cuadro candidato y la adición, reemplazo y eliminación de los subtitulos.

<a id="3-capability-record-requirements"></a>
## 3 . Requisitos de Capacidad

Cuando se realiza una operación, grabar al menos lo siguiente en la documentación de implementación y, cuando autorizado, el perfil nativo de implementación:

| El campo o el hecho | Tratamiento requerido |
|---|---|
| Implementación de identidad/versión | Nombre del código actual de liberación/construcción que se describe. La versión de inicio, la versión de especificación y la versión SDK permanecen separadas. |
| Documento de familias | lista exacta de las versiones apoyadas, no `latest`, una tarjeta salvaje, o una familia 6.0 futura asumida. |
| Operaciones | Sólo se incluyen las acciones que se realizan en ese ámbito. `read` No implica `edit`, `render` o `generate`. |
| Capacidad completa / limitada | Estadales de construcciones, direcciones de conversión, primitivas y dominios. Un tipo de ayudante o esqueleto de parser no es un soporte de módulo completo. |
| Límites | Declarar límites operativos en las unidades relevantes; devolver un error límite en lugar de un éxito truncado. |
| Dependencias | Identificar los procesadores, activos o permisos actuales disponibles / no disponibles / desconocidos sin otorgar autoridad. |
| Ofertas coherentes | Las combinaciones de Estados realmente apoyaron juntos. Un consumidor no debe combinar ofertas no relacionadas. |
| Base de evidencia | Uso `self-declared`, `authored-fixture` o `reported-observation` de acuerdo con la base real. Un solo archivo de fuente no proporciona observación de tiempo de trabajo. |

El propio plan de cobertura de la SDK utiliza milenarios, no la normativa `claims`/`offers` de forma. No serialize este mapa de ruta como un perfil de implementación. Un requisito de conformidad de módulo estándar requiere la estructura nativa y semántica correspondiente completa.

<a id="4-testfixture-design-for-later-work"></a>
## 4. Proyecto de prueba/fixtura para trabajo posterior

Los casos deben distinguir el comportamiento que las implementaciones podrían confundir de otra manera:

1. Bytes originales versus un valor JSON reserializado con diferentes espacios blancos/orden.
2. Un archivo original conservado versus un nuevo ZIP que contiene cargas de pago iguales a los miembros.
3. Un buffer de llamador mutable en comparación con un manual de proyecto / solicitud inmutable.
4. Un campo entendido versus una extensión conservada opaca.
5. Un proyecto completo versus un fragmento que no tiene dependencias protegidas o requeridas.
6. Una oferta coherente versus una unión de capacidades incompatibles.
7. Una base actual versus una base antigua después de la expresión o DSP cambió.
8. Un candidato recibido versus un candidato adoptado en el proyecto de acogida.
9. Una observación planificada/esperada en comparación con un resultado obtenido.
10. Una forma de onda mixta con etiquetas de notas versus componentes de fuente editables independientemente.

Utilice las fixturas exactas autorizadas 5.4 como material de fuente, pero no importes sus resultados esperados como pases recién medidos. Durante las verificaciones posteriores autorizadas, el lenguaje de registro/tempo de lanzamiento, la revisión del código, las identidades de fijación, el comando y el resultado. Bajo una instrucción de no verificación, preserva los mismos casos y marca la ejecución `not-run` sin bloquear la implementación autorizada.

<a id="5-sources-and-version-boundary"></a>
## 5 . Fuentes y versión límite

- [Contrato de SDK adoptado, secciones 2 a 10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [Profilo de implementación adoptado, secciones 3–10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [Plan de desarrollo actual](DEVELOPMENT_PLAN.ja.md)

Ambos SDKs implementan una previsión inofensiva y la sustitución de un valor de subtitulo estándar de Core 5.4.0 existente, compartiendo el camino de preparación de byte. La inserción de subtítulos y la eliminación explícita tienen previstas e escritos inofensivos para el núcleo independiente y el mismo alcance limitado de OSTFP. Ambos SDKs también implementan una previsión y reemplazo de subtitulos OSTFP sin registro para el mismo compañero vinculado que el autor del título, y reemplazo de título independiente encendido al original SHA-256 y largo byte. Esta operación conserva todos los bytes de fuente fuera del token de valor de título y devuelve un artefacto de byte separado. Preview comparte el camino de reemplazo y informa las identidades originales y resultantes, los títulos previos y propuestos, y los indicadores cambiados. El título del paquete previene el inventario afectado por los digestos de puntuación y producción y los descriptores del documento Manifest, y comparte la preparación del miembro de la escritora para predecir los digestos de destino cuando la revisión es innecesaria. Ambos SDKs también comparten los controles de tamaño y límite de salida de ZIP32 almacenados entre la previsión y la escritura. Los documentos de paquete y historias requieren una revisión antes de la edición del paquete. Ambos SDKs implementan un reemplazo de título mínimo de OSTFP que actualiza la digestión de puntuación en Manifest y emite almacenado ZIP32. La variante de activo-activo conserva los bajos miembros locales originales y los descriptores vinculantes. Ambos SDKs implementan un reembolso de título sin registro para las compañías actuales Production 0.7, Expression 1.0 y Portable DSP 1.0. Actualizan los pinos de puntuación apoyados, cualquier pino declarado Expresión o DSP Producción, y los digestos afectados Manifest. Las extensiones de Opac, los informes de expresión, las alternativas de renderización de DSP y los datos del modelo de audio de Production permanecen revisados únicamente.

Las referencias se hacen disponibles después de `python tools/bootstrap_baseline.py`. Todas las futuras modificaciones 6.0 deben ser rastreadas a una decisión de proyecto real y la vinculación de versión apoyada. La existencia de este plan no define un nuevo formato de cable.

Ambos SDKs implementan inspección de eventos de tracción fija sin verificación con la selección materializada de MIDI Comp Core. Las elecciones actuales de clip con la adhesión a un grupo se implementan y no se identifican. Ambos SDKs reportan alertas de entrada MIDI externas no registradas para el autor elegible CC, Program Change y Pitch Bend antes de un curso continuo de fuente, con una búsqueda lógica de Bus salvada y una resolución de canal limitada. Los diagnósticos de la clave de orden de entrada cubren el cambio de control no dirigido, el cambio de programa y el Pitch Bend, con conexiones y rutas no resueltas informadas. Ambos SDKs exponen el valor final explicitamente escrito para cada parámetro de entrada apoyado en una ruta lógica resuelta, con las claves finales ligadas que se dejan no resueltas. Ambos SDKs reportan asociaciones de entrada no registradas Bank Select y Program Change. El estado del dispositivo completo permanece deferido. Ambos SDKs implementan partículas de mapas de MIDI Comp y controles de referencia de fuente para pistas fixas. Ambos los SDKs comprobarán la intersección de anchura de la sección del grupo Core Take y las referencias de los padres acíclicos de grupo-local. El pasaporte de evento de pista fija verifica las referencias de selección de Visit Core, incluidas las superridas fuera del Plan o Visit deseado. La inspección Audio Visit de la producción comparte el mismo par salvado y superado y verifica el intervalo de fuente y valida los IDs de Audio Comp de grupo-local. Core MIDI y Production Audio Visit inspección comparte Sección anchor y parent toma validación. Ambos SDKs inspeccionan la cobertura de Production Audio Comp, las referencias de la región y la presencia de producción materializada. Ambos SDKs comprobarán las junciones de transición de Audio Comp, la cobertura de Tick del candidato autorizado, la cubierta de ventanas y la compatibilidad de modo de salida. Para las regiones de producción, ambos SDKs comprobar que cada sobrecopa de producción se ajusta a una transición lineal declarada y sus ahorros de fade-out y fade-in. Tanto los SDKs controlan los números de fade de candidato y de salida y las ventanas de marco contra los metadatos de audioSource declarados, incluidos los resultados renderizados. Ambos SDKs reportan correspondencia de fase de cultivo limitada para las salida de la moda de las regiones sin transición con una única asignación de candidatos. Los informes de cultivo distinguen la igualdad de ganancias almacenadas y fade-envelope, exponen puntos finales racionales exactos y identifican fades parciales que los campos de la Región no pueden representar. Ambos los SDKs controlan la sobrecarga de candidatos dentro de un Audio Take, la sobrecarga de Grupos de Audio Take en un solo canal de producción y las Regiones no gestionadas que cruzan una gama de grupos. Ambos SDKs validan las políticas en vivo salvadas y la secuencia de historia de selección en la inspección Core MIDI y Production Audio Visit, con el Resolución en vivo de audio compartiendo la misma validación. La inspección de Visit Core verifica las identidades de grupo, los ID de tracción del propietario y las selecciones activas salvas incluso fuera de la reproducción fija. Los inventarios de reproducción de audio reportan invalidez a los propietarios del canal Take Group y mantiene diagnósticos activos ausentes. Ambos SDKs exponen un vinculado Core Take Group Validator para grupos y IDs Comp, poseen Track, guardaron la selección activa y guardaron los superficies de Visit finito. Los Validadores de Núcleo y Producción comparten los cheques finitos Visit y rango de fuente. El standalone Core Validator informa sobre la selección de Clip Choice, las referencias de los candidatos, los conflictos de propiedad y los diagnósticos de dependencia limitados. El Validador independiente resuelve las dependencias actuales para todos los tipos de Core 5.4 ref. Las dependencias no actuales se conservan sin requerir resolución de referencia en vivo. La inspección de visitas fija utiliza las mismas verificaciones de dependencia y informes afectados a las pistas fija como no apoyadas cuando las dependencias compartidas de Clip Choice no se resuelven. El paquete de informes de Validator salvó problemas de selección de la producción de audio con los caminos de miembro y los punteros JSON, incluyendo las referencias salvas de la visita de audio y los diagnósticos de selector de fuente. El núcleo y el paquete Validadores adjuntan los indicadores a la política de vida, el historial, el ancho de sección y el diagnóstico parental. Ambos Validadores también reportan conflictos de intervalo de grupo y candidato, candidatos ausentes o fuera de rango, y materiales no gestionados que intersectan un grupo. Ambos Validadores también informan de los hallazgos de mapa Comp, las sobrecargas, los intervalos fuera del grupo y las referencias de fuente o silencio inadecuadas. Verifican la presencia de salida materializada y la propiedad local, la reutilización de la adhesión gestionada, las banderas salvadas y los clips de salida MIDI superlapping. El Validador Core verifica los puntos finales de enlace de nota y las parejas duplicadas, los ID de salida independientes de nota y las puertas de salida elegibles contra el silencio explicito de Comp. El paquete Validator comparte la ventana de transición de Audio Comp, los sobrelapos materializados y los controles de fadas con la inspección de Audio Visit. Los diagnósticos de fado y fuente-venda de la Región gestionada apuntan a la Región individual o al campo de activos declarados. Los diagnósticos de cultivo de paquete apuntan a la correspondiente región de producción y incluyen la prueba de comparación limitada. La cobertura de fuente descodificada y la correspondencia de cultivo de transición permanecen pendentes. También controlan la sobrecopa de Clip dentro de cada Take o Comp, sobrecopa de grupos en una pista fija y los Clips no gestionados intersectan las ramas de grupo. También controlan los enlaces de las notas MIDI Comp y activan puertas de probabilidad no cero contra el silencio explícito. La correspondencia de salida de Comp completa y la restauración del estado MIDI externo permanecen desviados.

M3 comienza con una expansión de valor lógico Lite 1.0.0 inexacta en ambos SDKs. Emite core 5.4.0 timeline, armonía, melodía y letras intime según las reglas pinadas. Ambos SDKs también decodifican las entradas UTF-8 limitadas, conservan el artefact original, rechazan las llaves duplicadas y rechazan la rotación numérica en una red de tiempo válida. La serializacin opt-in devolve los bajos core limitados y las identidades de fuente/output. El estricto colapso de la lógica-valía está implementado y no se define. La conversión de byte estricta de manera independiente devuelve los bytes de fuente conservados, la producción limitada y ambas identidades. Ambos SDKs exponen hallazgos estructurales vinculados con códigos de razón y pointers de fuente JSON. El estricto colapso ahora acepta un OSTFP limitado de puntuación-sólo con un ID de proyecto explícitamente identificado de la caza y el título redundante. Conversiones de byte estrictas exitosas pueden emitir informes de implementación vinculados a artefactos reales. Los informes limitados rechazados y la proyección de metadatos de canciones expresamente autorizada son autorizados y no modificados. El análisis exhaustivo de pérdidas para la proyección general sigue pendiente.

Los rechazos estructurales estrictos de byte-collapse pueden llevar un informe de ejecución rechazado que sólo cubre los hallazgos detectados. Parse y limitar fallos y un inventario exhaustivo de pérdidas permanecen fuera de este camino.

El estricto colapso de OSTFP ahora combina los hallazgos de rechazo estructural Manifest y Score en un único informe limitado, con cada tema asignado a su documento de fuente. Los fallos de validación del candidato pueden producir un rechazo coerente en la raíz de los resultados. Los diagnósticos de preparación de fuente y lugar exactos y la conversión de pérdida permanecen pendentes.

Construcción de candidata estricta ahora señala los campos de fuente para la medición, el ritmo, el tiempo de la sección, la posición del cordón/label, y el tiempo de nota/pitch/velocidad. Otros fracasos tempranos todavía pueden señalar al padre o raíz. La proyección permit-loss se limita a los metadatos explicitamente enumerados a continuación.

Ambos SDKs implementan proyección de permiso y pérdida inofensiva para los subtitulos de canción y las líneas de descripción expresamente nombrados y la línea de idiomas de nivel de canción. Recuerda cada campo eliminado y requiere una exhaustiva reexpansión del resto del documento. La proyección musical general y de los pérdidos de OSTFP sigue pendiente.

La expansión y el colapso de bajos pequeños comparten la guardia decimal de vuelta, incluido el ritmo. La serialization ahora emite UTF-8 Unicode en ambos vínculos, con límites de byte aplicados a la salida codificada. El número de los números puede diferir. Estas correcciones son inadecuadas.

Los vectores de desarrollo compartidos de Lite cubren los exponentes exactos y el tiempo racional, el rechazo de rotación numérica, el tiempo off-grid, las claves decodificadas duplicadas, la salida de Unicode y los límites en la longitud de UTF-8 byte emitida y un byte por debajo. Los dos puntos de entrada de prueba SDK existentes los consumen. Las expectativas autorizadas no se han cumplido.

El Python CLI expone la expansión local standalone Lite y el estricto colapso de Core, los archivos de informe de implementación opcionales y los límites de entrada/ salida/evento configurados. El SDK de TypeScript permanece disponible como biblioteca. El CLI es autorizado y no modificado.

Los vectores de desarrollo estrictamente colapsados compartidos registran la producción canónica de Lite, las identidades de fuente y de salida en los informes completos, los informes rejecidos únicamente por la fuente y la captura de pruebas de 64 encontrados. El perfil de pinchado Lite distingue expandiéndose del colapso. Estos vectores no están ejecutados y cubren un núcleo independiente; los envases de paquetes y las omisiones autorizadas todavía necesitan vectores compartidos.

Los casos de desarrollo compartido ahora cubren la identidad de archivo mínima de OSTFP, los hallazgos combinados de Manifest y Score, y las omisiones de metadatos explícitas con rechazo cuando se requeriría una omisión no declarada. TypeScript cubre la salida de ZIP32 almacenada en SDK y los autores de Python su entrada con la biblioteca estándar de escritores ZIP. La ejecución está pendiente.

M4 tiene un inventario ineficiente de Exchange 1.0.0 que no está verificadoRequest inspección en ambos SDK. Valida el envase de la solicitud y la carga de pago, mantiene los bajos originales y no cumple con la solicitud. La inspección obligatoria de Standalone BoundInventory y declarada de cobertura de miembro son autorizadas y no registradas. Los bytes de miembros locales opcionales se verifican contra las identidades declaradas, con una comparación separada de la visión del Manifiesto. Los puntos finales vinculantes y la unicidad clave se verifican en el nivel del Manifiesto. Los SDKs ahora inspeccionan las declaraciones del lado de los recursos en documentos verificados por identidad local y reportan evidencias per-binding. La validación de la dependencia nativa completa y las operaciones de transacción siguen pendiente.

Para la verificación M3 local cuando sea permitido, comproba la expansión de Lite y el estricto colapso independientemente contra las fiestas compartidas, luego comproba las identidades de informe exitosas / rechazadas y el CLI de Python para la conservación de los archivos existentes. Los vectores autorizados no establecen conformidad en dirección.

El envase de respuesta de inventario de Exchange Efficient ahora se inspecta en ambos SDKs. Los vectores de autor compartido cubren el envelope y los bytes descodificados, la disponibilidad local y la evidencia vinculante, y el rechazo de un valor de lectura incorrecto. La ejecución está pendiente.

Ambos SDKs tienen una solicitud de bloqueo de intercambio efectivo sin registro y una inspección de respuesta para rangos de byte explícitos. Un único chunk de rango completo también verifica todo el digestión. La asamblea de batch verifica la coherencia de la cubierta completa y la digestión final de todo el bloque. El estado de transferencia persistente y el servicio de rango limitado están pendentes.

La autorización de respuesta de alcance local de intercambio eficiente se implementa y no se verifica. Los vectores de blob compartidos captan sobrelapas fuera de orden, sobrelapas conflictivas, escasos, blobas vacías y fallos enteros. La integración de estos vectores con los puntos de entrada de prueba SDK sigue pendiente.

Las fiestas de montaje de blob compartidas ahora alimentan ambos puntos de entrada de prueba SDK. Ambos SDKs también inspeccionan la síntesis de fragmento limitadoRequest, incluida la síntesis de ruta exacta y punter plano y la referencia opcional de la entidad común. Resolución y cobertura de dependencia se mantienen. Estos caminos son ininterrumpidos.

La construcción de carga de fragmento local ahora soporta indicadores claros en los documentos de puntuación y compañeros verificados por identidad. Node 24.19.0 realizó 13 pruebas de tiempo de conducción de fuente, incluyendo selección, omisión, cobertura de dependencia incompleta y límites de carga. La verificación de tipo, la verificación del paquete compilado y la ejecución de Python están pendentes.

La inspección de la cubierta de respuesta de fragmentos y la corroboracin de código Core Track/Section ID están autorizadas en ambos vínculos. Node 24.19.0 pruebas de tiempo de funcionamiento fuente pasaron 13 casos incluyendo una respuesta válida y el rechazo de entrada duplicada. El destinatario puede comparar los valores devueltos con documentos locales exactos y informes de evidencia por entrada. La generación local lista las dependencias de activos directamente vinculadas para los selectores de recursos nucleares apoyados. El cierre de la dependencia transitiva permanece ininterrumpido.

Ambos SDKs implementan reconstrucción standalone de Exchange Efficient BlobRecipe desde entradas locales inmutables explícitamente. La ejecución de la fuente de TypeScript cubrió la reconstrucción exitosa y las entradas desaparecidas, equivocadas o excesivas. Se implementan el envelope de propuestas vinculadas y la inspección vinculada de bytes, incluyendo la identidad de snapshot y la adhesión de salida de receta de resultado cuando se suministra. Se inspeccionan la forma del documento y el descriptor de los activos, la sintaxe de los indicadores y la contabilidad de los miembros cambiados. Los documentos precisos suministrados se verifican contra los puntos de referencia de nivel de valor, y los cambios vinculantes Manifest se verifican para la atribución a los cambios declarados. La semántica y el estadio de los nativos permanecen pendentes.

El prefecto de recursos de propuesta local ahora inspecta los dos conjuntos integrados de miembros nativos a través del lector OSTFP existente, incluyendo los vínculos de recursos declarados y la exacta igualdad de Manifest. Se informó de la falta de identidades o los controles locales pasados. El estado de preparación del alojamiento, la retención duradera de los registros, el empate guiado por la receta y el compromiso atómico permanecen pendentes.

El prefecto de la propuesta local ahora reconstruye los blocos de resultados desaparecidos de las fuentes de copia completas y literales suministradas por el llamador. Se informa de que faltan las identidades de copia y se aprueba un presupuesto agregado para la reconstrucción. La aceptación de host, la retención duradera y la aplicación atómica permanecen pendentes.

Efficient Exchange tiene una tienda de transacciones por teléfono/servicio en memoria en ambos SDKs. Apoya la retención idempotente, la refresca local del prefixo, la aceptación explícita de los huéspedes y la retención de los registros terminales. Se implementan el estado de WireRequest/Discard parsing y ProposalStatus serialization. La recepción de estado ahora valida actualizaciones monotónicas y retransmisiones conflictivas. Se implementan las exportaciones de puntos de control vinculados al nombre y la restauración validada. Los escritores duraderos gestionados por el alojamiento, la protección de los rollback y las aplicaciones atómicas permanecen pendentes.

Ambos SDKs tienen un en memoria Eficiente Exchange referencia comité host con frescura musical-snapshot nativo, explícito homologación de host sincronizado, estado aplicado terminal y recepciones idempotentes. Se implementan solicitudes de compromiso limitadas y inspección y serializacin de los resultados relacionados. Se implementan exportaciones/restaurantes conjuntos y recuperación de recibos explícitas desconocidas. Los adaptadores SQLite proporcionan sustitución condicional de puntos de control atómicos y reconciliación de reconocimiento incerta. La integración del anfitrión debe ser publicada desde el punto de verificación confiable y proteger su almacenamiento; la integración completa de aplicaciones duradera sigue pendiente.

<a id="generation-exchange-11-の成果物照合"></a>
### Generation Exchange 1.1 de la generación.

Ambos SDKs examinan la conformidad completa de las solicitudes de 5.4.0 y el descriptor de ProjectArtifact del candidato con ZIP y se transmiten a la lectura de OSTFP existente. Se puede realizar la solicitud de trabajo de los miembros individualmente. Se ha comprobado en el caso de Node. Python ejecución, Submit completo, la integridad de los documentos candidatos y dependencias, el desplazamiento de empleo, la contratación no se ha confirmado o no se ha implementado.

5.4.0 Submit está establecido para implementar en ambos SDK Base64, el identificador de bytes, los valores de línea y los miembros seleccionados. Se ha comprobado el caso en Node. La elección automática de los pasaportes de almacenamiento, la verificación del significado total de la solicitud y la conexión con el candidato permanecen.

La solicitud de notificación de candidatos fija 5.4.0, la satisfacción del trabajo, el resultado de los compañeros y la solución de recursos directos de los estándares y de la salida se implementó en ambos SDK. La dependencia, la transferencia y el empleo permanecen.

Para el paquete interno de 5.4.0 Candidate OSTFP, verifica los identificadores de puntuación y producción en ambos SDK y las referencias directas conocidas. Se han comprobado los 12 criterios de salida en Node. La elección de la salida, la identidad del estado musical y la verificación de toda la dependencia permanecen.

En ambos SDK, se ajusta al ID de exigencia de salida de candidato fija 5.4.0 para resolver el contexto de salida de JSON Pointer. La identidad de la entidad, el rango de tiempo, la cobertura y el estado musical sigue siendo objeto de respuesta.

Comparar el contexto activo y la identidad de los documentos musicales principales y el vínculo directo del candidato ZIP en ambos SDK. El examen de la misma submit, la dependencia total de movimiento y la cobertura de salida permanecerán.

En ambos SDK se añadieron los requisitos de almacenamiento para los compañeros de Submit, la opción Capability y la oferta, y la solución de contexto estándar. Se mantiene la compatibilidad completa de Capability y la dependencia de movimiento.

De la Declaración de cobertura completa, un conjunto puro de JSON Pointer que coincide con todo el proyecto o totalmente en ambos SDK. EntityRef, el rango de tiempo, la recopilación parcial y la inclusión no se responden.

Resolver las referencias de la sección Core Track sin el propietario de la elección del candidato en ambos SDK. El tipo de entidad adicional, la referencia con el propietario y el rango de tiempo permanecen.

Verificar las zonas positivas para los indicadores de fuente y los indicadores de rendimiento de los indicadores de fin de orden de ambos SDK. El cuadro de descuento, el punto y el sonido real no se responden.

En los frame-source, se verifica el límite de marco de un total de PCM WAV vinculado con ambos SDK. Las fuentes de sonido de compresión y otras formas, el tratamiento de puntos permanece.

En el contexto estándar, los puntos de tick de la fuente/performance para insert/continue de los objetos de escritura se combinan en ambos SDK. La verificación de los puntos de marco y el rango de edición en la aplicación permanece.

Se añadió la tabla de respuesta de los candidatos Core y Production EntityRef a ambos SDK. Los modelos, notas y audio de referencia y la confirmación de ejecución cubierta permanecen.

Se añadió la tabla de compatibilidad EntityRef del modelo, notación y audio seleccionados a ambos SDK. Se mantendrán los controles de dependencia y la confirmación de la ejecución.

En ambos SDK, se combina el número completo de puntos de marco WAV PCM de insert continue. Otros formatos de audio, la verificación del rango de edición en el momento de la aplicación, y la dependencia de entityref permanece.

En ambos SDK se combinan las condiciones de entrada, la designación de reproductividad y los recursos explicativos de la salida, la evaluación y la capacidad de edición del candidato. El resto de las condiciones de seguimiento y la dependencia directa están en marcha.

Los recursos de restricción, continuidad y elección del motor se combinan con ambos SDK. La dependencia de la transmisión de la entidad Model, Notation y Audio permanece.

Se añadió a ambos SDK un test de dependencia de movimiento que sigue los campos principales directamente desde la ruta de selección del Audio Model. El campo de entrada, la operación y la notación del modelo permanecen.

El Modelo de Audio combina la dependencia de movimiento de la operación Edit Plan y las principales referencias de entrada con ambos SDK. El test de la notación del modelo y el resto de las pruebas de audio están en funcionamiento.

Los principales referencias del modelo y de la notación se transforman en ambos SDK. El resto de las entradas y la transmisión de audio no están completadas.

En ambos SDKs se añadió la referencia de los instrumentos de ancar y Harmony y Performance Plan de Notation. La transmisión de audio está en funcionamiento.

La dependencia posterior que se refiere a la referencia de tipo para Audio Object y el punto de partida para Model Notation se combina con ambos SDK. Las rutas y las pruebas de digestión que van de Score a Audio permanecen.

Conecta el activo, la configuración, la entrada de render y los pinos Score en ambos SDKs. Si no se especifican las condiciones de redistribución del Render guardado en el 5.4 fija, se aseguró que tanto SDK como Converter pueden extraer los documentos de producción revisados en Windows con un bit completo. La extracción sigue el límite superior, y el convertidor protege los puntos de salida existentes. La extración y rechazo de los bajos completos se pasaron también a través de la distribución aislada de Ubuntu y macOS CI 46258573400. Si el mismo ZIP se ha especificado el resultado fuera de la revisión, los contratos adicionales que se negan sin crear salida se han confirmado en Windows. Si se especifica la redistribución del Render de almacenamiento, una extensión de Production desconocida permanece, el plan de transición será reservado. Esta contradición pasó a través de la distribución aislada de Ubuntu y macOS CI 46258978642. Los registros en el momento de la reserva devuelven la misma diagnóstico JSON planificada, no se crean nuevos si no existe salida y se mantiene el contenido si ya existe en ambos convertidores de Windows.

En Windows, el OSTFP incluye la ventana STFT integrada y el ID del activo, así como el plan de edición preparado y el ID no resolto. `SDK.INVALID_MANIFEST` Lo que se ha comprobado en ambos SDK. La declaración anormal se enfrentó con éxito también en la distribución aislada de Ubuntu y macOS CI 46257331232. En Windows, las candidatas normales de OSTFP se descargaron en ambos SDKs y se aseguró que el ZIP original y los activos de máscara claramente vinculados coincidían con un bit completo. La prueba de la vinculación clara y el comprimento del factor de las ventanas de los activos se ha realizado en la distribución de la división aislada CI 46258004416 de Ubuntu y macOS. La falta de entrada de ventana de Render de almacenamiento y la desacuerda de SHA-256 se han confirmado en ambos SDK de Windows. En la distribución de aislamiento de Ubuntu y macOS de CI 46267371324, el CLI de Audio Model identificó automáticamente los candidatos 5.4 y 6.0 y rechazó el proyecto Manifest. Los diagnósticos cortos por ventanas STFT y las reservas de prueba de Render también se confirmaron con el npm y la rueda de izolación. Se mantiene la relación de dependencia de la cruzada del perfil y la evaluación de la reconstrucción después del procesamiento sonoro.

En los caminos de lectura de la prueba nativa, las zonas de análisis, la elección de la hipótesis, el objeto estimado, la planificación preparada sin operación y el Render de reemplazo pre-channel se examinan en ambos SDK. En TypeScript se confirmó la aceptación de los análisis y planes y el rechazo de los antiguos pin Score. La recepción Render completa y el funcionamiento en Python no se han verificado.

En la verificación posterior de TypeScript, se confirmó la recepción de los Render de almacenamiento con la zona de WAV y Production, la recuperación de los bajos de salida, la falta de pin de entrada y configuración y el rechazo de la antigua configuración SHA-256 . Con la vinculación de los activos. `dataInputs` El test se ha implementado en ambos SDKs y Python no se ha implementado.

Los proxy analíticos examinan las entradas de los activos, coeficientes de marco, dimensiones de barras y Render de almacenamiento en ambos SDK. Se ha comprobado la ruta de lectura en TypeScript. Los resultados de la conversión de Python y de los señales sonoras no se han verificado.

Examinar las declaraciones en ambos SDK sobre los planes de edición no destructiva gain, pitch-shift, formant-shift, reverse, time-warp y replace. Se puede ver la versión de gain time-warp replace en TypeScript. Python, resultados de procesamiento y reproducción no se han verificado.

Verificar las unidades, coordenadas y la vinculación de activos de la operación de edición que corresponde a la curva y la máscara STFT en ambos SDK. En TypeScript se ha verificado la ruta de lectura entre pic-curve y spectral-mask. Python y los resultados de procesamiento no se han verificado.

Verificar la forma de onda de composición de la descomposición de la fuente sonora, las líneas de canal selectivo, los residuos, la evidencia de reconstrucción y el vínculo de los activos de procesamiento no lineal en ambos SDK. Confirme la ruta de lectura en TypeScript. La redistribución de Python y PCM no se ha verificado.

Controlar el control del motor, los requisitos de capacidad, la auto-dicción del procesador, las configuraciones y los parámetros de los activos pin en ambos SDK. Confirme la ruta de lectura en TypeScript. Python, el ejecución del motor y la reproducción alternativa no se han verificado.

Verificar la opción de almacenamiento de opaque asset, un plan no resuelto y Render de reemplazo en ambos SDK. En TypeScript se confirmó la conservación de los bajos originales, el rechazo de la elección simultánea y la conservación de los Render mutados no resoltos. Python, Visit y otras reproducciones y delta no se han verificado.

La respuesta un a uno de las regiones de salida y salida del delta, la grilla de declaración y la opción de almacenamiento se examinan en ambos SDK. Verificó el test delta en la ubicación normal y visita especificada en TypeScript. La adición de todos los dominios y señales, incluida Python y Visit Comp, no se ha verificado.

Añadió la transición automática de Audio Model sin Render guardado a ambos SDK. Se confirmó la descomposición y la transición de los activos en TypeScript, el mantenimiento de los bites completos del antiguo OSTFP, y el rechazo de la competencia de reemplazo por el cambio de Comp de Visit. La redistribución de Python y el nuevo Score del Render de almacenamiento no se ha verificado.

Se añadió la redistribución del Render de almacenamiento por especificación expresa a ambos SDK. Con TypeScript se ha verificado la nueva identificación, pin de puntuación, referencias a la historia y el mantenimiento de los activos. La autenticación independiente de Python y las referencias de historias importadas no se ha verificado.

En ambos SDK posteriores, se puede combinar el historial con límite superior especificado por el llamador, el resultado de la producción en el momento de la transición y la vinculación del activo. En TypeScript se ha confirmado el éxito de la conexión y el rechazo a la modificación. La conexión entre Python y el idioma no se ha verificado.

Se añade Validator para la transferencia de Render de almacenamiento a ambos SDK. En TypeScript se ha verificado la posición de diagnóstico de la vinculación de los activos de producción y manifiesto. Python no está disponible.

El test de lectura del modelo audio nativo se puede utilizar en el Validator de ambos SDK. Devolver el paso de producción y JSON Pointer al primer error en el activo, el rango y el Render de almacenamiento. Se ha comprobado la posición de diagnóstico en TypeScript. Python no está disponible.

En la implementación posterior, los Validator de ambos SDK resumen y reportan el diagnóstico independiente de la procesión, la disolución y las operaciones de edición. Los Render de almacenamiento que no pueden verificar la dependencia se eliminan del objeto de prueba. En TypeScript se han verificado varios diagnósticos y la ubicación de Wrap Anker. Python no está disponible.

El Validator de prueba de ambos SDK rastreará fuentes, análisis, objetos, representaciones y planes inactivos en unidades de identificación y continúa el control de Render de almacenamiento independiente. Se ha comprobado varias ramas y la lectura normal en TypeScript. Python no está disponible.

Conserva el ID y documento de Render, JSON Pointer y el diagnóstico que afectó por primera vez incluye los resultados de Validator de ambos SDK. En TypeScript se ha confirmado la transmisión de la fuente madre, la circulación y la desactivación de la fuente Object/Representation. Python no está disponible.

El audio Model Object se examina con el SDK. Con TypeScript se confirmó la planificación de la propiedad de las operaciones, el ciclo mixto, los antepasados desaparecidos y la transición de mantenimiento desde 5.4. Python no está disponible.

Los planos de análisis y de edición también se examinan en ambos SDK. Con TypeScript se ha verificado la circulación, la ausencia de antecedentes, la posición causal del Render de retención y la transición de la retención de los registros normales. Python no está disponible.

Se puede editar el título y subtitulos de la OSTFP con un modelo de audio sin Render guardado en ambos SDKs. En TypeScript se ha verificado la actualización de referencias, el mantenimiento de los activos y historias, y la edición del título de Manifest con Render. Python no está disponible.

Reeditar y editar el Render de almacenamiento con especificaciones claras para mantener el historial de la OSTFP de prueba antes de editar, y agregar API que abre el historial en un límite separado a ambos SDK. Con TypeScript se ha comprobado el nuevo viejo Score pin y la retención de bajas. No se ha logrado una conexión independiente entre Python y la prueba de reedificación.

En ambos SDK posteriores se pueden reunir las pruebas de reedición de Render que acompañan a la edición de metadatos de puntuación individualmente y en conjunto. Se ha comprobado en TypeScript el diagnóstico y la modificación de los niveles. La conexión automática entre Python y varias etapas no se realiza.

Se añadió a ambos SDK una API que combina la prueba de Render de varias etapas con un límite de parágrafos y bajas acumuladas. En TypeScript se han verificado dos editoriales y una cadena de transiciones de 5.4, cada límite superior y el diagnóstico de cambios en el camino. Python no está disponible.

En ambos SDK, se vuelve a la dirección de audio desde el lado de los escores. La conexión con el diagnóstico de dependencia y la salida obligatoria Validator es el siguiente trabajo.

En ambos casos, el SDK debe realizar una prueba de ingreso, dependencia y activo de los candidatos. Se quedará el recorrido, la cancelación y la contratación.

En ambos SDK, submisión y inmediato estado de trabajo se relacionan con la migración. Se mantendrán las notificaciones de candidatos, el historial pasado, el polen y la cancelación.

En ambos casos, el SDK mantendrá el estado de trabajo y la publicación de los candidatos. Los respuestos de la orden anterior de almacenamiento, polificación y cancelación permanecen.

En ambos SDK, la respuesta de Status Request y Job State, coincide con los avances en la misma fase reciente. La cancelación y el historial pasados permanecen.

En ambos casos, la respuesta de la cancelación es confirmada, terminada y rechazada. La competición con el pasado de los Snapshots se mantiene.

Añadió a ambos SDK el historial de la generación de intercambio conservado y la inclusión de la publicación de candidatos. Capacidad de negociación, mensajes de diagnóstico, integración de clientes permanece.

En ambos SDK se cumplen las condiciones básicas de la oferta y de la consulta y respuesta de Capacidad de Generation Exchange. La integración del cliente de control y diagnóstico de las funciones obligatorias permanece.

En ambos SDKs, la notificación de diagnóstico y el historial de Generation Exchange se conectan localmente. La prueba de funcionalidad obligatoria de la oferta y la coordinación de almacenamiento del cliente están en marcha.

Las declaraciones de entrada, salida, edición y restricción condicional de la oferta seleccionada se cumplen en ambos SDK. Se mantiene el cierre, el lenguaje, la longitud y la evaluación de las funciones individuales de la declaración de activos.

En ambos SDK, la configuración de los anuncios, el activo medioambiental y la declaración de submit congelados se vinculan. El lenguaje, el tiempo y la funcionalidad son compatibles.

En ambos SDK se trata de la lengua de la oferta, el ritmo determinado y el límite horario total, la falta de evidencia de restricciones personalizadas. El tiempo, como el ritmo cambiante, permanece.

Conexión de la zona de ritmo variable de la oferta en ambos SDKs. Los límites limitados de Visit y Frame permanecen.

En ambos SDK, se ajusta la gama única de Visit limitado y WAV PCM con un número completo vinculado a la oferta. La conexión con la tabla de diagnóstico y los ejemplos de verificación comunes son los siguientes proyectos.

Se añadió el test de regreso de ambos SDK para los casos fiables 10-13 Discovery, Submit, candidatos, historias, diagnósticos y cancelaciones. La fuente de Node se confirma. Python se ejecuta, TypeScript se construye oficialmente y la permanencia del proveedor permanece.

En ambos SDK se ha implementado la igualdad de submit local del proveedor. Se mantendrán los estados de empleo permanentes, la divulgación de candidatos, la falsificación y la pérdida de estado.

En ambos SDK se trata de puntos de verificación de los registros de igualdad de la parte de proveedor y de marcadores de pérdida de estado. La conservación nuclear de Jobsnapshot y el trabajo candidato permanece.

La compañía agregó la conservación conjunta de los registros, snapshots y ZIP candidatos a ambos SDK. Reapertura de SQLite en Node. La versión anterior y la versión de Python permanecen limitadas.

Se añadió la prueba de migración con la versión anterior del punto de verificación común a ambos SDK. Se mantendrá la cooperación entre la renovación y la presentación de respuestas públicas.

El proveedor de Generation Exchange 1.1 ha implementado la respuesta de almacenamiento confirmada y reenvio de Submit. Candidate y Job State, el procesamiento de la solicitud de estado y cancelamiento del proveedor, el transporte real y la interoperabilidad, el test de tipografía y Python.

La notificación de candidatos y los resultados de los proveedores han añadido la publicación conjunta de ZIP y Job State a ambos SDK. La revisión y la transferencia de los servicios de entrega permanecerán.

En ambas partes del SDK se puede acceder a la declaración de estado y a la recepción de cancelaciones permanentes. Se mantendrá la migración del estado explícito de los trabajadores, el transporte real y la interoperabilidad.

El comité de inicio, progreso y final de los trabajadores del proveedor se añadió a ambos SDK. Se ha comprobado el funcionamiento de SQLite en Node. La interoperabilidad de Python y el transporte real se mantiene.

El control de la generación de intercambio. `spec/6.0/CONFORMANCE_AND_VERSIONING.md` Ver el . En el caso de que se descuida el ID de respuesta en la respuesta del estado, se registra la fuerza de vinculación. El examen de M5 es el siguiente.

M5 se añadió a ambos SDK el examen de pre-transferencia de OSTFP. Se ha confirmado en Node la declaración de la versión anterior creada con el paquete actual de 5.4.0. Se queda la transición única y formal.

Ambos SDK han ampliado el examen de pre-migración a un solo Core, y han añadido las versiones antiguas de Core, OSTFP y los casos de retorno de la dependencia. La forma nativa de la transición está en marcha.

El proyecto de contrato de transición nativo de M5 y el esquema de historias se han creado. La lista de los identificadores de prueba. `registry/native-migration-draft-1.json` sirve de referencia. Ambos SDK convierten Core independientes sin declaraciones de recursos y paquetes con documentos Production, Expression y DSP del ámbito admitido. Conservan el vínculo entre el documento DSP del ejemplo y su audio guardado, así como el informe del ejemplo Expression sin referencias a recursos de evidencia. Quedan pendientes las evidencias de otras renderizaciones, los informes de extensión e implementación, otros documentos complementarios y la verificación de ejecución en Python.

En ambos SDK abren los paquetes de 5.4 en el historial a un límite superior independiente y reciben la Declaración de la Música Generativa y Reproducibilidad. Tratar la creación y el almacenamiento de la conexión exterior y el contexto de producción vinculado a la sombra de Manifest y la reivindicación de reproductividad no confirmada en el paquete. El almacenamiento en el paquete de la transferencia activa de las pruebas antiguas, candidatos y observaciones no se ha realizado.

La modificación del título de la prueba Manifest o Score responde a la redistribución de los documentos de generación y reproducción mediante la expresión del nuevo ID. En la edición de los resultados, se vincula el DSP de producción y expresión. Devolver el ZIP antiguo y los documentos antiguos, manteniendo a los miembros fuera del objeto un trabajo completo. La edición de Score con compañeros que incluyen sesiones activas y pruebas requiere un contrato diferente.

Un esquema de prueba local. `tools/build_native_draft_schemas.mjs` y se unen. Diferencia entre la estructura hereditaria y el alcance de operación de SDK. `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` Se ha registrado. No se incluye un certificador de esquema externo para la descarga de SDK.

Se ha añadido un guión independiente que coincide con el esquema de producción de la salida de transición de los casos fiables 03-05. No se puede obtener AJV en el entorno actual, y la verificación completa del Plan 2020-12 no se ha realizado. Las versiones del documento y los términos de perfil limitados se han cumplido en Node.js.

Crea y verifica los requisitos de generación de pruebas para el contexto externo verificado por ambos SDK. El resultado de la identificación del documento y la simple diferencia de notas, los cambios en el Manifest, el recuento de los pin de compañeros, el examen de la identidad de los miembros restantes. El candidato examinado se contrata en una tienda condicionada local y se realiza un reenvio por ID de empleo. Revertir la validez del relator de informes y verificar la ejecución de Python no se ha implementado o no se ha verificado.

`examples/sdk/draft-adoption.md` Hay una muestra de reciclaje entre idiomas. Creación y reenvio en Node.js. La verificación de la interoperabilidad que abre el mismo SQLite en Python no se realiza.

En ambos SDK, se crea, verifica y almacenan las snapshots preparadas de la Sesión Distribuida. Todos los planes limitados de Visit ID y el rango de fuentes, el cambio de posición de inicio y orden de planificación, el orden del mismo reloj y hora UTC, y la verificación de inicio y parada con ID certificado. La vinculación a los candidatos comparará todas las zonas de Visit. Se ha confirmado que los dos SDK en el puesto de inicio de la visita y la zona trasera que mantiene la longitud de juego sólo se negan a moverse en CI 46247998990. La autenticidad, la transferencia de red, la sincronización del reloj y el almacenamiento dentro del paquete de eventos no se implementan.

El OSTFP 5.4 Audio Model Validator se implementa en ambos SDKs. La suite de fuentes de TypeScript ejerce pines de Render y diagnósticos descartados. La verificación de tiempo de trabajo de Python, la validación del fallback de Visit completo y la verificación acústica permanecen pendentes.

Ambos SDKs implementan el proyecto final Visit Audio Model Selection checks en los límites del segmento y de la región participante. Los puntos de paso mute para las regiones participantes se apoyan en el control de selección. La validación acústica y la verificación del tiempo de trabajo de Python siguen esperando.

El informe de ambos SDK salvó los conflictos de selección de Visit con la identidad de Render y Edit Plan, Tick de fuente y un intervalo de Visit medio abierto. TypeScript también ejerce un plan no resuelto seleccionado por una barra de visitas. El alcance de verificación se salva selección.

El proyecto Standalone Core para la proyección de base 5.4 se implementa en ambos SDKs para las entradas reproducibles por migración hacia adelante. Ambos SDKs implementan un proyecto de estado-actualmente vinculado de proyección OSTFP para Producción, Expresión, DSP Portable y el suplemento autorizado de DSP. Los Renders de Modelo de Audio almacenados elegibles se pueden reeditar con pines de base. La verificación de proyección independiente seleccionada-Render utiliza el diseño exacto de ZIP y compara las identidades de los miembros de la base resultantes. Los diagnósticos de batch comparten una reproducción única para el proyecto ZIP suministrado. El proyecto de sesión y la proyección de pruebas y el cumplimiento completo del perfil permanecen incompletas.

El esquema de control del proyecto compartido ejerce tanto los SDKs sobre declaraciones de suplemento opcionales, requeridas, desconocidas y malformadas. El ejemplo opcional conocido permanece byte idéntico a través de la migración y la proyección. Los otros tres casos conservan la fuente original y los bloqueadores de migración de regreso.

Ambos SDKs utilizan un control ordinario dentro de cada lenguaje para la preparación de la sesión de proyecto, posiciones de evento 0.7 fija y rango de Tick de rendimiento de la generación. Esta cobertura preocupación ordenado finito Visit traversal y resolución de alcance. Las cláusulas de fuente y los trabajos restantes de conversión de reloj se mapean en el D6-104 en `spec/6.0/DECISIONS.md`.

Las API de duración decimal admiten una Visit finita en OSTF 5.4.0, 6.0.0-draft.1 y el candidato 6.0.0. También admiten una selección de Source Tick en un Score candidato con duración explícita. Ambas usan los bytes originales de Score y Offer. El ejemplo compara relojes distintos, igualdad exacta, un decimal menor que se redondea al mismo binary64, un cambio de tempo y el límite de 128 intervalos. Las comparaciones entre varias Visit quedan fuera de este ámbito.

Ambos SDKs reportan bloqueadores de proyección de base independientes para la generación de proyectos, reproductividad y compañeros de sesión distribuida. La extracción de archivos conserva a los miembros bloqueados y su identidad ZIP en ambos SDKs. La renovación del legado activo sigue pendiente.

Ambos SDKs autor standalone Distributed 0.7 preparado snapshots con un explicit participante roster y proyectado Pin de puntuación. Se realiza una reescisión de sesión preparada explícita durante la proyección del paquete de base. Ambos SDKs verifican la proyección de sesión preparada contra una fuente ZIP y roster suministrada. La proyección del ciclo de vida activo sigue pendiente.

Ambos SDKs autor de una Reproducibilidad 1.0 externo-reporte de recursos solo después de reproducir y verificar una proyección de base. Standalone Active Generation 1.1 es la versión de la escritura de contexto que se implementa para el subset de snapshot musical cerrado. Ambos SDKs soportan la adición de un nuevo contexto de generación 1.1 con una snapshot separada vinculada. Ambos SDKs validan independientemente el contexto activo de los compañeros existentes. La revisión de la reclamación sigue pendiente.

Ambos SDKs apoyan el archivo opt-in de los miembros de la generación de proyectos y reproductibilidad durante la proyección de base. La procedencia de proyección externa apoya la misma opción. El proyecto de evidencia conservado permanece vinculado a su tema original.

El archivo de evidencia explícita se apoya a través de la proyección, la verificación de Render y la sesión preparada, y la autorización de origen externo. La suite de fuentes TypeScript cubre la reescreción de un nuevo contexto de generación de base desde la visualización musical proyectada.

El proyecto generado del esquema Manifiesto garantiza los tipos de vinculación apoyados, los roles activos singleton y la presencia de los propietarios correspondientes. Los lectores de SDK continúan implementando los vínculos de documento-casa y recursos exactos. Los controles independientes de AJV para estos ejemplos adicionales de rechazo se autorizan pero no se ejecutan en el entorno actual.

El proyecto de esquema sujeto de la prueba del paquete se refiere al Manifiesto generado y excluye los descriptores de la prueba del paquete. El lector compara el verdadero Manifiesto proyectado. TipScript pruebas de fuente ejercidas evidencias recursivas y no zero preparadas revisión rechazas.

El proyecto de Manifiesto, la historia, las sesiones y los esquemas de evidencia comparten restricciones exactas de identidad. Los caminos de proyecto generados aplican restricciones lógicas mientras que los lectores aplican la normalización de Unicode y la adhesión al archivo. TypeScript ejerce límites de longitud de ID.

Proyecto de evidencia externa y esquemas de solicitud de generación / resultado comparte la estructura de vinculación de artefacto. El texto de solicitud excluye los surrogados aislados en ambos lectores y el esquema. Los testigos del esquema autorizados están incluidos en el checker AJV.

TypeScript y Python consumen un proyecto compartido Generation solicita límites y resultados vectores de frescura. La ejecución de TypeScript ha pasado. La ejecución de Python está pendiente.

La fijación de generación compartida ejerce el contenedor límite de nota y el rebinding exacto de la producción. Incluye un activo reemplazado con pines autoconsistentes y verifica que esto todavía cae fuera del alcance de paquete Notes-only. TipoScripto ha realizado estos casos. Python sigue siendo inexistente.

Ambos SDKs implementan el paquete de candidatos desplegado desde un Punto propuesto, devueltos el candidato ZIP, el contexto de producción, el resultado y la verificación del alcance del paquete. TypeScript cubre pines dependientes de Producción, Expresión y DSP. La cobertura de tiempo de trabajo de Python sigue pendiente.

TypeScript verifica la adopción de un candidato autorizado por SDK a través de SQLite, reproducción de recibos idempotentes y rechazo basado en el estale. Los informes de autorización de los candidatos no apoyaron pruebas dependientes y reanudaron. El correspondiente test de adopción de Python es autorizado y no realizado.

El rebinding de sesión preparado se apoya durante las actualizaciones de notas desactivadas en ambos SDKs. TypeScript verifica el nuevo pin Score y rechaza una autoridad cambiada; la cobertura de tiempo de trabajo de Python sigue pendiente.

La autoría del candidato de nota apoya la reescusión explícita del proyecto incorporado de la prueba de generación y reproductividad en ambos SDKs. TypeScript prueba tanto los roles como la verificación independiente de los candidatos. La ejecución de Python está pendiente.

Ambos SDKs inspectan dependencias de Render salvadas de los puntuaciones propuestas y reportan el Render afectado y la identidad de rendimiento anterior. El candidato autorizador rechaza la sustitución de Render no apoyada. TypeScript prueba el prefixo y el rechazo; Python permanece sin registro.

Ambos SDKs verifican la vinculación vinculada de un Render de reemplazo suministrado independientemente. Ambos SDKs verifican el subset del paquete de reemplazo único con un resultado de generación acoplado y la retención exacta de los demás miembros. Las actualizaciones de expresión exacta y de pin DSP portátil se soportan en el verificador del paquete de reemplazo. La adopción explícita de la sustitución de un solo Render verificada utiliza el contrato condicional del punto de control existente. La revisión de los informes, la verificación del tiempo de trabajo de Python y los controles acústicos siguen esperando.

Un operador de fuentes Node 24 local de repositorio ejerce los dos archivos de prueba TypeScript. No establece compiler, declaración, Python o conformidad de esquema. Ver la actual auditoría de liberación en docs/RELEASE_POLICY.ja.md.

Los vectores de interop compartidos pin archivos de migración fija y una transacción completa de adopción de reemplazo single-Render. TypeScript corrió los vectores bajo Node 24; Python consume los mismos bytes pero permanece inofensivo.

Los ensayos de interopos compartidos también cubren la proyección reversa de la base, los bytes de activos fijos y la reproducción de respuestas Render salvadas. TypeScript pasó estos casos bajo Node 24. La confirmación de Python en el transcurso del tiempo sigue pendiente.

<a id="efficient-exchange-の再開ケース"></a>
### El proceso de reinicio del Exchange.

[Un vector común](../../../../sdk/fixtures/efficient-blob-cases.json) El resume-with-retained-pieces trata las rutas que añaden deficiencias manteniendo el alcance probado. Se ha comprobado en el test de fuente de TypeScript en Node 24.19.0. En Python también se incluyen las mismas entradas y expectativas, pero el tiempo de lanzamiento de Python no está disponible. La restauración del almacenamiento no se ha verificado.

Se añadió un API de reexamen de solicitudes y respuestas almacenadas en ambos SDK. En TypeScript se confirmó el rechazo de la respuesta y la coincidencia de todo el hash. Python está disponible y se confirma su funcionamiento.

En el caso fijo 04 y su verificación, se verificó la detección de los documentos de revisión de TypeScript, la cadena de digestos de Score, Production, DSP y Manifest después de la edición del título, la previsión de ZIP y la retención de los bajos de activo. Añadir la misma verificación a Python y dejar una verificación de ejecución.

Se añadió a ambos SDK un test de compartición, duplicidad y incoherencia entre los documentos del mismo activo, basado en el ejemplo fijo 04. Verificar la fuente de TypeScript y dejar una confirmación de Python.

Se añade la estructura de la línea de recursos Core 5.4 Validator a ambos SDK. En TypeScript se ha verificado el contenido no declarado, el escape de los indicadores, los elementos necesarios y la conservación de los bajos anteriores. Se mantendrá un conjunto que incluye la ejecución de Python y el pasaporte de miembro OSTFP.

Añadió API para obtener la diagnosis estructural de las líneas de recursos Score de OSTFP a ambos SDK. Verificó la ubicación de los miembros de los Score que se inscribieron en TypeScript y la conservación de los bites completos de ZIP y Score. Python tiene una confirmación de funcionamiento.

Se ha añadido el DSP 1.0.0 Portable a los objetivos de la Diagnóstico de Estructura de Recursos de OSTFP. En TypeScript se ha realizado el caso fijo 04 y su ejemplo derivado. La verificación de Python y otros documentos asociados se mantienen.

El OSTFP añadió la expresión musical 1.0.0 a la diagnosis estructural de la línea de recursos. Si se ha realizado la verificación de TypeScript por caso fijo 03 y caso derivado, se mantendrá la verificación de ejecución de Python.

Los ejemplos fiables 09 y 10 confirmaron la diagnosis de los recursos de Reproducibility y Generative Music en TypeScript. Python y la diagnoza estructural de los ingresos permanecen.

En el caso fijo 09/10, se confirmó la diagnosis de los intrusos de decodedAudio y extensions, el escape del puntero y la conservación del ZIP original en TypeScript. Se queda la confirmación de Python.

En el caso de Figura 04 se han verificado las condiciones de uso y los campos adicionales de la línea Production asset en TypeScript. Python añade implementaciones paralelas y definiciones de prueba y deja una confirmación de ejecución.

El Manifest ha añadido un diagnóstico estructural especializado de los activos y la vinculación a ambos SDK. Se ha confirmado el conjunto de violaciones múltiples en TypeScript y la conservación completa de los bajos del antiguo ZIP y Manifest. Se queda la confirmación de Python.

Añadió la ruta del Manifest, el resultado, la estructura básica de los documentos asociados y las versiones de la sesión correspondientes al resultado. En TypeScript se ha comprobado el conjunto de estructuras que se mezclan. Se queda la confirmación de Python.

El diagnóstico estructural de Manifest informará de las condiciones de los documentos asociados y de los documentos necesarios sin vinculaciones. En TypeScript se confirmó la diferencia de generación y la repetición de documentos asociados de DSP. Python no está disponible.

5.4.0 OSTFP estándar Validator se ha publicado en ambos SDK. Con TypeScript, verifica todas las cuatro fases de la ruta de diagnóstico y deja Python funcionar.

Se puede utilizar el CLI de ambos SDK para la prueba fijo 5.4.0 OSTFP. Se ha confirmado la salida normal de la fuente Node CLI, el diagnóstico ZIP, el error de entrada y el argumento. El funcionamiento a través de Python CLI y distribuidos no se ha verificado.

A ambos SDKs se añadió Validator CLI con una estructura de recursos y un modo de referencia de core 5.4.0. Se ha realizado el Node Source CLI para el caso fijo 02 y el caso derivado. Python CLI y la distribución no se han verificado.

Se conectó el test de Core Take Group a CLI y OSTFP Validator. Se ha verificado el track no resuelto de los resultados en TypeScript. Se queda un diagnóstico adicional de las referencias de Python y versión fija.

La referencia de recursos de intercambio de 5.4.0 está conectada a API Core, CLI y OSTFP Validator. En TypeScript se ha realizado la confirmación de las declaraciones, la vinculación de los trabajos reales y el rechazo en caso de falta. Python y la conversión de modelo permanecen.

En TypeScript se confirmó la falta de conexión, el mantenimiento de fragmentos en el momento de la ignorancia de los documentos originales y la incompatibilidad de los hashes de declaración de Interchange. Se queda la confirmación de Python.

Se ha verificado el tipo de conversión y el escopes de propiedad de Interchange mapped/estimated con TypeScript. En un solo Core, el contexto de producción retrasará las referencias necesarias y devolverá los errores si no se puede resolver en OSTFP. Python sigue funcionando.

Se añadió la prueba de intercambios de los roketers de ambos SDK. En TypeScript se han verificado los límites y el mantenimiento de la base de byteRange. Python no se ha verificado.

Los registros de conversión Interchange de ambos SDK han añadido el rango de características y el diagnóstico de los recursos de pérdida y salida. Verificar las deficiencias y incompatibilidades en TypeScript y dejar una confirmación de ejecución de Python.

Se añadió la extración original que especificó el ID de fuente de la versión fija de Interchange a ambos SDK. En TypeScript se ha identificado el identificador de byte preciso y la diferencia de referencia de la falta de Source, mapped y omitted. Python sigue funcionando.

Converter CLI ha añadido la salida original de mantenimiento. En el CLI de la fuente de Node se ha confirmado el bito completo y la salida no escritas. Python y el paquete de comandos se mantengan en funcionamiento.

Se ha añadido la verificación de los resultados instalados. Introducir npm tgz a través de la transpilación experimental de Node en local, confirmando la competencia de salida con Validator Converter. La construcción de typescrito y Python Wheel no se han verificado.

Se añadió a la verificación común el diagnóstico y la extracción de las pruebas de los casos fiables 02 y los viajes core únicos de los casos 09, 10 y 12. TypeScript está en funcionamiento y Python no se ha verificado.

Se añadió un vínculo de recursos a la extración de pruebas de Generación y Reproducibilidad y se confirmó el bit completo del activo en los casos fiables 09/10/12 de TypeScript. Python y la redistribución de Python.

Se ha implementado la preparación para la reedición de la generación 10 y 12 en ambos SDK. En TypeScript se combina el anterior snapshot con la parte superior independiente. Python y la creación de nuevos contextos.

Se ha confirmado la transmisión de solicitudes de casos fiables 10, 12, candidatos, respuesta entre el Contexto y diagnóstico de snapshots en TypeScript. Python y la creación de un nuevo Contexto.

Se ha añadido la operación de crear un contexto de prueba externo de otro ID de la historia de la generación Context. TypeScript confirmó la creación y verificación de los casos fiables 12, la coherencia de los bajos de ZIP de la historia y el rechazo a la reutilización del ID. Python sigue funcionando.

En el caso fijo 12, se realizó un examen de historia de SDK que conecta nuevos contextos con candidatos anteriores a través de TypeScript. Python no se ha verificado.

Para los nuevos requerimientos que se basan en el Contexto transferido, se ha confirmado que Tipescript rechaza el historial de 12 casos fiables, el identificador de Contexto, las nuevas instrucciones y el ID de requerimiento de historia. Python sigue funcionando.

Para crear un candidato que utiliza la solicitud transferida de ejemplo fijo 12, se requiere la reedición del informe de la expresión. En TypeScript se han verificado errores de estructuración y no cambios en el almacenamiento de empleo. Python y la redistribución de los informes permanecen.

Creó y adoptó los candidatos de 12 casos fiables en TypeScript, manteniendo el informe de la expresión del ZIP transitorio. Los exámenes adicionales de la ejecución de Python y el historial no coinciden permanecen.

En el caso de los casos fijos 12 se confirmó la falta de informe histórico y el rechazo a la modificación. Después de la contratación del primer candidato, el siguiente candidato mantendrá su ZIP completo. Se ha puesto en marcha la ruta de fuente de TypeScript. La verificación de Python sigue.

Reproducibility historial de ejemplo fijo 09 y la nueva evidencia desconocida se verificó en TypeScript. Se queda un caso adicional de activos compartidos con Python.

Recuperar ZIP original de los casos derivados con el caso fijo 09 y el activo compartido se ha realizado en TypeScript. Python y Converter CLI.

Se añade el rebote-source a los convertidores de ambos SDK. Recuperar ZIP original y no escrito en el paquete npm instalado utilizando transpiles experimentales. El sistema de construcción y Python no se han verificado.

La planificación, el historial y la restauración de los casos fiables 09 se han confirmado en Node Source CLI. La ruta instalada de npm confirmó la transición normal, el rechazo estándar y la recuperación. El sistema de construcción y Python no se han verificado.

En el caso fijo 05 de Audio Model, se confirmó la repetición explícita de la fuente de Node con convertidores y la coherencia de la salida SDK. Python y la construcción oficial no se han verificado.

En el caso fijo 05 se identificó el Render de transición del convertidor de la fuente de nodo y se verificó la diferencia entre la coincidencia con los resultados de SDK y los casos en que no hay registros de transición. Python y las distribuciones oficiales no se han verificado.

Con un npm CLI instalado con transpilares experimentales, Render confirmó la identificación de incompatibilidad, sin registros de transición y el diagnóstico de diferencia de versión. Python y la construcción oficial no se han verificado.

En el caso fijo 05 se combinó la historia de Render de tres fases a partir de Node Source CLI y se diferenció entre el límite superior de las fases y los resultados no conectados. Python y la distribución no se han verificado.

Con un npm CLI instalado con transpilares experimentales, se ha comprobado la recuperación completa de los bites de la historia de prueba, el ID de la historia desaparecido, la rechazo de la salida existente y la historia de Render roto. Python y la construcción oficial no se han verificado.

<a id="ノート分割の保存"></a>
### Conserva la división de notas.

Los anfitriones de prueba independientes confirmaron el proyecto de edición del candidato de OSTFP en SQLite, confirmando la renovación completa del original ZIP por la rechazo de la competencia, el mantenimiento de proyectos separados y la reconectación después de Undo.

La propuesta de división de la herramienta de prueba independiente con VST3 IID pública fue guardada en el OSTFP de los candidatos 5.4 y 6.0 en un SDK de Tipo y Python aislado. Los dos SDK recopilados, el puntuación coincidió con los bajos y mantuvieron el estado de plug-in de Notas no seleccionadas y candidatos. También se confirmó el rechazo de la competición con los anfitriones independientes y la coherencia original después de Undo.

La API de prueba de TypeScript y Python está dirigida a las notas directas de un solo clip en Core 5.4.0. El Plan de Desarrollo Limitado evalúa y mantiene las referencias Visit Section Track. La reemplazo de playingRole en Visit Part se limita a las referencias a la zona que cruza el mismo Track. PitchRange examina el área de sonido y las zonas, explicitScale y SongScale de improvisación examina el sonido principal y las intervalos, y EffectiveKeyScale resuelve y mantiene la conexión efectiva dentro de la zona. HarmonyScales resuelve las referencias a tiempo y se niega a repetir las referencias dentro de la zona. En el caso de las notas divididas, se añade un ID de piezas adicionales en orden de pronunciación. OSTFP 1.4 permite la ruta Master Track Audio Track Bus sin Companion o Production 0.7.0, y las referencias no circulares que pueden ser resueltas, y actualiza las referencias de hash de Score y Production. Canal Send certificado mixer automática y producción con una clara conexión local `other` El activo o `audioSource` El activo conserva el contenido. Las zonas sonoras habituales se almacenan en un rango de marco y en la configuración. Comp y sin elección, el simple grupo Take Sound controlará y mantendrá las propiedades y las zonas de Mut y el candidato. Regiones sin migración Comp verifica el estado de elección y la salida de los cadros, genes y fíos. Si hay una migración lineal, la coherencia entre la recopilación de fuentes y la zona de fuentes se verifica en Validator, la salida no cruzada con la ventana de migración y la fuerza de salida de migración que puede identificar un candidato de la dirección de la fede, también coincidirá con la fede de frame-gein. El compo con movimiento lineal se conservará cuando se logren todas las fuentes de salida. Las fuentes de rendimiento se verifican en Validator para comprobar que el ex candidato y la declaración de activos no comparte. Si la vinculación y la elección de reproducción de los activos son razonables, se mantiene el trabajo original durante el tiempo de conservación. La prueba que demuestra el rendimiento de los datos es un trabajo diferente. En la edición de puntuación que puede mantener el Plan de Desarrollo, se verifica la intersección entre la solución de LimitVisit y la zona y se mantiene la especificación de Visit Audio Comp diferente. Verificar el número de candidatos y el peso de la elección en vivo, la secuencia de la historia de la elección y mantener el ID de Comp eliminado en la historia. La sección está vinculada y la solución no circular de los padres Take, así como el origen y la evaluación de los candidatos. La velocidad de lanzamiento expresa se transferirá a todas las divisiones. Las probabilidades explicadas son 0 y 1, y las diferencias relativas de velocidad en el rango son heredadas en todas las pronunciaciones. Las probabilidades intermedias, triggers fija y otras dependencias de Companion son diferentes. [API](../sdk/API_REFERENCE.md) · [Ejemplo común](../../../../sdk/fixtures/tool-note-split-cases.json) El Chord de Core 5.4.0 tiene un identificador único, una zona de Tick, una etiqueta y una distancia de raíz y medio sonido especificada y una votación de base. El ID de la escala que indica Chord se mantiene. La dirección de extensión de Core 5.4.0 verifica y mantiene los parámetros con un punto de at o start y duration, así como el espacio de nombre. Las referencias individuales dentro de los datos no se interpretan ni se converten, y se evalúa la aplicación después de la división en el lado de las herramientas individuales.


La lectura de la armonía en el contexto "readDraftScaleContext" / "read_draft_scale_context". Los resultados de la lectura en el contexto de armonía incluyen el original, PPQ, la zona de solicitud y la escala de Chord que cruza el intervalo medio abierto. Mantener el orden original y todos los campos de cada elemento. Rejeitar el mismo tipo de repetición de identidad y momentos ilegales, incluyendo fuera de la zona. La prueba de identificación se refiere a todo el Score.


En Production Session 0.7.0, en utilidad o instrumento de VST3 nativo, independientemente de su estado de activación, inactividad o bypass, se puede mantener una columna de dispositivos sin DSP portátil y automatización especial, con un canal de propiedad única en cada ID y se puede pasar la prueba de ruta. Se mantiene la orden, enabled-bypass, y el descriptor de plugins especificados y onUnavailable. No se realiza la reexecución de las herramientas con la edición de puntuaciones ni la reproducción de los renderes. Si tiene stateAssetId, mantendrá un pluginState local claramente vinculado en el byte original. En caso de que no se resuelva la referencia de estado, se reportará la producción-plugin-state-unresolved. El SDK no cargará los plugins, y la detección se realiza en el IID de la parte del anfitrión.


Las columnas de dispositivos almacenados se obtienen en la orden de channel.deviceIds. Enabled, bypass, plugins, onUnavailable, y los activos de estado pueden devolver el estado de solución y sólo los activos locales resueltos pueden ser obtenidos con el bito original. Este es el valor del momento de almacenamiento y se evalúa por separado el estado después de la aplicación de la automatización. En TypeScript se utiliza project.inspectProductionDeviceChain (channelId) y en Python se utiliza project.inspect_production_device_chain (channel_id).

Ambos SDKs exponen un inventario de alojamiento sólo leído para los OSTFPs inspeccionados. Se reportan versiones declaradas y los vínculos de activos locales descartados con la identidad ZIP original. El testigo de proyección de caída de la línea básica compara ambos informes en el mismo ZIP. Ambos suites de SDK también comprobarán que las declaraciones externas y los recursos no vinculados se reportan independientemente.

Ambos SDKs verifican el control de extensión en la edición de velocidad de salida de Core 5.4 Comp. Una dependencia de la nota de salida editada requiere una revisión. Una extensión que sólo se refiere a la fuente vinculada y inalterada Take Note se conserva byte-for-byte.

El testigo dividido de la nota OSTFP cubre el Core 5.4.0 con Manifest 1.4.0 y un activo local. Ambos SDKs rechazan una dependencia actual de la extensión en la nota de fuente dividida y reabren el paquete con una extensión independiente y bytes de activos inalterados. La ficha de producción combinada 0.7.0 verifica que el compañero solo cambia su digestión de puntuación, la digestión Manifest se ajusta a ambos miembros de producción, y el vínculo de activo de producción todavía resolve los mismos bajos.

El testigo de velocidad de núcleo compartido verifica la preservación de byte de una extensión desconocida, no identificada, con un alcance de dependencia sin sobre la migración del proyecto, la edición y la proyección de base en ambos SDKs.

El testigo de la proyección de caída de la base emite un proyecto de base fijo, su proyecto nativo migrado, la base proyectada y un informe de cada caída seleccionada. Ambos SDKs fueron verificados contra estos tres archivos. El playback sigue siendo inadecuado.

El checker de conformidad del proyecto ronda los ejemplos de base de 09, 10 y 12 a través de las APIs de prefecto SDK y verifica la ruta de miembro bloqueada exacta y los bytes de fuente. El ejemplo 09 también verifica la migración del archivo de reproductividad explícita y la restauración de la historia exacta. Los ejemplos 10 y 12 también confirman la migración de archivos explícitos de la generación y la restauración exacta. Ambos suites de SDK utilizan el archivo de ejemplo 12 restaurado exacto para verificar la autorización de solicitudes recientes contra una snapshot de candidato histórico migrado. La evidencia de resultados de la generación activa permanece fuera de este camino verificado.

<a id="core歌詞歌唱参照"></a>
## Lyrics de la canción.

La inspección de Core en TypeScript y Python cubre referencias locales de letra, Voice y VocalPerformance en 5.4.0, 6.0.0-draft.1 y el candidato 6.0.0. Devuelve el original y los ID de documento y Voice en orden de declaración incluso sin Special Tracks. La conversión de letras y la síntesis vocal son operaciones distintas. [API Referencia](../sdk/API_REFERENCE.md)

Las opciones de audio comp existentes para el candidato OSTFP se pueden almacenar en TypeScript y Python. Desactivar la opción, mutir la salida existente y actualizar el hash de producción se ha confirmado con SDK de fuente. La edición de los paquetes y la generación de Render con documentos acompañados no son compatibles.

[Ecualizador paramétrico sin conexión](../sdk/portable-dsp/README.md#parametric-eq-wav) · PCM16 y PCM24 mono o estéreo. La entrada de 24 bits en 32 se guarda en tres bytes. Sin copia de metadatos ni automatización en tiempo real.

El ejemplo independiente de C++ mezcla dos ajustes fijos de ocho bandas a 48 kHz. El SDK público y la ABI de C no cambian.

El ejemplo de C++ usa retardos fijos en estéreo o ping-pong a 48 kHz. No incluye automatización de tempo ni complemento.

El ejemplo de eco en C++ admite tempo constante y figuras simples, con puntillo o en tresillo. No lee el reloj del anfitrión ni mapas de tempo.

El retardo de cinta combina fluctuaciones compartidas, saturación, filtro de paso bajo y controles de realimentación y mezcla. Es una demostración de tempo fijo sin equivalencia verificada con equipos físicos.

El coro estéreo independiente procesa acordes generados a 48 kHz con velocidad, profundidad, desfase y mezcla ajustables. No admite entrada externa ni automatización del anfitrión.

El flanger de C++ aplica realimentación positiva o negativa y un retardo modulado de 2,5 ms a acordes generados. Sin entrada WAV externa ni automatización del anfitrión.

El phaser de C++ procesa acordes generados con dos, cuatro, seis u ocho etapas pasa todo y realimentación positiva o negativa. Sin entrada WAV externa ni automatización del anfitrión.

El trémolo y la panoramización modulan acordes generados con ondas sinusoidales o triangulares a frecuencia o tempo fijos. Sin reloj externo ni entrada WAV.

Los ejemplos de sala y auditorio en C++ a 48 kHz procesan una frase o un impulso con retardo inicial y caída ajustables. Sin entrada WAV externa ni integración con un anfitrión.

El ejemplo de placa en C++ a 48 kHz difunde una frase o un impulso con filtros pasa todo estéreo. No incluye entrada externa ni reproducción de una placa física.

El ejemplo de Python sin conexión usa C ABI 1 para recorte suave, duro y asimétrico en WAV PCM. Sin integración en tiempo real.

El ejemplo de Python combina cuantización con signo y retención sin cambiar los tiempos del WAV. Sin ABI nativa ni integración en tiempo real.

El ejemplo de EQ dinámica en Python atenúa una banda con detección RMS estéreo enlazada mediante C ABI 1. Sin automatización ni anticipación.

El ejemplo WAV de Python usa C ABI 1 para tres compresores de pico enlazados independientes con compensación del retardo FIR. Sin automatización del anfitrión.

El ejemplo WAV PCM16/24 en Python sin conexión incluye una puerta y un expansor descendente con canales enlazados. Sin cambios en la ABI de C ni automatización del anfitrión.

De-esser en Python usa FIR y retardo de C ABI 1 para reducir una banda en estéreo enlazado y escuchar la señal eliminada sin conexión.

Transient Shaper en Python ajusta el ataque y la caída sin conexión con ganancia estéreo enlazada y rechaza la saturación. No cambia la ABI de C.

Ducker en Python reutiliza la entrada WAV sincronizada de cadena lateral para atenuar una cantidad fija y reiniciar la espera. Sin cambios en la ABI de C.

Stereo Imager en Python usa FIR y retardo de C ABI 1 para ajustar la amplitud estéreo en dos bandas con compensación de latencia.

Auto Pan en Python genera WAV estéreo a partir de audio mono o estéreo con Hz o BPM fijos. Puede mover al lado opuesto un sonido de un solo canal.

Auto Wah en Python aplica sin conexión un filtro de paso de banda con barrido en ambos sentidos y detección de envolvente enlazada. No cambia la ABI de C.

Ring Modulator en Python admite una portadora sinusoidal o WAV sincronizada y mezcla con el original. Sin sobremuestreo ni cambios en la ABI de C.

Frequency Shifter en Python usa FIR y retardo de C ABI 1 para desplazar los componentes de WAV mono o estéreo una cantidad fija de Hz.

Vocoder en Python transfiere las envolventes enlazadas de 18 bandas entre WAV sincronizados con filtros bicuadráticos de C ABI 1.

Granular Delay en Python solapa granos hacia delante o atrás con retardos aleatorios enlazados en estéreo y cola limitada. Sin cambios en la ABI de C.

Spectral Freeze combina SpectrumAnalyzer en C++17 con el procesamiento WAV en Python para sostener el sonido hasta 30 segundos sin conexión. Sin cambios en la ABI.

Spectral Delay combina C++17 y WAV en Python para aplicar retardos independientes a tres bandas de la FFT sin conexión. Sin cambios en la ABI.

Shimmer Reverb usa la sala estéreo existente a 48 kHz con envío una octava arriba, C++17 y WAV en Python. Sin cambios en la ABI.

Reverse Reverb reutiliza la sala y el envío de octava a 48 kHz. Informa de las tramas añadidas al inicio o conserva la duración original. Sin cambios en la ABI.

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · Pruebas superadas. Los 30 WAV coinciden. Hubo retrasos en algunas de las 18 condiciones. Sigue medir el tiempo de CPU por separado.

Portable DSP offline_reverb.hpp admite Hall y Reverse Reverb sin conexión a 48 kHz, atenuación lateral y restauración del plan v1. Tras configurar examples/reverb-consumer ejecute ctest --test-dir check -V. Falta verificar el anfitrión real.

## 2026-12-20 · Instrument DSP 0.25.0-rc.1

[Código C++17 independiente](../../../../sdk/instrument-dsp/README.md) añade INSTRUMENT_KEYS_FAST_SINE opcional y un [ejemplo mínimo de host](../../../../sdk/instrument-dsp/minimal_host.cpp). [Pruebas en Windows](../sdk/instrument-dsp/FAST_SINE.ja.md) cubre 12 comparaciones y WASAPI compartido en silencio. Persisten retrasos. Sin pruebas de DAW u otros sistemas. API y diagramas sin cambios.

Portable DSP 2026.12.20-rc.1 añade Room y Plate sin conexión en ambos sentidos mediante ReverbPlan.space. Recompile los clientes C++. reverb-consumer comprueba los reflejos y la restauración v1. Sin pruebas de anfitrión en tiempo real.

## 2026-12-20 · Instrument DSP KeysState 1

[Verificación del intercambio de estado y la reproducción](../sdk/instrument-dsp/STATE_TRANSFER.ja.md) cubre el código fuente autónomo de Keys 0.26.0-rc.1 para C++17. La identidad y la relectura del estado preceden a la activación. [Consumidor independiente](../../../../sdk/instrument-dsp/restore_consumer.cpp) y [writer](../../../../sdk/instrument-dsp/save_host.cpp) usan adaptadores locales distintos. El caso valida la salida sin conexión. Los estados arbitrarios de complementos nativos y la compatibilidad con DAW quedan fuera del alcance. Persisten desbordamientos del audio compartido en Windows. El esquema OSTF y las API de TypeScript y Python conservan el mismo alcance ilustrado.

[Verificación pública de Keys 0.26.0-rc.1](../../../releases/receipts/Keys-0.26.0-rc.1.json) cubre el consumidor independiente desde código fuente en Windows x64, la equivalencia de audio sin conexión y los controles de rechazo. Quedan pendientes las garantías de tiempo real y las pruebas en DAW comerciales.

Portable DSP C ABI 1 offline-reverb-v1 reproduce seis planes de 48 kHz de 641dae018. Las pruebas separadas de ganancia y medidor C++ no garantizan plazos. La selección fija y el historial en vivo usan portable-dsp.loudness/1 a 44100 y 48000 Hz.

[OSTF Tools · Escucha y selección de tomas MIDI](../../../../examples/sdk/tool-session/README.md#es) · SDK 1.1.27 · Pasaron 11 pruebas aisladas de capacidades de escucha, edición atómica y deshacer en dos consumidores. Sin pruebas de audio ni DAW real.

Portable DSP rc.5 verifica la medición tras ocho segundos de silencio a 44100 y 48000 Hz. Recompile los clientes C++. Sin garantía de plazos en DAW.

[Anfitrión de efectos](../../../../examples/sdk/effects-host/README.md#es) usa Portable DSP rc.5 instalado. Pasaron las pruebas de reinicio y evento omitido a 44,1 y 48 kHz sin conexión. WASAPI compartido a 48 kHz en silencio. Sin garantía de plazos ni de DAW.

[Reloj del anfitrión](../../../../examples/sdk/effects-host/README.md#es) compara IAudioClock y QPC con Portable DSP rc.5. Solo salida compartida de Windows. Sin cambios en la API ni verificación en DAW.

[Reanudación del eco estéreo](../../../../examples/sdk/effects-host/README.md#es) combina ganancia, retardo y sonoridad de Portable DSP rc.5. Pasaron cinco pruebas. Solo continuidad de la fuente, sin DAW ni verificación audible.

[Reanudación con avance](../../../../examples/sdk/effects-host/README.md#es) usa Portable DSP rc.5 instalado y destinos explícitos. Ocho límites por frecuencia a 44,1 y 48 kHz. Sin cambios de API ni verificación en DAW.

[Retardo con realimentación](../../../../examples/sdk/effects-host/README.md#es) usa Delay de rc.5 instalado a 125 ms y 50 %. Se midieron cuatro periodos de cola. PCM24 sin conexión. Plazos en DAW sin verificar.

[Realimentación por bloques](../../../../examples/sdk/effects-host/README.md#es) conserva lotes parciales de 512 cuadros. Los tres picos al reanudar coincidieron con el registro anterior. Sin garantía de plazos en DAW.

[Reproducción continua](../../../../examples/sdk/effects-host/README.md#es) separa espera, adquisición, DSP y devolución. Una ejecución silenciosa por capacidad, sin evaluar DAW ni cortes audibles.

[Pruebas alternadas](../../../../examples/sdk/effects-host/README.md#es) comprueban capacidad real y orden temporal de seis registros. Sin garantía de plazos en DAW.

[Diagnóstico de CPU](../../../../examples/sdk/effects-host/README.md#es) separa las mediciones instrumentadas de la serie alternada. Sin estimación de espera del sistema ni garantía en DAW.

[Medición por etapa](../../../../examples/sdk/effects-host/README.md#es) verifica ganancia, ecos e historial en cinco rotaciones sin conexión. No acredita plazos del dispositivo.

[Entrada y lectura del medidor](../../../../examples/sdk/effects-host/README.md#es) utiliza paquetes sintéticos a 44,1 kHz y registrados a 48 kHz. Copias solo sin conexión. Sin pruebas en DAW.

[Ping Pong Delay](../../../../examples/sdk/effects-host/README.md#es) genera comparaciones PCM24 sin conexión y mide silencio, corte y cola. Sin garantía en DAW.

[Saltos de Ping Pong Delay](../../../../examples/sdk/effects-host/README.md#es) reconstruyen audio y ganancia con transporte detenido. El retroceso parte de cero. Sin garantía en DAW.

[Bucle de Ping Pong Delay](../../../../examples/sdk/effects-host/README.md#es) repite solo la fuente. Comparación PCM24 sin conexión, sin fundido ni garantía en DAW.

[Ganancia del bucle](../../../../examples/sdk/effects-host/README.md#es) modifica la entrada sin alterar ecos anteriores. Solo comparación sin conexión.

[Rampas interrumpidas](../../../../examples/sdk/effects-host/README.md#es) parten de la última ganancia y conservan los ecos anteriores. Solo sin conexión.

[Notación de melodías](../../../../examples/sdk/notation-melody/stable.md#melody.es) · Una voz en 4/4 con rejilla de corcheas. Crear, sustituir y reabrir con ligaduras y silencios. TypeScript y Python, Windows x64, 159 casos.

[Notación ampliada](../../../../examples/sdk/notation-melody/voices.md#voices.es) · Un pentagrama, hasta dos voces y ocho notas por acorde. Cambios de compás, anacrusa, puntillos, tresillos y quintillos. TypeScript y Python, Windows x64, 72 casos.

[DSP en serie estable sin conexión](../../../../examples/sdk/serial-dsp/stable.md#serial.es) · TypeScript y Python · Portable DSP 1.0.0 desde cero, mono o estéreo sin conexión. Windows x64, 50 casos por versión en SDK 1.1.27 y desarrollo. Se excluyen la ABI nativa y el tiempo real.
