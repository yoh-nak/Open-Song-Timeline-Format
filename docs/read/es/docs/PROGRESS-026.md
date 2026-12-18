<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-026.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)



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

[Todos los registros](PROGRESS.md) · 2501–2600

<a id="linuxで他のosのサイドチェインを再生する"></a>
## Reproducir en Linux proyectos de cadena lateral de otros sistemas

Volver a abrir en el anfitrión CLAP de Linux los OSTFP guardados en macOS y Windows. Adjuntar al informe el registro de verificación de ambas frecuencias.

GitHub Actions reprodujo los OSTFP de macOS y Windows a 44,1 y 48 kHz. Los ocho cambios y el PCM coincidieron en cada reproducción. [Registro de reproducción en Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48020390160/job/147321845126)

<a id="サイドチェイン曲線を3つのosで照合する"></a>
## Comparar curvas de cadena lateral en tres sistemas operativos

La comprobación de distribución compara los cambios guardados y el PCM de salida a 48 kHz y 44,1 kHz.

El PCM coincidió byte por byte a ambas frecuencias en Linux, macOS y Windows. Al volver a abrir en Windows los OSTFP guardados en Linux y macOS, también coincidieron los cambios de parámetros y el PCM. [Comparación en GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48018063449/job/147313874188)

<a id="保存済みサイドチェインの再生証跡を持ち運ぶ"></a>
## Hacer portátiles las pruebas de reproducción de la cadena lateral

Registra el OSTFP, los cambios por fotograma y el PCM de salida para verificarlos en un nuevo proceso CLAP.

<a id="441-khzの素材配置とサイドチェイン曲線を同時に照合する"></a>
## Verificar la colocación nativa y las curvas guardadas a 44,1 kHz

Interpola un detector que empieza entre fotogramas y reprodúcelo con el umbral y la relación guardados en ambos SDK.

<a id="pythonとtypescriptで保存済みのサイドチェイン曲線を照合する"></a>
## Cotejar curvas de cadena lateral guardadas con Python y TypeScript

Vuelve a abrir el mismo OSTFP con ambos SDK y compara valores nativos, posiciones de fotograma y resultados de procesos CLAP separados.

<a id="保存済みのサイドチェイン曲線をclapで再生する"></a>
## Reproducir curvas de cadena lateral guardadas mediante CLAP

Convierte los Source Ticks de umbral y relación del OSTFP en fotogramas y compara el audio CLAP con C++ directo.

<a id="全フレームのサイドチェイン変更を分割して照合する"></a>
## Verificar la automatización de todos los fotogramas al dividir el bloque

Cambia el umbral y la relación en cada fotograma y coteja el bloque de ocho fotogramas y la división en 3, 1 y 4 con la curva directa de C++.

<a id="しきい値とレシオの同時変更をフレーム単位で照合する"></a>
## Comprobar los cambios simultáneos de umbral y relación en el mismo fotograma

Compara los dos eventos CLAP en el mismo fotograma con la curva directa de C++ y mide el tiempo de procesamiento.

<a id="短いブロックでもサイドチェインを比較する"></a>
## Comparar el procesamiento de la cadena lateral con bloques cortos

Permite elegir la frecuencia y el tamaño de bloque y compara los resultados de CLAP y C++ a 44,1 kHz con bloques de 64 fotogramas.

<a id="clap経由とc直接呼び出しのサイドチェインを測る"></a>
## Medir el procesamiento de la cadena lateral en CLAP y C++ directo

Comprueba ambos resultados con las mismas señales y compara el tiempo de procesamiento por bloque.

<a id="python-apiのサンプルリンクを再生成する"></a>
## Regenerar el enlace al ejemplo de la API de Python

Actualiza el enlace a la conversión de Source Tick del ejemplo de mezcla y corrige la comparación de la referencia que falló en la CI de distribución.

<a id="単体zipからportable-dspを組み込む手順を検証する"></a>
## Verificar la integración de Portable DSP desde el ZIP de código independiente

Extrae el ZIP de código, ejecuta sus pruebas de C++ y comprueba los ejemplos con la biblioteca instalada y el host CLAP de referencia opcional. [Compilación y pruebas independientes](../sdk/portable-dsp/README.md#build-and-run)

<a id="準備済みportable-dsp処理のヒープ使用を実測する"></a>
## Medir el uso de memoria dinámica durante el procesamiento preparado de Portable DSP

Mide las asignaciones y liberaciones de C++ durante las llamadas de procesamiento de la prueba independiente. [Compilación y pruebas independientes](../sdk/portable-dsp/README.md#build-and-run)

<a id="mcpのwav照合失敗の原因を識別する"></a>
## Identificar los motivos de fallo de la verificación WAV por MCP

Devuelve a las aplicaciones externas un motivo legible por máquinas cuando el WAV o el informe no supera la verificación. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="mcpで複数の書き出し結果を選んで照合する"></a>
## Seleccionar y verificar varias exportaciones mediante MCP

Permite que el cliente elija por un identificador uno de los pares de WAV e informe registrados al inicio. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="mcpから指定済みのwavと計測レポートを照合する"></a>
## Cotejar un WAV y su informe de medición a través de MCP

Usa una herramienta MCP de solo lectura para verificar los dos archivos que el operador elige al inicio. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="外部アプリからwav照合の入出力を照会する"></a>
## Consultar entradas y resultados de la verificación WAV desde una aplicación externa

Publica el orden de los argumentos y los esquemas JSON de entrada y salida antes de abrir los archivos. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="wavと計測レポートのコピーを照合する"></a>
## Cotejar una copia del WAV con su informe de medición

Comprueba el WAV y vuelve a contar los fotogramas PCM dentro y fuera de los intervalos del informe sin abrir el proyecto de origen. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="pcmの計測結果をwavのバイト列に紐付ける"></a>
## Vincular la medición de PCM con los bytes del WAV

Registra el SHA-256 y el tamaño antes de publicar el WAV terminado para poder cotejar una copia con el informe de medición. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="経路の到達可能区間と実際のpcmを照合する"></a>
## Comparar el PCM medido con los intervalos en los que puede llegar señal

Une los intervalos solapados de la ruta seleccionada y cuenta los fotogramas PCM exportados que contienen señal dentro y fuera de esos intervalos. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="wavを書きながらpcmピークと無音フレームを測る"></a>
## Medir picos PCM y fotogramas silenciosos al exportar el WAV

El PCM cuantizado exportado proporciona los picos por canal, el recuento de fotogramas con todos los canales en cero y los límites de señal no nula. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="経路ごとにクリップの信号が届き得る区間を確認する"></a>
## Consultar los intervalos de contribución por ruta

La escucha combina la colocación de clips, el silencio a lo largo de la ruta y la activación de envíos para mostrar cuándo puede llegar la señal al punto seleccionado. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="試聴前にミュートとセンド無効の区間を確認する"></a>
## Consultar silencio y envíos desactivados antes de escuchar

Los intervalos de silencio de pista, bus y máster y los de envíos desactivados pueden consultarse por separado en la misma cuadrícula que los clips. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="事前検証でクリップの配置とwavの読み取り範囲を確認する"></a>
## Consultar la colocación y la lectura del WAV antes de exportar

El informe muestra por pista dónde se colocan los clips, qué fotogramas del WAV se leen, la posición fraccionaria y los intervalos sin cobertura antes de mezclar. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="書き出す区間とミックスを事前に検証する"></a>
## Validar el intervalo y la mezcla antes de exportar

La preparación coincide con la escucha e informa en JSON de los fotogramas previstos y los dispositivos de ganancia inicializados. Comprueba los recortes PCM y las rutas antes de exportar el WAV. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="試聴前に保存済みのミキサー経路を確認する"></a>
## Consultar las rutas guardadas antes de la escucha

La inspección lee como JSON los destinos, envíos, pistas de ganancia y rutas seleccionables hacia el máster. Los clips y las posiciones de muestras se comprueban en la exportación. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="production-sessionのミックスをライブラリなしで書き出す"></a>
## Exportar la mezcla de una Production Session sin biblioteca

Cuando las rutas seleccionadas no tienen dispositivos, la escucha exporta un WAV con los ajustes de clip y mezclador guardados sin cargar una biblioteca Portable DSP. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="デバイスのないトラックをミックスに加える"></a>
## Incluir una pista sin dispositivos en la mezcla

La escucha aplica los niveles de clip guardados, los fundidos, el fader y las rutas. Puede combinarse con pistas que usan dispositivos a la frecuencia del WAV original. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="マスターでトラックの直接出力とバス出力を合わせる"></a>
## Sumar las salidas de pista y de bus en el máster

Selecciona la ruta directa guardada al máster y suma la señal posfader de la pista con las salidas de bus. La suma pasa por el dispositivo y fader del máster. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="合算したバス出力にマスターの保存済みデバイスを適用する"></a>
## Aplicar un dispositivo máster a las salidas de bus sumadas

Suma las señales que llegan al máster, aplica el dispositivo de ganancia Portable DSP guardado y después el fader, balance y silencio. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="子バスの出力を親バスで受けて試聴する"></a>
## Escuchar un bus hijo a través del padre

La escucha sigue las salidas guardadas y suma la salida del bus hijo con la entrada local del padre. El dispositivo y fader del padre procesan la suma antes del máster. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="複数のバスを一つのマスターで試聴する"></a>
## Escuchar varios buses en un máster

Cada bus aplica su dispositivo y fader guardados. Las señales se alinean y suman antes de aplicar los controles de máster. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="選んだバスをマスター出力で試聴する"></a>
## Escuchar el bus seleccionado en la salida máster

La escucha sigue la salida directa del bus y exporta un WAV aplicando el nivel, balance estéreo y silencio del máster. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="バスで直接出力とセンドを合算する"></a>
## Sumar las salidas directas y los envíos en el bus

La escucha comprueba el destino de salida directa guardado y combina la señal posfader con los envíos en la misma entrada de bus. Las dos rutas de una pista usan un solo procesador de ganancia. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="センドの合算に保存済みバスデバイスを適用する"></a>
## Aplicar el dispositivo de bus guardado a la suma de envíos

La escucha suma los envíos al mismo bus en coma flotante y aplica la ganancia Portable DSP guardada. El WAV puede capturar la señal antes o después del fader del bus. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="合算したセンドをバスのフェーダー後で試聴する"></a>
## Escuchar los envíos sumados después del fader del bus

Se puede aplicar la automatización guardada de nivel, balance estéreo y silencio a la suma de envíos. En Windows se comprobaron 4.275 fotogramas a través de un cambio de tempo y se confirmó que la entrada del bus seguía siendo audible con el bus silenciado. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="複数トラックのセンドを同じバス入力で合わせる"></a>
## Combinar envíos de varias pistas en una entrada de bus

Se alinearon dos pistas con dispositivos de ganancia independientes en los fotogramas del Score y se sumaron antes de convertir a PCM24. Un cálculo independiente comprobó 4275 fotogramas, incluida la reproducción de la segunda pista a través del límite de un bloque de procesamiento.

<a id="同じバスに入るトラックのセンドを合算する"></a>
## Sumar los envíos de una pista hacia el mismo bus

Se sumaron los envíos prefader y posfader en la misma entrada de bus, con contribución cero del envío desactivado. Un cálculo independiente cubrió 375 fotogramas durante el cambio de tempo. La selección de 225 fotogramas coincidió con la exportación completa dentro de una unidad PCM24.

<a id="保存済みセンドをバスの入力で試聴する"></a>
## Escuchar un envío guardado en la entrada del bus

Se exportó la señal que entra en el bus usando la toma prefader o posfader y la ganancia guardada del envío. Se comprobaron el silencio de origen, la activación y la ganancia del envío durante un cambio de tempo. La salida directa coincidió con la del proyecto sin envíos.

<a id="トラックの音量パンミュートのオートメーションを試聴する"></a>
## Escuchar la automatización de ganancia, panoramización y silencio

Se compararon ambas tomas con un cálculo independiente en 375 fotogramas que incluyen un cambio de tempo. La toma posfader siguió la ganancia, la panoramización y el silencio guardados, y la toma prefader conservó la salida del dispositivo en el mismo intervalo.

<a id="保存済みのフェーダー音量とパンを反映して試聴する"></a>
## Escuchar el fader y la panoramización guardados

Se aplicaron el fader y la panoramización guardados después del dispositivo de pista. Las muestras que superan el límite PCM en la etapa prefader se mantienen en coma flotante hasta exportar el WAV.

<a id="同じオーディオトラックのクリップを重ねて試聴する"></a>
## Escuchar varios clips juntos en una pista de audio

Se sumaron en coma flotante los clips nativos antes de aplicar la ganancia del dispositivo y exportar a PCM24. Se compararon los 2250 fotogramas, incluidos el solapamiento y un hueco de 375 fotogramas, con un cálculo independiente. La selección de 750 fotogramas coincidió con la sección correspondiente de la renderización completa.

<a id="ネイティブクリップを先に来る終点まで書き出す"></a>
## Exportar el clip nativo hasta su primer extremo

Se exportaron 696 fotogramas cuando la línea de tiempo terminó antes y 750 cuando el recorte terminó primero. Ambos se comprobaron mediante un cálculo independiente. Una selección que cruzaba el límite de la fuente se detuvo en el mismo fotograma.

<a id="録音クリップの区間書き出しで元のフェードを維持する"></a>
## Conservar los fundidos al exportar parte de un clip

Los fundidos guardados se aplicaron antes del dispositivo a partir de los Ticks del clip original. Un cálculo independiente cubrió los 375 fotogramas que incluyen el cambio de tempo. La exportación parcial de 225 fotogramas empezó y terminó dentro de los fundidos y coincidió con el mismo intervalo de la renderización completa.

<a id="録音クリップのゲインをデバイスの前に適用する"></a>
## Aplicar la ganancia del clip antes del dispositivo de pista

Se aplicaron los +6,02 dB guardados del clip antes del dispositivo de pista. Las muestras fuera del rango PCM se mantuvieron en coma flotante hasta la conversión a WAV. La selección de 225 fotogramas coincidió con la sección correspondiente de la renderización completa.

<a id="録音クリップの一部をtickで指定して書き出す"></a>
## Exportar una parte de un clip grabado por Tick

Se exportaron 225 fotogramas que abarcan un cambio de tempo y 86 fotogramas que terminan en el límite del clip. Ambos resultados coincidieron con las secciones correspondientes del WAV procesado completo.

<a id="録音クリップのゲインをテンポ変更の前後で照合する"></a>
## Verificar la ganancia de un clip grabado al cambiar el tempo

Se verificaron los dos canales de 375 fotogramas de un clip grabado que pasa de 112 BPM a 140 BPM. Se calculó la ganancia de forma independiente a partir de los Ticks del Score. La diferencia máxima fue de 0,5 unidades PCM.

<a id="小数フレームに置いた録音クリップを試聴する"></a>
## Escuchar una grabación colocada en un fotograma fraccionario

La salida comienza en el fotograma 429 de la canción e interpola la grabación 3/7 de fotograma después del inicio del recorte. Al final mantiene la última muestra del recorte y evalúa la ganancia en la misma línea de tiempo.

<a id="録音クリップに保存済みゲインを適用する"></a>
## Aplicar la ganancia guardada a un clip grabado

El ejemplo recortó 750 fotogramas de una grabación del OSTFP y aplicó la ganancia guardada de la pista a la que pertenece el clip. Programó el cambio según la posición del clip en la canción y usó por separado el desplazamiento en el WAV original.

<a id="保存済みゲインの処理前後を同じ演奏で測る"></a>
## Medir la misma interpretación antes y después de aplicar la ganancia guardada

Se midieron los picos y el RMS de la misma pista principal de 90 000 fotogramas antes y después de aplicar su curva de ganancia. El gráfico de ventanas de 6000 fotogramas indica las posiciones del Score y de los eventos usados en el procesamiento.

<a id="保存済みゲインを対象トラックの試聴に適用する"></a>
## Aplicar la ganancia guardada a la pista seleccionada

El ejemplo aplica la curva de ganancia guardada en el OSTFP solo a la pista que contiene el dispositivo. También renderiza el mismo fragmento en seco y muestra el plan de ganancia sin crear un WAV.

<a id="ゲイン計画の処理前後を音声と実測図で比較する"></a>
## El acorde estéreo de un segundo muestra los pasos y las rampas en dos WAV y una comparación de picos y RMS medidos. Distintos tamaños de bloque producen la misma comparación. Las rampas interrumpidas no muestran la marca de objetivo alcanzado.

Comparar el antes y el después de un plan de ganancia con audio y mediciones

<a id="保存済みゲイン計画を単体ツールでwavに適用する"></a>
## Aplicar un plan de ganancia guardado a un WAV con la herramienta independiente

La herramienta independiente aplicó pasos y rampas por trama de entrada a WAV PCM16 y PCM24. También guardó como WAV el plan de 268 tramas de un OSTFP sin leer el OSTFP original.

<a id="線形ゲインの途中から始める試聴を照合する"></a>
## El fragmento de Source Tick 3 a 9 empieza en la trama absoluta 1125/7. La ganancia inicial y los valores tras el cambio de tempo se compararon con un cálculo independiente desde ese origen fraccionario a lo largo de 268 tramas. Redondear el origen primero dio valores distintos.

Comparar una audición que comienza en medio de una rampa de ganancia

<a id="テンポ変更をまたぐ線形ゲインをportable-dspで再生する"></a>
## El anfitrión divide la interpolación por Source Tick en los cambios de tempo y puntos de automatización y la convierte en rampas por trama de audio. En Windows se compararon 514 tramas estéreo con un cálculo independiente. El error máximo por muestra fue de aproximadamente 3,0×10⁻⁸ y la salida coincidió con tres tamaños de bloque.

Reproducir una rampa de ganancia lineal a través de un cambio de tempo con Portable DSP

<a id="保存済みのゲインレーンをportable-dspの処理に渡す"></a>
## El documento Production y el grafo DSP de OSTFP dan una ganancia inicial de 0,25 y cambios en las tramas 54 y 375. En Windows, el procesador de ganancia independiente en C produjo las mismas 482 tramas estéreo con tres tamaños de bloque.

Aplicar una pista de ganancia guardada con Portable DSP

<a id="フレーム途中から始まる抜粋のカットオフ位置を照合する"></a>
## Comparar los cortes cuando un fragmento empieza entre tramas

Al restar el inicio de 5/8 de trama antes de redondear, los cortes quedan en las tramas 0, 2 y 8. El resultado coincide con un WAV procesado en esas posiciones explícitas y difiere del WAV obtenido al redondear primero las posiciones absolutas.

<a id="カットオフ変更を音声フレームへ丸める境界を確認する"></a>
## Comprobar los cambios de corte en los límites de redondeo

Las posiciones 2,5 y 7,5 se redondean a las tramas pares 2 y 8. Si distintos Source Ticks caen en la misma trama o un cambio se redondea al final del WAV, el cliente informa de la posición y rechaza la exportación antes de renderizar.

<a id="試聴wavの保存先が処理中に競合しても先着ファイルを保持する"></a>
## La prueba crea otro WAV en el destino después del filtrado y justo antes de publicar la salida. La exportación informa del fallo, conserva el primer WAV byte por byte y elimina los archivos temporales.

Conservar el primer WAV publicado si hay un conflicto al exportar una audición

<a id="ローパスのカットオフ変更への対応を試聴前に確認する"></a>
## Consultar el soporte de planes de cortes antes de renderizar la audición

Una biblioteca Portable DSP anterior rechaza la exportación filtrada y su descripción antes de renderizar si se piden cambios del corte. Con esa misma biblioteca se puede guardar una audición WAV normal sin aplicar el paso bajo.

<a id="スコアで指定したローパス処理をwavに保存する"></a>
## Guardar en WAV una audición con el paso bajo programado en la partitura

El mismo plan de medición permite guardar la audición filtrada en un WAV PCM16 o PCM24 nuevo. El cliente puede describir el plan antes de renderizar y protege cualquier WAV que exista en el destino.

<a id="テンポ変更を挟むカットオフの適用位置を照合する"></a>
## La audición ajusta el corte del paso bajo en tres posiciones en torno a un cambio de 120 a 90 BPM. Las mediciones del plan en ticks coinciden con las del plan en tramas de audio en 90 ventanas. Retrasar cada ajuste una trama cambia el RMS cerca del cambio de tempo.

Comparar la posición de los cortes alrededor de un cambio de tempo

<a id="スコア上のカットオフ変更を試聴の計測図に重ねる"></a>
## Mostrar los cambios de corte de la partitura en el gráfico de audición

El mapa de tempo convierte los cambios de corte de Source Tick a tramas de audio del fragmento. El gráfico comparativo de picos y RMS muestra que la entrada en 6/8 y el corte coinciden en la misma trama.

<a id="wavのカットオフ変更前後を実測して図にする"></a>
## Dibujar el efecto medido de los cambios de corte de un WAV

En Windows, bloques de 257 y 4096 tramas para el mismo WAV estéreo produjeron el mismo gráfico de pico y RMS. El tono de 200 Hz conserva casi su nivel inicial, mientras que el de 8 kHz se atenúa al bajar el corte.

<a id="wavのカットオフ変更をjsonでまとめて指定する"></a>
## Programar cambios de corte de WAV en JSON

Los cambios siguen el orden de las tramas de entrada. El historial del filtro continúa con tres cambios en un bloque y la CLI y MCP local producen el mismo WAV.

<a id="wavの指定フレームでローパスのカットオフを変更する"></a>
## Cambiar el corte del filtro paso bajo en una trama WAV

La CLI y MCP local produjeron el mismo WAV con distintos tamaños de bloque al cambiar el corte. Un cambio en el límite final o después de la entrada no publica el destino.

<a id="cとpythonの単体アプリからローパスのカットオフを変更する"></a>
## Cambiar el corte del filtro paso bajo desde aplicaciones C y Python

La función opcional de la ABI 1 de C conserva el historial del filtro al cambiar el corte. Las bibliotecas anteriores siguen admitiendo el filtrado con corte fijo.

<a id="リージョンのゲイン変換を含むサイドチェーン試験を照合する"></a>
## Comparar muestras de sidechain con ganancia interpolada de región

Las versiones de Node.js y Python de la CI de distribución reproducen la diferencia al aplicar la ganancia de una región ajustada antes del FIR. La prueba aplica la tolerancia existente a la conversión de dB a amplitud y conserva la comparación exacta de los resúmenes, los bytes guardados y deshacer.

<a id="cのローパスで履歴を保ったままカットオフを変更する"></a>
## Cambiar el corte de un filtro paso bajo en C++ conservando el historial

La misma instancia cambió de 12 kHz a 6 kHz en un límite de muestra. La respuesta anterior continuó tras el cambio y la salida entrelazada coincidió con la planar.

<a id="拍子変更後の試聴を波形svgで表示する"></a>
## Dibujar la forma de onda SVG tras un cambio de compás

El inspector WAV actual midió el audio estéreo en 13 ventanas. El SVG tiene dos paneles de canal y marca el 6/8 en la trama 0 y el límite del fragmento en la trama 308 571.

<a id="拍子変更後に作曲した4小節をportable-dspで試聴する"></a>
## El renderizado directo del Core y el renderizado local por MCP desde OSTFP produjeron el mismo WAV estéreo PCM24 de 308 571 tramas a 48 kHz. El compás de 6/8 empieza en el marcador de la trama 0.

Escuchar con Portable DSP cuatro compases generados tras un cambio de compás

<a id="44のイントロに続く68の4小節を作曲する"></a>
## Componer cuatro compases de 6/8 tras una introducción en 4/4

Ambos SDK generaron acordes, melodía, bajo y batería para cuatro compases de 6/8 desde el Source Tick 1920. Los resultados en Core y OSTFP coincidieron y conservaron los compases del resto de la canción, la nota inicial, las rutas de mezcla de OSTFP y el adjunto.

<a id="拍子が変わる曲の同じ小節に3パートを生成する"></a>
## Generar tres partes en un compás de una canción con cambios de compás

Tras una introducción en 4/4, dos notas de melodía, dos de bajo y ocho golpes de batería se alinean en el Source Tick 1920 de un compás de 6/8. El mapa de compases se conserva al guardar y reabrir Core y OSTFP. Los generadores rechazan un inicio fuera de la cuadrícula o un cambio dentro del compás.

<a id="拍子が変わる曲の中でharmonyを4小節生成する"></a>
## Generar cuatro compases de Harmony en una canción con cambios de compás

Harmony acepta cuatro compases completos en un mismo compás compatible aunque la canción cambie antes o después. El ejemplo de 6/8 después de una introducción en 4/4 verifica cuatro acordes y comprueba que el acorde inicial y los cambios de compás se conservan al reabrir Core y OSTFP.

<a id="ostf-toolsのsqliteチェックポイントを証跡から再検証する"></a>
## Verificar los puntos de control SQLite de OSTF Tools desde los archivos conservados

La referencia SQLite conserva la base cerrada y comprueba la revisión, los bytes del proyecto guardado y la conservación del segundo proyecto. Linux y macOS verifican sus archivos antes de publicarlos. Otro trabajo de Linux también comprueba ambos.

<a id="ostf-toolsの標準入出力試験をsqliteの保存処理につなぐ"></a>
## Conectar las pruebas de OSTF Tools por entrada y salida estándar a SQLite

El anfitrión de referencia de Python puede usar SQLite por la vía de entrada y salida estándar. La vista previa lee la revisión y los bytes guardados. Al aplicar o deshacer solo se reemplaza el punto de control en la revisión esperada. La exportación final Core u OSTFP se compara con el anfitrión de JavaScript.

<a id="標準入出力の編集試験で古いundoによる上書きを防ぐ"></a>
## Impedir que un Deshacer obsoleto sobrescriba un cambio más nuevo en la prueba portable

La prueba portable guarda otro cambio tras guardar y reabrir la edición original. Comprueba que un Deshacer obsoleto conserva el proyecto más reciente y el recuento de Deshacer en Core y OSTFP. El artefacto de CI de Linux del adaptador externo volvió a verificar los 52 casos previos en Windows.

<a id="外部ホストでもostf-toolsの標準入出力試験を実行する"></a>
## Ejecutar las pruebas de OSTF Tools por entrada y salida estándar con un anfitrión externo

Un adaptador externo puede invocar la herramienta de prueba por entrada y salida estándar. El verificador ejecuta el anfitrión de referencia independiente de Python como adaptador externo y lo compara con JavaScript. El artefacto anterior de Linux pasó la comprobación de huella y la revisión sin conexión de 52 casos en Windows.

<a id="ostf-toolsの編集試験をlinuxとmacosのciに追加する"></a>
## Añadir pruebas de OSTF Tools en Linux y macOS a la CI

Los anfitriones de referencia JavaScript y Python usan entrada y salida estándar para comprobar la cancelación de vistas previas, la aplicación, el guardado, la reapertura y Deshacer. Un trabajo independiente en Linux vuelve a comprobar la evidencia conservada por Linux y macOS sin iniciar los anfitriones.

<a id="ostf-toolsのプレビューから適用と再読込までを照合する"></a>
## Comprobar OSTF Tools desde la vista previa hasta aplicar y reabrir

Se registran el candidato, el estado guardado y la profundidad de Deshacer antes de aplicar. Se compara la edición de la vista previa con la partitura guardada y reabierta. Una sola acción de Deshacer debe restaurar el estado original en Core y OSTFP.

<a id="ostf-toolsのプレビューを取り消しても保存状態が変わらないことを確認する"></a>
## Verificar que cancelar la vista previa de OSTF Tools conserva el proyecto guardado

Los casos opcionales de vista previa comparan el candidato válido, el proyecto persistido durante la vista previa y la exportación tras cancelar, y comprueban que el recuento de Deshacer se mantiene. Los archivos conservados permiten repetir la verificación sin conexión.

<a id="ostf-toolsの編集要求と提案を元のスコアから照合する"></a>
## Comprobar las solicitudes y propuestas de OSTF Tools con la partitura original

Los controles en vivo y sin conexión comprueban las solicitudes y propuestas esperadas a partir de la partitura original, la selección y el caso. Detectan errores idénticos de ambos anfitriones aunque coincidan las huellas del informe.

<a id="ostf-toolsの編集プロファイル試験を保存後に再検証する"></a>
## Volver a verificar el perfil de edición de OSTF Tools desde archivos guardados

La prueba con dos anfitriones puede conservar las solicitudes y propuestas reales, los proyectos guardados, las partituras reabiertas y las exportaciones finales tras Deshacer. Los archivos y el informe permiten comprobar la edición y el estado final sin reiniciar los anfitriones.

<a id="nativeリージョンの波形を途中から読み出す"></a>
## Leer la forma de onda de una región nativa desde una posición de búsqueda

La prueba lee 110 cuadros PCM16 estéreo reales con un Plan a 48 kHz y un WAV a 44,1 kHz. Compara una lectura continua con bloques fuera de orden y comprueba el silencio tras el final del recorte y la reanudación en la Visit repetida.

<a id="planの出力フレームからnativeリージョンの素材位置を求める"></a>
## Obtener la posición del audio nativo desde cuadros de salida del Plan

Las regiones nativas también aceptan las fracciones exactas de Source Tick del Plan. Ambos SDK incluyen pruebas de cambios de tempo, repetición de Visit y final del recorte, con salida a 48 kHz y un recurso a 44,1 kHz.

<a id="planの正確なsource-tickをfitリージョンへ渡す"></a>
## Pasar Source Ticks exactos del Plan a regiones fit

La fracción del Plan pasa directamente al cálculo de cuadros de origen de la región fit sin conversión a coma flotante. Ambas pruebas comparan una fracción derivada de un BPM decimal y 110 lecturas de audio que incluyen una repetición. La referencia de la API documenta el formato y el límite de precisión.

<a id="小数bpmとvisitの保存順を検証する"></a>
## Verificar BPM decimal y el orden guardado de Visit

La prueba compara dos Scores con valores de BPM 96.100000000000001 y 96.1 y confirma que los fotogramas de salida se corresponden con fracciones exactas distintas. Invertir la lista JSON de Visit conserva el resultado si los ordinales se mantienen. JavaScript y Python en Windows verifican un OSTFP sin documento Production.

<a id="有限planの出力フレームから元のsource-tickを取得する"></a>
## Leer los Source Ticks originales de los fotogramas de salida de un Plan finito

La nueva API convierte la posición de una muestra de salida en el Source Tick original fraccionario de un Plan finito con cambios de tempo y saltos de Visit. A 48 kHz, el fotograma 55 justo después de la repetición corresponde al Source Tick 1/75. JavaScript y Python en Windows verificaron los límites y la lectura de origen de 110 fotogramas.

<a id="小数のsource-tickをまとめて素材フレームに変換する"></a>
## Convertir Source Ticks fraccionarios en fotogramas de origen por lotes

Lea en un solo lote las posiciones de origen de una región fit combinando Source Ticks enteros y fraccionarios. La API resuelve la región una sola vez y devuelve fracciones reducidas en el orden de entrada. JavaScript y Python en Windows verificaron fracciones equivalentes, el rechazo por rango o presupuesto y las posiciones leídas para 110 fotogramas de salida.

<a id="fitリージョンの素材フレーム位置を分数で取得する"></a>
## Leer las posiciones de origen de regiones fit como fracciones

La API lee sin redondear el fotograma de origen de un Source Tick. Con 62 fotogramas desde el fotograma 5 ajustados a 3 Ticks, la posición un Tick después del inicio es 77/3. JavaScript y Python en Windows verificaron ambas políticas de tono, los límites de la región, el modo de reproducción no compatible y los diagnósticos de búsqueda y límite de trabajo.

<a id="重なったaudio-regionの片方だけをミュートする"></a>
## Silenciar una de dos regiones de audio superpuestas

La prueba superpone regiones nativa y fit en la misma pista que alimenta el detector y silencia solo la región fit. La región nativa sigue alimentando al detector y el FIR compartido conserva la muestra anterior de fit durante un fotograma. JavaScript y Python en Windows compararon 110 fotogramas estéreo y verificaron la repetición, el borrado de la selección de Visit, el guardado y la acción de deshacer.

<a id="検出経路のfit-audio-regionでゲインを保持する"></a>
## Conservar la ganancia de una región fit en la ruta del detector

Los hosts de referencia asignan cada posición original del tema al intervalo de audio elegido en una región ajustada a la duración de la canción. Aplican ganancia lineal con followRate, donde el tono sigue la velocidad de reproducción. JavaScript y Python en Windows compararon 110 fotogramas a 48 kHz y comprobaron el borrado de la selección de Visit, el guardado y la acción de deshacer.

<a id="検出ポートへ直結するaudio-regionの線形ゲインを検証する"></a>
## Verificar la ganancia lineal de una región conectada directamente al detector

Los hosts calculan la ganancia de la región para cada fotograma a partir de la posición original y la aplican a la entrada del FIR. Aplicar la misma ganancia después del efecto da una señal diferente. JavaScript y Python en Windows compararon 110 fotogramas a 48 kHz y verificaron la repetición, el final de la región, el borrado de la selección de Visit de otra pista, el guardado y la acción de deshacer.

<a id="検出経路にある通常audio-regionのオートメーションを保持する"></a>
## Conservar la automatización de regiones de audio ordinarias en la ruta del detector

Al cambiar la selección de Visit de otra pista, la ganancia y el silencio de una región de audio ajena al Comp siguen aplicándose al mismo audio y en los mismos Source Ticks. JavaScript y Python en Windows compararon 110 fotogramas a 48 kHz y verificaron la repetición, el final de la región, el guardado y la acción de deshacer.

<a id="sendの有効化と送信元のミュートが同時に起きる場合を検証する"></a>
## Verificar la activación simultánea del envío y el silencio de su origen

Cuando un envío se activa en el mismo Source Tick en que se silencia su origen, no aporta señal al bus detector hasta que se levanta el silencio. Las otras entradas permanecen. JavaScript y Python en Windows compararon 110 fotogramas a 48 kHz y comprobaron el borrado de la selección de Visit, el guardado y la acción de deshacer.

<a id="連続したvisit内でミュートが効くフレームを照合する"></a>
## Comprobar en qué fotogramas se aplica el silencio dentro de una Visit continua

La prueba compara un punto de silencio dentro de un segmento continuo a 48 kHz con entradas directas al detector y por bus. El silencio empieza en el fotograma 24, numerado desde cero, se levanta en el 55 al comenzar la repetición y vuelve en el 79. JavaScript y Python en Windows compararon 110 fotogramas y comprobaron el guardado y la acción de deshacer.

<a id="検出経路のaudio-trackミュートをvisit編集で保持する"></a>
## Conservar el silencio de una pista de audio de la ruta detectora al editar una Visit

Al entrar en vigor el silencio escalonado en una pista de audio, la salida ordinaria y el envío dejan de aportar al bus detector. Una conexión directa sigue su política de silencio. JavaScript y Python en Windows compararon 110 fotogramas y comprobaron el borrado de la selección de Visit, el guardado y la acción de deshacer.

<a id="上流busのミュートと別トラックの検出信号を照合する"></a>
## Comprobar el silencio del bus anterior y una señal de detección independiente

Aunque el bus detector ignore su propio silencio para la clave, silenciar el bus anterior solo detiene esa ruta. Se conserva la señal de la pista independiente y la señal del bus anterior vuelve al inicio de la repetición. JavaScript y Python en Windows compararon 110 fotogramas y comprobaron el guardado y la acción de deshacer.

<a id="検出用busのミュートをvisit編集で保持する"></a>
## Conservar el silencio del bus detector al editar una Visit

El silencio escalonado se evalúa en la posición original de la canción. La salida del bus sigue el silencio y la señal de detección se detiene cuando `followMute: true` está activado. Al repetir el intervalo se vuelve a evaluar el valor guardado en su inicio. Los hosts de referencia JavaScript y Python en Windows compararon 110 fotogramas y comprobaron el guardado y la acción de deshacer.

<a id="ステレオトラックからモノラルbusへの経路をvisit編集で保持する"></a>
## Conservar una pista estéreo conectada a un bus mono al editar una Visit

Se dirigieron una pista estéreo y otra mono a un bus detector mono. Los hosts JavaScript y Python en Windows cotejaron 110 fotogramas del mismo OSTFP por promedio de canales y mezcla descendente de potencia constante. Guardar y deshacer preservaron los canales y la ruta. Se rechazó una conexión estéreo directa al puerto detector mono.
