<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-002.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-002.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-002.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-002.md)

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

[Todos los registros](PROGRESS.md) · 101–200

<a id="2026-11-27--m5のdistributed-session開始停止検証"></a>
## 2026-11-27 — M5 Divulgado Sesión Comienza y detiene

- Ver la ubicación de inicio, parada inmediata y modificación del estado en la Sesión Distribuida 0.7 para comprobar el alcance de fuentes de todos los Visit dentro del plan limitado y el Tick acumulado en ambos SDKs. El comienzo y la interrupción de los snapshot preparados coinciden con el autorizado certificado por parte del anfitrión, el identificador de trabajo completo del documento original, la modificación gradual, el reloj y la ubicación en el momento del comienzo.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. Se confirmó la posición de inicio del segundo Visit, la irregularidad de Visit fuera de la selección, el orden de inicio y parada, y las inconsistencias de autorizaciones. No se realizaron pruebas de Python, testes formales de TypeScript, sincronización del reloj o reproducción.
- A continuación, se procederá a la verificación de la continuidad del reloj y la transición de visado.

<a id="2026-11-27--m5のdistributed-session試作スナップショット"></a>
## 2026-11-27 — M5 Distributed Session de la prueba

- Se ha visto el original Session Distributed 0.7 con el pin de puntuación y el estado inicial, y se ha añadido a ambos SDK la creación y verificación de snapshots externos. Verificar el identificador de puntuación exacto, los documentos de puntuación y la identificación modificada, el plan limitado especificado Visit y el rango de fuentes. No se iniciará la reconstrucción ni la renovación de los eventos antiguos.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. En el caso de los ejemplos se confirmó el rechazo de la retención de bajas externos de JSON, la coherencia de los identificadores de puntuación, la no existencia de Visit y el cambio de valor modificado. Python es un sistema de verificación y no se ha realizado ningún tipo de verificación oficial de TypeScript.
- A continuación, se procederá a la inspección de todo el plan limitado y el contrato de prueba de la transferencia de estado que requiere autoridad.

<a id="2026-11-27--m5の採用サンプルとdistributed検討"></a>
## 2026-11-27 — Ejemplos de empleo de M5 y distribuidos en consideración

- `examples/sdk/draft-adoption.mjs` y `draft_adoption_replay.py`Se añade el procedimiento de ejecución. Reutilizar la entrada del mismo SQLite y el bit completo creado con TypeScript desde Python.
- En la ejecución de la fuente de Node 24.19.0, la generación del paquete de ejemplo, la contratación de candidatos, la reinserción por el mismo ID, y la actual ZIP y el candidato ZIP se han confirmado. No se puede verificar el tiempo de lanzamiento de Python en local y no se puede realizar la verificación entre los idiomas de Python y SQLite. Tampoco se ha realizado el examen oficial de TypeScript.
- En la Sesión Distribuida 0.7 se analizó el identificador de puntuación y la modificación del estado de Snapshot Event. El historial de los eventos anteriores y la creación clara de las nuevas sesiones se han registrado en el proyecto de estándares de prueba. A continuación, se implementará el nuevo contrato de verificación de Snapshot.

<a id="2026-11-27--m5の試作候補採用"></a>
## 2026-11-27 — M5 para la selección de candidatos.

- Se añadió un API que acepta claramente a los candidatos verificados en ambos SDK. Almacenar el ZIP completo y el registro de contratación simultáneamente en la tienda de puntos de verificación condicional existente. El identificador de ZIP original y la modificación de la tienda se combinan, y la reenviada de la misma identificación de empleo se combinan con el identificador de los resultados y candidatos.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. En SQLite se confirmó la respuesta después de la pérdida de la lectura, el reenvio después de la conexión, el rechazo de los resultados diferentes del antiguo ZIP y el mismo ID, y se confirmó el bit completo del candidato ZIP. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se establece una comprobación de la compatibilidad de los muestras de flujo de trabajo de empleo y puntos de verificación, y se dirige hacia el resto de la transferencia de perfiles nativos.

<a id="2026-11-27--m5の生成候補パッケージ差分検証"></a>
## 2026-11-27 — M5 para la verificación de las diferencias en el paquete de producción candidato

- A ambos SDK se añadió un API para comprobar la diferencia de notas, los cambios de admisión de Manifest, el pin de puntuación/producción de los compañeros y otros bytes, activos y historias. En el momento de la adopción, se describió en las especificaciones de ensayo las condiciones de identificación del ZIP y de cambio atómico.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. Se han verificado los cambios de notas y la actualización de pin de producción, los cambios no relacionados en el título de Manifest y los cambios en el texto de producción. Python y la prueba oficial de TypeScript no se han realizado. Las operaciones de contratación no se realizan.
- A continuación, se implementan los contratos de tienda permanente y el comportamiento de la reenviada que comparan los antiguos identificadores ZIP para convertirse en candidato.

<a id="2026-11-27--m5の生成候補note差分検証"></a>
## 2026-11-27 — Candidato de producción M5 Notas de diferencia de prueba

- Consulte la estructura de notas de Core 5.4.0 para comprobar las diferencias de notas en los resultados de prueba vinculados con Tipescrito y Python. Combina la estructura del seguimiento y el clip de adelante y examina el cambio de nota sencillo de adelante en el rango de solicitud y el rango de clips. Reutilizar el ZIP antes abierto después de la verificación.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. Cambios en la misma nota. `[0,480)` Se rechaza y el final coincide. `[0,560)` Se ha confirmado que se detecta como una actualización. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, examinar las diferencias de paquete y los documentos de dependencia que no son el Score, y definir las condiciones previas para la contratación.

<a id="2026-11-27--m5の試作生成結果束縛"></a>
## 2026-11-27 — El resultado de la prueba de M5 está vinculado.

- 5.4 Generative Music 1.1.0 se ha añadido un documento y un esquema de resultados de prueba, basado en el contexto original y de salida de los candidatos. En ambos SDK, los requerimientos, el contexto de la fuente y la salida, el ZIP objeto se ajustan y los documentos de resultado se crean y se verifican. Para la prueba de diferencias de notas antes de la adopción, se estableció el rango entre las zonas de Tick de puntuación y después de la modificación.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. El resultado confirmó el recorrido de los documentos y la serie de solicitud, la confusión de fuentes originales y de salida, el rechazo del mismo ZIP. Python y la prueba oficial de TypeScript no se han realizado. Los resultados de la evaluación y el análisis de las diferencias no se realizan.
- A continuación, se añade una verificación de intervalos de notas a ambos SDK.

<a id="2026-11-27--m5の試作生成要求と書き込み範囲"></a>
## 2026-11-27 — Exigencias de producción de ensayo M5 y el alcance de escritura.

- 5.4 Requisitos de Generative Music 1.1.0 `baseContextId` Y se ha referido a la gama de Tick semicondutora y se ha añadido un esquema de los requisitos de generación de pruebas locales. En ambos SDK, el bits completo del contexto, el PPQ de los resultados reales, un rastro existente y el rango de Tick especificado se vinculan para crear y verificar la demanda.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. Se confirmó el regreso de la solicitud, la re-serialización de JSON en el contexto, el intercambio de PPQ, el seguimiento no existente, el rechazo a la superación de los límites de Tick. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se implementará el documento de resultado que vincula el trabajo completo de las demandas verificadas con otro contexto de salida y se establece un contrato para verificar la diferencia de puntuación antes de la contratación.

<a id="2026-11-27--m5の外部証拠束縛検証"></a>
## 2026-11-27 — M5 Certificación externa de las pruebas.

- En TypeScript y Python, se recibió un documento de prueba externo con límite superior y se añadió una API que recuenta y combina el ZIP, el Score y cualquier identificador de historia. Mantener el trabajo JSON en la recepción. 5.4 Generación de música 1.1.0 `baseContextId`Se añadió, en base al alcance de la inscripción, el contexto de la salida del candidato, los requisitos y los resultados de la propuesta de estándares de prueba.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. Se utilizó un ZIP de prueba que tiene 10 casos fiables en el historial para mantener los bajos de recepción normales, identificadores errados de ZIP, puntuación y historial, valores de reclamación no autorizados y la negativa a superar el límite superior del documento. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se crean y se verifican los requisitos de producción de prueba que utilizan el contexto verificado en ambos SDK, y se especifican los contratos de alcance de entrada y identificación de resultados.

<a id="2026-11-27--m5の新状態に対する生成再現性束縛"></a>
## 2026-11-27 — M5 con la nueva condición de producción y reproducción.

- Documentos de prueba externos. `OSTF-Draft-Evidence` `0.1.0-draft.1` Se añadió el contrato parcial y el esquema JSON. Calcular el identificador de bit completo del paquete y el puntual en ambos SDK, y crear un contexto de producción o una reivindicación de reproductividad. Las referencias de cualquier historia se mantienen en un identificador independiente y el valor inicial de la reproductividad `unknown` Y lo hará.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. Se ha confirmado el rechazo de los identificadores actuales y de la historia, los identificadores de puntuación, los valores iniciales de las reivindicaciones y los identificadores de la historia no existentes en el ZIP de prueba que incluye el caso fijo 10. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se implementará en ambos SDK los certificadores que coinciden con el trabajo real de la vinculación recibida desde el exterior y se concretará el contrato de solicitud activa y resultado.

<a id="2026-11-27--m5の生成再現性の履歴証拠"></a>
## 2026-11-27 — Proyectos de generación y reproductividad de M5.

- 5.4.0 de Generative Music 1.1.0, Reproducibility 1.0.0 y los ejemplos fiables 09/10/12 se han verificado. Se mantiene en la historia el antiguo contexto y las reivindicaciones originales, y se establece que las demandas y pruebas sobre la nueva situación deben ser reeditadas. A ambos SDK se añadió una API de lectura explícita de los proyectos de diagnóstico de obstáculos y histórico dedicados.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. Se abrió el ejemplo fijo 10 de la historia y se unió el pin del anterior Score y el identificador de archivo. Se ha confirmado el rechazo de un límite ZIP independiente y la identificación de historias inexistente, el diagnóstico de reedición de los casos fijos 09/10/12. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se establece la estructura y el contrato de entrada de los perfiles de prueba que crean el contexto y las reivindicaciones para el nuevo estado.

<a id="2026-11-27--m5のexpression作例レポート移行"></a>
## 2026-11-27 — M5 Expresiones de los informes.

- Expresión 1.0.0 `Report` y el esquema. `docs/MUSICAL_EXPRESSION.md` Se ha referido al apartado 9 y se han establecido las condiciones de transición para los informes de caso que no se refieren a los activos de prueba. Con ambos SDKs se verifica la respuesta de Interpretation, Mapping y Lane para mantener los datos musicales de Report byte y Score. Los informes de expansión, implementación y los informes con la evidencia de los activos se responden por separado.
- En el Node 24.19.0 se han realizado 27 pruebas de fuente. El caso fijo 03 se unió con el informe de la situación y el resultado antes de la transición y confirmó el diagnóstico de obstrucción del caso que se refiere a Maping no existente. Se ha añadido un ejemplo de respuesta de Python, pero no se ha implementado. No se realizó el examen oficial de TypeScript y la ejecución de Expression.
- A continuación, se examinan los ejemplos fijos de Reproducibility y Generative Music, y se establecen las condiciones de transición para la vinculación a la nueva condición y el mantenimiento de pruebas de la antigua.

<a id="2026-11-27--m5のdsp固定例と保存済み音声"></a>
## 2026-11-27 — M5 DSP fijo y sonido almacenado

- Portable DSP 1.0.0 `RenderAlternative` Y se ha referido a los ejemplos fiables 04.05, y se ha añadido una ruta para mantener el trabajo completo de cualquier documento en ambos SDK. En el caso de la transferencia de prueba de DSP, se ha comprobado la vinculación y el ID relacionado. `unassessed`／`authored-fixture` Mantener la conexión sonora.
- En el Node 24.19.0 se han realizado 26 pruebas de fuente. Convertido en el caso fijo 04.05 para re-codificar y conectado con documentos adicionales, ZIP antiguo, selecciones almacenadas y bits de voz vinculados. Python es una prueba oficial de tipografía y no se ha realizado ninguna evaluación sonora.
- A continuación, se define las condiciones de transición para el informe de la expresión y la extensión en el caso fijo 03 y se amplía el alcance del objeto.

<a id="2026-11-27--m5のexpressionとportable-dsp移行"></a>
## 2026-11-27 — M5 Expressión y transferencia por DSP

- Expresión y portátil DSP 1.0.0 `score` y `productionSha256` Heredó y implementó la lectura y la conversión de la prueba 1.1.0-draft.1 en ambos SDK. En el Manifiesto, los documentos de dependencia se ajustan primero, y luego los documentos de dependencia se reescriben antes de determinar el trabajo real de Production.
- En el Node 24.19.0 se han realizado 25 pruebas de fuente. En el caso de los dos compañeros, se combinó el puntezo de la producción y el puntezo de la producción. El ejemplo de estándar 03 encontró que los elementos de confirmación de la expresión, los documentos adicionales 04 y los elementos de confirmación de la DSP 05 y los documentos adicionales bloqueaban la transición. Python, la verificación oficial de TypeScript y la comparación del sonido real no se realizaron.
- A continuación, se determinan las condiciones de transición de los documentos adicionales reconocidos y los renderes almacenados y se eliminan los factores de bloqueo de los casos fiables.

<a id="2026-11-27--m5のproduction移行"></a>
## 2026-11-27 — M5 de la producción.

- Ver el esquema original de Production 0.7.0 y la versión de prueba `0.8.0-draft.1` Definición de los. En ambos SDK, la versión de Score y SHA-256 y la versión de Production, Manifest Production Descriptions se actualizan y la salida se revisan. Producción con audioModel, extensiones de alojamiento y DSP portátiles se mantendrán fuera del objeto de transición.
- En el Node 24.19.0 se han realizado 25 pruebas de fuente. Production solo en los ejemplos de la nueva pin de puntuación, los dijetos de Manifest y el ZIP antiguo se unieron para confirmar el diagnóstico de obstrucción de la extensión de host. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, implementar las versiones y referencias a Production de Express y Portable DSP y verificarlas en el caso fijo.

<a id="2026-11-27--m5の単体core移行とコンパニオン設計"></a>
## 2026-11-27 — M5 Transmisión de un solo core y diseño de compañeros

- A ambos SDK se añadió la lectura y la conversión de la primera versión del ensayo Core. Se puede resolver la referencia de la canción en Core 5.4.0 y actualizar el token de versión si no hay declaración de activo. También se mantiene la línea de trabajo original.
- de 5.4.0 `schema/ostf-production-session-0.7.schema.json`、`schema/ostf-musical-expression-1.0.schema.json`、`schema/ostf-portable-dsp-1.0.schema.json` Confirmar el pin y especificar el rendimiento de las actualizaciones de Score, Production, Dependent Companions y Manifest en el proyecto de contrato de transición.
- Node 24.19.0 en la parte inferior. `--experimental-transform-types` Y en la solución de fuente, se han pasado 25 archivos de prueba de ambos TypeScript. Se ha confirmado el mantenimiento de los bites completos de un solo puntual, la recarga después de la conversión, el rechazo de las versiones antiguas y los activos no resueltos. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se define el perfil de prueba de Production y se implementa la transición de Score pin en ambos SDK basado en el caso fijo.

<a id="2026-11-27--m5の試作ostfp移行書き出し"></a>
## 2026-11-27 — M5 de la prueba OSTFP de la transferencia.

- Añadió API para convertir Core/Manifest 1.4.0 de 5.4.0 en el paquete nativo de la primera versión de prueba a los módulos de conversión de ambos SDK. Si no hay un compañero, verifique las referencias de los puntuaciones y actualizar la versión y los vínculos necesarios. Salve el ZIP original en un historial de trabajo completo y vuelve después de revisar el ZIP escrito.
- Node 24.19.0 en la parte inferior. `--experimental-transform-types` Y en la solución de fuente, se han pasado 25 archivos de prueba de ambos TypeScript. Se ha confirmado la conformidad de los bits de puntuación, los ZIP antiguos, los identificadores de salida y el rechazo de la falta de activos obligatorios que exceden el límite superior de salida. Se añade un ejemplo de Python. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, agregar la descarga y la transición de un solo core a ambos SDK y avanzar hacia las reglas de transición de la versión de compañeros activos y pin.

<a id="2026-11-27--m5のネイティブ試作ostfp読み込み"></a>
## 2026-11-27 — M5 Proyecto Nativo de OSTFP

- Manifest `2.0.0-draft.1` y core `6.0.0-draft.1` Sobre la combinación de los dos SDK se conectó a las API de descarga especial, heredado por ZIP límite de prueba, vinculación de puntuación y activo, prueba de historial y mantenimiento de bit completo. Las API de descarga existentes para 5.4.0 requieren una versión tradicional. La primera versión de la Draft. `documents` Limitarlos a las líneas aéreas.
- Node 24.19.0 en la parte inferior. `--experimental-transform-types` Y en la solución de fuente, se han pasado 25 archivos de prueba de ambos TypeScript. Se abrió el ZIP de prueba, que incluía el caso fijo 10, y se confirmó que el ZIP externo, el puntuación, el historial coincidían con el trabajo anterior y se rechazó cuando el historial no fue declarado. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, solo cambiar los puntos necesarios de la puntuación y implementar en ambos SDK los anteprocesados escritos que almacenan el ZIP original como historia. La entrega oficial no está completa.

<a id="2026-11-27--m5の履歴manifest検証"></a>
## 2026-11-27 — M5 Historia de la prueba Manifest

- 5.4.0 Manifest 1.4 y las reglas de pasaporte ZIP existentes basadas en la prueba 6.0 verificación del historial de la versión 1 `sdk/typescript/src/native-history.ts` y `sdk/python/src/ostf_sdk/_native_history.py` Añadió a ella. ID de historia, nombre de reserva y conflicto de pasaportes activos, longitud de dijeto,`migration.sourceHistoryId` Examinar las especies que se indican. El examen previo de ZIP y los miembros activos fue responsabilidad del llamador.
- Node 24.19.0 en la parte inferior. `--experimental-transform-types` Y en el huevo de solución de fuente, los dos archivos de prueba de TypeScript fueron ejecutados y 25 pasaron. Se utilizó el ZIP original de 10 casos fiables para confirmar la historia correcta, los conflictos de pasaporte, el ID de repetición, la falta de referencia y la diferencia de género, la falta de miembros y la desacuerda de SHA-256 . Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, conectar la verificación de la historia a la descarga del paquete de prueba nativo en ambos SDK, y reunir el examen de los miembros activos y la conservación completa de los bites. La entrega oficial no está completa.

<a id="2026-11-27--m5の試作移行判定と履歴バイト照合"></a>
## 2026-11-27 — El M5 es el resultado de la prueba y el resultado de la prueba.

- `spec/6.0/NATIVE_MIGRATION_DRAFT.md` La primera versión de la versión, según el TypeScript. `sdk/typescript/src/conversion.ts`En Python. `sdk/python/src/ostf_sdk/_conversion.py` Se añadió a Manifest 1.4.0/Core 5.4.0 la prueba de transición y el SHA-256 de longitud de los miembros de un solo historial. Si la prueba de la versión anterior, el paquete anterior no está completado, se informará de la dependencia no resolta, todas las declaraciones de documentos adicionales como un factor de bloqueo.
- Node 24.19.0 en la parte inferior. `--experimental-transform-types` y la solución de la fuente. `sdk/typescript/tests/bytes.test.mjs` Se realizaron y se pasaron 16 acciones. El número de datos y los datos de la empresa se han identificado en el número 10. Python y la prueba oficial de TypeScript no se han realizado.
- El siguiente es la identidad de historias, el conflicto de pasos entre los miembros activos y los historias,`migration.sourceHistoryId` Se evalúa la referencia y el tipo en ambos SDK. La presentación y la entrega oficial no están completadas.

<a id="2026-11-27--m5のネイティブ移行契約案"></a>
## 2026-11-27 — Proyecto de contrato de transferencia nativa de M5.

- La versión de los resultados de prueba y Manifest, la estructura de las áreas de historial, los caminos activos de los perfiles, la actualización de los pin y las reglas de mantenimiento del antiguo bit. Añadió un esquema parcial para la lista de versiones de lectura mecánica y los campos de historias.
- Se utilizó el identificador ZIP completo de la muestra fija 10. No se realizaron los esquemas nativos oficiales, los convertidores, la verificación del historial de ambos SDK, la ejecución de Python y la verificación formal de TypeScript.
- A continuación, se implementará la evaluación de la transición de prueba y la verificación de los miembros del historial en ambos SDK. La entrega oficial no está completa.

<a id="2026-11-27--m5の単体core移行前検査"></a>
## 2026-11-27 — Exámenes de M5 para la transición core única

- En ambos SDK se obtienen los antiguos JSON, SHA-256 y la declaración de activos de OSTF. 5.4.0 reutiliza los test de metadatos existentes y los test de referencia Song. En la versión antigua se mantiene una declaración y revela la falta de verificación del activo y el fracaso de referencia.
- Se han realizado 24 exámenes de fuente en Node 24.19.0. En el caso de regreso, se confirmó la falta de antiguos trabajos de la versión core-OSTFP, la referencia de la canción no existente y los activos exteriores obligatorios. Se ha añadido un ejemplo de Python, pero no se ha realizado. No se realizó el test oficial de TypeScript.
- A continuación, se elaboran los contratos de transición para la versión nativa de Core y OSTFP y la vinculación de historias y perfiles. La entrega oficial no está completa.

<a id="2026-11-27--m5のostfp移行前検査"></a>
## 2026-11-27 — Exámenes de transición pre-OSTFP de M5

- Ambos SDK han añadido archivos originales, SHA-256 de longitud, activos de perfil declarados y pruebas pre-transaccionales que mantienen los factores de bloqueo. El Manifest 1.4.0 y el Score 5.4.0 actuales comparten la implantación ZIP para realizar los controles de vinculación de activos existentes, y las demás versiones vuelven a la lista de declaraciones.
- Con la ejecución de la fuente de Node 24.19.0, se confirmó el contenido de los bajos anteriores y el rango de prueba de los fijos fija 12 y los fijos de declaración de los Manifest 1.3.0 y Score 5.3.0 creados. Se han realizado 23 pruebas. Python y el test de tipo de construcción oficial de TypeScript no se han realizado.
- A continuación, se añade el examen de transición del solo Core y los ejemplos de regreso de la versión antigua y la falta de dependencia. La conversión nativa de 6.0 no está definida y la preparación para el lanzamiento oficial no está completa.

<a id="2026-11-27--m4操作監査とm5互換性の根拠"></a>
## 2026-11-27 — El control de operaciones M4 y la compatibilidad M5

- Generation Exchange combina todas las 10 operaciones con la API pública de SDK y describe el alcance de verificación y los residuos en los documentos correspondientes. Los documentos fiables han registrado la descripción de Manifest 1.3 y las diferencias entre los ejemplos normales y fiables de Manifest 1.4 en el diseño de transición.
- Si ambos SDKs no tienen el ID de respuesta del Estado de Trabajo, los empleos, los dijetos y los carcassos se conectan y se rechazan si el ID explicado no está de acuerdo. El nodo 24.19.0 tiene 23 fuentes de ejecución que pasan. La adquisición de TypeScript 5.9.3 se negó a acceder al registro, y la ejecución de Python no fue verificada por falta de medio ambiente.
- A continuación, se implementará el examen de M5 antes de la transición que registra una combinación exacta de los bajos originales y los perfiles, dependencias no resueltas y no resueltas. La entrega oficial no está completa.

<a id="2026-11-27--m4の提供側ワーカー状態更新"></a>
## 2026-11-27 — M4 actualiza el estado de trabajo del proveedor.

- Con ambos SDKs, los trabajadores confiables de Job State se conectan a una versión permanente para determinar el comienzo, progreso y final por orden. La lista de candidatos y la bandera de cancelación se actualizan únicamente para operaciones dedicadas, y el mismo reenvio no puede continuar con la versión de almacenamiento.
- Se han realizado 23 ejecuciones de fuente, incluidas Node 24.19.0 y los ejemplos de retorno de SQLite de memoria. A Python se añadió el mismo ejemplo de estándar, pero no había Python en el entorno de ejecución. El comando de la prueba oficial de TypeScript. `tsc` Se detuvo sin encontrar.
- M4 tiene la confirmación de Python y el edificio oficial, la confirmación del lado de la implementación de la autenticación de transporte y la interoperabilidad de todas las rutas. A continuación, se evaluarán las operaciones de cada M4 y las decisiones formales de M5 con la luz de la evidencia. La entrega oficial no está completa.

<a id="2026-11-27--m4の提供側状態照会とキャンセル"></a>
## 2026-11-27 — M4 y la cancelación.

- En ambos SDK los clientes certificados por el anfitrión, el ID de trabajo y el digesto de solicitud responden a la condición permanente. Distinguir el futuro carcel, rechazo de cancelación, espera de recepción, reenvio y final, y establecer la bandera de la primera recepción y la nueva orden de forma atómica.
- En Node 24.19.0 se han realizado 22 ejecuciones de fuente. Los propietarios confirmaron discrepancias, futuras carcasses, rechazo, recibo permanente, reproducción y competición de versiones. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, la operación que los trabajadores de la parte de proveedor avanzan claramente en el estado, la verificación de ejecución en ambos SDK y la revisión del trabajo restante de M4. La entrega oficial no está completa.

<a id="2026-11-27--m4の提供側候補公開コミット"></a>
## 2026-11-27 — El M4 es el comité público del candidato.

- En ambos SDK, colocar la notificación de candidato y el resultado OSTFP en el siguiente orden del trabajo en el que se lleva a cabo, y almacenar el ID de Job State añadido y atómicamente. Sólo después de la confirmación se devolverán los trabajos públicos y de estado. Reunir el mismo candidato y rechazar la modificación de otro cliente, versión anterior, orden público.
- En Node 24.19.0 se han realizado 21 ejecuciones de fuente. Se utilizaron ejemplos fiables para conservar conjuntamente, restaurar las notificaciones anteriores, reenviar, separar a los clientes, confirmar la versión anterior y el cambio de orden. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se vincula la revisión y la cancelación del estado de los proveedores a un estado permanente. La entrega oficial no está completa.

<a id="2026-11-27--m4の提供側submit応答と確定保存"></a>
## 2026-11-27 — M4 proporciona Submit Respuesta y Conserva de confirmación

- La recepción y reenvio de los submit aprobados por ambos SDK se asocian con el almacenamiento de puntos de verificación conjuntos. Sólo el almacenamiento confirmado o revisado puede resumirse devuelve los buques de respuesta, y la competencia y el resultado desaparecido no devuelven los buques de respuesta.
- En Node 24.19.0 se han realizado 20 ejecuciones de fuente. No se sabe el resultado de la escritura, la confirmación de almacenamiento después de la pérdida de respuesta, la competencia de las versiones antiguas y la reenviada del mismo trabajo. Python y la prueba oficial de TypeScript no se han realizado.
- El M4 incluye las transacciones de la parte proveedor de la publicación del candidato, el tratamiento de la parte proveedor de la cancelación del polvo, el transporte real y la verificación de la interoperabilidad. A continuación, se implementará la confirmación de los candidatos y el estado de trabajo. La entrega oficial no está completa.

<a id="2026-11-27--m4の提供側保存版間の遷移照合"></a>
## 2026-11-27 — M4 de la versión de almacenamiento de la parte de proveedor.

- En ambos SDK, los puntos de verificación conjuntos se combinan con la versión permanente actual y luego se sustituyen por una comparación de versiones. Mantener la clave anterior, el ID de solicitud, la falsificación, la pérdida de estado, el historial de conservación y el identificador del candidato. También se rechaza la eliminación de los trabajos no terminados.
- En el curso de la fuente de Node 24.19.0, 19 pasaron y se avanzaron con casos adicionales de retorno, se confirmó la competencia de versiones, retorno, desactivación no final y cancelación de desactivación. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se conectan las respuestas de Submit reenvio y publicidad de los candidatos con las transacciones permanentes para revisar los requisitos de lanzamiento de M4. La entrega oficial no está completa.

<a id="2026-11-27--m4の提供側共同チェックポイント"></a>
## 2026-11-27 — Punto de verificación del M4 por parte de los proveedores.

- En ambos SDK, el registro de igualdad, el anterior Submit y la solicitud OSTFP, Job Snapshot, notificaciones de candidatos y los resultados OSTFP en un solo dato de almacenamiento. Reexaminar la vinculación antes y durante la conservación y detectar la lista actual de candidatos y las deficiencias de los objetos. Se sustituye de forma atómica por la versión existente del almacenamiento comparado.
- Node 24.19.0 y SQLite confirmó el rechazo de la falta de candidatos, la competencia de versiones, la reapertura, la reinserción de Submit y el mantenimiento del antiguo byte de ZIP. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se verifica la conexión migratoria con la versión permanente anterior, la irreversibilidad de la falsificación y la inmutabilidad de los candidatos. La entrega oficial no está completa.

<a id="2026-11-27--m4の提供側台帳チェックポイント"></a>
## 2026-11-27 — Punto de verificación del M4 de la oferta.

- En ambos SDK, se puede almacenar el cuadro de igualdad del proveedor en un bit JSON con versión y restaurarlo en el espacio de nombre especificado. Mantener la clave de trabajo terminado y el ID de solicitud y detener la recepción de espacio de nombre que ha configurado la pérdida de estado.
- En Node 24.19.0 se han realizado 18 ejecuciones de fuente. Reproducción después de la recuperación, no coincidencia del espacio de nombre, desactivación y pérdida de estado confirmados. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, agregaremos la prueba de Job Snapshot y la publicación de los candidatos en un registro y una almacenamiento atómico. La entrega oficial no está completa.

<a id="2026-11-27--m4の提供側submit冪等性"></a>
## 2026-11-27 — M4 proporciona submit igualdad

- De acuerdo con las reglas del proveedor fija 5.4.0, ambos SDK han añadido Submit aprobado con un cuadro local que coincide con el cliente certificado, la clave, el ID de solicitud, la solicitud y el identificador de bit completo de ZIP en el espacio del nombre del servicio. En el caso de que la misma clave sea la misma ID de solicitud, se adoptará una política de conexión con el mismo empleo.
- En 18 fuentes de Node 24.19.0, se verificó la competencia entre los locatarios separados, la separación del cliente, la clave y Request ID. Python y la prueba oficial de TypeScript no se han realizado.
- La siguiente es la permanencia conjunta de los registros, el estado y la publicación de los candidatos y la falsificación y la pérdida del estado. La entrega oficial no está completa.

<a id="2026-11-27--m4のgeneration-exchange共通回帰検証"></a>
## 2026-11-27 — M4 Generation Exchange Revisión Común

- Se añadió a ambos SDK un test de regreso de API público que utilizaba el ejemplo de 5.4.0 fijo 10-13 y se incluyó el documento correspondiente, la diagnosis y el alcance de ejecución. Se trata de candidatos actuales y historias inéditas, cancelaciones en espera, respuestas antiguas y competiciones de orden anterior.
- En el Node 24.19.0, se realizaron 17 exámenes, incluyendo dos exámenes adicionales. Python está en funcionamiento y no se ha realizado ningún tipo de prueba oficial de TypeScript.
- A continuación, se revisará la igualdad de proveedores y la permanencia del estado público de Generation Exchange, y luego se revisará el alcance de compatibilidad de las libras. La entrega oficial no está completa.

<a id="2026-11-27--m4の有限visitpcmフレーム時間上限"></a>
## 2026-11-27 — M4 Limitado Visit y PCM Frame Time Limit

- En ambos SDKs, el límite superior de la oferta se ajusta a la zona de Visit limitado y a la gama de marco de WAV PCM. Visit proyecta el rango en las zonas de fuente y utiliza el ritmo original entre cada zona. En PCM, se compara con una tasa de muestreo confirmada.
- En el nodo 24.19.0 se identificaron las diferencias entre Visit, Visit y los límites del PCM y los metadatos. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, la conexión a la tabla de conformidad de la Diagnóstico Generation Exchange y el ejemplo de verificación de ambos SDK reexecutables. La entrega oficial no está completa.

<a id="2026-11-27--m4の可変テンポとoffer上限"></a>
## 2026-11-27 — M4 y el límite de la oferta.

- Reutilizar el análisis de la tarjeta de ritmo existente en ambos SDK y dividir todo el proyecto del anterior Score o una zona de etiqueta de fuente por cada punto de ritmo. Se compone el número de segundos con un número razonable y se ajusta al límite positivo limitado.
- En el nodo 24.19.0 se identificó el conjunto de los ejemplos creados, la variación del ritmo en el camino de la zona, el límite superior de los números pequeños y el ritmo no definido en la posición de inicio. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, la conexión con el límite de tiempo limitado de Visit y el marco PCM. La entrega oficial no está completa.

<a id="2026-11-27--m4のoffer言語時間上限個別機能"></a>
## 2026-11-27 — El lenguaje de oferta de M4, límite de tiempo y funciones individuales.

- En ambos SDK, el lenguaje explicado, el rango de tiempo de fuente de un ritmo determinado que puede determinar la base y el ID de función de restricciones personalizadas. Diferenciar la falta de información y la inequivocidad explícita, y si hay una condición obligatoria de no confirmación, también se refleja el estado de la oferta.
- En el Node 24.19.0 se confirmó la falta de evidencia de no declarar idiomas en el caso fijo 13 y las etiquetas de idiomas de la creación, límite de tiempo, no verificación de varios ritmos y restricciones personalizadas. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, la conexión con varios ritmos, limitado Visit y la base de tiempo del marco y la tabla correspondiente. La entrega oficial no está completa.

<a id="2026-11-27--m4のcapabilityリソース照合"></a>
## 2026-11-27 — Capacidad de M4

- De acuerdo con la configuración 5.4.0 Generation Exchange 1.1, ambos SDK incluyen la configuración de Capacidad de publicidad y el ID del entorno en la declaración de activos de respuesta. La elección se compara con la declaración de submit congelada y el vínculo de OSTFP, y se acepta si el identificador de trabajo y el tipo coinciden, aunque el rocker cambia.
- En el nodo 24.19.0 se confirmó la falta de anuncios de caso fijo y la falta de anuncio de caso creado, la falta de vinculación local, el cambio de locatario y el colapso de longitud. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se examinará el lenguaje, la longitud y la funcionalidad de otras restricciones de oferta y el tratamiento no confirmado. La entrega oficial no está completa.

<a id="2026-11-27--m4の単一offerと要求機能の照合"></a>
## 2026-11-27 — M4 ofrece una sola oferta y la función requerida.

- De conformidad con la Declaración de Ofertas de 5.4.0 Generative Music 1.1, ambos SDK se ajustan a una oferta elegida para la entrada condicional, el tipo de salida y la partícula, el formato de voz exacto, las condiciones de edición y la versión funcional y el tipo de restricción. Diferencia entre necesidad y deseo.
- Node 24.19.0 confirmó la incompatibilidad entre el sistema normal del caso fijo 13 y la entrada condicional, el formato de voz y la versión funcional de la edición de los ejemplos creados, y las limitaciones deseadas. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, la declaración de activos de la respuesta de Capability y la verificación de la compatibilidad de Submit, el lenguaje, la longitud y las limitaciones de función individuales. La entrega oficial no está completa.

<a id="2026-11-27--m4の診断通知とクライアント履歴"></a>
## 2026-11-27 — Notificaciones de diagnóstico de M4 y historia del cliente

- Lea las notificaciones de diagnóstico de 5.4.0 Generation Exchange 1.1 en ambos SDK y alinear los datos de solicitud, empleo, respuesta y código de diagnóstico presentados. Compilar historias y diagnósticos en la API de cliente local, manteniendo los bajos de notificación originales y el estado actual.
- Node 24.19.0 confirmó el diagnóstico independiente del caso fijo 13, mantenimiento de la condición actual, trabajo original, desacuerdo de trabajo y rechazo de código desconocido. Python y la prueba oficial de TypeScript no se han realizado.
- Siguiente es la salida obligatoria, entrada condicional, solicitud de edición y verificación de restricciones para una oferta. La entrega oficial no está completa.

<a id="2026-11-27--m4のcapability問い合わせとoffer照合"></a>
## 2026-11-27 — M4 Capacidad y oferta.

- Combinar el mensaje de Capacidad en 5.4.0 Generation Exchange 1.1 con ambos SDKs para comparar la Capacidad congelada del Submit con los valores publicitarios, y el modo de operación y salida de la oferta selectiva y el número de candidatos. La falta de respuesta con filtros se trata como no confirmada.
- En el nodo 24.19.0 se confirmó la oferta de anuncios y selecciones de casos fiables 13, la ausencia de respuesta completa y filtrada, la modificación de capacidad y la desacuerda de respuesta. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, el mensaje de diagnóstico y la integración del cliente de la historia de mantenimiento, la prueba de funcionalidad obligatoria de la oferta. La entrega oficial no está completa.

<a id="2026-11-27--m4のgeneration-exchange保持履歴"></a>
## 2026-11-27 — M4 Generation Exchange Historia de mantenimiento

- En ambos SDK, el almacenado Job Snapshot se combina con un número de orden y se reúne el mismo reenvio. La deficiencia se mantiene, la competencia de la misma orden, el progreso de la misma etapa de retraso, el examen de la orden pública del candidato y devolver el ID del candidato que no cumple con los ingresos de activo.
- En el nodo 24.19.0 se confirmó la historia y los candidatos de los casos fiables 13 en orden diferente y deficiente, la concentración de reenviados, la competición de la orden anterior y la retroceso del progreso entre otras fases. Python y la prueba oficial de TypeScript no se han realizado.
- En este caso, se utilizan las aplicaciones Capability Request Response y Offer. La entrega oficial no está completa.

<a id="2026-11-27--m4のキャンセル応答と終端競合"></a>
## 2026-11-27 — Respuesta de cancelación de M4 y final de competición

- 5.4.0 Generation Exchange 1.1 está establecido para que las respuestas de cancelación en ambos SDK coincidan con la solicitud original y el trabajo. Compatible con los snapshots que esperan, terminan y rechazan el procesamiento y comparte la actual orden de Job State.
- Node 24.19.0 confirmó la cancelación precoz y posterior del caso fijo 13 y el rechazo de la final, reenvio, respuesta antigua y no diagnóstico después de la espera. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, examinar la historia de la competición de orden, el progreso y la publicación de los candidatos con el estado pasado mantenido. La entrega oficial no está completa.

<a id="2026-11-27--m4のポーリングと進捗"></a>
## 2026-11-27 — M4 y el progreso.

- 5.4.0 Generation Exchange 1.1, ambos SDK coinciden con el ID de trabajo y la carcasa de desempeño de la solicitud de estado y la respuesta del estado de trabajo. Mantener la unidad y la cantidad total en la misma fase de progreso y rechazar el retraso de la cantidad completa.
- En el nodo 24.19.0 se confirmó la polinización de los casos fiables 13, la desacuerda de la respuesta y el progreso de los ejemplos creados, la transición de fases y el exceso total. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación se trata de la respuesta de cancelación y la competición final, y la competición de los snapshots pasados conservados. La entrega oficial no está completa.

<a id="2026-11-27--m4の候補公開とjob-state照合"></a>
## 2026-11-27 — El M4 y el Job State.

- De acuerdo con las reglas de publicidad de los candidatos de la Figura 5.4.0 Generation Exchange, ambos SDK corresponden a los candidatos en el puesto y solicitudes, orden de publicidad y lista de candidatos. Si el candidato llega antes, la espera será devuelta. En el momento de la reenviada, se comparan los identificadores de trabajo del candidato JSON con los resultados y se admiten los diferentes locatarios para el mismo trabajo.
- En el nodo 24.19.0 se confirmó el número de candidatos anteriores, el estado de retroceso, los cambios en el router, la negativa a cambiar el orden público y la ausencia de la lista de candidatos. Python y la prueba oficial de TypeScript no se han realizado.
- Siguiente es el control de la competición de polinización, cancelación, progreso y orden anterior. La entrega oficial no está completa.

<a id="2026-11-27--m4のsubmissionとjob-state"></a>
## 2026-11-27 — M4 Submission y el Estado del Trabajo

- 5.4.0 Generation Exchange 1.1. `Submission` y `JobSnapshot` A continuación, ambos SDK corresponden las respuestas a Submit, Request Digest, Option Capability y Offer. Job State mantiene la máxima orden de llegada y distingue entre las entregas antiguas, las reenvías idénticas, las competiciones y las actualizaciones después del final.
- Node 24.19.0 confirmó la recepción inicial, el progreso del estado, la entrega antigua, la reenviada del mismo contenido y el rechazo a la modificación final del caso fijo 13. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, el ID de la notificación del candidato y el orden público se ajustan a Job State para tratar el polinamiento, la cancelación, el progreso y la competencia en el orden pasado. La entrega oficial no está completa.

<a id="2026-11-27--m4の生成候補validator診断"></a>
## 2026-11-27 — Diagnóstico de M4 para la producción del candidato Validator

- En ambos SDKs, los candidatos que se encuentran en la lista pueden obtener diagnósticos de salida obligatoria, contexto, recursos, elección, cobertura y dependencia de audio y puntuación. Presentar los límites de no respuestas o no confirmadas como alerta, manteniendo la evidencia del trabajo anterior del candidato y del creador.
- Node 24.19.0 confirmó 13 candidatos de caso fijo y 7 tipos de diagnóstico y mantenimiento de bites anteriores por los datos creados. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, submit y la licencia de candidato se conectan con la verificación del estado de trabajo y el número de orden. La entrega oficial no está completa.

<a id="2026-11-27--m4のscoreaudio双方向依存"></a>
## 2026-11-27 — M4 y audio de doble dirección.

- En ambos SDKs, también se aplican las pruebas de dependencia a audio que se obtienen desde la referencia de tipo del lado de los escores. Mantener el registro de ID y audio probados por cada salida del candidato, y solo procesar las nuevas referencias si las referencias de ambos lados siguen interactúando.
- En el caso de Node 24.19.0, se identificó el ciclo que interactúa entre el Modelo y el Audio y la falta de referencia de la corriente baja. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se vinculan los resultados de las pruebas de dependencia y salida obligatoria a la prueba de verificación de Generation Exchange para mantener la evidencia del candidato y del creador. La entrega oficial no está completa.

<a id="2026-11-27--m4のaudio-model識別子証拠"></a>
## 2026-11-27 — Proba de identificación del modelo audio M4

- De acuerdo con el modelo 5.4.0 Audio Model 1.0 de Source, Render y Engine, ambos SDK activo, entrada, configuración y puntuación declaración SHA-256 coincide con el identificador Manifest verificado del mismo contexto. Las entradas sonoras de Render coinciden con la declaración de Source.
- En el caso de Node 24.19.0 creado, se confirmó la configuración de pino normal, el viejo puntuación y las entradas de datos, la incompatibilidad entre la fuente y las entradas, y los documentos separados. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se evalúa la dependencia de vuelta de Score a Audio en un ciclo de respuesta. La entrega oficial no está completa.

<a id="2026-11-27--m4のaudio-model横断参照"></a>
## 2026-11-27 — M4 Audio Modelo de Crossing

- 5.4.0 Audio Modelo 1.0 `Object.relatedEntities` y `musicalObjectId` En el SDK se puede conectar a la solución existente de EntityRef. Recuerda los dominios de referencia en el contexto de salida y sigue las referencias de audio y la dependencia del modelo y la nota que llega.
- En el ejemplo de creación de Node 24.19.0 se confirmó la solución de audio a core a través del Modelo, la falta de notación y el ciclo de referencia con el tipo de audio. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se trata de la prueba digestiva de la configuración del activo de audio y la ruta desde el lado de los resultados hasta el audio. La entrega oficial no está completa.

<a id="2026-11-27--m4のnotation入れ子依存"></a>
## 2026-11-27 — M4 Dependencia de la notación

- De acuerdo con la referencia dentro de Scope de 5.4.0 Notation 1.0.0, ambos SDK coinciden con el sonido decorativo, los instrumentos no pitch, la navegación espana, la armonía, los instrumentos de propiedades y los documentos de referencia al Plan de Desarrollo. La posición de referencia de la entrada se registra en el resultado de la dependencia.
- En el Node 24.19.0 se han encontrado los ejemplos de ancar, sonido decorativo, instrumentos ausentes, armonía de Core y el Plan de Desarrollo. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación se trata del resto de la evidencia de Audio y las referencias de perfil transversal. La entrega oficial no está completa.

<a id="2026-11-27--m4のmodelnotation推移依存"></a>
## 2026-11-27 — M4 Model y Notation.

- De acuerdo con la definición de 5.4.0 Musical Model y Notation 1.0.0, sigue las referencias principales de las entidades Modelo y Notation seleccionadas en ambos SDK. Devolver el resultado de la solución de referencia de tipo junto con la posición del campo y no reexaminar la entidad probada en el ciclo.
- En el caso de Node 24.19.0, se han verificado referencias múltiples de Notation a Modelo y Core, falta de referencia y circulación de perfiles. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se trata del resto de las referencias de Notation y la evidencia de audio. La entrega oficial no está completa.

<a id="2026-11-27--m4のaudio-model操作と入れ子依存"></a>
## 2026-11-27 — M4 Audio Modelo de operación y dependencia de entradas

- De acuerdo con la definición de 5.4.0 Audio Model 1.0, ambos SDK siguen las referencias de las entradas de operaciones, volúmenes, análisis y renderes en el Plan de edición. El ID de operación está limitado al plan de propiedad, dejando el propietario y la ubicación real del campo en los resultados de la prueba.
- En el ejemplo de creación de Node 24.19.0, se verificó la separación de operaciones del mismo nombre, la solución de la forma de onda a la fuente y el activo, y los parámetros de operaciones no vinculados. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se trata de la dependencia del modelo y la notación y el resto de las referencias de audio. La entrega oficial no está completa.

<a id="2026-11-27--m4のaudio-model推移依存"></a>
## 2026-11-27 — M4 Audio Modelo Dependencia

- A continuación, seguido de Audio Model 1.0 de 5.4.0 fijo, siga el campo directo conocido desde la entidad audio seleccionada en ambos SDK para comprobar la vinculación del activo de producción. Se divide entre no resuelto y no vinculado, y los puntos de referencia que circulan se examinan una sola vez.
- En el nodo 24.19.0 se han identificado las referencias de los ejemplos creados desde Render hasta Edit Plan, Source Asset, Región ausente, activo no vinculado y prevención de repeticiones durante la circulación. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se trata del campo de entrada y la operación de selección del modelo de audio y de la dependencia de movimiento del modelo de notación. La entrega oficial no está completa.

<a id="2026-11-27--m4の制約継続状態選択エンジン参照"></a>
## 2026-11-27 — M4 limitaciones, continuidad y motor de selección.

- 5.4.0 Generative Music 1.1.1 de la versión `Constraint`、`Continuity`、`ContinuityResult`、`EngineIdentity` A lo largo de ambos SDK se ajustan los parámetros de restricción, el estado de continuidad, la configuración del motor selectivo y los recursos ambientales claros. Los puntos de inicio de los indicadores se registran como candidatos y compañeros.
- En el caso de Node 24.19.0, se confirmó la vinculación, no vinculación, no declaración, excepción de los motores no seleccionados, continuidad del candidato y punto de partida del indicador. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, verás la dependencia de movimiento de la entidad Model, Notation y Audio. La entrega oficial no está completa.

<a id="2026-11-27--m4の生成リソース参照照合"></a>
## 2026-11-27 — M4 para la producción de recursos.

- 5.4.0 Generative Music 1.1, ambos SDK se conforman con la indicación de la introducción y reproducción condicional de la solicitud, así como con las referencias de recursos claras de la capacidad de salida, evaluación y edición del candidato. Mantener los puntos de referencia, distinguir entre no declarado y no vinculado, y devolver el activo en caso de vinculación.
- Node 24.19.0 confirmó que los activos de 2 fuentes de la ficha fija 13 tienen el mismo identificador de byte con el contexto de salida y no declaran o no están vinculados a los ejemplos creados. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se trata de los demás elementos de recursos, como las condiciones de continuidad, la dependencia de la transición del modelo, la notación y el audio. La entrega oficial no está completa.

<a id="2026-11-27--m4のsubmit-pcmフレーム点アンカー"></a>
## 2026-11-27 — M4 Submit PCM Frame Point Anker

- 5.4.0 El tiempo y el límite de edición de la música generativa. `SourceFrameRange` A continuación, ambos SDK coinciden con los puntos de marco del número completo de PCM WAV especificados para el objeto de escritura de insert-continue. Resuelve los datos metatóricos de Production Asset y PCM dentro del estándar y examina los límites que incluyen el final del activo.
- En el caso de la creación de Node 24.19.0 se confirmó el final, el rechazo de los puntos de elección de la salida, fuera del alcance, las operaciones de metadatos de activo no coincidencia, cortar y no coincidencia. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se verifica la dependencia de los recursos de producción explicados y la dependencia de la elección de las entidades. La entrega oficial no está completa.

<a id="2026-11-27--m4のmodelnotationaudioエンティティ参照"></a>
## 2026-11-27 — M4 Model Notation y Audio.

- De acuerdo con la tabla de referencia para el Modelo Musical, Notation y Audio de 5.4.0 fijo, los dos SDK resuelven EntityRef de los perfiles 1.0.0 de Score y Production en el contexto de salida. Diferenciar la repetición de ID en todo el documento de Notation y la repetición de ID en el Plan de Edición de la operación de audio.
- Node 24.19.0 se creó el modelo de ruta y objetos, los propietarios de Notation y la repetición de ID de tipo diferente, los propietarios de operaciones de audio y la repetición de las versiones no compatibles. No se realizó ningún tipo de ejecución, ejecución de Python y verificación oficial de TypeScript.
- A continuación, se trata de la dependencia de movimiento desde el punto de referencia y la designación de puntos del marco PCM. La entrega oficial no está completa.

<a id="2026-11-27--m4のcore所有者とproductionエンティティ参照"></a>
## 2026-11-27 — M4 Propietarios de Core y Production Entidades Ver

- Se ha visto la tabla de referencia del Modelo Musical de 5.4.0 y cada esquema, y se ha ampliado la tabla de respuesta de Core y Production para la selección de candidatos en ambos SDK. Clip, Notas, Eventos MIDI, Vocal Performance y Visit no salvan las identidades de reproducción por parte de los propietarios. La producción utiliza a los compañeros en el contexto de la salida.
- En el nodo 24.19.0 se han identificado los ejemplos creados como Clip Notes, Lyric Voice, Production Asset, propietarios incompatibles, Reproduction Notes y Production deficientes. No se realizó ningún tipo de ejecución, ejecución de Python y verificación de tipo TypeScript.
- Se trata de los modelos de referencia y la dependencia de flujo de la notación. La entrega oficial no está completa.

<a id="2026-11-27--m4のsubmit点アンカー"></a>
## 2026-11-27 — M4 Submit punto de ancar

- De acuerdo con el nivel de tiempo y edición de Scope de la música generativa fija 5.4.0, el SDK incluye 0 puntos candidatos de longitud. En el texto de insert/continue se adhiere al punto de la tick de rendimiento que pertenece al contexto estándar. Los puntos de lectura, protección y otras operaciones se reportan como no solucionados.
- En el nodo 24.19.0 se identificó el ejemplo fijo 11 y, en el ejemplo creado, el fin de la fuente, el límite, el visit, el rol de operación, el rango y el ID de contexto. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se trata de puntos de marco, EntityRef adicional, dependencia de movimiento. La entrega oficial no está completa.

<a id="2026-11-27--m4の生成候補のpcmフレーム範囲"></a>
## 2026-11-27 — Rango de marco de PCM para el candidato de producción de M4

- 5.4.0 Generative Music 1.1.1 de la versión `SourceFrameRange` Y de acuerdo con la Declaración de los activos de la Sesión de Producción 0.7, resolver la lógica audioSource en ambos SDK y combinar el número de cuadros, el número de canales, las tasas de muestra y el rango calculados a partir de los datos PCM total de RIFF/WAVE.
- En el caso de Node 24.19.0, se identificó el número de cuadros, la vinculación de los objetos, la discrepancia de declaraciones, la transgresión de los límites y la resolución de RIFF no correspondente. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se trata de insert/continue, el tipo de entidad adicional, la dependencia de movimiento, y PCM WAV. La entrega oficial no está completa.

<a id="2026-11-27--m4の生成候補の時間範囲"></a>
## 2026-11-27 — El tiempo de producción del candidato M4

- De acuerdo con la definición de rango de Generative Music 1.1 de 5.4.0 fijo y la conexión Visit del Plan de Desarrollo, ambos SDK coinciden el intervalo medio abierto de la etiqueta de fuente con la zona de Tick de Desarrollo Global dentro de una determinada Visit. En la cobertura se mantiene el dominio de tiempo y el Plan Visit.
- Utilizando los ejemplos de rango creados en el nodo 24.19.0, se verificó que los límites de fuente, la orden de secuencia y la orden ordinal eran diferentes, y que los límites, los puntos y el marco no correspondían. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación, se trata del marco de desciframiento del activo, el punto de inserción/continue, el tipo de entidad adicional y la dependencia de movimiento. La entrega oficial no está completa.

<a id="2026-11-27--m4の生成候補のcoreエンティティ参照"></a>
## 2026-11-27 — Ver la entidad core del candidato de producción de M4

- Esquema común de 5.4.0 fija `EntityRef` A lo largo de ambos SDK, el candidato no tiene un propietario con Core Track y Sección con un ID estable. Diferenciar las referencias faltantes, repetidas y no respondidas, y en la comparación colectiva de la cubierta se trata como un punto con otro identificador.
- En Node 24.19.0 se reafirmó la ruta de punter existente para el caso fijo 13 y se identificó con las referencias de la sección de seguimiento, ID faltado y propietario no compatible creadas para los snapshots de salida del caso fijo 12. Python y la prueba oficial de TypeScript no se han realizado.
- A continuación se trata de los dominios de tiempo explicados, tipo de entidad adicional y dependencia de la corriente. La entrega oficial no está completa.

<a id="2026-11-27--m4の生成候補カバレッジ照合"></a>
## 2026-11-27 — M4 para la producción de los candidatos de cobertura.

- 5.4.0 Generative Music 1.1.1 de la versión `Coverage` A continuación, examinar las partículas y las lacunas de la declaración de cobertura completa en ambos SDK, y resolver y comparar la selección de salida real, el conjunto de objetos y el conjunto de cubiertas. La comparación actual es el conjunto de JSON Pointer, que está totalmente de acuerdo con todo el proyecto.
- En el nodo 24.19.0, la declaración de Expresión y DSP Portable de 13 fijo se conformó y confirmó la coherencia entre el contexto estándar del candidato y el Submit. Después de ello, no se realizó la verificación del tipo de partícula añadida, el ejecución de Python y el test oficial de TypeScript.
- A continuación se trata de EntityRef, el dominio del tiempo explicado, la relación de inclusión de los indicadores y la dependencia de movimiento. La entrega oficial no está completa.

<a id="2026-11-27--m4のsubmit基準コンテキスト"></a>
## 2026-11-27 — Contexto de los estándares de submit de M4

- Física 5.4.0 `GENERATION_INTEGRATION.md` De conformidad con el § 5, § 9, los requisitos de almacenamiento de Submit en ambos SDK, la opción Capability y la oferta, el contexto estándar se resolverán y el estado musical activo se adaptará a los padres. Los criterios de los candidatos también se comparan con los criterios de Submit.
- En el caso fijo de Node 24.19.0 10–13, Submit y los candidatos confirmaron el estado activo y la elección de la salida. Las comparaciones de los criterios añadidos, Python ejecutados, y los testes de tipo TypeScript no se han verificado.
- A continuación, verifique la cobertura de salida, la entidad, el dominio del tiempo y la dependencia de movimiento. La entrega oficial no está completa.

<a id="2026-11-27--m4のアクティブコンテキスト照合"></a>
## 2026-11-27 — Contexto activo de M4.

- Física 5.4.0 `GENERATION_INTEGRATION.md` De acuerdo con el § 5, ambos SDK comparan los resultados del proyecto y el contexto activo de los documentos Score, Production, Expression, Portable DSP y la vinculación lógica de los activos de cada documento. No dependerá del ID de almacenamiento de los pasaportes y activos de ZIP, y combinará el hash de declaración y los metadatos de activos.
- En el nodo 24.19.0 se confirmaron los casos de confirmación de los casos de candidato fijo 12 y de notificación 13. No se han verificado las pruebas de activo externo posterior, las pruebas, la ejecución de Python y los testes de tipo TypeScript.
- A continuación, unir la cobertura de salida, la entidad y el dominio del tiempo explicado, y ampliar el examen de submit y dependencia de la corriente. La entrega oficial no está completa.

<a id="2026-11-27--m4の生成候補出力選択"></a>
## 2026-11-27 — M4 Elección de la capacidad de producción

- 5.4.0 Generative Music 1.1.1 de la versión `CandidateOutput` y `PointerSelection` A continuación, ambos SDK se adaptan a los ID de exigencia de salida y resuelven los documentos dentro del contexto de salida y JSON Pointer. Se puede obtener un ID de solicitud obligatorio que no aparece y un formato de elección no correspondiente.
- En el nodo 24.19.0 se resolvió la ruta de Expresión y DSP Portable en el caso fijo 13 y se confirmó la aparición de ambos IDes obligatorios. Se han realizado 15 pruebas existentes. No se realizó el test oficial de tipografía y la ejecución de Python.
- A continuación, se combinará el contexto activo y el estado musical de los padres, y se llevará a cabo la verificación de la cobertura, la entidad y el rango de tiempo. La entrega oficial no está completa.

<a id="2026-11-27--m4のgeneration-exchange内包コンテキスト"></a>
## 2026-11-27 — M4 Generation Exchange Contexto de Envasado

- Física 5.4.0 `GENERATION_INTEGRATION.md` Artículo 5 y Generative Music 1.1 `Context` A continuación, ambos SDK abren los estándares de los candidatos y la salida de OSTFP y se ajustan a los resultados internos y la declaración de producción. Detectar referencias desconocidas, activos externos, documentos no identificados necesarios y historias de producción y reproducción nativas.
- En la ejecución de la fuente en Node 24.19.0, leemos los dos contextos de los ejemplos fiables 12 y confirmamos la coherencia del bits original y la solución de las referencias de la fuente que serán objeto de la detección. Python se ejecuta y no se realizó la construcción oficial de TypeScript y el test de tipo.
- A continuación, la selección de la salida y la combinación de la salida requerida, y la comparación del estado de música con los proyectos padres, incluyendo Express, DSP Portable y los activos relacionados. La verificación y la preparación oficial de toda la dependencia no están completadas.

<a id="2026-11-27--m4のgeneration-exchange候補通知"></a>
## 2026-11-27 — M4 Generation Exchange anuncia su candidatura

- Tiene un SDK de 5.4.0 Generation Exchange 1.1. `CandidatePublication` Se le atribuyó a su trabajo y se le atribuyó a su trabajo. El resultado es que los candidatos y las demandas de los compañeros Generative Music 1.1 de ZIP se ajustan a resolver los bajos de activos en el contexto de los estándares y de la salida.
- En el nodo 24.19.0, se utilizó el caso fijo 10-13 para confirmar la conciliación de candidatos, la solución de ambos contextos, los diferentes empleos y el rechazo de los candidatos a la modificación. No se realizó ningún tipo de prueba y Python.
- A continuación, lea el OSTFP en el contexto y combina los identificadores de puntuación y producción, la selección de salida y la dependencia de movimiento. La entrega oficial no está completa.

<a id="2026-11-27--m4のgeneration-exchange-submit要求照合"></a>
## 2026-11-27 — M4 Generation Exchange Submit Requisitos

- Física 5.4.0 `schema/ostf-generation-exchange-1.1.schema.json` y `Submit` Basado en ambos SDK, se ha añadido un proceso para confirmar la máxima de codificación, el identificador de bajas requeridas, la coherencia de los valores JSON con las demandas de línea y la coherencia completa de bajas con los miembros seleccionados de ZIP requeridos.
- En el nodo 24.19.0 se confirmó el rechazo de las letras falsificadas en los casos fiables 11 y 10, superando el límite superior, modificando la solicitud de línea y basado en Bas64. Se han realizado 15 pruebas existentes. No se ha realizado el test de tipo de construcción oficial de TypeScript y la ejecución de Python.
- A continuación, la notificación del candidato se le corresponde a Submit y se resuelve la dependencia entre los documentos del candidato y el contexto de salida. La entrega oficial no está completa.

<a id="2026-11-27--m4のgeneration-exchange成果物識別子"></a>
## 2026-11-27 — Identificadores de resultados de la generación de intercambio M4

- 5.4.0 Generation Exchange 1.1. `ProjectArtifact` A continuación, se añadió a ambos SDK la solicitud y el candidato ZIP completo y el examen OSTFP. El SHA-256 y la longitud de los miembros requeridos se ajustan en una API diferente.
- Node 24.19.0 es una fuente de ejecución registrada en el caso fijo 13, solicitantes ZIP consistencia, mantenimiento de los antiguos bajos, solicitantes miembros consistencia, modificado ZIP y identificación rechazo de violación. Se han pasado 15 cosas. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- El siguiente `Submit` Bases64 de descifrar el límite superior, la conformidad de los bajos requeridos y el análisis JSON estricto, la comparación de valores con las demandas en línea. Después se trata de la integridad de los documentos de candidatura y de la dependencia. La entrega oficial no está completa.

<a id="2026-11-27--m4の共同チェックポイントsqlite保存と不明結果の照合"></a>
## 2026-11-27 — Punto de verificación común de M4 SQLite almacenado y resultado desconocido.

- De acuerdo con el requisito de recuperación de la ficha 5.4.0 Efficient Exchange §11, se añadió un adaptador SQLite que combina las versiones con ambos SDK para reemplazar los puntos de verificación conjuntos y la capacidad de re-leer y re-leer respuestas de almacenamiento desconocidas.
- Se han realizado 15 pruebas de ejecución de fuente en Node 24.19.0. Recuperación después de la reapertura del archivo, competición en las versiones antiguas, respuestas después de la pérdida de respuesta y resultados desaparecidos. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, seguimos con la Figura 5.4.0 de Generation Exchange 1.1 para comprobar el identificador de resultados de la solicitud y el candidato. La entrega oficial no está completa.

<a id="2026-11-27--m4の保持取引と受領記録の共同復元"></a>
## 2026-11-27 — M4 mantenimiento de las transacciones y la recuperación conjunta de los registros de recepción

- 5.4.0 Conforme al § 11 de la Figura 5.4.0 de Exchange Eficiente, ambos SDK recopilan los identificadores actuales de stock, las transacciones y los registros de recibo para introducir los datos de almacenamiento. Se unen las transacciones y los registros aplicados en el momento de la recuperación, tratando los resultados de la recuperación de la clave sin registro como un desconocido.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Reenviado después de la recuperación, la inconsistencia de los depósitos actuales y la falta de registros de recepción aplicados. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de un adaptador de almacenamiento atómico, la medición en caso de que los resultados de la escritura no sean conocidos, y el seguimiento de las pruebas de resultados de la generación de intercambio. La entrega oficial no está completa.

<a id="2026-11-27--m4のcommit要求とcommitresultの通信処理"></a>
## 2026-11-27 — Requisitos de commit de M4 y procesamiento de comunicaciones de commitResult

- 5.4.0 Eficiente Exchange § 11 y el esquema, se comprobaron los commit en ambos SDK para que los commitResult puedan ser generados y recibidos de acuerdo con las demandas. Identificar los resultados y diagnosticar el resultado en el momento de la inocencia.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Se confirmó el resultado de la aplicación, el rechazo de otros resultados, el descuento y las condiciones de diagnóstico. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la conservación conjunta de los registros actuales, de transacciones y de recepción y de la medición de los resultados desconocidos después de la discapacidad. La entrega oficial no está completa.

<a id="2026-11-27--m4のメモリ内参照ホストとコミット"></a>
## 2026-11-27 — Memoria de M4 para los anfitriones y los comités.

- 5.4.0 de acuerdo con el § 11 de la Figura de Exchange Eficiente, ambos SDK añadió alojamiento de referencia dentro de la memoria. Compara las snaps de música actuales con los estándares y actualiza los resultados completos y los registros de recepción después de la confirmación del host. El estado aplicado será el final.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Aplicar, reenviar la misma clave, competir con la clave, prevenir la devolución por destrucción, confirmar el rechazo a los estándares antiguos. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la comunicación de commit y commitResult procesamiento, el estado y los registros de recepción de la continuidad atómica, la medición de resultados desconocidos. La entrega oficial no está completa.

<a id="2026-11-27--m4の取引チェックポイントと検証付き復元"></a>
## 2026-11-27 — Punto de verificación de negociación M4 y recuperación verificada

- 5.4.0 Eficiente Exchange § 10 para mantener las transacciones, permitiendo que ambos SDK puedan extraer y restaurar puntos de verificación con espacio de nombre. Mantener la clave de referencia, el identificador de propuesta exacto, el número de estado y el estado final y solicitar una revisión al recuperar las transacciones aceptadas.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Confirmó la desacuerda de espacio de nombre, reproducción de los registros, reenvio destruido y recibo después de la restauración. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la actualización de los estados por parte del anfitrión, la conservación de las aplicaciones atómicas y los resultados de la aplicación. La entrega oficial no está completa.

<a id="2026-11-27--m4の状態応答受信と単調性検査"></a>
## 2026-11-27 — M4 Respuesta de la recepción y ensayo de unidad.

- De acuerdo con el fijo 5.4.0 Efficient Exchange §10, comprobar la recepción de ProposalStatus en ambos SDK y comparar las actualizaciones del estado de la misma transacción y propuesta. Las respuestas antiguas no cambian el estado de retención, y se niega la contradicción del mismo número y la misión de la fecha.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Se confirmaron las respuestas antiguas, el reenvio del mismo contenido, la contradicción del mismo número y el rechazo a la migración después de la finalización. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la salida de almacenamiento permanente y la recuperación verificada de Snapshots de negociación. La entrega oficial no está completa.

<a id="2026-11-27--m4の取引照会破棄要求と状態応答"></a>
## 2026-11-27 — M4 Respuesta de la solicitud y el estado de desmantelamiento

- De acuerdo con el fijo 5.4.0 Efficient Exchange §10, ambos SDK incluyeron el examen de entrada de statusRequest y discard, la expresión de los dijetos de sugerencia precisos y la salida de ProposalStatus. La espera interna no se convierte en estado de comunicación.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Se confirmó la respuesta correcta, la discrepancia de dijetos, el rechazo de salida durante la espera, la respuesta de destrucción y el diagnóstico. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la verificación y unidad del receptor de la respuesta de estado y los límites de host de mantenimiento permanente y aplicación atómica. La entrega oficial no está completa.

<a id="2026-11-27--m4の取引保持とホスト受理境界"></a>
## 2026-11-27 — M4 de mantenimiento de las transacciones y límites de recepción de los huéspedes

- 5.4.0 Conforme al § 10 de la Exchange efectiva, el SDK mantendrá las transacciones dentro de la memoria de una única gama de llamadas y servicios. Reenvio y colisión, número de estado unificado, recepción expresa del anfitrión, mantenimiento de identificadores terminados, el límite superior de los casos.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Reproducción, rechazo de reutilización de la clave, diferencia entre espera y recepción, reproducción después de la destrucción, confirmar el límite de retención. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la envelopa de comunicación de statusRequest Discard, la salida de ProposalStatus, el mantenimiento permanente y la conexión de host de aplicaciones atómicas. La entrega oficial no está completa.

<a id="2026-11-27--m4の事前検査での結果blob復元"></a>
## 2026-11-27 — El resultado de la prueba previa de M4 se recupera en blob

- 5.4.0 Eficiente Exchange, de acuerdo con §§8-10, restablece los miembros de la receta copia y literal que resultan deficientes en ambos SDK. Reporta las entradas no proporcionadas necesarias para copiar con el identificador y, después de la recuperación, realiza un examen nativo y una combinación del alcance de los documentos.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Se confirmó la falta de copia original, la recuperación de Score y Manifest, y el mantenimiento de las entradas locales originales. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la conservación de las transacciones, la igualdad, el número de estado unificado y los límites de recepción de los huéspedes. La entrega oficial no está completa.

<a id="2026-11-27--m4の提案リソース事前検査"></a>
## 2026-11-27 — M4 Propuesta de Recursos Pre-Test

- 5.4.0 Eficiente Exchange, de conformidad con los §§9-10, informará con identificadores precisos los estándares, los resultados y la escasez de miembros locales en ambos SDK. Si todo lo hay, se realizará un examen de la conexión de vinculación nativa y el alcance de los documentos mediante la lectura de OSTFP existente.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Aset no se ha ofrecido, la prueba local ha sido exitosa y la línea de bajas de activo ha sido confirmada. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se suministra un blob de resultado recuperable con una receta y se implementa el límite de mantenimiento del estado de negociación y la recepción de host. La entrega oficial no está completa.

<a id="2026-11-27--m4の提案文書の実値範囲検査"></a>
## 2026-11-27 — Examinar el valor real de los documentos propuestos de M4

- 5.4.0 Conforme al § 9 de la Figura 5.4.0 de Exchange Eficiente, verifica los identificadores de byte de los documentos de criterios y resultados proporcionados en ambos SDK y se ajusta a los valores reales de la licencia y el alcance de protección. El Manifest Binding responde a la Declaración de Modificación. Si los documentos no se presentan, se devolverá el estado de no cumplimiento.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Se confirmó el cambio dentro del ámbito de autorización, la falta de documentación, los valores de protección y la negativa a cambios fuera del ámbito de autorización. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la espera y preparación del estadio y de los datos reales de los vínculos nativos modificados. La entrega oficial no está completa.

<a id="2026-11-27--m4の提案変更宣言と在庫差分の照合"></a>
## 2026-11-27 — M4 y la modificación de la propuesta.

- De acuerdo con el fijo 5.4.0 Efficient Exchange §9, ambos SDK examinar la declaración de cambios en los documentos y activos, el rango de raíz, el texto de JSON Pointer, los estándares y los resultados de SHA-256 y las diferencias de miembros no declarados.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Se confirmó el rechazo de la declaración de cambio de activo y ilegítimo Pointer. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la verificación del valor real de las autorizaciones y los límites de protección que utilizan los documentos originales y los cambios en el vínculo Manifest. La entrega oficial no está completa.

<a id="2026-11-27--m4のboundproposal入力と在庫の照合"></a>
## 2026-11-27 — M4 para la entrada y el almacén de BoundProposal

- 5.4.0 Eficiente Exchange, de acuerdo con los parágrafos 3 y 8-9 y el esquema, ambos SDK examina la proporción de envelope, dijeto original, valor de lectura, estándares proporcionados y resultados de stock, y la salida de receta. También se explica el estado de los depósitos no proporcionados.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Se ha confirmado la ausencia de los inventarios y se ha rechazado la salida de la receta fuera del inventario. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, verifique el registro de cambios en los documentos y activos, la cobertura de los cambios, permiso y protección de JSON Pointer. La entrega oficial no está completa.

<a id="2026-11-27--m4のblobrecipe復元"></a>
## 2026-11-27 — Recuperación de M4 BlobRecipe

- Figura 5.4.0 Eficiente Exchange §8 y el esquema de acuerdo con, leer BlobRecipe independiente en ambos SDK y unir la copia local completa y literal. Sólo se devuelve si el SHA-256 es compatible.
- Se han realizado 14 pruebas de ejecución de fuentes en Node 24.19.0. Se confirmó el éxito de la recuperación, la falta de entrada, la modificación, el límite superior y la desacuerda final de los dijetos. No se realizó la prueba oficial de tipo TypeScript y la ejecución de Python.
- A continuación, se trata de la etiqueta original de BoundProposal y el examen de embellones y los resultados de la receta con el almacén. La entrega oficial no está completa.

<a id="2026-11-27--m4のfragment値検証と直接素材依存"></a>
## 2026-11-27 — M4 Valor de Fragmento y dependencia directa de activos

- 5.4.0 Eficiente Exchange § 7, comparó los valores de respuesta en ambos SDK con los documentos locales que se corresponden y distinguía entre no proporcionados, incompatibles y coherentes. En el caso de los activos que se encuentran en la lista de los activos que se encuentran en la lista de los activos que se encuentran en la lista. El cierre provisional no se realiza.
- Se han realizado 13 pruebas de ejecución de fuentes en Node 24.19.0. Detectado el caso de cambios en los valores, los activos no obtenidos se describen directamente como dependencias. No se realizó la prueba oficial de tipo de edificación y el ejecución de Python.
- A continuación, se procederá a la prueba de entrada y restauración de M4 BlobRecipe, ampliando gradualmente la lista de dependencias de Fragment. La entrega oficial no está completa.

<a id="2026-11-27--m4のfragment応答とcoreエンティティ照合"></a>
## 2026-11-27 — Respuesta de fragmentos M4 y unidad core.

- Seguir el esquema de fijación 5.4.0 docs/EFFICIENT_EXCHANGE.md §7 y el esquema correspondiente, en ambos SDK se unen los inventarios, documentos y selecciones de la respuesta Fragment para comprobar la repetición con el mayor de carga real. En la selección local se añadió un código de identificación de Core Track y Sección sin especificar a los propietarios.
- Se han realizado 13 pruebas de ejecución de fuente en Node 24.19.0 y se ha confirmado que las selecciones de seguimiento y las respuestas se han rechazado repetidamente. No se realizó la prueba oficial de TypeScript y Python.
- A continuación, comparamos los valores de recepción con los documentos fiables y tratamos la lista de dependencias de las referencias de recursos correspondientes. La entrega oficial no está completa.

<a id="2026-11-27--m4のfragment解決とtypescriptソース実行確認"></a>
## 2026-11-27 — Resolución de fragmentos de M4 y verificación de la fuente de tipografía

- De acuerdo con el esquema de fijación 5.4.0 docs/EFFICIENT_EXCHANGE.md §7, ambos SDK combinan los identificadores de inventario y documentos para generar valores de elección y razones de abandono por JSON Pointer. Aplicar el límite de UTF-8 bits y no reivindicar la integridad de la dependencia.
- Con Node 24.19.0, se han realizado 13 pruebas de tipografía y soluciones de módulo. Durante la verificación se modificó el revisión del test literal y la referencia de ciclo de SdkError. No se realizó el test de compilación. Los archivos de Python no están disponibles y los test de Python no se realizan.
- A continuación, se trata de la prueba de los envelopos de respuesta Fragment y la combinación de las referencias de la entidad core correspondiente. La entrega oficial no está completa.

<a id="2026-11-27--m4のfragmentrequest入力検査とblob共通データ接続"></a>
## 2026-11-27 — M4 FragmentRequest Input Test y Blob Conectar datos comunes

- De acuerdo con el esquema de fijación 5.4.0 docs/EFFICIENT_EXCHANGE.md §§6–7, ambos SDK examinaron la estructura de FragmentRequest para el stock fijo. Se conectaron los datos comunes de blob a las entradas de prueba existentes y se examinaron las diferencias de orden, repetición, ausencia, blob de aire y SHA-256 total.
- No se realizaron pruebas y pruebas de construcción. A continuación, se utilizan los depósitos fiables y JSON locales de acuerdo para resolver las opciones y reportar las razones por las que se han perdido. La entrega oficial no está completa.

<a id="2026-11-27--m4のローカルblob範囲応答"></a>
## 2026-11-27 — Respuesta de Rango de Blob Local M4

- De acuerdo con el docs/EFFICIENT_EXCHANGE.md §6 de 5.4.0 fijo, ambos SDK combinan un blob completo y generan una respuesta local que incluye sólo las zonas de solicitud. Añadió los datos de confirmación común de diferencias, repeticiones, ausencias, blobes vacíos y total SHA-256 incompatibilidad.
- No se realizaron pruebas y pruebas de construcción. A continuación, conectar los datos comunes a las entradas de prueba existentes y avanzar hacia la prueba de entrada de FragmentRequest. La entrega oficial no está completa.

<a id="2026-11-27--m4のblobチャンクのローカル組み立て"></a>
## 2026-11-27 — M4 de Blob Chancks.

- De acuerdo con los docs/EFFICIENT_EXCHANGE.md §6 de 5.4.0 fija, se han montado en ambos SDK los chancos de orden y se han añadido el proceso para confirmar el SHA-256 total entre la zona de repetición, la ausencia y la falta. Se puede establecer el límite máximo de número de chancos.
- No se realizaron pruebas y pruebas de construcción. A continuación, se trata de los datos de confirmación de transferencia de ambos SDK y la respuesta de rango desde el blob local. La entrega oficial no está completa.

<a id="2026-11-27--m4のblob要求とチャンク応答の検査"></a>
## 2026-11-27 — Examinar las demandas de blob de M4 y las respuestas de chank.

- De acuerdo con el esquema de fijación de 5.4.0 docs/EFFICIENT_EXCHANGE.md §6 y el esquema de respuesta, ambos SDK se unen con el rango de solicitud, la relación de respuesta, la longitud exacta de decodificación y el chanc SHA-256 . Si un único chánc cubre todo, se compara con el SHA-256 total.
- No se realizaron pruebas y pruebas de construcción. A continuación, se examinará la integridad de las zonas de repetición, el cumplimiento de todas las zonas y el SHA-256 total después de la configuración. La entrega oficial no está completa.

<a id="2026-11-27--m4の在庫応答の検査と共通データ"></a>
## 2026-11-27 — M4 y los datos comunes de la respuesta al stock

- Siga el esquema de respuesta de stock de 5.4.0 de docs/EFFICIENT_EXCHANGE.md §§2–5 y el esquema de respuesta de stock, examinar el embellop en ambos SDK y mantenerlo fuera del stock de cifrado. Los datos de confirmación comunes tratan la negativa a la discrepancia del origen, el estado de conformidad y los valores de lectura.
- No se realizaron pruebas y pruebas de construcción. A continuación, verás el diagrama de la extensión de BlobRequest y BlobChunk. La entrega oficial no está completa.

<a id="2026-11-27--m4の在庫バインディングのリソース側照合"></a>
## 2026-11-27 — M4 en el fondo de los residuos de la conexión.

- De acuerdo con las reglas originales de los docs/EFFICIENT_EXCHANGE.md §4 y docs/PACKAGE_AND_MIGRATION.md de fijación 5.4.0, comparar el tipo de recurso, la identidad y la propiedad de los documentos en ambos SDK con la declaración de activos. Los resultados de la línea de activos de activo se mantienen independientes.
- No se realizaron pruebas y pruebas de construcción. A continuación se trata de los datos de confirmación comunes de la respuesta en stock y el diagnóstico original y vinculante. La entrega oficial no está completa.

<a id="2026-11-27--m4のローカル在庫manifest原本照合"></a>
## 2026-11-27 — El M4 está en el almacén local de Manifest.

- De acuerdo con el esquema de fijación de 5.4.0 docs/EFFICIENT_EXCHANGE.md §4 y Manifest Binding, ambos SDK añadieron la conexión de identificadores sin miembros reales. El Manifest también comparará los valores de lectura y examinará las declaraciones de documentos y activos de la vinculación y las repeticiones clave.
- No se realizaron pruebas y pruebas de construcción. A continuación, se trata de un vínculo que utiliza la declaración de recursos de los documentos verificados. La entrega oficial no está completa.

<a id="2026-11-27--m4のboundinventory原本と宣言の照合"></a>
## 2026-11-27 — M4 de BoundInventory y la declaración.

- Se ha visto el esquema compatible con los docs/EFFICIENT_EXCHANGE.md de fija 5.4.0 §§3–4 y se ha comprobado la coherencia de los valores de lectura de base 64 bits de la Independent BoundInventory, SHA-256 en ambos SDKs. El Manifiesto y la Declaración de los miembros también se examinan.
- La posibilidad de acceso a los miembros reales, la conexión original y la dependencia nativa no se han implementado. No se realizaron pruebas y pruebas de construcción. A continuación se trata de los originales y miembros locales que ofrecen Manifest. La entrega oficial no está completa.

<a id="2026-11-27--m4のefficient-exchange在庫要求の入力検査"></a>
## 2026-11-27 — M4 Eficiente exchange Requisitos de entrada verificación

- Confixió 5.4.0 docs/EFFICIENT_EXCHANGE.md §§2·5, SDK_CONTRACT.md, Exchange y Common esquemas y agregó API para comprobar la estructura de inventoryRequest en ambos SDK para mantener el original. Las solicitudes y las solicitudes de envío no están sujetas.
- M3 se ha registrado un punto de verificación distinto. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la fusión de empleo de BoundInventory y el cierre de activos de Manifest. La entrega oficial no está completa.

<a id="2026-11-27--m3の最小ostfpと明示的な省略の共通確認用データ"></a>
## 2026-11-27 — M3 mínimo OSTFP y los datos comunes de confirmación de la ignorancia clara

- Ver las reglas de identificación del paquete de los docs/OSTF_LITE.md de 5.4.0 fijo §§9-10 y docs/PACKAGE_AND_MIGRATION.md, añadiendo datos comunes a ambos SDK que confirman el identificador original del archivo, el rechazo separado de Manifest y Score, la ignorancia de subtitulos y listas de idiomas explicados y el rechazo de elementos extraindicados.
- No se realizó el test de tipo CLI. A continuación, ordenar el rango de dirección M3 y los puntos de verificación y comenzar a comprobar las entradas de Exchange M4 de 5.4.0 fijo. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なlite逆変換とレポートの共通データ"></a>
## 2026-11-27 — Conversión de Lite estricta M3 y datos comunes del informe

- Se ha visto la definición de orientación de los perfiles de fijación 5.4.0 docs/OSTF_LITE.md §§9–10. El código de salida Lite estándar de Core independiente, el identificador de conversor y salida, los daños en el momento de la rechazo y los 64 límites superiores se han añadido datos que pueden ser verificados en las entradas de prueba existentes de ambos SDK.
- No se realizó el test de tipo CLI. A continuación, añade los datos comunes de la mínima OSTFP y el descuento de metadatos claros y examina el rango de lanzamiento diferente. La entrega oficial no está completa.

<a id="2026-11-27--m3のpython-lite変換cli"></a>
## 2026-11-27 — Convertir Python Lite en M3

- Se ha implementado Python CLI que llama la conversión de 5.4.0 Lite. Despliegue independiente Lite, conversión estricta de Core independiente, cualquier informe de conversión. Limitar el número de bajas y eventos, y los archivos de salida y los informes se crean exclusivamente nuevos.
- El TypeScript sigue siendo utilizado como biblioteca. No se realizó el test de tipo CLI. A continuación, se añaden los datos de confirmación común de ambos SDK de conversión y informe y se revisan las diferencias entre las normas de M3. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite共通確認用データと残作業"></a>
## 2026-11-27 — M3 Lite, datos de verificación y residuos comunes

- De acuerdo con las reglas de los docs/OSTF_LITE.md de fija 5.4.0 §§1, 3–5, se agregaron datos comunes de la letra numérica, Unicode, clave duplicada y límite de bajas de salida para que ambos SDK se descarguen desde las entradas de prueba existentes.
- No se realizaron pruebas y pruebas de construcción. Como trabajo de M3, el CLI local, la confirmación de compatibilidad de ambas direcciones y la confirmación del alcance de los informes de rechazo se registraron en el plan de desarrollo. A continuación se trata de los CLI que utilizan las API de conversión existentes. La entrega oficial no está completa.
