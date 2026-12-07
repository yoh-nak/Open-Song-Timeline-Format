<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-025.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-025.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-025.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-025.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Todos los registros](PROGRESS.md) · 2401–2405

<a id="vst3の補助入力を保存済みサイドチェーンと照合する"></a>
## Comparar una entrada auxiliar VST3 con una cadena lateral guardada

La referencia de Windows volvió a abrir VST3 y comprobó su entrada auxiliar mono con ambos SDK. Validaron una fuente mono y rechazaron una fuente estéreo y la entrada principal. También coincidieron cuatro muestras con la señal auxiliar aplicada y la prueba de ganancia existente.

<a id="保存済みサイドチェーンを実際の入力ポートと照合する"></a>
## Comparar una cadena lateral guardada con un puerto de entrada activo

Los SDK de TypeScript y Python comparan la identidad del plug-in, el ID del puerto y el número de canales observados por el anfitrión con la conexión guardada. En Windows, la referencia con CLAP verificó coincidencias, diferencias de canales y conexiones desactivadas. Las entradas reales de VST3 y AU siguen pendientes de verificación.

<a id="検出入力のチャンネル数を接続前に確認する"></a>
## Comprobar el número de canales del detector antes de conectar

El nuevo ejemplo intenta conectar una fuente declarada como estéreo a un detector mono de CLAP. En Windows, las referencias de Python y JavaScript lo rechazaron antes de procesar audio y el verificador sin conexión también lo rechazó. Pasaron las comparaciones del guardado y la reproducción válida de 4.500 fotogramas.

<a id="複数のサイドチェーン接続から一つを編集する"></a>
## Editar una de varias conexiones de cadena lateral guardadas

Dos instancias del mismo efecto CLAP tenían conexiones de detector guardadas. La prueba de Windows comparó los resultados de TypeScript y Python y verificó que solo cambió la segunda conexión. La primera, desactivada, conservó sus valores. Al reabrirla, su detector recibió silencio y la salida estéreo coincidió con la entrada sin procesar.

<a id="サイドチェーンの保存済みゲインを検証する"></a>
## Validar la ganancia guardada de cadena lateral

Ambos SDK rechazan editar una conexión guardada con una ganancia no numérica o fuera del intervalo. La prueba de referencia cubre esos dos valores guardados inválidos y una edición válida.
