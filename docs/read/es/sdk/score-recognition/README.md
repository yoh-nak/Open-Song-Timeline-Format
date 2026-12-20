<a id="score-recognition--experimental-json-interface-01"></a>
# Reconocimiento de partituras · Interfaz JSON experimental 0.1

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/score-recognition/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/score-recognition/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/score-recognition/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/score-recognition/README.md)


[Dos lectores de PDF y pruebas](../../examples/sdk/score-recognition/README.md)

El host revisa una página monofónica y prepara Core 6.0.0. La CLI Python no carga motores ni necesita un lector PDF. Entrega al motor el PDF y la solicitud por separado. Conserva original, resultado, correcciones y aprobación fuera de Core. No cambia la API instalada.

<a id="wire-contract"></a>
## Contrato de intercambio

Ejecuta Python con [bridge.py](../../../../../sdk/score-recognition/bridge.py) con los argumentos indicados. Tras BARS cada archivo es JSON UTF-8 sin claves duplicadas, máximo 256 KiB. Campos obligatorios y cerrados. Una respuesta en stdout. Descarta la salida si el código no es cero.

* `request PDF BARS` emite la solicitud siguiente. PDF empieza por %PDF- y no supera 16 MiB. BARS indica 1–16 compases completos confirmados de la primera página. El puente verifica cabecera e identidad y el motor valida página y diseño. No redondear subdivisiones.
* `validate PDF BARS RESULT` verifica solicitud, procedencia y celdas. Devuelve ID pendientes en orden. Una estructura válida puede tener pulsos sin leer.
* `preview PDF BARS RESULT FIXES` recalcula tono y tiempo y devuelve celdas, eventos, cambios, motor, hashes de solicitud, resultado y candidato, tempo y omisiones. Las dudas bloquean la vista previa.
* `stage PDF BARS RESULT FIXES APPROVAL` exige la vista revisada tras confirmación explícita y vuelve a calcularla. Verifica vigencia, no identidad del usuario. El cliente controla la adopción.

Solicitud para study.pdf

~~~json
{"profile":"ostf.score-recognition/0.1","sha256":"641e79130e4f36b87b089dad0a812810b87df83b9c2b251a77ef6e353acab8c7","page":1,"bars":2}
~~~

RESULT contiene request idéntico, engine y version (1–96 caracteres ASCII alfanuméricos o . _ : -) y cells. Una celda por negra en 4/4 en orden m1b1 a m1b4, m2b1 y siguientes. Se rechazan omisiones, duplicados, desorden o pulsos extra. El ID fija inicio y duración.

~~~json
{"id":"m1b1","page":1,"box":[0.159375,0.15,0.21875,0.75],"confidence":1,"choices":[{"kind":"note","step":"F","octave":4,"accidental":"sharp"}]}
~~~

* box indica izquierda, arriba, derecha y abajo en [0,1] desde la esquina superior izquierda tras girar la página. Ancho y alto positivos incluso sin lectura. confidence es finito en [0,1] y no aprueba automáticamente.
* choices admite de 0 a 8 hipótesis distintas. Cero indica falta de lectura, varias indican duda y una es propuesta. Silencio {"kind":"rest"}. Notas A–G, octava 0–8, accidental none, sharp, flat o natural. Sin armadura ni transposición. La alteración rige en la misma nota y octava hasta otra señal o compás, incluso tras silencios.
* FIXES asocia ID existentes a eventos completos. Usa {} si no hay cambios. El revisor puede aportar otra interpretación. Ejemplo con un fa omitido y un sostenido dudoso.

~~~json
{"m1b4":{"kind":"note","step":"F","octave":4,"accidental":"none"},"m1b1":{"kind":"note","step":"F","octave":4,"accidental":"sharp"}}
~~~

PPQ 480 y 120 BPM por defecto. El ID de nota corresponde a la celda. Los silencios avanzan sin ataque. El informe conserva escritura y silencios. Core omite diseño, pruebas y Notation. No se edita el original. Otros ritmos, anacrusas, polifonía, repeticiones y más páginas requieren otro perfil.
