<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-024.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-024.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-024.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-024.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Todos los registros](PROGRESS.md) · 2301–2301

<a id="portable-dspのcディレイをチャンネル別バッファで処理する"></a>
## Procesar el retardo C de Portable DSP con búferes por canal

La ABI C incorpora entradas y salidas de retardo por canal. El ejemplo externo en C usa señales distintas para izquierda y derecha y comprueba que el historial de dos fotogramas continúa al alternar y volver a la salida entrelazada. También comprueba salidas solapadas y un número de canales incorrecto.
