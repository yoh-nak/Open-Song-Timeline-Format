<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-028.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-028.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-028.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-028.md)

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

[Todos los registros](PROGRESS.md) · 2701–2800

<a id="clap削除後のostfpをvst3だけで再読込"></a>
## Reabrir el OSTFP solo con VST3 tras retirar CLAP

Un proceso independiente de Windows recibió solo las rutas de prueba de VST3 y abrió el OSTFP después de retirar CLAP. Restauró la ganancia del 50% de VST3 y la salida mono sin avanzar la revisión guardada. El recurso de estado de CLAP conservó sus bytes originales. Undo en la conexión MCP original restauró el OSTFP exacto. Los cambios son locales.

<a id="エフェクト削除とundoを保存前後でキャンセル"></a>
## Cancelar la retirada de un efecto y Undo antes o después de guardar

La prueba MCP de Windows canceló la retirada de CLAP y Undo justo antes y después de guardar. En ambos modos DELETE y WAL de SQLite, cancelar antes de guardar conservó el archivo y la cadena. Tras guardar, fue posible recuperar el resultado original sin repetir la edición. Undo restauró el OSTFP y el estado nativo originales. El siguiente paso es abrir el proyecto guardado en otro host sin el plug-in retirado. Los cambios son locales.

<a id="パイプとmcpから削除undoを再送"></a>
## Reenviar la retirada de un efecto y Undo por el canal y MCP

El host de referencia de Windows probó la retirada y Undo de un CLAP existente por el canal y desde un proceso MCP separado. Reenviar la solicitud devolvió el resultado original. Se rechazó una propuesta distinta con el mismo ID. Otra conexión y una conexión con permisos revocados no pudieron leer el resultado. Undo restauró el OSTFP byte por byte. El siguiente paso es la cancelación de MCP antes y después de guardar. Los cambios son locales.

<a id="承認したエフェクト削除を参考ホストに反映"></a>
## Aplicar una retirada de efecto aprobada en el host de referencia

El host de referencia en Python para Windows retiró el CLAP aprobado de la cadena guardada y del catálogo activo. Revocar el permiso antes de guardar impidió la retirada. Undo desde la conexión original restauró el mismo ID y estado. La retirada y Undo avanzaron Project Sync una revisión cada uno, y Undo restauró el OSTFP exacto. Se verificó la vista previa por el canal y MCP. El siguiente paso es conectar las escrituras y recuperar resultados al reintentar. Los cambios son locales.

<a id="既存エフェクトをostfpから外しundoで復元"></a>
## Retirar un efecto existente de OSTFP y restaurarlo con Undo

El adaptador de guardado de referencia en Windows retiró un CLAP sin dependencias de la ranura y la lista de dispositivos. Conservó los archivos de estado nativo y sus registros en el Manifest. El guardado volvió a comprobar las referencias y conservó la automatización y la cadena lateral de VST3. Las pruebas verificaron una respuesta de guardado perdida, un guardado concurrente y la restauración exacta de OSTFP con Undo. El siguiente paso es conectar la confirmación del host y la gestión de instancias activas. El lanzamiento formal sigue en pausa.

<a id="既存エフェクトの削除前に参照を検査"></a>
## Comprobar las referencias antes de eliminar un efecto existente

El host de referencia de Windows informó que la automatización y una cadena lateral deshabilitada dirigida a VST3 impedían eliminarlo. Presentó el orden restante para un CLAP sin esas referencias. Rechazó una cadena con dispositivos ocultos, un orden obsoleto y una revisión superada por otra conexión. La vista previa conservó el OSTFP y el estado nativo. El siguiente paso es implementar el guardado condicional y Undo para un efecto sin dependencias. El lanzamiento formal sigue en pausa.

<a id="エフェクト挿入の前後とundo後のpcmを比較"></a>
## Comparar PCM durante la inserción de un efecto y Undo

El host de referencia de Windows procesó las mismas cuatro muestras con un VST3 al 50% de ganancia. Tras guardar la inserción de CLAP, duplicó la salida de VST3 a ambas entradas del CLAP al 75% y comprobó que cada muestra de salida era 0.375 veces la entrada. Un host MCP nuevo produjo los mismos valores al reabrir. Undo restauró la salida mono original. El siguiente paso consiste en inspeccionar las dependencias antes de eliminar un efecto existente. El lanzamiento formal sigue en pausa.

<a id="エフェクト挿入とundoを保存前後でキャンセル"></a>
## Cancelar la inserción de un efecto y Undo antes o después de guardar

En Windows, un cliente MCP independiente canceló la inserción de CLAP y Undo justo antes y después de guardar. Si se canceló antes, se conservaron la revisión, la cadena y el OSTFP y no se registró ningún resultado. Si se canceló después, la conexión original recuperó el resultado y el reintento no repitió el cambio. La prueba pasó en los modos DELETE y WAL de SQLite. El siguiente paso es comparar el audio nativo antes de insertar, tras insertar y tras Undo. El lanzamiento formal sigue en pausa.

<a id="保存した挿入エフェクトを新しいmcpホストで復元"></a>
## Restaurar un efecto insertado y guardado en un nuevo host MCP

En Windows, un host MCP en otro proceso restauró el orden y el ID de instancia desde el OSTFP guardado. La ganancia de CLAP pasó del 100 inicial al 75 guardado. El host de referencia compara el formato y el ID del plug-in con las parejas aprobadas localmente. La conexión nueva no pudo usar la propuesta anterior, el resultado ni Undo. El siguiente paso es comprobar la cancelación de MCP antes y después del guardado. El lanzamiento formal sigue en pausa.

<a id="挿入したエフェクトをostfpに保存しundo"></a>
## Guardar un efecto insertado en OSTFP y deshacerlo

El host de referencia de Windows guardó un CLAP insertado tras un VST3 con su posición en Production Session, su estado nativo y su vinculación en el Manifest. Se conservaron el Score, el WAV, el estado de los dispositivos anteriores y el enrutamiento. Undo restauró el OSTFP original byte por byte. También se probaron una respuesta de guardado perdida y un guardado concurrente. El siguiente paso es abrir el paquete en un nuevo host MCP y restaurar el dispositivo con una factoría autorizada. El lanzamiento formal sigue en pausa. [Pasos para reproducir](../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)

<a id="パイプとmcpからエフェクトを挿入しundo"></a>
## Insertar y deshacer efectos mediante el canal y MCP

La aprobación creó una instancia CLAP y Undo la retiró. Reenviar la misma solicitud devolvió su ID y revisión originales sin crearla de nuevo. Las otras conexiones y las que habían perdido el permiso no pudieron consultar el recibo.

<a id="挿入のundoで追加したエフェクトを取り外す"></a>
## Retirar el efecto añadido con Undo de la inserción

El host de referencia liberó solo el CLAP insertado después de comprobar el orden original. Su catálogo desapareció para los clientes conectados y los bytes de estado del VST3 permanecieron intactos. Un fallo de lectura posterior restauró la cadena con el efecto insertado para poder reintentar Undo.

<a id="参考ホストでネイティブclapを挿入"></a>
## Insertar un efecto CLAP nativo en el host de referencia

El host asignó un ID de instancia a la propuesta aprobada y publicó la revisión tras leer la cadena resultante. En Windows insertó CLAP después de VST3. Ante una discrepancia restauró la cadena original y descartó el CLAP preparado.

<a id="挿入候補の取得とエフェクト挿入プレビューを追加"></a>
## Añadir descubrimiento y previsualización de inserción de efectos

El host ofrece efectos por formato e ID de complemento. La previsualización verifica el orden de la cadena y las revisiones de proyecto y catálogo. Se probaron las posiciones inicial y posterior a un efecto existente. Crear una instancia nueva es el próximo paso.

<a id="新しいmcpホストでエフェクト順と状態を再読込"></a>
## Recargar el orden y el estado de los efectos en un host MCP nuevo

El OSTFP guardado restauró el orden de efectos y los estados de VST3 y CLAP. Una conexión nueva pudo cambiar el orden y deshacerlo sin acceso a propuestas ni recibos previos. Si fallaba la restauración de un dispositivo, el host devolvía los dispositivos ya modificados a su estado anterior y cancelaba el inicio.

<a id="エフェクト順の保存前後でmcpキャンセルを検証"></a>
## Verificar la cancelación por MCP antes y después del guardado del orden de efectos

Un cliente MCP externo canceló el cambio de orden y su Undo. Antes de confirmar se conservaron el OSTFP y el orden activo. Tras la confirmación, la conexión original recuperó el recibo. La prueba pasó con SQLite DELETE y WAL.

<a id="エフェクトの並べ替えをostfpへ保存"></a>
## Guardar cambios de orden de efectos en OSTFP

Se guardó el cambio de orden de VST3 y CLAP en Production Session y se verificaron la reapertura y Undo con SQLite DELETE y WAL. Se conservaron el score, el WAV y los estados de complementos. Undo restauró el OSTFP original. Si otra conexión guardaba primero, se conservaba ese OSTFP.

<a id="パイプとmcpから並べ替えundo確定結果を扱う"></a>
## Cambiar el orden, deshacer y consultar recibos mediante el canal y MCP

Con la escritura habilitada, los clientes externos pueden solicitar un cambio de orden o Undo confirmado. Al reenviar la misma solicitud, la conexión original recibe el resultado confirmado sin otra aplicación. Las demás conexiones y las que perdieron acceso no reciben el recibo. La prueba usa una disposición en memoria.

<a id="参考ホストでエフェクトの並べ替えとundoを検証"></a>
## Verificar el orden de efectos y Undo en el host de referencia

Con la aprobación del host, se intercambiaron los efectos existentes en sus ranuras y Undo restauró la cadena original. Una discrepancia en la lectura posterior activó la restauración. Si esta fallaba, se cerraba la conexión. Se probó en el host de referencia en proceso.

<a id="エフェクトの並べ替え案を適用前に検証"></a>
## Validar un cambio de orden antes de aplicarlo

El host comprueba los ID de instancia y el orden anterior contra la cadena completa de la revisión solicitada. Si algún efecto está oculto por los permisos de la conexión, rechaza la propuesta. La previsualización de solo lectura se verificó por el canal y MCP.

<a id="外部接続からエフェクトチェーンを照会"></a>
## Leer la cadena de efectos desde una conexión externa

El canal y MCP devuelven en orden los efectos autorizados para la revisión indicada. Se rechaza una revisión distinta como obsoleta. El host de referencia no ofrece operaciones de edición de la cadena.

<a id="再読込の途中で新しいostfpが保存された場合を検証"></a>
## Verificar un guardado OSTFP más reciente durante la recarga

Durante la restauración de VST3 y CLAP, otra conexión guardó una revisión más reciente. El host de referencia revirtió la restauración de ambos dispositivos, no publicó la revisión intermedia en Project Sync y conservó el OSTFP más reciente.

<a id="再起動したmcpホストで保存済みの一括変更を復元"></a>
## Restaurar cambios por lotes en un host MCP reiniciado

Otro proceso MCP restauró VST3 y CLAP desde OSTFP antes de iniciar nuevas suscripciones de Project Sync. Rechazó la propuesta anterior y no conservó los recibos ni Undo de esa sesión. El nuevo lote y su Undo se reflejaron en el archivo guardado.

<a id="保存前後のmcpキャンセルを一括applyとundoで検証"></a>
## Verificar la cancelación por MCP antes y después de guardar Apply y Undo por lotes

Cancelar antes de confirmar restauró VST3 y CLAP al estado anterior y conservó el OSTFP y su revisión. Tras confirmar, la conexión original pudo consultar el recibo. Los reintentos de Apply y Undo no repitieron la escritura.

<a id="保存済みの次の改訂を両機器へ再読込"></a>
## Recargar ambos dispositivos desde la siguiente revisión guardada

El host de referencia en Windows recargó en VST3 y CLAP el OSTFP guardado por otra conexión. Dos lectores de Project Sync recibieron la misma revisión. Un fallo de restauración revirtió la mezcla activa. Un fallo de publicación pudo reintentarse conservando los estados recargados.

<a id="保存付きのパイプとmcpで一括操作と競合を検証"></a>
## Verificar lotes guardados y conflictos mediante el canal y MCP

Procesos independientes ejecutaron Apply y Undo por lotes y comprobaron el estado guardado de VST3 y CLAP en Windows. Si otra conexión guardaba primero, el lote posterior restauraba los dos dispositivos y conservaba el OSTFP ganador. El próximo paso carga el guardado más reciente en ambos dispositivos.

<a id="global-mixの一括applyとundoをostfp保存に接続"></a>
## Conectar Apply y Undo por lotes de Global Mix con el guardado de OSTFP

El host de referencia guarda el estado de los dos dispositivos antes de publicar la revisión activa. En Windows, una interrupción antes del guardado restauró ambos dispositivos VST3 y CLAP. Si la respuesta se pierde después del guardado, el resultado se recupera mediante SQLite. El host cierra la sesión si no puede verificar el guardado. El próximo paso verifica el host persistente por el canal y MCP.

<a id="global-mixの一括変更を1つのostfp改訂に保存"></a>
## Guardar un lote de Global Mix en una revisión de OSTFP

Los estados de VST3 y CLAP obtenidos con un solo Apply se guardaron juntos y se cargaron en instancias nuevas. Con SQLite en modo DELETE o WAL, Undo desde otro proceso restauró el OSTFP original byte por byte y un reintento no adelantó la revisión. La prueba guarda después de Apply. El próximo paso es conectar el guardado con el Apply por lotes del host.

<a id="パラメーターパイプとmcpでglobal-mixを一括操作"></a>
## Aplicar un lote de Global Mix mediante el canal de parámetros y MCP

En un host de referencia con escritura habilitada, un proceso independiente modificó VST3 y CLAP conjuntamente. Los reintentos y las consultas no causaron escrituras adicionales. Un único Undo restauró los bytes originales de ambos dispositivos. El próximo paso es verificar el guardado y la reapertura de OSTFP. [Prueba reproducible del host de referencia](../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)

<a id="global-mixの一括applyとundoの再送で確定結果を返す"></a>
## Devolver el resultado confirmado al repetir Apply y Deshacer de Global Mix

La misma conexión puede repetir una solicitud idéntica y recuperar el resultado confirmado. Si se usa un ID existente con otro contenido, se informa de un conflicto. Las otras conexiones y las conexiones sin permisos no reciben el resultado.

<a id="参考ホストでglobal-mixの一括applyとundoを検証"></a>
## Verificar Global Mix Apply y Deshacer en el anfitrión de referencia

Tras la confirmación, el anfitrión revalida los permisos y la revisión, y aplica todos los cambios de una vez. Si algo falla, restaura los bytes de estado anteriores y señala los dispositivos que no pudo restaurar. Las pruebas VST3 y CLAP de Windows completaron la aplicación y un único Deshacer.

<a id="typescriptでもglobal-mixの一括編集案をプレビュー"></a>
## Previsualizar lotes de Global Mix en TypeScript

TypeScript y Python usan los mismos casos de prueba para comparar el resultado de cada destino y del lote. Se comprueban destinos, unidades, revisiones y permisos incompatibles.

<a id="global-mixの一括編集案をプレビュー"></a>
## Previsualizar una edición Global Mix por lotes

Una propuesta puede indicar varios destinos y verificar los valores anteriores y posteriores, las unidades, los permisos y las revisiones de cada uno. Las vistas previas por el canal y MCP conservan los valores, la revisión y Deshacer.

<a id="global-mix-controlでパラメーターの対象を絞り込む"></a>
## Filtrar los parámetros de Global Mix Control

TypeScript y Python permiten filtrar por tipo de pista, rol declarado, destino directo, producto, ID semántico y unidad. La selección conserva los ID y las revisiones del proyecto y del catálogo.

<a id="python-sdkでglobal-mix-controlの一覧を検証"></a>
## Validar el inventario de Global Mix Control con el SDK de Python

Python y TypeScript leen los mismos casos y devuelven los mismos punteros JSON para ID, rutas y catálogos incoherentes. Los catálogos incorporados se rigen por el límite de tamaño del inventario completo.

<a id="typescript-sdkでglobal-mix-controlの一覧を検証"></a>
## Validar el inventario de Global Mix Control con el SDK de TypeScript

El cliente verifica los ID duplicados, la vinculación de la revisión con los catálogos y las referencias a pistas y extremos externos en una captura del canal o de MCP.

<a id="global-mix-controlの経路一覧に外部入出力を追加"></a>
## Añadir E/S externa a las rutas de Global Mix Control

Las entradas de micrófono y las salidas de monitor se representan como extremos independientes de las pistas. La ruta es visible cuando se permite ver tanto el extremo como la pista. Los extremos externos distinguen audio y MIDI.

<a id="global-mix-controlにプラグインの製品情報と状態操作の対応状況を追加"></a>
## Añadir datos de producto y capacidades de estado a Global Mix Control

Los datos disponibles de fabricante, producto y versión incluyen su fuente. La captura y la restauración se indican por separado y se omiten los bytes. Las pruebas VST3 y CLAP en Windows capturaron, restauraron y comprobaron el estado.

<a id="global-mix-controlにトラックの役割とポートを追加"></a>
## Añadir roles de pista y puertos a Global Mix Control

El inventario incluye roles declarados y sus fuentes, puertos de entrada y salida y los puertos usados por cada conexión. El anfitrión aporta los roles. Las referencias se comprueban por pista y dirección.

<a id="global-mix-controlの一覧をmcpから読み取る"></a>
## Leer el inventario de Global Mix Control a través de MCP

La herramienta MCP opcional devuelve el mismo esquema y el mismo inventario autorizado que el canal de parámetros. Las pruebas VST3 y CLAP en Windows comprobaron los resultados antes y después de aplicar y deshacer, y excluyeron pistas y rutas sin permiso.

<a id="global-mix-controlの応答スキーマを実機器で検証"></a>
## Verificar el esquema de respuesta de Global Mix Control con dispositivos activos

El esquema de inventario incorpora Parameter Catalog. En Windows se compararon los valores, permisos y revisiones del inventario con los catálogos VST3 y CLAP directos antes y después de aplicar y deshacer. La prueba del anfitrión de referencia aportó la disposición de pistas y las rutas.

<a id="global-mix-controlの一覧を動作中の参考ホストから取得"></a>
## Leer el inventario de Global Mix Control de un anfitrión en ejecución

El anfitrión de referencia ofrece un método de lectura opcional. Un cliente en otro proceso comprobó las revisiones y los valores antes y después de editar un parámetro y de deshacer el cambio. El anfitrión aplica permisos de pistas y plug-ins.

<a id="global-mix-controlのトラック横断一覧を試作"></a>
## Prototipo del inventario de pistas de Global Mix Control

La referencia Python reúne pistas, orden de inserción, conexiones y catálogos en una revisión del proyecto. La prueba cubre varios formatos, retorno, bus y máster, rutas paralelas, un ciclo y la visibilidad por conexión.

<a id="インストーラー終了時にostf-toolの配置ロックを解放"></a>
## Liberar el bloqueo de instalación de una OSTF Tool al salir el instalador

El instalador de referencia usa un bloqueo del sistema operativo. Impide operaciones simultáneas y permite comprobar las copias preparadas e instaladas tras la salida del proceso titular. Un marcador del protocolo anterior sigue bloqueando la operación.

<a id="ostf-toolの配置直前と直後のプロセス終了を検証"></a>
## Verificar la salida del proceso antes y después de instalar una OSTF Tool

El proceso terminó justo antes y justo después del traslado al directorio de versión. En Windows el escaneo encontró la versión anterior en ambos casos y la nueva solo después del traslado. El bloqueo permaneció en los dos casos. La prueba retiró el bloqueo tras la salida del proceso en una raíz aislada y comprobó el contenido del paquete.

<a id="ostf-toolのインストール中断後に配置状態を照合"></a>
## Comprobar la instalación de una OSTF Tool tras una interrupción

El ejemplo compara la identidad con la del paquete revisado y distingue la preparación, la instalación, los conflictos, la ausencia y la presencia de un bloqueo. La comprobación conserva los archivos y los bloqueos existentes. Las nueve pruebas del instalador de referencia pasaron en Windows.

<a id="検出対象から外したostf-toolの版を復元"></a>
## Restaurar una versión de Tool retirada de la búsqueda

Un paquete retenido puede restaurarse en la misma raíz de descubrimiento si coincide con la revisión original. Las referencias exactas de proyecto y las aprobaciones locales vuelven a funcionar. Se rechazan paquetes de otra raíz, cambios en el contenido revisado e intentos de reemplazar una versión instalada.

<a id="確認済みのostf-toolを検出対象から外す参考実装"></a>
## El instalador de referencia retira una herramienta OSTF revisada de la búsqueda

Se comprueba el contenido de la versión seleccionada y se retira de la búsqueda conservando sus archivos. Si un proyecto exige la versión exacta, queda indisponible. Un intervalo puede resolver otra versión compatible. Se conservan las referencias y los ajustes del proyecto.

<a id="project-syncの記録をアダプターとvst3の実ファイルに照合"></a>
## Vincular los registros de Project Sync con el adaptador y los archivos VST3

La prueba de sincronización compara el SHA-256 del ejecutable y el script del adaptador DAW, del cargador VST3 y de la herramienta antes y después de la ejecución. Para verificar el informe y los OSTFP guardados, se pueden proporcionar los mismos archivos y volver a comprobar sus hashes.

<a id="ostf-toolsの起動編集記録をアダプターの実体と照合"></a>
## Vincular las pruebas de inicio y edición de OSTF Tools con los archivos del adaptador

El informe de descubrimiento, conexión, edición y deshacer registra el SHA-256 del ejecutable y del script del adaptador tras comprobar que coinciden antes y después de la ejecución. Al revisar el informe y los archivos guardados, el verificador puede comprobar un adaptador local sin iniciarlo.

<a id="ノッチバンドパスピーキングeqの設定を出力前に照合"></a>
## Comprobar los ajustes del rechazo de banda, pasabanda y ecualizador de campana antes de exportar

La vista previa puede registrar el WAV y los ajustes para compararlos al exportar. Se comprueban la frecuencia central, Q, la ganancia del ecualizador de campana, el intervalo y el SHA-256 del WAV. También se comprueba si el origen cambió antes de publicar la salida.

<a id="ノッチバンドパスピーキングeqで書き出し前に測定"></a>
## Previsualizar el rechazo de banda, pasabanda y ecualizador de campana antes de exportar

Los tres filtros pueden medir el pico y RMS sin crear un WAV. La CLI, Python y MCP local aceptan un intervalo, ventanas de medición y recuentos opcionales de recorte.

<a id="ノッチバンドパスピーキングeqでwavの範囲出力に対応"></a>
## Añadir exportaciones WAV por intervalo al rechazo de banda, pasabanda y ecualizador de campana

Los tres filtros admiten intervalos de salida en la CLI, Python y MCP local. Procesan los fotogramas anteriores para conservar su estado. También pueden informar del recorte o rechazarlo en el intervalo seleccionado.

<a id="フィルターのwav書き出しでクリップ数を報告"></a>
## Informar del recorte en las exportaciones WAV filtradas

Las exportaciones con filtros pasabajos o pasaaltos pueden informar cuántas muestras se limitaron al rango PCM por canal. Con PCM16 y PCM24 solo cuentan las muestras que superan el rango con signo tras el redondeo. Esas mismas muestras provocan el rechazo cuando la opción está activa.

<a id="クリップするwavの書き出しを停止するオプションを追加"></a>
## Añadir una opción para detener exportaciones WAV con recorte

Las exportaciones WAV con filtros pasabajos y pasaaltos pueden detenerse si una muestra del intervalo de salida supera el rango PCM. Por defecto las muestras siguen limitándose a ese rango. La vista previa puede indicar cuántas muestras se recortarían.

<a id="3-osの固定フィルター出力を配布検証で照合"></a>
## Comparar las salidas WAV de filtros fijos en tres sistemas operativos

El flujo de distribución guarda la misma fuente estéreo, las vistas previas de los filtros fijos y los WAV de salida en Linux, Windows y macOS. Una biblioteca Linux compilada por separado vuelve a renderizar cada caso y compara el WAV completo. En el equipo Windows local, las dos bibliotecas instaladas reprodujeron la salida de la otra.

<a id="保存した固定フィルターのプレビューを別プロセスで検証"></a>
## Verificar una vista previa guardada en otro proceso

El JSON guardado y los WAV de entrada y salida permiten recalcular el pico y RMS del intervalo y de cada ventana. Una biblioteca instalada de Portable DSP puede repetir el renderizado con los mismos ajustes y comprobar todos los bytes del WAV de salida.

<a id="固定フィルターのプレビューとwav書き出しを照合"></a>
## Vincular la vista previa de un filtro fijo con la exportación WAV

La vista previa puede devolver el SHA-256 del WAV de entrada, el filtro, la frecuencia de corte y el intervalo para compararlos al exportar. Si el archivo o los ajustes difieren, la salida no se publica y el escritor vuelve a comprobar el origen justo antes de publicarla.

<a id="portable-dspの固定フィルターで処理前後の音量を測定"></a>
## Medir los niveles antes y después de un filtro fijo de Portable DSP

Las vistas previas de los filtros pasabajos y pasaaltos fijos presentan el pico y RMS de la entrada y la salida procesada, además del recuento de recortes, antes de escribir audio. La CLI y MCP local aceptan un intervalo y ventanas de medición, y el filtro también procesa el audio anterior al intervalo seleccionado.

<a id="portable-dspの固定ローパスで範囲出力を追加し2種類のpcm24を照合"></a>
## Añadir la salida por intervalo del filtro pasabajos fijo y comparar las dos codificaciones PCM24

El filtro pasabajos de frecuencia de corte fija ya puede exportar los fotogramas seleccionados mediante Python, la CLI y MCP local. Las pruebas en Windows ejecutaron ambos filtros con PCM24 empaquetado y PCM24 en un contenedor de 32 bits. Las salidas de la CLI y MCP coincidieron con los mismos tres fotogramas de un renderizado completo.

<a id="portable-dspのハイパスでwavの指定範囲を書き出し"></a>
## Exportar un intervalo de WAV con el filtro pasaaltos de Portable DSP

La CLI independiente, Python y MCP local pueden exportar los fotogramas seleccionados de un WAV filtrado. El filtro procesa los fotogramas anteriores para que la salida coincida con el mismo intervalo recortado de un renderizado completo.

<a id="project-syncのostfp出力を上限内で読み取って照合"></a>
## Leer y comparar las exportaciones OSTFP de Project Sync dentro de los límites

El verificador limita cuánto lee de las exportaciones OSTFP de adaptadores externos. El SDK aplica el límite de tamaño expandido antes de comparar los miembros inspeccionados. Las pruebas en Windows confirmaron el rechazo de archivos demasiado grandes, una expansión excesiva y cambios de audio con resúmenes actualizados. La ejecución de referencia VST3 y la repetición sin conexión se completaron correctamente.

<a id="project-syncの保存結果をostfpリーダーでも検証"></a>
## Validar las exportaciones de Project Sync con el lector de OSTFP

El lector de OSTFP del SDK actual también verifica las exportaciones guardadas y reabiertas tras comparar el contenido de sus miembros. Una exportación falla si incumple la disposición del ZIP, aunque el contenido coincida. El host de referencia VST3 de Windows superó las nueve etapas y las dos exportaciones, y las pruebas guardadas se verificaron sin conexión.

<a id="曲名編集の照合対象をtool付随文書だけのostfpに限定"></a>
## Limitar la verificación del título de OSTFP a paquetes con solo un complemento de Tool

Los paquetes con una Production Session u otro documento además del complemento de Tool quedan fuera de la verificación que solo comprueba cambios en el título y el resumen del Score. El ejemplo de producción publicado confirma esta exclusión. Los módulos actuales de TypeScript y Python también rechazan entradas con el documento complementario de Tool propuesto.

<a id="tool参照を保持したostfpの曲名編集を照合"></a>
## Verificar una edición del título de OSTFP que conserva la referencia de Tool

La verificación de solo lectura compara el OSTFP original, el título solicitado y el OSTFP editado. El Score debe coincidir con la edición del título que genera el SDK para un Core independiente, y el manifiesto solo puede cambiar el SHA-256 del Score. También se comprueba que el documento complementario y los demás miembros conserven su contenido.

<a id="ostfpへのtool付随文書の追加を読み取り専用で照合"></a>
## Verificar la adición de un documento complementario de OSTFP sin modificarlo

La nueva comprobación compara el paquete de origen, la propuesta del documento complementario y el paquete compuesto. Verifica que Manifest solo añada la declaración propuesta, que los bytes del documento coincidan con la propuesta y que se conserven los miembros existentes.

<a id="ostfpの草案tool付随文書とmanifest宣言を生成"></a>
## Preparar el documento complementario provisional de Tool y la declaración de Manifest para OSTFP

Un paquete existente y una lista de referencias guardadas permiten generar un documento complementario con el ID de proyecto y una declaración de metadatos opcional. El resumen de la declaración coincide con los bytes UTF-8 del JSON producido, y la vista previa incluye el SHA-256 del paquete de origen.

<a id="ostfpのtool参照を保持した曲名編集の条件を比較"></a>
## Comparar las condiciones para conservar una referencia OSTFP al editar el título

La tabla compara los lectores y editores actuales. Una comprobación de solo lectura evalúa las condiciones del borrador para conservar el documento complementario al editar el título. Los documentos fuera del alcance, las referencias duplicadas, otro ID de proyecto o un resumen no válido impiden que el paquete cumpla las condiciones.

<a id="保存済みtool参照を単体coreとostfpで同じ規則で検査"></a>
## Validar las referencias guardadas de OSTF Tools de la misma forma en Core independiente y OSTFP

La selección y la lectura de documentos complementarios comparten la validación. Core independiente y OSTFP rechazan intervalos de versiones invertidos, operaciones requeridas ausentes y ajustes sin valor por los mismos motivos, y conservan los ajustes desconocidos válidos.

<a id="単体coreとostfpのtool付随文書を同じ草案で比較"></a>
## Comparar los documentos complementarios de Core independiente y OSTFP en un borrador

Dos documentos complementarios de ejemplo coinciden con la demo publicada. Core independiente usa el SHA-256 de la partitura y OSTFP usa los bytes del documento verificados por el Manifest y el ID de proyecto. Las pruebas confirmaron que los vínculos rechazan una partitura o un proyecto distintos.

<a id="保存済みtool参照の草案スキーマと記入例を追加"></a>
## Añadir un esquema provisional y un ejemplo de referencia guardada

La estructura JSON incluye el ID portátil de la herramienta, la restricción de versión, las operaciones, sus destinos y los ajustes. El ejemplo selecciona una versión compatible. Las pruebas de guardado y reapertura para Core independiente y OSTFP conservan los ajustes desconocidos y la referencia si falta la herramienta.

<a id="起動前記述子の草案スキーマと記入例を追加"></a>
## Añadir un esquema provisional y un ejemplo para el descriptor previo al inicio

Un esquema JSON y un descriptor de ejemplo permiten que instaladores y DAW externos creen y comprueben el mismo descriptor. La búsqueda comprueba su estructura, la coincidencia del ID y la versión con el directorio, las operaciones y entradas duplicadas, y la ubicación del ejecutable.

<a id="外部dawアダプター試験で同一コピーと変更コピーを比較"></a>
## Comparar copias idénticas y modificadas en la prueba del adaptador de la DAW

Cuando dos ubicaciones contienen el mismo paquete, la prueba inicia el proceso desde la raíz prioritaria y comprueba la edición, la reapertura y deshacer. Si solo cambia el paquete de menor prioridad, la prueba comprueba que la búsqueda informa de un conflicto y no inicia la herramienta.

<a id="内容が同じtoolの複製を自動選択で一つとして扱う"></a>
## Tratar las copias idénticas de una herramienta como una sola al seleccionar automáticamente

Si varias raíces contienen el mismo ID de herramienta y la misma cadena de versión completa, el selector usa la raíz prioritaria cuando coinciden las huellas de los paquetes. Informa de un conflicto si el contenido difiere, si el inventario supera sus límites o si el descriptor cambió después de la búsqueda.

<a id="第三者daw向けにtool連携の検証手順をまとめる"></a>
## Reunir los pasos de verificación de herramientas para desarrolladores de DAW independientes

Se añadió un diagrama que conecta la búsqueda, la autorización y la edición mediante el perfil de edición. La guía incluye comandos para generar y volver a verificar los informes de referencia y los registros necesarios para comprobar el guardado y la opción de deshacer reales de una DAW independiente.

<a id="選択したtoolが変わったら再許可を求める"></a>
## Si el ejecutable cambia después de una elección explícita, la autorización anterior bloquea el inicio. Tras revisar y autorizar el paquete modificado, el anfitrión reanuda la edición, el guardado, la reapertura y la opción de deshacer con la misma referencia guardada.

Los cambios en una herramienta seleccionada requieren una nueva autorización

<a id="tool候補の競合をホストで明示的に解消"></a>
## Resolver candidatos de herramienta en conflicto con una elección explícita del anfitrión

El anfitrión puede elegir un candidato compatible cuando hay paquetes en conflicto con el mismo ID y versión de herramienta. Se conservan la referencia y la restricción de versión guardadas. Antes de editar, el anfitrión coteja el paquete elegido con la autorización local.

<a id="toolが未導入または候補が競合する場合は起動を見送る"></a>
## Omitir el inicio cuando falta la herramienta o hay candidatos en conflicto

La prueba de búsqueda del adaptador externo cubre una herramienta ausente y compilaciones compatibles de igual prioridad en conflicto. Para Core independiente y OSTFP, distingue los diagnósticos y verifica que se conservan el proyecto y la referencia guardada sin iniciar el proceso ni añadir una entrada de deshacer.

<a id="dawアダプター側でtoolを発見して編集を確定"></a>
## Buscar una herramienta desde el adaptador de la DAW y aplicar una edición

La prueba del adaptador externo ahora proporciona raíces de búsqueda y una referencia guardada para que el adaptador seleccione el candidato. Para Core independiente y OSTFP, se elige una versión compatible en la raíz prioritaria y se comprueban el inicio, la edición, la reapertura y deshacer.

<a id="dawアダプターの検証記録をソースの版に結び付ける"></a>
## Vincular la evidencia del adaptador de la DAW a su revisión de código

El informe del adaptador externo puede registrar el commit y las huellas de los archivos de referencia y del comprobador. La verificación rechaza un commit diferente o cambios en esos archivos. La guía también indica qué pasos debe ejecutar y registrar la DAW.

<a id="再起動後に同じsqliteプロジェクトを開いて編集"></a>
## Tras un conflicto, el adaptador SQLite de referencia reabre la misma base de datos en un proceso nuevo. La prueba comprueba que continúa desde la revisión conservada tras el conflicto, que avanza con una nueva aplicación y su acción de deshacer, y que preserva el otro proyecto.

Reabrir el mismo proyecto de SQLite tras reiniciar el anfitrión

<a id="競合後にホストを再起動し保存済みtool参照で編集を再開"></a>
## Reiniciar el anfitrión y reanudar la edición con la referencia guardada

Una nueva prueba abre en otro proceso anfitrión la revisión más reciente conservada tras un conflicto. Para Core independiente y OSTFP, usa la misma referencia de la herramienta y autorización local para una nueva edición y verifica que deshacer restaura la revisión que sobrevivió al conflicto.

<a id="toolの編集確定とundoが別の保存と競合する場合を照合"></a>
## Comparar guardados concurrentes antes de aplicar la edición y antes de deshacer

La prueba del adaptador externo ahora cubre un guardado antes de aplicar una edición de la herramienta y otro antes de deshacer. Para Core independiente y OSTFP, tanto el anfitrión de archivos como el adaptador SQLite de referencia deben conservar la revisión más reciente.

<a id="sqliteで管理するプロジェクトの保存とundoを照合"></a>
## El adaptador de referencia de Python guarda las ediciones de OSTF Tools en una base de datos SQLite del anfitrión y usa la misma base de datos para reabrir y deshacer. Para Core independiente y OSTFP, la prueba comprueba el proyecto restaurado, la revisión final y otro proyecto de la misma base de datos.

Comprobar el guardado y deshacer de proyectos gestionados en SQLite

<a id="dawアダプター試験を保存済みファイルから再検証"></a>
## Volver a verificar la prueba del adaptador de la DAW con los archivos conservados

Ahora se puede conservar el informe junto con las entradas, las observaciones del anfitrión, las solicitudes y propuestas de edición, y los archivos tras guardar, reabrir y deshacer. La verificación sin conexión contrasta el informe con los archivos y las ediciones esperadas sin iniciar el anfitrión ni la herramienta.

<a id="pythonとjavascriptの参考ホストを外部コマンドで比較"></a>
## Comparar los anfitriones de referencia de Python y JavaScript mediante un comando externo

El anfitrión de referencia de Python usa ahora el contrato de comando del adaptador externo. Las dos implementaciones se compararon en Core independiente y OSTFP, con cinco rechazos de inicio y con vista previa, aplicación, reapertura y deshacer tras un inicio exitoso.

<a id="dawアダプター試験でtool起動からundoまでを照合"></a>
## Comparar desde el inicio de la herramienta hasta deshacer en la prueba del adaptador de la DAW

El nuevo caso inicia una herramienta autorizada y modifica la velocidad de la nota seleccionada con la configuración guardada. En Core independiente y OSTFP comprueba el proyecto original durante la vista previa, la partitura reabierta después de aplicar y los bytes originales tras deshacer. Registra los hashes de las solicitudes, propuestas y archivos del proyecto.

<a id="dawアダプター試験でtool起動時の診断を記録"></a>
## Registrar los diagnósticos de inicio de la herramienta en la prueba del adaptador de la DAW

La nueva prueba compara los diagnósticos y los recuentos de deshacer de un comando anfitrión externo con los del anfitrión de referencia. Ejecuta cinco rechazos de inicio tanto en Core independiente como en OSTFP y comprueba los bytes del archivo de trabajo, el marcador de inicio de la herramienta y la presencia de archivos de salida.

<a id="toolの起動見送り理由を診断コードで返す"></a>
## Indicar con códigos de diagnóstico por qué se bloqueó el inicio de una herramienta

Antes de iniciar una herramienta, los anfitriones de referencia distinguen una versión incompatible, un descriptor modificado, un paquete que necesita nueva autorización y un paquete que no pudo verificarse. La DAW puede usar estos códigos para ofrecer por separado las acciones de volver a buscar y renovar la autorización.

<a id="toolの版条件と配布物を起動直前に再確認"></a>
## Volver a comprobar la versión y el paquete de la herramienta antes de iniciarla

Los anfitriones de referencia de Python y JavaScript comparten un comprobador que verifica la restricción de versión guardada y la autorización local antes de iniciar una herramienta. Las pruebas confirmaron que se deniega el inicio si la versión es incompatible, el descriptor cambió o el ejecutable difiere del autorizado.

<a id="javascript参考ホストがtool起動前に編集機能を照合"></a>
## El anfitrión de referencia de JavaScript comprueba la capacidad de edición antes de iniciar una herramienta

El anfitrión de referencia de JavaScript comprueba su capacidad para confirmar ediciones aunque otro anfitrión haya seleccionado el candidato. Las pruebas en Core independiente y OSTFP confirmaron que, cuando falta esa capacidad, no se inicia ningún proceso, no se emite ninguna solicitud de edición, no se modifica el proyecto y no se añade ninguna entrada al historial de deshacer.

<a id="編集を確定できないホストでtoolの起動候補を返さない"></a>
## Omitir el candidato de ejecución si el anfitrión no puede confirmar ediciones

El anfitrión de referencia detecta el paquete e indica cuándo la única capacidad que falta es la de confirmar ediciones. No devuelve ningún candidato para iniciar ni envía la solicitud de inicialización. Las pruebas confirmaron que la referencia guardada se conserva y que un anfitrión con la capacidad necesaria puede seleccionar el mismo paquete.

<a id="toolを別の検索先へ入れ直して編集を再開"></a>
## Reanudar la edición tras reinstalar la herramienta en otra raíz de búsqueda

Al retirar la instalación original, la referencia guardada quedó sin resolver. Tras reinstalar el mismo paquete en otra raíz, se pudo reanudar la edición con los ajustes guardados y la autorización local original. Ambos anfitriones de referencia compararon la aplicación, la reapertura y la opción de deshacer para Core independiente y OSTFP.

<a id="インストールしたtoolで編集保存undoを照合"></a>
## Comparar edición, guardado y deshacer con una herramienta instalada

La prueba publica un paquete revisado en un directorio temporal y lo selecciona mediante una referencia guardada. Los anfitriones de referencia de Python y JavaScript inician el mismo paquete y comparan la vista previa, la aplicación, la reapertura y la opción de deshacer para Core independiente y OSTFP.

<a id="同じ検索先でtoolの新版を準備して公開"></a>
## Preparar y publicar una nueva versión en la misma raíz de búsqueda

El instalador de referencia valida el paquete en una carpeta temporal de la raíz de búsqueda seleccionada y lo mueve al directorio de versión en un solo paso. Las pruebas confirmaron que la búsqueda omite las versiones en preparación, que la publicación rechaza los paquetes modificados tras la revisión y que una versión existente se conserva.

<a id="toolの起動許可を配布物の内容と照合"></a>
## Comprobar la aprobación de inicio frente al contenido del paquete

El prototipo comprueba la aprobación local mediante el punto de entrada elegido, las rutas relativas y los resúmenes SHA-256 de los archivos regulares. Si cambia el descriptor se vuelve a escanear. Si cambian el ejecutable, una biblioteca incluida o los ajustes predeterminados, se requiere aprobación de nuevo. Ambas pruebas de inicio del host incluyen este control.

<a id="tool参照の文書宣言を60のmanifestスキーマに照合"></a>
## Verificar la declaración de referencias con el esquema Manifest 6.0

El mismo documento de prueba se declaró con metadata y con un rol nuevo. Se comprobaron tanto el esquema candidato como la disposición pública. La comparación recoge las condiciones de validación y conservación de bytes al editar el título mediante metadata opcional.

<a id="ostfpのtool参照を格納する文書種別の互換性を比較"></a>
## Comparar descriptores de documentos OSTFP para referencias de herramientas

Los dos SDK actuales pueden abrir un paquete de prueba con referencias en una familia metadata desconocida. Rechazan un paquete que declara un nuevo rol. El borrador recoge como propuesta compatible un documento metadata opcional con una familia propia.

<a id="ostfpのtool参照をプロジェクトidと文書ハッシュで照合"></a>
## Verificar las referencias de OSTFP mediante el ID de proyecto y el resumen del documento

Los metadatos de prueba de OSTFP guardan el ID de proyecto. El paquete de prueba con un título de Score editado conserva el vínculo si mantiene ese ID. La prueba detectó una referencia copiada a otro proyecto y un resumen de documento incorrecto. El rol específico y el contrato de escritura siguen en borrador.

<a id="新規フォルダへのcoreとtool参照の書き出しを再開"></a>
## Reanudar la exportación de Core y su referencia a un directorio nuevo

Los dos archivos se exportan desde un único punto de control y se marcan como completos cuando ambos coinciden con los bytes previstos. El ejemplo reanuda la publicación si ya se escribió uno y conserva los archivos inesperados al informar de un conflicto.
