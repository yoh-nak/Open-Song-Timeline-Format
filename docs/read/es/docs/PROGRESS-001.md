<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-001.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-001.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-001.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-001.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)



Las sugerencias de silencios de varios compases respetan los límites guardados. En Windows cada SDK superó 39 pruebas de notación y reprodujo el ejemplo de seis compases.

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

[Todos los registros](PROGRESS.md) · 1–100

<a id="2026-11-27--m3のlite変換の数値検査とutf-8出力の統一"></a>
## 2026-11-27 — El control de los números de la conversión de M3 Lite y la unificación de la salida de UTF-8

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§1, 3, 5 y 9, también se aplicó la conversión inversa y la unión de valores decimales común en el desarrollo de bajas de Lite. El BPM rechaza las entradas que se pierden en torno a la precisión. La salida de Python se mantiene en el idioma japonés, etc. en UTF-8 y determina el límite de bits por la cantidad de simbolización real.
- No se realizaron pruebas y pruebas de construcción. A continuación, se elaboran los datos de compatibilidad de las dos lenguas en términos de letras numéricas, Unicode y límite de salida. La entrega oficial no está completa.

<a id="2026-11-27--m3のsong言語一覧の損失許容変換"></a>
## 2026-11-27 — Convertir el permiso de pérdida en la lista de idiomas de M3 Song

- Basado en el esquema 5.4.0 de la canción central fija y el docs/OSTF_LITE.md §10, se añadió la lenguaje de la canción a la extensión exhaustiva de ambos SDK. El lenguaje del documento de lyrics se queda en el objeto de la redistribución, y se reportan las series perdidas en su ubicación original.
- Actualizamos el alcance de respuesta de SDK para la implementación. El modo de género con un ID estable, la información musical general y la conversión aceptable de la pérdida de OSTFP no se han implementado. No se realizaron pruebas y pruebas de construcción. A continuación, veremos las diferencias entre los límites de entrada y la línea directa de ambos SDK. La entrega oficial no está completa.

<a id="2026-11-27--m3のsongメタデータの損失許容lite変換"></a>
## 2026-11-27 — M3 Perdida de los datos de la metadato permitido en la conversión de Lite

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §10, se añadió una conversión independiente para core, que sólo descuida los subtitulos y las explicaciones especificados en ambos SDK. Se registran las pérdidas de cada elemento y los identificadores de I/O, y el resto se hace una comparación estricta de reemplazo.
- No se realizaron pruebas y pruebas de construcción. A continuación, revisar el rango de lanzamiento de la conversión Lite y los límites restantes, y ampliar la conversión admisible a pérdidas en el rango que puede incluir todas las pérdidas. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite逆変換候補の原本位置診断"></a>
## 2026-11-27 — Diagnóstico de la ubicación original del candidato de conversión de M3

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§9-10, ambos SDK se colocaron en la posición original en el momento de la renuncia de la firma de tiempo, la sección, el código y las notas, para responder a los códigos de pérdida correspondientes.
- No se realizaron pruebas y pruebas de construcción. A continuación, comenzaremos con la conversión admisible de pérdidas en la medida en que se pueden explicar las conversiones correspondientes y todas las pérdidas. La entrega oficial no está completa.

<a id="2026-11-27--m3のostfp文書別拒否理由の集約"></a>
## 2026-11-27 — M3 OSTFP Documento de Resolución de Razones de rechazo

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§9-10, las razones independientes de rechazo de Manifest y Score en ambos SDK se muestran en el mismo informe. Si el candidato de Lite ha fracasado en la prueba estructural generada, se devuelve como motivo de rechazo que indica la ruta de puntuación.
- No se realizaron pruebas y pruebas de construcción. A continuación, identificamos más detalladamente la posición original en el momento de la generación de los candidatos y organizamos las tareas restantes de la conversión estricta y la conversión explícita de perjuicio. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なlite逆変換拒否レポート"></a>
## 2026-11-27 — RELATÓRIO REFERENCIO REFERENCIO REFERENCIO REFERENCIO M3

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §10 y schema/ostf-lite-1.0.schema.json, ambos SDK registran en el informe la negativa estructural de Core y OSTFP. Mantener el identificador original y las razones observadas, y ignorar el registro de los resultados de la salida.
- El informe se limita a las razones estructurales que se pueden detectar. No se realizaron pruebas y pruebas de construcción. A continuación se trata de las razones de la independencia de Manifest y Score y el rechazo antes de la reimplantación. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite逆変換の複数拒否診断"></a>
## 2026-11-27 — Diagnóstico de rechazo múltiple de la conversión de M3 Lite

- Basado en los docs/OSTF_LITE.md de 5.4.0 fijo §§9-10, ambos SDK recogen varias razones de rechazo a partir de la comparación de reimplantación de Core y las condiciones independientes del Manifiesto de OSTFP. Mantener la primera razón y la posición convencional, devolver hasta 64 y más banderas.
- Si no se puede crear un candidato de conversión, se rechaza temprano. No se realizaron pruebas y pruebas de construcción. A continuación, la razón se resuelve con el código de pérdida establecido y se trata de un informe de rechazo, incluido el identificador original. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite変換成功レポート"></a>
## 2026-11-27 — M3 Lite Conversion Report de éxito

- De acuerdo con el informe de conversión de los docs/OSTF_LITE.md §10 de 5.4.0 fija y schema/ostf-lite-1.0.schema.json, se implementó un informe de éxito de conversión de bajos estricto en ambos SDK. Recuerda el URI especificado y el ID I/O real.
- No se realizaron pruebas y pruebas de construcción. La siguiente recoge las razones de rechazo de la independencia y refleja en el informe de rechazo. La entrega oficial no está completa.

<a id="2026-11-27--m3の最小ostfpからliteへの厳密な逆変換"></a>
## 2026-11-27 — Conversión mínima de M3 de OSTFP a Lite

- De acuerdo con los docs/OSTF_LITE.md §9 de 5.4.0 fija y schema/ostf-package-manifest-1.4.schema.json, se implementó una conversión estricta de OSTFP mínima en ambos SDK. Debido a que no hay un valor estándar en el necesario projectId, la parte de llamada coincide con el valor especificado por el rapper. Si hay un nombre de canciones Manifest diferente de los datos de paquete significativo o de escores, se rechaza.
- No se realizaron pruebas y pruebas de construcción. A continuación, se implementará un informe formal que utilizará el identificador de la fuente de conversión y salida real. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なlite逆変換の拒否診断"></a>
## 2026-11-27 — Diagnóstico de rechazo de la conversión de Lite estricta de M3

- Ver los docs/OSTF_LITE.md de fija 5.4.0 §§9-10 y, en caso de que la conversión inversa estricta de ambos SDK detectó una inconsistencia de estructura, se aseguró de que se devolvió el error con la razón y el Pointer JSON original. Mantener el código de error SDK existente.
- En la primera implementación que informó de desacuerdos, el informe oficial que cubrió todas las pérdidas no se implementó. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la conversión estricta de OSTFP en el ámbito sin documentos, activos y metadatos significativos. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なcoreからliteへのバイト逆変換"></a>
## 2026-11-27 — Conversión de bits de Core a Lite de M3 estricto

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§9-10, ambos SDK permitieron obtener una línea de bajas de core independiente, la salida de Lite, SHA-256 y el mayor de bajas de ambos lados. Se admite una etiqueta de diez cifras equivalentes y se niega a la entrada en que los números se vuelven girados durante la lectura.
- No se realizaron pruebas y pruebas de construcción. A continuación, estructurar las razones de rechazo de la conversión estricta y luego tratar el rapper de OSTFP. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なcoreからliteへの論理値逆変換"></a>
## 2026-11-27 — Convertir el valor lógico del M3 de Core a Lite

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §9, el SDK establece una etiqueta de Lite estándar y compara las entradas con el Core reapartado. El ID de generación se limita a los casos en que coinciden, incluido el abandono y la orden de secuencia de los campos arbitrarios.
- No se realizaron pruebas y pruebas de construcción. A continuación, se añaden las entradas de core bits y los identificadores de resultados, y se procede a la estructuración de las razones de rechazo y el tratamiento de OSTFP. La entrega oficial no está completa.

<a id="2026-11-27--m3のliteからのcoreバイト出力"></a>
## 2026-11-27 — M3 de la salida de core bits de Lite

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§1·8·10, se añadió API de conversión que devuelve el origen Lite y la salida core en ambos SDK y el largo de SHA-256 real. Establecer un límite máximo para el número de entradas y salida y el número de eventos de desarrollo.
- Los informes de conversión oficial y de conversión reversa no se han implementado. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de una estricta conversión y reimplantación de valores lógicos de Core a Lite. La entrega oficial no está completa.

<a id="2026-11-27--m3のliteバイト入力と時刻字句の検査"></a>
## 2026-11-27 — M3 Introducción de bites pequeños y prueba de la letra horaria

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§3–5, schema/ostf-lite-1.0.schema.json, se distribuyó la entrada UTF-8 en ambos SDK y se añadió un API que mantiene la línea de bajas original. Se rechaza el número en el que el reloj se ve en el punto de efecto por la clave de repetición y el giro hacia los puntos de menor flujo.
- No se realizaron pruebas y pruebas de construcción. Se trata de un identificador de la salida de core bits y el resultado de la conversión. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite論理値展開"></a>
## 2026-11-27 — El valor lógico de M3

- De acuerdo con los docs/OSTF_LITE.md de 5.4.0 fijos §§3–8 y schema/ostf-lite-1.0.schema.json, prueba los valores lógicos de Lite 1.0.0 en TypeScript y Python para generar líneas de tiempo, códigos, melodías y letras sin sincronización de Core 5.4.0. El número máximo de eventos generados.
- No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la prueba de la clave duplicada y de las letras numéricas de la línea de bit original, el identificador de los resultados de la conversión y la reducción estricta. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp副題追加削除プレビュー"></a>
## 2026-11-27 — M2 OSTFP Subtítulo Adicionar y eliminar Preview

- De acuerdo con el esquema de core song de 5.4.0 y el docs/PACKAGE_AND_MIGRATION.md §2, se implementó una previsión de adición y eliminación de subtitulos de OSTFP en ambos SDKs. Compartir la lista de referencias existentes, los objetos confirmados y el cálculo de las capacidades SHA-256 y ZIP32 después de la actualización.
- No se realizaron pruebas y pruebas de construcción. Se dirigió hacia M3 siguiente, confirmó el apoyo orientado de los docs/OSTF_LITE.md de 5.4.0 fijo §§1–5 y el perfil de ejecución. A continuación, comienza el examen de entrada de Lite 1.0.0 y la implementación exacta del tiempo de valor estándar, bar, código y nota. La entrega oficial no está completa.

<a id="2026-11-27--m2の独立core副題プレビューとostfpでの追加削除"></a>
## 2026-11-27 — M2 Independent Core Subtitle Preview y Adicionar y eliminar en OSTFP

- De acuerdo con el esquema 5.4.0 de la canción de core fija y el docs/PACKAGE_AND_MIGRATION.md §2, se implementó una previsión de subtitulos de core independientes en ambos SDK. Diferencia entre la línea de letras vacías y la ausencia de elementos. También se implementan archivos adicionales y eliminados en OSTFP y utilizan el mismo proceso de actualización de dijeto que la edición limitada existente.
- No se realizaron pruebas y pruebas de construcción. A continuación, implementar la previsión de adición y eliminación de subtitulos en OSTFP. La entrega oficial no está completa.

<a id="2026-11-27--m2の独立core副題追加と削除"></a>
## 2026-11-27 — M2 Independent Core Subtítulo añadir y eliminar

- Ver la definición de la canción para schema/ostf-5.4.0.schema.json en 5.4.0 fijo y implementar la adición de subtitulos y la eliminación explícita en ambos SDK. Se alinea el original, se insertan los añadidos inmediatamente después del token de nombre de la canción y se eliminan los miembros de subtitulo y una cancha.
- No se han implementado las aplicaciones adicionales y eliminadas para la previsión y la OSTFP. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la adición y eliminación de la previsión de Core independiente. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp副題編集プレビュー"></a>
## 2026-11-27 — M2 OSTFP Subtítulo Editar Preview

- De acuerdo con el esquema 5.4.0 de la canción central fija y el docs/PACKAGE_AND_MIGRATION.md §2, se añadió una previsión de subtitulos OSTFP para ambos SDK. Se solicita la capacidad de salida SHA-256 y ZIP32 después de la actualización, con referencia y tratamiento común.
- Si el valor es igual, la lista del objeto y el objeto de confirmación es vacía. Si hay un objeto de confirmación en los documentos de embalaje, etc., se descuida el dijeto de referencia y la capacidad ZIP32 después de la actualización. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de las especificaciones de inserción y eliminación explícita en caso de que no exista un subtigo. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp副題置換"></a>
## 2026-11-27 — Substitución de OSTFP de M2

- Se ha visto el esquema de core song de 5.4.0 fijo y los docs/PACKAGE_AND_MIGRATION.md §2 y se ha añadido un API para reemplazar los subtitulos existentes dentro de OSTFP en ambos SDK. En el mismo proceso que la edición de la canción, actualizar las referencias a Production Express y DSP correspondientes y los dijetos de Manifest, manteniendo los activos locales y el vínculo.
- La versión de paquete y la adición y eliminación de subtitulos no se ha implementado. No se realizaron pruebas y pruebas de construcción. A continuación, implementamos la versión previa del paquete. La entrega oficial no está completa.

<a id="2026-11-27--m2の独立core副題編集プレビュー"></a>
## 2026-11-27 — M2 Independent Core Subtítulo Editar Preview

- De acuerdo con la definición de la canción en schema/ostf-5.4.0.schema.json de 5.4.0, ambos SDK devuelven los valores antes de la modificación de los subtitulos existentes, SHA-256 y los puntos de cambio. Preview y almacenamiento utilizan el mismo proceso de reemplazo. Si el cambio es igual, el punto es vacío.
- No se realizaron pruebas y pruebas de construcción. A continuación, se confirmará la dependencia de los documentos de embalaje de OSTFP y se establecerá el alcance de aplicación del tratamiento de reintegración para la sustitución de subtitulos. La entrega oficial no está completa.

<a id="2026-11-27--m2の独立core副題置換"></a>
## 2026-11-27 — Substitución del subtipo independiente Core de M2

- Ver la definición de la canción para schema/ostf-5.4.0.schema.json en fija 5.4.0 y la descripción del subtitulo para COMPLETE_MANUAL.md. Añadió a la API pública la operación de combinar los identificadores originales en TypeScript y Python y reemplazar sólo los tokens de la fila existentes de /song/subtitle. Si el valor es igual, devolverá el original.
- Adicionar, eliminar o aplicar a las entradas que no existen subtitulos no se ha implementado. No se realizaron pruebas y pruebas de construcción. A continuación, añade la previsión de la redacción subtitular. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp曲名編集でのzip32出力容量"></a>
## 2026-11-27 — Capacidad de salida ZIP32 en la edición de la canción OSTFP de M2

- Basado en la estructura de paquete de docs/PACKAGE_AND_MIGRATION.md de 5.4.0 fijo, guardó y compartió el cálculo de tamaño de ZIP32 sin compresión en ambos SDKs. Cuando no hay cambios y no hay objetos de confirmación, la previsión de la bandera de la longitud del bito previo y el límite superior. Los activos locales también están incluidos en el cálculo.
- No se realizaron pruebas y pruebas de construcción. A continuación, verifique la dependencia de documentos con el esquema 5.4.0 fijo y comience con la edición limitada de los datos de core metá fuera del nombre de la canción. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp曲名編集プレビューと出力の共通化"></a>
## 2026-11-27 — M2 OSTFP Edición del nombre de la canción Preview y la composición de la salida

- Compartir el procesamiento de actualización de documentos de acuerdo con los docs/PACKAGE_AND_MIGRATION.md §2 de 5.4.0 fija en ambos SDK y devolver SHA-256 después de cambiar cada referencia. Si hay una declaración de activos externos, incluir el Manifest en la prueba.
- En caso de que haya un objeto de confirmación, el valor trascendental se ignora. No se realizaron pruebas y pruebas de construcción. A continuación, trataremos el tamaño y las limitaciones de salida de ZIP32 en la previsión. La entrega oficial no está completa.

<a id="2026-11-27--m2のexpressionとportable-dspを含むostfp曲名再結合"></a>
## 2026-11-27 — Reunir el nombre de la canción de OSTFP, incluido M2 Express y Portable DSP

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §2、`docs/MUSICAL_EXPRESSION.md` §9、`docs/PORTABLE_DSP.md` También he visto los dos esquemas 1.0. Actualizar las referencias de puntuación con la salida limitada de ambos SDK y actualizar la cadena de dijetos de DSP de expresión que se refiere a la producción y los dijetos de documentos de Manifest.
- El historial, los informes de la expresión, los renderos alternativos de DSP, el modelo audio de la producción y la extensión están confirmados. No se realizaron pruebas y pruebas de construcción. A continuación, comparte el procesamiento de salida y envíe un dijeto después de cada cambio en la previsión. La entrega oficial no está completa.

<a id="2026-11-27--m2のproductionのみを持つostfp曲名再結合"></a>
## 2026-11-27 — M2 Production solo con OSTFP re-conectar la canción

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` Se ha referido al § 2 y se ha añadido la fuente de edición de canciones que ha integrado el digesto de Score, Production y Manifest en ambos SDK. Mantener los activos locales y el vínculo.
- Modelo de audio. `scoreSha256` La expansión de host se ha extendido a causa de la necesidad de verificación separada y se ha añadido al objeto de verificación de la previsión. D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados.
- No se realizaron pruebas y pruebas de construcción. A continuación se trata de la extensión de aplicación de la reunificación de Express y Portable DSP. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2のローカル素材付きostfp曲名限定出力"></a>
## 2026-11-27 — M2 Local Asset con OSTFP Nombre de la canción de salida limitada

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` De conformidad con el §1 y 3 se permitió actualizar los nombres de la OSTFP y los diálogos de puntuación con un activo local en ambos SDK. Mantener la línea de pasajeros y el vínculo del activo, y mantener la gama de adaptación de las API dedicadas a tres miembros.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la reconciliación limitada de los paquetes que solo tienen Production. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2の最小ostfp曲名限定出力"></a>
## 2026-11-27 — M2 mínima OSTFP de la canción limitada de salida

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` De acuerdo con el § 1, los identificadores originales se unen en ambos SDK y devuelven el ZIP32 que ha actualizado el resultado de los 3 miembros de la OSTFP y el dijeto de Manifest. Los documentos originales, pasaportes originales y no modificados se conservan.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la salida de los paquetes con activos locales sin cambios y enlaces. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2のostfp曲名編集影響プレビュー"></a>
## 2026-11-27 — M2 OSTFP El nombre de la canción Editar Impacto Preview

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` De conformidad con el § 1 y 2 se reportan las referencias digestadas de los documentos nativos Manifest que afectan al cambio de puntuación en ambos SDK, junto con el pasillo de documento y JSON Pointer. Los datos informativos y no transparentes pueden ser confirmados.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. La próxima vez se tratará de la salida limitada de Score Manifest que se integra con el mínimo OSTFP. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2の独立core曲名編集プレビュー"></a>
## 2026-11-27 — M2 Independent Core Edición Preview

- Física 5.4.0 `song.title` Y en base a la política M2, ambos SDK añadió una previsión que informó de los identificadores antes de editar y los nombres de la canción y los cambios. Compartir la misma generación de bajas que la sustitución, y reincorporar el identificador original en la edición real.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de un estudio de referencia sobre los dijetos afectados por la modificación del OSTFP Score. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2の独立core曲名限定編集"></a>
## 2026-11-27 — M2 Independent core nombre limitado Editar

- Esquema de 5.4.0 estándar. `song.title` Y de acuerdo con la política de edición limitada de M2, ambos SDK añadieron una edición de canciones que coincide con el original SHA-256 y el director de byte. Sólo sustituye las líneas de letras JSON correspondientes, manteniendo otros bajos y el original.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la previsión de edición y el identificador de resultados. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit-clip-choice依存診断"></a>
## 2026-11-27 — Diagnóstico de dependencia de visit clip choice M1

- Física 5.4.0 `dependencies` y `ref` Se comparte el test de Core Validator con las entradas de visado fijas de ambos SDK. Si hay contradicciones en la dependencia compartida de Clip Choice, devolverá la posición de entrada y reportará el seguimiento fijo con un candidato como inadecuado.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la relación original y el rango de cambios de la edición independiente del título core de M2. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のclip-choice素材音源識別情報依存"></a>
## 2026-11-27 — M1 Clip Choice Asset, fuente de sonido y información de identificación

- Física 5.4.0 Core `ref` Consulte las listas y los lugares de almacenamiento. En ambos SDKs, el independiente Core Validator muestra los demás tipos de ID de almacenamiento, como activos, configuraciones de fuente sonora, contribuyentes y créditos, biblioteca de frases, generación y historia.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizó la realización de pruebas, pruebas y ejemplos, la obtención y divulgación de los activos externos. A continuación, se trata de la solución de dependencia en la lista de visitas fiestas. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のclip-choiceハーモニー歌詞依存"></a>
## 2026-11-27 — M1 Clip Choice Harmonía Lyrics Dependencia

- Física 5.4.0 `ref`、`harmony`、`timeline`、`lyrics` He visto a la. En ambos SDK se resuelve la dependencia de código, escala, cambio de origen, texto, frases, unidades de alineación y voces con el ID de almacenamiento.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de la dependencia de activos, configuraciones de fuentes sonoras y información de identificación. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のclip-choice依存参照validator診断"></a>
## 2026-11-27 — M1 Clipe Choice Dependencia de referencia Validator Diagnóstico

- Física 5.4.0 `dependencies`、`ref`、`clipChoices` Se trata de la herencia del Cor § 67. En ambos SDK, examinar las repeticiones de escopes de dependencia y referencias, y reportar las deficiencias y descuidados sobre el tipo de respuesta de actualidad en JSON Pointer. Las referencias no actuales se mantienen y se diferencian entre los tipos no actuales.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de la solución de la dependencia de la armonía y lyrics. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-clip-choice-validator診断"></a>
## 2026-11-27 — M1 Core Clip Choice Validator de diagnóstico

- Física 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` Y heredó Cor § 67, § 77, Take/Comp § 4. En ambos SDK, se reportan las referencias de elección y candidato, la repetición, la competencia de propiedad con Take Group y la compartición no resuelta entre diferentes grupos en JSON Pointer.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, veremos las referencias de dependencia y el estado de tratamiento de Clip Choice. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore保存済みvisit上書きvalidator診断"></a>
## 2026-11-27 — M1 Core salvado Visita sobre Validator Diagnóstico

- Física 5.4.0 `takeVisitSelection51` Y heredado Take/Comp se ha visto el § 9.1. En ambos SDK independiente Core Validator, se verifica el Plan Limitado y Visit, la zona de fuente real, la repetición de los grupos de escritura y las referencias Comp. Utilice el mismo procesamiento que Production para mostrar los errores de referencia de Plan y Visit en cada campo de entrada.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la diagnóstico del candidato y la referencia de selección de Core Clip Choice. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-compクロップ対応validator診断"></a>
## 2026-11-27 — Diagnóstico de M1 Audio Comp Clop Validator

- 5.4.0 heredado Take/Comp §8 conecta la conexión de crop existente al paquete Validator de ambos SDK. Las diferencias de la posición, el gen, el conjunto de fíos y las no expresiones de los fíos parciales se muestran en la posición de la Región de salida y se añaden los resultados de la conexión.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas, pruebas, ejecuciones y decodificación sonoras. A continuación, se trata de una diagnosis de validador independiente de la lista de visitas almacenada por Core. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-comp構成regionメタデータvalidator診断"></a>
## 2026-11-27 — M1 Audio Comp Configuración de Región MetaData Validator Diagnóstico

- Figura 5.4.0 de Producción 0.7 Region·audioSource y heredado Take/Comp se ha visto § 8. En ambos SDK, el candidato y el director general de la salida, los referencias de activos y las irregularidades en el alcance del marco de declaración se reportan con JSON Pointer de la Región o el campo de activos. Compartió Audio Visit y la prueba.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se han realizado pruebas, pruebas y descontos. A continuación, conectar el diagnóstico de crop con el paquete de genes a Validator. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-compトランジションvalidator診断"></a>
## 2026-11-27 — M1 Audio Comp Transition Validator Diagnóstico

- 5.4.0 de producción 0.7 `takeTransition51` Y en base a la herencia Take/Comp § 8, ambos paquetes de SDK Validator permitió obtener la ventana de declaración, el rango de candidatos, la repetición de la salida y el diagnóstico de los alimentos de conservación. Compartir el examen de Audio Visit y reportar las primeras incompatibilidades en cada Comp.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de un diagnóstico detallado del Director General de la Región y de la gama del marco de activos. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと無音のvalidator診断"></a>
## 2026-11-27 — M1 Core MIDI Comp NoteLink y diagnóstico de Validator sin sonido

- Física 5.4.0 `takeNoteLink51` Y en base a Take/Comp §6 y §7, ambos SDK Core Validator informará con JSON Pointer de ambos extremos de enlace, duplicar los grupos, el colapso de la nota de salida y la intrusión de la puerta de salida a la inundación del sonido.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la ventana de transición de Audio Comp, la repetición de la salida y el diagnóstico de Validator de Fede Manager. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcomp実体化済み出力validator診断"></a>
## 2026-11-27 — M1 Comp Realización de la salida Validator Diagnóstico

- 5.4.0 heredado de la fija Take/Comp § 4 y § 6. En ambos SDK se reportan las fuentes sin salida, pertenencia y zona, la bandera de almacenamiento, el reutilización de los objetos gestionados y la repetición de MIDI Output Clip con JSON Pointer.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata del enlace de notas de Core MIDI Comp y la ausencia de sonido explícita. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcomp編集マップvalidator診断"></a>
## 2026-11-27 — M1 Comp Editing Map Validator Diagnóstico

- Física 5.4.0 `midiCompRegion51`Producción de 0.7 `audioCompRegion51` Y heredado Take/Comp se ha visto el § 5. Core y Production Validator de ambos SDK reportan las referencias entre el candidato y Take, fuera de la ruptura, repetición y rango de los mapas de edición, con JSON Pointer.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la diagnosis de la bandera en el momento de la ausencia, pertenencia y conservación de la fuente de salida realizada. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のtake-group区間validator診断"></a>
## 2026-11-27 — Diagnóstico de Validator entre las zonas del grupo Take M1

- De acuerdo con la herencia de 5.4.0 Fixed Take/Comp §3, §4, Core y Production Validator de ambos SDK reportan en JSON Pointer las repeticiones de grupo de los mismos propietarios, repeticiones candidatos de la misma Take, referencia y rango de pertenencia, repeticiones de activos no pertenecidos.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la división de zonas de los mapas de edición de Comp y el diagnóstico de las referencias de candidatos. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のsectionアンカーと親takeのvalidator診断"></a>
## 2026-11-27 — M1 Sección Ancar y Padre Take Validator Diagnóstico

- Basado en la herencia de 5.4.0 fijo Take/Comp §3·§4, ambos SDK Validator de Core y Production reportar la desintegración de la anchura Sección, la repetición de Take ID, la falta de referencia de los padres y la circulación con JSON Pointer. Compartir la revisión y el examen.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se analizará el diagnóstico entre el grupo y el candidato. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のlive選択と履歴のvalidator診断"></a>
## 2026-11-27 — La selección en vivo de M1 y el historial del diagnóstico Validator

- Física 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` Y heredado Take/Comp se ha visto el § 9.2·§12. Core y Production Validator de ambos SDK reportan diagnósticos en vivo, peso y orden histórico con JSON Pointer. Compartir la revisión y el examen.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la ancaria Sección y el diagnóstico de referencia Take. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio保存済みvisit上書きvalidator"></a>
## 2026-11-27 — M1 Production Audio salvado Visita en Validator

- Física 5.4.0 `takeVisitSelection51` Y heredado Take/Comp de acuerdo con el § 9.1, ambos paquetes de SDK Validator se almacenan para diagnosticar la repetición, error de referencia, elección de fuente infiable y no intersección de audio. La producción devuelve los pases de documentos y las posiciones de referencia, estableciendo un límite de trabajo estándar de 100.000.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la política en vivo y el diagnóstico de los acontecimientos de la historia. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio保存時選択validator"></a>
## 2026-11-27 — M1 Production Audio, selecciona Validator

- Figura 5.4.0 Production 0.7 y Hereditar Take/Comp §4-6 de la selección de diagnóstico de almacenamiento se obtuvo de los paquetes de SDK Validator. El pasaporte de documentos, JSON Pointer y el ID del objeto se devuelven y se mantienen los códigos de diagnóstico de las consultas tradicionales.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de una consulta de referencia escrita en Audio Visit. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-take-group-validator"></a>
## 2026-11-27 — M1 Core Take Group Validator

- 5.4.0 heredado Take/Comp §4 y §5 se añadió Validator limitado que corresponde a ambos SDK. Reembolsar el grupo Comp ID, la propiedad Track y el tiempo de selección con el código de diagnóstico y JSON Pointer, y compartir la lista de visitas limitadas y los exámenes.
- STATUS, D6-111, alcance de respuesta, API y ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, conectar el diagnóstico de selección de la hora de almacenamiento de Production Audio a Validator. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のtake-group識別子と保存時選択"></a>
## 2026-11-27 — M1 Take Group ID y el momento de la selección

- 5.4.0 heredado de fijo Take/Comp se ha visto § 4·§5. En ambos SDK se verifica la referencia Comp, sin importar la política de realización de Track, ID de grupo, propiedad de Track y almacenamiento. Además de la diagnóstico existente de audio, se inspecciona la falta de canales de propiedad del grupo y las violaciones de género.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. En Validator se trata del diagnóstico de Take Group. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のtake-group-live選択と選択履歴"></a>
## 2026-11-27 — M1 Take Group Live Selección y Historia de la selección

- Física 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` Y heredado Take/Comp se ha visto el § 9.2·§12. En ambos SDK, el candidato en vivo actual y el peso, la orden del historial se verifica y el ID eliminado del historial se mantiene. Comparte audio y visualizaciones en vivo.
- Si el peso total del candidato limitado supera el rango de números, la opción de audio en vivo regulará la proporción con el peso máximo. D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados.
- No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la coherencia entre el identificador de Take Group y la elección del tiempo de almacenamiento. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-take区間所有"></a>
## 2026-11-27 — M1 Production Audio Take Zona de Propiedad

- 5.4.0 de producción 0.7 `audioTake51`、`audioTakeGroup51` Y heredado Take/Comp se ha visto el §3·§4. En ambos SDK, verifica la repetición de los intervalo medio abierto entre el mismo candidato Take, el grupo del mismo canal, la región no asociada y el grupo.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la selección en vivo y las referencias actuales y pasadas del historial. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-compクロップのフェード包絡"></a>
## 2026-11-27 — M1 Audio Comp Crosp Fédere.

- Figura 5.4.0 Producción 0.7 Región de reglas y herencia Take/Comp se ha visto § 8. Los dos SDK reportan y diferencian si el feed original se mantiene en la potencia o no puede expresarse en el feed de la Región existente por haber cortado parte de la lámpara.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas, pruebas, ejecuciones y decodificación sonoras. A continuación se trata de la repetición entre las zonas de candidato en Audio Take y el rango de grupo en el canal. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-compクロップのゲインと端数フレーム"></a>
## 2026-11-27 — M1 Audio Comp Crop Genes y cuadros finales

- 5.4.0 Producción 0.7 Región `gainDb` Se trata de la herencia Take/Comp § 8. Ambos SDKs devuelven la coherencia de los genes de almacenamiento y el rango de marco ideal calculable en un elemento separado. Las puntuaciones se devuelven en un conjunto de líneas exactas y no se hacen actualizaciones de datos redondos o almacenados.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas, pruebas, ejecuciones y decodificación sonoras. El siguiente se trata de la conservación y la posibilidad de expresar el fide original. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-compクロップ照合"></a>
## 2026-11-27 — M1 Production Audio Comp.

- Basado en la Figura 5.4.0 Production 0.7 y Hereditar Take/Comp §8, ambos SDK se ajustan a la salida de la Región sin transición que responde a un candidato único. Fit es la posición de comienzo y la tasa, y Native es la posición de comienzo y la posición de final después de la consideración del tempo.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se han realizado pruebas, pruebas y descontos. A continuación, se trata de la revelación de genes y marcados finales. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-comp構成regionの素材範囲"></a>
## 2026-11-27 — M1 Production Audio Comp Configuración Rango de activos de la Región

- Figura 5.4.0 Production 0.7 Region AudioSource y Hereditar Take/Comp §8 de acuerdo con la SDK para examinar el rango de grupo de candidatos y total de salida, el sumo de los recipiente y el rango de marco de declaración. Compartió el examen de límite del marco de activos existente.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se han realizado pruebas, pruebas y descontos. Se trata de un examen de nivel y tasa de crop de Native/fit. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-comp線形出力フェード"></a>
## 2026-11-27 — M1 Production Audio Comp Feed de salida lineal

- Figura 5.4.0 Production 0.7 RegionFeed y herencia Take/Comp §8 de ambos SDK `regions` Reproducir las fuentes de salida y comprobar la unión de la ventana de declaración y el jefe Fed. No se cambian los valores de sonido y de almacenamiento.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la extensión de los activos descodificados y de los generales FED dentro de la Región. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-compトランジション窓"></a>
## 2026-11-27 — M1 Production Audio Comp ventana de transmisión

- 5.4.0 de producción 0.7 `takeTransition51` Se trata de la herencia Take/Comp § 8. En ambos SDK, el punto de conexión de la ventana de transición, el rango de Tick de la fuente de ambos candidatos, la repetición de las ventanas entre sí y la integración con el modo de salida.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. En la siguiente línea se trata de la replica y la integración de los alimentos conservados de la Región Realizada. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-comp編集マップ"></a>
## 2026-11-27 — M1 Production Audio Comp Mapa de edición

- 5.4.0 de producción 0.7 `audioComp51`、`audioCompRegion51` Y heredado Take/Comp se ha visto el § 5·§ 6. Los dos SDK son almacenados en la lista de audiovisiones de Comp cubiertas entre todas las zonas, las referencias de la Región candidato y el paquete interior de la zona, la fuente y la fuente sin integración.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, verás el punto de conexión, la gama de candidatos y el modo de salida de la ventana de transición. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 Production Audio Take Group Ancar y los padres

- 5.4.0 de producción 0.7 `audioTakeGroup51.sectionId`、`audioTake51.parentTakeId` Y heredado Take/Comp se ha visto el §3·§4. Compartir la cruzada de la ancaria Section, la solución en el grupo de referencia de los padres y la prueba de ciclo con Core MIDI en ambos SDKs.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de las fronteras de referencia y de transición del mapa de edición de Audio Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の保存済みproduction-audio-visit上書き"></a>
## 2026-11-27 — M1 de Production Audio Visit.

- 5.4.0 de producción 0.7 `audioTakeGroup51`、`takeVisitSelection51` Y heredado Take/Comp se ha visto el § 9.1. En ambos SDKs, también se verifica la escritura de audio comp almacenada en otro Plan/Visit limitado. En Core y Audio compartieron la unidad del grupo y el análisis entre las zonas de fuente.
- Corregido la referencia de los asistentes de las zonas sonoras que se habían compartido entre las zonas de fuente, y el general de Visit y el Tick de la imagen se convirtieron en una variable diferente. D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados.
- No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la ancaria Sección del Grupo Audio Take, las referencias de los padres y el mapa de Audio Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の保存済みcore-midi-visit上書き"></a>
## 2026-11-27 — M1 en el Cor MIDI Visit.

- Física 5.4.0 `takeVisitSelection51` Y el manual de integración heredado Take/Comp se ve § 9.1. En ambos SDK, el seguimiento fija verifica la intersección entre el plan/visit limitado, la repetición de los grupos, la referencia comp y la zona de fuente. La solución de las zonas de fuente se comparte con la actual audiovisiva.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se aplicará un análisis equivalente a la escritura almacenada de Production Audio Take Group. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 Core MIDI Take Group Ancar y los padres

- Física 5.4.0 `midiTakeGroup51.sectionId`、`midiTake51.parentTakeId` Y el manual de integración heredado Take/Comp se ha visto §3·§4. En ambos SDK, la solución de referencia de la anchura y la intersección entre las zonas de fuente, la referencia de los padres y el ciclo dentro del grupo.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la verificación de las referencias escritas en Visit durante el tiempo de almacenamiento, incluido otros planes limitados. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-takecomp-clip重複"></a>
## 2026-11-27 — M1 Core MIDI Take/Comp Clip Reproducción

- Física 5.4.0 `clip`、`midiTake51`、`midiComp51`、`midiTakeGroup51` En el manual de la integración, se ha visto Take/Comp §3, §4, §6.
- En las entradas de visado fijas de ambos SDK, se verifica la repetición de los candidatos dentro del mismo Take, la salida dentro del mismo Comp, entre los grupos del mismo Track, y el intervalo medio abierto del grupo y del clip no asociado. Mantener el orden de conservación.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de Sección Anker, Parental Take referencia y circulación, y la verificación del significado de la salida de comp restante. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit入口bank-select"></a>
## 2026-11-27 — M1 de entrada de visado permanente Banco Seleccion

- Física 5.4.0 `controlChangeEvent`、`programChangeEvent` Y el manual de integración heredó Core § 86, § 92. En ambos SDK, cada cambio de programa de entrada conecta los CC 0 y 32 que preceden la misma ruta lógica para distinguir el conflicto entre la falta y la orden.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de la repetición de las zonas de clips entre Take y Comp y la verificación del significado de la salida de Comp restante. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit入口midi値"></a>
## 2026-11-27 — Valor MIDI de entrada de visado fijo de M1

- Física 5.4.0 `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` Y el manual de integración heredó Core § 86, § 92. En las entradas de ambos SDK, se reportan los valores de entrada finales de la ruta lógica y cada parámetro, tratando el conflicto de la clave de orden máxima como desordenado.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. El Banco selecciona y modifica el programa, así como la verificación del significado de la salida de Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit入口midi順序キー"></a>
## 2026-11-27 — M1 Visita de entrada MIDI clave de orden.

- Se ha visto la definición del evento MIDI sujeto de 5.4.0 y el manual de integración de la herencia Core §86 §92. Los dos SDK reportan las claves de orden de CC, Program Change y Pitch Bend registradas en las entradas entre las zonas de la serie para distinguir entre el conflicto y el no resuelto en la misma ruta lógica.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la verificación del significado de la salida comp que queda y el estado explicado en la entrada. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit-midi論理経路"></a>
## 2026-11-27 — M1 Visit MIDI Ruta Lógica Fasta

- Física 5.4.0 `midi`、`midiBus`、`trackMidi` Y el manual de la unificación heredó Cor § 82-84, § 92, § 96.
- En el alerta de estado inicial de ambos SDK, informar el estado de referencia y los canales de eficacia del bus lógico. Mantener el valor de almacenamiento de los eventos y complementar la ignorancia de un solo canal Track. Los puertos físicos y el estado de los equipos se mantienen sin resolver.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizó la realización y publicación de pruebas y pruebas de SDK. A continuación, se trata de la orden de los acontecimientos explicados en la entrada Tick y la verificación del significado restante de la salida Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと明示的無音"></a>
## 2026-11-27 — M1 Core MIDI Comp NoteLink y sin sonido claro

- Física 5.4.0 `takeNoteLink51` Y en base a la herencia del manual de integración Take/Comp §6·§7, los dos SDK revisan la intersección entre ambos extremos y grupos de enlace de notas, la puerta de salida y la zona sin sonido.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de MIDI Bus y la solución de los canales, el estado inicial explicado y la verificación del significado restante de la salida de comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-compマップ検査"></a>
## 2026-11-27 — M1 Core MIDI Comp mapa de prueba

- Física 5.4.0 `midiCompRegion51` Y el manual de integración heredado Take/Comp se ha visto § 5.
- En la ficha de visado fija de ambos SDK, se verifica la prohibición de referencia de la cubierta de todas las zonas, orden de almacenamiento, la pertenencia a Take/Clip de la fuente y el paquete interior de las zonas, silence.
- D6-111, el rango de respuesta, API y los ejemplos de confirmación para desarrolladores actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de los enlaces de notas y el examen de anonimato explícito, la ruta MIDI y el diagnóstico inicial. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の外部midi初期状態の警告"></a>
## 2026-11-27 — M1 alerta de estado inicial de MIDI externo

- Física 5.4.0 Core `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` Y se ha visto las reglas de pronunciación y corte en Visit fijo del manual de integración.
- En las entradas de visado fijas de ambos SDK, los eventos objeto que se han encontrado antes del inicio de la zona de serie se vuelven separados como alerta para el estado inicial MIDI externo. La lista de eventos de Tick y el original se mantienen.
- D6-111, API, alcance de respuesta y ejemplos de confirmación para desarrolladores actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la referencia y verificación de las zonas del mapa de comp y de la visualización de los caminos MIDI explicados y el estado inicial. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit-clip-choice選択"></a>
## 2026-11-27 — M1 Visión Clip Choice Opción

- Física 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` En el manual de la unión, se ha visto la herencia del Cor § 67, § 77.
- En ambos SDK se trata de los candidatos actuales y null para mantener el estado de activación de los clip al almacenar. Si varios grupos se refiere a un clip no actual o similar, el seguimiento fijo correspondiente se reportará como inadecuado.
- D6-111, el rango de respuesta, API y los ejemplos de confirmación para desarrolladores actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de la verificación del estado inicial de MIDI externo y el significado de la salida de comp. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1の固定visit-core-midi-comp選択"></a>
## 2026-11-27 — M1 Visit Core MIDI Comp

- Física 5.4.0 Core `midiTakeGroup51`、`midiComp51`、`takeVisitSelection51` Y la herencia del manual de integración Take/Comp se ha visto § 6, § 9.1.
- Cuando se almacenan en las entradas de visado fixas de ambos SDK, Comp, Plan/Visit Comp diferente, resuelve la anécdota explícita y trata el portal de notas de los clips reactivados y las referencias MIDI. Mantener la bandera original y conservada.
- D6-111, el rango de compatibilidad SDK, API y los ejemplos de confirmación para desarrolladores actualizados. La construcción, el tipo de prueba, los ensayos, las pruebas de confirmación, el procesamiento de voz y la divulgación no se han realizado.
- A continuación, se trata de la solución de selección de Clip Choice por Cor §77 heredado, el estado inicial MIDI externo y la verificación del significado de la salida de Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のfixed-visitノートゲートとmidi参照"></a>
## 2026-11-27 — M1 Visit Notes de la puerta y MIDI

- Se ha visto la definición de Core Track, Clip, Notas y MidiEvent de 5.4.0 y la pronunciación, conexión y corte en el manual de integración de Visit.
- Investigar las puertas de Tick especificadas y las referencias MIDI en ambos SDK, y distinguir la continuidad, el corte, las probabilidades condicionadas y las notas no activas que se encuentran en las zonas consecutivas. Los objetos de Core Take/Comp y Clip Choice se encuentran en la lista no compatible de este informe.
- D6-111, API, manual y ejemplo actualizado. No se han realizado pruebas, pruebas, sonidos, ejecuciones y publicaciones de la salida MIDI.
- La próxima vez se tratará de la salida Take/Comp de Limited Visit, Clip Choice y MIDI inicial. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の有限visit-core-track入力条件"></a>
## 2026-11-27 — Condiciones de entrada limitadas de M1 Visit Core Track

- Confiesto 5.4.0 Core 5.4.0 performancePlan VisitPart Track.enabled Definición y Manual Integrado de la Independencia de Visit, Canales de producción y fuentes de sonido.
- En ambos SDKs, la lista de visado limitada de Track devolve el estado de validez, la política de implementación parcial/definida, los canales de respuesta y la bandera solo-master de la ruta. Score trabaja de forma independiente entre las entradas y la región de producción.
- D6-111, API, manual y verificación de los ejemplos actualizados. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación no se realizan.
- La próxima vez se tratará de la efectividad de los clips en Fixed Visit y de los límites de pronunciación y corte de los eventos Notes/MIDI. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1の有限visit内tickとproduction再生前提の合成"></a>
## 2026-11-27 — M1 Limited Visit en Tick y Production Reproducción Principios de síntesis

- Se ha visto la herencia de 5.4.0 fijo Take/Comp §9.1 y Production reentrada §24.1–3.
- En ambos SDK, Visit relativo Tick fue grabado en el original SourceTick, y seleccionado Comp un Tick y el estado de Production de ese momento se agregó a la misma imagen. Sólo escribe el mute de almacenamiento de la Región de administración al leer y mantener la automatización y los datos de almacenamiento de la Región ordinaria.
- D6-111, API, manual de desarrolladores y ejemplo actualizado. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, procesamiento de voz y divulgación.
- La próxima vez, los términos de entrada de la marca de Score derivada de Limited Visit serán rastreados independientemente de Production Region. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のsolosolosafeソース選択"></a>
## 2026-11-27 — Selección de fuentes solo/soloSafe para M1

- La herencia del manual de integración 5.4.0 establece la producción §22.1–3 y registra su posición como el candidato de elección portátil antiguo en el proyecto 6.0.
- En ambos SDK se solicita el acceso de la salida de Tick y el sando de activación a solo bus, y refleja los solo y soloSafe de track/audioTrack. Después de la elección, los candidatos de ruta maestro y los candidatos de señal clave se reportan y no se determinan los signos reales ni las fuentes auditivas.
- D6-111, API, manual de desarrolladores y actualización de los ejemplos de confirmación. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, procesamiento de voz y divulgación.
- La próxima vez se combinará el estado de producción de la selección, la posición de fuente y el estado de producción de la marca limitada en una lista de límites. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1の指定tickの出力センドサイドチェーン"></a>
## 2026-11-27 — Cadenas laterales de salida de Tick de M1

- Se ha visto el manual de la herencia de 5.4.0 de la integración de la producción de las reglas mute, lateral y automática y la descripción de los candidatos en el § 22.3.
- Añade las condiciones locales de la cadena de entrada/send/side del informe Tick especificado para ambos SDK. Conexión de centrenabled, mute, followMute, dispositivo enabled y comprobar el logro maestro de la ruta de salida de voz. Si la clave está disponible según las condiciones, normalmente no se añade a la ruta de salida.
- D6-111, API, manual de desarrolladores y ejemplo actualizado. La construcción, el tipo de prueba, los ensayos, las pruebas de confirmación y el procesamiento de voz no se realizaron.
- La próxima vez se abordará la diferencia entre la elección de fuente de Solo/SoloSafe y la disponibilidad de las señales laterales y host. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1の指定ソースtick再生前提"></a>
## 2026-11-27 — M1 de la fuente designada Tick Replay Principios

- Figura 5.4.0 Heredado Producción de la automatización Take/Comp selecciona el tiempo de almacenamiento y se ve la regla de Docs/PORTABLE_DSP.md §2 válida/Bipas.
- A ambos SDK se añadió una síntesis dedicada a la lectura y el control de la región/canal mutado de la opción de almacenamiento de Tick de fuente única. Revisa el muto de la Región ordinaria y la predicción de activos directos del dispositivo que se ha activado dinámicamente. El canal mute informará independientemente de las necesidades del activo.
- D6-111, API, manual y actualización de los ejemplos de confirmación. La introducción de la dependencia, la construcción, el tipo de prueba, los ensayos, el procesamiento de voz y la divulgación no se realizan.
- La próxima vez, rastrear las condiciones de ruta de eficacia, incluyendo el valor de validez del sando y el followMute de la cadena lateral. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のソースtick-productionオートメーション"></a>
## 2026-11-27 — Automatización de la producción Tick de la fuente M1

- En el manual de integración 5.4.0 estándar, vea la Automación de Producción y los Artículos 24.3, Reglas de Control de Take/Comp y la Automación de Producción 0.7.0.
- En ambos SDK devolver el punto, el mantenimiento y la subdirección lineal y los valores estáticos de SourceTick. Explicar los valores del dispositivo opaco antes del punto inicial o fuera de la zona de la región, rechazando la incertidumbre de los objetos, la desacuerda de los puntos de la raíz, el tipo y el campo de valores.
- D6-111, API, manual y actualización de los ejemplos de uso. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, procesamiento de voz y divulgación externa.
- La próxima vez, el valor evaluado se combina con la selección de los canales/regiones y los dispositivos para cumplir con las condiciones de reproducción del momento especificado. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のnative位相とフレーム窓枯渇"></a>
## 2026-11-27 — M1 Native y la ventana de marco se extinguen.

- Take/Comp de 5.4.0 estándar §9.1, el manual integrado ha visto el antiguo Production §24.2, Core 5.4.0 ritmo, Production 0.7.0 audioSource. El estado de los antiguos candidatos se registró en el D6-111.
- En ambos SDK se acumula el ritmo original desde el inicio de la Región, y se reportan las posiciones de marco ideales en el modo nativo y la extinción de las ventanas de declaración. El análisis de los números racionales de Binary 64 BPM es un cálculo que explica la velocidad desconocida, la falta de metadatos y el límite superior de precisión.
- D6-111, API, manual de desarrolladores y los valores de espera actualizados. La construcción de SDK, la prueba de tipo, los ensayos, las pruebas de confirmación, el procesamiento de voz y la divulgación no se realizaron.
- La próxima vez se trata de la evaluación de la fuente Tick de la automatización de producción y de los valores de los dispositivos no resoltos antes del primer punto. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のvisit境界とfitモードの理想フレーム位相"></a>
## 2026-11-27 — M1 y el límite de visidad y el modo de fío ideal.

- Se consultaron Take/Comp §9.1 y «Performance Plan re-entry» §§24.1–2 de Production en docs/COMPLETE_MANUAL.md de 5.4.0, y audioRegion de Production 0.7.0.
- En ambos SDK se reportan las zonas de fuente originales, el Tick relativo dentro de Visit, la secuencia, el corte y el comienzo de Visit. Utilizar la posición original de la región para calcular el puntuación exacto de la posición del marco ideal en el Tick Offset y el modo de fitness para la evaluación de los alimentos. El modo nativo devolverá la ventana del marco original.
- D6-111, API, manual de desarrolladores y actualiza los valores de espera. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación externa no se realizan.
- La próxima vez se acumulará el ritmo de la fuente original por el modo native y se determinará la extinción de la ventana de marco. Se trata de la automatización de producción de SourceTick. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1の自由ライブcomp選択"></a>
## 2026-11-27 — M1 libre de comp libre elección.

- Se ha visto la herencia de los docs/COMPLETE_MANUAL.md de 5.4.0 fixos Take/Comp §9.2 y la producción 0.7.0 takeLiveSelection51 y takeLiveCandidate51.
- A continuación, se incluye la opción Fixed, Manual, Cycle, Random, Weighted. Identificar el candidato, el peso y la entrada de host. Si no hay el número de inicio necesario o el valor de selección, o si no se encuentra el Comp especificado, se devolverá la opción de tiempo de almacenamiento con motivo. No se puede iniciar, actualizar la bandera de almacenamiento o modificar el Visit Limitado.
- D6-111, API, manual de desarrolladores y ejemplo de código actualizado. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación externa no se realizan.
- La próxima vez, se seguirá tratando el límite de conexión, corte y hora de fuente de Limited Visit, explicando las condiciones de procesamiento de reproducción. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1の有限visitと音声compのソース区間"></a>
## 2026-11-27 — M1 Limit Visit y Audio Comp.

- Se ha visto la herencia Take/Comp §9.1–2 en los docs/COMPLETE_MANUAL.md de 5.4.0 fija, el plan de rendimiento Visit de Core 5.4.0, el plan de rendimiento Visit de Production 0.7.0, el plan de rendimiento Visit Selection 51 y el plan de audio TakeGroup 51.
- Se añadió un API que especifica el Plan/Visit limitado a ambos SDK. Diferenciar las selecciones y sonidos de escritura expresa y almacenamiento, y proyectar la salida real de Región y Comp de selección habitualmente entre las zonas de fuente no consecutivas. Establece un límite de límite en el número de cruces y los datos no cambian en el momento del almacenamiento.
- D6-111, API y manual de desarrolladores actualizado. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de los ejemplos de confirmación, el procesamiento de voz y la divulgación externa no se realizan.
- La próxima vez, examinaremos la política de elección en vivo libre y trataremos el estado de fuente, la posición y la automatización en los límites de Visit. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のネイティブ装置状態と保持レンダー"></a>
## 2026-11-27 — M1 estado del dispositivo nativo y el render de mantenimiento

- Se ha visto los reglamentos de estado del dispositivo heredado de docs/PORTABLE_DSP.md de 5.4.0, docs/PORTABLE_DSP.md §2·§13, docs/COMPLETE_MANUAL.md, StateAssetId de Production 0.7.0 y RenderAlternative de Portable DSP 1.0.0.
- En ambos SDK se informa de la necesidad de usar pluginState en el estado del dispositivo y la vinculación, la elección native al almacenar. El rango de retención se combina con el pino de producción, el dispositivo, el gráfico, el activo, el canal de fuente de la región y el rango de Tick, y incluye la selección de la región en el momento de la retención.
- D6-111, actualización de API, ejemplos de uso y manual. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de casos de uso, procesamiento de voz y divulgación.
- La próxima vez se tratará de las reglas de selección de Limited Visit y de elección en vivo. La reproducción real, la configuración de los renderes alternativos y el control completo de la detección de la señal original, los estándares oficiales y el lanzamiento de SDK no están completados.

<a id="2026-11-27--m1の保存時audio-region選択と素材前提"></a>
## 2026-11-27 — M1 en la hora de almacenar Audio Región elección y la predicción de activos

- En los docs/COMPLETE_MANUAL.md de fija 5.4.0, la herencia Take/Comp "Materialized output, saved flags and atomicity" § 6, Production 0.7.0, audioRegion, audioTakeGroup51 y audioComp51 se ha visto.
- A la condición de reproducción de ambos SDK al almacenar, se añadió un examen directo de los activos de la salida realizada de la Región no mutante ordinaria y el Comp selectivo. Diferenciar las regiones comunes de salida y mutado del candidato y no selectivo, y reportar las contradicciones de la bandera de referencia y de conservación. DSP combina los resultados de los dispositivos existentes.
- D6-111, API, manual y ejemplo de actualización. No se han realizado edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, procesamiento de voz y publicidad en GitHub.
- La próxima vez, se combinará el estado del dispositivo de los vendedores nativos y la historia de los vendedores alternativos, y luego se tratará de la elección Visit/Live y las condiciones horarias. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のproduction宣言ルーティング"></a>
## 2026-11-27 — M1 Proyección de declaración de ruta

- Se ha visto la regla de salida y cadena lateral de producción heredada de docs/COMPLETE_MANUAL.md de 5.4.0 fijo y la regla de salida y cadena lateral de schema/ostf-production-session-0.7.schema.json de canal y cadena lateral de conexión.
- En ambos SDK se reportan los gráficos de declaración que conectan la salida, el sando y la cadena lateral. Recuerda las diferencias entre la referencia y la propiedad del dispositivo y los tipos de objeto, y examina el ciclo de declaraciones 5.4, incluido el borde de la configuración inadecuada. No se evalúa la ruta en el momento de su ejecución.
- D6-111, API referencia, manual de desarrolladores y ejemplo de uso actualizado. La construcción, los testes de tipo, las pruebas, los casos de uso y la publicación no se realizaron.
- La próxima vez que el modo de render elegido y la Región de audio real identifican las condiciones de reproducción en la guía y diferenciar con los activos alternativos que sólo se conservan. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のproductionスロットと必須サイドチェーン"></a>
## 2026-11-27 — M1 Production Slots y la cadena lateral obligatoria

- Se ha visto los reglamentos de la cadena lateral del dispositivo de producción heredados en el documento de 5.4.0/PORTABLE_DSP.md §2–3, docs/COMPLETE_MANUAL.md, y el canal/connección de la cadena lateral en el documento de producción 0.7.0.
- En ambos SDKs, se utilizan DeviceIds para identificar las rutas de los dispositivos portátiles y combinar la amplitud de gráficos de efecto/utilidad. Verificar la respuesta exacta, la fuente de voz, la anchura, la repetición y la desactivación de targetPortId y reportar los portos necesarios que no tienen una conexión efectiva.
- D6-111, API, se añade al manual de desarrolladores. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación no se realizan.
- La próxima vez que se integra la dependencia de la ruta de salida de Production, el sando y la cadena lateral para verificar los requisitos de reproducción en el ciclo y la elección. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のdsp型付き接続と瞬時循環"></a>
## 2026-11-27 — M1 con conexión de tipo DSP y ciclo instantáneo.

- Ver las definiciones de los nodos de docs/PORTABLE_DSP.md de 5.4.0 fijo §3–4 y schema/ostf-portable-dsp-1.0.schema.json de Canales, InputPort y Conectar.
- En ambos SDK, se verifica el tipo de señal y la anchura del gráfico selectivo, el punto final y el puerto con nombre, la entrada obligatoria y la conexión de la fuente de salida. Se detecta el círculo sobre todos los nodos, a excepción de la dependencia instantánea en la zona que entra en el retraso del marco positivo. Los antepasados usan la línea original.
- Añadió los valores de espera a D6-111 y el manual API. La creación de fuentes y las referencias únicamente, la construcción, los testes de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación externa no se realizan.
- La próxima vez, conectar el canal de Production con la ancho de slot del dispositivo seleccionado para comprobar la ancho de port ID y la entrada obligatoria de la cadena lateral. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のportable-dspデバイス選択と出力依存"></a>
## 2026-11-27 — M1 Portable DSP elección de dispositivos y dependencia de salida

- Conocer las definiciones de los docs/PORTABLE_DSP.md de 5.4.0 fijo §2–4·§11.2, Production 0.7.0 dispositivos y DSP 1.0.0 portable conexión y reproductor de muestras.
- A ambos SDK se añadió una selección portátil estática y un gráfico de identificación, roles y pino de producción, el punto de conexión y la prueba de la salida de gráfico, y una lista de ancestros de la salida. De acuerdo con la evaluación de todos los nódulos de 5.4, las referencias a los activos en el gráfico de selección no se cortan en los ancestros de salida. También se mantendrá en el bipas. También se inspecciona la zona de rolla de declaración del jugador de muestras.
- D6-111, API, manuales y ejemplos de uso actualizado. Sólo confirmar la fuente. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, decodificación de voz y publicidad externa.
- La próxima vez se examinará el tipo de señal y la anchura del punto final, excepto el puerto obligatorio y el retraso. A continuación, se amplía el alcance de los canales de producción y la cadena lateral. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のdsp素材メタデータとグラフ範囲"></a>
## 2026-11-27 — M1 DSP activos metadatos y rango de gráficos

- Se ha visto la definición de docs/PORTABLE_DSP.md de 5.4.0 fijo §9.3·§11.2, Definición de kernel-SamplePlayerNode-Graph de DSP 1.0.0 Portable, y la definición de audioSource de Production 0.7.0.
- En ambos SDK, el director de declaración del factor FIR externo, el reproductor de muestras y el audio IR examinan la zona de rango de canal de fuente y informan sobre el estado de vinculación como resultado independiente. Se añadió un ID gráfico DSP a la referencia de activos directos y se añadió una lista de ID gráficos al caso de uso.
- D6-111 y el manual de API y desarrolladores. Sólo con la confirmación de la fuente, la instalación dependiente, el edificio SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, la decodificación de voz y la publicación no se realizan.
- La próxima vez, siga la selección de los renderes del dispositivo Production y el gráfico de las líneas internos para comprobar el cierre de los activos por operación. También se añaden las zonas de rolda del jugador de muestra al objeto de la prueba. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のexpressionportable-dsp素材参照"></a>
## 2026-11-27 — M1 Expresión y portátil DSP activos.

- Se ha visto el vocabulario, la corrección y la prueba de cada esquema de 5.4.0, docs/MUSICAL_EXPRESSION.md, docs/PORTABLE_DSP.md, docs/PACKAGE_AND_MIGRATION.md §3–5, y el vocabulario de cada esquema de 1.0.0, FIR, el reproductor de muestras y el sonido alternativo.
- Los resultados de la prueba OSTFP de ambos SDK incluyeron el referente JSON Pointer, el documento objeto, el tipo de activo, el ID y el estado de vinculación. No declarado, desacuerdo de género, no vinculado, Producción sin Producción sin Pin. La contradicción entre el Pino y la realidad se niega como siempre.
- D6-111 se registra la diferencia entre los puntos de referencia de la prueba y la operación dependientes de cierre. Mostrando los resultados de referencia en el caso de uso y añadiendo las expectativas que se utilizan para el caso de DSP fijo. No se realizaron pruebas y pruebas de construcción.
- La próxima vez, uniremos los datos de muestra del factor y de la producción con el punto de referencia y limitaremos el rango a los gráficos y activos que se necesitan para el tratamiento. El SDK y el estándar oficial se están preparando.

<a id="2026-11-27--m1の素材台帳とreproducibility依存関係"></a>
## 2026-11-27 — M1 de la dependencia de los activos y Reproducibility

- Se ha visto el esquema de dependencia de recursos y procesamiento de docs/PACKAGE_AND_MIGRATION.md de 5.4.0, docs/PACKAGE_AND_MIGRATION.md §3–5, docs/REPRODUCIBILITY.md, la regla de vinculación de activos en los paquetes hereditarios, y el esquema fijo de core-producción-generación-expresión-DSP-reproduccibilidad.
- En ambos SDKs, si no está vinculado a Manifest, se verifica la repetición de ID, el locatario, el tipo y el uso, y los datos bits necesarios para cada documento. devolver la declaración sin vinculación. La dependencia de los recursos de Reproducibility verifica la existencia, reproducción y circulación dentro del mismo registro.
- En D6-111 se registran los retos de la imaginación y los retos de la imaginación de Production renderedAudio/Manifest. Se añade un ejemplo de confirmación con un activo core no vinculado. No se realizaron edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos y divulgación.
- La próxima vez, rastrear los activos que se refiere realmente en Express y Portable DSP y identificar la dependencia necesaria para la operación. La preparación para el lanzamiento de todos los paquetes dependientes, los estándares oficiales y los SDK continúan.

<a id="2026-11-27--m1のunicode-zipパス比較"></a>
## 2026-11-27 — M1 Unicode ZIP Paso Comparado

- Se ha visto el manual de herencia de 5.4.0 fijo "OSTF Project Package 1.1" § 2, Manifest 1.4.0 #/$defs/path, Unicode 15.0.0 CaseFolding y UAX #15.
- A ambos SDK se añade un UTF-8 con 11 bits, un valor de escala de Unicode 15.0.0 y una prueba de NFC, un conflicto de nombre por un cuadro de caso fijo y una prueba de archivos ancestrales. Los nombres del centro y del local son vivos, y el Manifest coincide totalmente.
- Verificó las versiones de datos de Unicode en CPython de la banda y generó los datos comparativos de ambos idiomas en tools/build_unicode_paths.py. Los permisos de Unicode se incluyen en cada SDK. La construcción, la prueba de tipo, la prueba de unidad, el caso de uso y la prueba de conformidad de SDK no se realizaron ni se publicaron.
- La próxima vez se tratará de la declaración de los recursos de las compañías y la dependencia no resolvida, revelando el cierre de la dependencia de los activos. Otros códigos de ZIP, adicionados campos y variables de ZIP64, la verificación completa del compañero, los estándares oficiales y los preparativos para el lanzamiento de SDK están en curso.

<a id="2026-11-27--m1のmanifest構造と補助文書の照合"></a>
## 2026-11-27 — M1 Manifest estructura y documentos de asistencia.

- Fixa 5.4.0 schema/ostf-package-manifest-1.4.schema.json Routes, cada descriptor, allOf, docs/PACKAGE_AND_MIGRATION.md §1–2, ubicación de los documentos auxiliares del manual de herencia, y ver el identificador de la ruta para cada formato auxiliar.
- A ambos SDK se añade un análisis SHA-256 de manifiesto 1.4.0 cerrado, clave obligatoria, tipo arbitrario y activo externo. Los documentos auxiliares de Generation Exchange 1.0/1.1, Efficient Exchange 1.0, Implementation Profile 1.0 y Lite 1.0 se mantienen ininterrumpidos en relación con la función, la declaración y el identificador de la entidad.
- Actualizó el documento D6-111 y SDK, y agregó ejemplos de que los identificadores de formato no coincidían si el hash coincide como caso de confirmación de la creación del autor. La introducción de la dependencia, el edificio, los testes de tipo, las pruebas, la ejecución de los ejemplos, la publicación externa no se realizó. El formato 6.0 y el SDK no están listos para su lanzamiento.
- A continuación, seleccione la definición y la versión de datos de la casilla que se utiliza para la comparación de los pases ZIP de Unicode, y compila ambos SDKs. Los campos adicionales y las pruebas de significado de los compañeros, la dependencia de los activos se detiene.

<a id="2026-11-27--m1のデータディスクリプタとzip64"></a>
## 2026-11-27 — M1 y ZIP64

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` § 1 y `docs/COMPLETE_MANUAL.md` En base a los herederos de "OSTF Project Package 1.1" §2, PKWARE APPNOTE §4.3.9, §4.3.14–16 §4.5.3 se implementó el proceso que se conecta a los discriptores de datos, independientemente de la presencia de firmas en ambos SDK. El directorio central, el CRC, el director de almacenamiento y el director de desarrollo solo se acercan.
- Un solo disco con una longitud fija de ZIP64 registro de terminal, locator, miembros de 0x0001 campo adicional, discriptor de 64 bits añadido. Mantener el límite de los números y la prueba de rango antes de la implantación. Unicode pas, otros campos adicionales, terminales ZIP64 variables y varios discos no están sujetos. Actualizado el D6-111.
- `examples/sdk/author_ostfp_descriptor.py` Añadió pequeños ejemplos de generación de entrada ZIP32 y unidad de miembro ZIP64. Sólo el código, la especificación y la creación de documentos y la confirmación de fuentes. La ejecución de SDK y el caso de generación, la construcción, los testes de tipo, los testes, la verificación de la conformidad y la divulgación no se realizaron.
- La próxima vez, se verá los documentos de campo de objetos cerrados y conocidos de Manifest 1.4.0 en ambos idiomas. A continuación, se trata de la comparación de los pases de Unicode y el cierre de la dependencia de los activos y compañías. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のostfp読込m2の参照検査score投影"></a>
## 2026-11-27 — M1 OSTFP de la lectura, M2 de la prueba de referencia, proyección de puntuación

- La base está estable 5.4.0. `docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` En su herencia "OSTF Project Package 1.1" §2-6 y las reglas de referencia de la canción de Core,`docs/SDK_CONTRACT.md` 2 a 4 y 6 y 8.`schema/ostf-package-manifest-1.4.schema.json`、`schema/ostf-5.4.0.schema.json`、`schema/ostf-production-session-0.7.schema.json` y las compañías actuales.
- A ambos SDK se añade la conexión de miembros del directorio central ZIP32 y el encabezado local, Stored/Deflate, CRC-32, el número de miembros de archivo y el límite de expansión, Manifest 1.4.0 y Core 5.4.0. SHA-256 y el director del activo, para resolver la vinculación exhaustiva con el pasaporte de documento, tipo y ID. Mantener una línea de bytes completa de los ZIP y de cada miembro, revelando documentos ininterrumpidos y activos externos no resueltos.
- Comenzar con M2 y comprobar las referencias a los documentos melodías track y lyrics desde los metadatos de la canción. Como la primera ruta de Converter, se añadió una proyección de puntuación a Core 5.4.0, que deja la lista de antiguos OSTFP y los miembros perdidos. La edición, la conversión de Lite y la transición de la versión anterior no se han implementado.
- En D6-111 se registran las reglas de comparación de Unicode Pass y el alcance de la función ZIP. La implementación actual se limita a un solo disco ZIP32 sin pases ASCII, campos adicionales y discriptores de datos. La versión de SDK y el identificador de formato de los documentos nativos se mantienen.
- El trabajo se realiza únicamente para la lectura de materiales fiables, esquemas y fuentes locales, el código, documentos y ejemplos de uso. La instalación de SDK, la construcción, el tipo de prueba, los ensayos, la ejecución de ejemplos, la verificación del esquema, la interoperabilidad y la ejecución de DSP y AI no se han realizado. GitHub y el paquete no están disponibles.
- La próxima vez, un detector de datos firmado / sin y un pequeño caso fijo de ZIP64 se ajusta a las especificaciones, ampliando el examen topológico de ambos SDK. A continuación, se trata de una estructura Manifest completa, Unicode pas, el significado de la compañía y los requisitos de procesamiento obligatorios, el cierre de recursos. M2 aumentará el control de referencia y tiempo en Core para implementar una edición limitada sin que los hechos viejos sean transferidos. C++/Rust es la prueba de los límites de host y el código real del estudio. La versión oficial del SDK 6.0 no está disponible.

<a id="2026-11-26--m0完了m1の入力検査と原本保存"></a>
## 2026-11-26 — M0 completado, M1 de entrada y registro original.

- `python` y `py` No se puede usar el PowerShell. `Get-FileHash` y `Expand-Archive` Se utilizó. SHA-256 de ZIP fija, largo y 89 archivos desplegados, todos los SHA-256 de largo y número total de archivos `baseline.lock.json` Concordo con él. El ZIP no ha cambiado.
- La base en 5.4.0 es `reference/ostf-5.4.0/` y `docs/SPECIFICATION.md` §1–3、`docs/SDK_CONTRACT.md` 2 a 4 y 8 a 9,`docs/IMPLEMENTATION_PROFILES.md` 3o y 6o,`docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` El heredero de la OSTFP §1–2,`schema/ostf-5.4.0.schema.json` y la ruta. `song/timeline/harmony/lyrics` La definición. El siguiente Manifiesto. `schema/ostf-package-manifest-1.4.schema.json` Ver la referencia.
- A TypeScript y Python se añadió el nombre de la canción Core 5.4.0, el PPQ, el límite de entrada, la prueba de las claves duplicadas, los números y las colecciones obligatorias, los ejemplos de almacenamiento original y la prueba de los header anteriores de OSTFP. El control de entrada para Validator y la base común para la retención de bajas que también se utilizan en el Converter, y la conversión interforma no se ha realizado.
- En D6-110 se planteó el significado de los resultados de la prueba, la determinación de la conformidad, la conservación original y la conversión. La API de SDK, el manual de desarrolladores y los ejemplos de manual de referencia de todo el 5.4. El formato nativo de 6.0 y el identificador de esquema no están confirmados.
- De acuerdo con las instrucciones de inicio, la instalación de SDK, la construcción de tipo de prueba, la ejecución de muestras de prueba, la verificación de esquemas y la ejecución de DSP y AI no se han realizado. El comando Git no se puede utilizar, y este folleto se encuentra directamente debajo de `.git` No se pudo confirmar. No se realizó la divulgación externa.
- A continuación, unir el directorio central de ZIP con el encabezado local y limitar el número de miembros, pasos, formas de compresión y tamaño antes de la implementación. Lea el Manifest 1.4.0, verifica la coherencia entre las declaraciones y los datos reales y luego publica los resultados y los activos. A continuación, se procede a la completa estructura y verificación de referencia de Core y la transformación clara de Lite. C++/Rust se inicia después de verificar el código real y las condiciones de conexión de Studio.

<a id="2026-11-26--starter-010の作成"></a>
## 2026-11-26 — Creación del paquete inicial 0.1.0

<a id="実際に作成したもの"></a>
### Lo que realmente creó.

- 5.4.0 ZIP y datos de identificación de bytes de los archivos de almacenamiento ZIP/89 originales.
- 6.0 de desarrollo del draft, 19 esquemas de herencia y plan de juicio.
- TipScript/Python es un pequeño formato SDK y pruebas de uso para el futuro.
- Reglas de desarrollo de Codex, promptos iniciales y reiniciados, plan de desarrollo gradual.
- herramientas de ayuda para desarrollar los materiales estándar, herramientas de embalaje ZIP para la distribución de fuentes.

<a id="実行の記録"></a>
### El registro de la ejecución.

Leemos los materiales, creamos documentos y fuentes, calculamos la información de identificación de bit de los materiales estándar, realizamos una lista de archivos para la distribución y creamos ZIP. La identidad de los ZIP estándar se basa en la información de identificación de empleo conservada.

No se realizan servicios de instalación, construcción, prueba de tipo, verificación de esquemas, DSP rendering, generación y intercambio de AI de SDK. No hay resultados para implementar la herramienta de implementación de los materiales estándar en el entorno Codex del usuario.

<a id="現在の未完了範囲"></a>
### El alcance actual no completado.

Configuración de formato nativo 6.0, 17 tipos de API de contrato SDK de música, descarga y almacenamiento de SDK de 5.4 Core/OSTFP, conversión mutua, verificación del significado de la música, procesamiento real de DSP y generación, integración en el estudio y publicación remota no están completadas. El procesamiento de la columna de bajos incluido en el formato de SDK no significa que estas funciones sean completadas.

<a id="次に行う具体的な作業"></a>
### Las siguientes tareas concretas.

`prompts/START_CODEX.ja.txt` Prepara el M0 en el punto de partida y implementa la descarga, conservación y escritura de M1 5.4. No comience con la modificación de los nombres en formato o el desarrollo simultáneo de todos los idiomas.

<a id="次の作業記録の書式"></a>
## El siguiente registro de trabajo.

En cada trabajo se añaden las siguientes,`STATUS.json` A continuación, se actualizará la tabla de API.

- El día de trabajo y el objeto de la piedra de mil.
- Versión exacta de los estándares que se refiere.
- Los archivos modificados y el alcance implementado.
- Comando y resultados que se ejecutan (no se ejecutan)
- No existido, no controlado, y en el ámbito de la dependencia ambiental
- En el caso de que se trate de un ejemplo, y en el caso de que sea necesario, el mínimo.
- El mínimo que hay que hacer en la siguiente fase.

No te preocupes por agregar automaticamente las fechas o los resultados de éxito, sino por registrar el contenido real del trabajo.

[Ecualizador paramétrico sin conexión](../sdk/portable-dsp/README.md#parametric-eq-wav) · Se superaron tres pruebas en Windows x64. Los bloques de 37 y 512 fotogramas produjeron archivos idénticos byte a byte.

El fundido de EQ en C++ produjo 192 000 tramas estéreo idénticas con bloques de 37 y 512 en Windows x64. No se probó la reproducción física.

Los retardos estéreo y ping-pong superaron las pruebas de impulso y PCM16 en Windows x64. El error máximo fue de 0,75 unidades PCM16 en ambas versiones de seis segundos.

En Windows x64 se verificaron nueve combinaciones de tempo y figura en PCM. Trece órdenes inválidas no generaron WAV.

En Windows x64, dos versiones con eco de cinta difirieron del cálculo independiente en menos de una unidad PCM16. Sin señal procesada se conservaron las muestras originales.

Tres versiones del coro estéreo en Windows x64 coincidieron con una interpolación independiente con un error inferior a una unidad PCM16. En mono los acordes predeterminados bajaron 0,71 dB respecto al RMS estéreo.

En Windows x64, sin modulación ni realimentación, el flanger anuló 200 Hz y mantuvo la amplitud a 400 Hz. Con ambos signos de realimentación el error fue inferior a una unidad PCM16.

En Windows x64 se comprobó la respuesta fija a 1 kHz y cuatro versiones moduladas. El error RMS frente al cálculo independiente fue inferior a 0,37 unidades PCM16.

En Windows x64 se verificaron el trémolo y la panoramización predeterminados y con corchea con puntillo a 123,456 BPM. La profundidad cero conservó el PCM original.

En Windows x64 se estimaron caídas de 60 dB en 0,58 s y 1,75 s. Se verificaron retardo inicial, amortiguación, anchura y señal original.

En Windows x64 la placa alcanzó −60 dBFS en las 50 ventanas iniciales. Los WAV de sala y auditorio conservaron todos sus bytes.

Se superaron siete pruebas de distorsión y EQ en Windows x64. Las muestras de distorsión coincidieron con el RMS original dentro de 0,001 dB.

En Windows x64 todas las tramas PCM24 estéreo a 44,1 kHz con actualización a 8 kHz coincidieron con el cálculo. Los bloques de 37 y 512 produjeron archivos idénticos.

En Windows x64 el ecualizador dinámico redujo 8,33 dB el tono fuerte de 1 kHz y 0,02 dB el de 250 Hz. Pasaron las 19 pruebas WAV.

En Windows x64 se verificaron la reconstrucción sin compresión, la latencia y el enlace estéreo de tres bandas. Pasaron las 25 pruebas WAV.

La puerta y el expansor sin conexión de Portable DSP superaron 31 pruebas relacionadas en Windows. En gate_demo.py el RMS de las pausas bajó 44,24 y 6,27 dB respectivamente.

De-esser de Portable DSP superó 36 pruebas relacionadas en Windows. La prueba de dos tonos midió −7,07 dB a 6500 Hz y menos de 0,01 dB de cambio a 250 Hz.

Transient Shaper de Portable DSP superó 41 pruebas relacionadas en Windows. En dos versiones de batería, el RMS del ataque subió 4,69 dB y el de la cola bajó 6,47 dB respectivamente.

Ducker de Portable DSP mantuvo una reducción de 12 dB entre notas y recuperó la ganancia unitaria. Pasaron 46 pruebas relacionadas en Windows.

Stereo Imager de Portable DSP superó 52 pruebas relacionadas en Windows. La ganancia lateral fue de −46,15 dB a 60 Hz y +3,52 dB a 2 kHz.

Auto Pan para WAV superó 58 pruebas relacionadas en Windows. La salida a 120 BPM con cuatro negras por ciclo coincidió byte por byte con el ejemplo.

Auto Wah superó 63 pruebas relacionadas en Windows. Invertir el barrido intercambió las respuestas a 400 y 2400 Hz en la prueba de dos tonos.

Ring Modulator superó 69 pruebas relacionadas en Windows. La prueba de 1000 Hz × 250 Hz produjo bandas laterales de 750 y 1250 Hz con amplitud de pico de 0,25 cada una.

En Windows pasaron 12 pruebas de Python de análisis PCM, tono WAV y transposición. Se estimaron 440.108 Hz para un tono de 440 Hz. El siguiente paso es vincular los resultados al audio original antes de reutilizarlos.

Frequency Shifter superó 74 pruebas relacionadas en Windows. El desplazamiento de ±200 Hz conservó la separación de 600 Hz entre dos tonos.

Las 16 pruebas de Python pasaron en Windows. Al silenciar la ventana central del WAV se reutilizaron las dos vecinas y solo se recalculó la central. El resultado coincidió con el análisis sin caché.

Vocoder de 18 bandas superó 79 pruebas relacionadas en Windows. Al cambiar el control de 500 a 2000 Hz se invirtió el tono dominante de salida.

La prueba del espectro C++17 pasó en Windows. El error frente a la DFT directa fue inferior a 4e-12 en las 513 celdas. El ejemplo instalado dio cinco ventanas.

Granular Delay superó 85 pruebas relacionadas en Windows. El retardo fijo conservó todas las muestras PCM y la salida inversa coincidió byte por byte con el ejemplo.

Pasaron las dos pruebas de espectro en Windows. Añadir 750 Hz al ruido sintético elevó su banda de tres celdas en 46.6515 dB. A 3000 Hz el cambio fue cero con cuatro decimales.

Spectral Freeze superó 89 pruebas relacionadas en Windows. A los dos segundos, las amplitudes de 440 y 1230 Hz variaron menos de 0,00003 en la prueba de dos tonos.

Seis pruebas de transcripción WAV pasaron en Windows. El reconocedor japonés local ubicó dos frases sintéticas y no detectó texto en el silencio.

Spectral Delay superó 94 pruebas relacionadas en Windows, incluidas las de Spectral Freeze. Tres tonos simultáneos se separaron 150 ms.

En Windows pasaron 28 pruebas de Python y dos de espectro. Las repeticiones empezaron a 0.15 y 0.90 segundos. El acompañamiento continuo impidió asignar dos líneas.

Shimmer Reverb superó 99 pruebas relacionadas en Windows. Con una entrada de 400 Hz y envío de octava al 100 %, predominó la cola de 800 Hz.

Reverse Reverb superó 104 pruebas relacionadas en Windows. La respuesta al impulso terminó 1200 tramas antes del golpe original a 48 kHz.

Los ocho golpes sintéticos coincidieron con la cuadrícula de 5 ms. Un clic breve se mantuvo como ataque y se excluyó de la letra. Pasaron 23 pruebas de Python en dos ejecuciones en Windows.

Pasaron tres pruebas C++ en Windows. El ejemplo midió una correlación de 0.60. El promedio conservó 750 Hz y canceló 3000 Hz.

Pasaron cuatro pruebas C++ en Windows. Al cesar el tono Side de 3000 Hz, la primera ventana en silencio dio cero, un valor suavizado de 0.148304 y uno retenido de 0.176777.

En Windows pasaron cinco pruebas C++ y cuatro de WAV. Un tono mono de 997 Hz a plena escala dio −3.01026 LUFS. Un seno de 12 kHz a 45 grados dio −3.0103 dBFS de pico de muestra y +0.0447 dBTP tras interpolar.

En Windows pasaron cinco pruebas C++ y cuatro WAV. Las 312 lecturas absolutas de 60 archivos estéreo de EBU Loudness test set v05 © EBU cumplieron los límites evaluados de Tech 3341. Los errores absolutos máximos fueron 0,04645 LU y 0,29540 dB.

Las seis pruebas de Tech 3342 con EBU Loudness test set v05 © EBU cumplieron la tolerancia de ±1 LU. Los dos programas midieron 4,97822 y 15,01113 LU. En Windows pasaron cinco pruebas C++ y cuatro WAV.

La diferencia de sonoridad a corto plazo entre 44,1 y 48 kHz fue inferior a 0,004 LU en cuatro tonos. A 44,1 kHz el seno de 0 dBTP dio +0,0453 dBTP. En Windows pasaron cinco pruebas C++ y seis WAV. Las 40 comparaciones con el programa anterior a 48 kHz dieron JSON idéntico byte a byte.

En Windows pasaron cinco pruebas C++, nueve de WAV e informes y 40 comparaciones exactas a 48 kHz. A 44,1 kHz la diferencia absoluta con FFT 64× fue 0,005879 dB en la grabación CC0 y hasta 0,137762 dB en cinco pulsos.

Portable DSP 08254fd79 superó seis pruebas con la biblioteca C++ instalada en Windows. Ambos efectos sin conexión reprodujeron el mismo PCM en otro proceso. La diferencia con el ejemplo anterior fue de un paso PCM24 como máximo. Sin pruebas en anfitrión en tiempo real.

Portable DSP 2026.12.20-rc.1 se publicó desde 641dae018 tras la aprobación. Se verificaron 350 entradas del ZIP público, siete pruebas en Windows y siete WAV. Coincidieron los planes y resultados anteriores de Hall en ambos sentidos.

Tras la aprobación se publicó Portable DSP 2026.12.20-rc.2 desde c225bfe59. Se verificaron las 353 entradas del ZIP. En Windows coincidieron 13 informes independientes y otros 24 límites de ventana. Con el ZIP público se superó el intervalo en 20 de 81920 llamadas.
