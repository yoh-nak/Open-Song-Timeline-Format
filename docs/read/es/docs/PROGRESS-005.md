<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-005.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-005.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-005.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-005.md)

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

[Todos los registros](PROGRESS.md) · 401–500

<a id="2026-11-28--音声takeのsection束縛派生出自評価を保持"></a>
## 2026-11-28 — Su voz Take de la sección conecta, derivado, origen y evaluación.

Production Session 0.7.0 Audio Take Group se refiere a la sección y mantener el parentTakeId, origin, y las calificaciones de los candidatos en el OSTFP 1.4 conservar el resultado común. Utilizando los exámenes de referencia Sección y derivados existentes, se cruza la zona Sección y Grupo, y los padres del candidato están presentes en el mismo Grupo y los derivados no circulan. La fuente se trata de información almacenada, y la evaluación se verifica entre 0 y 1. Se han actualizado las especificaciones, las API y los ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Después de la edición de velocity, mantenía Production, incluyendo Sección, origen, origen y calificación, como un bit fuera de la hash de puntuación, y rechazó la autocirculación y la evaluación fuera de alcance de la Sección no resolvida. La reconstrucción de las distribuciones y la restauración de los productos reales de Studio no se realizaron.

En el siguiente proyecto, el Visit y el modo de juego que se especifica en el Plan de Desarrollo de Core 5.4.0 se ajustan con los límites de entrada existentes de Not Splitter. No se ha completado la compatibilidad de Notes Splitter con Performance Plan.

<a id="2026-11-28--音声compのライブ選択と履歴をscore編集後も保持"></a>
## 2026-11-28 — Mantener la selección y el historial de AudioComp en vivo después de la edición de Score

Mantener la política y el historial de elección en vivo de Production Session 0.7.0 en el OSTFP 1.4 Common Score Save. Reutilizar los exámenes de selección existentes para examinar el modo, los candidatos actualmente referibles, el peso, la repetición y la secuencia de historias. El ID de Comp eliminado en el pasado se mantiene en el historial. El almacenamiento no realiza la selección y no añade historias. Se han actualizado los diseños de estándares, API y ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. En el caso de las opciones con peso, la misma entrada de selección antes de la edición de velocity regresa el mismo resultado de selección y se mantiene un historial que incluye el Comp eliminado y otros bajos que no son los hashes de puntuación de la producción. Se rechazó el número de candidatos que no existieron. La reconstrucción de las distribuciones y la restauración de los productos reales de Studio no se realizaron.

Como siguiente proyecto, se confirmó el punto de auditoría existente para examinar la resolución de anchura Sección de Voice Take Group y el ID familiar del candidato. Verificar el alcance en que se puede mantener la información derivada y de evaluación del candidato.

<a id="2026-11-28--ostfpの有限visit別音声comp選択をscore編集後も保持"></a>
## 2026-11-28 — OSTFP limitVisit Comp de voz separada, mantenerse después de la edición de los resultados

Sesión de Production 0.7.0 para gestionar visitSelections almacenados con la edición de puntuación de OSTFP 1.4 que puede mantener el Plan de Desarrollo. Reutilizar la diagnóstico limitada de Visit existente para examinar la intersección de los planes, repeticiones y grupos de Visit. Su voz Take Group mantiene el estado de empleo almacenado y Visit especificaciones diferentes, sin reproducir activos o opciones. Se han actualizado las especificaciones, las API y los ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. En tres Visit que juegan la misma zona de puntuación, el sonido explícito, el empleo almacenado del grupo y las especificaciones comp explícitas se diferencian también después de la edición de velocity y la re-codificación, y el activo de rendimiento se resolvió con el mismo byte. Las referencias a Visit no existentes se rechazaron en el momento de la conservación. La actual gama de almacenamiento core de Note Splitter no incluye el Plan de Desarrollo. No se realizó el envío de los productos de la distribución y estudio.

Como siguiente proyecto, se confirmó el código SDK existente que verifica la secuencia de la manera de elección en vivo y el historial. Determina el rango de referencia que puede mantener la selección en vivo y el historial durante la edición de puntuaciones.

<a id="2026-11-28--ostfpのレンダー済み音声compをscore編集後も保持"></a>
## 2026-11-28 — Mantener el audio de OSTFP ordenado comp después de la edición de los resultados.

Production Session 0.7.0 ha añadido el modo renderedComp a la ruta de almacenamiento de puntuación común de OSTFP 1.4. La referencia de la salida, la colocación y el rango de marco, la separación con los activos candidatos, la vinculación local, el empleo y el estado de mutas se combinan con las pruebas existentes. Mantener el ranger y los activos de los candidatos, la configuración de salida, el estado de empleo, el registro de migración y actualizar las referencias de los resultados y la producción. El sonido no se reproduce durante el almacenamiento. Se han actualizado los diseños de estándares, API y ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Se confirmó que los resultados de la prueba de reproducción y los baitos WAV de ambos candidatos y rendidores coincidieron en la recopilación después de la división de notas y se negó a reutilizar el activo candidato al tiempo de almacenamiento. La historia de la voz, la igualdad sonora, la reconstrucción de los distribuidores y el viaje en los productos reales de Studio no se han verificado.

En el siguiente trabajo, se confirmó que la selección de Visit, la selección en vivo y el historial de selección de Voice Take Group fueron guardados y definidos como un estado distinto de Comp. Utilice el diagnóstico de Visit existente para determinar el alcance que puede mantener el ID de Visit y las contrataciones individuales después de la edición de Score.

<a id="2026-11-28--レンダー済みcompの候補素材再利用を診断"></a>
## 2026-11-28 — Diagnóstico de la reutilización del activo candidato de Comp.

Siguiendo las reglas de materialización de Comp de audio en 5.4.0, los dos validadores emiten rendered-output-reuses-source-asset si la salida de un Comp rendered de Production Session 0.7.0 reutiliza directamente un recurso candidato del mismo grupo. El diagnóstico señala esa referencia de salida. Actualizamos la especificación, la API y los ejemplos.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. En el caso de que se especificara la misma ID de activo, se dio un diagnóstico y se confirmó que no se dio este diagnóstico si se vincula un WAV local separado a los candidatos y las fuentes. La reproducción de sonido, la reconstrucción de las distribuciones y la restauración de los productos reales de Studio no se realizaron.

En el siguiente proyecto, se establece la gama en la que sólo se puede mantener el activo del candidato, la selección de comp, el registro de transferencia y el activo rendido a la hora de almacenar su actualización del anterior puntual. Se utilizan las conexiones de activos existentes y las pruebas estructurales. La separación de los activos no demuestra la historia del rendering ni el equivalente sonoro. El archivo de las editoriales Score con un rendido Comp sigue sin soporte.

<a id="2026-11-28--線形クロスフェード付き音声compの検証と保存"></a>
## 2026-11-28 — Verificación y almacenamiento de comp audio con crossfeed lineal

En la Sesión de Producción 0.7.0, el método de las regiones Comp, la salida de migración se respondió de la dirección de la fede a los candidatos cercanos. Si el candidato se acuerda dentro de la extensión declarada, se ajusta a la respuesta de marco, genes, y el resto del feed para la migración. La salida competitiva de la asignación no se resuelve y se diagnostica que no se puede confirmar la repetición si se repite el movimiento del mismo lado que el anterior fide.

En su siguiente proyecto, se añadió un traslado lineal que puede conectar con precisión el frame-gen feed de toda la salida sin falta de rango de salida a la ruta de almacenamiento de puntuación común de OSTFP 1.4. Los registros de la migración lineal y los activos sonoros mantienen el bit del texto original. Se han actualizado los diseños de estándares, API y ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Si el gen de un lado del crossfeed solo cambia a 3 dB, se reportará la diferencia y se rechaza el almacenamiento. En los ejemplos que respondieron con precisión, los resultados de la prueba de reproducción de Tick 920 y los bajos de WAV coincidieron después de la división y la re-crutación de notas. A continuación, vamos a analizar el resultado de la salida realizada y el tratamiento de la historia. El rendimiento, la reconstrucción de las distribuciones y el envío de los productos reales de Studio no se han realizado.

<a id="2026-11-28--クロスフェード外の音声comp出力を個別に照合"></a>
## 2026-11-28 — La salida de la composición sonora fuera de CrossFed se adaptará individualmente.

En la Sesión de Producción de Migración 0.7.0 Regions Mode Comp, ambos SDK se unen en el marco de activos, genes y fíos para una opción de fuente que no cruza con la ventana de Migración. Las ventanas y las ventanas se consideran intervalo medio abierto. Se han actualizado los diseños de estándares, API y el alcance de respuesta.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Convertir sólo la salida de la tercera zona después de la migración en -3 dB, se informó de crop-gain-differs y se confirmó que no se informó en genes iguales.

En el siguiente proyecto, se responderá a los candidatos cercanos que están cerca de la salida de la ventana de migración, examinando el marco de activos y el feed de migración. Responder el marco de la salida que cruza la ventana de migración, almacenar el com de migración, reconstruir las distribuciones y viajar en los productos reales de Studio no se realizó.

<a id="2026-11-28--音声compの線形遷移を含む出力範囲を検証"></a>
## 2026-11-28 — Verificar el rango de salida que incluye la migración lineal del Comp de sonido

En la Sesión de Producción 0.7.0, el Validator de las Regiones de Comp, además de las ventanas cross-feed existentes, repetir y comprobar que las columnas entre las zonas de salida cubren sin exceso la elección de fuente. La repetición sólo se conta una vez. Se reportan las exportaciones fuera de la extensión de fuentes o de deficiencias como transition-output-coverage. Actualizó el proyecto de normas y el alcance de API.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. En los ejemplos de 40 Tick declarados, incluidos los crossfeeds, no se dio un nuevo diagnóstico a la gama completa de salida y se confirmó que se reportó una deficiencia de 1 Tick antes de los crossfeeds.

En el siguiente proyecto, se confirmó que los exámenes de corte existentes no resolveron la respuesta de marco de cada candidato en el comp trasladado. Antes de avanzar en el almacenamiento, cada salida extendida en la ventana de migración se adaptará a los candidatos anteriores, combinando el marco de activo y el gene, y el feed de migración. El almacenamiento de la compa, la reconstrucción de las distribuciones y el viaje a los productos reales de Studio no se realizaron esta vez.

<a id="2026-11-28--ostfpの複数区間compの出力と無音を保持"></a>
## 2026-11-28 — Mantener la salida y el sonido de comp multi-zona de OSTFP

En la Sesión de Producción 0.7.0, el método de las regiones sin migración Comp permitió que varias zonas de fuente y sin sonido pudieran ser tratadas con el almacenamiento de puntuaciones comunes de OSTFP 1.4. La salida se ajusta a la orden de Tick y requiere cubrir las zonas de fuente sin exceso. Las pruebas existentes para el respaldo de marco, genes, fíos, elecciones y muertes se seguirán aplicando. Actualizado el diseño, API y los ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Los resultados de la prueba de reproducción de Comp almacenada antes de la división de notas coincidieron, confirmando que el área de sonido se va a vacío desde el comienzo de la zona sin sonido de Tick 920 y rechaza la salida que sólo cubre la zona de fuente hasta el medio del camino. La reconstrucción de las distribuciones y la restauración de los productos realistas de Studio no se realizó esta vez.

Como un siguiente proyecto, los exámenes de migración lineal existentes confirmaron que la zona de reproducción de la salida y la fede de ambos lados se conectan. Si se admite la migración, es necesario integrar las repeticiones declaradas en la resolución de la falta y mantener la verificación de la respuesta de los cadros de cada salida. El rango de trabajo se mantiene en un trabajo diferente.

<a id="2026-11-28--ostfpの単一区間compの出力と選択を保持"></a>
## 2026-11-28 — Mantener la salida y la elección de comp entre una zona de OSTFP

Production Session 0.7.0 ha añadido el Comp de sonido almacenado a la OSTFP 1.4 sin un solo espacio, modo de regiones y transferencia. Si el grupo está cubierto por las zonas Comp y la salida, el candidato selecciona una salida independiente y 0 en las zonas sin voz. Utilice los exámenes de corte existentes para exigir que el marco, genes y fíos del candidato y la salida coincidan y que la elección y el mutante se integren. Se han actualizado los diseños de estándares, API y ejemplos de uso.

Se utilizaron 58 edificaciones de TypeScript y 47 de Python. Antes de la división de notas, la salida de Comp electo y los resultados de la prueba de reproducción del candidato coincidieron, y las diferentes fuentes de genes rechazaron el almacenamiento. La renovación de los productos sonoros, la reconstrucción de las distribuciones y el viaje a los productos reales de Studio no se realizó esta vez.

En este caso, se ha comprobado el control de comp existente. El examen de corte evalúa la respuesta de cada marco de salida. Para responder a varias zonas, además, asegúrese de que las zonas de fuente de cada fuente están cubiertas de manera insuficiente y no se colocan fuentes de fuente entre las zonas sin sonido antes de guardar. Las fuentes de transporte, transferencia y rendimiento están fuera del alcance de esta ruta de conservación.

<a id="2026-11-28--ostfpの未採用音声take候補をscore編集後も保持"></a>
## 2026-11-28 — OSTFP no aceptado sonido Take candidato después de la edición de puntuación

En la Sesión de Producción 0.7.0, la lista Comp es vacía y ActiveCompId ha añadido el grupo Take de voz null a la ruta de almacenamiento de puntuación común de OSTFP 1.4. Reutilizar las elecciones existentes y evaluar el ID de los candidatos, para comprobar los canales de propiedad, mutos, intervalos de semicondutores, repeticiones entre candidatos y grupos. Los candidatos con vinculación Section, elección en vivo Visit, historial de elección, derivados o calificaciones no están incluidos en este rango. Se han actualizado los diseños de estándares, API y ejemplos de uso.

Se utilizaron 58 edificaciones de TypeScript y 47 de Python. En la recopilación después de la división de notas, se confirmó que el área de grabación permanecía como candidato y que los resultados de la prueba de reproducción coincidían con antes de la edición. El grupo de 1 Tick reveló que el candidato se negó a diagnosticar con referencia al candidato. La reconstrucción de las distribuciones y la restauración de los productos realistas de Studio no se realizó esta vez.

Como proyecto siguiente, se confirmó el punto en el que se solucionó la salida de comp de los SDK existentes que se realizaron separadamente de la zona candidata y se examinó el corte de marco y la repetición de la salida. El mantenimiento de comp en el momento de la conservación se extiende después de un análisis de referencia de salida efectiva, corte y selección. La aplicación de los renderes de almacenamiento y mantenimiento con salida comp no se respalda.

<a id="2026-11-28--ostfpの単独音声領域をscore編集後も保持"></a>
## 2026-11-28 — Mantener el área de sonido individual de OSTFP después de la edición de puntuación.

Production Session 0.7.0 ha añadido un solo área de audio de Track o Audio Track a la ruta de edición de puntuación común de OSTFP 1.4. Testar la vinculación a los activos locales, las zonas de Tick semi-abiertas, el rango de marco de fuente, la alimentación, el modo de reproducción y la política de pico. Mantener el área de sonido y los bajos de los activos y actualizar las referencias de hash de Producción de puntuación. Actualizó los diseños, manuales, API y ejemplos de uso.

Se utilizaron 58 edificaciones de TypeScript y 47 de Python. Tras la división de notas en ambos SDK, Tick 799, 800, 920 y 1040 obtuvieron el mismo resultado de la prueba de reproducción. El área que exige dos cuadros para el activo de un marco se negó. La renovación de los productos sonoros, la reconstrucción de las distribuciones y el viaje a los productos reales de Studio no se realizó esta vez.

En el siguiente proyecto, se confirmó la clasificación de las áreas sonoras administradas por SDK como candidate·selected-comp·inactive-comp y el examen de corte de cadros de Comp. Para avanzar a la conservación con Take/Comp, se determina el alcance en el que se puede mantener la integridad de la selección almacenada y la referencia de todo el candidato. La valoración de la valoración de la valoración se evalúa por separado.

<a id="2026-11-28--ostfpの未使用音声素材をscore編集後も保持"></a>
## 2026-11-28 — Mantener el activo de audio no utilizado de OSTFP después de la edición de Score

Production Session 0.7.0 ha añadido el audioSource inutilizado a la ruta de almacenamiento de puntuación común OSTFP 1.4 sin dispositivos o áreas sonoras. Verificar la declaración de muestreo de esquemas fiables y resolver los límites locales Manifest claros con la conexión de activos existentes. Se trata de la declaración y el mantenimiento de los buques de almacenamiento, no hace decodificación de voz. Actualizamos los ejemplos de proyectos, API, manuales y activos.

Se utilizaron 58 edificaciones de TypeScript y 47 de Python. En las entradas con un WAV monoral de 1 marco, se comprobó que el resultado de la división de notas coincide con la edición única y puede resolver el mismo bito de voz después de la re-codificación y rechaza la declaración de la tasa de muestra 0. La reconstrucción de las distribuciones y la restauración de los productos realistas de Studio no se realizó esta vez.

En la siguiente fase, se comprobaron el audioRegions de esquema fijo y el SDK de inspectPlayback. El área normal se refiere al conjunto de coeficientes Tick y el rango de marco de los activos. Al ampliar la gama de almacenamiento, asegúrese de elegir la misma zona y el tiempo de reproducción antes de editar, y las áreas bajo control de Take/Comp y los ranger de almacenamiento se evaluarán separadamente. El almacenamiento de la zona sonora no se realiza.

<a id="2026-11-28--ostfpのproduction添付資料をscore編集後も保持"></a>
## 2026-11-28 — Mantener los anexos de Production de OSTFP después de la edición de Score

Sesión de producción 0.7.0 `purpose: "other"` Se permitió el activo en la ruta de edición de puntuación común de OSTFP 1.4 sin dependencia de reproducción. Confirmar el campo de declaración de Production, dentro del mismo documento de Manifest 1.4 `productionAsset` El problema se soluciona mediante un examen de activos existente. Los activos de uso separado y sin vinculación explícita se diferencian en la consulta previa. Actualizar las referencias de hash en Score Production y mantener la declaración, la vinculación y el bito del activo. Actualizado el proyecto, API, manual y los ejemplos de vinculación de activos.

Se utilizaron 58 edificaciones de TypeScript y 47 de Python. Se ha confirmado el rechazo de la misma configuración ZIP, excepto la división de notas, la adición de escala, la re-codificación del almacenamiento de velocidad y la vinculación con los anexos. La reconstrucción de las distribuciones y la restauración de los productos realistas de Studio no se realizó esta vez.

En el siguiente caso, la producción estándar 0.7.0. `audioSource` Verificado que se requiere la tasa de muestra, el número de cuadros, el número de canales y el tipo de medios después de desencadenar. A continuación, se limitará a los activos sonoros no utilizados para determinar el alcance de prueba de declaraciones y la vinculación local. La aplicación de las zonas sonoras y los rangeres de mantenimiento se evalúan de manera diferente.

<a id="2026-11-28--ostfpのミキサーオートメーション付きscore保存"></a>
## 2026-11-28 — OSTFP mixer con automatización de los resultados de almacenamiento

Production Session 0.7.0 permitió mantener la automatización de canal y envío con la escritura de puntuación común en OSTFP 1.4. Ambos SDK verifican el campo de autorización de los objetos y puntos de la línea y la solución de referencia, el área de valor y el orden por los evaluadores existentes. Los dispositivos están fuera de los objetivos. Como un proyecto siguiente, la libre descripción de la misma Production y una lista clara de dispositivos vacíos también se añadió a los objetos de mantenimiento. No hay nuevos esquemas ni transiciones.

Se utilizaron 58 edificaciones de TypeScript y 47 de Python. En el ejemplo común, los valores de Tick 480 antes de la re-codificación coincidieron y se confirmó que el gen-6 dB se desactivó, se rechazó la designación de los semillas no existentes y se mantuvieron fuera del hash de puntuación de Production. La reconstrucción de los distribuidores y la restauración de los productos realistas de Studio no se realizó esta vez.

A continuación, se trata de la declaración de activo de Production. El objetivo del esquema estándar distingue entre pluginState, renderedAudio, audioSource y otros. No se utiliza para la aplicación de los renderes de mantenimiento en las rutas que heredan, y el primer candidato a considerar la reincorporación será el local other asset que no se refiere a la reproducción. Antes de responder, es necesario la unión entre el manifiesto y la identidad del activo.

<a id="2026-11-28--ostfpのscore編集でbusとセンドを保持"></a>
## 2026-11-28 — Mantener el autobús y el sando en la edición de puntuación de OSTFP

Production Session 0.7.0 cumple con los reglas de salida y entrega de materiales fiables 5.4.0. Expandir el recorrido de edición de puntuación común de OSTFP 1.4 para traer a los maestros de buses sin dispositivo, que combinan las referencias de puntuación, la forma de puntuación, la solución de referencias de salida y puntuación y la no circularidad. Se utilizan reinicios comunes para la división de notas, la adición de escala y el almacenamiento de velocidad. Production mantiene otros bajos que no son los hashes de puntuación, mientras que Manifest actualiza los hashes de puntuación y de producción. Los defectos de referencia y la circulación se reportan como produc-routing-invalid en la consulta previa.

Se utilizaron 58 edificaciones de TypeScript y 47 de Python. En el caso de que Track tenía un antecedente a Bus, verificó la recopilación y el mantenimiento de los buques, rechazando el auto-circuito del Bus y la salida no existente. La entrega de los productos de estudio y la entrega de los productos de estudio no se ha realizado esta vez.

En el siguiente proyecto se comprobaron la automatización de Production 0.7.0 y los evaluadores de ambos SDK. El canal/envio puede ser objeto de una identificación mantenida, pero el dispositivo/deviceControl/audioRegion está fuera de este espacio de almacenamiento. Si el mismo ID de envío se encuentra en varios canales, el objeto será eliminado por el evaluador. Al ampliar el rango de almacenamiento, examinar la forma de la línea con los propietarios unificados y comparar las calificaciones con los candidatos que han re-classificado manteniendo el Tick de puntuación. El almacenamiento automático no se realiza.

<a id="2026-11-28--note-splitterの確率とベロシティ偏差"></a>
## 2026-11-28 — Las probabilidades de la velocidad y las diferencias de la velocidad de la nota.

En la división de notas de Core 5.4.0, las probabilidades claras de 0 y 1 y la desviación de velocidad relativa son superadas por ambos SDK. El abandono se mantiene. Las probabilidades intermedias, las desviaciones sin la velocidad original, y las propuestas de que el punto final fuera del alcance en cualquiera de las pronunciaciones se rechazan. OSTFP 1.4 también utiliza la misma grabación de puntuación. Actualizado el proyecto, API, manual y ejemplos de retorno.

En el siguiente trabajo, se examinó el portátil DSP de 5.4.0 § 13 y el caso fijo 05. Debido a que la zona de fuente del ranger de mantenimiento no es la misma sino que representa la pronunciación después de la edición, explicó con base en el rechazo existente de Companion y confirmó el rechazo de los casos fijos 03-05, en ambos SDK. A continuación, se identifica el rango de almacenamiento que no depende de los renderes.

Se utilizaron 58 edificaciones de TypeScript y 47 de Python. La reconstrucción de los distribuidores y la restauración de los productos realistas de Studio no se realizó esta vez.

<a id="2026-11-28--production-session付きostfpのnote-splitter保存"></a>
## 2026-11-28 — Salva el Notes Splitter de OSTFP con la sesión de producción

La división directa de notas de Core 5.4.0 se aplicó también a OSTFP 1.4 con la Sesión de Producción 0.7.0 solo para el itinerario de seguimiento y maestro. Compartir los test de Companion existentes y reiniciar las conexiones en ambos SDKs para actualizar las referencias de puntuación en Production y la puntuación de puntuación SHA-256 en Manifest. En el punto de división, la velocidad de lanzamiento explícita de la nota anterior será transferida y se mantendrá descuidada. Actualizado el proyecto, los materiales de API, los manuales de desarrolladores y la gama de respuesta.

Se han realizado 13 ediciones de TypeScript y 11 ediciones de Python. Reeditar, mantener los bajos de activo, que el contenido fuera del hash en Production es el mismo, rechazar Production con extensión de estudio, y heredar la velocidad de lanzamiento 0. No se realizó la verificación de los materiales de distribución y el envío de los productos de estudio. A continuación, se define el significado de la probabilidad y la desviación de velocity de la nota y se trata de Production con referencia en un trabajo distinto.

<a id="2026-11-28--ostfp-14のnote-splitter保存"></a>
## 2026-11-28 — OSTFP 1.4 Notes de división

A ambos SDK se añadió una API pública que aplica la división de notas de un solo core en OSTFP 1.4 sin Companion. Coloca el identificador de ZIP original y actualiza el hash de puntuación de Manifest para mantener el activo local. Se han realizado 13 ediciones de TypeScript y 11 ediciones de Python. Se confirmó que el resultado después de la división coincidió con los resultados de almacenamiento de un solo core y se negó a introducir antiguos identificadores ZIP y documentos Companion.

En el test de distribución offline, se instalaron aisladamente las distribuciones npm y Python wheel. Los dos SDK reencargaron los OSTFP divididos entre sí y el bit completo de Score coincidió. A continuación, se considerará la regla de herencia de las propiedades de Routing y de la reincorporación en caso de rotación dedicada a la producción. El producto real con la herramienta de estudio no se ha verificado.

<a id="2026-11-28--単体coreのnote-splitter保存候補"></a>
## 2026-11-28 — Notas de un solo core de los distribuidores de nota.

Se ha añadido API a TypeScript y Python para generar un solo candidato de almacenamiento de Core 5.4.0. Compatible con el SHA-256 de la anterior puntuación y solicite el rango de notas para seleccionar el clip especificado. Configure el antiguo ID para la pronunciación inicial y el nuevo ID verificado para la pronunciación adicional. El objeto es una nota directa básica que no depende y se trata de una nota directa sin respuesta si está relacionado con la desviación de la nota del objeto o con las letras, harmony, Take Group, etc.

Se han realizado 13 ediciones de TypeScript y 11 ediciones de Python. Mantener el picado de la nota anterior, asegurar que los bajos fuera de la nota de cambio de la opción coinciden y rechazar las notas con desviación de velocity. A continuación, conectar este rango limitado a OSTFP 1.4 sin Companion para ver el camino entre la retención y la distribución de los activos SDK. La entrega de los productos con el estudio no se ha verificado.

<a id="2026-11-28--note-splitterの改訂照合とid割り当て"></a>
## 2026-11-28 — Recopilación de la nota de reparto y identificación.

En TypeScript y Python SDK se añadió una API de creación de candidatos confirmados que permitió el antiguo ID de nota en la primera pronunciación, en consonancia con la modificación de la propuesta. Para la pronunciación adicional, se asignará el nuevo ID reservado por el anfitrión a su orden de sugerencia. Se rechaza el conflicto con los ID existentes y reservados o la incompatibilidad entre los números de ID. La lista de pronunciaciones vacías se excluye del candidato confirmado. Actualizamos las especificaciones y las referencias de API.

Se han realizado 12 edificaciones de TypeScript y 10 de Python. Conservación del antiguo ID, modificación antigua, conflicto con el ID existente y seleccionado, falta de ID confirmado. A continuación, se establece la gama segura de almacenamiento de un solo clip y se implementa una ruta de almacenamiento que puede mantener las propiedades y las referencias. La entrada de los resultados y el viaje con los productos reales están fuera de este rango de verificación.

<a id="2026-11-28--note-splitterの発音提案契約"></a>
## 2026-11-28 — Propuesto de pronunciación de Note Splitter

El estudio `NoteSplitPlan.h` y `SectionToolEdits.cpp` Se ha referido y se ha descrito en el proyecto de OSTF Tools la conexión entre la pronunciación generada y la zona de nota anterior que el anfitrión mantiene. Añadió un API público para testar propuestas JSON de hasta 65,536 bits en TypeScript y Python. Se ha verificado el orden, la repetición, el alcance de las notas anteriores, la velocidad y el ID de selección, y la lista de pronósticos vacíos no ha cambiado.

Se han realizado 12 edificaciones de TypeScript y 10 de Python. En un ejemplo común, aceptó el vacío entre la pronunciación y la coherencia del final, y rechazó el ID extra selectivo, el espacio de repetición, la velocidad excedente entre el área anterior y el espacio de rango. A continuación, se cumplen las reglas de mantenimiento de la modificación antes de guardar, el nuevo ID de notas y las referencias existentes. La generación de pronósticos, la escritura de puntuaciones y el viaje de los productos Studio están fuera de este rango de verificación.

<a id="2026-11-28--非採用compの出力noteをostfpへ保存"></a>
## 2026-11-28 — Salva la nota de salida de comp no empleada en OSTFP

En ambos SDK, la edición de notas de salida de Comp explicada se enlaza a la memoria con la revisión de Companion de OSTFP 1.4. Coloca el identificador de ZIP original para actualizar la referencia de la producción dedicada a la ruta que corresponde al Manifest desde el resultado final. Publicado en el Proyecto OSTF Tools y en la referencia API.

Se han ido a través de la construcción de TypeScript y de 56 y de Python. No empleado Comp editado OSTFP sintético reabierto, la esperanza de almacenamiento individual coincidió con el bit completo con el Score, la actualización de hash establecida de Production, la rechazo de los antiguos identificadores ZIP. En el primer ensayo de TypeScript, la repetición del nombre de las variables de prueba fue corregida y todas las cosas fueron reexecutadas. El siguiente trabajo en el estudio. `NoteSplitPlan.h` y `SectionToolEdits.cpp` Conocer los límites de la nota de división. A continuación, se procede al contrato de entrega de la pronunciación después de la selección de snapshots y la división. La versión del producto real no se ha verificado.

<a id="2026-11-28--非採用compの出力noteをcoreへ保存"></a>
## 2026-11-28 — Salve la nota de salida de comp no empleada en Core

A ambos SDK se añadió una API pública de Core 5.4.0 que aplicaba la modificación de velocity a las notas de salida de Comp especificadas por el anfitrión. Combinar el identificador del anterior Score y comprobar los valores antes de la elección y la modificación en las rutas de almacenamiento existentes. La referencia de la API SDK y el proyecto de OSTF Tools han añadido un contrato para guardar sin cambiar el estado de empleo.

Se han realizado 11 ediciones de TypeScript y 9 ediciones de Python. En el caso sintético, los valores de la nota de salida de un comp no adoptado fueron de 60 a 74, y los bajos de archivo que no se modificaron coincidieron. Se negó a confirmar el valor después de la descarga y se entregó la nota de Comp de empleo como objeto de edición de Comp no de empleo. A continuación, se conecta al archivo con la revisión de la compañía de OSTFP 1.4. El proceso de redacción con el producto real no se ha verificado.

<a id="2026-11-28--明示指定したcompの出力note所有者"></a>
## 2026-11-28 — Explicadamente designado propietario de la nota de salida de Comp.

El estudio `SectionToolEdits.cpp` Crea un candidato a partir de una proyección de comp sin empleo y entrega un ID de comp durante la edición. Tanto el SDK como el Comp. `outputClipIds` Se ha resuelto la nota de selección y se ha añadido un API que devolve el Track, Clip, Note ID y la velocity original. No se escribe de nuevo en la nota de fuente, y los compes no empleados también se leen con un ID explicado. Actualizó el proyecto y la referencia API.

Se han realizado 11 ediciones de TypeScript y 9 ediciones de Python. En el caso sintético, se negó a indicar erroneamente la fuente de nota. En el caso de los estudios Core 5.2.0, se `compA` y `n4` El `outA`No recibe. `compB` y `n6` El `outB` En ambos casos, el SDK se unió y el valor inicial era de 95. A continuación, en la versión de almacenamiento, verifique que el estado de empleo y la nota de fuente se mantienen al editar un comp no empleado. El proceso de redacción con el producto real no se ha verificado.

<a id="2026-11-28--compのソースnoteと出力noteの明示リンク"></a>
## 2026-11-28 — Enlaces de fuente de Comp y enlaces de salida de Comp.

Ambos SDK fueron declarados como Core 5.2.0/5.4.0 opcional Comp `noteLinks` Se añadió una API pública para obtener. El control Take Group con límites superiores existente combina ambos extremos de los enlaces y mantiene el orden de declaración de los enlaces. El SDK no selecciona automáticamente el lugar donde se escribe utilizando un enlace. Actualizó el proyecto de OSTF Tools y las referencias API.

Se han realizado 11 ediciones de TypeScript y 9 de Python. El estudio `03-midi-take-comp.ostf` y `compA` y `n1 → n4` y `n3 → n5`、`compB` En la lista de los dos, los SDK han devuelto la lista. Se rechazó el enlace a la nota de salida que no existe en el caso sintético. A continuación, el estudio. `SectionToolEdits.cpp` Se trata de una ruta para proyectar un comp no empleado y crear un candidato de edición, que coincide con la entrada real. La entrega de los productos no ha sido verificada.

<a id="2026-11-28--studioのcore-52コンピング例を限定読み取り"></a>
## 2026-11-28 — Leer más sobre Core 5.2 de Studio

Para resolver las referencias de Comp en Core 5.2.0, se reutilizó el test de Take Group con límites superiores existentes. El estudio `tests/fixtures/ostf52/03-midi-take-comp.ostf` Los dos SDK se han identificado. `compA` y `[0,1920)`／`[1920,3840)` y,`compB` y `[0,3840)` Se resolvieron de acuerdo. El último comprobó las especificaciones claras diferentes de la toma de comp en el momento del almacenamiento. Las versiones antiguas están limitadas a esta ruta de lectura y las versiones almacenadas no se han modificado.

Se han ido a través de la construcción de TypeScript y de 56 y de Python. A continuación, la respuesta de las notas de salida de Comp y las notas de fuente se ajusta a la preparación de edición de Studio. Estudio de almacenamiento actual. `globalTools` La actualización del producto no se ha verificado.

<a id="2026-11-28--coreのcomp選択と参照を検査して編集範囲を取得"></a>
## 2026-11-28 — Verificar la selección de comp y las referencias de Core para obtener el rango de edición.

A TypeScript y Python se añadió un API que devolvió la zona de propiedad de edición de los bits de puntuación de Core 5.4.0 y Take Group y Comp ID especificados por el anfitrión. Si se reutilizan las pruebas de Take Group con límite superior existentes y incluyen referencias de Take/Clip no solucionadas, se niega a crear un rango de edición. El contrato se publicó en el Proyecto de OSTF Tools y en la referencia SDK API.

Se han realizado 11 ediciones de TypeScript y 9 de Python. Se ha confirmado en el Cuerpo sintético la negativa de la correcta entre las dos zonas de fuente comp y los clips no existentes. El estudio `tests/fixtures/ostf52/03-midi-take-comp.ostf` Es Core 5.2.0 y no se utiliza para la verificación de la ruta 5.4.0. A continuación, la diferencia con el ejemplo antiguo, y el actual Studio salvó Comp o `globalTools` Verificar los resultados de la entrada.

<a id="2026-11-28--core-compの採用区間を編集所有者へ変換"></a>
## 2026-11-28 — Convertir las áreas de empleo de Core Comp en propietarios editados

La selección de Score Comp y Core. `compRegions` En ambos SDK se añadió una API que convertiría la zona de fuente de Comp seleccionada por el anfitrión a la zona de propiedad de Track, Clip y Take. Se cambió el ejemplo de prueba común en el formato Comp Region y se conectó a la ruta hasta el rango de Sección, la extracción de candidatos, el plan de edición y la re-lead/OSTFP. La solicitud de interrupción de la zona sin sonido se niega como no resuelto por el editor.

Se han realizado 11 ediciones de TypeScript y 9 de Python. A continuación, se refiere a las referencias de Comp y Take-Clip en el Coro que está guardado por Studio. Este es el caso de los productos de estudio y de los estudios. `globalTools` No se realizó el examen de los casos actuales de conservación.

<a id="2026-11-28--studio旧デモのproduction拡張読み取り"></a>
## 2026-11-28 — Estudio de la antigua demostración Production Extension

OSTFP 1.1.0/Core 5.1.0/Production 0.4.0 ha añadido una ruta de lectura dedicada a ambos SDK. ZIP, el hash y la versión de Producción de puntuación, la referencia de puntuación de Producción y los resultados. `legacy-production` como lo distinguimos. La verificación y la escritura de toda la antigua forma se han quedado fuera de este rango.

El estudio `examples/demo-songs/first-light-vector.ostfp` Los dos SDK reportaron la misma extensión de Production SHA-256 y Studio Host. Por ejemplo. `globalTools` No, el número de OSTFP 1.4 sintético fue registrado como un resultado distinto. El proyecto de TypeScript y los 11 objetos, 9 objetos de Python pasaron, y el hash de Production también se negó. En la siguiente forma actual. `globalTools` Verificar los ejemplos de almacenamiento de Studio y la información de computación real.

<a id="2026-11-28--studio保存例の版確認とホスト拡張の照合ツール"></a>
## 2026-11-28 — Configuración de la versión de los ejemplos de almacenamiento de estudio y la extensión de host.

Se han investigado 159 OSTFP que leyeron Manifest en el folleto de trabajo de estudio. OSTFP 1.4.0 incluye la extensión de alojamiento de estudio y,`globalTools` No se encontraron ejemplos no vacíos. Por ejemplo, `examples/demo-songs/first-light-vector.ostfp` y `org.ostf.studio` Incluso la extensión de la versión 1.0, OSTFP fue 1.1.0/Core 5.1.0.

`tools/check_studio_host_extension.mjs` Añadió y probó el mismo archivo en TypeScript y Python para que no hubiera extensión, la identificación de bit completo de Production, y el número de herramientas. En OSTFP 1.4.0 sintético, el número 1 coincide, y los ejemplos de estudio anteriores son ambos SDK. `SDK.UNSUPPORTED_FORMAT` Se ha hecho. A continuación, obtendrá un ejemplo de almacenamiento del formato objeto de la actual Studio para comprobar la extensión de host y el comping. La entrega de los productos no ha sido verificada.

<a id="2026-11-28--ai開発ツール向けのdawostf-tools共通ガイド"></a>
## 2026-11-28 — Guía común de DAW-OSTF Tools para herramientas de desarrollo AI

En el caso de los idiomas GitHub, SDK y README.`docs/AI_DEVELOPMENT_GUIDE.ja.md` Se hizo para seguirlo. DAW compartió los procedimientos de inicio de los almacénes, hostes y plugins de herramientas, así como las solicitudes y las confirmaciones de conformidad que pueden ser enviadas a Codex y Claude Code. SDK y muestras se manejan conjuntamente en el registro actual. En la etapa de la distribución oficial, se añade una pantalla que ha obtenido, instalado, leído Core y OSTFP y realizado la verificación VST3. Esta vez se ha verificado el enlace de los documentos y no se ha hecho ninguna revisión de la operación SDK y la captura de la pantalla para la distribución.

<a id="2026-11-28--studio-productionホスト拡張の読み取り"></a>
## 2026-11-28 — Lea la extensión de Studio Production

La última vez `hostData` Se trata de una variable en el estudio. Los campos que se almacenan en OSTFP son de Production. `hostExtensions` Y el estudio es `org.ostf.studio` La versión `1.0` en `data.globalTools` almacenar el. Tanto los SDK como las versiones han obtenido pagos de espacio y nombre, y han añadido una API dedicada a la lectura que devuelve el documento de producción y el antiguo byte de ZIP.

Se han realizado 11 ediciones de TypeScript y 9 de Python. Formato de estudio sintético. `globalTools` Lea y confirma el rechazo a la conservación de la escala, incluyendo el antiguo documento y el bit completo de ZIP, no detectado en versiones diferentes y la extensión de dependencia no confirmada. A continuación, el estudio se refiere a los ejemplos y la información de computación real que ha guardado. La reaplicacin del estado de plug-in y el viaje de almacenamiento de los productos reales no se han verificado.

<a id="2026-11-28--ルーティング専用productionを伴うscale追加保存"></a>
## 2026-11-28 — Salvación adicional de escala con la producción dedicada a la ruta

En ambos SDKs, se aplicó también la prueba de Companion verificada en el almacenamiento de velocity y la reincorporación de escala. En Track Master solo rotación dedicada Production 0.7.0 actualiza el hash de puntuación y los documentos de producción de Manifest, y mantiene otros producciones y activos. Actualizamos la referencia de API de SDK y el proyecto de herramientas de OSTF.

Se han ido a través de la construcción de TypeScript y de 56 y de Python. Combinando los bajos y hash de la producción sintética, en el caso fijo 03-05, se confirmó la rechazo por parte de la compañía fuera del objeto. El siguiente trabajo, en el estudio. `src/ui/OstfpPreview.cpp` y `globalTools` El nombre del espacio de la producción. `hostData[].data` Asegúrese de que se conserva y se recupera. A continuación, verifique la conservación de estos datos con ambos SDK. El tiempo de conservación del producto real no se ha verificado.

<a id="2026-11-28--採用takeの候補からostfp再読み込みまでの共通試験"></a>
## 2026-11-28 — Examen común de la recepción Take desde el candidato hasta la reaprendización de OSTFP

`sdk/fixtures/tool-adopted-velocity-cases.json` Se añade un ejemplo de prueba que muestra las áreas de propiedad del estudio. Después de resolver el rango de secciones, convertir Tick 320 en el clip a Score Tick 800, elegir Take de empleo, pre-reacción de escritura directamente a Clip de los propietarios de la previsión, comprobar el almacenamiento de core y OSTFP en ambos SDKs. Asegúrese también de mantener notas y activos en el paquete.

Se han ido a través de la construcción de TypeScript y de 56 y de Python. A continuación, se adaptará la información de computación real de Studio a la API de prueba y se examinará las condiciones en que se puede vincular de nuevo la producción dedicada a la ruta con el almacenamiento de escala. Este es un ejemplo común de datos sintéticos y no se ha verificado el tráfico de los productos de Studio y de terceros DAW.

<a id="2026-11-28--採用takeの提案をclip一括編集に変換"></a>
## 2026-11-28 — Convertir las propuestas de Take en un clip de edición.

A ambos SDK se añadió un API que distribuyó los candidatos y propuestas de elección con propietarios directamente a la entrada de clips designada por el anfitrión. Resumir los mismos cambios de escritura en una edición de clip y rechazar la repetición de Notas sin candidato, incompatibilidad de valores originales, falta de escritura y notas de la misma dirección. La prueba requiere el mismo ID de notas antes de escribir, y el almacenamiento de core/OSTFP existente reincorpora la propiedad real y el valor original.

Se han realizado 11 ediciones de TypeScript y 9 de Python. Se separó el mismo ID de notas de diferentes Take en diferentes clips y se negó a que ambos se dirigieran hacia la misma nota si uno se descuida de los directores. A continuación, se utilizan los ejemplos de la toma de empleo cerca de Studio para hacer un examen de adecuación continuado desde la solución de candidaturas hasta el almacenamiento y la reapertura. El viaje con el producto real no se ha verificado.

<a id="2026-11-28--採用takeの所有区間と編集候補noteの照合"></a>
## 2026-11-28 — Toma las zonas de propiedad de la toma y el número de notas editadas.

En ambos SDK, se combinó la zona de empleo con una lista de notas que corresponde a los grupos de Track, Clip y Take, y se añadió un API que devolvió el candidato de edición en orden inicial. Obtenga la nota ID, el inicio de la pronunciación Tick, los valores pre-cambios y los valores para el cálculo en una API de solución de rango existente, manteniendo la rango entre el propietario y el resultado. Se incluyen los procedimientos y las especificaciones de la API.

Se han realizado 11 ediciones de TypeScript y 9 de Python. Si el mismo ID de notas se encuentra en un Take distinto, se aseguró que los valores originales no se confundieron, y se negó a faltar o repetir la lista. A continuación, verifique la respuesta de los candidatos y los clips directos que pueden ser escritos, y conectarse desde el Take de empleo de Studio hasta el candidato de almacenamiento único. La versión del producto real no se ha verificado.

<a id="2026-11-28--採用takeをまたぐ編集範囲の分割"></a>
## 2026-11-28 — Se divide el alcance de la redacción.

El estudio `src/ui/SectionToolEdits.cpp` sirvió de referencia para el cambio entre intervalos adoptados. Ambos SDK dividen el intervalo solicitado en intervalos semiabiertos según la propiedad de Track, Clip y Take indicada por el anfitrión. Si falta un propietario o se solapan dos, se devuelve un diagnóstico. Hay ejemplos en el borrador OSTF Tools y en la referencia de la API.

Se han realizado 11 ediciones de TypeScript y 9 de Python. División no dependiente de la orden de entrada, cortar ambos extremos, notas de cambio Tick entrar sólo en las siguientes zonas, confirmó el diagnóstico de falta y repetición. A continuación, crea esta entrada de la información Take de empleo de Studio y conecta la lista de notas de cada zona a los propietarios de clip de la API de almacenamiento. El proceso de compilación y almacenamiento del producto real no se ha verificado.

<a id="2026-11-28--chordsectionのベロシティ編集範囲"></a>
## 2026-11-28 — La velocidad de la sección de Chord.

Correo Físico 5.4.0 `$defs/chord`、`$defs/section` y el estudio. `src/ui/SectionToolEdits.cpp` He visto a la. En ambos SDK, se resolvió el rango de Score Tick desde el ID de la Sección de Chord y se añadió una API pública que cruza cualquier rango de edición. El proyecto de OSTF Tools y la referencia SDK API han sido firmados.

Se han realizado 10 ediciones de TypeScript y 8 ediciones de Python. En total, la sección, la intersección de la gama de Chord y el ancho del alojamiento, la extración de notas sin terminaciones, sin intersección y la identificación duplicada. En el siguiente estudio, el estudio confirmó que los objetivos complejos se devolverían en caso de interrupción de la zona de empleo. A continuación, este rango se adaptará a los propietarios de Take y Clip explícitos. El viaje con el producto real no se ha verificado.

<a id="2026-11-28--複数clipのostfpベロシティ保存"></a>
## 2026-11-28 — Múltiples clips de la velocidad de OSTFP

A ambos SDK se añadió una API de almacenamiento de OSTFP 1.4. A través de las revisiones existentes de Companion y la anterior conexión ZIP, verifica los cambios en todos los clips y luego refleja el identificador de puntuación final en Manifest. Mantener el activo local y reexaminar los candidatos a la conservación. El proyecto de OSTF Tools y las referencias API han sido resumidas.

Se han pasado los 54 edificios de TypeScript y los 43 de Python. Reabrieron los cambios de dos clips y se unieron con el activo original y el bit completo de los resultados esperados. Se negó la desacuerda de los antiguos ZIP y la desacuerda de los valores originales del segundo clip. El siguiente trabajo en el estudio. `src/ui/SectionToolEdits.cpp` He confirmado el. Chord es el ID y la duración del inicio/durado en el Score, mientras que la Sección corresponde al rango de Tick de la Sección seleccionada. Debido a que varias zonas de toma de empleo pueden cruzarse, la selección de solución de rango y toma de empleo se verifica por separado. El viaje con el producto real no se ha verificado.

<a id="2026-11-28--複数clipのベロシティ編集候補"></a>
## 2026-11-28 — Candidatos para la edición de velocity de varios clips

En TypeScript y Python se agregó un API que combina el identificador de bits completo core en su elección y reúne notas directas de varios propietarios de track/clip en un candidato. Cada clipe pasa por la selección expresa y verificación de los valores originales existentes. Las repeticiones o fallos de los mismos propietarios no se refiere a los candidatos. Actualizó el proyecto de OSTF Tools y las referencias API.

Se han realizado nueve edificaciones de TypeScript y nueve de los objetivos y siete de Python. Editar dos clips, repetir el intento en el cambio de puntuación y, si los valores originales del segundo clips son diferentes, repitiendo el mismo clips. En la primera ejecución de Python, se detectaron referencias de tipo de retorno no definidas y se corregieron con una evaluación de retraso de las notas de tipo. A continuación, se conecta a la ruta de almacenamiento de OSTFP y se conecta a la zona de Chord y Sección de Studio. El flujo de almacenamiento de Undo y múltiples clips en los productos reales no se ha verificado.

<a id="2026-11-28--studio向けベロシティ編集範囲の解決"></a>
## 2026-11-28 — Resolución de la velocity para el estudio.

El estudio `src/ui/TrackTools.cpp` Compatible con la elección Tick y Take de inicio de pronunciación que se utilizan, el anfitrión ha resuelto la interfaz semicondutora de Tick y la elección expresa, agregando API para devolver el candidato de edición a ambos SDK. Los valores iniciales no establecidos se mantienen en null y los valores predeterminados para el cálculo se especifican en argumento. Actualizamos las especificaciones y las referencias de API.

Se han realizado ocho edificaciones de TypeScript y ocho edificaciones de Python. Se confirmó la aceptación del inicio, la exclusión del final, la elección clara del vacío, el rechazo de la identificación desconocida de otra Take, la separación entre el null y el cálculo de los valores 96. La solución de la zona de Chord Section en sí fue la responsabilidad del anfitrión. A continuación, se verifica una serie de propuestas que van a varios clips y se verifica la respuesta de las zonas del lado Studio. El proceso de edición de los productos reales no se ha verificado.

<a id="2026-11-28--ostfp-14のscale追加保存"></a>
## 2026-11-28 — OSTFP 1.4 Salva la escala adicional

A ambos SDK se añadió Scale junto con el identificador de ZIP original y se añadió API público que actualizaba el SHA-256 de los Manifest. Se utilizó la ruta de reembalaje y revisión existente para mantener los activos locales. Las entradas con los documentos de Companion se rechazan hasta que se establezcan las condiciones de actualización de la dependencia. Los activos externos y las extensiones de metadatos de Manifest también aplican los límites de edición de puntuación existentes.

Se han ido a través de los 52 edificios de TypeScript y los 41 de Python. Se confirmó la renovación de los resultados y los activos completos, el rechazo de los antiguos identificadores ZIP y el rechazo de las entradas con la producción dedicada a la ruta. El siguiente trabajo en el estudio. `src/ui/TrackTools.cpp` Investigó y comenzó la pronunciación Tick, editado Take, proyecto y el tratamiento de la modificación se añadió al plan de desarrollo. El cálculo estándar de Studio 96 y el API común que mantiene la no configuración del valor original. La entrega de los productos no ha sido verificada.

<a id="2026-11-28--利用先優先のapi順序とcoreへのscale保存"></a>
## 2026-11-28 — Preferencia de uso de la orden de API y el almacenamiento de escala a Core

Comisiones de estudio. `d6cb481` Investigamos el árbol de trabajo. La sincronización de escala y la edición de notas, gráficos, secciones y velocidades separadas fueron precedentes, y el estado global de las herramientas dentro de la división de notas, el escopo de audio global y la OSTFP se registraron en el plan de desarrollo M6 como un candidato API en marcha. El uso de la operación se realiza y se realiza antes.

Añadió API de almacenamiento de escala de un solo core a TypeScript y Python. Confirmar el SHA-256 y la longitud de su anterior puntuación.`harmony.scales` Mantener los trabajos fuera de la entrada. En Python, la expresión interna de los números JSON se formalizó a un número completo y se agregó una serie de bytes de escala en ambos SDKs. Se han ido a través de los 52 edificios de TypeScript y los 41 de Python. A continuación, se procede a la conservación de la escala de la OSTFP, el alcance de velocity que utiliza Studio y el estado de la herramienta en la implementación. El viaje con los productos de estudio no se ha verificado.

<a id="2026-11-28--scale追加提案の改訂競合検査"></a>
## 2026-11-28 — Revisión de las propuestas adicionales de Scale y revisión de la competencia.

A TypeScript y Python se ha añadido un API público para examinar los candidatos adicionales utilizando las modificaciones que los anfitriones mantienen y la actual lista de configuraciones de escala. Se rechaza el conflicto con los ID existentes y la repetición de las zonas, incluidas las adiciones. La relación entre las escaleras existentes no cambia. El proyecto de OSTF Tools y la referencia SDK API también han confirmado la modificación en el momento de la confirmación.

Se han realizado siete edificaciones de TypeScript y cinco de Python. La zona de contacto aceptó y rechazó la repetición de un tick, el colapso de identidad y la modificación. A continuación, implementar la ruta de almacenamiento que mantiene el antiguo bit de Core y la guardia de modificación en el momento del almacenamiento. La aplicación de Scale a los archivos reales y el flujo de productos a través de VST3 no se ha verificado.

<a id="2026-11-28--scale-editorの和声範囲と追加提案"></a>
## 2026-11-28 — Rango de armonía y sugerencias adicionales para Scale Editor

Correo Físico 5.4.0 `schema/ostf-5.4.0.schema.json` y `$defs/scale` y `spelledPitchClass` He visto a la. Los contratos de prueba entre las zonas semiprecibles Tick y el contexto de armonía que se repite entre ellas han sido presentados por los anfitriones en el proyecto de OSTF Tools. En la API pública de TypeScript y Python, se verifica el formato y el rango de las series adicionales con sólo los elementos necesarios de la escala estándar. El esquema de herencia de Core no ha cambiado.

Se han realizado siete edificaciones de TypeScript y cinco de Python. Se aceptó la escala que coincide con el extremo de la zona y se negó a ser identificado repetidamente, una serie que supera el rango de 1 tick, no incluye el intervalo de 0 del sonido principal. A continuación, la actual modificación y la escala existente y la competencia con las referencias se unen en el lado del anfitrión y se implementan los caminos para determinar la adición. Substituir y eliminar, los objetivos individuales, las propuestas de escala a través de VST3, los procedimientos de edición de los productos reales no se implementan o no se verifican.

<a id="2026-11-28--ベロシティ提案を取得するvst3試作abi"></a>
## 2026-11-28 — VST3 prueba para obtener la propuesta de velocity ABI

El proyecto de OSTF Tools ha añadido IID para una propuesta modificada, JSON de snapshots opcionales y reglas de bufa de salida de la propiedad del anfitrión. C++ SDK y `readVelocityProposal` Y se ha implementado anónimo Windows VST3. En el mínimo de los huéspedes se obtienen dos propuestas por la opción que se espera, y en otra opción. `kResultFalse` He confirmado el.

Reconstruido los módulos anónimos y los hostes en LLVM-MinGW. El test de distribución offline fue el código final 0 y ambos SDK examinaron las sugerencias obtenidas de VST3 nativo y rechargaron los OSTF y OSTFP almacenados entre sí para unir el bit completo de Score. La conexión de los productos reales con Velocity Shaper, el contrato de la Undo de DAW, el contrato de la oferta de Scale Editor y el viaje de los productos reales son trabajos.

<a id="2026-11-28--ベロシティ提案の試作json契約"></a>
## 2026-11-28 — Proyecto de velocity JSON Contrato

El proyecto de OSTF Tools estableció una serie de cambios de hasta 65,536 bits con notas ID, valores antes y después de la modificación. Se añade un decoder público a TypeScript y Python. Se rechaza la información de modificación agregada por los ID de notas repetidas y las herramientas, y las elecciones y modificaciones que el anfitrión mantiene coinciden con las rutas de verificación existentes. Exemplos de uso en la referencia SDK API.

Se han ido a través de los edificios de TypeScript y todos los 51 y todos los 40 de Python. Además de los test de distribución offline que especificaron Windows VST3 anónimos, ambos SDK decodieron la propuesta JSON y pudieron descargar OSTF y OSTFP recientemente. A continuación, verifique la interfaz de edición de VST3 que lleva este contrato de datos y los flujos de edición en el edificio Studio correspondiente.

<a id="2026-11-28--windows-vst3プローブのロード初期化診断"></a>
## 2026-11-28 — Diagnóstico de carga y inicialización de Windows VST3

`sdk/cpp/tests/tools_vst3_loader_win.cpp` La carga, la inicialización y el procesamiento terminado fueron sustituidos por llamadas claras. Por lo general, estos tratamientos fueron ignorados en el momento de la inactividad de la acción. Diferenciar las fallas de cargas y ciclos de vida con los resultados de los plugins no compatibles, lo que se describe en el proyecto de OSTF Tools y C++ SDK README.

LLVM-MinGW y JUCE 9.0.5 con header VST3 `NDEBUG` Fue el edificio. El módulo anónimo logró un éxito en uno, normalmente uno, y los módulos no existentes devolvieron el error de Windows 126 y el valor final 4. Los actuales editores de estudio Scale y Velocity Shaper se pueden cargar, pero continúan con la imagen IID común. `tresult 1` Lo devuelve. Para la siguiente verificación real del producto, se necesitará un Studio Building que publicará un IID común. La entrega de la propuesta de edición a través de VST3 no se ha verificado.

<a id="2026-11-28--配布sdk間のベロシティ編集往復"></a>
## 2026-11-28 — Redacción de velocity entre SDK distribuidos

`tools/check_installed_sdk_clis.mjs` En el SDK de Python instalado, también se presentó el mismo Score, OSTFP 1.4 y la propuesta de prueba para guardar ambos formatos. En TypeScript y Python se abrieron las fuentes de salida entre sí para asegurar que el bit completo de la puntuación coincidió con las expectativas. Durante el tiempo de almacenamiento de OSTFP, ambos SDK utilizaron la información de identificación de la lista de antes de almacenamiento.

La verificación de distribución offline que especificó el flujo anónimo de Windows VST3 fue el código final 0. También se ha superado la negociación de capacidad y el examen de distribución CLI existente. Se incluye en el Proyecto OSTF Tools y C++ SDK README. A continuación, veremos la respuesta del IID común con la herramienta de estudio. Las propuestas presentadas por los productos reales, la redacción de escala y el viaje con DAW de terceros no se han verificado.

<a id="2026-11-28--匿名vst3の操作交渉からホスト側保存まで"></a>
## 2026-11-28 — Anónimo VST3 desde la negociación de operaciones hasta el almacenamiento del lado de host

`tools/check_installed_sdk_clis.mjs` Después de negociar las capacidades en la descripción anónima de Windows VST3, se añadió una prueba para aplicar la propuesta común de edición de velocity de los anfitriones de TypeScript. OSTF solo y OSTFP 1.4 se salvó y el resultado reabierto coincidió con el bit completo esperado por ambos. OSTFP transmitió la información de identificación de la lista pre-guerra a la API de almacenamiento. El proyecto de OSTF Tools y el C++ SDK README indicaron que los anfitriones presentarían propuestas para los exámenes.

La verificación de la distribución offline que ha sido designada por un flujo anónimo ha pasado. Tanto los SDK han negociado capacidades y verificado los CLI existentes, y el recorrido de almacenamiento se ha llevado a cabo en el entorno de instalación de TypeScript. Las rutas, la edición de escalas y el viaje con las herramientas de producto real para presentar propuestas a través de VST3 no se han verificado. A continuación, veremos los hallazgos en el Studio Building que publica el IID común.

<a id="2026-11-28--インストール済みsdkでのvst3能力交渉"></a>
## 2026-11-28 — Negociación de capacidades VST3 en SDK instalado

`tools/check_installed_sdk_clis.mjs` A continuación, se añadió un test de distribución que transmite los gráficos de los VST3 VST3 anónimos de Windows a ambos SDK. npm distribuidor y la rueda de reconstruir en línea y instalarse aislado, y el acuerdo de operación de velocity para las notas de elección 1 modificado en ambos SDK,`edit-transaction` Se ha comprobado la inadecuabilidad en caso de no ser. También se ha realizado el test de distribución CLI existente. Se ha escrito en C++ SDK README.

El estudio no pudo confirmar la publicación de un IID común en las fuentes actuales. El proyecto se llevó a cabo en el OSTF Repository. A continuación, preparar un edificio para publicar el IID común en la parte del estudio y ver la negociación de operaciones y los viajes de edición.

<a id="2026-11-28--vst3能力記述子のsdk検証"></a>
## 2026-11-28 — Verificación SDK de VST3 Capacidad Descriptor

TypeScript y Python decodaron los detectores de capacidades recibidos en la descoberta como UTF-8 JSON, y añadieron una API pública que examina el tipo de funcionalidad de 65,536 bits, modificaciones y operaciones, objetos y funciones necesarias. La capacidad existente para la negociación de datos probados. El proyecto de OSTF Tools y la referencia SDK API han sido firmados.

Se han pasado seis ediciones de TypeScript y cuatro ediciones de Python 3.13.9. El VST3 Providio anónimo de Windows ha sido capaz de verificar los registros que se han lanzado con TypeScript y negociar la edición de velocity para las notas de elección de Modificación 1. No se ha confirmado el IID común de la implementación, reconstrucción y edición del producto real. A continuación, verifique el mismo camino en el edificio de respuesta del lado Studio.

<a id="2026-11-28--vst3プラグイン側の記述子応答"></a>
## 2026-11-28 — VST3 Plugin de la parte de la respuesta de la descripción.

C++ en SDK `writeToolDescription` Añadir y devolver los datos de capacidad de la interfaz obtenida con un IID común, así como el proyecto de OSTF Tools. `sdk/cpp/README.md` que se ha escrito. Se ha confirmado el resumen de tamaño necesario, la inscripción en caso de falta de capacidad, una copia exacta de longitud, el rechazo de argumento y tamaño en el examen de proceso. Con LLVM-MinGW y JUCE 9.0.5, se reconstruyó el VST3 anónimo con los header de paquete, y el anfitrión de Windows identificó una herramienta y un componente común.

A continuación, conectar el IID común y la subrespuesta descriptiva con el componente VST3 de estudio de repositorios distintos. El examen se ha dedicado a los módulos anónimos y no se han realizado reconstrucciones, negociaciones de operaciones y recortes de productos de Studio.

<a id="2026-11-28--vst3発見診断の段階別表示"></a>
## 2026-11-28 — VST3 muestra la fase de diagnóstico.

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` Y en Windows Prolov, se le permitió distinguir las imágenes de IID, el tamaño de la descripción y las copias. En el momento de la reunión. `kNoInterface` Es un error normal y si el mismo valor se devuelve durante la obtención de la subsidiaria descrita es un error de obtención. Esta situación se ha registrado en el Proyecto OSTF Tools.

LLVM-MinGW y JUCE 9.0.5, con VST3 header, construyeron el examen de procesamiento C++ y el progreso de Windows. El examen de procesamiento y el examen de carga real anónimo han pasado. Los actuales editorios Scale de Windows y Velocity Shaper, tanto antes de la subsidiaria descrita `queryInterface` y `tresult 1` Lo devuelve. En la fuente actual de Studio se puede verificar el IID para ProjectScales existente en Scale Editor. A continuación, preparar una ruta para publicar el IID común en el adaptador VST3 de la parte del estudio y verificar las negociaciones de operación y los viajes de edición en el edificio correspondiente.

<a id="2026-11-28--windows版studioツールのiid照会"></a>
## 2026-11-28 — Imagen de ID de la herramienta de estudio de Windows

`sdk/cpp/tests/tools_vst3_loader_win.cpp` Se ha renovado y se ha listado la clase de audio de la fábrica VST3 para poder ver el IID común.`--fixture` Se requiere un instrumento para el examen y un componente común. La parte del estudio se construyó con los header VST3 existentes LLVM-MinGW y JUCE 9.0.5 en conjunto, y el módulo de prueba pasó.

Los editores locales de Windows Scale y Velocity Shaper pueden generar clases de audio desde la fábrica. En el caso de que se trate de un IID común, los dos `tresult 1` No se lo encontró y no fue identificado como una herramienta. A continuación, los componentes del lado de estudio se unirán a la ruta para publicar el IID del proyecto y verificarán las negociaciones de operación y el proceso de edición en el edificio correspondiente. La redacción de los productos no se ha verificado.

<a id="2026-11-28--deflate圧縮した履歴スナップショット"></a>
## 2026-11-28 — Deflate Comprimido Histórico Snapshot

`tools/check_native_draft_schemas.mjs` A la biblioteca estándar de Python se añadió un ejemplo de historia de OSTFP 2.0.0-draft.1 que compulsó sólo el Score a Deflate. Recupero el bit completo y el identificador de ZIP comprimido en ambos SDK, y confirmó la aceptación de los valores equivalentes y el rechazo de la falta de unidad en el ZIP total, el total después de la implantación, cada límite superior del número de miembros. La verificación común que especificó los esquemas de generación, AJV 2020 y Python 3.13.9 fue el código final 0. En el D6-103 se describe la forma de contar el momento de la compresión.

En la siguiente investigación, se encontró que el lado del estudio contiene una banda VST3 de Scale Editor para Windows y Velocity Shaper. Los huéspedes mínimos actuales requieren una configuración de dos clases para el examen. Listar las clases de bandas de productos reales para poder ver el IID común y luego comprobar los viajes de descubrimiento y edición. La carga y la edición de los bandos de productos reales no se realizan.

<a id="2026-11-28--試作履歴スナップショットのzip上限"></a>
## 2026-11-28 — El límite de ZIP de los snapshots de historia de prueba

`tools/check_native_draft_schemas.mjs` Añadimos pruebas de límites para instantáneas históricas de OSTFP 2.0.0-draft.1. Con los límites exteriores fijos, los dos SDK restauraron el ZIP interior al usar como límites sus bytes totales, sus bytes expandidos y su número de miembros observados. Al reducir en uno cualquiera de los límites se obtuvo `SDK.RESOURCE_LIMIT` Se ha hecho. D6-103 y las referencias de API SDK describen las condiciones fronterizas.

La verificación común que especificó los esquemas de generación, AJV 2020 y Python 3.13.9 fue el código final 0. El ZIP de este historial es un ejemplo de prueba de stock, y a continuación se aplican las mismas condiciones para el historial, incluidos los miembros comprimidos. Los productos reales de DAW y las herramientas de estudio no se han verificado.

<a id="2026-11-28--履歴スナップショット復元の拒否条件"></a>
## 2026-11-28 — Condiciones de rechazo para la recuperación de Snapshot

`tools/check_native_draft_schemas.mjs` Los dos SDK en la verificación común, un solo core, OSTFP 1.4.0 y el historial declarado, la versión de prueba y la declaración de la historia que realmente incluye la versión estándar ZIP, Snapshot Recovery API `SDK.UNSUPPORTED_FORMAT` Confirmó que rechazaba. El ZIP de prueba compatible se puede restaurar con un bit completo y el historial fuera del objeto también se puede mantener en la fase de apertura del paquete externo. Actualizado el D6-103 y las referencias de API SDK.

La verificación común que especificó los esquemas de generación, AJV 2020 y Python 3.13.9 fue el código final 0. A continuación, el límite ZIP de la recuperación de snapshots de prueba se corresponde con el límite. No se ha realizado la verificación del viaje de los productos reales DAW y las herramientas de estudio.

<a id="2026-11-28--d6-103履歴復元の形式版対応表"></a>
## 2026-11-28 — D6-103 Formato y versión de restauración de historias

`spec/6.0/DECISIONS.md` Se registró la ruta de recuperación de los snapshots de OSTFP 1.4.0 y OSTFP 2.0.0-draft.1 en el transitorio fijo.`tools/check_native_draft_schemas.mjs` A la misma prueba ZIP fue restaurado por completo en las API de snapshots de ambos SDK y se añadió el caso de rechazo en las API de transición original. La verificación común que especificó los esquemas de generación, AJV 2020 y Python 3.13.9 fue el código final 0.

A continuación, verifique directamente las diferencias de género y el rechazo de la diferencia de versión para las API de snapshots. El viaje de los productos reales en DAW y las herramientas de estudio no se ha verificado.

<a id="2026-11-28--sdk配布物の保存前照会とd6-103履歴照合"></a>
## 2026-11-28 — Prefiguración de almacenamiento de los distribuidores SDK y D6-103

`tools/check_sdk_distribution.mjs` Con la reconstrucción de npm y wheel, se instalará offline en el ambiente de aislamiento. Utilizó Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 y setuptools 77.0.3 En la API pública de ambos SDK, el mismo OSTFP 1.4 obtuvo los mismos resultados de SHA-256 de longitud y vacío. Validator, auditoría PCM, extracción, transferencia, auditoría Render, restauración y protección de la salida existente también pasaron por el CLI distribuido. La primera vez se falleció en el orden de los límites de lectura de la dependencia de la construcción existente, y la siguiente prueba adicional de Python. Se cambió el acceso a la ejecución aprobada, y el límite superior se modificó en el argumento de palabras clave y se ejecutó de nuevo.

`sdk/API_REFERENCE.md` En el estudio se incluyen los ejemplos de uso de la consulta pre-reserva y la confirmación de modificación en la escritura por parte del anfitrión. El D6-103 explicó la prueba de los identificadores de historia externos y la prueba de formato, versión y límite independiente de los ZIP internos en el momento de la recuperación. A continuación, se completa la versión de respuesta de cada ruta de restauración y la tabla de respuesta de los test de conformidad. No se ha realizado la verificación del viaje de los productos reales DAW y las herramientas de estudio.

<a id="2026-11-28--ostfpベロシティ編集の保存前照会"></a>
## 2026-11-28 — OSTFP velocity para la redacción de archivos.

`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` y `sdk/API_REFERENCE.md` Se añade la lista de archivos de OSTFP 1.4. Tipos de script `inspectOstfpVelocityEditScope` Y en Python. `inspect_ostfp_velocity_edit_scope` Utilizar el archivo de almacenamiento y la declaración común de Companion para devolver la información de identificación de los archivos, la bandera de confirmación de Manifest entera, y la razón de cada documento. Revertir los valores antes de la elección del objeto y la modificación.

Se han ido a través de los edificios de TypeScript y todos los 50 y todos los 39 de Python. Compartir los ejemplos sintéticos dedicados a la rotación y las revisiones de los casos fixos 5.4.0 03-05.`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` Se añade el procedimiento de uso de la parte anfitriona. A continuación, se procederá a la verificación de API pública de los distribuidores instalados y el seguimiento de los documentos históricos de D6-103. No se ha realizado la verificación del viaje de los productos reales DAW y las herramientas de estudio.

<a id="2026-11-28--ostfpベロシティ編集を阻む文書の診断"></a>
## 2026-11-28 — Diagnóstico de documentos que bloquean la edición de OSTFP velocity

5.4.0 de fijo, por ejemplo 03.04.05 y `docs/PACKAGE_AND_MIGRATION.md` Ver las reglas alternativas de Renderer. Los dos SDK tienen una API. `SDK.UNSUPPORTED_FORMAT` Además, los documentos, funciones y razones necesarios para confirmar fueron devueltos a la orden del Manifest. Expresiones de ejemplo 03, dispositivos de ejemplo 04 Audio Region y DSP, alternativas de ranger de ejemplo 05 y documentos complementarios se han combinado en un vector común.

Se han pasado cinco edificaciones de TypeScript 5.9.3 y tres edificaciones de Python 3.13.9. También se ha comprobado que la rotación adaptada de Production se puede almacenar como siempre. La reconstrucción de los materiales distribuidos, la redistribución y renovación de los renderes existentes, la verificación del producto real VST3 no se realizó.

A continuación, consideraremos si se puede obtener el diagnóstico en las consultas de lectura y verificación antes de guardar, para que pueda separarse la explicación y la operación de confirmación en Studio.

<a id="2026-11-28--ostfpベロシティ編集でルーティング専用productionを再束縛"></a>
## 2026-11-28 — OSTFP velocity Redacción de Routing Production

Se ha verificado la referencia de puntuación de Production 0.7.0 en 5.4.0. En la ruta de edición de OSTFP 1.4 de ambos SDK, Track y Master solo han respondido a Production que no tiene un dispositivo y otros Companion. Después de la modificación, refleja el SHA-256 en Production y actualiza el SHA-256 de Production modificado en Manifest. Los activos tienen el mismo trabajo.

En ambos casos de síntesis de la misma configuración, se confirmó que los bites y los activos de Production, aparte de la pin de puntuación, se mantuvieron. En el caso fijo 03.04.05, se rechazó la configuración que incluía la expresión, el DSP portátil y las alternativas de Renderer de mantenimiento. En el caso 04.05, se realizó de nuevo el límite de desarrollo de los exámenes en función de los ejemplos fiables. Se han pasado los edificios de TypeScript 5.9.3 y todos los 50 y todos los 39 de Python 3.13.9. A continuación, se aclaran las pruebas necesarias para la actualización de los dispositivos y calendarios existentes de Production, Expression y DSP.

<a id="2026-11-28--トップreadmeを英語日本語で提供"></a>
## 2026-11-28 — Lea el top en inglés y japonés.

La versión en inglés, la versión en japonés. `README.ja.md` y se conectan entre sí. Se colocó el botón SVG en el repositorio que se dirige a los puntos de apoyo existentes y a los problemas de GitHub en el comienzo de ambas páginas.

<a id="2026-11-28--githubトップreadmeを規格開発の案内に更新"></a>
## 2026-11-28 — Actualizar el GitHub Top README en la guía de desarrollo de estándares

El desarrollo de OSTF 6.0 y el desarrollo paralelo de API y SDK se han descrito en README. El proyecto de estándares actual, los documentos SDK y los materiales de coordenado de estudio han organizado una guía y han publicado un enlace de encuestas para los temas públicos de la Oficina de Coffee de Buy Me, el mismo que la Oficina de Estudio de OSTF.

<a id="2026-11-28--companionのないostfp-14へ選択ベロシティを保存"></a>
## 2026-11-28 — OSTFP 1.4 sin Companion para seleccionar velocity

Utilizando las rutas de edición de paquetes existentes en ambos SDK, se añadió un API para escribir cambios de velocity en la nota de clips de la opción OSTFP 1.4 sin Companion. Identificar el ZIP original, el valor principal de la nota objeto y el resultado SHA-256 para mantener el trabajo real del activo. Recibe el ZIP y vuelve. Se rechaza si el identificador del ZIP original es antiguo y si las condiciones de reincorporamiento tienen una Companion no confirmada.

El pacote se compone de los ejemplos de core comunes, y se ha confirmado en ambos SDK la expectativa de los resultados editados, los pin de los resultados de Manifest, los activos y el rechazo del antiguo original. En el caso fijo 03 se confirmó el rechazo de Companion. Se han pasado los edificios de TypeScript 5.9.3 y todos los 50 y todos los 39 de Python 3.13.9. El producto real VST3, la prueba de OSTFP 6.0 y la reconstrucción de los distribuidores no se han realizado.

A continuación, en qué condiciones de Production, Expression y Portable DSP los cambios en el juego afectan a los datos dependientes o se ordenan por caso fijo. La revisión de los datos de D6-103 también se continúa.

<a id="2026-11-28--単体coreベロシティ編集をpythonに実装"></a>
## 2026-11-28 — Introducir la edición de core velocity en Python

Python también ha añadido una API pública que combina los valores originales, el rango de velocidad y la desviación de los Clips Notes seleccionados y sólo actualiza los tokens objeto. Utilizó las entradas y la salida esperadas comunes en TypeScript y Python para comprobar el bit completo de los ensayos 5.4.0 y 6.0, el archivo de almacenamiento y descarga de los archivos 5.4.0 y el rechazo de reaplicar en los valores antiguos. Salva la lista de índices de notas no seleccionadas. Se han pasado cuatro tipos de tipografía en Node 24.19.0 y todos los 38 en Python 3.13.9.

En la conservación de OSTFP se registraron en el proyecto las condiciones para reincorporar los pin dependientes de Score a los documentos activos. A continuación, ver el procesamiento de edición de paquetes existente y comprobar la confirmación y la reincorporación de la configuración compatible de Companion. TakeGroup, VST3 y Studio no han sido reconstruidos.

<a id="2026-11-28--選択ベロシティを単体coreに保存して読み戻す"></a>
## 2026-11-28 — Salve la velocidad de la opción en un solo core y vuelva a leerlo.

Utilizando un ejemplo core que no utiliza metadatos individuales de Studio, se añadió un proceso para escribir la velocidad de clip note en TypeScript. Compatible con el track, clip y note. Los valores especificados se sustituyen por el token, los valores no especificados se actualizan con la inserción de un campo estándar y otros bajos, incluidos los indicadores de las notas no seleccionadas, se mantienen.

Se ha pasado el edificio de TypeScript 5.9.3 y todos los 49 pasados. Se guardó y leía la salida de 5.4.0 en un archivo temporal y se comparó la salida de Core de prueba. Se rechaza la reaplicada de los antiguos valores. La compatibilidad de Python, el producto real VST3, la máquina real DAW de terceros, el almacenamiento de TakeGroup y OSTFP, y la reconstrucción de los distribuidores no se han realizado.

A continuación, se establece la ruta para generar el mismo resultado de edición core en Python y las condiciones para conectar los pin dependientes en el momento de la modificación de puntuación en OSTFP. También se ha publicado el historial de D6-103.

<a id="2026-11-28--windowsの最小ホストで試験用vst3を実ロード"></a>
## 2026-11-28 — Descargar VST3 para el examen con el host mínimo de Windows

Se ha añadido un módulo de prueba C++ y un cargador de Windows que no está vinculado al estudio. Clang 23.1.6 y JUCE 9.0.5 envuelven los header de Steinberg separadamente y abren el módulo Windows del cargador. `GetPluginFactory` Lo llamó. Generar dos clases de la fábrica, obtener una declaración de candidato de una clase que responde a un IID común y excluir las clases habituales. Pasaron hasta la liberación de Andorra.

Los hallazgos experimentales son la confirmación de ABI, la búsqueda de bandas de DAW, el bus de juego, la edición a través de VST3, la operación del producto real, la reconstrucción de los distribuidores no se realizó. A continuación, verifica la verificación de la edición y el recorrido de almacenamiento para el core estándar de terceros Score con una entrada independiente. También se han confirmado las pruebas de la revisión del historial de D6-103.

<a id="2026-11-28--ostf-toolsのvst3発見abiをcで試作"></a>
## 2026-11-28 — OSTF Tools VST3 descubrió el ABI en C++

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` para probar el ID,`FUnknown` Se ha implementado una interfaz de búsqueda de acuerdo con las condiciones de llamada, el procesamiento de lectura de la parte del anfitrión con límite superior. La declaración de capacidad UTF-8 incluye los límites superiores, la propiedad de la bufa, el tamaño y el tratamiento en caso de escasez de capacidad.

Con los header de Steinberg, que se incorporaron a Clang 23.1.6 y JUCE 9.0.5 se construyó y llevó a cabo el examen de C++17 sin vincular el concejal de estudio. Copia de éxito, inconsistentes de longitud, 65536 bits superados, IID no compatible, la liberación de referencia confirmado. En el primer enlace dinámico, se volvió a funcionar con un enlace estático debido a la falta de DLL en el momento de ejecutar. La carga real del módulo VST3, la confirmación de la edición del producto real, la reconstrucción de los distribuidores no se realizó.

A continuación, se verifica el descubrimiento entre el módulo VST3 para la prueba y el mínimo de los huéspedes, y luego se verifica el proceso de edición y almacenamiento de los resultados creados por terceros. También se han confirmado las pruebas de la revisión del historial de D6-103.

<a id="2026-11-28--ostf-toolsの能力交渉を両sdkで照合"></a>
## 2026-11-28 — OSTF Tools, la capacidad de las negociaciones en ambos SDK

Se ha añadido IID de negociación y prueba de capacidades a la entrada pública de Python. TypeScript cambió el mismo ID de operación una vez y actualizó el diseño y la especificación de cooperación de Studio. La revisión máxima común, el alcance de los objetos, las características necesarias del anfitrión, la identidad de reproducción y la falta de versión común se han resuelto en seis casos de JSON comunes. Se han pasado tres ediciones oficiales de TypeScript 5.9.3 y un objeto de Python 3.13.9. VST3 nativo, transacciones de edición de Python, la reconstrucción de los distribuidores no se ha realizado.

A continuación, se seguirá el descubrimiento de C++ ABI y el recorrido de almacenamiento de los resultados de la edición de Score creado por terceros. También se han confirmado las pruebas de la revisión del historial de D6-103.

<a id="2026-11-28--studio向け連携仕様と対応状況を公開ブランチに収録"></a>
## 2026-11-28 — El estudio y la colaboración de los trabajadores en el marco de la campaña.

`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` Se añadió. Identificación de pruebas fija 5.4 y 6.0, versión SDK, operaciones diferentes de la implementación y el rango de verificación, Studio ha agregado un formulario para registrar el comité de uso y los resultados reales. Se puede consultar la política de integración del estudio. La implementación de SDK y la fuente del lado Studio no han cambiado.

<a id="2026-11-28--ostf-toolsの選択ベロシティ編集を参照実装"></a>
## 2026-11-28 — Elegir las herramientas de OSTF para ver la edición de velocity

Física 5.4.0 `SDK_CONTRACT.md` Consulte las sugerencias, confirmaciones y el desvío de velocidad de Core y añade a TypeScript un alojador de memoria que trata 1 Take. La elección de la propiedad del anfitrión, la modificación de los estándares, el valor original y el punto final de la deviación que se mantiene se verifica y se reserva y se reanuda a la modificación en el momento de la confirmación. Retornar el batch con un solo endogeno.

Creado con TypeScript 5.9.3, se han realizado dos pruebas de selección y edición. No seleccionadas notas, hostes separados, competición, final inadecuada, cancelado y consumido de los controles rechazados. VST3 nativo, Python, permanencia, edición de escala, y el viaje de productos reales no se han verificado.

A continuación, la descubrimiento de C++ para la implementación del contrato común entre ABI y Python, y el viaje de almacenamiento con el uso de terceros Score. También se han confirmado las pruebas de la revisión del historial de D6-103.

<a id="2026-11-28--第三者dawとstudio製ツールの受け入れ条件"></a>
## 2026-11-28 — Condiciones de aceptación de DAW y herramientas de estudio de terceros

El nuevo OSTF y OSTFP creado por DAW de terceros, agregó a M6 el test de uso directo de Scale Editor y Velocity Shaper de los productos reales sin utilizar la consola de estudio. No depende de los metadatos originales de la canción o del estudio. El test de lectura de la escala determinada por el código en Studio, la verificación de velocidad y la reapertura de la configuración de las herramientas de Undo, OSTFP. El producto real y el examen de VST3 nativo sin nombre no se han verificado. Este cambio es un requisito de especificaciones y aceptación, y se confirma que funciona hasta la elección de la capacidad de los mock de TipScript existentes.

<a id="2026-11-28--ostf-toolsの任意契約をm6へ追加"></a>
## 2026-11-28 — Añadir un contrato arbitrario de OSTF Tools a M6

del lado del estudio. `docs/OSTF_TOOLS.ja.md` que se unen,`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` En las negociaciones de capacidades, VST3 compartido IID de prueba, la edición selectiva y el procesamiento de juegos, la confirmación de los huéspedes y Undo, la Sesión de producción de la política de almacenamiento. Utilizar las fronteras de propuestas y fijadas en el contrato SDK de 5.4.0. A la implementación de referencia TypeScript se añadió el IID de prueba y la selección de capacidades, y se verificó la imagen de IID, la versión, la operación, la elección de las funciones obligatorias y la excepción de las clases no compatibles en el Mockhost no dependiente de Studio. Se ha realizado un test de tipo TypeScript y un test de tipo.

A continuación, conectar las transacciones de edición a un contrato común y organizar gradualmente el título de VST3 C++ ABI, el examen de host mínimo de binario real y la gama de respuesta en Python. Descubrimiento y verificación de Undo en VST3 no se ha implementado, no se ha verificado. La redistribución de pruebas de la generación D6-103 Reproducibility se mantiene como un elemento continuo.

<a id="2026-11-28--履歴zipを明示的に開く際の形式版検査"></a>
## 2026-11-28 — Examinar el formato y la versión del ZIP cuando se abre claramente.

En el resultado de la transición desde el ejemplo 03, los identificadores almacenaron cada uno de los ZIP no ZIP que coinciden con el trabajo real, las versiones declaradas y las versiones internas diferentes ZIP, y los ZIP que se declararon como versiones fuera de la restauración. Ambos SDK descargaron el paquete externo y reportaron el ID de la historia perdido con una proyección 5.4 en estado activo. En el caso de la recuperación original, cada uno `SDK.INVALID_PACKAGE_HEADER`、`SDK.INVALID_MANIFEST`、`SDK.UNSUPPORTED_FORMAT` Lo devuelve.

Se han realizado pruebas comunes en Node 24.19.0, Python 3.13.9 y Ajv 8.17.1. No hay cambios en el SDK y la distribución. A continuación, de los trabajos restantes de D6-103 se cumplen las condiciones para reemitir la Generación Reproducibilidad en estado activo que se ha evitado en el historial, con los ejemplos fiables disponibles.

<a id="2026-11-28--履歴zipの独立した上限と原本復元投影を照合"></a>
## 2026-11-28 — Los límites superiores independientes de ZIP y la recuperación original.

Con el resultado de la transición de 5.4.0 caso 03, sólo cambió el título del Manifest y entregó el mismo OSTFP a ambos SDK. El resultado de la recuperación coincidió con el caso fijo 03 y el bito completo. 5.4 Proyectos mantienen el título actual, eliminan el historial y las referencias de transición de la salida Manifest, y reportan el ID de la historia del objeto. Al mantener el límite superior externo, al bajar individualmente cada límite superior del director de archivo, director de desarrollo y número de miembros de la historia ZIP, ambos SDK se recuperan. `SDK.RESOURCE_LIMIT` y se negó.

Se han realizado pruebas comunes en Node 24.19.0, Python 3.13.9 y Ajv 8.17.1. No hay cambios en el SDK y la distribución. A continuación, se comparan las operaciones que requieren la verificación de la forma y la versión de los miembros del historial con el hash y la longitud correcta.

<a id="2026-11-28--d6-103の継承所有履歴投影の対応付け"></a>
## 2026-11-28 — D6-103 Herencia, propiedad, historia y proyección.

Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md`El inventario de cambios del Manifest de prototipo y los resultados observados de migración, proyección y restauración del original se vincularon a D6-103. Se añadieron tres casos compartidos: guardar un Core independiente en el historial, usar su ID erróneamente como fuente de migración y provocar una colisión de nombres al ignorar mayúsculas entre el historial y los miembros activos. Ajv 8.17.1 aceptó las tres estructuras. Los SDK con Node 24.19.0 y Python 3.13.9 aceptaron el historial de Core e identificaron los dos últimos casos como `SDK.INVALID_MANIFEST` y se negó. No hay cambios en el SDK y la distribución.

A continuación, se confirmará el límite superior independiente al abrir ZIP en el historial y la prueba que no confunde la proyección de la recuperación original y el estado actual con entrada común.

<a id="2026-11-28--十進時間比較の対応版と正式採用条件"></a>
## 2026-11-28 — Conversación de tiempo y condiciones de contratación.

D6-104 y las referencias SDK registraron la compatibilidad con la versión compatible, la interpretación de los números y la actual Generación Exchange 1.1. La API de prueba pública de ambos SDK es fija con 5.4.0. `6.0.0-draft.1` Los resultados de los resultados, diferentes formatos y líneas de letras de versión oficial no confirmada `6.0.0` y `SDK.UNSUPPORTED_FORMAT` y se rechaza. Se añade un ejemplo de prueba que corresponda al momento en que el identificador de la versión oficial se identifica.

En la prueba conjunta de ambos SDK se confirmó la aceptación de dos versiones correspondientes y el rechazo de versiones distintas y no correspondientes. Se han realizado 45 pruebas conjuntas, entre las que se incluyen los edificios de TypeScript, 36 de Python y Ajv 8.17.1. La reconstrucción de las distribuciones no se realizó.

A continuación, se dirige a la decisión de contratación de D6-103 para organizar el historial del Manifesto de prueba y la responsabilidad de los documentos activos, las condiciones de proyección para 5.4 y las pruebas verificadas.

<a id="2026-11-28--十進visit時間比較の公開試作api"></a>
## 2026-11-28 — Comparar el tiempo de visita con la API

`compareDraftVisitDurationLimit` y `compare_draft_visit_duration_limit` Se añade a la entrada pública del paquete. Especifica el origen de la oferta seleccionada, el límite de bits de cada documento y el límite de visado limitado. D6-104 y la referencia de API SDK describió los ejemplos de llamada y diagnóstico. La relación y el tiempo de las generaciones existentes de Exchange 1.1 son las normales.

En Node 24.19.0, TypeScript 5.9.3, Python 3.13.9, AJV 8.17.1, se han realizado 45 pruebas conjuntas de la construcción de TypeScript y 36 pruebas de Python. Con la misma entrada de límite de diez grados, se confirmó la diferencia de prueba y de acuerdo existente, y se examinó el tamaño superior del documento de la entrada pública y la falta de campo de límite.

Con setuptools 77.0.3 Python Wheel reconstruyó la distribución npm con TipoScript fijo y instaló en el ambiente de izolación offline. En la API de los dos distribuidores publicos, 0.96 segundos, se ha realizado con éxito el test de distribución CLI existente. La identificación de los datos es local. `artifacts/sdk-distribution-wB0YGq/verification.json` Y está.

A continuación, en relación con la comparación decimal de D6-104, se ordenan las condiciones de compatibilidad que se heredarán en la versión oficial y el rango de respuesta de los ensayos públicos.

<a id="2026-11-28--厳密なvisit分割のテンポ境界と件数上限"></a>
## 2026-11-28 — Régimen de tiempo de división de visado y límite de número.

De acuerdo con la revalorización del ritmo de cambio de rango de 5.4.0 fijo, se han añadido seis entradas comunes a la ruta Visit para la comparación de horarios decimales. Los valores de los SDK sobre el tiempo real de varios ritmos de 0.97 segundos y el límite superior, la ausencia del ritmo de inicio entre las últimas zonas, el rango parcial que comienza al mismo tiempo con la designación del primer ritmo, y el límite entre las 128 zonas y las 129 zonas coincidieron. TypeScript ha mejorado para explorar el ritmo que se aplicará por primera vez en la gama de opciones.

Se han realizado 45 pruebas de TypeScript, 36 pruebas de Python y AJV. La reconstrucción de la conexión y la distribución de las ofertas públicas existentes no se realizó.

A continuación, se elaborará un contrato para seleccionar claramente la comparación de decenas en el SDK de prueba y se implementará una ruta de llamadas que se puede distinguir de las API fixas 1.1 existentes.

<a id="2026-11-28--visitとテンポマップを十進時間比較に接続"></a>
## 2026-11-28 — Visit y tempo en la tarjeta de tiempo.

En los ensayos internos de ambos SDK, se realizó una prueba JSON de Score para reutilizar la lectura del token de números originales. De acuerdo con la regla de intervalos semi-abiertos de LimitVisit de fija 5.4.0 y Generation 1.1, se seleccionó el rango de fuente desde el rango de Performance Tick dentro del único Visit, y se implementó un proceso que se dividió por cada rango de ritmo para transferir a una calculación estricta.

En las entradas conjuntas de ambos SDK, se confirmó el rechazo a la entrada por parte de Visit 1,21 segundos, bajo el límite superior, 0.605 segundos de rango parcial y el límite de Visit. Se realizó una prueba común, incluyendo el edificio oficial de TypeScript y AJV. No se realizaron pruebas completas de diferentes idiomas, reconstrucción de los distribuidores y la conexión con la API Offer pública.

A continuación, verifica individualmente los cambios de ritmo en Visit, la ausencia de ritmo de inicio y el exceso de intervalos después de la división en esta ruta.

<a id="2026-11-28--複数テンポ区間の厳密な時間積算"></a>
## 2026-11-28 — Tamaño de tiempo estricto entre las zonas multi-tempo.

Los ensayos D6-104 de ambos SDK se han extendido a la recogida de tiempo entre las zonas multi-tempo seleccionadas. Con un máximo de 128 zonas, la intersección de moléculas acumuladas y distribuidores previstos y la comparación final se limitó a 2048 bits. En la entrada total, el límite superior de 1.21 segundos se verificó justo debajo del límite superior, superando el límite superior de los números acumulados y superando el número de intervalos. Se realizó una prueba común, incluyendo el edificio oficial de TypeScript y AJV. El comportamiento y la distribución de la API Offer Public no han cambiado, y todos los ensayos de idiomas diferentes no se han realizado en este proyecto.

A continuación, agregaremos varios testes JSON y consideraremos la conexión entre las zonas seleccionadas a través de un mapa general de Visit y tempo.

<a id="2026-11-28--単一テンポ区間の厳密な時間比較"></a>
## 2026-11-28 — Comparar el tiempo estricto entre las zonas de un solo ritmo.

Como experimento de D6-104, se añadió un procesamiento que compara el tiempo real entre las zonas de ritmo únicas seleccionadas en el tipo TypeScript y Python Generation Exchange con la proporción total de los números JSON originales. Más de 2048 bits. `SDK.NUMBER_RANGE` devolverlo . Las comparaciones de oferta pública existentes continúan utilizando la interpretación numérica tradicional.

En las 6 entradas basadas en la generación fija 1.1, los resultados de prueba de ambos SDK coincidieron con el cálculo de números decimales independientes. También se han visto casos de rechazo común de ambos SDK a la cruzada excesiva. Se han realizado pruebas comunes, incluyendo el edificio de TypeScript 5.9.3 y 45, 36 de Python 3.13.9 y Ajv 8.17.1. La reconstrucción de las distribuciones no se realizó.

A continuación, ampliar este método en el cálculo de las zonas multi-tempo y comprobar el límite superior del cálculo acumulado y el diagnóstico.

<a id="2026-11-28--元のjson数値を取得する十進比較基盤"></a>
## 2026-11-28 — La base de comparación de los números originales de JSON.

D6-104 para la comparación de los decimales, TipoScript `json.ts` Y en Python. `_json.py` Se añade un procesamiento interno que convierte los números indicados de JSON original en proporciones completas. Pasar el examen JSON existente y comprobar el límite de escala. En las entradas comunes de ambos SDK, se realizaron seis casos de números pequeños, indicadores, líneas de letras y pasos ausentes y escalas excesivas. Se ha realizado una prueba común con el edificio de TypeScript. La reconstrucción de la conexión y la distribución a la API Offer Public no se ha realizado.

A continuación, se utiliza esta proporción total para realizar la comparación de los límites de tiempo de prueba entre un solo área y el diagnóstico en caso de que los resultados de cálculo superan los límites de cálculo.

<a id="2026-11-28--offerの十進数比較と既存sdkの互換性を評価"></a>
## 2026-11-28 — Comparación del número de décadas de la oferta con la compatibilidad de los SDK existentes.

Comparamos la oferta pública y el cálculo de números decimales independientes con 6 entradas basadas en la generación 1.1, de 5.4.0 fijo. Los testes comunes de Node 24.19.0, Python 3.13.9 y Ajv 8.17.1 han pasado. límite superior `0.96` Y, en 0.3 BPM, dos casos de 200 segundos de la máxima límite se vuelven exactamente los límites de los diez pasos estrictos, y en ambos SDK actuales. `incompatible` Se ha hecho. Los otros cuatro casos coincidieron.

D6-104 registró las condiciones para mantener el comportamiento de las API existentes 1.1 y la introducción de comparaciones estrictas en el lado de la prueba 6.0. No hay cambios en el SDK y la distribución. A continuación, se procederá al procesamiento que limitará y obtendrá el token de números JSON original, así como el diseño del límite superior y diagnóstico de la realización de números.

<a id="2026-11-28--分数bpmとoffer上限の数値境界を照合"></a>
## 2026-11-28 — Los límites de puntuación de BMM y Offer.

Física 5.4.0 `docs/COMPLETE_MANUAL.md` El tiempo y la generación 1.1. `#/$defs/EngineOffer/properties/maxDurationSeconds` He visto a la. En 187.5 BPM comparado con 0.25 segundos de 750 Tick con el límite superior binario 64, y en 62.5 BPM con el 24/25 segundos de 960 Tick con dos límites superiores binarios 64, en una oferta pública. Los cinco casos coincidieron en ambos SDKs de Node 24.19.0 y Python 3.13.9, y se realizó un examen común, incluido el Ajv 8.17.1.

Descuento de la lista `0.96` Se registraron casos en los que el actual SDK era menor que el número de segundos matemáticos de la misma tabla en D6-104. El SDK no ha sido modificado ni distribuido. A continuación, comparemos el comportamiento existente y la compatibilidad en el caso de tomar la interpretación del BMM y el límite superior decimal, con la misma entrada.

<a id="2026-11-28--テンポが欠けたvisit区間のoffer判定を統一"></a>
## 2026-11-28 — El tiempo de la oferta se unifica entre las zonas Visit.

Física 5.4.0 `docs/COMPLETE_MANUAL.md` Revisa el ritmo de la transición. Por lo general, cuando la zona conocida supera el límite superior antes de examinar el ritmo de la zona posterior. `incompatible` Se ha devuelto. Los dos SDK coinciden primero el ritmo de inicio de todas las zonas incluidas en el rango de elección y, si se incluyen las zonas desconocidas, no por orden de conexión. `unconfirmed` devolverlo . No hay modificaciones en el formato y API público.

Los dos intervalos de tiempo desconocidos están en la parte delante y detrás, y los dos intervalos de tiempo que comienzan con el mismo Tick que se especifica en el primer tempo, se han confirmado en la API pública de ambos SDK. En Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 y Ajv 8.17.1, se realizaron 45 pruebas y 36 pruebas en Python. La reconstrucción de las distribuciones no se realizó.

A continuación, la exactitud del límite horario, incluido el ritmo de puntuación, y los límites numéricos de ambos SDK.

<a id="2026-11-28--offerの実時間をvisit内の複数ソース区間で照合"></a>
## 2026-11-28 — El tiempo real de la oferta se combina entre varias zonas de fuente en Visit.

Física 5.4.0 `docs/COMPLETE_MANUAL.md` Revisando el ritmo de cada conexión y zona de Visit y la intervalo medio abierto de la generación 1.1. Conexió la orden de fuente y las dos zonas opuestas, y agregó ejemplos que incluyeron cambios de ritmo en una parte a la lista de submit y oferta pública. En ambos SDKs de Node 24.19.0 y Python 3.13.9, si el total de 1.375 segundos y el rango parcial de 0.75 segundos son iguales a los límites superiores, no se indica ningún límite de tiempo y se reduce el total de 1.3749 segundos. `incompatible` Se ha hecho. En Ajv 8.17.1 se realizó un examen común, que incluía la estructura del Cor de prueba. No hay cambios en el SDK y la distribución.

A continuación, se verifica la decisión de que no se puede resolver el ritmo en la parte superior de la zona de fuente, con un estándar fijo y una oferta pública.

<a id="2026-11-28--generation-exchangeの半開区間とvisit境界の検証"></a>
## 2026-11-28 — Intervalo medio abierto y verificación de los límites de Visit en Generation Exchange

Física 5.4.0 `schema/ostf-generative-music-1.1.schema.json#/$defs/PerformanceTickRange` Se trata de un intervalo medio abierto. Se han añadido tres límites a las entradas comunes de Submit y Offer. En Node 24.19.0 y Python 3.13.9, el rango que corresponde al final de Visit y el rango que comienza desde el inicio de la siguiente Visit son más cortos que 1 Tick. `incompatible` Se ha hecho. Visita a los límites. `unconfirmed` Y lo reportó. Se realizó un examen común, incluido el Ajv 8.17.1. No hay cambios en el SDK y la distribución.

A continuación, en el rango que incluye varios segmentos y cambios de ritmo dentro de Visit, se ajusta a los límites de la acumulación en tiempo real y de la oferta.

<a id="2026-11-28--d6-104の継承条項と両sdkのvisit検査を整理"></a>
## 2026-11-28 — Condiciones de herencia de D6-104 y el examen de visado de ambos SDK

En la actualidad, se ha realizado un seguimiento de los trabajos de herencia, comportamiento y residuos de la D6-104 en el marco de la fija 5.4.0 Core Limited Visit, la vinculación de recursos por documentos y la anchura de la Generación Exchange 1.1. En ambos SDKs, se transfiere la verificación del número de secuencias de Limited Visit a un código de verificación común para aprovechar la preparación de sesiones de prueba, el control de ubicación de eventos 0.7 fijo y la solución de gama de Géneración Exchange. La estructura del archivo y la API pública no han cambiado.

Se han ido a través de la construcción de TypeScript 5.9.3, 45 tipos de TypeScript y 36 de Python. En las pruebas comunes de Node 24.19.0, Python 3.13.9 y Ajv 8.17.1, se reafirmó la solución de los números de secuencia de Public Submit y la no solución de los defectos. No se reconstruyen las instalaciones después de esta modificación.

A continuación, comparemos los estándares fijos y las decisiones de SDK si el rango de Tick no nulo de la Géneración Exchange se encuentra en el límite de Visit y si se encuentra en el límite de Visit.

<a id="2026-11-28--visit順序修正後のオフライン配布検査"></a>
## 2026-11-28 — Examinar la distribución offline después de la modificación de la orden de visita

`tools/check_sdk_distribution.mjs` Se ha desarrollado en Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 y setuptools 77.0.3 NPM archivo y Python rueda reconstruido y instalado en el ambiente de izolación en línea. En ambos CLI se confirmó la no-signatura de Validator, auditoria PCM, extracción, transferencia, auditoria Render, restauración y fuentes de salida existentes. Local de `artifacts/sdk-distribution-UzNTIV/verification.json` Hay información de identificación de la distribución.

A continuación, se dirige a la hora y la referencia de D6-104 para determinar la toma de decisiones, para cumplir con las condiciones de herencia de la fija 5.4.0 y el rango terminado de implementación y verificación.

<a id="2026-11-28--generation-exchangeの公開submit検査でvisitの欠番を照合"></a>
## 2026-11-28 — Generation Exchange presenta un examen de submit para detectar las deficiencias de Visit.

Basado en los casos fija 5.4.0 10 y 11, se creó un snapshot de puntuación con dos Visitas, Request y OSTFP para recuchar la información de identificación de los bajos modificados. Entregó el mismo ZIP y Submit a las API públicas de TypeScript y Python. El número de secuencias. `[1, 0]` En el caso de que la antena de 0 se encuentre. `resolved`y Si se cambia el Visit a la segunda línea, los dos SDK tienen la misma ancar. `unresolved` Y lo reportó. Los testes comunes de Node 24.19.0, Python 3.13.9 y Ajv 8.17.1 han pasado. No hay cambios en los centros de SDK y la reconstrucción de las distribuciones.

A continuación, construye la rueda de npm y Python, incluyendo la modificación de orden Visit, y repite el examen de CLI instalado en un entorno aislado.

<a id="2026-11-28--visit序数をcore移行とgeneration-exchangeで照合"></a>
## 2026-11-28 — Conoce el número de visitas en Core y Generation Exchange.

De acuerdo con la regla de número de secuencias de Visit de 5.4.0 Core, los Exchange de las generaciones de ambos SDK se han comprometido a rechazar más de un número de secuencias de Visit en el Plan cuando se resolve el rango de Tick de la prestación. Esto permite que se utilizen únicamente los números consecutivos de las pruebas existentes y repetidas.

La orden de secuencia y la orden de secuencia diferentes 5.4 Core como entrada común, ambos SDK realizaron una transición a la prueba 6.0 y una proyección a 5.4. Mantenió la orden de secuencias y los números de secuencias y restauró completamente los 5.4 bits de la proyección. Se han realizado pruebas conjuntas, incluidas la construcción oficial de TypeScript y 45 pruebas, 36 pruebas de Python y AJV. No se realizó la reconstrucción de los casos de rechazo y distribuciones dedicados al examen de alcance de Generation Exchange.

A continuación, a través de la API pública de Generation Exchange, ambos SDK coinciden con que las entradas que tienen una falta de número de secuencias no resuelven el rango.

<a id="2026-11-28--セッションのvisit順序を固定coreと整合"></a>
## 2026-11-28 — Integra el orden de Visit de la sesión con Fixed Core.

Física 5.4.0 `#/$defs/performanceVisit` y `docs/COMPLETE_MANUAL.md` Consulte las reglas de orden y número de secuencias. La preparación de las sesiones de prueba de ambos SDK y la verificación de la posición de eventos 0.7 se utilizaron en orden de secuencia, ya que`ordinal` Se rechazó la falta, la repetición y el rango y se modificó para calcular la ubicación en orden de número. No se añade ningún nuevo test a la descarga general del paquete.

Se han realizado 45 pruebas de TypeScript y la construcción oficial de TypeScript. Tres rechazos de los números adicionales posteriores también pasaron por el test de objetos de TypeScript. Python ha superado 36 casos, incluidos los ejemplos de rechazo. Los dos test de sesión existentes cambiaron la orden de secuencia y mantuvieron los valores de las expectativas de las coordenadas tradicionales. El caso adicional de Visit también agregó el número de secuencias y pasó un examen común, incluido el examen de reedición de eventos 0.7 fijos por AJV. La reconstrucción de las distribuciones no se realizó.

A continuación, se ajusta a otras rutas de cálculo de Performance Tick y las condiciones para mantener el número de secuencias en la transición entre las generaciones.

<a id="2026-11-28--同じ資源idを持つcoreとexpressionの束縛を照合"></a>
## 2026-11-28 — Identificación de la misma fuente con el vínculo de Core y Expresión.

Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` El documento se refirió a la vinculación de los recursos. Declaró a Core y Expression el mismo nombre de ID de la fuente y estableció un OSTFP de prueba con activos separados. Los dos SDK han devuelto el total de los activos. Cuando se establece un tipo de vinculación para la expresión en el paso del núcleo, AJV 8.17.1 acepta la estructura de Manifest y los SDK de Node 24.19.0 y Python 3.13.9 son ambos. `SDK.INVALID_MANIFEST` y se negó. No hay cambios en el SDK y la distribución.

En la siguiente entrada, se ha encontrado el visado. `ordinal` Para la falta, confirmar los límites de esquema de core fijo, preparación de sesiones de prueba, descarga y verificación de las versiones antiguas.

<a id="2026-11-28--共有素材と束縛の重複を照合"></a>
## 2026-11-28 — Reproducción de activos compartidos y vinculaciones.

Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` A continuación, se añadió la entrada común en el caso de resolver el mismo activo de diferentes ID de la fuente de expresión y en el caso de registrar dos veces el mismo vínculo. Node 24.19.0 y Python 3.13.9 ambos SDK devuelven los bites completos del activo compartido de ambos ID y repiten `SDK.INVALID_MANIFEST` y se negó. Se realizó el examen, incluido el Ajv 8.17.1. No hay cambios en el SDK.

A continuación, verifique el esquema de vinculación cuando se utiliza el mismo ID de la fuente en otro documento o roles diferentes.

<a id="2026-11-28--expression資源の媒体型と長さを照合"></a>
## 2026-11-28 — La expresión de los medios y la longitud de los recursos.

Esquema de expresión 1.0.0 de 5.4.0 `#/$defs/Resource` Se utilizó el ejemplo 3. De los resultados de la transición del ejemplo 03, la vinculación correcta de los recursos, el tipo de medios de la parte del documento sólo se vincula diferente, y el largo de la parte del documento solo se vincula diferente. Ajv 8.17.1 aceptó la estructura de tres documentos de expresión. Node 24.19.0 y Python 3.13.9 ambos SDK devuelven el bito completo del activo con la vinculación correcta y los dos restantes. `SDK.INVALID_MANIFEST` y se negó. No hay cambios en el SDK y la distribución.

A continuación, si se refiere a un mismo activo de varios recursos y se refiere a la repetición de la vinculación a los mismos recursos.

<a id="2026-11-28--core資源束縛の解決とsha-256照合"></a>
## 2026-11-28 — Solución de la conexión de recursos básicos y la conexión de SHA-256

5.4.0 Core estándar. `#/$defs/resource` Comparamos las reglas de la vinculación de activos. Los pases de activos en URI y ZIP de Core son diferentes, con un ZIP común, y los API de solución de ambos SDK devuelven el mismo bit completo. Si se cambia el SHA-256 en el Cuervo, ambos SDK `SDK.INVALID_MANIFEST` Lo devuelve. Node 24.19.0, Python 3.13.9 y Ajv 8.17.1 se han confirmado. El SDK no ha cambiado.

Cuando se produce el core a través de AJV, es necesario que visite los testes tradicionales. `ordinal` Me di cuenta de que no hay. Se modificó la entrada de la prueba y se realizó el examen estructural. La cobertura de los elementos obligatorios de Visit de la parte SDK se verifica por separado.

Como la forma de los recursos de Fixed Core no tiene un tipo de medios y una longitud, la siguiente es verificar el valor del lado del documento y la conexión de los activos con los dos elementos en los recursos de expresión.
