<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Todos los registros](PROGRESS.md) · 1301–1302

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Conservar diferencias pequeñas en el RMS y preparar el candidato

En d15fae7c, 33 diferencias máximas seguidas de 34 diferencias de un paso dieron un RMS de 1.4036199695327995. Invertir los pares cambiaba el veredicto con una tolerancia de 1.4036199695328. Tras la corrección, ambos SDK dieron 1.4036199695328022 en los dos órdenes, igual que el cálculo independiente con enteros y Decimal. La prueba completa de observaciones también se ejecuta con los paquetes instalados.

Verifica el candidato SDK 0.11.0 desde el commit limpio. Coteja las identidades, capacidades, ambos ejemplos PCM y la auditoría bidireccional en los tres sistemas de CI. Inspecciona el ZIP fuente y sus sumas. Una vez fijado el candidato, continúa con una operación pendiente del plan.

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## Intercambiar una auditoría de canales incompatibles

En Windows, cada SDK instalado emitió una auditoría de un proyecto de prueba con una toma estéreo de 24 bits y una referencia mono de 16 bits. Cada validador comprobó el registro del otro SDK, incluidas las identidades del proyecto y de las dos grabaciones, y rechazó seis entradas inválidas. No se calculó un pico ni un RMS. Las guías en cuatro idiomas ilustran por qué el recuento de canales impide comparar los dos cuadros.

La CI de dedc7a76 detectó tres páginas de API generadas que aún enlazaban con la prueba anterior en vez del nuevo ejemplo ejecutable. Se regeneraron las páginas y sus traducciones. Sigue comprobar la distribución desde el código limpio y fijar el candidato con el alcance actual.

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/es/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
