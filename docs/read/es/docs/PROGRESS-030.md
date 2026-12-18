<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-030.md)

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

[Todos los registros](PROGRESS.md) · 2901–3000

<a id="wavと処理設定をプレビューと照合して書き出す"></a>
## Comprueba el WAV y los ajustes de la vista previa al exportar

La vista previa proporciona hashes SHA-256 del WAV y de los ajustes. En Windows se permitió cambiar el tamaño de bloque y se rechazaron los cambios del WAV o de los ajustes. Una actualización del archivo de entrada durante el procesamiento también detuvo la exportación sin publicar el archivo.

[Ejemplo de Portable DSP](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wavを書き出す前に処理後の最大値を確認"></a>
## Comprueba los picos antes de exportar un WAV

La operación de solo lectura ejecuta la cadena con compensación de anticipación y aplica el mismo redondeo y límite PCM que la exportación para informar del pico de cada canal. En Windows, la vista previa coincidió con las exportaciones PCM16 y PCM24. Se probaron tres bibliotecas con distinto soporte de filtros mediante MCP.

[Ejemplo de Portable DSP](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wav処理チェーンで低域と高域を調整"></a>
## Filtros de graves y agudos en la cadena WAV

Los filtros se aplican entre el paso bajo y el limitador. En Windows, la salida PCM24 coincidió byte por byte con la referencia WAV intercalada para distintos tamaños de bloque. MCP muestra ambos ajustes, solo el de graves o ninguno según la biblioteca cargada.

[Ejemplo de Portable DSP](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="sdk-0140を正式公開"></a>
## SDK 0.14.0 publicado

El mismo commit pasó las pruebas de distribución en Windows, Ubuntu y macOS. Se publicaron el paquete npm, la rueda de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. Las cinco descargas coincidieron byte por byte con los archivos verificados antes de publicar. La especificación es OSTF 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-0.14.0.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.14.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48730977824)

<a id="sdk-0140の公開判定"></a>
## Evaluación del SDK 0.14.0

El SDK 0.14.0 incluye filtros de estantería de graves y agudos y comprobaciones de compatibilidad. Usa OSTF 6.0.0. La publicación requiere pruebas de distribución del commit candidato en Windows, Ubuntu y macOS, además de verificar los hashes. La declaración de API estable del SDK 1.0 y la interoperabilidad con DAW independientes quedan pendientes.

<a id="高域シェルフを追加"></a>
## Filtro de estantería de agudos

El biquad existente permite reforzar o atenuar los agudos. El diseño está disponible en C++, C ABI 1, Python, exportación WAV y MCP local. El renderizador serial existente reproduce los coeficientes guardados en OSTFP.

<a id="低域シェルフをwavとostfpで利用"></a>
## Filtro de estantería de graves para WAV y OSTFP

Portable DSP permite exportar WAV PCM con el filtro y medir su efecto mediante MCP. La exportación puede comprobar el archivo y los parámetros de la vista previa. Se comparó la renderización de los mismos coeficientes guardados en un OSTFP con la biblioteca nativa y ambos SDK.

<a id="低域シェルフの係数設計を追加"></a>
## Diseño de coeficientes para un filtro de estantería de graves

Portable DSP incorpora el diseño de un filtro de estantería de graves para su biquad existente en C++, C ABI 1 y el ejemplo Python. La CI de distribución registra en tres sistemas los símbolos C e identificadores de capacidades junto con la prueba de sustitución usando un cliente histórico.

<a id="安定化候補のapiを操作単位で照合"></a>
## Comprobación de las API candidatas por operación

El informe registra las declaraciones TypeScript y las firmas de Python de los paquetes publicados y candidatos por operación. Comprueba los puntos de entrada raíz y funcionales, y vincula los cambios a la operación afectada. La agregación coteja el alcance y rechaza los registros que omiten operaciones o nombres de API.

<a id="3環境の最低バージョン検証を配布ciへ追加"></a>
## La CI de distribución prueba las versiones mínimas en los tres sistemas

La CI de distribución ejecuta el paquete npm y la wheel en Windows, Ubuntu y macOS con Node.js 22.0.0 y Python 3.11.0. El proceso de agregación verifica los registros de nueve operaciones candidatas, los resultados MusicXML, los entornos y los hashes SHA-256.

<a id="windowsの最低対応バージョン候補で9項目を照合"></a>
## Nueve operaciones verificadas con las versiones mínimas propuestas para Windows

El paquete npm y la wheel publicados del SDK 0.13.2 coincidieron con el registro de publicación. Nueve operaciones propuestas pasaron en Windows x64 con Node.js 22.0.0 y Python 3.11.0. El tempo inicial y las repeticiones de MusicXML coincidieron byte a byte con los artefactos publicados de Ubuntu. macOS, Linux y el candidato 1.0 requieren pruebas propias.

<a id="typescriptの公開関数が参照する型も照合"></a>
## La comprobación sigue los tipos que referencian las exportaciones TypeScript

Los paquetes npm y wheel publicados del SDK 0.13.2 son ahora la base de compatibilidad. La comprobación sigue los tipos referenciados por los parámetros y valores devueltos, e identifica el nombre público y el punto de entrada afectados cuando cambia un tipo referenciado.

<a id="sdk-0132を正式公開"></a>
## SDK 0.13.2 publicado

El mismo commit superó la CI en Windows, Ubuntu y macOS y recibió la etiqueta de lanzamiento. Se publicaron el paquete npm, la wheel de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. Los cinco archivos descargados coincidieron en tamaño y hash SHA-256. La especificación sigue siendo OSTF 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-0.13.2.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.2) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48720276989)

<a id="sdk-0132の公開範囲"></a>
## Alcance del SDK 0.13.2

El SDK 0.13.2 es un candidato de mantenimiento para OSTF 6.0.0. Refuerza las comprobaciones de compatibilidad con 0.13.1 y coteja las transacciones de OSTF Tools con las trazas y los archivos OSTFP guardados. Antes de publicar se verifican los paquetes del commit exacto en Windows, Ubuntu y macOS.

<a id="実vst3の参照ホストが取引ログを採取"></a>
## El anfitrión de referencia VST3 nativo registra las transacciones

El anfitrión de referencia para Windows registró sus transacciones con una propuesta VST3 nativa usando el SDK 0.13.1 publicado. Se guardó en un proceso y se reabrió en otro. La reproducción comprobó ocho eventos, once etapas de Project Sync y siete archivos OSTFP. La importación rechazó un registro con una revisión de almacenamiento alterada tras una propuesta rechazada.

<a id="独立dawのproject-sync取引ログを照合"></a>
## Cotejo de transacciones Project Sync de un DAW independiente

El verificador de Project Sync puede comparar un registro de transacciones del anfitrión con la traza del adaptador y las exportaciones OSTFP. Comprueba ocho eventos con guardado, deshacer, rehacer, reapertura, revisiones en rechazos, resultados de propuestas y hashes guardados. Pasaron quince pruebas de regresión, incluida la importación, reproducción y detección de discrepancias del registro de prueba. Queda pendiente la captura de un DAW independiente.

<a id="公開ソースでportable-dspのwindows-c-abiを照合"></a>
## Comprobación del ABI de C de Portable DSP en Windows desde el código publicado

Se compilaron las DLL de Windows x64 con MSVC y LLVM-MinGW a partir del código publicado del SDK 0.13.1. El ejecutable C enlazado con 0.13.0 produjo la misma salida con ambas sustituciones. Estaban disponibles las 64 funciones del ABI 1 y los 35 identificadores de capacidad. Las pruebas externas de C y C++ y la sonda de memoria Debug también pasaron con MSVC.

<a id="windowsの下限に近いランタイムで安定化候補を実行"></a>
## Reproducción en Windows cerca de las versiones mínimas propuestas

Se cotejaron el paquete npm y la wheel de SDK 0.13.1 y se ejecutaron las pruebas de las nueve operaciones propuestas en Windows con Node.js 22.0.0 y Python 3.11.9. Los resultados de tempo inicial y repeticiones de MusicXML coincidieron byte por byte con los artefactos de la CI publicada.

<a id="sdk-10の安定化候補を操作単位で記録"></a>
## Propuesta de estabilidad de SDK 1.0 por operación

El alcance relaciona nueve operaciones del SDK 0.13.1 con sus nombres públicos, formatos y referencias de verificación. El paquete npm y la wheel instalados pasaron la comprobación de las ocho entradas funcionales con los nombres propuestos. La propuesta abarca la lectura de Core y OSTFP, conversión y validación, operaciones DSP y PCM acotadas y generación de frases sin conexión.

<a id="typescriptの型差分を公開名と入口で特定"></a>
## Localización de cambios de TypeScript por punto de entrada y nombre exportado

Además de comparar los archivos de declaraciones completos, la auditoría relaciona los nombres públicos de cada punto de entrada con sus declaraciones directas. Registra los valores SHA-256 anterior y posterior de las declaraciones modificadas. Al restringir el argumento de generatePhrase en una copia de prueba, se detectó el mismo cambio en la entrada raíz y en Generation.

<a id="pythonの引数省略時の互換性を確認"></a>
## Compatibilidad al omitir argumentos de Python

Se verificó la identidad del marcador de omisión de la selección Comp de audio en vivo en cada módulo de la wheel publicada y de la instalación candidata. La prueba cubrió 138 firmas de métodos y 14 valores predeterminados. Se rechazaron los reemplazos con otro objeto o con None. En la wheel publicada también pasaron las pruebas de selección ponderada para un valor omitido y un None explícito.

<a id="python公開クラスのメソッド互換性を検証"></a>
## Compatibilidad de métodos públicos de Python

Se comparó la wheel publicada del SDK 0.13.1 con una instalación aislada de la misma versión y se comprobaron 138 firmas de métodos del módulo raíz y de los puntos de entrada funcionales. Coincidieron ocho valores predeterminados constantes. El informe enumera seis valores que requieren revisión.

<a id="sdk-0131を互換性検証の基準に更新"></a>
## SDK 0.13.1 como base de compatibilidad

Se volvieron a probar las API públicas con el paquete npm y la wheel publicados en directorios aislados y se cotejaron sus valores SHA-256. Se verificaron 30 conjuntos de exportaciones, 66 archivos de declaraciones, las firmas de los ocho grupos de Python, y la transferencia y recuperación de SQLite. El agregador rechazó siete informes con datos ausentes o incoherentes. El flujo alojado actualizado sigue pendiente.

<a id="sdk-0131を正式公開"></a>
## SDK 0.13.1 publicado

El mismo commit superó la CI en Windows, Ubuntu y macOS y recibió la etiqueta de lanzamiento. Se publicaron el paquete npm, la wheel de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. Los cinco archivos descargados coincidieron en tamaño y hash SHA-256. La especificación sigue siendo OSTF 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-0.13.1.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.1) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48710068136)

<a id="sdk-0131の公開範囲"></a>
## Alcance de la versión SDK 0.13.1

SDK 0.13.1 es la versión candidata de mantenimiento para verificar la distribución y la compatibilidad con OSTF 6.0.0. Antes de etiquetar, el commit candidato debe pasar las pruebas de distribución en Windows, Ubuntu y macOS y se deben verificar sus paquetes. La interoperabilidad con DAW independientes y la API estable de SDK 1.0 siguen pendientes.

<a id="累積変更を分離したソースツリーで検証"></a>
## Verificación de cambios acumulados en un árbol de código separado

Se verificó la documentación en cuatro idiomas en un árbol temporal formado con el ZIP fuente y 54 archivos con cambios locales. El borrador no rastreado permaneció en su ubicación original. Pasaron las comprobaciones de 636 páginas, 89.683 enlaces locales y 195 ilustraciones, así como el índice de API pública y la validación estática del flujo de distribución.

<a id="ostf-tools検証スクリプトの改行を環境間で統一"></a>
## Unificación de los finales de línea de los scripts de verificación de OSTF Tools

Se restauraron los finales LF del commit publicado en el verificador y se fijaron en LF los dos scripts del anfitrión de referencia. Con la conversión automática de Windows activa, los tres archivos extraídos coincidieron byte a byte con el commit. Las pruebas de macOS con AUv3 y AUv3/CLAP también pasaron con el verificador del árbol de trabajo.

<a id="公開時のmacos-auv3clap保存記録をwindowsで再照合"></a>
## Comprobación en Windows de los guardados AUv3 y CLAP publicados de macOS

Se descargaron dos artefactos de CI de macOS del commit publicado del SDK 0.13.0 y se cotejaron sus SHA-256 con GitHub. El verificador del ZIP fuente publicado validó ocho exportaciones OSTFP del par AUv3 y ocho de la sesión mixta AUv3 y CLAP, además de un informe de guardado directo de AUv3. La comprobación sin conexión en Windows verificó el PCM, Undo y la conservación del estado observados en macOS.

<a id="公開sdkでvst3とclapの混在保存を照合"></a>
## Verificación del guardado mixto de VST3 y CLAP con el SDK publicado

Con el npm y el wheel del SDK 0.13.0 publicado, el anfitrión de referencia de Windows guardó un dispositivo VST3 y otro CLAP en el mismo OSTFP. Ocho exportaciones verificaron que solo cambió el estado del dispositivo editado, que ambos flujos PCM coincidieron tras reiniciar, que se rechazaron propuestas obsoletas y que funcionó Undo. También se comprobaron sin conexión las exportaciones y las identidades de ambos plug-ins.

<a id="nodejs-22131とpython-3119で実vst3の同期を照合"></a>
## Verificación de la sincronización VST3 nativa con Node.js 22.13.1 y Python 3.11.9

El anfitrión de referencia en Windows superó 11 etapas de Project Sync con SQLite y el SDK 0.13.0 publicado en Node.js 22.13.1 y Python 3.11.9. Los siete archivos OSTFP, los tres archivos de intercambio VST3 y la traza coincidieron byte a byte con la captura en Node.js 24.19.0 y Python 3.12.14.

<a id="更新したproject-sync検査を実vst3で再実行"></a>
## Repetición de la verificación actualizada de Project Sync con un VST3 nativo

Con instalaciones aisladas del SDK 0.13.0 publicado, el anfitrión de referencia en Windows repitió las 11 etapas de Project Sync con el mismo VST3 nativo de prueba. Las siete exportaciones OSTFP de guardado, reapertura, Undo, Redo y rechazos, junto con el descriptor, la solicitud y la propuesta VST3, coincidieron byte a byte con la ejecución anterior. La comprobación sin conexión pasó con el verificador actualizado.

<a id="project-syncの実ホスト検査で取引ログの更新を確認"></a>
## Comprobación de un registro nuevo en la verificación en vivo de Project Sync

Si se indica el ejecutable de la DAW y su registro para Project Sync en vivo, el verificador rechaza registros vacíos o que no cambiaron durante la ejecución. La importación y la comprobación sin conexión validan el registro conservado y su identidad. Las 14 pruebas de regresión simuladas pasaron en Windows. Queda pendiente la medición en una DAW independiente.

<a id="検証済み配布物で草案候補スキーマの工程を実行"></a>
## Pruebas de esquemas de borrador y candidato con los paquetes verificados

Se cotejaron los hashes de npm y wheel con el informe de Windows y se ejecutaron las pruebas adicionales de esquemas en las mismas instalaciones. Se compilaron los 18 esquemas públicos y el catálogo regenerado coincidió con el resultado anterior de Windows. Core y OSTFP superaron las pruebas de edición y reapertura de título y subtítulo y rechazaron cambios fuera de la edición.

<a id="windowsの配布検査を再実行しレポートを照合"></a>
## Finalización de la repetición de distribución en Windows y verificación del informe

Con el mismo límite de 600 segundos por proceso hijo que el CI, se completaron las compilaciones y comprobaciones de npm y wheel, incluida la etapa de CLI que antes excedió su tiempo. Se cotejaron el informe, los archivos, los perfiles, los avisos y las pruebas de MusicXML, Lite y SQLite. Esta ejecución no activó las comprobaciones adicionales de esquemas y el árbol tenía cambios sin confirmar, por lo que el informe es evidencia local.

<a id="python-wheelの生成時刻をソースコミットに揃える"></a>
## Uso de la fecha del commit de origen al construir wheels de Python

Las reconstrucciones de los wheels en Windows tenían el mismo contenido en los 82 archivos y solo diferían en las fechas del ZIP. Dos compilaciones con la fecha del commit de origen coincidieron byte a byte. El CI de distribución usa ahora ese ajuste.

<a id="conversion-apiの配布検査をsdk対応表と連動"></a>
## Comprobación de las API de Conversion instaladas con el alcance del SDK

El alcance del SDK aporta los nombres de las API de informes de Core y OSTFP a Lite para comprobar las entradas funcionales en ambos lenguajes. También aporta el identificador de tempo inicial de MusicXML para cotejarlo con los perfiles instalados. En los paquetes publicados 0.13.0, siete casos de conversión Lite cumplieron el contrato de resultados, candidatos y diagnósticos en ambos lenguajes.

<a id="展開したソースzipから資料と曲サンプルを検証"></a>
## Verificación de manuales y canciones de ejemplo desde el ZIP extraído

Se restauró la referencia 5.4 desde el ZIP extraído y se comprobaron 636 páginas en cuatro idiomas y 89.615 enlaces locales. Pasaron los 13 ejemplos de canciones de la versión fija 5.4 y el par de archivos Core y OSTFP de la versión 6.0. El verificador coteja los enlaces del índice generado con todos los miembros y rechazó enlaces ausentes y destinos incorrectos.

<a id="規格とsdkのソースzipを全ファイル照合"></a>
## Verificación de todos los archivos del ZIP de la especificación y del SDK

El CI de distribución verifica ahora el SHA-256 del ZIP y su recibo, las sumas de todos los archivos, las versiones de la especificación y del SDK y el commit de origen. En Windows se generaron dos archivos idénticos desde el mismo commit de develop y se verificaron los 2.913 miembros de cada copia. Se rechazaron los archivos de prueba con sumas ausentes, contenido modificado o una versión o commit incorrectos.

<a id="配布互換性とc-abiの比較基準を統一"></a>
## Una misma referencia publicada para la compatibilidad de paquetes y la ABI de C

Las comprobaciones de npm y wheel, la repetición de la ABI de C de Portable DSP y la agregación de distribución usan ahora el mismo registro de publicación del SDK 0.13.0. La etiqueta y el registro identifican el mismo commit. De los 179 archivos de Portable DSP comparados entre Git y el ZIP publicado, 95 coincidieron byte a byte y 84 solo diferían en los finales de línea. La comprobación estática del flujo pasó.

<a id="portable-dspのabi再試験結果をci成果物に追加"></a>
## Conservación de los resultados de la repetición ABI de Portable DSP como artefactos de CI

La prueba de sustitución de bibliotecas con el ejecutable C del SDK 0.13.0 guarda en JSON los SHA-256 del ejecutable y de las bibliotecas, además de la salida observada. Cada tarea de Linux, Windows y macOS puede conservar su informe. En Windows se guardó el informe con DLL idénticas byte a byte y la verificación estática del flujo pasó. Las tareas actualizadas de GitHub Actions aún no se han ejecutado.

<a id="portable-dspのdebugrelease導入を検証"></a>
## Verificación de las instalaciones Debug y Release de Portable DSP

Se compiló Portable DSP desde el ZIP de código fuente del SDK 0.13.0 publicado con MSVC en Windows. Los hashes confirmaron que, con un prefijo compartido, ambas configuraciones de CMake apuntaban a las últimas bibliotecas instaladas. Con prefijos separados, cada configuración superó las 23 pruebas de C++ y la prueba de la ABI de C. Se actualizaron las instrucciones en cuatro idiomas.

<a id="npm配布物のtypescript型宣言66件を照合"></a>
## Comparación de 66 archivos de declaraciones TypeScript de los paquetes npm

Los 66 archivos de declaraciones del SDK 0.13.0 publicado y del paquete local de Windows coincidieron tras normalizar los finales de línea. En una copia de prueba que cambió de número a cadena un argumento de generación de frases, las comprobaciones de exportaciones y ejemplos existentes pasaron y el informe identificó el archivo modificado.

<a id="配布ciの集約で互換性試験の結果を確認"></a>
## Comprobación de los resultados de compatibilidad al agregar el CI de distribución

Al importar el informe de compatibilidad, el CI de distribución comprueba la conservación de las API públicas, los resultados de los ejemplos en TypeScript y la transferencia bidireccional de SQLite con recuperación tras interrupciones. Rechaza los informes incompletos aunque coincidan el commit candidato y los hashes de los paquetes.

<a id="jsonの全項目図を4言語で再生成して照合"></a>
## Regeneración y comprobación de los diagramas JSON en cuatro idiomas

Se regeneraron los diagramas a partir de la versión 6.0 vigente, la referencia fija 5.4 y los borradores. Los 584 archivos, con 70 diagramas por idioma, coincidieron con los del repositorio tras normalizar los finales de línea. El índice incluye 19 familias y siete puntos de entrada registrados. [Diagramas de parámetros JSON](../../../images/schema-diagrams/ja/README.md)

<a id="公開版とローカル配布物でフレーズ生成を照合"></a>
## Comparación de la generación de frases con paquetes publicados y locales

Con el SDK 0.13.0 publicado y los paquetes compilados localmente en Windows, JavaScript y Python adoptaron candidatos creados sin conexión en proyectos OSTFP de 4/4 y 3/4 y volvieron a abrirlos. Las cuatro salidas de cada compás coincidieron byte a byte. Se comprobaron las cantidades de notas de melodía principal, bajo y batería, la conservación del enrutamiento y los recursos, y la actualización de los hashes del manifiesto y de Production Session.

<a id="ローカルの配布検査を一通り実行"></a>
## Ejecutar las comprobaciones locales de distribución

Se reconstruyeron el paquete npm y el wheel desde el árbol de trabajo actual en Windows. Tras la instalación aislada, se verificaron la CLI, las API agrupadas, la conformidad de esquemas y los recorridos de ida y vuelta de Core y OSTFP. También pasaron la verificación de los artefactos, incluidos los avisos, y la comparación con el SDK 0.13.0 publicado. La comprobación de candidato limpio rechazó el informe porque el árbol de trabajo tenía cambios sin confirmar. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

Se verificaron los mismos paquetes con Node.js 22.0.0 y Python 3.11.9. Las API agrupadas se cargaron y los resultados de tempo inicial y repeticiones de MusicXML coincidieron byte por byte con el registro de distribución.

<a id="配布物のライセンスと第三者通知を照合"></a>
## Verificar licencias y avisos de terceros de la distribución

Se cotejaron los cinco archivos de licencia y avisos del paquete npm y el wheel publicados del SDK 0.13.0 con sus fuentes. También se verificó la licencia de Portable DSP en el ZIP de fuentes publicado y en la instalación local. Las comprobaciones rechazaron un archivo npm sin el aviso de terceros, un wheel con un aviso de Unicode modificado y una evidencia con un hash de aviso modificado. [Alcance de las licencias](../LICENSE-POLICY.md)

<a id="変換apiの初回収録版と機能宣言を照合"></a>
## Verificar la primera versión y las capacidades declaradas de las API de conversión

Los paquetes publicados confirmaron que las API de importación MusicXML y los informes de conversión Lite se incluyeron por primera vez en el SDK 0.13.0. Ambos perfiles declaran la importación del tempo inicial. La importación de repeticiones está disponible en la API pública de Python y cuenta con pruebas de ejecución. Se registraron estas diferencias en la tabla de alcance y se superó la comprobación de las entradas agrupadas. [SGD alcanza](../../../../sdk/SCOPE.json)

<a id="公開sdkとの互換性比較を配布ciに追加"></a>
## Comparar el SDK candidato con la versión publicada en la CI de distribución

Se añadió un paso de distribución en Ubuntu que verifica los paquetes publicados del SDK 0.13.0 y los compara con las instalaciones del candidato. En Windows, las versiones de Node.js y Python fijadas por la CI verificaron 30 superficies por lenguaje y punto de entrada, además del consumidor TypeScript de grupos. El trabajo de Ubuntu actualizado sigue pendiente. [Comprobaciones de compatibilidad de la API pública](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

El informe de compatibilidad registra el commit candidato y los hashes SHA-256 del paquete npm y el wheel. La agregación de distribución los vuelve a comprobar. Una prueba con un archivo Python instalado modificado se rechazó antes de comparar la API pública.

Se volvió a ejecutar localmente la comprobación de la matriz con las pruebas de los tres entornos de publicación del SDK 0.13.0. El comando original reprodujo byte por byte el informe publicado. La comprobación actualizada incorporó el informe de compatibilidad y rechazó una copia con el SHA-256 del wheel modificado.

<a id="portable-dspの配布ciにsdk-0130のc-abi比較を追加"></a>
## Añadir la comparación de la ABI de C del SDK 0.13.0 a la CI de distribución

En Windows x64, un ejecutable de C enlazado con el SDK 0.13.0 publicado produjo la misma salida al sustituir la DLL por una compilada localmente. La comprobación también registra el resultado y la identidad de los bytes cuando ambas bibliotecas coinciden. Queda pendiente ejecutar los trabajos actualizados de GitHub Actions. [Verificación de Portable DSP](../sdk/portable-dsp/README.md)

<a id="python公開apiの既定値を照合"></a>
## Comparar los valores predeterminados de la API pública de Python

La comparación del wheel publicado del SDK 0.12.0 con la instalación de 0.13.0 confirmó que se conservaron 240 valores predeterminados de la API raíz. La autocomparación de 0.13.0 verificó 261 y registró nueve valores, entre ellos funciones, que requieren otra comprobación. Se rechazó una copia de prueba cuyo valor numérico predeterminado cambió y que conservaba el nombre y el carácter opcional del argumento. [Comprobaciones de compatibilidad de la API pública](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="typescriptの機能別入口を使う利用側コードを検証"></a>
## Verificar un consumidor TypeScript de las entradas agrupadas

Se comprobó y ejecutó un consumidor TypeScript con el SDK 0.13.0 publicado para aplicar el tempo inicial de MusicXML de 108.125 a Core, recibir la actualización mediante Project Sync y validar el OSTFP. La comprobación de tipos rechazó una copia de prueba que conservaba el nombre público de la función de conversión y añadía un argumento obligatorio. [Comprobaciones de compatibilidad de la API pública](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="portable-dspの公開版どうしでc-abiを照合"></a>
## Comparar la ABI de C entre versiones publicadas de Portable DSP

Se compilaron DLL para Windows x64 a partir de las etiquetas de SDK 0.12.0 y 0.13.0. Se conservaron las 48 funciones de C exportadas y las cinco declaraciones de estructuras públicas. Un ejecutable de C enlazado con 0.12.0 produjo el mismo resultado con la DLL 0.13.0. Ambas bibliotecas informaron de la ABI 1 y 0.13.0 ofrece una función para enumerar los identificadores de capacidades. [Prueba de sustitución de biblioteca con ABI de C](../sdk/portable-dsp/README.md)

<a id="sdk-0130の公開配布物でproject-syncを検証"></a>
## Verificar Project Sync con los paquetes publicados del SDK 0.13.0

Se instalaron de forma aislada en Windows el paquete npm y el wheel publicados. El anfitrión de referencia y el módulo de prueba VST3 nativo verificaron once etapas y siete archivos OSTFP, incluidos el guardado, la reapertura, deshacer, rehacer y el rechazo de una solicitud de una conexión anterior a la reapertura. Una prueba con un DAW independiente requiere un adaptador que registre sus propias ediciones y operaciones de guardado. [Procedimiento de verificación de Project Sync](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="sdk-0130の機能別apiを互換性検証に追加"></a>
## Comprobar la compatibilidad de las API agrupadas del SDK 0.13.0

Se comprobaron diez entradas del paquete npm publicado y ocho módulos agrupados del wheel publicado. La comprobación rechazó una copia que había perdido una exportación del grupo Core todavía disponible en la raíz de Python y una copia modificada del paquete npm instalado. También pasó la comparación existente con la versión 0.12.0. [Comprobaciones de compatibilidad de la API pública](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="sdk-0130の正式公開"></a>
## Publicación del SDK 0.13.0

Se compilaron e instalaron de forma aislada el paquete npm y el wheel en Windows, Ubuntu y macOS. Se descargaron los cinco archivos publicados y se verificaron sus tamaños y hashes SHA-256. La edición de la especificación sigue siendo OSTF 6.0.0. [Resultados públicos](../../../releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

<a id="sdk-0130の正式公開に向けた候補を整理"></a>
## Preparar el alcance del SDK 0.13.0

El SDK 0.13.0 se basa en OSTF 6.0 y cubre las API agrupadas, la conversión parcial de MusicXML, Project Sync y Portable DSP. Se publicará tras verificar la compatibilidad y la distribución del mismo commit. [Notas de la versión SDK 0.13.0](releases/SDK-0.13.0.md)

<a id="musicxmlの下限試験を配布アーカイブと照合"></a>
## Verificar las pruebas de MusicXML en las versiones mínimas con los archivos de distribución

Antes de probar MusicXML, coteja los archivos del SDK instalado con el contenido original del paquete npm y el wheel. La prueba también rechaza un archivo sustituido que no altera el resultado de la conversión. [Verificación de la distribución del SDK](RELEASE_POLICY.ja.md)

<a id="不正な通知を拒否してproject-syncの更新を続ける"></a>
## Rechazar avisos mal formados y continuar la actualización de Project Sync

Ambos SDK devuelven el mismo diagnóstico cuando se recibe un aviso mal formado durante una lectura pendiente. La lectura conserva su ID de suscripción y revisión, y una respuesta válida aún puede actualizar la vista. [Ejemplo ejecutable de Project Sync](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="不正な読み取り範囲をostf-toolsの共通診断で拒否"></a>
## Rechazar ámbitos de lectura inválidos con el mismo diagnóstico de OSTF Tools

Python y JavaScript devuelven el mismo diagnóstico cuando una suscripción recibe un objeto o una lista como ámbito de lectura. La prueba usó la suscripción y el permiso de edición existentes para añadir una escala y restaurar el original con Deshacer. [Ejemplo ejecutable de Project Sync](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="ostf-toolsの初期接続を記録して再検証"></a>
## Registrar y reproducir la inicialización de OSTF Tools

Las pruebas de edición de Core independiente y OSTFP guardan la oferta del anfitrión, la identidad de la herramienta, sus operaciones y el esquema de configuración. La reproducción comprueba el resumen criptográfico y el contenido del intercambio. [Verificación de interoperabilidad con DAW](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="javascriptの機能別apiを実行時に照合"></a>
## Comprobar las API agrupadas de JavaScript en tiempo de ejecución

La prueba carga el paquete npm instalado por los mismos puntos de entrada que usa una aplicación y verifica que incluya las API de ejecución que declara el código fuente. Coincidieron los 66 nombres de ocho grupos. Se rechazó una copia en la que se eliminó una exportación de ejecución de Core sin quitar su declaración de tipo. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="pythonの機能別apiをソースとwheelで照合"></a>
## Cotejar las API agrupadas de Python en el código fuente y el wheel

La prueba coteja todos los nombres públicos de las API agrupadas de Python del wheel con el código fuente. Coincidieron los 138 nombres de ocho grupos. Una copia cuya lista pública de Core omitía `package_score` fue rechazada. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

Se añadió la misma comprobación para TypeScript. Coincidieron las 130 declaraciones del paquete npm intacto. Se rechazó una copia a la que le faltaba una exportación de solo tipo de Rendering.

<a id="機能別apiの型宣言を配布検査で照合"></a>
## Comprobar las declaraciones de tipos de las API agrupadas

La prueba comprueba que los puntos de entrada del paquete npm instalado comparten las declaraciones de la raíz, incluidas las exportaciones de solo tipo. Cotejó 130 declaraciones de ocho grupos en el paquete intacto y rechazó una copia que contenía un tipo de Rendering distinto. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="portable-dspのc-abiで先読みより短い入力を検証"></a>
## Verificar entradas más cortas que la anticipación con la ABI de C de Portable DSP

Con tres fotogramas de anticipación y uno de entrada, se descartan los tres primeros fotogramas de las salidas de procesamiento y vaciado para obtener un fotograma limitado. La prueba con la biblioteca instalada en Windows alternó búferes planares y entrelazados. [Limitador mediante la ABI de C](../sdk/portable-dsp/README.md)

<a id="reproducibilityの依存先idの診断を統一"></a>
## Unificar los diagnósticos de ID de dependencias de Reproducibility

Para un OSTFP 5.4, la comprobación de recursos indica la ubicación del array si hay ID de dependencia repetidos y la de cada elemento que no es una cadena. JavaScript y Python devuelven los mismos diagnósticos. [Contrato del validador](../sdk/API_REFERENCE.md)

<a id="60-ostfpのスコア検証にメンバーパスを追加"></a>
## Incluir la ruta del miembro al validar la partitura de un OSTFP 6.0

Si una partitura dentro de un OSTFP 6.0 contiene un problema como una referencia a una voz inexistente, la validación devuelve la ruta del miembro según el manifiesto junto con el JSON Pointer. [Contrato del validador](../sdk/API_REFERENCE.md)

<a id="musicxmlの反復記号と括弧の省略を報告"></a>
## Informar de los detalles omitidos de repeticiones y casillas de MusicXML

Cuando se omiten detalles como el adorno de repetición o el texto de las casillas primera y segunda, se informa de la parte, el compás y la posición en la barra de compás. Tanto Core independiente como OSTFP devuelven una conversión parcial con el orden de reproducción solo si se autorizan las omisiones. [Ejemplo de importación de repeticiones](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="musicxmlのテンポ記号で省略される書式を報告"></a>
## Informar del formato omitido en las indicaciones de tempo de MusicXML

La importación del tempo inicial indica la ubicación de origen cuando omite paréntesis, fuentes u otros detalles similares. De forma predeterminada no devuelve un candidato. Con permiso explícito devuelve una conversión parcial con el valor de tempo y la indicación básica. [Ejemplos de importación de MusicXML](../examples/sdk/musicxml-playback/README.md)

<a id="sqliteの確定直後にプロセスが終了した場合を検証"></a>
## Verificar la recuperación tras la salida de un proceso justo después de confirmar una transacción en SQLite

Con los paquetes npm y wheel instalados, el SDK del otro lenguaje pudo volver a abrir el punto de control después de que el proceso de escritura confirmara un evento en SQLite y terminara antes de responder. Reenviar el mismo evento mantuvo intactos la revisión y los bytes guardados. [Procedimiento de auditoría de la distribución](RELEASE_POLICY.ja.md)

<a id="crustプレビューの試験記録を3環境で照合"></a>
## Comparar los registros de pruebas de C++ y Rust en tres plataformas

La agregación de los lectores nativos vuelve a comprobar la plataforma, el commit, los SHA-256 de los registros y binarios y los recuentos de pruebas de Linux, macOS y Windows. [Verificación de los lectores nativos](RELEASE_POLICY.ja.md#native-reader-matrix)

<a id="windowsのmusicxml下限試験を配布報告と照合"></a>
## Cotejar las pruebas de MusicXML en Windows con el informe de distribución

La agregación de CI coteja las versiones de Node.js y Python registradas en las pruebas de versiones mínimas de Windows, los dos resultados de MusicXML y el SHA-256 del informe original de distribución. [Procedimiento de auditoría de la distribución](RELEASE_POLICY.ja.md)

<a id="配布用cとrustで単体スコアの読み取りを検証"></a>
## Verificar la lectura de una partitura independiente con las distribuciones de C++ y Rust

En Windows, proyectos consumidores de C++ y Rust separados del SDK comprobaron posiciones fraccionarias de muestras en un archivo de partitura independiente y el SHA-256 de la grabación. C++ usó un paquete CMake instalado y Rust un crate recién construido. El flujo de distribución incluye las mismas comprobaciones. [Uso de C++](../sdk/cpp/README.md#use-the-installed-c-reader) · [Uso de Rust](../sdk/rust/README.md)

<a id="sdkの対応下限でmusicxmlとsqliteを検証"></a>
## Verificar MusicXML y SQLite en las versiones mínimas de ejecución

Los SDK instalados con Node.js 22.0.0 y Python 3.11.9 generaron resultados de MusicXML idénticos a los de la prueba de distribución. La misma comparación se añadió al flujo de Windows. Los conflictos de guardado y la reapertura con SQLite se verificaron en Node.js 22.13.1. [Procedimiento de verificación de los paquetes distribuidos](../sdk/README.md#隔離した配布物の検証)

<a id="musicxmlの公開範囲と配布apiを照合"></a>
## Comprobar el alcance de MusicXML frente a la API distribuida

El alcance enumera las operaciones de importación de MusicXML por lenguaje. El grupo Conversion instalado expone las funciones requeridas y se volvió a verificar la compatibilidad con los paquetes publicados del SDK 0.12.0. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md)

<a id="保存したclapサイドチェーンを配布sdkで再現"></a>
## Reproducir los ajustes de sidechain CLAP guardados con el SDK distribuido

Las compilaciones Windows de MSVC y LLVM-MinGW reabrieron las curvas de sidechain guardadas por la otra. LLVM-MinGW también verificó ejemplos guardados en Linux y macOS. El renderizado empieza cuando la sonda confirma la restauración del estado nativo. Un estado dañado bloquea el renderizado. [Procedimiento de guardado y reapertura](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

<a id="インストール済みportable-dspでclapを検証"></a>
## Verificar CLAP con Portable DSP instalado

La compilación de LLVM-MinGW en Windows enlazó los módulos CLAP con el paquete Portable DSP instalado. El anfitrión de referencia y el validador independiente se ejecutaron con PATH limitado a los directorios de sistema de Windows. El instrumento CLAP y la ABI de C produjeron la misma salida estéreo en PCM16 y PCM24. [Instrucciones para compilar CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="windowsの異なるコンパイラ間でportable-dspのc-abiを照合"></a>
## Verificar la ABI de C de Portable DSP entre compiladores de Windows

Una aplicación C existente enlazada con MSVC y otra enlazada con LLVM-MinGW produjeron la misma salida al sustituir su DLL por la compilada con el otro compilador. La verificación usa el nombre de importación original solo en su directorio de prueba y registra ambos nombres. [Procedimiento de verificación de la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="vst3とclapの状態を配布sdkで照合"></a>
## Verificar el estado de VST3 y CLAP con el SDK distribuido

El wheel distribuido editó por turnos las ganancias VST3 y CLAP y comprobó el PCM después de guardar, reiniciar y deshacer. El paquete npm distribuido abrió ocho archivos OSTFP y verificó que el otro complemento conservaba su estado y que deshacer restauraba el estado anterior. [Procedimiento de verificación de puntos de guardado](../examples/sdk/tools-editing/README.md#verify-vst3-clap-checkpoints)

<a id="配布sdkでvst3の保存と再読込を検証"></a>
## Verificar el guardado y la reapertura de VST3 con el SDK distribuido

La comparación de guardado y reapertura de VST3 usa el mismo SDK instalado en el proceso principal y en los procesos de escritura y reapertura. El host de referencia capturó 11 etapas de Project Sync y siete exportaciones OSTFP, que se verificaron sin conexión. [Procedimiento de verificación de VST3](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="sdk配布報告でmusicxmlの反復試験を確認"></a>
## Comprobar las pruebas de repetición de MusicXML en los informes de distribución del SDK

Para comprobar un informe de distribución actual se requieren los resultados de las pruebas de importación del tempo inicial y de las repeticiones de MusicXML. La comprobación estándar sigue admitiendo informes históricos con las pruebas registradas en su momento.

<a id="ostfpの反復取り込みをpython-conversion-apiで公開"></a>
## Exponer la importación de repeticiones en OSTFP mediante la API Conversion de Python

Antes de generar el candidato a guardar, se revisan la correspondencia de compases y los miembros afectados. Si el OSTFP tiene grabaciones, cada visita indica su intervalo en el archivo WAVE de origen. [API de importación de repeticiones en OSTFP](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

<a id="ostfpの反復取り込みをpython-sdkの内部に移設"></a>
## Trasladar la importación de repeticiones OSTFP al SDK de Python

El paquete de Python incluye la validación del archivo, la revisión de los intervalos de grabación y la preparación de candidatos de repetición. Los comandos de referencia de tempo y repetición comparten este código.

<a id="ostfpの反復候補を承認済みの入力から作る"></a>
## Preparar una repetición OSTFP a partir de entradas aprobadas

La implementación de referencia de OSTFP rechaza, antes de abrirlo, un archivo que cambió tras la vista previa y señala los valores que no se pueden representar en JSON. Volver a aplicar un plan existente devuelve los bytes originales del archivo.

<a id="musicxmlの反復をpythonのconversion-apiから取り込む"></a>
## Importación de repeticiones de MusicXML mediante la API Conversion de Python

El wheel incorpora la vista previa y la preparación de un candidato para importar una repetición de MusicXML a un Core independiente existente mediante un mapa explícito. Se conservan las API y los comandos de referencia existentes, y otra aplicación puede usar las funciones de Python. [API de importación de repeticiones](../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

<a id="musicxmlの反復を録音付きostfpでプレビュー"></a>
## Vista previa de una repetición de MusicXML en un OSTFP con grabaciones

Un proyecto con grabaciones PCM WAVE puede previsualizar los fotogramas de origen y el agotamiento de la ventana en cada visita. La preparación del candidato exige la misma vista previa revisada y conserva los bytes del WAV. [Importar repeticiones con grabaciones](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの反復候補をnpmとwheelで照合"></a>
## Verificación de candidatos de repetición de MusicXML con npm y wheel

El SDK de npm abre los candidatos Core y OSTFP producidos con el wheel de Python y comprueba el orden de las notas en ocho visitas y la conservación del WAV. Si cambia el mapa de compases después de la vista previa, Core independiente y OSTFP devuelven el mismo diagnóstico. [Importar una repetición de MusicXML](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの冒頭テンポと同じ位置にある強弱ペダルの省略を報告"></a>
## Aviso de omisión de dinámica y pedal en el tempo inicial de MusicXML

La dinámica de reproducción y las órdenes de pedal del mismo elemento sound que el tempo inicial se registran como omisiones. La conversión estricta no genera un candidato. Si se permiten omisiones, devuelve un candidato de tempo y la ubicación original. [Procedimiento de conversión de MusicXML](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="rustのcargoアーカイブを外部アプリから利用"></a>
## Uso del archivo Cargo de Rust en una aplicación externa

Las pruebas de grupos de API incluyen una partitura pequeña para poder ejecutarse desde el archivo Cargo local. La verificación de distribución también lee el título y el nombre de la pista desde un proyecto Cargo independiente. [Uso del SDK Rust en otra aplicación](../sdk/rust/README.md#use-the-crate-from-a-separate-application)

<a id="インストールしたc-sdkを外部プロジェクトから利用"></a>
## Uso del SDK C++ instalado desde un proyecto externo

En Windows, un proyecto CMake externo usó el SDK C++ desde otra ubicación para leer archivos OSTFP sin compresión y con Deflate. La configuración que solo incluye el lector ZIP también pasó. La verificación de distribución conserva el registro y el ejecutable del ejemplo externo. [Instalación del SDK C++](../sdk/cpp/README.md#use-the-installed-c-reader)

<a id="ostf-toolsの起動編集記録を配布検証の集約ジョブで照合"></a>
## Verificación de arranque y edición de OSTF Tools en el trabajo de agregación de distribución

Los registros de los tres ejecutores incluyen ahora el sistema operativo de captura. El trabajo de agregación verifica la confirmación de cierre, el guardado, la acción de deshacer y el reinicio tras un conflicto. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="外部ホスト検証にostf-toolsの終了応答を追加"></a>
## El cierre de OSTF Tools se añade a la verificación de anfitriones externos

Para Core independiente y OSTFP se verifica la edición y la acción de deshacer tras una confirmación válida, y que el estado se conserva ante un ID incorrecto o un rechazo. La solicitud recibida y la respuesta preparada por la herramienta se conservan para verificarlas de nuevo sin iniciar el anfitrión. [Verificación del arranque y la edición](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="ostf-toolsの接続終了を2つの参考ホストで確認"></a>
## Cierre de OSTF Tools verificado en dos anfitriones de referencia

Cuando la herramienta declara que admite la confirmación de cierre, los anfitriones de referencia de JavaScript y Python esperan su confirmación y salida correcta antes de previsualizar o aplicar la propuesta. Las 14 pruebas de Windows pasaron, incluido el cierre por EOF de las herramientas anteriores. Una confirmación incorrecta o rechazada o un vencimiento del plazo dejaron intactos la partitura, el punto de control SQLite y el estado de deshacer. Queda pendiente la verificación en DAW independientes y otros sistemas operativos. [Comportamiento de los anfitriones de referencia](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="portable-dspのrelease-dllでブロック処理時間を測定"></a>
## Medir el procesamiento de bloques de Portable DSP con la DLL Release

Un programa C independiente en Windows llamó de forma consecutiva a un FIR, un compresor con cadena lateral automatizada y un limitador con anticipación. En tres ejecuciones a 48 kHz con bloques de 256 tramas, la mediana de 20 000 bloques fue de 43,5 a 44,9 µs y el p99 de 138,0 a 148,2 µs. Los recuentos por encima del período de bloque de 5,333 ms fueron 1, 0 y 0. [Medición del montón en la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのdllをまたぐメモリー確保を検証"></a>
## Verificar el uso del montón en la DLL de Portable DSP

Con una compilación Debug de Windows se midieron el retardo, las rampas de ganancia, el FIR, la compresión con cadena lateral y el procesamiento y vaciado del limitador con anticipación mediante la API de C. La prueba observó asignaciones y liberaciones del CRT durante la preparación y destrucción del retardo, y ninguna durante el procesamiento preparado. [Medición del montón en la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのcハンドルを並行処理で検証"></a>
## Verificar manejadores C independientes de Portable DSP en paralelo

Tres hilos procesaron retardos de distinta duración con la ABI de C instalada en Windows. Cada manejador conservó su historial al alternar entre búferes intercalados y planares. Dos programas C anteriores enlazados con la ABI 1 produjeron la misma salida con la DLL de reemplazo. [Usar Portable DSP](../sdk/portable-dsp/README.md)

<a id="musicxml変換結果を配布監査に保存"></a>
## Guardar los resultados de conversión de MusicXML en la auditoría de distribución

La evidencia de distribución conserva los resultados de la conversión del tempo inicial para comprobar que coincidan en Windows, Ubuntu y macOS. Con tres entornos simulados, el verificador detectó resultados ausentes o modificados. [Procedimiento de verificación de la distribución](RELEASE_POLICY.ja.md)

<a id="冒頭テンポ変更後の録音クリップの出力を検証"></a>
## Verificar la reproducción de grabaciones tras cambiar el tempo inicial

Los cinco puntos de guardado OSTFP del host de referencia del SDK aportaron dos WAV cada uno. El motor de otro DAW procesó las diez pistas por separado a 48 kHz y se compararon con las muestras originales. A 100 BPM el inicio de la grabación pasó de la muestra 24 000 a la 28 800, y el de la sobregrabación pasó de la 36 000 a la 43 200. También coincidieron el desplazamiento en la fuente y el silencio final. [Verificación de la reproducción de grabaciones](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="保存済みの再生テンポを使うmusicxml取り込みを検証"></a>
## Verificar la importación de MusicXML con un tempo de reproducción guardado

El caso conserva los 108.125 BPM de un score Core 6.0 válido y añade una marca de negra con puntillo a 90. npm y wheel produjeron bytes idénticos. La entrada y cuatro resultados cumplieron el esquema público de Core. [Verificar el tempo inicial](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

Un DAW de Windows de otro repositorio abrió archivos Core independientes y OSTFP, cambió la velocidad de seis notas y guardó copias. Al reabrirlas, ambas partituras coincidieron y conservaron la línea de tiempo de reproducción y la indicación de tempo.

En el motor de reproducción sin conexión del mismo DAW se usó un instrumento de prueba que emite un pulso breve por cada Note On. A 48 kHz, una negra a 108.125 BPM situó el pulso en la muestra 26 636. Al conservar la indicación escrita y cambiar el tempo de reproducción a 120 BPM, el pulso pasó a la muestra 24 000. El PCM coincidió antes y después de añadir la indicación y antes y después de guardar en el DAW. Queda por verificar la salida física de audio y la reproducción con instrumentos normales.

<a id="conversionからostfpのスコアを取り出す"></a>
## Extraer el score de OSTFP desde Conversion

Los puntos de entrada de TypeScript y Python exponen la extracción del score. Un proyecto con recursos de audio permitió verificar los bytes del OSTFP original y del score extraído, así como la lista de miembros omitidos. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)
