<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-029.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-029.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-029.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-029.md)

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

[Todos los registros](PROGRESS.md) · 2801–2900

<a id="aaxを操作対象から外し保存済みデータを保持することを検証"></a>
## Verificar la conservación de datos AAX guardados fuera del alcance de operaciones nativas

El paquete npm y el wheel candidatos conservaron la declaración y el estado de un dispositivo AAX existente, así como los recursos empaquetados, al actualizar el estado VST3 en el mismo paquete. Ambos rechazaron la edición directa del estado AAX. [API de estado de complementos](../sdk/API_REFERENCE.md#replace-saved-plug-in-state)

<a id="候補npmとwheelで実vst3のproject-syncとundoを確認"></a>
## Verificar Project Sync y deshacer con VST3 nativo en los paquetes npm y wheel candidatos

Los SDK candidatos instalados verificaron 11 etapas desde una propuesta de VST3 nativo hasta la edición, el guardado, deshacer, rehacer y la reapertura, así como siete exportaciones OSTFP. Otro proceso volvió a abrir el proyecto guardado y las propuestas y suscripciones obsoletas no tuvieron efecto. [Procedimiento de verificación de Project Sync](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="別リポジトリのdawで実vst3から編集済みコピーを保存"></a>
## Guardar copias editadas a partir de propuestas VST3 reales en un DAW de otro repositorio

Una compilación existente del DAW para Windows probó la división de notas, las propuestas de escalas y la edición de velocidad en un intervalo. En 16 casos con archivos Core independientes y OSTFP de Core 5.4 y 6.0, se volvió a abrir la copia guardada y se verificaron el archivo original y los miembros del paquete que no se editaron.

<a id="dawの実行ファイルと操作ログを検証報告に記録"></a>
## Registrar el ejecutable del DAW y su registro de transacciones en el informe de verificación

La prueba de arranque de OSTF Tools guarda las huellas SHA-256 del ejecutable del DAW y del registro de transacciones para poder comprobarlas después. [Procedimiento de verificación de Tools externos](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="sqlite保存の応答前に終了した場合の復旧を検証"></a>
## Verificar la recuperación si el proceso de SQLite termina antes de responder

En cuatro combinaciones de paquetes npm y wheel publicados y candidatos, el proceso de escritura terminó tras confirmarse el guardado. El otro SDK volvió a abrir el OSTFP guardado y encontró el comprobante mediante la identidad conservada. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="npmとwheelの間でostfpとsqliteの保存記録を引き継ぐ"></a>
## Intercambiar OSTFP y comprobantes de guardado de SQLite entre npm y wheel

Cuatro combinaciones de paquetes publicados y candidatos volvieron a abrir un OSTFP editado, verificaron su comprobante de guardado y restauraron los bytes originales. Cada etapa de Python se ejecutó en un proceso separado. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版の間でsqliteの保存を引き継ぐ"></a>
## Compartir guardados de SQLite entre las versiones publicada y candidata

Se verificaron el OSTFP editado y su comprobante al reconectar en ambos sentidos. Se rechazaron las escrituras sobre una revisión obsoleta y se restauró el OSTFP original como una nueva revisión. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版でostfpの編集と再読込を検証"></a>
## Verificar la edición y reapertura de OSTFP en las versiones publicada y candidata

El mismo código TypeScript cambió de 80 a 96 la velocidad de una nota en OSTFP y confirmó el cambio al volver a abrirlo. Ambos SDK conservaron el archivo original y rechazaron otra edición con la identidad o la velocidad anterior. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版で既存のtypescriptコードを検証"></a>
## Verificar código TypeScript existente con la versión publicada y la candidata

El mismo código que usa la entrada raíz pública de npm pasó la comprobación de tipos y la ejecución con SDK 0.12.0 y el candidato para Windows. Las lecturas de Core y OSTFP devolvieron la altura MIDI 69, y el archivo empaquetado conservó los bytes originales. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版でpython-apiの引数を照合する"></a>
## Comparar los parámetros de la API de Python con la versión publicada

Además de los nombres públicos, se comprobaron el orden posicional, los nombres de palabra clave, el tipo de parámetro y si puede omitirse. Se verificaron 557 firmas de SDK 0.12.0 frente al wheel candidato para Windows. Se rechazó una copia de prueba con una palabra clave renombrada y un nuevo argumento obligatorio. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="windowsの配布検査を通しで実行し成果物を照合"></a>
## Completar las pruebas de distribución en Windows y verificar los artefactos

Se verificaron las API funcionales, la CLI, OSTF Tools y los ciclos de ida y vuelta de Core y OSTFP candidatos con instalaciones aisladas de npm y wheel. Se regeneraron los 18 esquemas públicos y los textos normativos empaquetados, y se verificaron el informe de distribución, los paquetes y los registros. Las pruebas se ejecutaron en un árbol de trabajo local con cambios. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="windowsでrustとportable-dspの公開入口を検証"></a>
## Verificar las entradas públicas de Rust y Portable DSP en Windows

Se verificaron 34 casos de Rust entre pruebas unitarias, grupos funcionales de la API y lectura de OSTFP candidato. Se compiló Portable DSP con su ABI de C y se ejecutaron ejemplos independientes de C++ y C con el paquete instalado. También se comprobaron 64 símbolos exportados de C y 35 identificadores de capacidades. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md)

<a id="録音付きスコアの移行をconversion-apiから呼ぶ"></a>
## Migrar un archivo de canción y sus grabaciones con la API de Conversion

Las API de Conversion de TypeScript y Python permiten migrar un archivo Core 5.4 independiente y sus grabaciones a Core 6.0. Reutilizan la función de la raíz y conservan la ruta relativa y los bytes de cada grabación. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)

<a id="ostf-toolsの起動記録に使用したsdkを残す"></a>
## Registrar el SDK usado en las pruebas de arranque de OSTF Tools

El informe registra cómo cargan el SDK los hosts de referencia y, si usan paquetes instalados, sus nombres, versiones y huellas SHA-256. En Windows se registraron y verificaron de nuevo 26 casos con instalaciones de npm y wheel. [Procedimiento de verificación de Tools externos](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="配布sdkでostf-toolsの発見と外部起動を検証する"></a>
## Verificar el descubrimiento y arranque externo de OSTF Tools con los SDK instalados

Los hosts de referencia pueden usar instalaciones aisladas de npm y wheel. Si falta una ruta de instalación, el inicio falla. [Procedimiento de verificación de Tools externos](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="保存の読み直しで改訂番号と照合したバイト列を結び付ける"></a>
## Mantener juntos los bytes verificados y la revisión al conciliar el guardado

La recuperación de puntos de guardado en TypeScript y JavaScript conserva la revisión y los bytes de la misma lectura posterior al guardado. Reutilizar el objeto de respuesta durante la verificación ya no hace que se indique como guardada una revisión diferente. [Conciliación del guardado](../sdk/API_REFERENCE.md#sqlite-save-receipts)

<a id="sqliteの保存と保存記録を同時に確定する"></a>
## Confirmar juntos el punto de guardado de SQLite y su recibo

Ambos adaptadores SQLite revierten los cambios del punto de guardado cuando falta el recibo. La revisión guardada y los bytes originales siguen disponibles. [Recibos de guardado en SQLite](../sdk/API_REFERENCE.md#sqlite-save-receipts)

<a id="project-syncの照合で曖昧な観測値を拒否する"></a>
## Rechazar observaciones ambiguas de Project Sync

El verificador de guardado y reapertura rechaza claves duplicadas en trazas e informes, números alterados por el redondeo y posiciones de notas booleanas. Se volvió a verificar la evidencia VST3 guardada del host de referencia. [Procedimiento de verificación de Project Sync](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="windowsでnpmとwheelの配布検査を完了する"></a>
## Completar la verificación de los paquetes npm y wheel en Windows

Las instalaciones aisladas de ambos SDK superaron las pruebas de CLI, OSTF Tools, conversión, ida y vuelta y esquemas candidatos. Se regeneraron los 18 esquemas de la estructura pública y se verificaron la coincidencia de la estructura y el informe de distribución. Este registro corresponde al árbol de desarrollo local. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="ノート分割とスケール追加で呼び出し時の変更案を保持する"></a>
## Conservar la propuesta inicial al dividir notas y añadir escalas

Las aplicaciones de TypeScript y JavaScript pueden reutilizar los búferes después de iniciar un guardado de Core u OSTFP. Se conservan la selección y los nuevos ID de división, los límites ZIP de OSTFP y los datos para verificar la identidad de Core. [API de edición](../sdk/API_REFERENCE.md)

<a id="ベロシティの一括編集とcomp出力編集で呼び出し時の入力を保持する"></a>
## Conservar las entradas de las ediciones de velocidad por lotes y de salidas Comp

Las ediciones por lotes de Core y OSTFP y las ediciones de salidas Comp conservan las entradas de la llamada. Los cambios posteriores en la selección o la propuesta no alteran la edición guardada. Se rechaza una identidad de Core que ya estaba obsoleta al iniciar la llamada. [Ediciones por lotes y de salidas Comp](../sdk/API_REFERENCE.md)

<a id="ostfpのベロシティ編集は呼び出し時の変更案を保存する"></a>
## La edición de velocidad de OSTFP guarda la propuesta recibida en la llamada

La edición de un clip en TypeScript y JavaScript captura el objetivo, la selección, los valores de velocidad y los límites ZIP al iniciar el procesamiento asíncrono. El llamante puede preparar otra edición durante el procesamiento y el resultado original se mantiene. [API de guardado](../sdk/API_REFERENCE.md)

<a id="正式公開されたsdkの公開名を照合する"></a>
## Comprobar los nombres públicos del SDK publicado

Se compararon los paquetes publicados del SDK 0.12.0 con la compilación de desarrollo en Windows. Se conservan las entradas raíz y SQLite, 311 nombres públicos de JavaScript, 467 declaraciones de TypeScript y 568 nombres públicos de Python. La declaración de SQLite se comprobó por separado. [Procedimiento de comparación](../sdk/API_ARCHITECTURE.ja.md#正式配布の公開名を照合する)

<a id="sdkの機能別入口と互換性を照合する"></a>
## Comprobar las entradas funcionales del SDK y su compatibilidad

El diseño funcional documenta las condiciones de migración de la conversión, la salida y el análisis de Studio, y propone contratos para resultados de conversión y trabajos largos. Las comprobaciones de npm y wheel verifican un nombre público principal en cada uno de los ocho grupos y su identidad con la exportación raíz. [Arquitectura funcional de la API](../sdk/API_ARCHITECTURE.ja.md)

<a id="portable-dspのwavを宣言どおりの長さで確定する"></a>
## Guardar los WAV de Portable DSP con la longitud declarada

La escritura WAV en Python comprueba los bytes PCM reales frente al número de fotogramas declarado. Descarta escrituras cortas o largas en el archivo temporal y conserva un destino creado durante la operación. [Ejemplo de escritura WAV](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="pythonから読み取り専用のチャンネル別音声を処理する"></a>
## Procesar planos de audio de solo lectura desde Python

Los ejemplos Python de Portable DSP aceptan entradas Float32 de solo lectura con salidas escribibles. El adaptador comprueba el límite de fotogramas antes de copiar la entrada de solo lectura y toma prestados los búferes escribibles. [Búferes por canal](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

<a id="musicxmlの冒頭テンポ取り込みを機能照会に追加する"></a>
## Anunciar la importación del tempo inicial de MusicXML en la consulta de capacidades

Los Implementation Profiles de JavaScript y Python declaran la misma oferta. Las aplicaciones pueden consultar las versiones de MusicXML y Core, el límite de Core y el alcance de tempo inicial. [API de tempo inicial](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="typescriptのconversion-apiでmusicxmlの冒頭テンポを取り込む"></a>
## Importar el tempo inicial de MusicXML con la API Conversion de TypeScript

La vista previa y la preparación están disponibles desde la raíz y el grupo Conversion. Las comprobaciones de tipos en el paquete npm instalado distinguen el rechazo de un resultado con candidato. [API de tempo inicial](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="typescriptもmusicxmlの冒頭テンポをcore候補に反映する"></a>
## Preparar un candidato Core con el tempo inicial de MusicXML en TypeScript

Compara las vistas previas, los resultados de conversión y los bytes del candidato de TypeScript y Python para el mismo XML y Core. Una pequeña diferencia decimal exacta en el BPM o la marca de tempo guardados se detecta como conflicto. [Pasos para verificar el candidato de tempo](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="typescriptがmusicxmlのバイト列から冒頭テンポを読む"></a>
## Leer el tempo inicial de MusicXML desde bytes en TypeScript

Node.js lee el XML original y compara el tempo y las omisiones con Python. Rechaza UTF-8 no válido, DTD, XML mal formado y entradas demasiado grandes. [Pasos para verificar el tempo inicial](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="typescriptでmusicxmlの冒頭テンポ情報を抽出する"></a>
## Extraer el tempo inicial de MusicXML en TypeScript

El extractor lee el tempo de reproducción, la marca impresa y las omisiones del XML ya analizado. Calcula las duraciones con puntillo y los decimales largos como razones de enteros y compara el resultado con la vista previa de Python. [Pasos para verificar el tempo inicial](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="pythonのconversion-apiでmusicxmlの冒頭テンポを取り込む"></a>
## Importar el tempo inicial de MusicXML con la API Python

Comprueba el XML original y el Core de base con los dos hashes. La aplicación recibe el candidato y las ubicaciones de las omisiones antes de decidir si lo guarda. [API de tempo inicial](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="musicxmlの冒頭テンポ処理をpython-sdk内で共有する"></a>
## Compartir el procesamiento del tempo inicial dentro del SDK de Python

El paquete Python incluye el análisis de MusicXML, la vista previa de importación y la preparación del candidato Core. Los comandos de referencia usan la misma implementación y conservan sus entradas, salidas y diagnósticos. [Ejemplo de candidato de tempo](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlのテンポ候補を別のsdkで開く"></a>
## Abrir los candidatos de tempo de MusicXML en otro SDK

La prueba de distribución verifica en JavaScript cuatro resultados de conversión del ejemplo de Python. Comprueba los bytes del candidato, las identidades de los archivos originales, las ubicaciones de las omisiones y la conservación de los decimales largos. [Abrir un candidato de tempo](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlのテンポ候補と省略の報告を照合する"></a>
## Vincular el candidato de tempo de MusicXML con sus omisiones

El resultado de referencia identifica el MusicXML de entrada, el Core de base y el candidato de salida. El modo predeterminado rechaza el candidato si hay omisiones. Con permiso explícito se obtiene un candidato con las ubicaciones de las omisiones. [Ejemplo de candidato de tempo](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlの冒頭テンポを取り込むときの診断"></a>
## Diagnósticos al importar el tempo inicial de MusicXML

La vista previa localiza el texto y las dinámicas que comparten la indicación de tempo inicial. Al preparar el candidato Core se verifica el SHA-256 del MusicXML original. [Ejemplo de referencia para importar el tempo](../examples/sdk/musicxml-playback/README.md#preview-an-import-into-an-existing-score)

<a id="機能別apiの入口を配布物から照合する"></a>
## Verificar los grupos de API en los paquetes instalados

La prueba de distribución instala los paquetes npm y wheel de forma aislada y verifica que los ocho grupos existentes exponen los mismos valores y funciones que la raíz. Audio Processing usa las pruebas de distribución independientes de Portable DSP. [Arquitectura de la API pública por función](../sdk/API_ARCHITECTURE.ja.md)

<a id="portable-dspの移設先からcとcをビルドする"></a>
## Compilar aplicaciones C y C++ tras trasladar Portable DSP

La prueba de distribución de CMake comprueba que las cabeceras, las bibliotecas estáticas, las DLL y las bibliotecas de importación se resuelven dentro de la instalación indicada. En Windows se compilaron los ejemplos de C y C++ después de trasladar una instalación personalizada con espacios. [Compilar Portable DSP](../sdk/portable-dsp/README.md#build-and-run)

<a id="portable-dspのチャンネル別バッファーの重複を検出する"></a>
## Detectar búferes de canal solapados de Portable DSP

Gain Smoother y Delay en C++ rechazan los búferes de canal duplicados o solapados antes de cambiar el audio, el estado de la rampa o el historial del retardo. El cliente enlazado con la ABI de C anterior también se ejecutó con la DLL nueva. [Búferes por canal](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

<a id="ostfpの一覧取得と外部素材の照合をメタデータから独立させる"></a>
## Permitir el inventario de OSTFP y la comprobación de recursos externos con metadatos ajenos

En OSTFP de las familias 5.4 y 6.0 se pueden listar los documentos y recursos guardados aunque los metadatos del manifiesto ajenos al inventario contengan valores de alta precisión. La comprobación de recursos externos coteja los bytes facilitados por quien llama con la declaración y conserva el OSTFP original. [API para hosts](../sdk/API_REFERENCE.md#ostfp-host-inventory)

<a id="オーディオ範囲とvisitのcompを編集してもmanifestの精度を保つ"></a>
## Conservar la precisión del manifiesto al editar regiones de audio y Comps de Visit

Al recortar o mover Audio Regions y al establecer o borrar un Comp de Visit, se actualiza el SHA-256 de Production y se conservan las representaciones decimales originales de los metadatos ajenos a la edición. La comprobación compara los OSTFP candidatos generados por TypeScript y Python. [API de edición de audio](../sdk/API_REFERENCE.md#stage-a-native-audio-region-crop)

<a id="ostfpの曲名と副題を編集してもmanifestの精度を保つ"></a>
## Conservar la precisión del manifiesto al editar títulos y subtítulos de OSTFP

TypeScript y Python actualizan los SHA-256 afectados al editar el título o el subtítulo de un OSTFP candidato y conservan la representación original de los decimales ajenos a la edición en el manifiesto. Los cambios de título y la adición y eliminación de subtítulos también se verifican en instalaciones aisladas del SDK. [API de edición](../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

<a id="musicxmlの保存検証でjsonの値と型を照合する"></a>
## Comprobar los valores y tipos JSON en los archivos guardados de reproducción de MusicXML

Las comparaciones de Manifest, Core y Production guardados conservan la precisión numérica y rechazan la sustitución de booleanos por números. Se siguen aceptando representaciones numéricas equivalentes. [Instrucciones de verificación](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="musicxmlの再生報告にdawのビルドと操作ログを記録する"></a>
## Registrar la compilación del DAW y el registro de transacciones en los informes de reproducción de MusicXML

Un informe de reproducción de MusicXML puede registrar los SHA-256 del ejecutable del DAW y del registro de transacciones, así como el commit indicado. Al repetir la verificación se cotejan esos datos antes de revisar el OSTFP, el WAV y la aprobación guardados. [Instrucciones de verificación](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="フリーズの受入報告にdawのビルドと操作ログを記録する"></a>
## Registrar la compilación del DAW y el registro de transacciones para comprobar la congelación

El informe de captura puede registrar los SHA-256 del ejecutable del DAW y del registro de transacciones y el commit de origen indicado. La verificación comprueba los mismos archivos y verificador, junto con el OSTFP y el audio capturados. [Verificar las exportaciones del DAW](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="cとrustのネイティブ読取記録を再照合する"></a>
## Volver a verificar las pruebas de lectura nativa en C++ y Rust

Los registros y seis ejecutables se guardan juntos para comprobar en otro entorno los recuentos de pruebas, los SHA-256 y el commit registrado. La verificación de las pruebas existentes de Windows fue correcta. Se rechazaron los cambios en un registro, un recuento o un ejecutable, así como la atribución a un candidato de un informe creado con cambios sin commit. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="配布候補のcli記録で移行と検証の結果を照合する"></a>
## Comprobar los resultados de migración y validación en los registros CLI de la versión candidata

El verificador de artefactos de Windows, macOS y Linux comprueba que npm y wheel registren los resultados de migración y los diagnósticos del validador. Si falta un resultado, la verificación falla aunque se vuelva a calcular el hash del registro. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

Se repitió en Windows la comprobación completa de la distribución, incluidas las instalaciones aisladas, los esquemas candidatos y las conversiones de ida y vuelta de Score y OSTFP. Se volvieron a cotejar los hashes, los metadatos de los paquetes y los diagnósticos de la misma distribución. [Registro de ejecución](../../../../STATUS.json)

<a id="配布sdkでlite変換とostfp検証の境界を確かめる"></a>
## Comprobar los límites de la conversión a Lite y la validación de OSTFP con el SDK distribuido

Se crean un OSTFP 5.4 con solo la partitura y un OSTFP 6.0, se revisan con su validador y se cotejan sus bytes originales. La conversión a Lite conserva las posiciones y alturas de las notas del ejemplo 5.4 y devuelve errores del SDK para una entrada 6.0 o tempos cuyo valor exacto no puede preservar. Estos casos forman parte de las comprobaciones de las distribuciones npm y wheel. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md)

<a id="rustプレビューにcoreとvalidationの入口を追加する"></a>
## Puntos de entrada de Core y Validation en la vista previa de Rust

Las declaraciones existentes también se pueden importar desde los módulos funcionales. Una compilación de un crate externo en Windows comprobó que los cálculos de tiempo, la verificación de recursos y los errores funcionan con los tipos públicos existentes. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md) · [API de Rust y ejemplo](../sdk/reference/rust/README.md)

<a id="フリーズ解除の保存検証で微小なセンドゲイン変更を検出する"></a>
## La verificación de congelación detecta cambios pequeños en la ganancia de envío tras descongelar

Comparar los números de Production Session y del manifiesto sin redondear. Se aceptan representaciones numéricas equivalentes. La comparación PCM conserva su tolerancia. En Windows pasaron 30 pruebas de captura y 13 de Project Sync. [Verificar las salidas del DAW](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="project-syncの保存検証で微小なテンポ変更を検出する"></a>
## Detectar pequeños cambios de tempo al verificar el guardado de Project Sync

Para comprobar ediciones ajenas al cambio de velocidad, el verificador compara como decimales exactos los números del Score, la sesión de producción y el Manifest. Acepta representaciones equivalentes y detecta cambios de tempo que antes quedaban ocultos por el redondeo binario. [Procedimiento de verificación para DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="musicxml再生の採取結果を保存済み報告と照合する"></a>
## Comparar la captura de reproducción de MusicXML con el informe guardado

Un informe de verificación del DAW guardado permite volver a comprobar el OSTFP, los WAV, el historial de guardado, el MusicXML y las aprobaciones de temporización. El diagnóstico JSON identifica el archivo cuyos bytes cambiaron, incluso si el estado guardado o el audio son equivalentes. [Procedimiento para volver a verificar MusicXML](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="トラックフリーズの採取ファイルを保存済み報告と照合する"></a>
## Comparar las capturas de congelación con el informe guardado

El informe guardado permite volver a verificar los archivos OSTFP y WAV de la captura de congelación. SHA-256 detecta cambios en los bytes del WAV aunque las muestras de audio sean idénticas. [Volver a verificar los archivos exportados por el DAW](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="project-syncの報告にdawの実行ファイルとログを記録する"></a>
## Registrar el ejecutable y el registro del DAW en el informe de Project Sync

El informe puede registrar las huellas SHA-256 del ejecutable y del registro de transacciones junto con los archivos exportados por el DAW. Un host de referencia del SDK en Windows y un VST3 en ejecución produjeron 11 etapas y siete archivos OSTFP. Se verificaron la importación y la comprobación sin conexión. [Procedimiento de verificación para DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="公開済みvalidatorの拒否結果を保つ"></a>
## Conservar el resultado de rechazo del validador publicado

Si una dependencia de recursos de Reproducibility es cíclica o no se resuelve en un paquete OSTFP 6.0, el validador conserva los códigos de error y de salida del SDK 0.12.0 e indica el archivo interno y la ubicación de la referencia. El inventario se obtiene después de abrir el paquete. [Diagnóstico ejemplo](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

<a id="公開済みのostfp検査インターフェースを保つ"></a>
## Conservar la interfaz de inspección OSTFP publicada

La comparación con los paquetes npm y wheel publicados del SDK 0.12.0 mostró que el tipo de inspección OSTFP y su constructor habían adquirido elementos obligatorios. TypeScript ofrece los fotogramas de audio y las cadenas laterales en el resultado de lectura. Python suministra las operaciones al abrir el proyecto. El tipo y los argumentos posicionales existentes siguen disponibles. [Arquitectura de la API pública](../sdk/API_ARCHITECTURE.ja.md)

<a id="60-ostfpのgeneration-contextで拒否の位置を返す"></a>
## Ubicar los errores de Generation Context en OSTFP 6.0

Los validadores de TypeScript y Python informan el nombre del archivo interno y su JSON Pointer cuando el identificador activo, la referencia al Score o el identificador del recurso de la instantánea detienen la validación. Los vínculos ausentes, los ZIP dañados y los estados musicales diferentes generan diagnósticos en la referencia a la instantánea. [Diagnóstico ejemplo](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

<a id="60-ostfpの依存関係の診断位置を返す"></a>
## Ubicar diagnósticos de dependencias en OSTFP 6.0

Las API y CLI de validación de TypeScript y Python informan los ciclos de Reproducibility con el nombre del archivo interno y su JSON Pointer. En Windows, una entrada con 33 ciclos devolvió 32 hallazgos y un aviso de límite. El lector estricto rechazó la entrada y la CLI localizó el campo que detuvo la validación. [Diagnóstico ejemplo](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

<a id="crustのネイティブ試験結果を個別に記録"></a>
## Registro separado de las pruebas nativas de C++ y Rust

La CI nativa registra el número de casos compartidos, los totales de pruebas de Rust y los hashes de los ejecutables y registros. La distribución de paquetes y la verificación del DAW independiente se siguen en sus propios registros.

<a id="cとrustで同じostf入力を検証"></a>
## Verificación de las mismas entradas OSTF en C++ y Rust

Se compilaron C++ y Rust en Windows. Cada implementación verificó 54 casos de recursos y 74 casos de posición de tramas de audio. La CI de Rust incorpora diez pruebas con casos de ZIP32, ZIP64, vínculos de recursos del Manifest y ejemplos 5.4 comprimidos con Deflate.

<a id="機能別apiの隔離インストールを照合"></a>
## Importaciones por función verificadas en instalaciones aisladas

Las instalaciones nuevas de npm y wheel en Windows ofrecieron ocho puntos de entrada por función que resolvieron los mismos objetos que la raíz pública. Las pruebas de generación también pasaron con las versiones de Node.js y Python fijadas por CI.

<a id="dawが出力したproject-syncの記録を直接検証"></a>
## Verificación directa de los datos de Project Sync exportados por el DAW

El comprobador valida la traza, los OSTFP y las solicitudes y respuestas VST3 de una prueba del DAW sin iniciar un adaptador. El informe de importación registra los hashes para volver a verificar esos archivos. [Procedimiento de reproducción para DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="ostf-toolsのネイティブ提案を保存結果と照合"></a>
## Propuesta nativa de OSTF Tools cotejada con la edición guardada

El anfitrión de referencia conserva el descriptor, la solicitud de edición y la propuesta originales de VST3 para cotejarlos con la edición confirmada de la nota. La prueba de referencia en Windows con un VST3 con estado verificó el guardado, la reapertura, Deshacer y el punto de control tras un rechazo. [Procedimiento de reproducción para DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="clapの再生記録と実行バイナリを照合"></a>
## Verificación de la reproducción CLAP frente a los binarios nativos

La prueba de referencia de cadena lateral CLAP conserva el ejecutable del host y el complemento y coteja sus tamaños y hashes SHA-256 con el registro de guardado y reapertura. El informe registra por separado la comprobación de los binarios, las solicitudes de reapertura y las diferencias PCM.

<a id="サイドチェーン計測に実行時のバイナリを保存"></a>
## Binarios utilizados en las mediciones de cadena lateral

La evidencia de cadena lateral incorpora la biblioteca compartida y el inspector WAV que se usaron en la medición. La verificación comprueba sus tamaños y hashes SHA-256. El nuevo renderizado con otra biblioteca se registra por separado.

<a id="portable-dspの旧cクライアントで状態付き処理を検証"></a>
## Procesamiento con estado verificado con un cliente C histórico de Portable DSP

Se reconstruyó el cliente C anterior a las curvas de cadena lateral y se ejecutó el mismo binario con la DLL original y la actual. En Windows superó las comprobaciones de retardo, filtros, cadena lateral y limitación con anticipación, entre otras operaciones. [Procedimiento de sustitución de la biblioteca](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="audio-analysisの機能別入口"></a>
## Puntos de entrada de Audio Analysis

Los puntos de entrada de Audio Analysis para TypeScript y Python reúnen las API de comparación WAVE y auditoría PCM. Ambas instalaciones aisladas compararon dos tramas PCM16 y PCM24 y detectaron una diferencia de amplitud de un paso de cuantización PCM24. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

<a id="generationの機能別入口"></a>
## Puntos de entrada de Generation

Los puntos de entrada de Generation para TypeScript y Python reúnen las API existentes de armonía, melodía, bajo, ritmo y frases. Ambas instalaciones aisladas generaron una frase en compás ternario y coincidieron en el número de notas tras aplicarla. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

<a id="renderingの機能別入口"></a>
## Puntos de entrada de Rendering

El renderizador de grafos DSP en serie se puede importar desde Rendering en TypeScript y Python. El ejemplo FIR produjo las mismas tres tramas de salida en ambas instalaciones aisladas. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

<a id="toolsとpluginの機能別入口"></a>
## Puntos de entrada de Tools y Plugin

Tools reúne la negociación de operaciones, la vista previa de ediciones y la sincronización. Plugin lee los parámetros facilitados por el anfitrión y comprueba las propuestas según sus tipos, permisos y revisiones. Las pruebas de referencia se ejecutaron con instalaciones aisladas de npm y wheel. [Puntos de entrada y ejemplos ejecutables](../sdk/API_ARCHITECTURE.ja.md#tools-plugin-entry-points)

<a id="windowsのsdk配布とtools参照ホストを再検証"></a>
## Volver a verificar la distribución del SDK en Windows y los anfitriones de referencia de Tools

Los paquetes locales npm y wheel superaron las comprobaciones de distribución y las pruebas de ida y vuelta de Core y OSTFP. Se compilaron los 18 esquemas de la estructura pública y se cotejaron el catálogo regenerado y las identidades de los artefactos de distribución. Otra ejecución probó 26 casos de Tools, desde el descubrimiento hasta Undo, con anfitriones de referencia de Python y JavaScript, y volvió a verificar la evidencia conservada.

<a id="windowsで旧c-abiの実行ファイルを再検証"></a>
## Volver a comprobar un ejecutable histórico de C ABI en Windows

Se instaló Portable DSP y se ejecutaron el ejemplo independiente en C y 25 pruebas en C++. El mismo ejecutable enlazado con la ABI 1 histórica produjo una salida idéntica con la DLL histórica y la actual. [Procedimiento de sustitución de la biblioteca ABI](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="coreの機能別入口"></a>
## Puntos de entrada de Core

Las importaciones de Core permiten abrir Scores independientes y OSTFP, leer los bytes originales de los documentos y consultar intervalos del Score. La guía explica el alcance en 5.4 y 6.0 y muestra cómo leer la primera nota de un proyecto 6.0. [Alcance de Core](../sdk/API_ARCHITECTURE.ja.md#core-entry-points)

<a id="60-ostfpの検査をsdkから呼ぶ"></a>
## Validar un OSTFP 6.0 desde el SDK

La API de Validation comparte con la CLI las comprobaciones de paquetes 6.0. Las revisiones de referencias de tomas, Generation Context y Reproducibility indican nombres de miembros y JSON Pointer cuando están disponibles. [Un ejemplo de diagnóstico](../examples/sdk/validator-diagnostics.ja.md)

<a id="windowsでcパッケージ読取を照合"></a>
## Verificar el lector C++ de paquetes en Windows

El trabajo candidato de Windows ya incluye la prueba compartida del lector C++. Una compilación local con MSVC verificó los archivos Stored y Deflate, rechazó referencias y sumas incorrectas y superó 54 casos de recursos y 74 de posiciones de fotogramas de audio. GitHub Actions está configurado para compilar desde el código fuente la versión fijada de zlib. Su ejecución está pendiente. [zlib 1.3.2](https://github.com/madler/zlib/releases/tag/v1.3.2)

<a id="coreとostfpのvalidation入口"></a>
## Importaciones de Validation para Core y OSTFP

Las importaciones de Validation de TypeScript y Python exponen ocho comprobaciones existentes. La revisión de tomas de Core señala referencias rotas de 6.0 con un JSON Pointer. La validación por etapas de OSTFP cubre 5.4 y la CLI existente cubre OSTFP 6.0. [Versiones compatibles y alcance](../sdk/API_ARCHITECTURE.ja.md#validation-entry-points)

<a id="lite変換の機能別入口"></a>
## Importaciones por función para la conversión Lite

[Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)ahora describe las importaciones y los resultados de conversión Lite. Las instalaciones aisladas de Windows confirmaron que ambas importaciones apuntan a las mismas funciones y verificaron siete casos de Core y OSTFP a Lite. El paso siguiente es comparar el alcance y las ubicaciones de diagnóstico de las operaciones candidatas de Validation.

<a id="4言語で同じcoreの音声フレーム計算を照合"></a>
## Comparar el cálculo de fotogramas del mismo Core en cuatro lenguajes

Los casos compartidos de Core 5.4 y 6.0 se ejecutan en TypeScript, Python, C++ y Rust. Comprueban fracciones al cruzar un cambio de tempo, redondeo de medio fotograma, límites de numerador y denominador de 64 bits y posiciones redondeadas seguras de acuerdo con cada contrato.

<a id="sdk-10候補の検証範囲を整理"></a>
## Conciliar las pruebas de los candidatos al SDK 1.0

La arquitectura de API enumera las pruebas y comprobaciones pendientes de nueve grupos. La distribución selecciona la prueba de Source Tick a fotogramas. En Windows, los paquetes npm y wheel instalados comprobaron posiciones distintas de cero en 5.4 y fracciones exactas y redondeo al cruzar un cambio de tempo en 6.0.

<a id="sdk候補の3環境の配布記録を一括で照合"></a>
## Comparar las pruebas del candidato SDK en los tres entornos

Se añadió un trabajo agregado que vuelve a verificar los candidatos de Ubuntu, macOS y Windows y compara el commit, las versiones del SDK y del runtime, las capacidades y las identidades de los esquemas públicos. Se usaron registros sintéticos de plataforma para comprobar en local el rechazo de pruebas ausentes o incoherentes.

<a id="lite変換の実行記録を配布成果物に含める"></a>
## Conservar los resultados de conversión Lite con los artefactos

El informe de distribución vincula siete casos de conversión Lite ejecutados en instalaciones aisladas de npm y wheel. El verificador coteja los resultados de ambos lenguajes con las entradas del repositorio y comprueba el contenido e identidad del candidato y la ubicación de los diagnósticos de rechazo.

<a id="ostfpからliteへの変換を共通の結果で扱う"></a>
## Gestionar OSTFP a Lite mediante el resultado compartido

La conversión de OSTFP a Lite usa el mismo tipo para resultados completos, parciales y rechazados. La comprobación distingue las rutas de Manifest y Score y comprueba que la identidad del archivo de origen coincide con la usada en la conversión satisfactoria.

<a id="coreからliteへの変換を共通の結果で扱う"></a>
## Gestionar Core a Lite mediante un resultado compartido

TypeScript y Python devuelven resultados completos, parciales o rechazados con el informe existente. El llamador autoriza cada campo Song que se omite. La representación numérica puede variar, de modo que se comparan los datos y diagnósticos y se verifica cada resumen con los bytes de su SDK. El siguiente paso evalúa el contrato para OSTFP a Lite.

<a id="sdk-10に向けた機能別api設計"></a>
## Diseño funcional de API para el SDK 1.0

Se revisaron las API públicas y el código de conversión de Studio. El diseño describe responsabilidades, informes de pérdida y una migración que conserva los nombres públicos. La referencia ilustrada del SDK enlaza al diseño. El siguiente paso compara informes entre los dos lenguajes usando la conversión Lite existente. Los cambios son locales.

<a id="musicxmlの繰り返し候補をostfpに追加"></a>
## Añadir una repetición candidata de MusicXML a OSTFP

El candidato de repetición ya admite OSTFP. La referencia actualiza los resúmenes de Score y Production de solo enrutamiento y conserva los bytes WAV vinculados. Rechaza guardados intermedios, listas aprobadas alteradas y miembros no declarados. Las 102 pruebas MusicXML pasaron en Windows. Los cambios son locales.

<a id="musicxmlの繰り返しを既存coreに追加する候補を作成"></a>
## Preparar una repetición MusicXML en una partitura de Core existente

En Core independiente, la referencia asocia los compases MusicXML por ID de compás de Notation y de sección de Core y propone visitas si coinciden los rangos. Verifica la vista previa aprobada y las tres entradas antes de generar un resultado que conserva el contenido existente. En Windows se probó la inserción tras una introducción, la reutilización, el orden y los ticks de reproducción, y el rechazo de entradas modificadas o rangos incompatibles. Los cambios son locales.

<a id="musicxmlの小節をcore-visitのtick範囲に変換"></a>
## Convertir compases MusicXML a rangos de ticks para visitas de Core

La herramienta de referencia MusicXML ahora acepta un PPQ y genera un plan candidato de visitas de Core con los ticks de inicio y las duraciones de los compases. Las pruebas cubren acordes, notas de adorno, varias voces y cambios de divisions entre compases. Se devuelve un diagnóstico cuando las partes tienen duraciones distintas o los compases no se pueden expresar en ticks enteros. El SDK comprobó que un compás repetido conserva su tick de origen mientras avanza la posición de reproducción de la nota. Los cambios son locales.

<a id="musicxmlの繰り返しから小節の再生順を取得"></a>
## Leer el orden de reproducción de compases a partir de repeticiones de MusicXML

Se añadió un lector de referencia de MusicXML 4.0 que extrae un orden finito de compases a partir de una repetición explícita y dos voltas. Se probaron voltas de varios compases, los compases adyacentes y el rechazo de partes incompatibles y saltos sin soporte. El ejemplo publicado se conservó. La prueba quitó el atributo de repeticiones de una volta en una copia en memoria, creó visitas de Core con el orden calculado y verificó las posiciones de reproducción de las notas. Los cambios son locales.

<a id="jsonパイプの切断後に残った編集要求を止める"></a>
## Detener las ediciones pendientes al desconectar la tubería JSON

Se corrigió un problema de la tubería JSON de OSTF Tools que permitía cambiar parámetros mediante solicitudes en búfer o en confirmación después de detectar una desconexión. El adaptador comprueba la conexión antes de procesar la solicitud y justo antes de escribir. Las ediciones confirmadas antes de desconectar siguen visibles. La conexión nueva no puede usar el recibo ni la entrada de Deshacer de la anterior. Las pruebas en Windows incluyeron parámetros simulados y componentes VST3 y CLAP nativos de referencia. Los cambios son locales.

<a id="異常終了したostf-toolの提案を保存前に止める"></a>
## Detener las propuestas de OSTF Tools que terminan con error antes de guardar

En Windows, cuando una herramienta entregaba una propuesta completa y terminaba con un error, los anfitriones de referencia aplicaban y deshacían la edición antes de informar del fallo de conexión. Los anfitriones de JavaScript y Python ahora esperan a que la herramienta termine correctamente antes de pasar la propuesta a la vista previa. Las pruebas verificaron que un fallo antes de responder, durante la respuesta o justo después de una respuesta completa conserva la partitura independiente, la revisión OSTFP guardada y el historial de deshacer. Los cambios son locales.

<a id="project-syncで拒否後の保存改訂を照合"></a>
## Verificar las revisiones almacenadas tras rechazos de Project Sync

En el anfitrión de referencia VST3 de Windows, el guardado inicial y los guardados tras Deshacer y Rehacer produjeron revisiones distintas. Al rechazar propuestas obsoletas, no autorizadas y de una sesión anterior, se conservaron la revisión de almacenamiento y el OSTFP. La captura en vivo y la verificación sin conexión abarcaron 11 etapas y siete exportaciones OSTFP. El verificador trata la revisión del adaptador como una cadena, lo que permite usar otros adaptadores además de SQLite. Queda pendiente la prueba en una DAW independiente. Los cambios son locales.

<a id="project-syncで再読込前の編集接続を拒否"></a>
## Project Sync rechaza la suscripción de edición anterior al volver a abrir

El anfitrión de referencia VST3 de Windows volvió a abrir el proyecto en otro proceso. Una suscripción con permiso de edición de la sesión cerrada envió una propuesta a la nueva revisión 1. No se llamó al controlador de edición ni se produjeron notificaciones, lecturas o cambios en el OSTFP guardado. La captura en vivo y la verificación sin conexión comprobaron 11 etapas y siete exportaciones OSTFP. Queda pendiente la prueba en una DAW independiente. Los cambios son locales.

<a id="windowsでrustとcの読取プレビューを検証"></a>
## Verificar las vistas previas de los lectores de Rust y C++ en Windows

En Windows x64 pasaron 22 pruebas unitarias de Rust y una prueba de interoperabilidad con un OSTFP generado por TypeScript. Rust y C++ superaron 65 casos de tiempo de selección y 54 de recursos referenciados por partituras independientes. El lector de C++ comprobó el hash de un recurso DSP en OSTFP y rechazó una referencia obsoleta de Expression. Se añadió la prueba de Rust en Windows a la CI de distribución. Los cambios son locales.

<a id="配布報告のosとcpuアーキテクチャを照合"></a>
## Verificar el sistema operativo y la arquitectura de CPU en los informes de distribución

Los informes de distribución registran el entorno de ejecución de Node.js y Python. Una medición local de Windows x64 superó la nueva comprobación con artefactos conservados. El verificador rechazó sistemas operativos o arquitecturas incompatibles, Python de 32 bits y registros sin datos. Para Linux y macOS se usaron registros de ejemplo. Las pruebas de distribución nativas siguen pendientes. Los cambios son locales.

<a id="配布アーカイブの名前と版を隔離インストールの記録と照合"></a>
## Cotejar el nombre y la versión de los paquetes con los registros de instalación aislada

En Windows se instalaron de forma aislada los paquetes npm y wheel del SDK 0.12.0 y se comprobaron sus nombres, versiones y perfiles de implementación. Se rechazaron los archivos con una versión declarada distinta aun después de actualizar los hashes del informe. También se rechazó una rueda con varios registros de metadatos. Los cambios son locales.

Pasaron la prueba completa de distribución en Windows y la verificación independiente de artefactos. Se comprobaron las herramientas de línea de comandos instaladas, OSTF Tools, la generación sin conexión, la regeneración de 18 esquemas públicos candidatos y las conversiones de ida y vuelta de Core y OSTFP. El resultado corresponde al SDK 0.12.0 en el árbol de trabajo sin confirmar.

<a id="配布ciで候補スキーマの検証記録を必須にする"></a>
## Exigir pruebas de los esquemas candidatos en la CI de distribución

El verificador independiente ahora puede exigir la conformidad de los esquemas candidatos, la regeneración de la estructura de esquemas públicos y una prueba de ida y vuelta con esos esquemas. Aceptó el informe del SDK 0.12.0 guardado en Windows y rechazó tres informes a los que faltaba una prueba distinta. La CI de GitHub aún no se ha ejecutado con este cambio. Los cambios son locales.

<a id="旧版cアプリでportable-dspの共有ライブラリを入れ替える"></a>
## Sustitución de la biblioteca compartida de Portable DSP en una aplicación C anterior

Se verificó en Windows x64 un ejecutable C enlazado con las cabeceras y la biblioteca ABI 1 anteriores. No arrancó sin la DLL y superó las pruebas de procesamiento con resultados idénticos con ambas DLL. La CI de distribución incluye pruebas en Linux y macOS que sustituyen la biblioteca compartida situada junto al ejecutable. Falta ejecutarlas en Linux y macOS. Los cambios son locales.

<a id="project-syncで古い改訂の提案を拒否"></a>
## Rechazar una propuesta de una revisión anterior en Project Sync

Tras Undo en la revisión 3, un cliente con permiso de edición envió la propuesta original de la revisión 1 con un ID nuevo. El host de referencia VST3 de Windows la rechazó antes de invocar la edición. No hubo avisos, lecturas ni cambios de guardado. Se verificaron diez etapas y seis OSTFP en vivo y sin conexión, y también se volvió a verificar el informe de versión 2. Queda pendiente la prueba en un DAW independiente. Los cambios son locales.

<a id="project-syncでundoとredoの保存結果を照合"></a>
## Verificar el guardado de Undo y Redo en Project Sync

El verificador para DAW independientes ahora puede comparar los archivos OSTFP tras Undo, el rechazo de una edición sin permiso y Redo. La referencia de Windows con VST3 nativo verificó nueve etapas y cinco archivos OSTFP, también sin conexión. El archivo fue idéntico antes y después del rechazo y otro proceso abrió el guardado de Redo. Queda pendiente la prueba en un DAW independiente. Los cambios son locales.

<a id="sdk-10に向けたwindowsの互換性確認"></a>
## Comprobaciones de compatibilidad en Windows para SDK 1.0

El SDK 0.12.0 instalado leyó notas de Core y calculó la identidad de los bytes originales en Node 22.0.0 y Python 3.11.9. Procesos separados de Node 22.13.1 y Python 3.11.9 intercambiaron resultados de guardado en SQLite y comprobaron que los reintentos no avanzaban la revisión. Pasaron 84 pruebas de MusicXML, 15 de Portable DSP y una de una aplicación C independiente. Se regeneraron los enlaces al código Python de la referencia pública y se comprobaron en cuatro idiomas. Los cambios son locales.

También pasó la prueba aislada en Windows de los paquetes npm y wheel. Verificó las herramientas de línea de comandos instaladas, la generación sin conexión, OSTF Tools, los esquemas candidatos y los recorridos de ida y vuelta de Core independiente y OSTFP. Un verificador separado cotejó los hashes de los artefactos y el informe. Es un registro de referencia del árbol de trabajo local sin commit. Quedan pendientes las pruebas de distribución del candidato para SDK 1.0.
