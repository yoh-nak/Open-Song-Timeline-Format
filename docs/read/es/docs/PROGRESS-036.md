<a id="開発引き継ぎ記録"></a>

[SDK 1.1.27 · Candidato integrado](releases/SDK-1.1.27.md) · OSTF 6.0.0
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-036.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-036.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-036.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-036.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Componentes sostenidos y percusivos de HPSS](../sdk/source-separation/README.md) se verificó en Windows x64 con bibliotecas compartidas y estáticas reubicadas. Un host C independiente procesó 2.880.037 cuadros estéreo a 16 kHz en 44 bloques. Ambas salidas coincidieron bit a bit con el clip completo. Se verificaron tres puntos de cancelación, lecturas cortas y escrituras rechazadas. La fuga de golpes sintéticos a la salida sostenida fue −3,69 dB. Faltan grabaciones y otros sistemas. Sigue ctest --test-dir build-client -C Release -V en Linux y macOS.

[Edición por intervalo de una voz monofónica](../sdk/portable-dsp/README.md#pitch-range-v1) se verificó en develop en a74088f09. Pasaron seis ediciones y trece análisis en Windows. Cuatro tomas de un cantante dieron un error absoluto medio de 0,792 cents y máximo de 3,489. Los ocho límites conservaron su salto. La duración y el PCM exterior coincidieron. Faltan pruebas de escucha y en DAW. Sigue una prueba ciega con varios cantantes.

[Revisar y corregir una partitura PDF](../examples/sdk/score-recognition/README.md) se implementó en develop. En Windows, python examples/sdk/score-recognition/verify.py comprobó siete notas, un silencio, alteraciones y rechazo de datos ilegibles o incompatibles en dos compases vectoriales y de escaneo simulado. Los candidatos Core corregidos coincidieron byte a byte. Quedan por probar escaneos físicos y motores externos. Sigue un escaneo físico con derechos comprobados.

[Prueba de aceptación de generación por selección](../examples/sdk/scoped-generation/README.md) se ejecutó para develop en 0a3cea3c0. Pasaron la compilación TypeScript de SDK 1.1.26 y cuatro pruebas. Python y JavaScript cotejaron dos propuestas para seis selecciones, aplicaron B de forma atómica y restauraron los bytes al deshacer. Se comprobó el paso de 3/4 a 6/8, un fa mantenido y la conservación de la melodía vecina y el material fuera de la selección. Faltan los DAW y la suite completa. Sigue definir la agrupación de 5/4 y repetir.

[Ejemplo de integración vocal sin conexión](../examples/sdk/offline-singing/README.md) se verificó en Windows con Python y Node.js. Se probaron consonantes anticipadas, cambios de tempo, posición PCM de dos voces y cambios de altura con tonos de prueba. Quedan pendientes la calidad vocal, la pronunciación multilingüe y el tiempo real. Sigue la compensación de retraso.


Se comprobaron ocho archivos con OSTF 6.0.0 publicado y D6-113 en desarrollo. Al reabrirlos con el SDK publicado 1.1.25 y la versión de desarrollo se conservaron dos voces, ocho compases, el cambio de compás y los ataques tras la repetición. La versión de desarrollo conserva los grupos antiguos y permite migrarlos explícitamente y diagnosticar la pérdida visual.

Los silencios de varios compases ahora usan un intervalo estándar. Ambos SDK leyeron la extensión anterior y generaron partituras migradas idénticas.

Ambos SDK agruparon cuatro compases de silencio entre dos notas y recuperaron los bytes originales de los seis compases.

Ambos SDK dividieron la voz inferior de un compás de 6/8 en dos silencios de negra con puntillo sin modificar la reproducción.

Ambos SDK dividieron una redonda en cuatro negras ligadas con un solo ataque y recuperaron los bytes originales al quitar las divisiones.

Ambos SDK marcaron la segunda y la tercera nota ligadas de un tresillo a un tercio y dos tercios de negra, con un solo ataque en la reproducción.

Ambos SDK mantuvieron un solo fa sostenido durante tres compases y añadieron signos de cortesía entre paréntesis y corchetes al inicio de los dos últimos.

Ambos SDK añadieron tres alteraciones de cortesía y recuperaron los bytes originales al quitarlas.

Ambos SDK añadieron un sostenido al segundo adorno antes de Sol4 y conservaron las siete notas de reproducción.

Ambos SDK reprodujeron los mismos bytes con cuatro adornos y siete notas de reproducción intactas.

Ambos SDK añadieron dos ligaduras de expresión y cuatro símbolos al estudio de siete notas. Al quitarlos se recuperaron los bytes originales con los reguladores.

Ambos SDK reprodujeron seis marcas y dos reguladores en siete notas. Al quitarlos se recuperaron los bytes originales.

Ambos SDK leyeron los compases 1, 2, 3, 4, 5, 2, 3, 6 en una partitura de seis compases con D.S. al Coda. Quitar el salto recuperó los bytes originales.

Ambos SDK leyeron seis ataques de cinco notas escritas en el orden 1, 2, 3, 2, 4, 5. Quitar las repeticiones restauró los bytes originales.

Ambos SDK combinaron una anacrusa de 480 ticks y un compás final de 720 ticks en 5/8. Al restaurar el final se recuperaron los bytes originales.

Ambos SDK reprodujeron una anacrusa de dos corcheas seguida de 2+3 y 3+2+2 en 3360 ticks.

Ambos SDK reprodujeron 41 corcheas y 16 grupos de barras en cinco tipos de compás y 9840 ticks.

Ambos SDK dividieron cuatro semicorcheas en dos pares. Tras abrir el archivo, reagrupar automáticamente y repetir la división, se recuperaron los bytes originales de la partitura.

Ambos SDK alternaron entre sonido real, si bemol y mi bemol. Las siete notas de reproducción no cambiaron y se recuperaron los bytes originales de la parte en si bemol.

Ambos SDK cambiaron un do sostenido ligado por un re bemol al cambiar la armadura. Las nueve notas de reproducción permanecieron idénticas.

El tresillo y el quintillo del estudio de piano coinciden en el tick 480. Al llenar y restablecer el silencio se recuperaron los bytes originales.

Ambos SDK reprodujeron los datos de un estudio de piano con puntillos, diez notas y tres ligaduras de prolongación. Cambiar entre puntillos y ligaduras conservó las notas de reproducción.

Ambos SDK pasaron el do central ligado al pentagrama superior sin alterar las 12 notas de reproducción. Al repetir la edición se obtuvieron los mismos bytes.

Ambos SDK reabrieron un OSTFP a dos voces y cambiaron una nota sostenida de la voz inferior sin modificar las siete notas superiores.

Ambos SDK guardaron la misma tríada a través de una barra de compás, ligaron cada nota, cambiaron la tercera y reabrieron un OSTFP nuevo. Por defecto se siguen rechazando los solapamientos.

Se publicó SDK 1.1.17. Los siete archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.17) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49853159393) · [Registro de publicación](../../../releases/receipts/SDK-1.1.17.json)

Los diagnósticos de apertura distinguen los ID externos repetidos de las colisiones con ID de recursos incluidos. En Windows, C, Python y JavaScript coincidieron en la causa, el objetivo y la ubicación y verificaron la preservación del OSTFP y de la partitura.

La prueba de aceptación incluye cinco diagnósticos simultáneos de recursos externos en un OSTFP. En Windows coincidieron las causas, los ID y las ubicaciones en tres entornos. Se rechazó el hash anterior, se reabrió el archivo corregido y se conservaron los bytes exactos de la partitura.

La comprobación de apertura identifica el ID del recurso externo y el campo del manifiesto si authorizationRequired falta, es falso o es numérico. En Windows coincidieron tres declaraciones inválidas y cuatro estados de recuperación previos en C, Python y JavaScript. El cambio se prepara aparte de SDK 1.1.17 para su verificación en tres plataformas después de la integración.

El candidato SDK 1.1.17 incluye los diagnósticos de apertura y las pruebas de recuperación de preajustes opcionales. En el commit de implementación se cotejaron los cuatro estados y 24 casos de Comp guardado en Windows y Ubuntu. La distribución y la compatibilidad del candidato se comprobarán en tres sistemas con SDK 1.1.16 como referencia.

La distribución posterior a la publicación detectó una regresión en los metadatos de error del documento complementario. Se restauró el campo documentId y la comprobación de apertura sigue identificando la región afectada.

La transferencia del preset externo opcional comprueba ausencia, hash discordante, recuperación y retirada en C, Python y JavaScript. Los cuatro casos de Windows pasaron con las mismas identidades de archivo y partitura.

Tras SDK 1.1.16, los diagnósticos de apertura desplazaron los enlaces al código de la API pública. Se regeneraron el índice y las cuatro ediciones de lectura desde la copia completa. La primera prueba nativa en Ubuntu pasó. La distribución se detuvo por enlaces obsoletos y volverá a ejecutarse en el commit corregido.

Se publicó SDK 1.1.16. Los siete archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [Registro de publicación](../../../releases/receipts/SDK-1.1.16.json)

En la repetición en Windows, las tres interfaces bloquearon la edición y el renderizado en los dos casos de silencio incorrecto. El cliente C conservó la vista general de la partitura verificada y el archivo OSTFP original.

La prueba de transferencia en Windows pasó 24 casos de render conservado. C, Python y JavaScript coincidieron en la ubicación y la causa de los dos campos de silencio incorrectos.

La transferencia con Package C en Windows pasó 24 casos de render conservado. La ausencia del campo de silencio y el uso de una cadena en lugar de un booleano identifican el campo de Production y conservan el archivo original. La validación integrada queda pendiente.

La comprobación de CI del Comp guardado compara la lista de candidatos, la disponibilidad de preescucha, la conservación del original y la ubicación del diagnóstico en ocho casos. Aceptó el informe medido de Windows y rechazó 30 controles con campos de diagnóstico alterados. Los resultados de los tres sistemas se registrarán después de integrar el cambio en develop.

La compilación con MSVC en Windows y el cliente C sin cambios pasaron 22 casos de renderizado conservado. Un canal incompatible señala la referencia del Comp. Un indicador de silencio incompatible con la selección guardada señala el campo de la región. Ambos diagnósticos conservan el archivo original. STATUS.json registra la evidencia y el paso de integración.

La comprobación de apertura distingue las regiones ausentes, los Comps activos ausentes y los canales que no pueden alojar un grupo de tomas cuando omite candidatos de render conservados. Las pruebas de recuperación en Windows con C, Python y JavaScript cubrieron 20 casos y la conservación del archivo original.

El host de referencia puede exportar nuevos archivos OSTFP y WAV en exFAT de Windows. Se verificaron la reapertura, la publicación concurrente exclusiva, la conservación de archivos existentes y la limpieza temporal. El ejemplo WAV usa el lector Python seleccionado explícitamente para publicar el archivo.

La comprobación de apertura ahora informa de la pertenencia duplicada a Take o Comp guardados al omitir los candidatos de render conservados. La prueba en Windows con el cliente C sin cambios verificó la ubicación de la referencia duplicada, el ID de región y la conservación exacta del archivo.
El SDK 1.1.16 candidato pasó la prueba nativa de macOS. Al reunir los tres sistemas, cuatro hashes de los archivos de prueba diferían porque un miembro ZIP añadido heredaba la hora y la plataforma de creación del equipo. Se fijaron los metadatos de la prueba para verificar el commit candidato actualizado.

Se preparó SDK 1.1.16 como versión candidata. Los paquetes publicados de 1.1.15 son la referencia inmediata de compatibilidad para la distribución y la aceptación en los tres sistemas.

La comparación con los paquetes públicos de SDK 1.1.15 abarcó 592 firmas de llamada de Python y el guardado y la recuperación de puntos de control entre la versión publicada y la de desarrollo. Se añadieron las traducciones de la API Score que faltaban y se regeneraron las cuatro ediciones.

El informe de aceptación de tres plataformas ahora comprueba la identidad de las alternativas conservadas para Comps guardados. El verificador aceptó el informe medido en Windows y rechazó siete alteraciones, entre ellas evidencias ausentes, identificadores de región incorrectos, una identidad de archivo repetida y preescucha sin comprobar el decodificador.

GitHub Actions superó en Linux y Windows las pruebas de recuperación de recursos OSTFP y de Comp guardados con una instalación reubicada de Package C SDK. La referencia de API se regeneró a partir de las declaraciones actuales para corregir las referencias desactualizadas detectadas en la distribución. La prueba nativa de macOS estaba en cola.

Package C ABI incluye la salida del Comp activo guardado entre los identificadores de regiones de cada render conservado si la pertenencia al grupo de tomas y el estado de silencio coinciden. En Windows, el cliente C de SDK 1.1.15 sin cambios coincidió con Python y JavaScript para los Comps activos e inactivos y omitió la lista cuando había pertenencia duplicada. El lector de la edición evalúa los segmentos del Comp y los Visit.

El informe de apertura de Package C ABI identifica los candidatos a render conservado para las regiones ordinarias cuando se verifican. En Windows, el cliente C 1.1.15 sin modificar verificó 16 casos. Las identidades coincidieron con Python y JavaScript en los candidatos verificados, y la lista se omitió en casos con grupos de tomas.

La apertura excluye ahora un render conservado que solo hace referencia a un Comp inactivo silenciado. Un Comp activo sigue requiriendo una comprobación de preescucha por separado. En Windows se comparó el cliente C de SDK 1.1.15 con Python y JavaScript en 16 casos, incluidas las salidas de Comp activo e inactivo.

Package C, Python y JavaScript devuelven el mismo motivo de preescucha no disponible cuando un render conservado solo referencia regiones ordinarias silenciadas. El cliente C de Windows de SDK 1.1.15 comprobó con la nueva DLL 14 casos y un control sin silenciar.

La CLI de JavaScript en desarrollo indica cómo elegir un destino escribible compatible con enlaces físicos si falla la publicación por enlace. Las pruebas de Windows cubrieron una salida nueva en exFAT, una entrada ausente y una salida existente en NTFS. Se verificaron el diagnóstico de entrada y el rechazo de sobrescritura.

El convertidor Python de desarrollo puede crear archivos en exFAT en Windows. Las pruebas verificaron el resultado, la conservación del original, el rechazo de la sobrescritura, un solo ganador en guardados simultáneos y la limpieza temporal. El cambio queda fuera del candidato SDK 1.1.15. La CLI de JavaScript sigue requiriendo enlaces físicos.

Los paquetes de CI del SDK 1.1.15 reprodujeron en un entorno Windows x64 aislado las muestras de sidechain CLAP guardadas en Linux, macOS y Windows. Los seis casos a 44,1 kHz y 48 kHz coincidieron en ocho puntos de curva y ocho fotogramas PCM estéreo cada uno. Se rechazó una curva modificada.

Los paquetes de CI del SDK 1.1.15 se instalaron en un entorno aislado de Windows. La CLI de JavaScript no pudo crear el enlace físico para una salida nueva en exFAT. La misma operación funcionó en NTFS. Las cuatro ediciones indican ahora el requisito del destino.

Windows Media Foundation leyó 30.000 fotogramas a 48 kHz del OSTFP revisado con un documento adjunto obligatorio. El PCM coincidió con la evidencia de recepción de Transit. Se rechazaron la identidad modificada del documento y los resúmenes obsoletos, preservando las salidas existentes.

La matriz de adopción registra los SHA-256 del OSTFP y del comprobante revisados y los reutiliza durante la verificación. En Windows x64 se incorporó la captura de Transit a la matriz, que verificó los 48 archivos conservados y reprodujo el resultado de recepción.

La captura de Transit ya se puede verificar con los SHA-256 del OSTFP y del comprobante revisados previamente. Coincidieron el audio guardado, la posición tras Deshacer y reabrir y ambos canales de la mezcla. El resultado identifica la reproducción del OSTFP y del comprobante como base de la verificación.

La ABI 1 de C en Windows x64, Python y JavaScript comprobaron el OSTFP de la transferencia a Transit. Coincidieron en la ubicación del documento adjunto obligatorio, el requisito para la preescucha, el rechazo de una revisión obsoleta y la conservación exacta. La ABI de C requiere una comprobación adicional para leer los documentos. Python y JavaScript permiten una lectura de alcance limitado.

En una prueba independiente en Windows x64, Transit 0.7.6 abrió directamente esta exportación con audio nulo. El clip pasó de los fotogramas [12000, 42000) a [0, 30000). Deshacer restauró su posición y un nuevo proceso reabrió el proyecto guardado. A 48 kHz, el audio mono guardado coincidió exactamente con el PCM de referencia. La exportación estéreo difirió como máximo en 1,12e-8 por canal tras aplicar la ganancia esperada de -3 dB.

La exportación actual con comprobante obligatorio coincide con el WAV, la disposición y el enrutamiento del proyecto usado por dos anfitriones de Windows, salvo el atributo de versión de Application. Se volvieron a verificar las capturas archivadas, entre los fotogramas 12000 y 42000 a 48 kHz.

La conversión DAWproject verifica el comprobante obligatorio y registra que el documento permanece en el origen. Su ZIP coincide byte a byte con la salida anterior y conserva la colocación entre los fotogramas 12000 y 42000 a 48 kHz.

El anfitrión SQLite guardó la revisión del suplemento obligatorio y la selección de audio en la misma revisión. Una conexión nueva comparó 30.000 fotogramas PCM. Deshacer eliminó la selección y su revisión y conservó el original. El anfitrión rechazó aprobaciones ausentes u obsoletas y un preset ausente.

Los anfitriones de referencia Python y JavaScript abrieron el mismo OSTFP con un comprobante obligatorio y coincidieron en WAV, PCM y los límites entre ticks y fotogramas. JavaScript también rechazó un SHA-256 antiguo del archivo, un comprobante distinto, un rol de documento incompatible y una ruta de salida existente.

El anfitrión de referencia reevalúa el audio guardado si el comprobante obligatorio coincide con el revisado por separado y el OSTFP coincide con su SHA-256 revisado. El WAV aprobado coincidió. Se conservaron las salidas existentes ante una autorización antigua, un comprobante cambiado o una solicitud fuera del intervalo.

C, Python y JavaScript ya indican el ID, la ruta ZIP y el campo required del manifiesto para los suplementos y metadatos opacos obligatorios. Se comprobaron documentos opcionales y obligatorios en los tres SDK. El anfitrión de referencia rechazó la escucha cuando no pudo comprobar la semántica y conservó el OSTFP de entrada y el WAV existente.

C, Python y JavaScript coinciden en el ID del recurso, la ruta ZIP y el campo del manifiesto cuando la longitud de un recurso incrustado difiere de sizeBytes. Si también difiere el SHA-256, el informe indica primero la longitud. Se conservan los bytes originales y se puede consultar la vista del score verificado.

C, Python y JavaScript comprobaron por separado discrepancias SHA-256 en el score, un documento adjunto y un recurso del mismo OSTFP. El diagnóstico conserva la ruta ZIP y añade manifestPointer para la declaración en el manifiesto. Los tres conservaron el original y rechazaron la lectura de la edición. La vista del score coincidió cuando sus bytes eran válidos.

CMake ya permite instalar las bibliotecas compartida y estática de HPSS. En Windows x64 con MSVC Release, un proyecto independiente en C localizó la instalación trasladada y reconstruyó PCM con ambas bibliotecas. Quedan por comprobar las instalaciones en Linux y macOS.

Ambos SDK guardaron una melodía de dos compases con bytes idénticos y verificaron la edición y el rechazo de entradas no admitidas.

El ejemplo de Python transpone una nota sostenida. Al subir 300 cents los 300 ms centrales del WAV incluido se midieron 523,28 Hz sin cambios en el PCM exterior.

Se publicó SDK 1.1.15. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de los siete archivos descargados coincidieron. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [Registro de publicación](../../../releases/receipts/SDK-1.1.15.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306)

Tras verificar el hash de la partitura integrada, C, Python y JavaScript comprueban su versión y formato. Una versión incompatible señala /version y un formato incompatible señala /format en la partitura. El archivo original se puede conservar byte a byte.

Los hosts de referencia en C, Python y JavaScript coinciden ante paquetes OSTFP no compatibles y declaraciones incompatibles de la partitura. Las ubicaciones son `/packageVersion` y `/score/version`. En ambos casos se puede conservar el archivo original y se bloquean la lectura, la edición y otras operaciones.

Se comprobó el mismo OSTFP en C, Python y JavaScript. Coincidieron los diagnósticos y la conservación del original ante un preset obligatorio ausente, un hash distinto con el mismo tamaño, un archivo sustituido tras la revisión y un ZIP dañado. Tras la recuperación, C exige validar los documentos adjuntos. Python y JavaScript declaran disponible la lectura de la edición.

Package C ABI 1 incorpora una entrada única para verificar el SHA-256 revisado del OSTFP y su apertura. Se verificó en Windows el rechazo antes de analizar el ZIP y el resultado habitual tras una coincidencia. La opción del cliente de referencia usa la llamada de apertura revisada. La aprobación obsoleta se diagnostica antes que un recurso seleccionado ausente. La CI compara ahora los diagnósticos y el estado de conservación en tres entornos. Las evidencias publicadas de la versión anterior siguen siendo verificables.

Se publicó SDK 1.1.14. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de los siete archivos descargados coincidieron. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [Registro de publicación](../../../releases/receipts/SDK-1.1.14.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548)

Un DAW independiente en Windows colocó el audio recuperado aprobado. Las capturas del maestro coincidieron al aplicar y al reabrir en un proceso separado. La operación Deshacer nativa dejó la salida dentro de la tolerancia de silencio.

El audio recuperado se lee de la revisión actual del host y se coloca en los relojes de proyecto de 48 y 96 kHz. El PCM coincide con tres tamaños de bloque y la revisión después de Deshacer produce silencio.

El host de referencia SQLite vincula el audio recuperado aprobado a la revisión del proyecto. Guarda en conjunto la selección de reproducción y la operación Deshacer, y rechaza aplicaciones simultáneas o aprobaciones anteriores a Deshacer.

El host de referencia JavaScript comprueba la entrega aprobada por Python y rechaza cambios en los recursos o en los bytes de salida antes de guardar. Crea un destino nuevo y conserva los archivos existentes.

Se añadió un hash de aprobación a la entrega del audio recuperado y del estado nativo. Si el inventario o los recursos autorizados cambian tras evaluar, se conservan el OSTFP y la salida existente. La falta de recursos y la evaluación obsoleta se diagnostican por separado.

Se generalizó la correlación de esperas para SDK 1.1.13. Ninguna de las 44 consultas de un proceso Windows separado quedó íntegramente dentro de los 89 callbacks. Se conservó el diagnóstico sin muestras atribuibles. Windows denegó el permiso de perfilado necesario para registrar eventos independientes del kernel.

Se publicó SDK 1.1.13. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de las seis descargas de GitHub coincidieron con el registro. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [Registro de publicación](../../../releases/receipts/SDK-1.1.13.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156)

Se añadieron contadores de recursos calibrados para el mismo audio retenido habilitado durante la reproducción. El replay comparó el PCM de Transit en 88 callbacks de reproducción de 97 registrados. Los contadores de asignación y liberación del CRT de depuración y los de E/S del proceso anfitrión no aumentaron durante la reproducción. El replay rechazó el control sin calibración y detectó la actividad del control positivo.

El segundo DAW también aplicó la recuperación del preset obligatorio durante la reproducción, en procesos separados para restauración, retirada, reapertura y activación tardía. Transit usó su dispositivo silencioso a 48 kHz. Las cuatro pruebas compararon 43 000 cuadros estéreo. En la prueba tardía hubo audio desde el cuadro 18 432 y coincidió con el PCM independiente sin conexión.

Se capturó la salida maestra de un DAW independiente durante la restauración, retirada y reapertura de un preset obligatorio. Cada captura WASAPI a 48 kHz en Windows x64 cubrió 43 000 cuadros estéreo. El PCM no nulo coincidió exactamente en los 30 000 cuadros de destino tras la restauración y reapertura. La retirada se mantuvo dentro del límite de silencio.

El segundo DAW rechazó abrir directamente el mismo OSTFP y conservó la sesión abierta. Aceptó el DAWproject preparado por el SDK como una pista. La exportación en Windows x64 cubrió 43 000 cuadros y coincidió con la panorámica central esperada de -3 dB dentro de unos 1.09e-8.

Se añadió un verificador del PCM maestro para la reproducción tras restaurar un preset obligatorio. El SDK 1.1.12 publicado reprodujo los mismos 30 000 cuadros. Se verificó la repetición con controles sintéticos. Quedan pendientes las capturas en un DAW.

Se publicó SDK 1.1.12. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de las seis descargas de GitHub coincidieron con el registro. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [Registro de publicación](../../../releases/receipts/SDK-1.1.12.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801)

El informe de Package C y las capturas guardadas de REAPER y Transit se empaquetaron con el wheel publicado del SDK 1.1.11. La reproducción sin conexión desde otra carpeta verificó 44 archivos y reprodujo los resultados. Se rechazó un cambio de un byte en la evidencia.

El informe de recuperación de Package C se contrastó con capturas guardadas de REAPER 7.86 y Transit 0.7.6 en Windows x64. Ambos colocaron el mismo WAV recuperado entre los fotogramas 12 000 y 42 000, y el PCM de cada aplicación coincidió antes y después de volver a abrir el proyecto.

Package C, Python y JavaScript compararon la selección, retirada y restauración del mismo preset obligatorio para un OSTFP con automatización lineal. En Windows x64, la retirada bloqueó el procesamiento y el WAV recuperado de 30 000 fotogramas coincidió byte a byte.

La aceptación de la distribución vuelve a intentar la misma exportación offline tras retirar un preset obligatorio. En Windows x64, Python y JavaScript con SDK 1.1.11 instalado coincidieron y confirmaron que se conservaron el OSTFP original y el WAV anterior.

La reproducción del WAV conservado incorpora la comprobación previa de Portable DSP. En Windows x64, Python y JavaScript coincidieron en la comprobación y el PCM en cuatro casos con retardo, recorte desde un punto no nulo, preset recuperado con automatización lineal y recursos opcionales. Se rechazó una frecuencia distinta en el grafo y se conservó el WAV existente.

Los anfitriones de referencia de Windows x64 para C ABI, Python y JavaScript recuperaron el preset obligatorio de OSTFP y comprobaron el WAV alternativo. Se rechazó la exportación al retirar el preset o modificar el comentario ZIP. El archivo modificado se rechazó antes de abrir recursos externos. El original y el WAV guardado se conservaron.

Se publicó SDK 1.1.11. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de las cinco descargas de GitHub coincidieron con el registro. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [Registro de publicación](../../../releases/receipts/SDK-1.1.11.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866)

Se añadió una consulta a la ABI C de Portable DSP para las entradas de detección y la configuración de bloques del compresor. Identifica los campos rechazados y el espacio auxiliar necesario sin recibir PCM ni un identificador.

Se añadió una comprobación previa sin PCM para el renderizado offline de Portable DSP en serie en Python y JavaScript. Comparte la validación con el renderizador y comprueba los canales y el ID del detector y los límites de recursos.

Se reprodujeron capturas de cadena lateral de dos DAW independientes con el SDK 1.1.10. Python, JavaScript y la ABI C coincidieron en 8191 fotogramas a 44,1 kHz y 131 069 a 48 kHz. La reproducción rechaza versiones distintas del SDK de Python y JavaScript.

Las dos implementaciones publicadas del SDK 1.0.0 devolvieron SDK.INVALID_ARGUMENT con entrada principal estéreo y detección mono. El control con detección estéreo produjo el mismo PCM Float32 en los SDK 1.0.0 y 1.1.10.

Se añadió una prueba de referencia x86-64 que prepara las entradas de la cadena lateral CLAP antes de medir la llamada de procesamiento. Mide muestras normales y subnormales dos veces en orden inverso y verifica el PCM y la restauración del modo de coma flotante.

El aviso de rendimiento de la cadena lateral CLAP en Windows se reprodujo con el mismo binario publicado. El validador independiente emitió el aviso en una de seis pruebas completas y en dos de seis pruebas aisladas. Los rechazos registran los SHA-256 de los binarios y registros, el código de salida y el motivo.

Las API de apertura de OSTFP de Python y JavaScript aceptan el SHA-256 de un archivo revisado. En el control de Windows x64, cambiar solo el comentario ZIP produjo el mismo diagnóstico que Package C. Se conservó el original y se bloqueó la apertura y la inspección de recursos.

Se añadió una prueba de distribución repetible para la referencia de restauración de instrumentos en JavaScript, con capturas sintéticas de dos hosts y seis controles de rechazo. El paquete npm y el wheel publicados pasaron la ejecución local.

Se publicó SDK 1.1.10. La distribución y la aceptación nativa pasaron en Windows, macOS y Ubuntu, y los tamaños y hashes SHA-256 de las cinco descargas de GitHub coincidieron. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.10) · [Registro de publicación](../../../releases/receipts/SDK-1.1.10.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49691627870) · [La publicación de la nota](releases/SDK-1.1.10.md)

Se añadió un verificador de referencia en JavaScript para restaurar instrumentos guardados. Las capturas archivadas de dos hosts independientes en Windows x64 coincidieron con el preset autorizado y las observaciones PCM de Python tras reabrir. Se rechazaron un OSTFP desactualizado, recursos ausentes o incorrectos, un estado guardado distinto, audio alterado tras reabrir y audio idéntico con un preset alternativo.

La compilación candidata anterior del SDK 1.1.10 pasó las 28 tareas de CI, pero los ejemplos incluidos de instalación apuntaban a 1.1.9. Se corrigieron los ejemplos y ahora la CI los coteja con los nombres de los paquetes.

La vista preliminar de apertura de Package C ABI 1 devuelve la ruta, versión, título, PPQ e identidad de la partitura verificada en scoreOverview. En Windows x64, el cliente C existente, Python y JavaScript coincidieron al faltar, no coincidir o recuperarse un recurso obligatorio. Quedan las pruebas de aceptación de develop en Linux y macOS.

Los informes de apertura en Python y JavaScript pueden devolver un resumen de la partitura verificada aunque falte un recurso externo. Indican la ruta, el título, la versión, el PPQ y el hash por separado de la disponibilidad de la lectura del proyecto completo.

Package C indica el ID del renderizado alternativo y la posición en regionIds si una región falta o utiliza otro recurso de audio. La vista de la partitura verificada por separado se mantiene disponible. [Pasos de recuperación](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Python y JavaScript devuelven el mismo código, causa, ruta del documento, JSON Pointer e ID del objetivo que C para estas referencias de región y la ausencia de la huella de Production.

Si un render guardado hace referencia a audio no declarado en Production, C, Python y JavaScript informan de la ubicación de audioAssetId y del ID de la alternativa de render, y bloquean la preescucha.

Si el recurso de audio guardado está declarado en Production pero le falta su vínculo en el Manifest, C, Python y JavaScript indican la ubicación de audioAssetId y bloquean la preescucha.

C, Python y JavaScript señalan el campo exacto y el ID de la alternativa guardada y bloquean la preescucha cuando esta apunta a datos que no son de audio o a un dispositivo, un grafo o un canal de origen ausente.

En un render guardado, C, Python y JavaScript señalan el segundo elemento de regionIds si se repite un ID y el objeto coverage si el Tick final supera el límite.

C, Python y JavaScript señalan el campo exacto y requieren una revisión independiente si el render guardado es una aproximación o una declaración del autor. Un render guardado sin región sigue siendo legible y no ofrece preescucha.

La consulta de restauración del instrumento admite el SHA-256 del OSTFP revisado. Si la evidencia medida corresponde a otro archivo, devuelve SDK.STALE_ARTIFACT antes de volver a verificar la captura del DAW.

Se publicó SDK 1.1.9. La distribución y la aceptación nativa pasaron en Windows, macOS y Ubuntu, y los tamaños y hashes SHA-256 de las cinco descargas de GitHub coincidieron. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [Registro de publicación](../../../releases/receipts/SDK-1.1.9.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [La publicación de la nota](releases/SDK-1.1.9.md)

Ya está disponible SDK 1.1.8. Las pruebas de distribución y aceptación nativa se completaron en Windows, macOS y Ubuntu. Los cinco archivos descargados de GitHub coincidieron en tamaño y SHA-256. El siguiente paso es comparar los diagnósticos de miembros ZIP ausentes y de falta de renderizado alternativo en los tres sistemas. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.8) · [Registro de publicación](../../../releases/receipts/SDK-1.1.8.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49628917916) · [La publicación de la nota](releases/SDK-1.1.8.md)

Se publicó la versión estable 1.1.7 del SDK. Las pruebas de distribución pasaron en Windows, macOS y Linux. Se descargaron los cinco archivos publicados y se verificaron sus tamaños y SHA-256. La especificación mantiene la versión OSTF 6.0.0. Los cambios en los diagnósticos de apertura de OSTFP y en Portable DSP, verificados por separado tras fijar la versión candidata, se integraron en develop. Quedan pendientes las pruebas de distribución del commit integrado en las tres plataformas. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.7) · [Registro de publicación](../../../releases/receipts/SDK-1.1.7.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49589873266)

Se publicó la versión estable 1.1.6 del SDK. La etiqueta señala el commit que superó las pruebas de distribución en Windows, macOS y Linux. Se volvieron a descargar los cinco archivos publicados y se verificaron sus tamaños y SHA-256. OSTF mantiene la versión 6.0.0. La vista previa de apertura de Package C ABI 1 informa de diagnósticos de recursos, partitura y Production e identifica el archivo original. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.6) · [Registro de publicación](../../../releases/receipts/SDK-1.1.6.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49563466075)

La CI de distribución conserva el primer guardado, el segundo y el resultado de deshacer en ambos sentidos tras recuperar el preset obligatorio. En Windows ambos hosts guardaron archivos idénticos y deshacer la segunda edición restauró el primer guardado exacto. El verificador rechazó la omisión de un sentido, sustituciones del preset o del resultado de deshacer y un sistema operativo incorrecto. [Procedimiento de aceptación](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Si Portable DSP declara un renderizado conservado y falta el SHA-256 de Production, C indica el documento y la ubicación y bloquea la apertura y la escucha. La identidad del archivo y la vista verificada de la partitura siguen disponibles. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Se regeneraron los enlaces a líneas de ejemplo en los seis archivos de referencia de API señalados por la CI de distribución de Ubuntu. La matriz nativa exige comprobar ZIP dañados, declaraciones del manifiesto y de versión, y la distinción entre audio de origen y audio alternativo. El verificador aceptó el informe de Windows y rechazó 12 informes alterados. [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49653001552/job/152930629792)

La matriz de aceptación nativa ahora exige la identidad del WAV obtenido al reabrirlo en JavaScript. Las evidencias de CI de Windows y Ubuntu registraron la misma salida de 96 044 bytes y el mismo SHA-256 que la vista previa de Python. En ambos informes se rechazaron la ausencia del registro de JavaScript, un hash distinto y una longitud inválida. El informe agregado de las tres plataformas ahora comprueba la ubicación del diagnóstico y la disponibilidad de las operaciones para tres entradas ausentes y una declaración duplicada. Aceptó el informe obtenido en Windows y rechazó diez informes con valores omitidos o modificados. La vista previa de apertura en C descarta ahora la escucha de audio guardado cuando no hay un enlace a recursos de Production. En Windows coincidió con Python y JavaScript. El paquete con audio conservado siguió requiriendo comprobaciones antes de reproducirlo. En Windows, C, Python y JavaScript distinguieron la entrada WAV normal de la alternativa guardada. La entrada normal no se ofreció como renderizado guardado, y el WAV retenido se reabrió con bytes idénticos.

Python y JavaScript volvieron a abrir el mismo OSTFP con informes generados por la rueda publicada del SDK 1.1.7 y por el SDK en desarrollo. Verificaron el preset y el WAV obligatorios y reprodujeron el WAV guardado byte por byte. Se rechazó un informe con una versión declarada sustituida antes de exportar el WAV. La prueba de aceptación de C incluye ahora la reapertura independiente en JavaScript. Los hosts de referencia de Tools para Python y JavaScript aplican el límite de bytes al abrir el proyecto. En Windows, rechazaron proyectos demasiado grandes o ausentes y conservaron el archivo de trabajo y el punto de control existente de SQLite. Ambos hosts rechazan la vista previa si el archivo desaparece o cambia durante la propuesta. Las pruebas en Windows conservaron el estado concurrente y no crearon una entrada de deshacer. Los hosts de Python y JavaScript reabrieron el OSTFP guardado por el otro tras recuperar los recursos, previsualizaron y guardaron una segunda edición y la deshicieron. En Windows, ambos archivos coincidieron y se restauró el primero de forma exacta. Las versiones publicadas del SDK también reabrieron el OSTFP editado dos veces. JavaScript 1.0.0 leyó el archivo sin recursos externos. JavaScript y Python 1.1.7 también leyeron el archivo recuperado con el ajuste preestablecido obligatorio del host, y coincidieron las identidades del archivo, de la partitura y del adjunto. La restauración del ajuste obligatorio verifica la identidad de la evaluación anterior. La referencia CLAP en Windows rechazó un cambio del comentario ZIP antes de iniciar el instrumento y obtuvo el mismo PCM cuando el archivo y el ajuste eran correctos. Las capturas conservadas de Transit y REAPER se verificaron con el SHA-256 del OSTFP registrado al capturarlas. Coincidieron los hashes del PCM tras reabrir cada proyecto. Se rechazó un archivo con solo el comentario ZIP modificado antes de leer los datos del DAW.

Python y JavaScript ahora informan de las versiones declaradas en el Manifest antes de abrir un OSTFP con recursos faltantes o una edición incompatible. Las versiones declaradas, las verificadas y el permiso de apertura se comunican por separado. Se eliminaron de la unidad C cinco descargas duplicadas de verificación del SDK 1.1.7, con un total de 45 763 296 bytes. Se conservaron los originales verificados y el comprobante de publicación. C ahora distingue un paquete con versión no admitida de una versión de partitura incompatible. En Windows, C, Python y JavaScript conservaron y rechazaron ambos archivos y coincidieron en el diagnóstico de la versión de partitura.

La verificación de distribución del commit integrado detectó cabeceras ausentes del consumidor de Portable DSP y una ruta de importación relativa de Python que fallaba al trasladar la prueba de Package C. Las dos correcciones se verificaron localmente en Windows x64. Pasaron dos casos CTest del paquete independiente y las 75 pruebas de Python y 82 de JavaScript. Queda pendiente la matriz integrada. [CI antes de la corrección](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49614888989)

El diagnóstico de apertura ahora identifica la posición de una entrada que no es un objeto en la lista de canales de Production. En Windows x64, los hosts de referencia de C, Python y JavaScript devolvieron SDK.INVALID_MANIFEST en /channels/1 de production.json para el mismo OSTFP. Las identidades del archivo coincidieron y C pudo leer el resumen verificado de la partitura. La vista previa de apertura en C ahora informa de la ubicación en el manifiesto y del ID de destino cuando falta en el ZIP una partitura, un documento auxiliar o un recurso declarado. En Windows x64, los hosts de referencia de C, Python y JavaScript coincidieron en el diagnóstico y la identidad del archivo original. La comprobación anterior de recursos en C sigue rechazando el archivo. Queda pendiente la verificación en Linux y macOS. Los hosts de referencia de C, Python y JavaScript en Windows comprobaron un manifiesto JSON dañado y declaraciones de versión ausentes. Conservaron la identidad original y bloquearon la apertura y operaciones posteriores. C indicó la ubicación de las declaraciones y conservó el estado de error de la API anterior. En Windows, C, Python y JavaScript devolvieron la misma identidad de entrada y rechazaron un ZIP OSTFP truncado. También se confirmó el estado de error de la API C anterior para comprobar recursos. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

La vista previa de C conserva el resumen de la partitura cuando falla un documento o audio adjunto y la partitura supera las comprobaciones de SHA-256 y estructura. Una suma o estructura inválida impide consultar el resumen. La apertura completa y la reproducción siguen bloqueadas. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

El host de referencia C indica el ID del recurso y su posición cuando no puede abrirlo o supera el límite de bytes. En Windows x64, los diagnósticos de C, Python y JavaScript coincidieron para un primer o segundo archivo ausente y para un archivo demasiado grande. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

En Windows x64, un consumidor C compilado fuera del código fuente del SDK comprobó la vigencia del OSTFP en una instalación reubicada. El mismo consumidor C ya compilado produjo informes idénticos byte a byte con ambas DLL, tanto con el recurso imprescindible ausente como después de verificarlo. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

El host C de referencia comprueba el SHA-256 revisado del OSTFP. Con el mismo archivo devuelve el informe de apertura habitual. Un cambio solo en el comentario ZIP da el mismo diagnóstico que Python antes de leer los archivos indicados. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

CTest ejecuta la comparación de la captura CLAP y el validador independiente. Las cinco pruebas seleccionadas pasaron en Windows x64. El validador notificó una advertencia sobre el tiempo de proceso con entradas subnormales en Debug. [Pasos para reproducir](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

El módulo CLAP de captura ejecutó la cadena común en el host de referencia a 48 kHz y coincidió en 96 000 fotogramas estéreo desde el fotograma cero. El comando comprueba la posición y la forma de onda. La sesión aislada del DAW independiente no inició la captura. [Pasos para reproducir](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

El host de referencia CLAP identifica el parámetro del complemento de ganancia y envía eventos con posiciones de fotograma. En Windows x64, la cadena con filtro de paso bajo y retardo en el host coincidió con la forma de onda común y el silencio tras el reinicio para tres frecuencias y cuatro tamaños de bloque. [Pasos para reproducir](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

El host WASAPI de Windows 11 x64 ejecutó 64 bloques por frecuencia a 44,1, 48 y 96 kHz con la DLL Debug y la ABI de C 1. El PCM coincidió con la referencia y la instrumentación no observó operaciones de memoria de la CRT de depuración ni operaciones de E/S del proceso. El host comparó el PCM antes de enviar silencio. Quedan por verificar las sesiones largas en un host independiente y la salida física. [Pasos para reproducir](../sdk/portable-dsp/README.md#run-the-planar-chain-in-wasapi)

El programa C externo verificó la prueba compartida de ganancia, paso bajo y retardo mediante la DLL Debug instalada en 12 configuraciones. Comprobó la forma de onda y el reinicio, y observó las asignaciones y liberaciones de la CRT Debug y la E/S del proceso en cada bloque. [Pasos para reproducir](../sdk/portable-dsp/README.md#build-and-run)

El ejemplo en C se compiló como proyecto independiente y verificó la biblioteca compartida instalada mediante la ABI C pública. Las pruebas de C y C++ usan las mismas entradas y valores esperados y verifican los eventos de ganancia, la salida estéreo y el silencio tras el reinicio a tres frecuencias y cuatro tamaños de bloque. [Pasos para reproducir](../sdk/portable-dsp/README.md#build-and-run)

La cadena preparada de ganancia, filtro paso bajo de un polo y retardo fijo coincidió con la salida calculada a tres frecuencias de muestreo y cuatro tamaños de bloque. Los cambios de ganancia, el retardo de tres fotogramas y el silencio tras el reinicio coincidieron con la referencia. No se observaron asignaciones ni liberaciones de memoria C++ durante el procesamiento. [Pasos para reproducir](../sdk/portable-dsp/README.md#build-and-run)

SDK 1.1.7 reúne los diagnósticos de referencias de los documentos OSTFP, el acceso a la vista general de la partitura durante la recuperación y la reproducción independiente del WAV guardado. El candidato fija los metadatos ZIP de prueba y regenera los enlaces a ejemplos de la referencia de API. [La publicación de la nota](releases/SDK-1.1.7.md)

La API de C puede mantener disponible la vista general de la partitura cuando un recurso obligatorio ausente o incorrecto impide abrir todo el OSTFP. Si faltaba el preajuste y la partitura era inválida, el informe indicó ambos problemas y conservó el archivo original. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Tras verificar el preajuste obligatorio, el anfitrión de referencia JavaScript reabrió por su cuenta el mismo OSTFP que el de Python y escribió el WAV guardado en otro archivo. Ambos WAV coincidieron byte a byte. Las comprobaciones rechazaron un recibo de revisión alterado y la sustitución del archivo de evidencia. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript coinciden en el diagnóstico del ID de documento y del ID de revisión declarados por un documento complementario. Los ID obsoletos identifican el campo exacto. Los ID correctos superaron la apertura cuando el anfitrión proporcionó el recurso verificado. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript coincidieron al detectar diferencias de versión y SHA-256 en referencias a la partitura de Portable DSP y Musical Expression. El diagnóstico indica el ID del documento complementario, su ruta y el campo correspondiente. El archivo original se conserva y la API de C puede leer la vista general de la partitura. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript coincidieron al comprobar referencias válidas y obsoletas de Musical Expression a Production. El diagnóstico identifica el ID del documento, la ruta del miembro y el JSON Pointer. Se conservan la vista general de la partitura y el archivo original. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Se comprobó que el SDK de Python instalado vuelve a verificar el recibo existente y exporta el mismo WAV desde una copia con las marcas de tiempo del ZIP actualizadas. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Tras reparar la referencia DSP, la prueba rechazó la escucha con el recibo anterior y no creó ningún WAV. Con un recibo de revisión explícita del DSP modificado, el WAV guardado coincidió byte a byte con la escucha del proyecto original revisado. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript comprobaron la reapertura de un OSTFP separado después de corregir la referencia DSP obsoleta a Production y proporcionar el preset autorizado. El archivo original rechazado y todos los miembros ajenos al cambio se conservaron byte a byte. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript indican el ID y la ruta del documento DSP y el JSON Pointer si un documento Portable DSP hace referencia a un SHA-256 de Production obsoleto. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

En una rama separada de la versión candidata 1.1.6, los lectores detectan referencias de Production a una versión o un SHA-256 incorrectos de la partitura. C, Python y JavaScript coinciden en el ID del documento, la ruta y el JSON Pointer. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Las mejoras de diagnóstico de apertura de OSTFP se agruparon en la versión candidata SDK 1.1.6. Las llamadas existentes de C ABI 1 se conservan. El proceso de distribución verifica los recursos, los diagnósticos de partitura y Production Session y la escucha después de la recuperación. [La publicación de la nota](releases/SDK-1.1.6.md)

Se añadió una vista previa de Package C ABI 1 que indica las versiones declaradas, la conservación del original y el estado por operación. En Windows x64, C y Python coincidieron para un preset obligatorio ausente, no coincidente y verificado. También se comprobaron la vista general de una partitura antigua y la conservación de una edición no compatible. C, Python y JavaScript coincidieron en los códigos, los ID de recursos y el JSON Pointer para presets opcionales ausentes, no coincidentes y recuperados. La vista general sigue disponible cuando falta un preset opcional. La salida de la API C anterior coincidió byte a byte y se liberaron 10 376 080 bytes de archivos intermedios de compilación. Queda comparar los resultados en CI en tres sistemas. La vista previa de apertura comunica la ruta real y el diagnóstico de una partitura inválida después de verificar los recursos del OSTFP. Devuelve el SHA-256 del original y bloquea el guardado y la ejecución. La API C también informa de la ruta y la identidad del original cuando el hash de una partitura, un documento adjunto o un recurso no coincide con el manifiesto. C, Python y JavaScript también coincidieron en la ruta y el JSON Pointer de una lista de canales no válida en Production Session. La API C indica por separado la disponibilidad de la vista general de la partitura. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Package C y Python coincidieron al detectar los bytes ausentes, no coincidentes y verificados de un preset obligatorio en el mismo OSTFP. Tras recuperar el preset, el WAV de preescucha coincidió con la suma revisada. Un recibo obsoleto conservó el original y el WAV existente. El comando público de aceptación y el CI nativo de los tres sistemas operativos incluyen ahora esta prueba. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

El candidato SDK 1.1.5 reúne la edición tras recuperar recursos en el host JavaScript de referencia, la comprobación de reapertura del preset en una DAW real, la regresión de la cadena lateral CLAP y la conservación de evidencias al fallar. La especificación es OSTF 6.0.0. El CI de distribución valida el commit candidato en Windows, macOS y Linux. [La publicación de la nota](releases/SDK-1.1.5.md)

SDK 1.1.5 se publicó desde el commit que superó el CI de distribución en tres sistemas operativos. Se volvieron a descargar los cinco archivos públicos y se verificaron sus tamaños y sumas SHA-256. La especificación es OSTF 6.0.0. La versión incluye los hosts de referencia para intercambiar ediciones revisadas tras recuperar recursos y pruebas de aceptación para reabrir presets y verificar la cadena lateral CLAP. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [Registro de publicación](../../../releases/receipts/SDK-1.1.5.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49543040130)

El candidato a SDK 1.1.4 incluye los cambios de velocidad revisados tras recuperar recursos y la restauración del estado de coma flotante del host en Gain CLAP. Usa OSTF 6.0.0. Se verificará la distribución en los tres sistemas operativos antes de publicar. [La publicación de la nota](releases/SDK-1.1.4.md)

Se publicó SDK 1.1.4 desde el commit que superó las pruebas de distribución en los tres sistemas operativos. Se descargaron de nuevo los cinco archivos públicos y se verificaron sus tamaños y sumas SHA-256. La especificación es OSTF 6.0.0. La edición revisada tras recuperar recursos se publicó como función preliminar. Se recuperaron unos 58 MB al eliminar tres archivos ZIP intermedios verificados de SDK 1.1.3. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [Registro de publicación](../../../releases/receipts/SDK-1.1.4.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49530585634)

La prueba de cadena lateral de CLAP en Windows procesó 16 bloques consecutivos con números subnormales. Verificó la salida, los bytes de entrada y la restauración del modo de coma flotante tras aceptar o rechazar el procesamiento. El validador independiente superó 32 casos con el mismo binario. Al repetir cuatro veces el caso de tiempo, hubo dos éxitos y dos advertencias. El CI conserva el JSON y stderr cuando el validador avisa. [Procedimiento de verificación](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

Se guardó una nota con el preset asignado en una DAW de Windows. Un proceso nuevo volvió a abrir el proyecto y lo renderizó. Los 10.240 fotogramas estéreo a 48 kHz coincidieron exactamente, con una diferencia máxima de un código PCM24 respecto a la referencia. Los 12 bytes del estado del preset se conservaron. Una prueba de aceptación comprueba ahora la reapertura con solo los dos archivos WAV. [Pasos para reproducir](SDK_ADOPTION.md#instrument-preset-map-draft)

Los hosts de referencia JavaScript y Python verificaron la recuperación sobre el mismo OSTFP, intercambiaron propuestas, guardaron, volvieron a abrir y ejecutaron Deshacer. Los archivos OSTFP guardados coincidieron byte por byte y se rechazaron propuestas modificadas y operaciones Guardar o Deshacer en conflicto. Queda por verificar el guardado directo con el host JavaScript en una DAW real. El siguiente paso es ejecutar la prueba en el CI de distribución de tres sistemas operativos. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

En una DAW de Windows se aplicó a la toma MIDI la velocidad aprobada después de recuperar los recursos. Se guardaron el proyecto editado y el proyecto después de deshacer. Al abrirlos en un proceso nuevo se conservaron los bytes MIDI correspondientes. La comprobación rechazó un intento de deshacer obsoleto tras una edición concurrente. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

El host de referencia de Python aprobó una vista previa tras recuperar los recursos, guardó el cambio de velocidad en SQLite, volvió a abrirlo y lo deshizo. Se rechazan los cambios que difieren de la vista previa y los guardados que entran en conflicto. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Tras recuperar los recursos se puede preparar un OSTFP con un cambio de velocidad que coincida con el Score revisado. TypeScript y Python generaron la misma salida. Las pruebas confirmaron la actualización de las referencias de Production, la conservación de las declaraciones externas y los recursos empaquetados, y la reapertura. [Uso](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Una DAW en Windows ejecutó cinco comprobaciones de recuperación previas a la edición mediante el host de referencia de Python. Se conservaron el archivo, los eventos MIDI, la revisión y las etiquetas de deshacer y rehacer. Ambas operaciones funcionaron y los eventos MIDI coincidieron al volver a abrir el proyecto nativo en un proceso nuevo. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Las comprobaciones de recuperación de recursos de Package C ABI y Tools cuentan con un comando reproducible. En Windows se comparó un preset ausente, uno distinto y uno verificado. Se confirmó que el archivo quedó intacto y el host se detuvo antes de contactar a una herramienta. La CI de distribución confirmó que las decisiones coincidían en los tres sistemas operativos. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49522587381)

Se preparó el candidato a SDK 1.1.3 con la comprobación del alcance de edición tras recuperar recursos y una prueba de reevaluación en la CI de distribución de los tres sistemas operativos. La prueba en una DAW de Windows se detuvo durante el escaneo inicial de plugins. Queda pendiente comprobar la edición y la reapertura en esa DAW. [La publicación de la nota](releases/SDK-1.1.3.md)

Se publicó el SDK 1.1.3. La etiqueta identifica el commit verificado por la CI de distribución en los tres sistemas operativos. Se volvieron a descargar los cinco archivos publicados y se comprobaron sus tamaños y huellas SHA-256. La especificación es OSTF 6.0.0. La comprobación del alcance de edición tras recuperar recursos está en vista previa. Al eliminar diez descargas duplicadas verificadas de versiones anteriores se liberaron unos 90 MB. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.3) · [Registro de publicación](../../../releases/receipts/SDK-1.1.3.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49517167980)

La comprobación tras recuperar recursos se integró en los hosts de referencia de Tools para JavaScript y Python. En un OSTFP común se compararon un preset ausente, uno distinto y uno verificado, un hash de origen obsoleto y un archivo ilegible. Tras verificar el preset se habilitó la lectura y la edición quedó pendiente de una revisión de dependencias. Todos los casos preservaron el original, el historial de deshacer y el directorio de salida. El siguiente paso es repetir la evaluación en un host real independiente. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

El receptor de audio conservado ahora admite el hash del OSTFP comprobado al abrirlo. Rechaza un hash obsoleto antes de abrir los recursos o el registro. Pasaron las 29 pruebas de regresión de preescucha y recuperación con la distribución Python del SDK 1.1.1. Tras la publicación se eliminaron tres archivos CI duplicados y se liberaron unos 58 MB.

En una rama separada del candidato del SDK 1.1.2, ya se puede inspeccionar el alcance de edición de un OSTFP con los recursos obligatorios recuperados. El caso compartido para TypeScript y Python compara la identidad original, los rechazos por bytes ausentes o distintos y las revisiones del paquete y sus documentos complementarios que siguen siendo necesarias.

El WAV alternativo recuperado con el preajuste requerido coincidió con las grabaciones de guardado y reapertura de REAPER y Transit. El intervalo fue de los frames 12000 a 42000 a 48 kHz. Las dos reproducciones coincidieron en el hash del WAV y las identidades de origen del render. Los preajustes ausentes o alterados y las selecciones obsoletas de OSTFP o registro se rechazaron con diagnósticos localizados. Se reutilizaron grabaciones existentes.

Se publicó el SDK 1.1.2. La etiqueta fija el commit que pasó las 28 tareas de CI de distribución en tres sistemas operativos. Se volvieron a descargar los cinco archivos públicos y se verificaron su tamaño y su SHA-256. La edición de la especificación es OSTF 6.0.0. El trabajo posterior sobre el alcance de edición quedó registrado en otra rama. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.2) · [Registro de publicación](../../../releases/receipts/SDK-1.1.2.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49505370261)

Los anfitriones de referencia de JavaScript y Python verifican el preajuste y el WAV obligatorios que selecciona el usuario y vuelven a evaluar el mismo OSTFP. Comprueban el hash del archivo antes de abrir los recursos. El caso compartido cubre archivos ausentes, discrepancias de hash, recuperación, revocación, selección obsoleta y un archivo local ilegible. La preescucha, la edición, el renderizado y el procesamiento en tiempo real requieren sus propias comprobaciones. El paquete npm y el wheel publicados del SDK 1.1.0 reprodujeron el flujo, incluida la convención de llamadas del SDK 1.0 y nueve pruebas de comprobación previa de DSP nativo. El siguiente paso es comparar los lectores nativos con el mismo caso. [Pasos de recuperación](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

El lector de referencia Package C ABI existente para Windows x64 también coincidió en cinco decisiones sobre recursos del mismo OSTFP, los controles de recursos opcionales y duplicados y el hash del archivo original. Se corrigió la diferencia en la referencia de API señalada por la CI de distribución. Se volverá a verificar en el siguiente candidato.

El flujo de recuperación se preparó como SDK 1.1.1, un candidato de mantenimiento para OSTF 6.0.0 que conserva las operaciones estables del SDK 1.0. La distribución se verifica contra el commit candidato y su publicación requiere una aprobación separada. [Liberación de notas](releases/SDK-1.1.1.md)

Se publicó el SDK 1.1.1. La etiqueta fija el commit que pasó las 28 tareas de CI de distribución en tres sistemas operativos. Se volvieron a descargar los cinco archivos públicos y se verificaron su tamaño y su SHA-256. La edición de la especificación es OSTF 6.0.0. El siguiente hito continúa la transferencia de audio conservado en una rama separada. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [Registro de publicación](../../../releases/receipts/SDK-1.1.1.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49496462261)

Se prepara SDK 1.1.0 como versión intermedia formal. La especificación de referencia es OSTF 6.0.0 y la base de compatibilidad publicada es SDK 1.0.0. Tras verificar los paquetes y sus hashes se publicará la versión.

Se publicó el SDK 1.1.0 para OSTF 6.0.0. La etiqueta de publicación fija el commit 55fd568e7f1d, que pasó la CI de distribución en Windows, macOS y Linux. Se volvieron a descargar los cinco archivos públicos y se verificaron su tamaño y su SHA-256. Quedan pendientes el guardado y la reapertura de MIDI 2.0 en DAW independientes, la cobertura de anfitriones AU y las pruebas adicionales de seguridad en tiempo real. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.0) · [Registro de publicación](../../../releases/receipts/SDK-1.1.0.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49470716425)

La CI del candidato `5415c1543f20` pasó los mismos casos en ambos anfitriones de referencia de Tools. La tarea DSP WAV de Windows agotó sus 8 minutos tras subir los artefactos. El límite se amplió a 15 minutos. Se revisaron las seis diferencias de firmas de API, incluidos los argumentos adicionales y los cambios en los resultados de inspección. En `sdk/SCOPE.json` se registran los valores hash exactos y el análisis de compatibilidad. Pasaron las cinco pruebas unitarias de la comprobación. El siguiente paso es ejecutar la CI de distribución para el commit que contiene este cambio.

El ejemplo CLAP en Windows ahora puede consultar cadenas de espera en un hilo de observación. En Transit la calibración de mutex tuvo éxito y se comprobaron 201 callbacks y 96000 fotogramas estéreo a 48 kHz. No pudo atribuirse ninguna muestra de espera a un callback, por lo que la prueba quedó inconclusa. Los intentos en REAPER no produjeron una captura utilizable.

Los ejemplos receptores en Python y JavaScript vinculan las grabaciones sostenidas al grafo guardado en el OSTFP que se abre. Coincidió todo el JSON en seis casos: condiciones normal y estricta, proyección original, ID de grafo incorrecto, documento DSP ausente y relación del compresor modificada. El diagnóstico localizó el campo modificado y el proyecto siguió siendo legible.

El grafo compresor Portable DSP guardado coincidió con la entrada de detección medida en dos DAW independientes. En Windows x64 a 48 kHz, el grafo y la C ABI reprodujeron los 96000 fotogramas estéreo de cada captura byte a byte. La C ABI mantuvo el estado entre 488 y 950 bloques observados. La verificación se reprodujo tras trasladar el conjunto y rechazó el control sin documento DSP. Un host siguió sin cumplir la condición estricta de recursos en vivo.

La matriz de adopción del SDK admite capturas MIDI 2.0 antes de guardar y al reabrir. Una prueba de traslado con trazas medidas del host de referencia reprodujo el Clip File guardado, el orden UMP y 8000 fotogramas PCM estéreo. Rechazó el cambio de un byte en el PCM reabierto e indicó su ubicación en el recibo. Otra ejecución cotejó los binarios locales. Queda por verificar la entrega en un DAW independiente tras guardar y reabrir.

El ejemplo de aceptación MIDI 2.0 verifica un recibo que vincula el proyecto guardado, el ejecutable del host, el binario CLAP y las dos capturas. Pasaron 19 pruebas, incluida la detección de sustituciones y sesiones duplicadas. La reproducción confirmó la entrega en el host de referencia y su ausencia en el DAW independiente. Queda pendiente verificar la entrega tras guardar y reabrir en un DAW independiente.

El SDK reconstruyó las entradas del mismo OSTFP y comparó el grafo Portable DSP guardado con la cadena lateral CLAP de REAPER 7.86. En Windows x64 a 48 kHz, los 3000 fotogramas estéreo coincidieron en cada etapa: conexión, desconexión, deshacer y reapertura. La captura precede a la salida al dispositivo. Las transferencias verificadas de estados y recursos son candidatas a una versión intermedia, pendiente de comprobar la distribución en tres sistemas operativos con un commit fijo.

La transferencia de entrada lateral mediante DAWproject ahora puede calcular las formas de onda con detector activo y en silencio a partir de un grafo Portable DSP guardado. El DAWproject generado fue idéntico byte a byte al importado en Transit. Las cinco capturas conservadas coincidieron con las formas de onda del grafo, incluida la importación, el estado activo, la desconexión, Deshacer y la reapertura. Una relación de compresión distinta se rechazó antes de exportar, indicando la ubicación del campo guardado.

Transit y REAPER procesaron una nueva captura de 96.000 tramas cada uno. La entrada del detector y el PCM coincidieron dentro de la tolerancia, y todos los callbacks observados cumplieron los plazos. La política estricta rechazó esta captura por la actividad registrada del proceso de Transit. Los lectores Python y JavaScript coincidieron en la ubicación del primer callback y sus contadores.

La comprobación de un grafo guardado ahora verifica observaciones de un punto de conexión CLAP. La salida silenciosa en Windows x64 midió 300 bloques por ruta a 48 kHz y 480 tramas. No hubo asignaciones en el montón ni E/S dentro del alcance observado. Todos los bloques CLAP cumplieron el plazo y un bloque C ABI lo superó. La comprobación rechazó la observación con otro módulo CLAP.

La comprobación de arranque rechaza un OSTFP ilegible o un grafo DSP incompatible antes de cargar la biblioteca. Con observaciones del punto de conexión vinculadas a los mismos binarios de C ABI 1, 48 kHz cumplió la condición de conservar la frecuencia y 96 kHz se rechazó porque el punto de conexión lo convirtió a 48 kHz. Se reprodujo la comparación de 96.000 tramas de dos hosts independientes y la política sin actividad de recursos rechazó la actividad registrada.

Python y TypeScript rechazaron dos casos con un coeficiente o un ancho de entrada booleano. La comprobación previa de Windows x64 cargó C ABI 1, reconoció la configuración guardada válida y rechazó la incorrecta con un puntero en el orden original de nodos antes de comprobar el punto de conexión.

El renderizador sin conexión de Portable DSP ahora localiza ID de entrada, nodos y extremos de conexiones no válidos. TypeScript y Python coincidieron en los JSON Pointer de ocho casos adicionales que usan el segundo grafo del documento guardado. En los 43 casos, los códigos, los mensajes y el PCM de las ejecuciones correctas coincidieron con las distribuciones locales anteriores.

La evidencia del guardado y la reapertura nativos del DAW quedó vinculada a las pruebas del receptor para la misma partitura. Las dos exportaciones de MultitrackStudio Lite 11.4.2 contenían la misma interpretación, pero el modo estricto rechazó los cambios de grupo, atributos de altura y posición de eventos frente al UMP original. Un Clip File incrustado que difiere indica la ruta del miembro y la posición del paquete.

El procesamiento MIDI 2.0 en el host CLAP de referencia produjo PCM idéntico al cambiar la división de bloques y al reabrir. La reproducción de la captura conservada de REAPER para la misma partitura confirmó notas MPE y PCM idénticos antes y después de reabrir. El control MIDI 2.0 indicó la falta de declaración y de entrega de UMP. Cambiar solo el destino UMP generó un diagnóstico JSON con la posición del paquete y la trama.

Se volvió a abrir el mismo OSTFP y se renderizó con FluidSynth 2.6.3 para MPE y con el receptor de referencia para MIDI 2.0. En Windows x64 a 48 kHz cada ruta reprodujo exactamente su PCM tras la reapertura. La prueba MPE mantuvo la otra voz idéntica byte a byte y la prueba MIDI 2.0 detectó un índice de nota incorrecto.

Se añadió un ejemplo de referencia que compara MIDI 1.0, MPE y MIDI 2.0 antes de exportar la misma partitura con dos notas superpuestas de igual altura. Python 3.11.0 y 3.13.9 produjeron el mismo JSON con el SDK instalado. La reproducción y el envío a puertos quedan fuera de esta comprobación.

Tras extraer el ZIP de aceptación en otra ubicación, el wheel incluido reprodujo los mismos diagnósticos MIDI. La reproducción verificó 822 archivos del inventario.

La copia de desarrollo de Windows superó las pruebas de distribución de npm y wheel. Se regeneraron los 18 esquemas preparados y las fuentes de la especificación, y las sumas SHA-256 de los paquetes coincidieron. La evaluación de la versión requiere pruebas de distribución en Windows, Ubuntu y macOS para el commit candidato fijado.

Cuando falla la restauración nativa de varias pistas, cada pista puede usar su WAV de sustitución revisado. El host CLAP de referencia entregó dos estados guardados distintos a un plug-in de control incompatible y ambos se rechazaron. SDK 1.0.0 reprodujo ambos WAV byte a byte y mantuvo la ruta nativa de la otra pista si solo se aportaba un rechazo. Los recibos duplicados o con el estado de otra pista identificaron el recibo y conservaron el OSTFP original y la salida existente. El ZIP trasladado reprodujo la salida.

Se verificaron una discrepancia de audición y un rechazo de estado nativo en dos pistas del mismo proyecto. Para reutilizar la audición se comprobaron el archivo y recibo originales, el preset, el WAV aprobado, las notas y el reloj. REAPER y Transit guardaron sus proyectos nativos y los reabrieron en procesos nuevos. Las cuatro exportaciones PCM24 a 48 kHz coincidieron exactamente con la suma estéreo aprobada de 10 240 fotogramas. El ZIP de 26 archivos reprodujo el resultado en otra carpeta y rechazó sustituciones con hashes recalculados de la referencia de medios, el PCM y el recibo original.

Se reprodujo el caso mixto en REAPER con rutas directas al máster. La pista principal cambió al instrumento nativo solo al restaurar el estado correcto para la generación y ruta vigentes a tiempo. La reapertura en otro proceso reprodujo la decisión. Los cuatro controles mantuvieron el WAV principal. El WAV de la otra pista continuó en todos los casos y se cotejaron 30 720 fotogramas estéreo por captura a 48 kHz. Los ciclos con WAV coincidieron exactamente y el ciclo con cambio difirió como máximo en un código PCM24. La extracción del ZIP de 73 archivos produjo el mismo resultado.

Transit 0.7.6 reprodujo el mismo caso mixto en Windows x64 con audio nulo a 48 kHz y bloques de 512 tramas. Se cotejaron 36 864 tramas estéreo en cada uno de los seis casos. Los comprobantes tardíos, ausentes, de una generación anterior o de otra ruta conservaron ambos WAV con exactitud. El instrumento principal sonó una trama antes en la primera reproducción y tras reabrir la sesión preparada. Sin alinear, la diferencia máxima fue de 19 019 códigos PCM24. Al aplicar el desfase observado a la comparación, la diferencia máxima de la pista principal y del máster fue de un código y el segundo WAV permaneció alineado. La comprobación se reprodujo trasladando el ZIP de 69 archivos. Quedan por verificar el cambio con precisión de muestra y la salida física.

Se midieron los eventos MIDI que Transit entregó al instrumento CLAP en la primera ejecución, tras reabrir y en el caso de disponibilidad tardía. La partitura sitúa el inicio y la liberación en las tramas 25 576 y 28 651. El instrumento los recibió en 25 575 y 28 650 en los tres casos. La diferencia aparece antes del selector. La salida del instrumento también fue idéntica en el control que mantuvo los WAV. El ZIP de 48 archivos reprodujo la comprobación después de trasladarlo y el verificador rechazó un registro de inicio alterado en una trama.

El selector de referencia incorpora una comprobación temporal opcional para los hosts que exigen alineación de muestra. Conserva el WAV de respaldo si no recibe antes del límite evidencia de la misma ruta, estado y generación. Un desfase identifica la primera posición distinta junto con la trama esperada y la observada. En Transit, con el estado del instrumento válido y sin evidencia temporal anticipada que cumpliera el requisito, se obtuvo source-timing-unavailable y coincidieron exactamente los dos WAV. Los próximos ensayos compararán otras frecuencias y tamaños de bloque y verificarán una ruta nativa alineada en un host real.

Se repitió la comprobación de tiempos con un dispositivo WASAPI. Se solicitaron 128 tramas y se observaron bloques de 480. A 48 kHz, ambos WAV de respaldo coincidieron exactamente durante 36 864 tramas estéreo. El instrumento recibió los eventos de inicio y liberación una trama antes, igual que con el audio nulo de 512 tramas. La medición se hizo dentro de la devolución de llamada del host. Falta medir la salida física.

Se ajustaron el dispositivo y el proyecto a 44,1 kHz y se midieron bloques WASAPI de 441 tramas. Al convertir el tiempo relativo al inicio del clip, las tramas esperadas de inicio y liberación fueron 25 495 y 28 320. El instrumento recibió los eventos exactamente en esas tramas en la primera reproducción y tras reabrir en otro proceso. Todavía no había prueba temporal antes del límite de cambio, por lo que se conservaron los dos WAV. El PCM del selector y el máster coincidió bit a bit tras reabrir. Un ZIP trasladado de 33 archivos reprodujo el resultado y rechazó cambios en la frecuencia y un desplazamiento de una trama en el inicio.

En Transit a 44,1 kHz, la medición del ensayo habilitó el cambio al instrumento antes del límite, tanto en la primera reproducción como al reabrir en otro proceso. El adaptador comprueba que el proyecto actual coincide con el del ensayo salvo el título derivado del destino del guardado, y vincula las tramas de inicio y liberación observadas a la ruta actual. Se compararon 36 864 tramas estéreo por ejecución. Tras el cambio, el selector y la salida directa del instrumento coincidieron bit a bit. La diferencia máxima de la segunda ruta fue de 0,0625 códigos PCM24. El instrumento, el selector y el máster reprodujeron sus señales bit a bit tras reabrir. El ZIP trasladado de 66 archivos reprodujo el resultado y rechazó cambios en la generación del comprobante temporal, el tempo del ensayo y el WAV de respaldo. Falta medir el tiempo de la salida física.

Se compararon dos intervalos a ambos lados del cambio al instrumento mediante el bucle de proceso de WASAPI. La reproducción comenzó tras el aviso de captura lista y se grabó por separado a 44,1 y 48 kHz. Los desplazamientos de los dos intervalos coincidieron en cada una de las cuatro grabaciones, incluida la primera reproducción y la reapertura. La diferencia absoluta máxima fue de 0,000424 a 44,1 kHz y de 0,003155 frente a una referencia convertida linealmente a 48 kHz. Se rechazó una captura simultánea con un intervalo alterado aunque WASAPI no indicara una discontinuidad. El ZIP trasladado de 109 archivos reprodujo el resultado. La medición cubre el bucle de proceso. Queda por medir la salida física.

Se verificaron las mismas condiciones estrictas de tiempo en REAPER a 48 kHz. La entrada CLAP del ensayo y de la ejecución real recibió el inicio y la liberación en las tramas 25 576 y 28 651. Un comprobante válido seleccionó el instrumento nativo en la trama 24 576, tanto al reproducir por primera vez como tras reabrir en otro proceso. Un inicio desplazado una trama y la ausencia de comprobante conservaron exactamente ambos WAV de respaldo. Se compararon 30 720 tramas estéreo por caso. El ZIP de 54 archivos permitió repetir la verificación tras trasladarlo y se rechazaron las modificaciones del tiempo y del proyecto de ensayo. La medición cubre las devoluciones de llamada del instrumento y del host.

El medidor del máster de REAPER silencia la salida de forma predeterminada, por lo que se habilitó expresamente el paso de audio para capturar la salida. Con WASAPI a 48 kHz se cotejaron 24 289 tramas estéreo de tres ventanas y del silencio entre ellas, tanto en la primera reproducción como tras reabrir en otro proceso. La captura del proceso coincidió bit a bit con el PCM del host. Al aplicar el nivel medido de Windows, la captura aislada del dispositivo tuvo un error absoluto máximo de 8,36×10⁻¹⁰ y un reloj continuo. El ZIP trasladado de 71 archivos reprodujo la verificación, y ambas comprobaciones rechazaron PCM alterado en el silencio. El alcance cubre la salida digital. La salida física sigue sin medirse.

Los cuatro ZIP originales de pistas congeladas permiten verificar juntos los controles temporales de REAPER, su salida WASAPI y el bucle de proceso de Transit con SDK 1.0.0. El perfil de aceptación fija el SHA-256 y el tamaño de los archivos e indica el host, adaptador y alcance de medición registrados. El verificador extrae un ZIP de captura cada vez y borra los archivos temporales al terminar. La ejecución en Windows x64 reprodujo los informes y rechazó un archivo intercambiado y una edición de un byte que conservaba el tamaño. Los originales son registros de prueba locales y pueden contener rutas de la máquina de grabación.

Las copias para terceros usan rutas relativas a medios en 22 proyectos guardados y eliminan los destinos de renderizado locales de los RPP. Los WAV están en las ubicaciones referenciadas y se conservan los bytes originales de OSTFP y PCM. Se registraron los valores SHA-256 de los proyectos y del conjunto antes y después del traslado, y se reprodujeron los tres resultados de tiempo, audio y cambio de fuente. El ZIP de 56 archivos se extrajo por separado y se verificó con el SDK 1.0.0 instalado sin abrir un DAW. Los controles rechazaron rutas locales inyectadas en texto RPP, Transit y OSTFP anidado.

La prueba de aceptación solicita lectura, conservación de datos desconocidos, edición y renderizado sin conexión en una oferta. Comprueba la selección del visor y la del editor que conserva datos. El renderizado limitado a estéreo de 48 kHz requiere más comprobaciones. El mono a 44,1 kHz se rechaza con las ubicaciones de ambos límites. Los cuatro resultados coincidieron en Python y JavaScript con el código local y el SDK 1.0.0 instalado. La especificación y la API pública se mantienen.

La DLL de la C ABI instalada en Windows ejecutó en serie la ganancia, el biquad y el retardo. A 48 y 96 kHz, los 17 fotogramas estéreo coincidieron con la referencia PCM con particiones de cuatro y siete fotogramas. En las 16 llamadas no se registraron asignaciones ni liberaciones del CRT de depuración compartido ni incrementos en los contadores de E/S del proceso. Los controles de lectura síncrona y de memoria sí registraron actividad.

Un hilo observador muestreó la misma cadena de la C ABI de Windows. Cada una de las cinco ejecuciones procesó 32 768 bloques de 128 tramas a 48 kHz. En 115 observaciones activas no se detectaron esperas ni estados desconocidos. Se detectaron el mutex conocido y su propietario en todas las ejecuciones, y falló el control que introdujo una espera durante el procesamiento. Quedan fuera las esperas breves entre muestras, las no compatibles con el observador de Windows y los plazos del DAW.

El ZIP de aceptación puede incluir ahora la prueba de cadenas de espera de Windows. La preparación comprueba los registros originales y el hash de la DLL y guarda las observaciones sin rutas de la máquina. La reproducción sin conexión recalcula las cinco ejecuciones y el control con espera insertada. Rechazó cuatro cambios en el registro, la frecuencia de muestreo, el número de ejecuciones y las esperas detectadas en el control.

Los registros del dispositivo WASAPI permiten recalcular por separado el tiempo de DSP y el margen estimado de la cola. Con una salida a 48 kHz se capturaron 300 bloques a cada frecuencia de cliente de 44,1, 48 y 96 kHz. En los 900 bloques no hubo exceso de tiempo de DSP, cola vacía ni exceso del presupuesto estimado de cola. Se envió silencio, por lo que las interrupciones audibles quedan fuera de esta prueba.

WASAPI a 48 kHz en Windows x64 envió audio durante 250 bloques en cada prueba. Los 96 000 fotogramas estéreo y sus dos márgenes coincidieron exactamente en la prueba normal, sin excesos de tiempo de DSP ni avisos de la cola. En el control, la cola se vació en el bloque 80 y ambos canales registraron cero donde se esperaba un pulso, sin excesos de DSP. El tiempo estimado a partir del paquete quedó dentro de la pausa de envío. El informe se puede comprobar con el hash del PCM. El siguiente paso es preparar una prueba de aceptación transportable. No se midió la salida física.

El ZIP de aceptación incluye la prueba normal de WASAPI y el control de bloqueo. Tras extraerlo en otro directorio, la comprobación sin conexión reprodujo ambos resultados sin iniciar el ejecutable de prueba. El empaquetador rechazó las dos capturas en orden inverso antes de escribir el ZIP.

El compresor con cadena lateral mono se comprobó durante 300 llamadas por frecuencia de cliente, a 48 y 96 kHz, con una salida WASAPI a 48 kHz. En ambas pruebas hubo cero excesos de DSP, colas vacías o excesos del presupuesto estimado de la cola. El PCM se comprobó antes del envío silencioso. El siguiente paso es capturar en bucle el PCM estéreo que depende del detector.

Con WASAPI a 48 kHz, el compresor con cadena lateral mono coincidió en los 96 000 fotogramas estéreo, incluidos los pulsos atenuados por el detector y los que conservaron su amplitud. En el control de bloqueo del envío, la cola se vació en el bloque 80 y faltó un pulso en el fotograma relativo 33 120. Ambas capturas se pueden verificar desde el ZIP de aceptación. La medición cubre el retorno de audio del proceso.

La misma prueba de cadena lateral con un cliente de 44,1 kHz en una mezcla de 48 kHz activó la conversión de frecuencia y la amplitud del primer pulso no superó la comparación exacta. El ZIP de aceptación incluye el registro de la discrepancia y la captura Float32. La reproducción desde otro directorio reprodujo la primera diferencia y rechazó un informe con su posición modificada.

La C ABI reprodujo los límites de bloque medidos en dos DAW a 44,1 kHz y su salida se comparó directamente con las llamadas CLAP conservadas. Los 8 191 fotogramas estéreo coincidieron bit por bit en ambas ejecuciones. El intercambio de canales se detectó en el fotograma 0. Desconectar el detector o retrasarlo un fotograma produjo la primera diferencia en el fotograma 1 025. El ZIP de aceptación y una biblioteca C ABI local permiten reproducir la comparación.

El anfitrión de referencia VST3 de Windows reabrió proyectos mono a 48 kHz y estéreo a 44,1 kHz en procesos nuevos. Los cuatro casos cubrieron OSTFP originales y con la ganancia del detector modificada. Las entradas principal y auxiliar activas, la salida principal, los bytes de estado tras el renderizado y 720 fotogramas PCM coincidieron al reabrir. La prueba estéreo detectó canales intercambiados, el detector desconectado y un retraso de un fotograma. La verificación rechazó cambios en el ancho auxiliar y los bytes de estado, y la reutilización del identificador de proceso.

Un DAW VST3 independiente importó dos canales principales distintos a 44,1 kHz, el detector mono y el estado guardado. Desconectó la ruta del detector antes del fader, la restauró con Deshacer y reabrió el proyecto en un proceso nuevo. Las exportaciones estéreo activa, deshecha y reabierta coincidieron exactamente con los 720 fotogramas medidos en el anfitrión de referencia. Desconectar el detector cambió la salida. Los dos bloques de estado conservaron los bytes originales en los cuatro guardados. Se rechazaron evidencias con el proceso, el punto de toma, el módulo o el estado del controlador modificados.

Se comprobó el mismo OSTFP en dos DAW VST3 independientes. Uno usó una entrada auxiliar mono y el otro solicitó una entrada auxiliar estéreo. En el segundo, el módulo de prueba dejó el segundo canal auxiliar sin conectar y rechazó cualquier muestra distinta de cero en ese canal. Los 720 fotogramas estéreo a 44,1 kHz coincidieron byte por byte en ambos anfitriones en las cuatro fases: conexión, desconexión, Deshacer y reapertura en un proceso nuevo. La evidencia conserva la identidad de cada módulo y el registro de negociación de buses. Se rechazó una comparación que presentaba los dos módulos distintos como un mismo binario.

El mismo módulo VST3 capturó la entrada auxiliar de dos DAW. Uno duplicó el detector mono en el segundo canal, con 360 fotogramas no nulos de 720. El otro mantuvo el segundo canal en silencio. La compilación de prueba aceptó el silencio o las muestras idénticas. Las capturas activa, desconectada, deshecha y reabierta en un proceso nuevo coincidieron byte por byte en los 720 fotogramas estéreo de cada fase. Se rechazaron una señal auxiliar independiente y una captura modificada con el hash recalculado.

La prueba en el host de referencia para Windows x64 también se ejecutó con el registro de entradas desactivado. A 44,1 kHz, 258 llamadas por configuración cubrieron 32 765 muestras por canal. A 48 kHz, 1033 llamadas por configuración cubrieron 131 069 muestras por canal. Las configuraciones silenciosa y duplicada coincidieron byte a byte con la PCM del detector mono. Durante el procesamiento, se observaron cero asignaciones y liberaciones de la CRT de depuración y cero aumentos de los contadores de E/S. A cada frecuencia, la calibración detectó una asignación, una liberación y una lectura síncrona. Pasaron siete pruebas de CTest y once pruebas de reproducción en Python. Quedan por verificar las esperas bloqueantes, los plazos en un DAW real y la salida física.

Se midió la reproducción por software a 44,1 kHz en dos DAW de Windows x64 con el mismo binario VST3. Se verificaron 112 llamadas de REAPER desde el fotograma 4096 y 70 de Transit desde el principio. La salida izquierda coincidió byte a byte en los 28 669 fotogramas comunes. Las llamadas más largas duraron 3,3 y 10,0 microsegundos y ninguna excedió el periodo del bloque. La extracción en otra carpeta reprodujo los resultados. Se rechazaron tres controles que alteraban la entrada del detector, la posición de reproducción o la partición de entrada.

El registro captura ambos canales de salida con los mismos límites de bloque. Con dispositivo a 48 kHz, REAPER y Transit coincidieron byte a byte con la referencia durante 32 765 fotogramas desde el principio. Las llamadas más largas duraron 4,4 y 3,7 microsegundos, respectivamente. Con reproducción por software a 44,1 kHz, ambos canales coincidieron durante los 28 669 fotogramas comunes. El ZIP de 49 archivos se verificó en otra carpeta. Se rechazó el PCM derecho alterado o recortado y la ausencia del registro del dispositivo. La captura se hizo a la salida del plug-in. La salida física y los plazos del DAW siguen pendientes.

A 48 kHz se compararon la salida VST3 y la captura WASAPI del proceso en la misma reproducción. Transit coincidió en los valores de los 32 765 fotogramas estéreo y el signo del cero fue la única diferencia binaria en el canal derecho. La salida maestra de REAPER coincidió en valores con la salida VST3. Su captura del proceso en una prueba anterior tenía 928 fotogramas menos de señal. Una repetición con captura maestra coincidió con una ganancia lineal inicial de 512 fotogramas. No hubo marcas de anomalía en el intervalo. El ZIP de 45 archivos, extraído en otro lugar, reprodujo los resultados. La comparación estricta rechazó el resultado de REAPER y se rechazaron las alteraciones en el ID del proceso y en la hora de preparación de la captura.

[Todos los registros](PROGRESS.md) · 3501–3532

<a id="2026-12-18-sdk-1126を正式公開"></a>
## 2026-12-18 Publicar SDK 1.1.26

Los SHA-256 coincidieron para los seis archivos. El npm y la wheel publicados reprodujeron el ZIP de aceptación con WAV idéntico tras reabrir y deshacer.

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 Distribuciones independientes

[Lista de publicación](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

[HPSS + Portable DSP 2026.12.18-rc.1](../../../releases/receipts/Independent-2026.12.18-rc.1.json) · Prelanzamiento de GitHub · 5c1cc1f30 · Windows x64 · C 1/1 · C++ 6/6 · SHA-256 verificado · limpieza de 1.460 archivos y 318.184.008 bytes.

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · Pruebas superadas. Los 30 WAV coinciden. Hubo retrasos en algunas de las 18 condiciones. Sigue medir el tiempo de CPU por separado.

<a id="2026-12-18-受入zipで復元判定からundoまで検証"></a>
## 2026-12-18 Verificar la restauración y deshacer desde el ZIP de aceptación

La compilación aislada reprodujo catorce condiciones de restauración. El mismo ZIP verificó siete entradas incorrectas con Python, JavaScript y Package C, la recuperación del preset, la reapertura y deshacer. El original y la salida existente se conservaron y el WAV recuperado coincidió.

<a id="2026-12-18-ネイティブ状態の復元を事前判定"></a>
## 2026-12-18 Evaluar la restauración del estado nativo antes de cargar

Las API Plugin de Python y JavaScript coincidieron en catorce casos, como motor ausente, formato, ID o versión distintos, bypass, estado guardado ausente y ZIP obsoleto. Las comprobaciones conservaron el OSTFP original y la identidad del estado guardado.

<a id="2026-12-18-配布zipからostfp試験を再現"></a>
## 2026-12-18 Reproducir pruebas OSTFP desde el ZIP de distribución

Con el npm y la wheel candidatos 1.1.26, siete diagnósticos de audio conservado coincidieron con Package C. El WAV recuperado coincidió al reabrir y tras deshacer. La prueba rechazó un hash ZIP incorrecto y un proyecto modificado.

<a id="2026-12-18-sdk-1126-配布候補"></a>
## 2026-12-18 Versión candidata de distribución del SDK 1.1.26

El SDK 1.1.26 unifica los diagnósticos de audio conservado y vinculaciones opacas. La distribución y compatibilidad se comprobarán con el commit candidato en tres sistemas operativos.

<a id="2026-12-18-代替音声一覧の型違いを診断"></a>
## 2026-12-18 Diagnóstico de listas de audio conservado

En Windows x64, la ABI de C, Python y JavaScript coincidieron en la ubicación de listas o entradas incorrectas. Pasaron los 31 casos de audio conservado y la reproducción del mismo WAV tras recuperar el preset.

<a id="2026-12-18-保存済み音声の範囲オブジェクトを検証"></a>
## 2026-12-18 Validación del objeto de cobertura del audio conservado

En Windows x64, la ABI de C, Python y JavaScript indicaron el mismo ID de alternativa y el mismo JSON Pointer de cobertura cuando el objeto faltaba o era texto. Pasaron los 28 controles de audio conservado y la reproducción WAV tras recuperar el preset.

<a id="2026-12-18-保存済み音声の試聴範囲を検証"></a>
## 2026-12-18 Verificación de la cobertura del audio conservado

La ABI de C en Windows x64, Python y JavaScript bloquearon la preescucha e identificaron la misma cobertura de la alternativa cuando faltaba el tick de inicio o la duración era texto. Pasaron los 26 controles de audio conservado y la reproducción tras retirar y restaurar el preset, con el mismo WAV byte a byte.

<a id="2026-12-18-付随文書の素材紐付けを診断"></a>
## 2026-12-18 Diagnóstico de vinculaciones a documentos auxiliares

La ABI de C en Windows x64, Python y JavaScript rechazaron cuatro vinculaciones no válidas a documentos supplement y metadata obligatorios u opcionales. Coincidieron la fila del manifiesto, el ID del recurso y la disponibilidad del original y de la vista de partitura. También se probó el comportamiento existente sin vinculaciones.

<a id="2026-12-18-sdk-1125-正式公開"></a>
## 2026-12-18 Publicación del SDK 1.1.25

Se publicó el SDK 1.1.25. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Las seis descargas públicas coincidieron con su tamaño y SHA-256 registrados. La versión incluye datos de aceptación de OSTFP, diagnósticos esperados e instrucciones de reproducción.

<a id="2026-12-18-sdk-1125-配布候補"></a>
## 2026-12-18 Versión candidata de distribución del SDK 1.1.25

Se preparó la versión candidata del SDK 1.1.25 con diagnósticos OSTFP, vistas previas de Notation y pruebas de saltos CLAP en hosts independientes. La especificación publicada sigue siendo 6.0.0. La distribución y la aceptación nativa usarán el mismo commit candidato en tres plataformas.

<a id="2026-12-18-ostfp紐付けの欠落と重複を診断"></a>
## 2026-12-18 Diagnóstico de vinculaciones OSTFP ausentes y repetidas

La ABI de C en Windows x64, Python y JavaScript distinguieron IDs de recursos no declarados, documentos de destino ausentes y vinculaciones repetidas. Las tres vías coincidieron en la fila del manifiesto, el ID del recurso y el motivo del rechazo, y conservaron el acceso al archivo y a la vista de la partitura. La ABI de C estricta existente rechazó los tres casos sin escribir la salida.

<a id="2026-12-18-ostfp素材種別の診断"></a>
## 2026-12-18 Diagnóstico del tipo de recurso OSTFP

En Windows x64, la ABI de C, Python y JavaScript coincidieron en la ubicación de la vinculación del manifiesto, el ID del recurso y el motivo del rechazo al asignar el tipo Expression a un recurso DSP. La DLL anterior omitió el error. Se conservaron el archivo y la vista de la partitura y se bloquearon las operaciones afectadas. También pasaron la reevaluación de recursos externos y la escucha del audio guardado.

<a id="2026-12-18-歌声合成の内部プレビュー"></a>
## 2026-12-18 Vista previa interna de síntesis vocal

A partir de develop en e5995aea7, se añadió el [Ejemplo de síntesis vocal en Python](../examples/sdk/singing/README.md) . En Windows, check.py y preview.py verificaron tres voces OSTF 6.0.0 de cinco segundos cada una, a 24 kHz y 16 bits. El Re4 inicial se estimó en 292,68 Hz con ambos timbres. Quedan por verificar la escucha y la importación en editores externos. El siguiente paso es la anticipación explícita de consonantes. La especificación y las API públicas se mantienen.

<a id="2026-12-18--保存した音声の再読込"></a>
## 2026-12-18 — Reapertura del audio guardado

C ABI 1, Python y JavaScript devolvieron el mismo código, ID del recurso y ubicación de la vinculación en tres casos con hash, tipo de medio o longitud distintos. La conservación del original y el resumen verificado de la partitura siguieron disponibles. Se bloquearon la lectura completa, la edición, la vista previa y el renderizado.

La matriz de lectores nativos exige que la recuperación trasladada y la apertura en tres lenguajes identifiquen el mismo archivo y los mismos recursos externos verificados. Comprueba que un vínculo no afecte a otro documento con el mismo ID. La evidencia de publicaciones anteriores conserva sus criterios originales. Se regeneraron los cuatro índices de API que la comprobación de Ubuntu marcó como obsoletos.

La prueba trasladada de Package C compara ahora los diagnósticos de vínculos locales pendientes con el ejemplo de scripting tras la recuperación externa. En Windows x64 pasaron cinco casos, dos controles de entrada, dos controles de solapamiento de búfer y las comprobaciones de archivos locales.

Package C ahora diagnostica las vinculaciones locales ausentes en recursos de Core, Portable DSP y Musical Expression. El caso con ID compartido devolvió tres diagnósticos sin vínculos y dos para Core y Expression tras añadir solo el vínculo de DSP. C ABI 1, Python y JavaScript coincidieron. La DLL anterior falló en esta nueva comprobación.

La evaluación de apertura de Package C informa de un recurso de Production sin vínculo tras verificar el preset y el audio externos. Para un OSTFP, C ABI 1 en Windows x64, Python y JavaScript coincidieron en el código de diagnóstico, la ruta y el ID del recurso. Se mantuvieron las identidades del original y de los recursos externos verificados. Pasaron las comprobaciones de reapertura y de deshacer.

En el mismo proceso de Transit se identificó el hilo de audio durante un ensayo y se limitó el muestreo de espera a ese hilo. Las 59 consultas duraron al menos 28,9852 ms, frente a un callback máximo de 0,2952 ms. Ninguna quedó dentro de un callback. El PCM posterior al salto coincidió con la referencia. Windows denegó el acceso al perfil WPR de mayor resolución.

El verificador de saltos acepta una observación independiente de esperas de Windows. En Null Audio, el PCM posterior coincidió con la referencia. Ninguna de las 35 muestras quedó dentro de un callback seleccionado en su propio hilo. El informe muestra la cobertura y los motivos de las muestras sin atribuir. Falta verificar las esperas del planificador.

Se repitió el salto durante la reproducción en ambos hosts con contadores calibrados. Los dos callbacks del límite registraron cero asignaciones, liberaciones e incrementos de E/S observados. En un callback posterior, Transit registró un incremento de otra E/S del proceso del host. La salida de ambos procesadores coincidió con la referencia. QPC midió el tiempo entre callbacks. Falta comprobar las causas de espera y la salida del dispositivo.

Un segundo host Windows x64 volvió a cero durante la reproducción y reprodujo los 48 000 fotogramas byte por byte con el mismo preset recuperado. La sesión de Null Audio situó los medios en el fotograma 4096. Se registraron por separado el estado del host y el reloj de proyecto del plugin. No se observó un reinicio explícito.

Un host WASAPI de Windows x64 volvió al fotograma cero durante la reproducción. Los 28 800 fotogramas anteriores y los 48 000 posteriores coincidieron byte por byte con el PCM de referencia. La traza no registró un reinicio explícito del procesador. La captura no midió asignaciones, bloqueo ni salida del dispositivo. El verificador y la guía distinguen el salto en reproducción de la parada y el reinicio.

El host de referencia CLAP de Windows x64 verificó un reinicio explícito tras cargar el preset recuperado. Sin reinicio, el historial del detector cambió el primer bloque. Tras reiniciar, los 48 000 fotogramas PCM y el preset guardado coincidieron byte por byte con bloques de 256 y 509 fotogramas. Queda por verificar el salto durante la reproducción en un DAW y esta prueba en Linux y macOS.

Se publicó SDK 1.1.24. Las verificaciones de distribución pasaron en Windows, Ubuntu y macOS. Las seis descargas de GitHub Releases coincidieron con sus huellas y tamaños verificados.

Un segundo host con WASAPI coincidió con los 48 000 cuadros de referencia al reiniciar. El verificador admite material situado en el cuadro cero del proyecto.

Un host independiente utilizó el preset recuperado, detuvo la reproducción y reinició desde el cuadro cero. Los 48 000 cuadros estéreo coincidieron con la referencia tras reiniciar. La traza no registró una llamada de reinicio de CLAP. Se rechazaron un inicio incorrecto, la falta de reinicio, el PCM alterado y un plazo incumplido.

El comando de referencia verifica el archivo mediante su huella revisada de forma independiente. Las cuatro capturas coincidieron con la referencia. Rechazó un WAV modificado, un miembro duplicado, un cuadro inicial incorrecto y un preset ausente de la declaración OSTFP.

En Windows x64, REAPER 7.86 con WASAPI y Transit 0.7.6 con Null Audio usaron el mismo OSTFP reconstruido y el mismo preset CLAP verificado. Los 48 000 cuadros estéreo Float32 a 48 kHz coincidieron byte por byte en la primera reproducción y al reabrir en un proceso nuevo. Cada prueba de REAPER abarcó 334 callbacks de 144 cuadros. Cada prueba de Transit abarcó 94 de 512 cuadros. Ningún callback excedió su plazo. En el proceso de Transit se observó un evento de otra E/S al inicio y doce al reabrir. Quedaron fuera de la medición el bloqueo y la salida física de Transit.

Se preparó la versión candidata del SDK 1.1.24. En el commit de base pasaron la compilación local de TypeScript y 26 pruebas de Notation por SDK. Quedan pendientes la verificación de distribución en tres plataformas y la publicación del commit candidato.

El OSTFP reconstruido pasó una nueva verificación SHA-256 y se restauró el preset CLAP requerido. Las ejecuciones sin conexión con bloques de 256 y 509 cuadros coincidieron con los 48 000 cuadros de referencia a 48 kHz. REAPER 7.86 coincidió en 334 callbacks al abrir por primera vez y al reabrir en un proceso nuevo. Los callbacks usaron 144 cuadros sin exceder el plazo. Hubo E/S del host en la primera ejecución. No se midió el bloqueo.

La sesión guardada de Transit y su audio se trasladaron y reabrieron con el WAV original apartado temporalmente. Los 36 000 cuadros Float32 a 48 kHz coincidieron con la salida anterior. El ejemplo rechaza un WAV ausente o una muestra alterada. Pasaron 32 pruebas de regresión. Se trasladaron cinco archivos antiguos de verificación o de Rust a E con revisión de hashes. El espacio libre en C aumentó 89 710 592 bytes.

Transit 0.7.6 abrió el mismo DAWproject directamente. Mover y deshacer restauró el intervalo de 12 000 a 24 000 cuadros, y la sesión guardada conservó la posición al reabrir en otro proceso. Coincidieron los 36 000 cuadros de ambas salidas Float32. Con la ley de panorama, el error máximo frente a la referencia fue de 2,5e-8 en ambos canales.

El audio externo del OSTFP reconstruido se exportó como DAWproject, se guardó en REAPER 7.86 y se reabrió en otro proceso. Ambas exportaciones coincidieron en los 36 000 cuadros mono PCM16 a 48 kHz, incluido el audio entre los cuadros 12 000 y 24 000 y el silencio a ambos lados. Pasaron las 31 pruebas de referencia.

El guardado de referencia combina Package C con la validación por scripts. Python y Package C coincidieron en el nuevo hash ZIP y los dos recursos de un OSTFP que requiere audio y un preset externos. Un reintento sin audio mantuvo el guardado previo. Se copiaron seis bibliotecas antiguas de Rust a la unidad E y se verificaron sus hashes. El espacio libre en C aumentó 49 319 936 bytes.

El ejemplo verifica un preset externo y reconstruye el OSTFP. Con SDK 1.1.23, Python guardó diez miembros con los bytes originales y JavaScript devolvió el mismo diagnóstico con la nueva huella. Se comprobó el rechazo de la huella anterior, los recursos ausentes o incorrectos y el destino ocupado. Se retiraron cuatro archivos intermedios de Rust de 69 233 450 bytes en total y el espacio libre en C aumentó 51 748 864 bytes.

El desarrollo se reanudó desde SDK 1.1.23. El receptor web comprueba el informe PCM, el OSTFP original, la frecuencia de muestreo y la colocación del clip antes de abrir el navegador. Las 30 pruebas y las comparaciones de Edge a 44,1 kHz y 48 kHz pasaron con el wheel público de Python instalado de forma aislada.

<a id="2026-12-17--外部プリセットの復旧再検査"></a>
## 2026-12-17 — Recuperación y repetición con presets externos

> Se publicó SDK 1.1.23. Pasaron las pruebas de distribución y compatibilidad nativa en Windows, Ubuntu y macOS. Coincidieron los tamaños y los SHA-256 de las diez descargas públicas. Tras verificar la publicación, se pausa el desarrollo automático por indicación del usuario. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.23) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50043687368) · [Registro de publicación](../../../releases/receipts/SDK-1.1.23.json)

Se eliminaron 656 archivos obsoletos de la caché de compilación incremental de Rust en native-media-check y overview-proof para liberar espacio en la unidad C. Los archivos sumaban 98 404 036 bytes. Se conservaron los binarios y los registros de verificación.

Dos procesos de Edge reabrieron el DAWproject guardado desde rutas distintas y produjeron WAV idénticos. Las 88 200 muestras mono PCM16 coincidieron con la ventana revisada a 44,1 kHz. Pasaron las 29 pruebas de referencia.

El comparador PCM del host receptor admite el SHA-256 del informe de ventana. Rechaza un informe sustituido antes de abrir el audio, incluso si se sustituyen tanto el PCM incrustado como su huella. El mismo informe coincidió con las salidas guardadas del DAW independiente a 48 kHz y del receptor web a 44,1 kHz.

El candidato SDK 1.1.23 incluye recuperación de recursos externos, edición de notación y verificación de cadena lateral CLAP. La especificación sigue en 6.0.0. Las pruebas de compatibilidad abarcan las nueve operaciones estables del SDK 1.0 y la ABI existente.

Tras detectar enlaces anticuados en la CI de distribución, se regeneraron las referencias de la API de archivos de JavaScript y TypeScript. Se actualizaron en los cuatro idiomas los enlaces a líneas del ejemplo de entrega de OSTFP. Se copiaron nueve archivos de símbolos de depuración generados a la unidad E y se verificaron sus SHA-256 antes de eliminar los duplicados de C, liberando 76.001.280 bytes.

La prueba de recuperación local de dos recursos pasó en la CI de Ubuntu. La prueba posterior de entrega de preescucha esperaba el diagnóstico anterior, por lo que se actualizó para cotejar el nuevo campo con la evaluación inicial sin archivos locales. La verificación de distribución ahora exige que los tres entornos coincidan en las identidades y en las decisiones por operación.

La prueba de aceptación distribuible de Package C verifica un archivo de audio y un preset obligatorios después de moverlos. Se reprodujo en Windows fuera del árbol de código. Se conservaron las identidades del archivo y la partitura, y las operaciones dependientes pasaron de bloqueadas a pendientes de comprobaciones propias. La CI de distribución incorpora la misma prueba.

El host de referencia de Package C devuelve la identidad del archivo, el resumen de la partitura y las decisiones por operación cuando no se puede leer un recurso local. C, Python y JavaScript en Windows coincidieron si faltaba el primer o el segundo archivo, o si un archivo excedía el límite. Si el hash del archivo cambió, se rechazó la recuperación antes de abrir los recursos.

Cuando faltaba un archivo proporcionado o superaba el límite, los hosts de referencia de Python y JavaScript devolvían el ID y la posición de entrada del recurso junto a la identidad del archivo y las decisiones por operación. Con el SDK 1.1.22 publicado, conservaron el resumen de la partitura y pudieron volver a leer el mismo OSTFP tras recibir el archivo correcto.

El verificador de cadena lateral acepta eventos brutos del núcleo de Windows de la misma grabación. Comprueba el proceso, la frecuencia QPC y el intervalo registrado y selecciona automáticamente los hilos de las llamadas y de los controles positivos. WPR rechazó el inicio de la captura por falta de acceso (0x80070005). Se comprobó la conversión con datos de prueba. Queda por verificar la captura nativa durante la reproducción sostenida en el host independiente.

El ejemplo de reproducción de cadena lateral correlaciona las esperas y lecturas de archivo del núcleo de Windows con los intervalos de las llamadas cotejadas con el PCM. Excluye los eventos fuera de las llamadas seleccionadas y rechaza pérdidas, cobertura incompleta y registros que solo contienen marcadores. Queda por verificar la captura del núcleo durante la reproducción sostenida en el host independiente.

Se cotejaron observaciones independientes de espera de Windows con ocho segundos de reproducción de cadena lateral. El control de espera funcionó, pero ninguna de las 185 muestras pudo atribuirse al hilo dentro de una llamada. El resultado deja sin determinar las esperas de las llamadas. El intervalo completo de reproducción pudo verificarse cuando el PCM llegó a su límite después de detenerse. Se rechazaron una captura de reproducción parcial y muestras de otro proceso.

Un DAW independiente a 48 kHz reprodujo los ocho cambios de umbral y 384 000 fotogramas estéreo durante ocho segundos después de reabrir en un proceso separado. Las 750 llamadas de cada ejecución estuvieron dentro de los períodos de sus bloques. El hilo de audio registró cero asignaciones y liberaciones de la CRT de depuración, mientras el proceso registró 19 y 45 operaciones de E/S de otro tipo. No se midieron la E/S ni las esperas por hilo.

La comparación conservada a 96 kHz reúne cinco registros de llamadas y cuatro mezclas Float32 en un ZIP. La repetición desde otro directorio verificó las posiciones de los eventos y el PCM sin cargar los anfitriones ni el complemento. Rechazó un resumen incorrecto, un archivo adicional y las modificaciones del PCM o del registro de mediciones.

Un segundo DAW recibió el material de 96 kHz y el umbral en dBFS, y los conservó al reabrir la sesión guardada en otro proceso. Sus llamadas sin conexión de 1024 fotogramas y las de 144 fotogramas del primer anfitrión entregaron el cambio en el fotograma 21120 y coincidieron en los 14 400 fotogramas comparados. La reproducción en tiempo real con dispositivo silencioso del segundo DAW reprodujo el mismo PCM en llamadas de 512 fotogramas.

La misma prueba de umbral y liberación se ejecutó en renderizados sin conexión de un DAW independiente a 44,1 y 96 kHz. A cada frecuencia coincidieron el evento de los 220 ms y el PCM de la llamada tras volver a abrir la sesión guardada en otro proceso. El intervalo WAV Float32 de cada renderizado coincidió con la llamada. La reproducción por dispositivo permaneció a 48 kHz y su traza se rechazó como prueba para otra frecuencia.

Un DAW independiente a 48 kHz entregó el escalón en el fotograma 10560, desplazamiento 48 dentro de una llamada de 144 fotogramas. Al abrir el proyecto guardado en otro proceso se reprodujeron la posición del evento y los 7200 fotogramas PCM. El detector quedó en silencio en el fotograma 11040 y el error máximo respecto a la envolvente analítica fue de unos 1,49e-8. La prueba rechazó por separado un retraso de un fotograma y el PCM alterado.

El anfitrión CLAP de referencia en Windows x64 comprobó el cambio de umbral a los 20 ms y el cese de la entrada de detección a los 30 ms a 44,1, 48 y 96 kHz. Una llamada y varias de tamaños desiguales produjeron los mismos bytes a cada frecuencia, con un error máximo de aproximadamente 1,42e-8 frente a la envolvente analítica. Una prueba Debug separada detectó sus controles positivos y no observó asignaciones, liberaciones ni E/S síncrona en 512 llamadas por frecuencia.

La ABI de C del SDK 1.1.22 publicado para Windows x64 verificó la compresión con cadena lateral a 44,1, 48 y 96 kHz. El ataque de 10 ms y la liberación de 20 ms se expresaron en fotogramas a cada frecuencia. En bloques divididos, el cambio de curva a los 20 ms quedó al comienzo de un bloque. El PCM coincidió byte a byte entre particiones y todos los fotogramas cumplieron la tolerancia de la envolvente analítica.

Web Audio convirtió la misma fuente a 44,1 kHz en Windows x64, redondeó el final hacia abajo a [11025,38587) y no produjo cola. Se comprobaron sus límites y los 88 200 fotogramas PCM por separado del final redondeado hacia arriba y la cola de 41 fotogramas del DAW.

Se verificó una exportación a 44,1 kHz. El intervalo de 48 kHz [12000,42000) se asignó a [11025,38588) redondeando el final hacia arriba. Sin cola declarada se rechazó el fotograma 38588. Con una cola de 41 fotogramas exportada por separado, coincidió todo el PCM de 88 200 fotogramas.

Se cargó el WAV conservado en un host receptor independiente y se comparó su renderizado de 96 000 fotogramas a 48 kHz, byte a byte, con el intervalo del punto de control de JavaScript. Cambiar una muestra en silencio devolvió el fotograma absoluto discrepante.

Se cambió el lector de Python a SQLite de solo lectura. Se compararon los diagnósticos de Python y JavaScript para una ruta ausente, una base SQLite ajena, datos no SQLite, una fila ausente y UTF-8 inválido. No se crearon archivos y los bytes originales permanecieron intactos.

El lector de referencia JavaScript devuelve PCM16 para un intervalo absoluto de la reproducción guardada. Coincidió byte a byte con Python en los límites del clip, el silencio y los intervalos vacíos antes y después de deshacer.

Se publicó SDK 1.1.22. Los diez archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.22) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50003029927) · [Registro de publicación](../../../releases/receipts/SDK-1.1.22.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-external-asset-acceptance.json) · [Material de recuperación de presets sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-offline-preset-acceptance.zip) · [Material de restauración nativa entre hosts](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-cross-host-native-recall.zip)

Python y JavaScript coincidieron en la frecuencia de muestreo, los fotogramas y el SHA-256 del PCM16 guardado. Ambos rechazaron un intervalo alargado un fotograma con el hash de ruta recalculado y conservaron SQLite y WAV.

Se preparó la versión candidata SDK 1.1.22 con OSTF 6.0.0. Se verificarán los artefactos después de las comprobaciones del commit candidato en las tres plataformas.

El lector de JavaScript detectó mediante el SHA-256 del punto de control original un OSTFP reempaquetado con la misma revisión, recursos y WAV. Rechazó el cambio antes de abrir recursos externos y conservó ambos guardados y el WAV.

Se compararon cinco casos de recuperación de dos recursos OSTFP en la ABI de C, Python y JavaScript. La recuperación parcial preservó los bytes originales y mantuvo bloqueadas la preescucha y la renderización sin conexión. Tras la recuperación completa, ambas operaciones quedaron pendientes de sus propias verificaciones.

Las comprobaciones de distribución en Windows y Linux detectaron una línea de declaración obsoleta en el índice de API de TypeScript. Se regeneró el índice y se actualizó el enlace en los cuatro idiomas.

Se compararon los diagnósticos de apertura de la ABI de C 1 con el punto de control de reproducción de Python reabierto antes y después de deshacer, usando el mismo OSTFP y preset. Coincidieron los fallos de recursos obligatorios y la decisión de preescucha tras la recuperación. Se conservó el WAV.

Se verificó en JavaScript un punto de control de reproducción de Python mediante SQLite en modo de solo lectura. Se compararon el preset correcto, el ausente y el discrepante, la revisión obsoleta y la reapertura tras deshacer. Se conservaron los bytes de SQLite y del WAV guardado.

Se eliminaron cuatro archivos regenerables de símbolos de depuración de pruebas CLAP y se recuperaron 36 986 880 bytes en la unidad C. Las pruebas se ejecutaron en la unidad E.

El punto de control SQLite de reproducción guarda las identidades de los recursos externos verificados al abrir. Se comprobaron los mismos recursos después de reabrir y deshacer. Los recursos ausentes o diferentes dejaron intactos la selección, el PCM y la revisión del proyecto.

JavaScript comprueba nuevamente el OSTFP capturado y los recursos en el SDK antes de escribir audio conservado o estado nativo revisado en Python. Un preajuste obligatorio ausente o incorrecto se señala en el Manifest. La evaluación aprobada y los bytes del WAV guardado se conservaron íntegros.

C, Python y JavaScript informan ahora del ID, la ubicación en el Manifest, el resumen y el tamaño en bytes de los recursos verificados. En Windows se cotejaron con el mismo OSTFP el preajuste ausente, incorrecto y recuperado, el origen obsoleto y los daños. Tras recuperar los recursos siguen aplicándose las comprobaciones por operación.

Se añadió a la CI de distribución una prueba de aceptación independiente del DAW. Distingue un preajuste obligatorio ausente de uno incorrecto, comprueba la recuperación con los bytes correctos, rechaza un clip desplazado y verifica el vínculo nuevo y el PCM tras Deshacer.

Se importó en REAPER 7.86 el mismo WAV extraído de DAWproject. Los estados tras el desplazamiento y tras Deshacer se guardaron y reabrieron en procesos separados. Se rechazó el guardado desplazado. Tras Deshacer coincidieron con la exportación inicial los 96 000 fotogramas PCM mono a 48 kHz. El receptor también coteja el SHA-256 del WAV importado.

El receptor rechazó un guardado de Transit tras mover el clip del fotograma 12 000 al 24 000. Cambiar solo la posición declarada tampoco pasó la comprobación de la mezcla en el fotograma 12 005. Tras Deshacer y volver a guardar, coincidieron los 96 000 fotogramas estéreo a 48 kHz y el vínculo se verificó en otro proceso.

En Transit 0.7.6 se agregó una pista MIDI vacía, se guardó como otro proyecto y se reabrió en un proceso independiente. Se conservó la pista nueva y coincidieron los 96 000 fotogramas PCM estéreo a 48 kHz y la posición del clip. El vínculo nuevo requirió el guardado anterior y su vínculo. Se rechazó un guardado previo que no coincidía.

El receptor escribe el vínculo de sustitución tras comprobar ambos guardados nativos y el vínculo anterior. Se verificó la transferencia con dos capturas de DAW archivadas y se rechazaron vínculos de otro guardado o de un archivo de origen distinto.

El receptor de DAWproject guarda en un archivo separado el vínculo entre el OSTFP original y el proyecto nativo para verificarlo en otro proceso. Se rechazó guardar sin revisar el origen, reemplazar un registro existente y reutilizarlo con otro guardado de DAW.

El registro de entrega de DAWproject identifica los elementos del OSTFP original: partitura, documento de producción, DSP, entrada, ajustes y WAV conservado. Se volvieron a comprobar dos capturas guardadas de DAW en Windows, conservando los bytes del proyecto y el PCM y rechazando un DSP que no coincidía.

Los ejemplos de vista previa y entrega OSTFP comparten diagnósticos de guardado. En Windows se puede indicar Python para publicar en exFAT sin reemplazar archivos. Se comprobó el enlace en NTFS y la publicación, los rechazos y la concurrencia en exFAT.

El host de referencia guarda el OSTFP original y las identidades aprobadas de medios, DSP y ajustes con la selección de audio conservado. Al reabrir, rechaza otro archivo con el mismo PCM. Se verificó la reproducción de los puntos de control anteriores.

El host de referencia de OSTF Tools rechaza Apply, Undo y la recarga antes de escribir si no puede obtener los bytes de estado. Comprueba todos los dispositivos capturados al terminar Undo o la reversión para detectar una restauración incompleta.

Se comprueban directamente el JSON de callbacks y el PCM del DAW frente al OSTFP revisado. El PCM de inserción coincidió en tres reproducciones a 48 kHz de dos hosts. Se rechazaron un PCM modificado y una grabación de otra ejecución. Se probaron los límites QPC automáticos con eventos preparados.

El grabador compartido superó el control de Windows en GitHub Actions. En un DAW real se capturaron 211 callbacks y ambos controles QPC a 48 kHz y 256 tramas. El PCM de inserción coincidió con la verificación anterior. Los eventos del núcleo de esa ejecución siguen sin estar disponibles. [Evidencia de callbacks del núcleo de Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49971580154)

Se vinculó la atribución del núcleo de Windows al informe de reproducción de ganancia y al OSTFP original mediante hashes. Cuatro capturas conservadas a 48 kHz de dos DAW compartieron el mismo PCM de inserción. Con eventos construidos se distinguieron esperas y lecturas de fondo y se rechazaron informes antiguos, cobertura incompleta e hilos ajenos.

La prueba controlada de Windows pasó con 5.913 hechos nativos del núcleo y sin pérdidas registradas. Distinguió las esperas y lecturas del callback y de otro hilo. El JSON conservado se puede reproducir con el verificador común. Falta probar la atribución en un DAW real.

Se añadió una prueba de aceptación en Windows para comparar las esperas y lecturas capturadas por el núcleo con sus controles y la ventana del callback. La verificación está pendiente.

Se añadió un decodificador ETL nativo y una selección acotada de hilos antes de atribuir callbacks. MSVC decodificó 1.342 eventos del ciclo de vida de hilos en un ETL QPC público, la traza parcial se rechazó y pasaron 37 pruebas Python. Windows denegó la captura en vivo del sistema en esta cuenta.

Se publicó SDK 1.1.21. Los diez archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [Registro de publicación](../../../releases/receipts/SDK-1.1.21.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [Material de recuperación de presets sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [Material de restauración nativa entre hosts](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

Se preparó SDK 1.1.21 con reapertura y comparación PCM sin conexión en dos hosts, diagnóstico de esperas en Windows y efectos Portable DSP independientes. La CI comprueba el candidato exacto en tres plataformas frente a SDK 1.1.20.

Otro DAW independiente guardó y reabrió el mismo OSTFP editado con su preset obligatorio restaurado a 48 kHz. Coincidieron los 30.000 valores de ganancia y el estado posterior a la automatización. Cada host produjo el mismo PCM antes y después de reabrir. Las salidas PCM24 y Float32 difirieron como máximo en un código PCM24 en los 42.128 fotogramas. La verificación rechazó reutilizar el mismo host y alterar el preset, la ganancia o la forma de onda.

Un DAW independiente renderizó a 48 kHz la ruta nativa recuperada del OSTFP editado. Su estado inicial coincidió con los bytes aprobados. Los 30.000 valores de ganancia, el estado posterior y el PCM24 estéreo coincidieron al reabrir en otro proceso. Los dos renders quedaron a una unidad PCM24 de la referencia. Se rechazaron el WAV obsoleto, un preset erróneo y las alteraciones de estado y PCM. También pasó la reproducción de la evidencia anterior.

El ejemplo de recepción OSTFP separa la preparación del estado nativo de la comparación del WAV de sustitución. Tras recuperar el preset obligatorio, prepara el estado con el plan de ganancia actualizado y rechaza el WAV obsoleto. Pasaron las 47 pruebas de regresión, con la publicación JavaScript en NTFS y la restauración nativa en un host CLAP recompilado. Falta verificar la carga del estado y la reproducción en un DAW independiente.

Se añadió un conversor de eventos decodificados del kernel de Windows a intervalos de callback. Las lecturas pertenecen al hilo iniciador y las esperas terminan cuando el hilo queda listo. La comprobación rechaza pérdidas, eventos sin pareja, IDs reutilizados y cobertura incompleta. Pasaron las 35 pruebas de regresión. La captura y decodificación de ETL del kernel en un DAW real siguen sin verificar.

El proceso de prueba de Windows registró eventos ETW de espera y lectura y los cotejó mediante marcas QPC sin convertir. La reproducción encontró una espera y una lectura en la callback, más una lectura simultánea en otro hilo. No se perdieron eventos ni búferes. Pasaron la compilación de MSVC con advertencias como errores y las 32 pruebas de regresión. Sigue pendiente comprobar eventos de kernel en un DAW en funcionamiento.

El observador independiente de Windows ya permite seleccionar un hilo. La compilación con MSVC sin advertencias detectó una espera controlada, conservó el muestreo del proceso y rechazó hilos ajenos o terminados. Pasaron las 30 pruebas de regresión. En las capturas del host, las consultas al hilo de callback tardaron 41,2 ms en la primera reproducción y 38,4 ms al reabrir. Las callbacks más largas duraron 133,1 µs y 155,2 µs. La próxima prueba evaluará la medición por eventos para callbacks cortas.

El informe independiente de esperas de Windows ahora explica por qué una consulta no pudo asociarse con una callback. De 44 consultas para 89 callbacks del material conservado, 43 correspondieron a otros hilos y una quedó fuera de la reproducción. Pasaron las 29 pruebas de regresión de reloj y observación de esperas. La siguiente ejecución centrará el muestreo independiente en el hilo de las callbacks del host.

Se publicó SDK 1.1.20. Los nueve archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [Registro de publicación](../../../releases/receipts/SDK-1.1.20.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [Material de recuperación de presets sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

La primera ejecución candidata de SDK 1.1.20 rechazó las capturas de sidechain de 1.1.19 por la diferencia de versión. La comprobación conserva la versión registrada y verifica archivo, preset, medios y PCM para recibos compatibles. Las pruebas publicadas de CLAP y VST3 pasaron con el wheel 1.1.20 aislado.

Se preparó SDK 1.1.20. Ambos paquetes locales indicaron la versión candidata al cargarlos en aislamiento. Siete regresiones del receptor pasaron con el wheel instalado. La recuperación nativa de AU también pasó en macOS. La publicación requiere los resultados de distribución y compatibilidad del commit candidato en los tres sistemas operativos.

Se añadieron pruebas de presets AU externos obligatorios. En Windows se reconstruyeron cinco entradas de referencia a partir de una captura de macOS. Los rechazos identificaron el recurso y su ubicación en el Manifest. Con autorización, el PCM calculado coincidió a 44,1 y 48 kHz. Se rechazó la verificación sin autorización. La lectura del estado AU y el PCM nativo quedan para el CI de macOS. La recuperación CLAP y las comprobaciones de API corregidas pasaron en tres sistemas.

En el [CI de distribución 49929734176](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49929734176), los hosts de referencia de Linux, macOS y Windows restauraron el preset y renderizaron el mismo OSTFP generado en Linux. La ejecución conserva el original y los tres informes. La [ejecución 49931019004](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49931019004) incluye la corrección de la referencia de API de Python. Se retiraron de la unidad E 76.506.647 bytes de archivos y copias temporales del índice.

La prueba de recuperación de Linux pasó en el flujo de distribución de tres plataformas. La comprobación de distribución se detuvo porque un enlace de ejemplo de la API de Python apuntaba a una línea antigua. Al regenerar la referencia cambió solo ese enlace y se superó la comprobación del generador.

Se añadió la repetición entre plataformas de un OSTFP con un preset CLAP obligatorio. Windows x64 con SDK 1.1.19 rechazó el preset ausente o incorrecto y la identidad de archivo antigua. El preset autorizado produjo 48.000 fotogramas idénticos a la referencia en bloques de 256 y 509 sin cambiar el archivo. El CI transfiere el OSTFP generado en Linux a macOS y Windows.

El verificador CLAP distingue eventos en el hilo de audio, coincidencias temporales en otros hilos del mismo host y otros procesos. Pasaron 16 pruebas de regresión. Windows denegó el acceso (5) al activar el proveedor de archivos filtrado por proceso. Se detuvo la sesión privada y se retiró de la unidad E su ETL temporal de 65.536 bytes. Aún hace falta un equipo Windows con acceso al proveedor para capturar eventos calibrados.

Un muestreador independiente de cadenas de espera de Windows se ejecutó durante la reproducción CLAP por WASAPI. El PCM y el control de exclusión mutua pasaron antes y después de reabrir. Ninguna de las 48 o 50 consultas coincidió por hilo e intervalo completo con las 101 llamadas seleccionadas. Se pueden relacionar muestras de espera o eventos con el intervalo PCM. La captura calibrada de planificación y E/S queda pendiente.

En un segundo host Windows x64, las llamadas de audio y la salida del proceso WASAPI coincidieron en los 48.000 fotogramas antes y después de reabrir. El error máximo de la salida digital fue 1,93 × 10⁻⁹ al volumen observado. El verificador registra ambos extremos QPC y rechazó cuatro entradas alteradas, incluido un canal modificado. El paso siguiente es contrastar E/S con los intervalos de audio mediante observación independiente.

Tras restaurar un preset CLAP obligatorio con SDK 1.1.19, el host WASAPI de Windows x64 coincidió con 48.000 fotogramas a 48 kHz. La mayor de 334 llamadas duró 305,1 µs, dentro de los 3 ms del bloque. El CRT de depuración calibrado no registró asignaciones ni liberaciones. El proceso registró una escritura y otra operación de E/S, de origen y bloqueo desconocidos. Las cuatro ediciones incluyen los comandos; queda probar otro host.

<a id="外部プリセットの復旧をvst3の参照ホストと独立dawで確認"></a>
## Verificar la recuperación del preset externo en un host VST3 de referencia y un DAW independiente

El host VST3 de referencia en Windows x64 restauró el estado en dos procesos con programa estéreo y detector mono. Coincidieron el bus auxiliar y los 2.400 fotogramas PCM. El DAW independiente usó programa y detector mono. Coincidieron la ruta activa, la desconexión, deshacer y la reapertura en otro proceso, con audio a la izquierda y silencio a la derecha. Ambos casos tienen material de aceptación separado y requieren volver a autorizar el preset local. Pasaron 18 pruebas de sidechain en Windows.

<a id="独立dawで外部プリセットを復旧しサイドチェーンを再読込"></a>
## Restaurar un preset externo y reabrir una ruta de sidechain en un DAW independiente

Un DAW independiente en Windows x64 restauró un preset distinto del predeterminado y probó la conexión, la desconexión, deshacer y la reapertura en un proceso nuevo. Los 2.400 fotogramas PCM estéreo a 48 kHz coincidieron con sus referencias en cada etapa. Los hashes WAV variaron. Las rutas del ZIP son portables. En otro directorio, la repetición rechazó el preset sin autorización y comparó las capturas tras autorizarlo.

<a id="外部ホストのサイドチェーン受け渡し記録からプリセットを再照合"></a>
## Volver a verificar el preset en el recibo de sidechain del host externo

El recibo de preparación para el host externo registra las identidades del preset y del dispositivo. La repetición vuelve a exigir autorización local explícita. Pasaron 23 pruebas en Windows. El PCM de referencia preparado por la CLI coincidió con los cuatro fotogramas medidos anteriormente en el host CLAP real. Se rechazaron la falta de autorización, otro ID, cambios de bytes y alteraciones del recibo o estado guardado. Sigue pendiente una nueva captura en un DAW independiente.

<a id="外部プリセットを照合して保存済みサイドチェーンを試聴"></a>
## Audicionar una ruta de sidechain después de comprobar un preset externo

El host de referencia comprueba primero la identidad del OSTFP y compara el preset local con el estado vinculado del dispositivo. Siete pruebas de regresión pasaron en Windows. El host CLAP real rechazó la audición sin preset. Tras restaurarlo, el estado y cuatro fotogramas de PCM estéreo coincidieron con bloques de 1 y 3. Una identificación obsoleta detuvo la lectura antes de abrir el preset, y ambos archivos conservaron sus bytes. Se actualizó la guía en cuatro idiomas.

<a id="clap参照ホストでリージョン選択の失敗位置を報告"></a>
## El host CLAP de referencia localiza una selección de región fallida

Si el ID no corresponde a una región de audio guardada, el receptor identifica el miembro Production y el ID solicitado. Si falta el documento Production, señala la lista de documentos del manifiesto. Conserva el OSTFP cotejado y se detiene antes de cargar un dispositivo. SDK 1.1.19 instalado en Windows superó tres pruebas: diagnóstico de región ausente, recuperación de un preset externo y orden y procesamiento CLAP reales. Un archivo de prueba con el miembro Production trasladado confirmó su ruta. Se actualizó la guía en cuatro idiomas. El cambio se mantiene separado del candidato fijado.

<a id="sdk-1119の公開候補を準備"></a>
## Preparar la versión candidata del SDK 1.1.19

Se publicó SDK 1.1.19. Los ocho archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [Registro de publicación](../../../releases/receipts/SDK-1.1.19.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

El SDK 1.1.19 candidato reúne la entrega de estado y audio conservado, el orden guardado de CLAP, la recuperación de presets y la optimización del compresor con señales muy bajas. La publicación exige compatibilidad con el SDK 1.0.0 y el SDK 1.1.18 publicado, y resultados de distribución del commit candidato en las tres plataformas.

<a id="サイドチェイン圧縮器の極小信号域の計算を削減"></a>
## Reducir los cálculos repetidos de ganancia con entradas auxiliares muy bajas

Se reutilizó la ganancia dentro del bloque por debajo del mínimo del detector y se recalculó tras los eventos de curva. En Windows x64 se ejecutaron 16 pruebas de CTest y las pruebas Python y WAV de la ABI C. Un ejemplo estéreo de 8.191 fotogramas a 44,1 kHz produjo PCM idéntico en la versión CLAP anterior y nueva, Python, JavaScript y la ABI C. La mediana con entradas subnormales bajó de 13,9 a 6,2 µs a 48 kHz con 256 fotogramas, y de 3,6–3,7 a 1,6 µs a 44,1 kHz con 64. Ambas configuraciones conservaron bloques que superaron su período. El validador CLAP independiente local aprobó 32 casos, incluido el que había advertido.

<a id="外部プリセットを補って複数デバイスの処理可否を再判定"></a>
## Reevaluar una cadena de varios dispositivos tras suministrar un preset externo

Con el mismo OSTFP, el receptor rechazó un preset requerido ausente, un hash incorrecto y una asignación a otra instancia. Al suministrar el archivo correcto coincidió el estado guardado del dispositivo. El anfitrión CLAP de referencia en Windows x64 coincidió en 30.000 fotogramas estéreo a 48 kHz con una captura anterior de un DAW independiente en el orden guardado. Se añadió la declaración del preset al archivo y se reutilizó la captura anterior.

<a id="同種のclapを複数並べたときの保存順と状態を照合"></a>
## Comprobar el estado y el orden de efectos CLAP repetidos

En Windows x64, dos slots activos de ganancia CLAP restauraron estados distintos y procesaron la entrada en el orden guardado, omitiendo un slot en bypass. Un DAW independiente en el mismo orden coincidió con el PCM estéreo de referencia durante 30.000 fotogramas a 48 kHz. La exportación invertida mostró la primera diferencia en el canal izquierdo en el fotograma 12.002. La prueba también confirmó que el rechazo del segundo estado identifica el dispositivo y su posición y no informa de un PCM completo.

<a id="独立dawで保存再オープンしたゲイン処理を照合"></a>
## Verificar la ganancia nativa tras guardar y volver a abrir en un DAW independiente

Un DAW independiente en Windows x64 usó el estado del mismo OSTFP y el recorte WAV desde el fotograma de entrada 11. Su primera exportación a 48 kHz y la posterior al guardado y reapertura en otro proceso coincidieron con el PCM estéreo de referencia desde el fotograma 12.000 hasta el 41.999, con silencio fuera de la región en 42.128 fotogramas. La prueba negativa añadió una muestra en el canal derecho justo antes del inicio y comprobó la ubicación indicada.

<a id="状態復元とネイティブのオフライン信号処理を個別に確認"></a>
## Comprobar por separado la restauración y el procesamiento sin conexión

Se recompiló el anfitrión CLAP de referencia en Windows x64 y se procesaron 30.000 fotogramas a 48 kHz desde el fotograma 11 del WAV revisado, con bloques de 127 y 256. Ambos canales coincidieron con la referencia de ganancia. El ejemplo con automatización lineal restauró el estado e indicó que la comparación quedaba fuera de alcance. La prueba también confirmó la entrega del WAV tras el rechazo de estado. Se regeneraron las ubicaciones de referencia de la API Python que el CI anterior marcó como obsoletas.

<a id="実clapの状態復元結果で代替音声を選択"></a>
## Seleccionar el audio conservado con un resultado real de restauración CLAP

Se compilaron Portable DSP y el anfitrión de referencia CLAP en Windows x64. El efecto de ganancia aceptó un estado y rechazó otro. Solo el rechazo generó un registro nuevo y la entrega confirmó el WAV revisado preservando el OSTFP. Un fallo de inicio no creó registros y se conservó cualquier registro existente. La prueba cubre la restauración del estado.

<a id="検出はできても復元できないエフェクトの代替音声"></a>
## Usar audio conservado si el efecto detectado no puede restaurarse

Tres pruebas en Windows verificaron que Python preparaba el WAV conservado a partir del fallo de restauración registrado por el anfitrión, y que JavaScript confirmaba el mismo hash de aprobación y los mismos bytes. Un registro obsoleto bloqueó ambas rutas. JavaScript tampoco creó la salida si el registro cambió tras aprobarlo. La prueba suministró el registro de fallo y no cargó un complemento real.

<a id="必須プリセット復旧後に代替音声とネイティブ状態を個別に判定"></a>
## Comparar la entrega de audio y estado nativo tras recuperar un preset obligatorio

Se añadió al ejemplo receptor la evaluación de cada ruta. Tres pruebas en Windows comprobaron el rechazo de ambas sin el preset requerido, la entrega del WAV tras recuperar el preset, la preparación del estado nativo con un inventario y mapeo compatibles, y el efecto aislado de un mapa de automatización no disponible. El hash aprobado permitió confirmar la entrega sin modificar el OSTFP ni las entradas anteriores.
