<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-027.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-027.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-027.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-027.md)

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

[Todos los registros](PROGRESS.md) · 2601–2700

<a id="coreとtool参照をホスト内で同じ改訂として保存"></a>
## Guardar Core y su referencia en la misma revisión del host

El prototipo guarda juntos los bytes de Core y su JSON complementario en el punto de control SQLite existente. La prueba cubre guardados concurrentes, deshacer desde una revisión obsoleta, reintentar la misma solicitud y recuperar ambos archivos al volver a abrir.

<a id="coreとtool参照の保存が途中で止まった場合を検証"></a>
## Comprobar un guardado interrumpido de Core y su referencia de herramienta

Se comparan los archivos actuales con los pares anterior y previsto. Si solo cambió un archivo y el otro coincide con el par anterior, se informa del reemplazo pendiente. Si algún archivo difiere de ambas versiones, se marca un conflicto. Esta prueba clasifica los candidatos y conserva los archivos de entrada.

<a id="隣接するtool参照と単体coreの結び付けを検証"></a>
## El documento experimental registra el SHA-256 de los bytes de Core independiente. Es válido tras mover o renombrar ambos archivos. Si se sustituye el Core con el mismo nombre, se informa de la discrepancia antes de usar las referencias. El rol oficial del documento de OSTFP y el contrato de actualización al guardar siguen en discusión.

Probar el vínculo entre la referencia de herramienta adyacente y Core independiente

<a id="toolが未導入の状態で別の編集を保存"></a>
## Guardar otra edición del proyecto mientras la herramienta no está disponible

Ambos SDK editaron el título de Core independiente y OSTFP, abrieron el resultado en otro directorio y comprobaron que el JSON adjunto de prueba conservaba exactamente los bytes de la referencia y los ajustes. Cuando la referencia de prueba se incluyó dentro de un OSTFP, ambos SDK pudieron leerla, pero sus rutas de escritura existentes rechazaron el guardado y conservaron el original.

<a id="同じtoolの標準入出力を2つの参考ホストで照合"></a>
## Comparar una herramienta por entrada y salida estándar en dos hosts de referencia

Los hosts de Python y JavaScript se conectan por separado a la herramienta del mismo paquete temporal. La prueba compara en Core independiente y OSTFP la solicitud, la propuesta, la vista previa, el guardado, deshacer, el rechazo y el ID de respuesta incorrecto.

<a id="標準入出力で編集案を受け取りプレビューとundoを確認"></a>
## Recibir una propuesta por entrada y salida estándar y comprobar la vista previa y deshacer

El host recibe una propuesta de velocidad por la conexión inicializada y la aplica mediante el host de referencia existente de Editing Profile. En Core independiente y OSTFP se comprueban la cancelación de vista previa, la aplicación, la reapertura, deshacer, una propuesta declinada y un ID de respuesta incorrecto.

<a id="独立したtoolと標準入出力で初期化"></a>
## Inicializar una herramienta independiente por entrada y salida estándar

El host de referencia coteja el descriptor seleccionado con el ID, la versión, las capacidades en ejecución y los esquemas de ajustes devueltos por la herramienta. Se probaron una respuesta dividida, discrepancias, tramas no válidas y el tiempo límite.

<a id="保存済みtool参照から互換候補を選ぶ"></a>
## Seleccionar un paquete compatible desde una referencia de herramienta guardada

El prototipo filtra los candidatos por ID, versión, esquema de ajustes y operaciones de edición requeridas. Selecciona una versión del directorio de mayor prioridad con un paquete compatible e informa de un conflicto si no se ha verificado la identidad de paquetes con igual precedencia.

<a id="記述子から環境に合う起動候補を確認"></a>
## Encontrar en el descriptor la entrada para un entorno de destino

El prototipo usa el SDK existente para leer las capacidades de Editing Profile y filtra entradas por sistema operativo, CPU y transporte. Comprueba que la entrada apunte a un archivo regular dentro del paquete.

<a id="一時フォルダからostf-toolsの記述子を探索"></a>
## Detectar descriptores de OSTF Tools en directorios temporales

El ejemplo recorre las rutas indicadas en orden de prioridad y comprueba que el descriptor esté en el nivel esperado y que el ID y la versión coincidan con su ubicación. Informa de cada descriptor incorrecto y continúa con los demás candidatos. Los archivos ejecutables quedan sin abrir.

<a id="ostf-toolsの検索先案を3つのosの入力で確認"></a>
## Comprobar las rutas de búsqueda de OSTF Tools con datos de tres sistemas

El ejemplo del borrador ordena las rutas empezando por la del usuario, seguida de las rutas adicionales registradas y las del sistema. La prueba simula las carpetas conocidas de Windows, Application Support de macOS y las rutas XDG de Linux.

<a id="起動後に変わった能力で編集を要求しない場合を検証"></a>
## Comprobar cuándo un cambio de capacidades en ejecución impide solicitar una edición

Los hosts rechazan que una herramienta retire un requisito anunciado del host o añada una revisión no anunciada. Si la herramienta añade un requisito que el host no puede cumplir, se omite la edición. La prueba conserva ambas declaraciones y comprueba el proyecto y el historial de deshacer.

<a id="選択した編集に対応するtoolだけを起動"></a>
## Iniciar solo las herramientas compatibles con la edición seleccionada

Antes del arranque, los hosts de referencia comprueban la revisión compartida, la operación, el objetivo y las funciones necesarias del host. Con las mismas condiciones verifican las capacidades en ejecución antes de solicitar una edición.

<a id="不正な事前の能力宣言をtool起動前に拒否"></a>
## Rechazar declaraciones de capacidades inválidas antes de iniciar la herramienta

Ambos hosts de referencia rechazan antes del arranque las declaraciones con campos obligatorios ausentes, de más de 64 KiB o con pares de operación y objetivo duplicados. Tanto Core independiente como OSTFP conservan el proyecto y el historial de deshacer.

<a id="apiリファレンスの生成差分を一度に報告"></a>
## Mostrar juntos los cambios en la referencia de la API

Una sola comprobación muestra los archivos generados de la referencia de la API que cambiaron, faltan o quedaron obsoletos. Indica sus nombres y el comando para regenerarlos.

<a id="sdk配布検証の実例リンクとwav引数試験を修正"></a>
## Corregir los enlaces de ejemplos y la prueba de argumentos WAV de la distribución del SDK

Se regeneraron los enlaces de la referencia de la API para que las cuatro ediciones apunten a las mismas llamadas de los hosts de referencia. La prueba de escucha WAV de Portable DSP comprueba que la CLI rechaza una ventana de medición de cero muestras durante la validación de argumentos.

<a id="未宣言の実行時操作が加わった場合は提案を要求しない"></a>
## Detener la solicitud ante una operación no anunciada

Los anfitriones comparan las capacidades previas con las de ejecución. Si la herramienta añade una operación, se omite la solicitud. Un caso de control verifica que una oferta restringida permite aplicar y deshacer el cambio.

<a id="事前の能力宣言を実行時に広げていないか照合する"></a>
## Comprobar que las capacidades en ejecución respeten la oferta previa

La comprobación previa puede evaluar si la descripción en ejecución solo restringe la oferta previa e informar de revisiones añadidas, pares de operación y destino nuevos y requisitos relajados.

<a id="事前に対応していた操作を実行時に拒否するケースを検証する"></a>
## Verificar cuando una herramienta retira una capacidad al conectarse

La prueba parte de una declaración previa compatible y una herramienta en ejecución sin revisión común. Conserva ambas descripciones y comprueba que el anfitrión no envíe ninguna edición y preserve el proyecto.

<a id="toolを起動する前に既存のediting-profile能力を照合する"></a>
## Comprobar las capacidades del perfil de edición antes de iniciar la herramienta

Un ejemplo sin conexión lee el JSON de capacidades del anfitrión y la herramienta para verificar el acuerdo de la operación y el destino en la revisión 1. Una respuesta describe guardada permite comparar el resultado previo.

<a id="toolが実際に返した能力記述子を保存する"></a>
## Conservar los descriptores que devolvieron las herramientas

La verificación por entrada y salida estándar conserva los bytes recibidos por ambos anfitriones. La comprobación sin conexión vuelve a evaluar la revisión, operación, destino y funciones del anfitrión.

<a id="不正なtool記述子は編集を始める前に拒否する"></a>
## Rechazar un descriptor de herramienta no válido antes de editar

Los anfitriones JavaScript y Python verifican el rechazo de un descriptor con un campo de revisiones no válido. Devuelven un diagnóstico sin enviar una solicitud ni cambiar el almacenamiento o Deshacer.

<a id="異なるtoolの編集結果を保存済み記録で比較する"></a>
## Comparar los resultados de edición guardados de herramientas distintas

La comparación valida dos capturas de entrada y salida estándar antes de cotejar solicitudes, propuestas, vistas previas, guardado, reapertura y Deshacer.

<a id="外部toolを同じediting-profileの試験に接続する"></a>
## Conectar una herramienta externa a la misma prueba del perfil de edición

El verificador de entrada y salida estándar acepta un intérprete y un script de herramienta proporcionados por el usuario. Guarda ambos hashes y permite verificar el mismo contrato de edición sin conexión.

<a id="python製の参照toolを2つのホストで動かす"></a>
## Ejecutar la herramienta de Python con ambos anfitriones de referencia

Se añadió una herramienta de referencia en Python por entrada y salida estándar. Los anfitriones JavaScript y Python usan el mismo contrato para editar la velocidad, dividir notas y añadir escalas.

<a id="接続先の対応リビジョンや対象が合わないときに編集を止める"></a>
## Rechazar herramientas sin revisión común o con un destino distinto

La comprobación de entrada y salida estándar incluye herramientas sin revisión común o con un destino distinto. Ambos anfitriones deben conservar el proyecto y Deshacer sin enviar una solicitud de edición.

<a id="標準入出力の証跡にホストの起動スクリプトを結び付ける"></a>
## Vincular la evidencia de entrada y salida estándar al script del anfitrión

El verificador puede registrar el SHA-256 del script que se pasa al ejecutable del anfitrión. La comprobación sin conexión coteja el script proporcionado con ese registro.

<a id="windowsをediting-profileの標準入出力検証に加える"></a>
## Añadir Windows a la verificación del perfil de edición por entrada y salida estándar

Windows se suma a la vista previa, Aplicar, Deshacer y la persistencia SQLite en la distribución. La verificación puede cotejar el commit de Git y los hashes del verificador y la herramienta.

<a id="試聴wavを書き出さずにエフェクトの測定値を取得する"></a>
## Medir efectos de la audición sin guardar un WAV

El cliente ofrece un modo de solo medición. Los planes de ganancia y de paso bajo devuelven el pico y el RMS por la misma conexión MCP, con ventanas opcionales.

<a id="保存済みゲインレーンの試聴でも入力を照合する"></a>
## Verificar las entradas de la vista previa al aplicar una curva de ganancia guardada

La audición mide pico y RMS por MCP local y comprueba el mismo WAV, plan de ganancia y rango al exportar. El informe de audición incluye las medidas.

<a id="生成フレーズのローパス書き出しに測定結果を引き継ぐ"></a>
## Vincular la exportación de una frase a su vista previa de paso bajo

El cliente mide el efecto por MCP local y comprueba el WAV, el plan de corte y el rango al exportar. El informe añade el pico y el RMS antes y después del filtrado.

<a id="ローパスの測定を配布ジョブで保存再現する"></a>
## Guardar y reproducir las mediciones de paso bajo en la distribución

Los trabajos guardan el WAV de entrada, el plan de corte y el informe en tres plataformas, y los verifican con una compilación independiente de Linux. En Windows otra compilación reprodujo cuatro ventanas y ambos hashes y rechazó un RMS alterado.

<a id="ローパス区間と全体レンダーを独立して照合する"></a>
## Verificar un extracto de paso bajo con una exportación completa separada

Un ejemplo nuevo compara un extracto de paso bajo con el mismo PCM de una exportación completa separada. Recalcula el pico y el RMS a partir de las muestras WAV y devuelve las medidas y los hashes en JSON. En Windows se detectaron PCM y RMS de ventana alterados.

<a id="24ビットwavのローパス測定と書き出しを照合する"></a>
## Comparar las mediciones y exportaciones de paso bajo en WAV de 24 bits

Un mismo plan procesó PCM24 empaquetado y 24 bits válidos en un contenedor WAV de 32 bits. En Windows coincidieron el pico, el RMS y el PCM de salida, y se rechazó el relleno no válido tras el rango medido. La vista previa indica el contenedor de 32 bits.

<a id="ローパスの書き出しをプレビューの入力に結び付ける"></a>
## Vincular la exportación de paso bajo a los datos de la vista previa

La CLI y MCP pueden comprobar el WAV, el plan de corte y el rango de origen de la vista previa al exportar. En Windows las exportaciones coincidieron y no se creó ningún archivo al cambiar el plan, el rango o el WAV antes de publicar el resultado.

<a id="書き出す前にローパスのピークとrmsを測る"></a>
## Medir el pico y el RMS del filtro de paso bajo antes de exportar

La CLI y MCP ofrecen una vista previa de solo lectura del plan de corte. En Windows devolvieron los mismos resultados de pico y RMS para la entrada y la salida PCM16. Se rechazó un cambio no válido después del rango seleccionado.

<a id="カットオフ変更を保ってローパスの区間を書き出す"></a>
## Exportar un extracto de paso bajo con los cambios de corte programados

Los planes de corte del paso bajo aceptan un intervalo de fotogramas de origen. En Windows se comprobó que el extracto conservaba el audio anterior y los cambios de corte y coincidía con el PCM del renderizado completo.

<a id="保存したゲイン抜粋を配布ジョブで再現検証する"></a>
## Verificar los extractos de ganancia en la distribución

Un comando verifica los archivos, compara el PCM del extracto con el renderizado completo y recalcula el pico y RMS por ventana. En Windows pasó la repetición con una biblioteca independiente y se rechazaron un WAV y un RMS alterados con sumas actualizadas. El flujo repite las capturas de las tres plataformas con una compilación Linux independiente.

<a id="ostfpゲイン抜粋の再現用ファイルを配布試験に残す"></a>
## Conservar el extracto de ganancia como evidencia de distribución

Las pruebas de distribución guardan los WAV, el plan, la vista previa, el resultado del renderizado y las identidades verificadas del extracto por MCP externo. El archivo registra el SHA-256 de cada fichero.

<a id="確認済みのゲインプレビューから書き出す"></a>
## Renderizar desde una vista previa de ganancia comprobada

La vista previa puede devolver el SHA-256 del WAV y del plan, junto con el intervalo de fotogramas. El renderizado puede exigir las mismas entradas. En Windows se rechazaron archivos, planes e intervalos distintos y se descartó la salida temporal cuando el WAV cambió justo antes de publicarla.

<a id="保存したostfpのゲイン計画を外部ツールで区間再現する"></a>
## Reproducir un extracto de ganancia OSTFP en una herramienta externa

El plan de ganancia de un OSTFP con cambio de tempo se exportó y se envió a un adaptador MCP independiente junto con audio PCM24. En Windows, el extracto de 12 fotogramas y sus tres ventanas de medición coincidieron con el audio del renderizado completo.

<a id="選択したゲインプレビュー区間をwavに書き出す"></a>
## Guardar como WAV el intervalo seleccionado en la vista previa

La CLI y MCP pueden guardar el mismo intervalo seleccionado en la vista previa. En Windows, un extracto PCM24 iniciado dentro de una rampa coincidió con el recorte del renderizado completo. Se impidió la publicación si el intervalo estaba fuera del archivo o la entrada estaba truncada tras él.

<a id="ゲインプレビューでwavの任意区間を測る"></a>
## Medir un intervalo del WAV en la vista previa de ganancia

La vista previa permite seleccionar el fotograma de inicio y la cantidad de fotogramas a medir. Sigue la línea de tiempo original, incluidas las rampas iniciadas antes del intervalo. En Windows se comparó con el WAV renderizado una vista previa PCM24 que empezaba dentro de una rampa y se rechazó un intervalo fuera de la entrada.

<a id="linuxmacoswindowsのサイドチェイン記録を再現する"></a>
## Reproducir capturas de cadena lateral de Linux, macOS y Windows

Las pruebas de distribución de GitHub Actions que exigen sumas de curva pasaron en Linux, macOS y Windows. Una compilación independiente de Windows reprodujo los 87 renderizados de los archivos descargados. Las observaciones por plataforma y las identidades de audio coincidieron con la comparación alojada. [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

<a id="ゲインレンダーでクリッピングを拒否する"></a>
## Rechazar el recorte al renderizar un plan de ganancia

El renderizado puede detenerse antes de publicar la salida cuando una muestra debe limitarse al intervalo PCM. En Windows, las pruebas de PCM16 y PCM24 descartaron el archivo temporal tras un recorte tardío y guardaron las muestras a escala completa que estaban dentro del intervalo.

<a id="ゲインプレビューでクリップしたサンプルを数える"></a>
## Contar muestras recortadas en la vista previa de ganancia

La vista previa indica cuántas muestras PCM por canal excedieron el intervalo, tanto para el archivo entero como para cada ventana. Las pruebas de PCM16 y PCM24 en Windows devolvieron cero para las muestras dentro del intervalo y contaron las limitadas tras amplificar.

<a id="ゲインプランの測定を時間区間ごとに表示する"></a>
## Mostrar las mediciones del plan de ganancia por ventanas

La vista previa añade ventanas de fotogramas de tamaño fijo, además del pico y el RMS de todo el archivo. Las pruebas de PCM16 y PCM24 en Windows compararon también la última ventana, más corta, con mediciones independientes del WAV renderizado. Una respuesta admite hasta 256 ventanas.

<a id="ゲインプランの適用結果を保存前に測る"></a>
## Medir el resultado del plan de ganancia antes de guardar

La CLI y MCP aplican el plan de ganancia y devuelven los valores de pico y RMS por canal antes y después sin escribir un WAV. En Windows ambos coincidieron y los valores se correspondieron con las muestras PCM16 y PCM24 renderizadas, incluido el redondeo y el recorte.

<a id="mcpでゲインプランを事前検査する"></a>
## Comprobar previamente los planes de ganancia en MCP

La CLI y MCP leen el PCM de origen y comprueban el plan. Devuelven las dimensiones del archivo y el límite final del último evento. En Windows coincidieron los resúmenes y se rechazó una rampa más allá del final sin crear una salida.

<a id="フレーム単位のゲインプランをmcpからレンダーする"></a>
## Renderizar planes de ganancia por fotogramas mediante MCP

Los planes de ganancia de Portable DSP se pueden enviar por MCP. En Windows, una rampa de dos fotogramas iniciada en el fotograma 1 produjo el mismo WAV en bloques de uno mediante MCP y de tres mediante CLI. Se rechazaron sin salida una longitud distinta, una rampa fuera del archivo y una posición fraccionaria.

<a id="配布用の再現試験で曲線チェックサムを必須にする"></a>
## Exigir sumas de comprobación de las curvas en las pruebas de distribución

La comparación de cadena lateral puede exigir SHA-256 en todos los informes automatizados. El flujo lo activa en cada plataforma y en la comparación entre plataformas. La comparación predeterminada aún permite verificar las capturas anteriores.

<a id="保存した測定レポートで曲線も照合する"></a>
## Comprobar la curva en el informe de medición guardado

Los informes automatizados ahora guardan el SHA-256 de la curva. Si se modifican solo los eventos guardados, se rechaza el informe antes de repetir el renderizado. Se reprodujeron los 58 registros de Linux y Windows con informes anteriores sin esa suma.

<a id="測定レポートの入力wavをレンダーにも引き継ぐ"></a>
## Pasar al motor las identidades WAV de una medición

El cliente de medición de cadena lateral ahora pasa al motor las sumas de los WAV de programa y detección. Una prueba MCP en Windows sustituyó el detector antes de renderizar. Tanto el modo fijo como el modo con curva rechazaron el cambio sin publicar un WAV.

<a id="固定サイドチェインの入力をレンダー前に検査する"></a>
## Comprobar las entradas de cadena lateral fija antes de renderizar

La CLI y MCP ofrecen una comprobación de solo lectura para la cadena lateral fija. Comprueba el PCM y que coincidan la frecuencia de muestreo y el número de fotogramas, y devuelve las sumas de ambos WAV. En Windows los resultados coincidieron, se rechazó un detector con otra frecuencia y se aceptaron las identidades devueltas al renderizar.

<a id="固定設定のサイドチェインでも入力wavを照合する"></a>
## Comprobar los WAV de entrada en la compresión de cadena lateral fija

La compresión de cadena lateral fija admite identidades WAV comprobadas a través de CLI y MCP. En Windows coincidieron ambas salidas y se rechazó una solicitud con una identidad de detección distinta. Las repeticiones fija y automatizada conservaron la salida guardada y reprodujeron las 58 capturas de Linux y Windows.

<a id="保存済みの検出wavを再レンダー時にも照合する"></a>
## Volver a comprobar el WAV de detección guardado al repetir el renderizado

Al repetir el renderizado de una curva de cadena lateral, se pasan al motor las sumas de comprobación guardadas de los WAV de entrada. En Windows, sustituir el WAV de detección después de verificarlo impidió repetir el renderizado y conservó la salida guardada. Una biblioteca de Windows compilada por separado reprodujo las 58 salidas de las capturas de Linux y Windows.

<a id="事前検査のチェックサムをレンダー時に照合する"></a>
## Verificar las huellas de la comprobación previa al renderizar

La CLI y MCP pueden aceptar las identidades devueltas por la comprobación previa. En Windows los archivos comprobados se renderizaron correctamente, y cambiar el PCM o la curva se rechazó sin publicar una salida. Modificar el detector durante el renderizado tampoco dejó un WAV publicado.

<a id="事前検査で入力wavと曲線のsha-256を取得する"></a>
## Obtener el SHA-256 de los WAV y la curva en la comprobación previa

La CLI y MCP devuelven nombres, tamaños y SHA-256 de los WAV, más la huella de los eventos originales. En Windows los resultados coincidieron con cálculos independientes. El formato del JSON conserva la huella y los cambios en eventos o WAV modifican la huella correspondiente. Se rechaza un WAV que cambie durante la comprobación.

<a id="レンダー前に統合後のサイドチェイン曲線を取得する"></a>
## Obtener la curva de cadena lateral agrupada antes de renderizar

La comprobación de solo lectura puede devolver los cambios agrupados. Conserva los valores declarados en dB y los controles omitidos, con una entrada por trama modificada. En Windows se verificaron la CLI y MCP, y el plan devuelto por MCP generó el mismo WAV que el original.

<a id="レンダー前にwavとサイドチェイン曲線を検査する"></a>
## Comprobar WAV y curva de cadena lateral antes de renderizar

La CLI y MCP comprueban el PCM, la coincidencia de frecuencia y longitud, y los límites y conflictos de eventos sin crear un WAV. Devuelven el número de eventos de entrada y de tramas con cambios agrupados. En Windows dos eventos de la misma trama contaron como un cambio, y se rechazaron los eventos fuera de rango y las frecuencias distintas.

<a id="同じフレームの分割イベントをそのまま配布試験に残す"></a>
## Conservar los eventos de una misma trama en las pruebas de distribución

La captura conserva los cinco eventos de entrada, incluidas las entradas separadas que comparten trama, junto con el informe y el WAV. La salida coincidió con la curva combinada en Windows y otra compilación la reprodujo con bloques de una y cinco tramas. Los artefactos previos de Linux y Windows con curvas parciales también coincidieron en las 54 renderizaciones.

<a id="同じフレームの異なるサイドチェイン変更をまとめて適用する"></a>
## Aplicar juntos los cambios de cadena lateral de una misma trama

Los cambios de umbral, relación y ganancia del detector se pueden especificar como eventos separados en la misma trama si afectan controles diferentes. En Windows, los eventos de carriles separados produjeron el mismo WAV que un evento combinado. Los cambios repetidos al mismo control en una trama se rechazaron. El informe conserva el número de eventos de entrada.

<a id="省略形式と全項目を明示した曲線のwavを配布試験で照合する"></a>
## Comparar los WAV de curvas parciales y explícitas en la distribución

La captura conserva la curva parcial y su informe junto al ejemplo explícito. Los dos WAV coincidieron en Windows y una biblioteca compilada por separado reprodujo la forma parcial en bloques de una y cinco tramas. Los artefactos previos de curvas de ganancia de Linux y Windows también coincidieron en las 50 renderizaciones.

<a id="サイドチェイン自動化で変更する項目だけを指定する"></a>
## Especificar solo los controles que cambian en la automatización de cadena lateral

La automatización de cadena lateral WAV permite indicar solo el umbral, la relación o la ganancia que cambia. Los valores omitidos conservan su ajuste anterior. En Windows, un ejemplo de cinco tramas con cambios individuales coincidió con la forma explícita con bloques de una, dos y cinco tramas. La CLI, MCP y la repetición desde la medición guardada también coincidieron.

<a id="検出ゲイン曲線の5フレームを配布成果物に残す"></a>
## Conservar la curva de ganancia del detector de cinco tramas

La captura conserva el WAV de cinco tramas, la curva y el informe de los cambios de ganancia, el mantenimiento y el regreso a ganancia unitaria de un detector PCM24 estéreo empaquetado. Una biblioteca independiente de Windows reprodujo la misma salida en bloques de una, dos y cinco tramas. Los artefactos previos de ganancia fija de Linux y Windows también coincidieron en las 44 renderizaciones.

<a id="サイドチェインの検出ゲインをフレーム単位で切り替える"></a>
## Cambiar la ganancia del detector en una trama exacta

Los eventos de automatización de cadena lateral para WAV en Portable DSP pueden ajustar la ganancia del detector. El valor cambia antes de procesar la trama indicada y, si se omite, mantiene la ganancia anterior. En Windows coincidieron la atenuación, el mantenimiento, la amplificación y el retorno a ganancia unitaria con un detector PCM24 estéreo empaquetado y bloques de una, dos, tres y cinco tramas. Las salidas de CLI y MCP coincidieron.

<a id="検出ゲインの減衰と増幅を配布成果物に残す"></a>
## Conservar la atenuación y amplificación del detector en los artefactos

La prueba de distribución guarda la detección PCM16 atenuada con automatización y la detección PCM24 empaquetada amplificada con el canal derecho a escala completa. En Windows, el mismo fotograma PCM16 del programa produjo muestras izquierdas de 3444 y 5793, respectivamente. Una biblioteca compilada por separado reprodujo ambos WAV con bloques de una y tres tramas.

<a id="wavを保ったままサイドチェイン検出ゲインを指定する"></a>
## Ajustar la ganancia del detector de cadena lateral y conservar los WAV

La CLI y MCP independientes de Portable DSP permiten ajustar la ganancia del detector externo. Reducir la amplitud a la mitad en Windows cambió la muestra de salida de 8192 a 11585 con ajustes fijos y coincidieron los WAV de CLI y MCP. La amplificación del detector PCM24 empaquetado no recortó la señal y la repetición también coincidió en una medición con automatización de umbral y relación. Los dos WAV de entrada se conservaron.

<a id="保存済みサイドチェイン試験を全種類再レンダーする"></a>
## Volver a renderizar todos los casos guardados de cadena lateral

Una biblioteca de Portable DSP compilada por separado vuelve a renderizar el cambio de detector, PCM16 fijo y automatizado, y PCM24 de 8.201 tramas. Las 36 renderizaciones coincidieron con los WAV de Linux y Windows guardados en GitHub. Otras seis coincidieron con una captura anterior de Linux. Cambiar solo la ganancia de compensación del informe se detectó tanto en PCM16 como en PCM24.

<a id="githubのlinuxとwindowsの成果物を別ライブラリで再レンダーする"></a>
## Volver a renderizar los artefactos de GitHub de Linux y Windows con otra biblioteca

Se descargaron los artefactos de Linux y Windows de la ejecución 48052845790 de GitHub Actions y se verificaron el SHA-256 de los ZIP y el commit de origen. Se comprobaron cuatro salidas y cinco registros de repetición guardados por sistema. Una compilación independiente para Windows volvió a renderizar 24 casos y coincidió con los bytes de los WAV guardados en bloques de una, dos y tres tramas. Siguen pendientes macOS y la comparación de las tres plataformas en CI.

<a id="別にビルドしたライブラリで検出チャンネル切り替えを再レンダーする"></a>
## Volver a renderizar el cambio de detector con una compilación independiente

Los cuatro casos guardados se pueden volver a renderizar con una biblioteca de Portable DSP distinta de la que los generó. Una compilación independiente de Windows coincidió en las 12 comparaciones con los WAV guardados, con bloques de una, dos y tres tramas. La repetición rechazó un umbral alterado en el informe aunque el WAV no había cambiado. Queda pendiente la verificación en GitHub de los artefactos de las tres plataformas.

<a id="検出チャンネル切り替えのwavを成果物から照合する"></a>
## Verificar los WAV de cambio de detector en los artefactos de distribución

Las pruebas de distribución conservan los WAV de los detectores estéreo y mono, las salidas y mediciones con ajustes fijos y automatizados, y los registros de reproducción de la biblioteca. En Windows se verificaron cuatro salidas guardadas y cinco registros, y se detectó un cambio en el WAV de salida del detector mono. La prueba de cambio existente también pasó en la CI de Linux. Quedan pendientes la comparación de los nuevos artefactos en tres plataformas y la publicación formal.

<a id="検出チャンネルの切り替えと同じフレームで設定を変える"></a>
## Cambiar los ajustes en la trama en que cambia el canal del detector

Se añadió una prueba WAV que cambia el umbral y la relación en la trama en que el pico del detector pasa de derecha a izquierda. En Windows, los detectores estéreo y mono equivalentes dieron la misma salida. El pico izquierdo bajó de 0,25 a 0,0625 en el evento. Coincidieron los bloques de una, dos y tres tramas. La publicación formal sigue en pausa.

<a id="linuxとwindowsの再レンダー記録6件を照合する"></a>
## Verificar seis registros de repetición de Linux y Windows

Se descargaron de GitHub Actions los artefactos de Linux y Windows y se comprobaron los tres registros de cada uno con los archivos guardados. Ambos usaron el mismo commit y cada biblioteca coincidió con su identidad. Los WAV PCM16 fijos, PCM16 automatizados y PCM24 automatizados fueron idénticos byte por byte. Queda por comprobar macOS. La publicación formal sigue en pausa.

<a id="ステレオ検出信号の左右を切り替えて同じゲインを確認する"></a>
## Verificar el detector estéreo enlazado al cambiar los pulsos de canal

Se añadió una prueba de distribución que mueve un pulso a escala completa del canal derecho al izquierdo de un detector estéreo PCM24 empaquetado. En Windows el WAV completo coincidió con el de un detector mono con los mismos picos y se reprodujo con distintos tamaños de bloque. La publicación formal sigue en pausa.

<a id="ライブラリ照合を含む再レンダー結果をci成果物に残す"></a>
## Conservar resultados de repetición con la biblioteca comprobada

Los artefactos de cadena lateral de CI conservan tres resultados de repetición para comprobar después la biblioteca, los bloques y el WAV de salida. Se verificaron tres resultados reales de Windows y se rechazaron registros alterados o ausentes. La publicación formal sigue en pausa.

<a id="再レンダーに使うライブラリを測定時の記録と照合する"></a>
## Cotejar la biblioteca de repetición con su huella registrada

Se añadió una opción para verificar el tamaño y SHA-256 de la biblioteca antes de volver a renderizar un informe guardado. La misma DLL con otro nombre reprodujo tres mediciones en Windows. Se rechazó antes de cargar una DLL del mismo tamaño con un byte modificado. La publicación formal sigue en pausa.

<a id="サイドチェイン検証に使用したコミットとバイナリを記録する"></a>
## Registrar el commit y los binarios usados en la verificación de cadena lateral

Los artefactos de cadena lateral de CI registran el commit de Git, la plataforma, la arquitectura y el SHA-256 de los dos binarios nativos. Los hashes coincidieron con los archivos de Windows y la comparación rechazó otro commit, una plataforma duplicada y una identidad inválida. La publicación formal sigue en pausa.

<a id="長いpcm24サイドチェイン測定も環境間で照合する"></a>
## Comparar mediciones largas de cadena lateral PCM24 entre plataformas

CI conserva los WAV de entrada, detección y salida de la medición PCM24 de 8.201 tramas, la curva de seis eventos y las repeticiones con bloques de 257 y 4.096 tramas para la comparación. Coincidieron dos ejecuciones independientes en Windows. La verificación rechazó un resumen de repetición modificado y una captura ausente. La publicación formal sigue en pausa.

<a id="ブロック長を変えてサイドチェインの再レンダーを照合する"></a>
## Comparar la reproducción de cadena lateral con distintas longitudes de bloque

Se añadió una opción para repetir una medición guardada con distintos tamaños de bloque. En Windows, la salida PCM24 de 8.201 tramas coincidió exactamente con bloques de 257 y 4.096 tramas y cambios en ambos límites y en la última trama. La publicación formal sigue en pausa.

<a id="保存した設定からサイドチェインwavを再生成して照合する"></a>
## Recrear y verificar WAV de cadena lateral con los ajustes guardados

Se añadió una opción para repetir los ajustes y la curva guardados en un directorio temporal y comparar cada byte con la salida guardada. Una ejecución en Windows reconstruyó exactamente cuatro salidas de informes CI de Linux y Windows y rechazó un informe que desplazaba un evento de automatización una trama. La publicación formal sigue en pausa.

<a id="検出用wavと書き出し情報もオフラインで照合する"></a>
## Verificar sin conexión el WAV detector y los metadatos de salida

La comparación de cadena lateral sin conexión verifica la frecuencia de muestreo, el número de tramas y el formato PCM del WAV detector y comprueba los metadatos de salida. Una ejecución en Windows verificó un detector PCM de 24 bits en 32 y rechazó una frecuencia, longitud o relleno incorrectos aun cuando el hash coincidía con el informe. La publicación formal sigue en pausa.

<a id="2種類のpcm24で複数区間の測定を配布試験に加える"></a>
## Probar varias ventanas de medición en los dos formatos PCM24

Se añadió una prueba de distribución que procesa las mismas 8.201 tramas de PCM24 empaquetado y PCM de 24 bits en 32, y verifica sin conexión dos ventanas de 4.100 tramas y la trama final. En Windows coincidieron todos los bytes de los WAV de salida. Se rechazaron el RMS modificado y la ausencia de la última trama. La publicación formal sigue en pausa.

<a id="保存済みレポートのピークとrmsをオフラインで照合する"></a>
## Verificar sin conexión el pico y RMS de un informe guardado

El ejemplo de verificación de cadena lateral ahora recalcula el pico, RMS y diferencias antes y después de cada ventana WAV. Una ejecución nativa en Windows verificó PCM16, PCM24 empaquetado y PCM de 24 bits en 32, y rechazó una diferencia RMS modificada. La publicación formal sigue en pausa.

<a id="linuxとwindowsのサイドチェイン測定結果を照合する"></a>
## Comparar las mediciones de cadena lateral de Linux y Windows

Se descargaron de GitHub Actions los archivos de medición de Linux y Windows y se recalcularon los picos y RMS guardados desde PCM16. Coincidieron todas las muestras y los bytes completos de los WAV de salida del procesamiento fijo y automatizado. Quedan por comprobar los resultados de macOS. La publicación formal sigue en pausa.

<a id="環境別のサイドチェイン測定をpcmから再計算する"></a>
## Recalcular desde PCM las mediciones de cadena lateral de cada plataforma

Se añadió un trabajo de CI que reúne los informes y WAV de Linux, Windows y macOS y recalcula el pico y RMS de cada trama desde PCM16. Dos capturas independientes en Windows coincidieron en cada muestra. La comprobación detectó un RMS modificado y una diferencia de una muestra en la salida. Queda comprobar el resultado en las tres plataformas. La publicación formal sigue en pausa.

<a id="サイドチェイン測定のレポートとwavをciに保存する"></a>
## Guardar en CI los informes de medición y los WAV de cadena lateral

El CI de distribución del SDK guarda los informes de medición fija y automatizada, dos WAV de entrada, dos de salida y el plan de cambios. Una ejecución real en Windows produjo los siete archivos y volvió a verificar ambos informes en su destino. Quedan por comprobar los artefactos de GitHub Actions de este cambio. La publicación formal sigue en pausa.

<a id="同じ3フレームでサイドチェイン測定を再現する"></a>
## Reproducir una medición de cadena lateral con las mismas tres tramas

Se añadió un ejemplo que crea un WAV estéreo de tres tramas, un WAV detector mono y un plan JSON que cambia los ajustes en la trama 1. En Windows, conexiones MCP separadas midieron el procesamiento fijo y automatizado. La comprobación sin conexión verificó los tres WAV guardados. Las entradas y el plan regenerados coincidieron byte por byte. La publicación formal sigue en pausa.

<a id="windowsのファイル変更試験を再現可能にする"></a>
## Hacer reproducible la prueba de cambios de WAV en Windows

En el entorno Windows de GitHub Actions, una sobrescritura rápida del mismo tamaño conservó las marcas de tiempo y falló la prueba de detección inmediata. El caso de procesamiento ahora cambia el tamaño. Los casos de medición siguen verificando los cambios del mismo tamaño mediante hash. Los tres casos pasaron diez repeticiones en Windows. [CI en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48035589095/job/147371405548)

<a id="サイドチェイン測定のwavを保存後に照合する"></a>
## Verificar los WAV de una medición de cadena lateral guardada

Se añadió un ejemplo con la biblioteca estándar de Python para verificar tres WAV contra el JSON de una medición guardada. En Windows aceptó las copias en otro directorio y rechazó una modificación del detector sin cambio de tamaño, una ruta inválida, un nombre de salida distinto y una clave JSON duplicada. Queda comprobar la verificación en el CI de distribución del SDK. La publicación formal sigue en pausa.

<a id="サイドチェイン測定で使ったwavを後から確認する"></a>
## Identificar los WAV de una medición de cadena lateral

El informe registra el SHA-256 y el tamaño en bytes de los WAV de entrada, detección y salida. Una comprobación independiente en Windows confirmó los tres archivos y tres pruebas retuvieron el informe cuando cambió un archivo durante la medición. La prueba local más amplia agotó el tiempo de espera. Queda revisar CI y añadir un ejemplo de verificación sin conexión de un informe guardado. La publicación formal sigue en pausa.

<a id="サイドチェイン処理の前後を別のmcp接続で測る"></a>
## Medir el procesamiento de cadena lateral en una segunda conexión MCP

Procesar con un WAV detector y un plan de curva, y comparar los picos y el RMS en intervalos de fotogramas alineados.

<a id="ローカルmcpでwavのサイドチェインを使う"></a>
## Usar compresión WAV de cadena lateral mediante MCP local

Publicar los ajustes fijos y la automatización con bibliotecas compatibles. Validar los nombres de los WAV de entrada y detección y producir el mismo audio que la CLI.

<a id="サイドチェインの設定変更をwavに適用する"></a>
## Aplicar una curva de cadena lateral a un archivo WAV

El procesamiento aplica cambios en los fotogramas indicados del WAV de entrada y produce el mismo audio con distintos tamaños de bloque. Si un evento queda fuera de la entrada, no publica el destino.

<a id="pythonでサイドチェインの設定を変更する"></a>
## Cambiar la curva de cadena lateral desde Python

Cambiar el umbral y la relación mediante eventos con posición de muestreo. El ejemplo también incluye el procesamiento sin eventos con una DLL anterior.

<a id="c-apiからサイドチェインの設定を変更する"></a>
## Cambiar la curva de cadena lateral desde la API de C

Reservar la memoria de eventos al crear el procesador y cambiar el umbral y la relación en una muestra concreta. Si el procesamiento falla, se conservan los ajustes y la salida anteriores.

<a id="単体cでサイドチェインの設定を変更する"></a>
## Cambiar la curva de cadena lateral en C++ independiente

El nuevo ejemplo cambia el umbral y la relación en la segunda muestra del primer bloque y muestra que el siguiente conserva esos valores.

<a id="macosで他のosのサイドチェインを再生する"></a>
## Reproducir en macOS proyectos de cadena lateral de otros sistemas

Volver a abrir en el anfitrión CLAP de macOS los OSTFP guardados en Linux y Windows. Verificar ambas frecuencias con cada uno de los tres sistemas como destino de reproducción.

Una sola ejecución de GitHub Actions verificó las seis direcciones entre los tres sistemas a 44,1 y 48 kHz. Las 12 reproducciones coincidieron en los ocho cambios guardados y el PCM estéreo. [Resultados de reproducción en los tres sistemas](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48022516862)

<a id="windowsで他のosのサイドチェインを再生する"></a>
## Reproducir en Windows proyectos de cadena lateral de otros sistemas

Volver a abrir en el anfitrión CLAP de Windows los OSTFP guardados en Linux y macOS. Guardar el registro de verificación de ambas frecuencias.

<a id="サイドチェインの再生証跡で変更位置を厳密に確認する"></a>
## Validar las posiciones en la evidencia de cadena lateral

Verificar el tipo, el orden y el rango de los fotogramas y rechazar valores booleanos en campos numéricos.
