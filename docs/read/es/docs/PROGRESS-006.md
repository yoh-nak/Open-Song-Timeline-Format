<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-006.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-006.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-006.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-006.md)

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

[Todos los registros](PROGRESS.md) · 501–600

<a id="2026-11-28--候補renderの履歴検証cli"></a>
## 2026-11-28 — Certificación de la historia del candidato Render CLI

En ambos convertidores. `verify-candidate-render` Se añadió. Las entradas con Render de almacenamiento y ambas pruebas fueron reedicionadas de CLI a la versión candidata, confirmando que los resultados de reproducción del ZIP candidato y el historial de ambos CLI coincidieron. El manifiesto editado fue rechazado por ambos CLI en STALE_ARTIFACT. Esta vez el examen de CLI. El siguiente trabajo se llevará a cabo también en la distribución de CLI para la conversión y verificación del historial de los candidatos con Render de almacenamiento.

<a id="2026-11-28--候補ostfpへの変換を両配布cliに追加"></a>
## 2026-11-28 — Añadir la conversión de candidato a OSTFP a ambos distribuidos CLI

`ostf-convert migrate-candidate` Se añadió. Se instalaron en el npm y la rueda para convertir los diseños derivados del caso fija 04 y unir los informes, los bajos de salida y las no escritas de la fuente de salida existente. La opción de Render de almacenamiento se publicó en CLI, pero este test de distribución no incluye entrada con Render de almacenamiento. Los registros locales `artifacts/sdk-distribution-Oj3eSi/verification.json`y El siguiente proyecto permitirá que el CLI pueda gestionar la verificación de la historia del candidato Render.

<a id="2026-11-28--隔離配布版の候補validatorを検証"></a>
## 2026-11-28 — Verificar el candidato Validator de la versión de distribución aislada

Se ha instalado en npm para generar un candidato OSTFP de la ficha fija 04 y se ha confirmado que la versión, longitud y SHA-256 de la distribuida npm y el CLI de la rueda regresará con el mismo informe. Se confirmó el rechazo de la entrega de la ficha 5.4 al modo candidato y la aceptación en el modo normal. Los registros locales `artifacts/sdk-distribution-W5jJ4K/verification.json`y Esta vez se realizaron los exámenes de distribución de CLI y OSTF Tools y no se realizó la revisión de los exámenes de esquema. El siguiente proyecto permitirá que la conversión del paquete candidato sea manipulada por el CLI distribuido.

<a id="2026-11-28--両validator-cliから候補ostfpを検査"></a>
## 2026-11-28 — Testimiento de los OSTFP candidatos de ambos Validator CLI

`--candidate` Añadir y devolver el identificador de la versión y el resultado de los resultados del candidato Reader en formato JSON compartido. En el caso de la recepción de los candidatos 04 los dos informes de CLI coincidieron. También se confirmó que los casos fiables 5.4 fueron rechazados en las rutas de candidatura y aceptados en las rutas CLI existentes. El siguiente proyecto se añade el examen de candidato instalado y al examen de distribución de CLI.

<a id="2026-11-28--studio受入用の候補ostfpを生成"></a>
## 2026-11-28 — Crear un STFP para la admisión de los candidatos al estudio

Se ha instalado aislamiento de npm por Portable DSP ejemplo 04 para escribir y generar candidatos `expected.json` Se ha comprobado que el SHA-256 es compatible con el archivo real. Estudio `7e1dbd8` La división de recepción de Preview es de 1.0.0 a 1.2.0. No se ha realizado la recepción de los productos del candidato 2.0.0. El siguiente proyecto es la implementación y recepción de los caminos de producto que se tratan de la forma de candidato.

<a id="2026-11-28--配布検証に候補スキーマの識別情報を固定"></a>
## 2026-11-28 — Identificar el esquema de los candidatos para la verificación de distribución.

Se realizó el examen de distribución de separación y se confirmó que la longitud de los archivos de la banda de 16 candidatos coincidía con el SHA-256 antes del examen. Local de `artifacts/sdk-distribution-4tQCc9/verification.json` De NPM, Wheel, Proyecto 19 archivos y candidato 16 archivos reincorporados. El caso que cambió el candidato Core de la copia de la prueba con la misma longitud se negó a SHA-256 por desacuerdo. El siguiente proyecto coincide con la estructura de distribución de la versión oficial y las pruebas de la recepción del producto.

<a id="2026-11-28--配布版sdkで候補ostfpの適合試験"></a>
## 2026-11-28 — Examen de adecuación de los candidatos OSTFP en SDK distribuido

`check_sdk_distribution.mjs` Incluye los exámenes candidatos y instalar nuevos npm y ruedas en el ambiente de izolación en línea. Se realizaron 15 esquemas de candidatos, la transición de casos fiables 03 a 05 , el activo de los candidatos, las pruebas de inserción, las sesiones preparadas, la conformidad del proyecto y los exámenes existentes de CLI y OSTF Tools. Los registros locales `artifacts/sdk-distribution-Lw4uSX/verification.json`y El siguiente proyecto fijará la información de identificación del esquema candidato también en el registro de verificación de distribución.

<a id="2026-11-28--埋込証拠の改変拒否と保存renderとの併用"></a>
## 2026-11-28 — Rejeição de modificación de la prueba de entrada y combinación con Render de almacenamiento

Ambos los SDK rechazaron el ZIP candidato, que cambió el objeto de la prueba de generación y actualizó también SHA-256 de la descripción. En la transición del proyecto, combinado con dos tipos de evidencia y Render de conservación, se conservan los ZIP antiguos en un historial y los SHA-256 de ZIP candidato en ambos SDK. También se reanuda el registro de la historia. El siguiente proyecto se aplicará también a los exámenes de adecuación del candidato distribuido SDK.

<a id="2026-11-28--generationreproducibilityの埋込証拠を候補へ再発行"></a>
## 2026-11-28 — La generación y la reproductividad de la generación se presentan de nuevo.

Se añadió la serie de candidatos OSTF-Package-Evidence 0.1.0 a los registros, esquemas de candidatos y SDK. En el proyecto con ambas pruebas, se confirmó el mantenimiento de la vida completa del antiguo ZIP, que ambas pruebas apuntan a la imagen del mismo candidato Manifest, que Reproducibility es desconocido, y que ambos SDK se conformaron con la SHA-256 del candidato ZIP. Se han probado 15 placas. El siguiente proyecto es la verificación de los casos que combinan las pruebas modificadas del candidato y el Render de almacenamiento.

<a id="2026-11-28--準備済みdistributed-sessionを候補ostfpへ移行"></a>
## 2026-11-28 — Traslado de la sesión distribuida a la OSTFP.

La serie de candidatos se convirtió en la OSTF-Prepared-Distributed-Session 0.1.0 y implementó la transición y la re-codificación de los snapshots preparados en ambos SDK. Se cambió la diferencia de lenguaje derivada de la reescritura de los tokens numéricos de JSON y se eliminó en la edición de la gama de los tokens de versión. El esquema de los candidatos 14 se refería a los resultados de los candidatos, y el mismo candidato ZIP confirmó SHA-256 . El siguiente proyecto es la respuesta a las pruebas de integración de la generación y la reproducibilidad.

<a id="2026-11-28--保存renderの候補zipを草案履歴から検証"></a>
## 2026-11-28 — Conserva el candidato de Render ZIP de la historia del proyecto.

Abrieron el historial de los proyectos seleccionados en ambos SDK en un ZIP superior independiente, y reexecutaron la publicación y añadieron una API que corresponde al identificador ZIP completo del candidato. Se confirmó la coherencia de reproducción de ambos SDK, el límite superior del historial en TypeScript y el rechazo a los cambios de Manifest. El siguiente proyecto se adhiere a un contrato de documentos activos no confirmados.

<a id="2026-11-28--保存renderを候補ostfpへ明示的に再発行"></a>
## 2026-11-28 — Recuperar el Render de almacenamiento para los candidatos OSTFP de forma explícita

A ambos SDK se añade la redistribución de Render de almacenamiento. El proyecto original mantiene ZIP, vocal bits, historias existentes y se une a un nuevo Render y el resultado candidato. En la misma introducción del proyecto, los candidatos de ambos SDK ZIP SHA-256 coincidieron, y en el examen TypeScript se combinó el historial completo y el sonido. El siguiente proyecto es el camino para verificar la reedificación de la historia del candidato Reader.

<a id="2026-11-28--候補ostfpの移行対象と拒否ケースを検証"></a>
## 2026-11-28 — Verificar los casos de desacuerdo y desacuerdo de la OSTFP

Convertir el caso fijo 03.04.05 a través del proyecto de ambos SDK en la versión candidata, confirmando la coherencia SHA-256 del candidato ZIP y la conservación completa de los trabajos de la historia del activo. El proyecto ZIP, que tiene evidencias de la generación activa, se negó en ambos SDK. El rechazo a la entrada, incluido el Render de almacenamiento, se confirmó en el examen de Modelo de audio existente de TypeScript. El siguiente proyecto creará las reglas de transición y la verificación de los candidatos de Render de conservación.

<a id="2026-11-28--両sdkで草案ostfpを候補版に変換"></a>
## 2026-11-28 — Conversación de la versión de la OSTFP en una versión candidata.

Trasladó el caso fijo 04 al proyecto y confirmó que las conversiones de candidatos de ambos SDK devolverán el mismo identificador ZIP. Reinserir el ZIP candidato, mantener un bit completo de la historia original, activo y existente, así como la estructura actualizada de Manifest y Score. El siguiente proyecto extenderá el objeto de verificación de los roles no respetados, el rechazo del Render de conservación y la conversión de candidatos.

<a id="2026-11-28--両sdkで候補ostfpの読み込み"></a>
## 2026-11-28 — En ambos casos, el SDK de la OSTFP.

Los candidatos han añadido a los dos SDK un Public Reader que aborda Manifest 2.0.0 y Core 6.0.0. Reutilizar los ZIP existentes, la vinculación de recursos y el examen de historias y rechazar los papeles activos que no tienen un alcance de empleo determinado por los candidatos. Reconectó TypeScript, leía ZIP candidato con el mismo activo en ambos SDK y confirmó la conservación del activo y el original. La versión de la candidatura es la siguiente.

<a id="2026-11-28--両sdkの単体core候補変換"></a>
## 2026-11-28 — Conversión de candidatos core únicos de ambos SDK

Se ha añadido un API público y un API de prueba del candidato Core para convertir la versión del proyecto Core en el candidato 6.0.0. Utilice la conexión de bit completa con proyección 5.4 existente y re-transferencia para mantener fuera de los tokens de versión de entrada. Se ha confirmado la conformidad entre el diseño de TypeScript y el esquema candidato, la conservación original en el API público de Python, los bajos de salida y la re-codificación de los candidatos. El siguiente proyecto es la conversión de candidatos que mantienen los socios, activos y historias de OSTFP.

<a id="2026-11-28--候補ostfpのexpression素材束縛を検査"></a>
## 2026-11-28 — Examinar la vinculación de los activos expresivos de la OSTFP

El candidato agregó un activo de Expressión al ZIP, siguió el documento pasaporte, ID de recursos y ID de activo, que coincidió con la longitud del trabajo real y el SHA-256 . Se rechazó la modificación del activo de la misma longitud, el ID de recursos no existente y la vinculación a otros documentos. Se realizó la reanudación y el control de los 13 candidatos. Es un ejemplo dentro de la herramienta de prueba y la transferencia de la versión candidata de ambos SDK no se ha implementado. El siguiente proyecto implantará un procedimiento de transición común en el lado SDK, que reiniciará las entradas.

<a id="2026-11-28--候補ostfpのzip実バイトと参照を照合"></a>
## 2026-11-28 — Conocer el trabajo real de ZIP y la referencia de los candidatos OSTFP

Reproducir los esquemas de 13 candidatos y agregar el paso por parte de ZIP de TypeScript a la prueba de adecuación. Score y SHA-256 de tres documentos se confirmaron en real byte, y el ZIP correcto rechazó los hechos de documentos antiguos y los hechos de documentos actualizados. Las transferencias con SDK y activos publicos de la versión candidata no se han verificado. El siguiente proyecto se reúne con la vinculación y el camino de transición del paquete con activos.

<a id="2026-11-28--候補コンパニオンの文書本体を検査"></a>
## 2026-11-28 — Examinar los documentos del candidato.

Se añadió el documento de candidatura de Production, Expression y DSP a la prueba de conformidad. Calcular SHA-256 de los bajos JSON de los candidatos y Production, y aceptar los ejemplos establecidos en el documento y Manifest, se confirmó que los tres documentos respectivamente rechazaron el pago de la versión fija y la versión del proyecto y la designación de los resultados del proyecto. No se ha verificado la lectura y el escrito de las versiones de hash dentro de ZIP y de ambos SDK. El siguiente proyecto almacenará estos ejemplos en el OSTFP real y añadirá los exámenes de modificación.

<a id="2026-11-28--候補coreとmanifestの受理拒否例"></a>
## 2026-11-28 — Acogida y rechazo de Core y Manifest.

Crearon nuevos esquemas de 13 candidatos y se compilaron con herramientas de prueba reproducibles. Se confirmó la aceptación de los candidatos Core y Manifest, el nombramiento de las ediciones antiguas y del proyecto, la repetición de los papeles y el rechazo de los papeles no designados por los candidatos. Esta vez, en la prueba de estructura del esquema, no se realizó la verificación del significado de SDK y ZIP. El siguiente trabajo se llevará a cabo para probar la combinación de los resultados y los hechos de documentos después de la modificación en ZIP con activos y compañeros.

<a id="2026-11-28--m5再束縛対象の候補スキーマを生成"></a>
## 2026-11-28 — M5 recibe el esquema de candidato de reinicio.

Generar herramientas. `--candidate-rebind` Se añadió. El candidato compiló los esquemas 13 offline en AJV, y confirmó la versión de 3 roles y complementos arbitrarios designados por el Manifest. El proyecto de 18 esquemas también se ha reproducido y se ha superado la revisión de los registros. La operación SDK no se ha vuelto a realizar. El siguiente proyecto examinará los ejemplos de compatibilidad positiva del paquete candidato y la actualización de pin en el momento de la transición.

<a id="2026-11-28--再束縛するコンパニオンの版候補"></a>
## 2026-11-28 — La versión de la compañía que se refiere.

Production 0.8.0, Expression 1.1.0 y DSP 1.1.0 se registraron como candidatos para M5 y se conformaron con la versión 5.4, la serie de proyectos y el orden de vinculaciones actualizadas. Se han reproducido 18 esquemas y se han superado auditorios de registros, incluyendo 6 roles. Esta vez no se ha vuelto a operar el SDK. El siguiente proyecto refleja las diferencias estructurales establecidas en la producción de esquemas candidatos.

<a id="2026-11-28--coreとmanifestの正式版候補の版結合"></a>
## 2026-11-28 — La versión oficial de los candidatos de Core y Manifest.

D6-101 y los registros de transición registraron Core 6.0.0, OSTFP Manifest 2.0.0, y los resultados de Manifest 6.0.0. La auditoría de los registros examinó la conformidad con los objetivos estándares, la serie de proyectos y la designación de puntuaciones de Manifest. La modificación y la reexecución de I/O de SDK no están fuera de este rango. El siguiente proyecto refleja las diferencias de compatibilidad entre el candidato y la versión de cada compañero, y refleja la implementación de la transformación del candidato.

<a id="2026-11-28--m5で正式版候補に引き継ぐ移行試験"></a>
## 2026-11-28 — El examen de transición para la versión oficial de M5

En el plan de desarrollo, la transición de la ficha 5.4, la restauración original después de la edición y la proyección de la situación actual, la discreción de la versión y el papel, la transición del proyecto a la versión oficial. Se ha confirmado el caso de los exámenes SDK distribuidos existentes. Esta vez se ha realizado una actualización de los documentos estándar y un examen de diferencias y no se ha realizado ninguna reexecución de la SDK. El siguiente proyecto se adaptará al conjunto de cambios que se adoptarán y a cada versión escrita.

<a id="2026-11-28--配布sdkの適合試験を草案ワイヤ版と照合"></a>
## 2026-11-28 — El examen de adecuación del SDK se distribuye con la versión de cable.

Reconstruir y instalar npm y ruedas en línea, y llevar a cabo los ensayos de CLI distribuido, editado y de conformidad con el proyecto. El informe de verificación. `testedDraftWireVersions` Fue incorporado a la lista de proyectos. Se negó a cambiar la versión de los resultados de Manifest a 5.4.0 con copias de prueba, y los informes de la antigua forma continuaron siendo verificados. El siguiente proyecto es la combinación de la situación de contratación de M5 y el caso de transición necesario para la versión oficial del candidato. La verificación de la recepción del producto real permanece separada.

<a id="2026-11-28--配布目録にワイヤ版の組み合わせを記録"></a>
## 2026-11-28 — En el catálogo de distribución se registra la combinación de las versiones de cable.

En el catálogo de proyectos se publicó una combinación de las versiones Score de Core, OSTFP y Manifest y complementos arbitrarios. Los requisitos de los esquemas y SDK que se corresponden con la versión oficial de los candidatos se describen en el documento de distribución. Generó 18 esquemas en el nuevo directorio temporario, 6 roles, 19 archivos y 65 referencias de auditoría y resultados de catálogo. La revisión de SDK no está incluida en esta verificación. El siguiente proyecto se vincula a la versión de cable de los resultados de la prueba correspondiente de la distribución SDK.

<a id="2026-11-28--公式リポジトリ名に対応する公開スキーマid候補"></a>
## 2026-11-28 — Nombre oficial de los registros de los candidatos de esquema público.

Se registró el nombre de los candidatos espaciales con la versión del esquema público en el registro de transferencia. El catálogo del proyecto emite el ID del candidato y examina el conflicto con el ID de 5.4 fijo que heredará. En Ajv se registró su candidato sin conexión de red y compiló 18 esquemas para conformarse con las decisiones tradicionales de la norma y la norma.

Se realizó el examen de conformidad de los proyectos de auditoria y de ajv y SDK. La distribución de la URL no se ha verificado. El siguiente proyecto se adaptará a la combinación de las versiones de cable que serán candidatos a la contratación y a las condiciones de compatibilidad de la banda de distribución formal.

<a id="2026-11-28--正式リリース条件を成果物ごとに照合"></a>
## 2026-11-28 — Condiciones de entrega oficiales para cada resultado.

La actualidad de la política pública se ha actualizado desde el inicio del estreno. Los documentos fija 5.4, el proyecto 6.0, ambos SDK, la transición compatible, el estudio y el alojamiento de terceros, cada elemento de la distribución, incluye los términos que permanecen en la versión oficial y el alcance confirmado. Los archivos de npm, ruedas, catálogos y esquemas 19 almacenados se han verificado de nuevo con un control de identificación. Esta vez no se ha vuelto a operar el SDK.

El siguiente proyecto especificará las condiciones necesarias para el identificador público y las condiciones de empleo M5. La recepción de los productos por parte de la construcción se rastreará independientemente.

<a id="2026-11-28--保存済み配布検査の成果物を再照合"></a>
## 2026-11-28 — Recuerda los resultados de las pruebas distribuidas.

`tools/verify_sdk_distribution_artifacts.mjs` Se añadió. El directorio de distribución aislada de npm, ruedas, esquemas de diseño y todos los archivos registrados en el directorio se combinan con SHA-256; longitud. El proyecto anterior. `sdk-distribution-DrIJIV` Se confirmó 19 archivos y se modificó el esquema core con otra copia de prueba a la misma longitud, y Hash rechazó con discrepancia.

Esta vez se ha comprobado la identidad de los resultados. El siguiente proyecto corresponde a la versión de las distribuciones verificadas y el proyecto de especificaciones, en la lista de condiciones necesarias para la versión oficial.

<a id="2026-11-28--配布検査で同じスキーマの目録を保存"></a>
## 2026-11-28 — Conserva el mismo registro de esquemas en el test de distribución.

`check_sdk_distribution.mjs` Copia el esquema en la directora de pruebas y realiza un control SDK de generación y distribución de las copias. SHA-256 y la longitud de los catálogos generados es igual a los identificadores de npm y ruedas. `verification.json` y en el registro. Los identificadores de los 19 archivos registrados en el antiguo catálogo de copias de directorias coincidieron y solucionaron 65 referencias entre archivos.

El test de conformidad de los CLI, OSTF Tools y AJV y SDK distribuidos fue exitoso. También se ha confirmado la coherencia entre el identificador y la verificación JSON del catálogo. La acción se realiza fuera de la dirección. `artifacts/sdk-distribution-DrIJIV/`y El siguiente proyecto utilizará este registro de verificación para cumplir con el alcance de la verificación y las condiciones restantes de cada producto necesario para la publicación.

<a id="2026-11-28--配布版converterで移行操作を検証"></a>
## 2026-11-28 — Convertir la operación de transición con la versión distribuida.

NPM y Wheel se reconstruyeron en línea y se instalaron en el punto de separación, y se realizó la extracción de documentos de revisión de transición y la transición de historia de la generación con SDK distribuido. Completa coherencia de los documentos anteriores, no escrito de la fuente de salida existente, y el caso fijo 12 confirmó la recuperación de ZIP original. También se han superado los exámenes de conformidad existentes de la distribución CLI, la OSTF Tools y el examen de conformidad de los proyectos de AJV y SDK.

`artifacts/sdk-distribution-6qxHAS/` Identificar los resultados de las pruebas y la distribución. `verification.json`El mismo sistema de auditoría independiente. `schema-audit.json` Lo conservó. El siguiente proyecto incluirá la salida simultánea del catálogo de esquemas en el examen de distribución y se adaptará a las condiciones restantes de la versión oficial de cada resultado.

<a id="2026-11-28--generation履歴移行を両converter-cliへ接続"></a>
## 2026-11-28 — Conectar la transición de historia de la generación a ambos Converter CLI

`plan-migration` y `migrate-draft` en `--archive-generation PATH` Se añadió. En el caso fijo 12, se confirmaron reservas sin especificación explícita, el plan y la transición en el momento de la designación, y el rechazo repetitivo de la misma designación. A excepción de los documentos de generación activos después de la transición, ambos CLI `restore-source` El ZIP está totalmente de acuerdo.

Se realizó el examen de conformidad de los proyectos de Ajv y SDK y el examen CLI. El siguiente trabajo reconstruirá la distribución local y reexecutará las operaciones CLI añadidas de la distribución.

<a id="2026-11-28--converter-cliから移行レビュー文書を抽出"></a>
## 2026-11-28 — Extracto de documentos de revisión de transición de Converter CLI

Converter en TypeScript y Python. `extract-migration-review` Se añadió. Sólo escribe los documentos antiguos del pasaporte de miembro especificado en un nuevo archivo y devuelve el identificador de los documentos de diagnóstico y ZIP antiguos en JSON. En los ensayos comunes, se confirmó el informe de ambos CLI, el trabajo de salida, el rechazo de los pases fuera del objeto y la no escritura de las fuentes de salida existentes.

Se realizó el examen de conformidad y CLI de los diseños de Ajv y SDK. El siguiente proyecto es la reexecución de los test de distribución local, incluyendo nuevas extracciones, y la conexión CLI de la opción de transición de historia de la generación.

<a id="2026-11-28--移行前の確認対象を元バイトのまま抽出"></a>
## 2026-11-28 — La confirmación de los objetos antes de la transición.

Añadió API de extracción del ex compañero que requiere una revisión limitada de reiniciación a ambos SDK. Además de los bits completos y los identificadores del ZIP original, los pasaportes, diagnósticos, documentos completos y los identificadores de los objetos se devuelven. En el caso de extensiones desconocidas de Production, Expression y DSP, se comprobó que coincidió completamente con los documentos sujetos y se negó a excluir el límite superior de la extracción con una designación inferior a un byte.

Se realizó un examen de conformidad de los proyectos de TypeScript Building, AJV y SDK. El siguiente proyecto permitirá que la extracción de los materiales de revisión sea utilizada también por el CLI para el desarrollo.

<a id="2026-11-28--空の拡張欄を含むexpressiondspの往復移行"></a>
## 2026-11-28 — Transferencia de DSP y expresión con extensiones vacías.

Expresión y portátil DSP, gráficos de documentos y DSP `extensions` Si el objeto es vacío, tanto el SDK como el proyecto de esquema se aceptarán. Los ejemplos derivados de los ejemplos fiables 03 y 05 se trasladaron al proyecto y regresaron a 5.4 para conformar el trabajo del documento objeto. Las extensiones no vacías desconocidas se mantienen en un examen previo.

Se realizó un control de conformidad de los proyectos de TypeScript Building y AJV SDK. En caso de expansión desconocida, se ajusta el rango de respuesta de la ruta que se puede almacenar y extraer sin vinculación.

<a id="2026-11-28--固定版コンパニオンの未知拡張と移行診断を検証"></a>
## 2026-11-28 — Verificar la expansión desconocida y el diagnóstico de transición de la versión fija del compañero

Desde el caso fijo 03.05 se creó un paquete que añadió extensiones desconocidas a Production 0.7.0, Expression 1.0.0 y Portable DSP 1.0.0 cada uno. El esquema de versión fija y el lector aceptaron los documentos, y el examen previo de la transición del proyecto se conservó para mostrar el paso objeto. Ambos SDK mantuvieron el bit completo de los documentos, incluyendo el ZIP original y la extensión, y se aseguró que también rechazó la transferencia real.

La Iglesia y la Iglesia realizaron el control de conformidad de los proyectos de la Iglesia. El siguiente proyecto examinará las condiciones que permiten el mantenimiento o la reconfiguración si se puede resolver la dependencia de la expansión explicada.

<a id="2026-11-28--草案コンパニオンの継承元と移行方式を版台帳へ記録"></a>
## 2026-11-28 — La herencia y la transferencia del proyecto se registran en el libro de la edición.

Todos los 6 roles activos se adaptan a la serie, versión y esquema de 5.4 fija, y se introducen en la lista de los modos de transición del proyecto. Producción, Expresión y DSP se restringieron, distribuidos se prepararon para la creación de nuevos snapshots, Generation y Reproducibility se registraron como el mantenimiento del historial y la creación de nuevas pruebas. El número oficial de la versión no está confirmado.

Generó un conjunto de proyectos y revisó las referencias entre una serie de versiones fiestas y esquemas, seis roles, 19 archivos y 65 archivos. Esta modificación se aplica a los registros y las herramientas de verificación, y la operación SDK no se vuelve a funcionar. El siguiente proyecto se adaptará a la forma en que los documentos 5.4 válidos que se rechazan con un reembolso limitado, se conservan y se leen en una nueva versión.

<a id="2026-11-28--全6役割でコンパニオン本体の版を検証"></a>
## 2026-11-28 — Verificar todas las versiones de la compañía con 6 roles.

Modificó sólo las versiones de los consoles de documentos de los ejemplos válidos de cada papel y actualizó el hash de documentos manteniendo la versión de Manifest. Se ha comprobado que Ajv y ambos SDK se rechazaron. En el Reader, la prueba de producción y reproductividad incorporada es una diagnóstico estructural para distinguir las diferencias entre la serie y la versión de la base, y los elementos de la prueba correspondiente se distinguen de los diagnósticos de los casos antiguos.

Se realizó un examen de compatibilidad entre el diseño de TypeScript Building, AJV y SDK, 58 TipScript y 47 Python. El siguiente proyecto se adaptará al alcance de los documentos y SDK que corresponden con la versión oficial.

<a id="2026-11-28--固定版草案未発行版の版結合を検証"></a>
## 2026-11-28 — Verificar la versión fija, el proyecto y la versión no publicada.

Desde el mismo mínimo de puntuación, se creó una combinación correcta de versión fija y proyecto, un mezcla de Manifest y Escorpión de puntuación, un mezcla de puntuación y entidades miembros, y siete ZIP utilizando una versión no publicada. La versión fija de ambos SDK Reader y el Proyecto Reader sólo aceptaron los casos correspondientes, manteniendo el ZIP original y rechazando el resto como una desacuerda de la versión.

La evaluación de la conformidad de los proyectos del SDK se realizó por el Ajv. Este examen tiene como finalidad distinguir las versiones y la compatibilidad de las versiones oficiales o los identificadores públicos no están confirmados. A continuación, se ordenan individualmente las condiciones en que cada compañero de candidato formal heredará el significado de la versión fija.

<a id="2026-11-28--スキーマ識別子の切替をオフラインで検証"></a>
## 2026-11-28 — Verificar el cambio de identificador de esquema en offline

6.0 Se atribuyó el ID absoluto para la verificación a la copia del esquema del proyecto. Se resolvió la referencia a un archivo distinto de la propuesta a un ID de verificación o fija 5.4 ID existente, y el esquema heredario se registró sin cambios. Compilamos 18 archivos con Ajv para comprobar que los test de estructura de los casos actuales y los casos no actuales están de acuerdo con el bandel original.

Se realizó el examen de conformidad de los proyectos de Ajv y SDK. El cambio de ID está sujeto a un examen estructural de AJV y no se ha verificado el cambio en la versión de cable. A continuación, la conexión de versiones y el espacio de nombre de cada serie que se publicará se ajustan a las condiciones de compatibilidad con 5.4 fijo.

<a id="2026-11-28--草案スキーマの参照先を配布目録で検査"></a>
## 2026-11-28 — El diseño de los esquemas de referencia se examina en el catálogo de distribución.

Los generadores y los registros de auditoría utilizaron la misma solución de referencia. De la banda generada, se introducen los archivos de referencia, líneas de referencia y archivos de referencia y se conectan con el JSON Pointer dentro del mismo archivo. Se han encontrado 65 referencias a otros archivos, y los ejemplos que sustituyeron las referencias al historial de Manifest a un indicador que no existe fueron rechazados en la revisión.

La producción de bandas y la revisión de registros han logrado éxito. No se ha añadido ninguna verificación de ejecución de SDK a este proyecto. En el caso de que se traslada a un identificador público, los candidatos de referencia antes de presentarse utilizan este catálogo.

<a id="2026-11-28--草案の役割とスキーマファイル名を台帳で照合"></a>
## 2026-11-28 — El nombre de los archivos y el nombre de los archivos en la lista.

Los nombres de los archivos de los seis roles se registraron en el registro de transferencia y se les permitió referirse desde la revisión de construcción y la verificación de conformidad. En el catálogo del proyecto se extienden los papeles, series, versiones y nombres de archivos. Los snapshots y los eventos de la sesión distribuida son archivos separados, y la generación y la reproductividad se refiere a un esquema de pruebas común.

Los 18 esquemas generados y los 19 archivos de licencia coincidieron completamente con los bandos anteriores, y el control del registro y la verificación de la conformidad de los proyectos de AJV y SDK fueron exitosos. La información pública de los esquemas no se ha decidido. El siguiente proyecto confirmará los identificadores y las referencias que deben actualizar en el momento de la promoción al candidato oficial del catálogo de proyectos.

<a id="2026-11-28--草案manifestの重複役割を読込時に診断"></a>
## 2026-11-28 — Diagnóstico del papel de reproducción del Manifest durante la lectura

El proyecto de TypeScript y Python, OSTFP Reader, examina las repeticiones de los papeles activos de Manifest antes de interpretar el contenido del compañero. Declaró a dos miembros con diferentes ID y pases sobre todos los seis papeles, y confirmó que ambos SDK volverán el mismo diagnóstico, incluyendo el nombre de papel. Las reglas de lectura 5.4 permanecen como siempre.

El test de compatibilidad de los proyectos de TypeScript Build y AJV SDK se ha realizado con éxito. El siguiente proyecto coincidirá con la integridad de los nombres de la versión del compañero y de los nombres de archivo que permanecen en el candidato a la contratación de la versión pública.

<a id="2026-11-28--草案manifestの全6役割を版系列件数で照合"></a>
## 2026-11-28 — Los seis papeles del Manifest se incluyen en la edición, serie y número.

El registro de pruebas se compone de los rastros de todos los seis roles, aceptó la estructura de la combinación correcta en AJV y confirmó que rechazó diferentes versiones, series y roles reproducidos. Leía el ZIP completo, incluyendo versiones diferentes en ambos SDK y también confirmó la devolución del diagnóstico Manifest en todo el papel.

Se realizó el control de la conformidad de los esquemas y SDK del proyecto. Este test está sujeto a la combinación de las versiones y las versiones, y el identificador de la versión de prueba se utiliza continuamente. El siguiente proyecto verifica la repetición de los mismos roles con la misma realidad en ambos SDK.

<a id="2026-11-28--配布sdkでostf-tools編集試験を実行"></a>
## 2026-11-28 — Examinar la edición de OSTF Tools con SDK distribuido

A la prueba de distribución local se añadió un proyecto para llevar a cabo un examen común de OSTF Tools en npm y wheel instalados en el punto de separación. El posterior clip de dependencia se ha rechazado la redacción de una vez por el conflicto, se ha mantenido la extensión core, se ha probado la redistribución de la producción de la redistribución de SDK. Se han desarrollado 13 tipos de TypeScript y 11 tipos de Python. Se añade el procedimiento de distribución a la guía SDK.

El siguiente proyecto es la recepción de los productos de host de OSTF Tools y la incorporación de elementos no confirmados para la formalización del esquema del proyecto.

<a id="2026-11-28--一括ベロシティ編集の拡張依存衝突を検証"></a>
## 2026-11-28 — Verificar el conflicto de dependencia de la velocidad de la edición.

Se añade un ejemplo de 5.4 que depende de la extensión válida sólo en la nota de edición de los clip posteriores de dos clips. La edición del primer clip solo fue exitosa y el procesamiento de un solo se negó a devolver los puntos de extensión en la API Core y OSTFP de ambos SDK. OSTFP re-codificó los bajos de entrada para asegurar que el Score y el activo local coinciden completamente.

Se han realizado 13 pruebas de herramientas TypeScript y 11 pruebas de herramientas Python. El objeto está creado por un SDK candidato y no se ha verificado el reemplazo de archivos de los anfitriones del producto. A continuación, el SDK distribuido incluye el mismo diagnóstico de edición y refleja la revisión de lanzamiento.

<a id="2026-11-28--comp出力の編集でcore拡張の依存を検証"></a>
## 2026-11-28 — Comprobar la dependencia de la extensión core en la edición de la salida de Comp

En la ruta de cambio de velocity de la salida de comp seleccionado de Core 5.4, las expansión que dependen de la nota de salida requieren una revisión, y las expansión que dependen sólo de la nota de la nota de Take anterior que se indica por Note Link se mantienen en unidades bits en ambos SDK. Se ha actualizado el Proyecto de Estándar y el alcance de respuesta SDK.

Se han realizado 13 pruebas de herramientas en TypeScript y 11 pruebas de herramientas en Python. El examen de Comp está dirigido a un solo core. A continuación, se verifique que el resultado no vuelve cuando hay un conflicto de dependencia en parte en la edición en la que la salida se divide en varios clips.

<a id="2026-11-28--拡張保持とproduction再束縛を同時に検証"></a>
## 2026-11-28 — Conservación de la extensión y revisión de la producción al mismo tiempo

El Manifest 1.4.0 OSTFP, que incluye la extensión de Core 5.4.0, combina el itinerario de Production Session 0.7.0, la automatización del mixer y la vinculación del activo. En la recopilación después de la división de notas, se comprobó la total coherencia entre los hashes de puntuación y producción, la edición única y el mismo puntuación, los bajos de producción fuera de los hashes de puntuación y los activos vinculados.

Se han realizado 13 pruebas de herramientas en TypeScript y 11 pruebas de herramientas en Python. Los exámenes están destinados a la distribución y conservación limitadas, y la reproducción no se realiza. A continuación, comparamos la confirmar la dependencia de la edición a la Comp empleada o otras operaciones de cambio de ID.

<a id="2026-11-28--拡張付きostfpのnote分割と再読込を検証"></a>
## 2026-11-28 — Verificar la división de notas y la recopilación de los OSTFP ampliados

En los ejemplos de Fixed Core 5.4.0 y Manifest 1.4.0, la OSTFP, dependiente de la extensión a la nota dividida, fue rechazada con el punter objetivo. El OSTFP, con una dependencia de extensión en una nota independiente, se re-leva después de la almacenamiento, la edición individual y los bajos de puntuación coinciden, y el activo del mismo está totalmente de acuerdo. Se ha actualizado el proyecto de normas y el ámbito de verificación.

Se han realizado 13 pruebas de herramientas en TypeScript y 11 pruebas de herramientas en Python. El paquete de prueba no incluye documentos de producción. El siguiente proyecto es la combinación de la expansión y la re-conectación de la producción al mismo tiempo, y la combinación de otras rutas de cambio de ID.

<a id="2026-11-28--core拡張の依存確認をnote分割へ適用"></a>
## 2026-11-28 — Aplicar la confirmación de dependencia de la extensión core a la división de notas

Los dos SDK utilizan la misma confirmación de dependencia para cambiar y dividir directamente la velocidad de la nota. Incluso si se deja el ID de notas antiguo en la primera pieza con una división fija de 5.4, la extensión válida que depende de la notas antiguas requiere una revisión. La extensión que dependió de otras notas mantuvo los bajos originales, incluidos los vacíos y las cifras. Actualizado el proyecto de normas y las referencias API.

Se han realizado 13 pruebas de herramientas y 13 pruebas de herramientas de TypeScript y 11 pruebas de herramientas de Python. Los casos de verificación directa de la división de OSTFP ampliada y las aplicaciones a los cambios de ID fuera de la división permanecerán.

<a id="2026-11-28--局所参照を持つcore拡張とベロシティ編集を照合"></a>
## 2026-11-28 — Compatible con la extensión core y la edición de velocity con referencia local.

En la edición directa de los dos SDK, el Clip resuelve las referencias locales de la extensión actualmente válida con el tipo ID. Los cambios Notas y las referencias de Clip Track que pertenecen requieren una revisión, y la extensión de Notas sin relación que puede ser solucionada por un solo propósito mantiene el antiguo bit. También se ha confirmado el rechazo de la referencia no resuelta. Otros tipos de referencias que no pueden determinar el alcance de los efectos fueron objeto de revisión.

Se han realizado 11 pruebas de herramientas de Python y un proyecto de TypeScript. Actualizado el proyecto de normas y las referencias API. A continuación, verifique si se puede aplicar la misma protección de referencia en el modo en que se modifican los IDs y pertenencias, como la división de notas.

<a id="2026-11-28--文書全体に依存するcore拡張の編集前確認"></a>
## 2026-11-28 — Confirmado antes de la edición de la extensión core dependiendo de todo el documento

En ambos SDK Direct Clip velocity Writer, el documento actual está en vigor y rechaza la modificación de los valores de los Scores con una extensión de dependencia total y devolve el objeto JSON Pointer. También se han comprobado los casos existentes de rechazo en la entrada de los proyectos 5.4 y 6.0 fija, y se han confirmado los casos existentes que mantienen una extensión no verificada sin dependencia. Actualizado el proyecto de normas y la referencia SDK.

Se han desarrollado 58 edificaciones de TypeScript y 47 de Python. El siguiente `scope: objects` Utilizando las referencias locales para distinguir la edición afectada y la edición independiente.

<a id="2026-11-28--限定編集を挟んだ未知core拡張の保持を検証"></a>
## 2026-11-28 — Verificar la conservación de la extensión Core desconocida en la edición limitada.

El estado `unverified`La dependencia es `none` En un ejemplo común, incluida la extensión desconocida, se pasó de 5.4 Core a Trial Core y se editó la velocity de la nota de opción para volver a 5.4. Compatible con los resultados esperados, el escape, la etiqueta de índice y el vacío en la extensión se mantienen. En el proyecto de normas se establece el alcance de esta verificación.

Se han realizado 11 pruebas de herramientas y un objeto de TypeScript. Para las expansión desconocidas que declaran la dependencia actual, las condiciones que pueden mantener el estado antes después de la edición se verifican por separado.

<a id="2026-11-28--固定54からの継承と60草案の境界を照合"></a>
## 2026-11-28 — La herencia de la fija 5.4 y los límites del proyecto 6.0.

En la serie 19 de los registros de conformidad se registraron las diferencias entre los esquemas heredados, las diferencias de prueba, las pruebas de historias y pruebas, y las versiones fixas. En la revisión se examinan las carencias de la serie y los referencias a este texto. En los documentos de Skymandle se describe el significado de la distinción.

`check_conformance_inventory.mjs` Se han verificado 19 series, 89 miembros estándar y 19 archivos de bandas de proyecto. No se ha añadido ninguna prueba de SDK en este proyecto. A continuación, se adoptará una decisión de toma individual y se cumplirán las condiciones del lector y la redacción que pueden mantener las expansión y los resultados existentes.

<a id="2026-11-28--草案スキーマ配布物の版とバイト識別を監査"></a>
## 2026-11-28 — Revisión de la versión del proyecto de esquema de distribución y identificación de empleo

La herramienta de auditoría permitió la salida de los identificadores de archivos del directorio de producción. Copiar el esquema fijo y la licencia con el trabajo original para comprobar que el proyecto no ha declarado un ID público. 18 esquemas y licencias que han logrado y la modificación de licencia se ha rechazado. Se describe el uso del proyecto de normas. El siguiente proyecto explicará las fronteras de los capítulos que serán heredados y sustituidos antes de determinar el identificador oficial.

<a id="2026-11-28--ローカル配布npmでgeneration履歴サンプルを検証"></a>
## 2026-11-28 — Verificar las muestras de historia de la generación en el npm de distribución local

`check_sdk_distribution.mjs` Executar el muestreo existente de la entrada de npm que recientemente se ha envasado e instalado para verificar 1 cambio y el paso de informe de la expresión. Conservar la salida en JSON de la prueba de distribución. Comparado con los resultados de la ejecución del árbol de desarrollo y coincidió, incluido el identificador de solicitudes y candidatos.

Construcción local npm y Python ruedas en línea, instalado CLI y el diseño esquema de la prueba de conformidad fue exitosa. En la ejecución habitual no pudo acceder a los metadatos de setuptools en el entorno de Python existente, por lo que la prueba de embalaje fue reexaminada en la ejecución permitida. El siguiente proyecto es la combinación de las condiciones restantes del esquema formal y el alcance de recepción de los productos reales de Studio.

<a id="2026-11-28--generation履歴から候補を作る実行例を追加"></a>
## 2026-11-28 — Añadir ejemplos de ejecución para crear candidatos desde el historial de la generación

`examples/sdk/generation_from_history.mjs` Recuperar completamente el 5.4 caso 12 de su historial y crear un nuevo Contexto y solicitudes para verificar los cambios de una nota manual como candidato. Los objetos pre-confirmados, la conexión de los identificadores y el historial explicado del antiguo informe de Expresión se pueden ver desde la referencia API.

Executado en Node, se confirmó que se emitió una nota de cambio, pasaporte de documento de expresión almacenado en el historial, solicitud y identificador del candidato. Se trata de la preparación y verificación de los candidatos. El siguiente trabajo confirma que el mismo caso puede ser executado desde el SDK distribuido, y el resto de las condiciones de conformidad de 6.0.

<a id="2026-11-28--generation履歴から新しい要求を発行する経路を検証"></a>
## 2026-11-28 — Verificar los caminos para emitir nuevas solicitudes desde el historial de la generación

Conservó el historial de los ejemplos fiables 12 y luego restauró, y creó nuevas demandas para los resultados que trasladaron el potencial de salida candidato existente en el Contexto. En ambos SDK, se ha comprobado la total coherencia del antiguo ZIP, el historial de los candidatos y el identificador objeto de las nuevas solicitudes. El proyecto de normas y el procedimiento de referencia API.

Todos los 58 tipos de TypeScript y todos los 47 Python han logrado. No se realizan nuevos procesamientos de producción ni reediciones de resultados. También se ha logrado la realización y el cumplimiento de los exámenes existentes. A continuación, permita que este viaje se realice como un ejemplo de uso independiente de SDK.

<a id="2026-11-28--固定54のgenerationを保持して草案へ移行"></a>
## 2026-11-28 — Mantener la generación 5.4 estable y pasar al proyecto.

A la API de transición de TypeScript y Python se añadió una opción para guardar el paseo de documento de generación de Manifest en su historial. Compartir las rutas de almacenamiento de reproducción existentes y mantener los activos compartidos con los documentos activos. Se han presentado ejemplos fiables en el Proyecto de Normas y en la referencia API.

Con la verificación de la conformidad de los proyectos de la construcción de TypeScript y AJV y SDK, se trasladó el caso fijo 10, 12 para restaurar completamente el ZIP anterior y también se confirmó la ruta existente del caso 09. No se ha verificado la redistribución de las pruebas activas y la recepción de los productos Studio. A continuación, se verifica la reedición y la conformidad de los requisitos de la generación para el paquete de conservación de historias.

<a id="2026-11-28--固定54の再現性生成例で移行境界を検証"></a>
## 2026-11-28 — 5.4 Reproductividad y generación de los ejemplos para verificar el límite de transición.

Se añadió el caso fijo 09, 10 y 12 al examen previo de transición de ambos SDK. En la transición normal se reportó el paso de los documentos sujetos y se aseguró de que el ZIP original se mantiene completamente. El ejemplo 09 se trasladó con un archivo de historias claros y confirmó que el documento activo no tiene la Reproducibilidad antigua y puede restaurar completamente el ZIP antiguo. Se incluyen los ejemplos de uso en el Proyecto de Normas y en la Tabla de Respuesta SDK.

`tools/check_native_draft_schemas.mjs` Fue realizado en ambos SDK. La revisión activa de las pruebas de generación y la recepción de los productos de Studio no se han verificado. A continuación, las condiciones de conversión de las pruebas de la generación se ajustan al formato de la prueba del proyecto y a las API de la generación existente.

<a id="2026-11-28--studio向けostfp受入用データを生成"></a>
## 2026-11-28 — Generar datos de recepción de OSTFP para el estudio

La versión de almacenamiento de la función de descarga de Studio, las condiciones de los activos externos y los límites de tamaño se han especificado en el guía de coordenadas, en línea con SDK. Se añadió un ejemplo que genera tres archivos y valores de expectativas de la versión original, el proyecto 6.0 y la proyección 5.4. La identificación de la fuente de la Production atrae la vinculación de los activos alternativos y se ajusta a la longitud de los activos SHA-256 dentro del ZIP.

Executó el ejemplo de generación y recargar tres archivos de Python para asegurarse de que la lista de TypeScript coincide con la Región alternativa almacenada. La recepción y la reproducción del estudio no se realizaron. A continuación, al registrar los resultados de la descarga del producto en el edificio objeto de Studio, se añaden datos de conformidad de la compatibilidad y la transición no verificadas en la parte estándar.

<a id="2026-11-28--ホスト向け一覧に外部素材の宣言を追加"></a>
## 2026-11-28 — Añadir una declaración de activos externos a la lista de hosts

La declaración de activos externos de Manifest 1.4.0 está disponible con API de listas de SDK de TypeScript y Python. La URI se trata de información dedicada a la lectura. Los ID externos no resoltos y los recursos no vinculados en el documento se devuelven individualmente. Actualizamos los límites de lectura del proyecto y los procedimientos para el estudio.

El tipo TypeScript, con todos los 58 proyectos y Python, con todos los 47 éxitos. 5.4 confirmó la lista de las declaraciones exteriores de alerta y los recursos DSP no vinculados en el examen derivado. No se verifica la descarga y reproducción de los productos reales de Studio. El siguiente trabajo se realizará para crear una tabla de respuestas de la versión almacenada que puede ser aceptada en SDK y para conectarla con el examen de recepción del producto que utilizó un ejemplo fijo.

<a id="2026-11-28--studio向けのostfp版素材束縛一覧"></a>
## 2026-11-28 — Estudio de la versión OSTFP de los activos.

A TypeScript y Python se añadió un API que obtuvo el identificador ZIP original, la versión almacenada de los documentos anexados a Manifest Score y la vinculación de activos de la OSTFP probada. Las claves de vinculación son los pases de documentos, los tipos de recursos y los ID de recursos, que permiten verificar cada elemento de no vinculación, no solución externa y necesariamente ininterrupto. Se utilizan las expresiones existentes del Manifiesto. Exemplos de uso en el estudio de coordenadas.

Con el TypeScript Building. `check_native_draft_schemas.mjs` Se ha logrado. Los ZIP de proyección para el Manifest 1.4.0 se han probado en ambos SDKs, la lista de salida coincide y se ha asegurado que el nuevo sonido de Production y el viejo sonido de DSP se resuelven en el activo correcto. El siguiente proyecto incluye un ejemplo de lista, que incluye referencias no vinculadas y externas, y la verificación de las condiciones de aceptación del Manifest 1.4.0 de la parte del estudio. No se verifica la descarga y reproducción de los productos reales de Studio.

<a id="2026-11-28--フォールバック置換の54投影とstudio読込条件を照合"></a>
## 2026-11-28 — 5.4 Proyección de reemplazo de follas y condiciones de descarga de estudio.

Los dos SDK sustituidos proyectaron la OSTFP de prueba a 5.4 y confirmaron Manifest 1.4.0, Production 0.7.0 y Portable DSP 1.0.0. Después de la recopilación, la fuente original fue mutada, el nuevo sonido de retención se encargó de la zona objeto y el viejo sonido pudo obtener el mismo bito como prueba. Python también ha recopilado el ZIP proyectado por TypeScript.

check_native_draft_schemas.mjs logró su éxito en AJV y SDK, así como en el registro de la compatibilidad. Los estudios referidos src/ui/OstfpPreview.cpp se aceptan hasta Manifest 1.2.0. La actual descarga del producto 1.4.0 no ha sido verificada y se requiere que la ruta de recepción de Studio sea respaldada. El siguiente proyecto organizará las condiciones de versión y referencia de compatibilidad para Studio, eliminando paralelamente el rango de compatibilidad no verificado de la parte SDK.


<a id="2026-11-28--インストール済み配布sdkでフォールバック確定を検証"></a>
## 2026-11-28 — Verificar la verificación de los seguimientos con SDK distribuido instalado

Para la prueba de distribución se puede especificar el esquema de prueba generado y AJV. Instalar el npm y la rueda en el punto de izolación, cargar el npm y el adaptador SQLite de Tipescrp, y Python explicó cómo instalarlo en el modo de izolación. Se confirmó la repetición paralela de los seguidores, la competencia con un ID diferente, el rechazo de los candidatos diferentes con el mismo ID, la total coherencia de los ZIP almacenados en ambos SDK distribuidos.

Node 24.19.0, TypeScript 5.9.3, Python 3.13.9, setuptools 77.0.3 y distribuciones locales y CLI, VST3 de prueba de Windows, y el esquema de prueba han sido probados con éxito. Los identificadores y los resultados de la prueba de las distribuciones se registraron en artifacts/sdk-distribution-2lQONY/verification.json fuera de Git control. El siguiente proyecto combina las opciones de proyección y reproducción compatibles 5.4 en la ruta de descarga de archivos existente de Studio. La restauración del estudio no se realizó.


<a id="2026-11-28--portable-dspフォールバック置換を原子的に確定"></a>
## 2026-11-28 — Portable DSP sustituye el reemplazo de foldas de forma atómica.

Conexión de los reemplazos de seguimiento al almacenamiento de Draft Adoption existente de ambos SDK. Verificar los candidatos derivados de la DSP PORTABLE FAST §13 y conservar el registro de confirmación con el ZIP del candidato después de la combinación del identificador original y la modificación previa al almacenamiento. Sólo uno de los requerimientos paralelos del mismo ID y candidato se almacenará y el otro devolverá el mismo registro. Se rechaza usar el mismo ID en un candidato distinto y si envía el antiguo original con un ID distinto, devolverá la competencia.

Los 58 edificios de TypeScript, los 47 de Python y los dos SDK, check_native_draft_schemas.mjs, han sido exitosos. En SQLite se ha confirmado la total coincidencia de los ZIP candidatos y 1 registro de recepción. El siguiente trabajo consiste en la reconstrucción de las distribuciones de reemplazo de follas y la recopilación de las opciones de reproducción que el anfitrión ha guardado en Studio. La función sonora del dispositivo no se ha verificado.


<a id="2026-11-28--portable-dspフォールバック置換の差分検証api"></a>
## 2026-11-28 — Portable DSP Replación de Foldback API de verificación de diferencias

En ambos SDK, se implementó la API de identificación original y el candidato creado. Un solo ID alternativo de acuerdo con el área de producción, vinculado con nuevos activos locales de la misma forma de voz, aceptar candidatos que sustituyen sólo los hash relacionados. Score y otros miembros se mantienen en unidad de bits y se niegan a cambiar las referencias de los activos existentes o documentos. El API devolve los candidatos verificados y la permanencia es responsable del llamador.

El test de SDK de TypeScript Building, check_native_draft_schemas.mjs y el registro de compatibilidad se han realizado con éxito. Los candidatos que se derivan del ejemplo de estándar 05 distinguieron los cambios en la sustitución correcta, el original antiguo y las notas de producción no relacionadas. El siguiente proyecto es la prueba de confirmación y reinserción de la modificación en el lado del almacenamiento de conservación. La función sonora en la máquina no se ha verificado.


<a id="2026-11-28--portable-dspフォールバックの素材差し替えを検証"></a>
## 2026-11-28 — Verificar la sustitución de activos por DSP portátil.

Basado en los parágrafos 13 y 05 de DSP portátil fija, se vincula el nuevo sonido de retención a la zona de producción y la Declaración Alternativa de DSP. En ambas versiones de prueba, los SDK confirmaron la restauración completa del ZIP de la fuente original, el plan de reproducción elegido por un nuevo activo, el vínculo de pruebas con el antiguo activo y la recuperación completa del ZIP de la fuente. El antiguo Production Hash y los activos de la zona no coinciden. El nuevo sonido cambió el bit para la prueba y el rendering de sonido no se realizó.

check_native_draft_schemas.mjs ha logrado su éxito en AJV y TypeScript y Python, y también ha logrado un registro de compatibilidad. No hay cambios en el esquema. El siguiente proyecto es una transacción de reemplazo de seguimiento explícito, el establecimiento de condiciones que rechazan los antiguos orígenes o cambios no relacionados. Esta vez, el rango es la re-lead de los paquetes candidatos y las API de confirmación especial no se implementan.


<a id="2026-11-28--レンダー置換でexpressionとdspの共有証拠を保持"></a>
## 2026-11-28 — Mantener las pruebas compartidas de Expression y DSP en el reemplazo del render

Para reemplazar el Render del Delta del modelo de audio de draft-interop-cases.json, se añadió un activo probado de Expression y Portable DSP que comparte la salida antigua. En la ruta de empleo de TypeScript y Python, los planes de reproducción se referían a las entradas originales y nuevas fuentes, y ambos Companion siguen referindo a las fuentes originales de las fuentes antiguas. Los candidatos que cambiaron la vinculación de las pruebas a una nueva fuente de salida fueron rechazados por ambos SDK y mantuvieron el proyecto conservado. No hay radiodifusión sonora.

check_native_draft_schemas.mjs logró su éxito en AJV y SDK, y también se incorporó el registro de 19 familias. No hay cambios en el esquema. El siguiente trabajo, además de la sustitución del Audio Model, asegura que el DSP portátil selecciona el reemplazo y la retención de referencias de los rellenos de seguimiento.


<a id="2026-11-28--候補採用と旧expression報告の履歴化で共有素材を保持"></a>
## 2026-11-28 — Mantener los activos compartidos con la recopilación de candidatos y el historial del antiguo informe Expression

Se creó un candidato de producción para el caso de derivados de activos compartidos de la primera nota después de la transición de prueba. El autor ha historiado el antiguo informe de la expresión creado y ha recopilado los proyectos almacenados desde las rutas de empleo SQLite de ambos SDK. Expresiones actuales se referieron a SHA-256 de los resultados adoptados y lograron obtener el antiguo bit de activos compartidos de Core y Expresiones. El ZIP de transición, incluido el informe antiguo, se ha recuperado completamente del historial.

check_native_draft_schemas.mjs logró su éxito en AJV y SDK, y también se incorporó el registro de compatibilidad de 19 familias. No hay cambios en el esquema. El siguiente trabajo consiste en mantener los activos compartidos y las opciones al reemplazar el render DSP. No se realizó la reconstrucción de los materiales distribuidos y la restauración de los productos reales de Studio.


<a id="2026-11-28--expression参照更新時の共有素材を検証"></a>
## 2026-11-28 — Expresiones para verificar el activo compartido en la actualización de referencia.

Basado en el caso fijo 5.4.0 03, Core y la Expresión efectiva añadieron casos en los que se vinculan los mismos activos Manifest. En la transición de prueba de 6.0 y la proyección a 5.4, Expression señaló el SHA-256 del actual Score para asegurar que mantuvieron la vinculación entre los bajos de los activos compartidos y ambos documentos. Desde el historial, se ha restaurado completamente todo el OSTFP transitorio. No hay cambios en los esquemas ni en el formato de almacenamiento.

check_native_draft_schemas.mjs logró su éxito en los SDK de AJV, TypeScript y Python, y también pasó por el registro de la compatibilidad. El siguiente proyecto verifica los activos compartidos de los caminos que historian los informes Expression antiguos en la contratación del candidato, o los caminos que sustituyen el rendidor DSP válido. No se realizó la reconstrucción de los materiales distribuidos y la restauración de los productos reales de Studio.


<a id="2026-11-28--共有素材を保持したscore編集移行復元"></a>
## 2026-11-28 — Redacción, transferencia y restauración de los activos compartidos.

La regla del activo compartido de Fixed Package and Migration §3 se verificó en el ejemplo de que Core y Production se referían al mismo activo local desde una declaración de memo diferente del documento. Actualizó la cadena de hash de Scale y Production con el adicionamiento de Scale, manteniendo todos los bajos, excepto las referencias de hash de activos, ambos bandidos y Production. Se rechazó el uso de otros recursos. La transición a la versión de prueba y la proyección a 5.4 resolveron ambos vínculos, y la recuperación del historial coincidió con el ZIP y la unidad de byte de la transmisión editada.

Se han realizado 13 pruebas relacionadas con TypeScript y 47 pruebas relacionadas con Python. Se registraron los archivos de la prueba y los documentos de la evaluación. El siguiente trabajo es comprobar si las operaciones de la expresión activa o de la redistribución de DSP también pueden mantener el rango de propiedad del activo. La reconstrucción de la distribución y el proceso de restauración del editor Scale de estudio no se realizaron.


<a id="2026-11-28--固定基準資料と60試作の版結合を照合"></a>
## 2026-11-28 — Combinación de datos estándar y versión de prueba 6.0.

A la confirmación del registro de conformidad se añadió la longitud de los originales de 5.4.0 89 y el SHA-256 y la familia de los objetos 19 de la lista de normas. Cuando se especifica el esquema de producción, se verifica la conexión de la versión Core, la versión de la OSTFP con una versión fija, y seis tipos de Companion activo y documentos complementarios arbitrarios en el registro del contrato de transición. El identificador oficial no ha cambiado.

Se ha reproducido 18 esquemas y se ha probado con éxito la conexión de versiones y se ha executado el check_native_draft_schemas.mjs existente en TypeScript y Python. Se rechazó el caso derivado, a excepción de draft safix, del esquema de expresión generado. El siguiente trabajo es un examen de compatibilidad para editar los activos compartidos de Manifest fija a través de varios documentos. La declaración de conformidad de la versión oficial y el adaptador público de Scale Editor de Studio permanecen trabajando.


<a id="2026-11-28--配布sdk再構築とstudio-scale-editor製品受け入れ検査"></a>
## 2026-11-28 — Reestructuración de SDK distribuido y evaluación de la aceptación de los productos de Studio Scale Editor

Construido offline con dependencia fija de npm y rueda, incluyendo el codificador de requisitos de escala, la exámenes independientes de Windows VST3 de escala, la confirmación de las propuestas de Velocity Shaper de estudio, la reciprocidad de los SDK y la distribución de los CLI revisados.

A continuación, se añade la OSTF_STUDIO_SCALE_MODULE a tools/check_installed_sdk_clis.mjs. Obtener propuestas con IID público de VST3 especificado y aplicar la misma propuesta a un solo Core y OSTFP de puntuación, y ZIP después de Undo. Si se ha realizado el examen VST3, se ha terminado. El editor Scale (SHA-256 7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6) de Studio ha devuelto kResultFalse en el momento de la revisión IID pública en el examen, por lo que no se ha confirmado la conformidad del producto. El siguiente proyecto consiste en la revisión en el edificio del producto, incluido un adaptador público y la revisión en el console Studio.


<a id="2026-11-28--公開scale要求のsdkエンコードとstudio接続箇所"></a>
## 2026-11-28 — Código SDK de la escala pública y el punto de conexión de estudio

Añadió un codificador de los requisitos publicos Scale a TypeScript y Python. Sólo envían PPQ, intervalo medio abierto, código y escala, y los originales y modificaciones se mantienen al anfitrión. Se rechaza la solicitud de más de 65,536 bytes en UTF-8. El VST3 de ScaleEditor.cpp de Studio ha comprobado los pasos existentes de ProjectWriter y ha registrado en el registro oficial las condiciones de conexión y aceptación de los adaptadores públicos.

Se han realizado 13 pruebas relacionadas con la construcción de TypeScript y 47 pruebas en Python. Los requisitos generados por SDK se entregaron a la prueba VST3 de Windows y recibió la propuesta de escala. La prueba de distribución se ha actualizado para llamar a una nueva API, pero la reconstrucción de la distribución en esta modificación no se ha realizado. El siguiente proyecto es un adaptador público y un viaje binario real de la parte del estudio.


<a id="2026-11-28--pythonのscale参照ホストと配布sdk間の照合"></a>
## 2026-11-28 — La conexión entre el alojamiento de referencia de Python Scale y el SDK distribuido

Añadió DraftOstfpScaleHost a Python SDK. Crea un candidato de almacenamiento de OSTFP en línea con el original y la modificación, y protege la migración del estado por bloqueo. Se rechaza la elección de otros anfitriones y concorrencia, y se responde a la destrucción de los candidatos y los antiguos archivos de Undo. No hay cambios en el esquema de Core/OSTFP.

Los 47 programas de Python y las herramientas/check_sdk_distribution.mjs han sido exitosos. Con la misma propuesta VST3 de los hostes independientes de Windows, la versión distribuida de Python y TypeScript confirmó que los bajos de puntuación coincidieron y que se recuperó el ZIP original en Undo. En ScaleEditor.cpp de Studio existía una implementación de IID dedicado a Studio y no se pudo verificar la conexión pública con IScaleProposal. El siguiente trabajo es la verificación de los adaptadores de estudio y los productos reales.


<a id="2026-11-28--vst3-scale提案のostfp確定とundo"></a>
## 2026-11-28 — VST3 Escala de la propuesta de confirmación de OSTFP y Undo

Se añade el DraftOstfpScaleHost de TypeScript. Lea el contexto selectivo de OSTFP 1.4 y crea archivos candidatos con los almacenadores de puntuación existentes. Confirmando la modificación y restaurando todo el archivo original en Undo. La elección de los diferentes anfitriones, la certificación de competir, las transacciones consumidas y las elecciones más antiguas después de Undo se niegan. No hay cambios en el formato de archivo.

Se ha logrado tools/check_sdk_distribution.mjs. Transmitir la respuesta VST3 de Windows Host independiente a la versión distribuida de TypeScript SDK, asegurando que los bites de puntuación de OSTFP re-callados coinciden con un solo Core y que el original ZIP después de Undo coincide completamente. Añadiendo el anfitrión de referencia de Python, los adaptadores de Scale Editor de estudio y los viajes en el producto real son trabajos.


<a id="2026-11-28--scale-editor用vst3提案iidの草案と実バイナリ試験"></a>
## 2026-11-28 — Propuesta VST3 para el editor de escala y el examen binario real de IID

A la escala de edit-scale del descubrimiento común, se añadió el test IScaleProposal y el C++ readScaleProposal. El contrato de bufa de dos etapas que transmite el PPQ, el intervalo medio abierto y el Chord Scale de los huéspedes y la gestión de las propuestas adicionales se han definido en el proyecto. No hay cambios en los esquemas existentes de Velocity ABI y Core. Actualiza las referencias de SDK API y los procedimientos de implementación.

Reestableció el binario de prueba de Windows. El anfitrión transmitió a VST3 las solicitudes, incluyendo el código G colocado, y guardó las propuestas recibidas en la versión distribuida de TypeScript SDK, y leyó el código de Core 5.4.0 y la nueva escala. La construcción offline de tools/check_sdk_distribution.mjs y el test CLI de distribución ambos han sido exitosos. El siguiente trabajo es la verificación de los adaptadores de Studio Scale Editor y el OSTFP de la propuesta nativa Scale.


<a id="2026-11-28--studio製velocity-shaperの非ゼロ編集をostfpで検証"></a>
## 2026-11-28 — Verificar la edición no cero de Velocity Shaper de Studio con OSTFP

El mismo estudio anterior utilizó Windows VST3 (SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73). El estado de JUCE de un producto que especificó el offset de selección +10 para la prueba se obtuvo de la vinculación clara de OSTFP 1.4 y se aplicó en hostes independientes. Los propuestos de 60 a 70 que los IID publico regresaron fueron guardados en la versión distribuida de TypeScript SDK, y las notas fuera del objeto y las notas originales no especificadas, los activos de estado y las notas de estado fueron mantenidas y reincorporadas.

La construcción de npm y ruedas off-line de tools/check_sdk_distribution.mjs, los exámenes adicionales de la binaria del producto, los exámenes de SDK de VST3 anónimos existentes y los exámenes de CLI de distribución han sido exitosos. La confirmación de la edición del producto se ha verificado en la ruta TypeScript. La redescubrimiento de la consola de Studio y la publicidad del IID de Undo, Scale Editor, son los siguientes proyectos.


<a id="2026-11-28--studio製velocity-shaperの公開iidと変更なし提案を検証"></a>
## 2026-11-28 — Studio Velocity Shaper Public IID y no modifica sugerencias.

El estudio de piano-dynamics-Windows distribuido Velocity Shaper (SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73) fue descubierto en el host Windows independiente. La propuesta pública IID devolvió la línea de vuelo con el valor estándar, y ambos SDK tradicionales se negaron. Se le permitió leer las líneas aéreas sin cambios y se añadió al proyecto un contrato que no emitió Undo o almacenamiento.

Reestableció el alojamiento del examen C++ y confirmó la respuesta de VST3 real a ambos SDK. Se realizaron 13 pruebas relacionadas con el diseño de TypeScript y 47 pruebas en Python. El editor de Scale confirmado devolvió kResultFalse en la ficha IID. No se verifica la edición de Velocity en la configuración no cero, el editor de escala se encuentra y el viaje con Studio. El siguiente trabajo es la aplicación y la configuración de Velocity real.


<a id="2026-11-28--ostfpから試験vst3のコンポーネント状態を復元"></a>
## 2026-11-28 — Restablecer el estado de componente del examen VST3 de OSTFP

El anfitrión de prueba de Windows recibe un ID de clase almacenado y un activo de estado vinculado expresamente de la Sesión de Producción 0.7.0 de OSTFP 1.4 reabierto. Inicializó la misma clase y entregó el estado a IComponent::setState en IBStream dedicado a la lectura. En el instrumento de prueba, las propuestas para la misma elección cambiaron de 70 a 66, y el estado inadecuado fue rechazado. Actualizado el proyecto de estándares y los procedimientos C++ y el formato del paquete no ha cambiado.

Con C++17 se reconstruyó el módulo de prueba y el alojamiento, así como la construcción offline de npm y ruedas con tools/check_sdk_distribution.mjs, reciprocamente recopilado y distribuido los testes de CLI. El siguiente proyecto está en la combinación de los adaptadores de estudio y las condiciones restantes de la versión oficial. El estado del controlador, la restauración y reproducción de los productos reales no se han verificado.


<a id="2026-11-28--保存済みvst3クラスidで試験ホストを再接続"></a>
## 2026-11-28 — Reconexión de los anfitriones del examen con el ID de clase VST3 guardado

El anfitrión de prueba de Windows extrae el ID de clase obtenido de la fábrica VST3 en orden de campo GUID. En el test de distribución de Core 5.4.0/OSTFP 1.4, los valores obtenidos fueron almacenados en el pluginId de la Sesión de Producción 0.7.0 y generaron sólo las clases que coincidían después de reabrir. Recupero las capacidades y sugerencias de las herramientas de prueba, confirmar la diferencia entre las clases habituales, el rechazo de la identificación desconocida y las letras pequeñas de 16 letras grandes. Los gráficos existentes de plugin ID y los esquemas estándar se mantienen.

Reconstruyó el módulo de prueba de Windows y el anfitrión con un compilador fijo, y la construcción offline npm-wheel de tools/check_sdk_distribution.mjs, reciprocamente re-classificado y distribuido CLI test fue exitoso. No se pudo realizar la compilación desde el entorno habitual, por lo que se volvió a probar con una ejecución aprobada. El siguiente proceso es el examen de aplicación del estado en los componentes reales. Los productos de estudio no están verificados.


<a id="2026-11-28--windows-vst3の提案を配布sdkで保存相互再読込"></a>
## 2026-11-28 — Windows VST3 distribuye propuestas en SDK para guardar y recopilar

Los anfitriones independientes de Windows descubrieron el IID del examen VST3 binario y comprobaron la propuesta de Velocity devuelta en una rueda npm instalada. Después de guardar Core 5.4.0/OSTFP 1.4 se confirmó que el SDK opuesto también puede leer el mismo Score. OSTFP incluye utilidad, instrumento y activo de estado local de Production Session 0.7.0, así como la secuencia, la política y los bajos originales.

El test de CLI de construcción, instalación y distribución offline de tools/check_sdk_distribution.mjs ha sido exitoso. El viejo cargador no aceptó el argumento de prueba, por lo que utilizó la prueba existente que implementó la propuesta. La dependencia de Python fija se verificó en la ejecución permitida, ya que normalmente no se podía leer en la caja de sand. El estado almacenado y el identificador de slot son los datos de prueba. En el siguiente proceso se verifica el ID de plugin almacenado y la adaptación y la aplicación del estado de clase real. Los productos de estudio no están verificados.


<a id="2026-11-28--同一trackのvst3音源とツールをscore編集後も保持"></a>
## 2026-11-28 — Mantener la fuente de sonido VST3 y las herramientas del mismo rastro después de la edición de Score

Production Session 0.7.0 utilizó los dispositivos.role existentes y channel.deviceIds para agregar un instrumento VST3 nativo al almacenamiento de puntuación limitada. Las API de re-codificación se vuelven en Unavailable y las no especificadas son null/None. Actualizado el proyecto de estándares, API, tablas de respuesta y ejemplos de uso. No hay cambios en el esquema.

Se han realizado 13 pruebas relacionadas con la construcción de TypeScript y 47 pruebas en Python. La herramienta para Scale y Velocity, y la fuente de sonido posterior en un solo rastro, después de la verificación de Scale, se lea la orden y el estado local del activo y las especificaciones de seguimiento. El siguiente proyecto es la restauración y la dependencia adicional durante el ejercicio del anfitrión. La recuperación y restauración de los productos reales no se han verificado.


<a id="2026-11-28--有効なネイティブvst3-utilityを含むscore保存"></a>
## 2026-11-28 — Salvación de puntuaciones con utilidad VST3 nativa válida

De acuerdo con la definición de dispositivo en Production Session 0.7.0, la utilidad VST3 almacenada está activa y no ha permitido la edición de puntuación limitada, que depende de los activos locales únicamente vinculados por el recorrido. Mantener los 3 valores existentes de la onUnavailable y los activos de bandera, orden y estado almacenados. Portable DSP, automatización para dispositivos y dependencia de ranger no verificada se quedan sujetos de verificación existentes. El esquema no cambió.

El tipo TypeScript y los 58 proyectos y los 47 de Python han logrado. Confirmado después de la mezcla de slots para escalera no bipas y los slots para Velocity bipas, bajas de estado local y las políticas de seguimiento especificadas. El siguiente proyecto es la combinación de la composición que incluye una fuente de sonido nativa en el mismo track. El funcionamiento real en el plugin no se ha verificado.


<a id="2026-11-28--ホスト向けに保存済みデバイス列の読取apiを追加"></a>
## 2026-11-28 — Añadir API de lectura de las columnas de dispositivos almacenados para el anfitrión

Production Session 0.7.0 usa Channel.deviceIds para devolver los resultados de la columna de dispositivos dentro del canal y la bandera almacenada, las figuras y el estado local en ambos SDKs. La orden no depende de la orden del dispositivo. Actualizado el proyecto de estándares, API, tablas de respuesta y ejemplos de uso.

Se han realizado 13 pruebas relacionadas con la construcción de TypeScript y 47 pruebas en Python. La orden de declaración y el contrario de los slots, el trabajo de estado vinculado, la diagnosis no vinculada se confirmó con la lectura de nuevo. El almacenamiento de puntuaciones con la aplicación del estado en el host real y la barra de dispositivos válida no se ha verificado. En el siguiente proceso se verifica la dependencia de las líneas de herramientas efectivas.


<a id="2026-11-28--バイパス済みvst3ツールの状態素材を保持"></a>
## 2026-11-28 — Mantener el activo en el estado de la herramienta VST3

Production Session 0.7.0 usa StateAssetId y OSTFP 1.4 ProductionAsset vinculación. Si los test existentes pueden resolver la vinculación local de pluginState, mantendrá los bajos de estado incluso después de la edición de puntuación en ambos SDK. Si no se resuelve, reportar la producción-plugin-state-unresolved y rechazar el almacenamiento. Actualizado el proyecto de estándares y los documentos SDK, y el esquema de estándares se mantiene.

Se han realizado 13 pruebas relacionadas con la construcción de TypeScript y 47 pruebas en Python. Reescribió el estado de bait no texto después de la edición de Scale con el mismo vínculo y confirmó el diagnóstico si se eliminó el vínculo. El siguiente trabajo es confirmar la dependencia de las líneas de herramientas efectivas y las condiciones de recuperación en el anfitrión real. El estado de aplicación del plugin no se ha verificado.


<a id="2026-11-28--score編集後にバイパス済みvst3ツール構成を保持"></a>
## 2026-11-28 — Mantener la configuración de las herramientas VST3 bajadas después de la edición de los resultados

Production Session 0.7.0 utiliza los dispositivos, plugins y channel.deviceIds para mantener VST3 utility sin activos de estado bajados con la edición de puntuación limitada. En el test de TypeScript, los anfitriones conectaron las capacidades de IID a la misma ruta. En ambos SDK se ha verificado el orden y la configuración de 2 slots y los resultados posteriores a la actualización. El esquema no cambió.

Se han realizado 13 pruebas relacionadas con la construcción de TypeScript y 47 pruebas en Python. El siguiente trabajo es la verificación de las condiciones de conservación del activo de estado y el producto real. El funcionamiento de los plugins reales y el almacenamiento de la configuración con el activo de estado no se han verificado.


<a id="2026-11-28--scale-editorのostfp往復試験"></a>
## 2026-11-28 — Exámenes de viaje de OSTFP en Scale Editor

En un examen SDK que no dependía del estudio, el host leía el código de Core 5.4.0 creado por el OSTFP 1.4 y proponía Scale usando la raíz. En la etapa con la modificación, y después de guardar el código y la nueva escala, la ley de nuevo el original del activo. También se ha confirmado que se rechazará la recuperación de los antiguos archivos con el identificador. El proyecto de OSTF Tools ha registrado el alcance del examen.

Se han realizado 13 pruebas relacionadas con TypeScript y 47 pruebas relacionadas con Python. En el siguiente proyecto se conectará la búsqueda y el almacenamiento de la composición de herramientas a este viaje. La interoperabilidad de los productos de Studio real no se ha verificado.


<a id="2026-11-28--scale-editorの和声文脈を読むapi"></a>
## 2026-11-28 — Leer el contexto de armonía en Scale Editor API

Basado en el proyecto de Harmony.chords y Harmony.scales y OSTF Tools de Core 5.4.0, se extrae la armonía que cruza con el intervalo medio abierto editado en ambos SDKs. Mantenga el horario y la orden de la canción original, el elemento harmony, PPQ y el original. OSTFP se puede utilizar a partir de los resultados de la lectura de puntuaciones existentes. Actualizó el proyecto de normas y el tablo de respuesta, las referencias API.

Se han realizado 13 pruebas relacionadas con la construcción de TypeScript y 47 pruebas de Python. Excepción de los códigos que corresponden a la frontera, obtención de los códigos que siguen antes del inicio de la rama, conservación original, rechazo de identificación duplicada, y re-codificación después de escribir una nueva escala en un solo core. El siguiente proyecto se conecta a la lectura en host independiente, desde la confirmación de la edición y la re-lease. Los productos de estudio no están verificados.


<a id="2026-11-28--scale-editorの確定候補で既存scale-idを検査"></a>
## 2026-11-28 — Examinar el ID Scale existente en el candidato de Escale Editor.

Se han combinado con las rutas de almacenamiento adicionales de Core y OSTFP para el Studio y las API de candidatos confirmados utilizadas por los anfitriones. Se rechaza la falta, el vacío y la repetición de los ID de la escala existente como error estructural en ambos SDKs. En Python, la falta de elementos entre las zonas existentes también se unió al diagnóstico SDK. El esquema de harmony.scales en Core 5.4.0 no ha sido modificado.

Se han realizado 13 pruebas relacionadas con la construcción de TypeScript y 47 pruebas en Python. El siguiente proyecto combina el contexto de armonía que se transmite al editor de escala con las API de lectura existentes. No se realizó la verificación de viaje en el producto real de Studio.


<a id="2026-11-28--note-splitterで拡張directionを保持"></a>
## 2026-11-28 — Mantenga la dirección de extensión en Note Splitter

Ver los esquemas fiables de Core 5.4.0 vendorPointDirection,vendorRangeDirection,vendorDirectionParameters y COMPLETE_MANUAL.md §98, §110-1111. Testiman los parámetros con el tiempo y el espacio de nombre en ambos SDK y mantienen los datos individuales después de la división. El significado de las referencias exclusivas dentro de Score y el movimiento de reproducción no están sujetos a la verificación.

Se han realizado 13 edificaciones de TypeScript y una negociación de herramientas, y 47 de Python. En el viaje de OSTFP se verificó el contenido del punto y la dirección interregional. No se realizó la verificación de los productos reales de Studio y la reconstrucción de las distribuciones. Comenzaron las condiciones de liberación. En STATUS.json no se ha confirmado el formato nativo y el esquema oficial, ni se ha confirmado la compatibilidad formal de los SDK. En el siguiente proyecto, la API de almacenamiento para Studio y la gama de verificación necesaria para el viaje de los productos reales.


<a id="2026-11-28--note-splitterでchordを指すharmony-scaleを保持"></a>
## 2026-11-28 — Mantener la escala de Harmony para indicar el Chord en Note Splitter

Examinar los harmony.chords de Core 5.4.0 y resolver los objetos Chord de Scale. Reservar el ID de Chord y Scale con la nueva nota de ID de piezas. Redacción y re-codificación de OSTFP, que mantiene la base oncodificada, el pitch extendido, el sonido vocal repetido y la velocidad no especificada. Scale, que indica un Chord que no existe, se niega. Actualizado el proyecto de estándares, las referencias de API, la tabla de adaptación SDK y los ejemplos de uso.

TypeScript fue npm run build y npm test (58 veces), y Python -m unittest discover -s sdk/python/tests (47 veces). La reconstrucción de las distribuciones y la restauración de los productos reales de Studio no se realizaron. El siguiente proyecto está en virtud del contrato de extensionDirection y las condiciones de conservación.


<a id="2026-11-28--分割したnoteにharmony-scale対象を引き継ぐ"></a>
## 2026-11-28 — En el caso de que se trate de una escalera de Harmony.

Si la escala de Core 5.4.0 indica directamente a la nota dividida, mantiene el token del objeto del antiguo ID y luego añade un nuevo ID de piezas a su orden de pronunciación. Las áreas de escala y otros objetos se mantienen. Se añaden los objetos dentro del límite de trabajo, y los candidatos en el camino no se publican en el exterior. Se han actualizado los diseños de estándares, API y ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Se añadió un n2.split a la escala que indica n2 y se confirmó en ambos SDK que si no se divide, todos los bajos del anterior Score se mantendrán. La reconstrucción de las distribuciones y la restauración de los productos reales de Studio no se realizaron.

En el siguiente trabajo, Chord confirmó que apareció en tanto los objetos Harmony y Scale con el tiempo. Verificar las condiciones que permiten mantener la vinculación con un ID de Chord estable. También se mantiene la dirección de expansión.

<a id="2026-11-28--note-splitterで時刻付きharmony-scale参照を保持"></a>
## 2026-11-28 — Mantenga la referencia de la escala armoniosa con el reloj en Note Splitter

Se trata de la improvisación de core 5.4.0 con harmonyScales. Ambas SDKs examinan el nivel de sonido, la zona y la identificación de escala para resolver las conexiones existentes con Sección, Track, Clip y Notas. En el intervalo entre la dirección y cada escala, se rechaza si las referencias se repiten. La vinculación directa a las notas divididas se niega a mantener el significado de la redacción no resuelta, y otras declaraciones de escala y referencias no cambian. Se han actualizado las especificaciones, las API y los ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Se confirmó que OSTFP mantiene la vinculación a Scale y Clip con el tiempo en la división de puntuación y re-codificación, y se negó a la vinculación directa a la nota de una repetición de Tick y la división. No se realizó la reconstrucción de los materiales distribuidos y la restauración del producto real de Studio.

En el siguiente trabajo, se confirmó que también se puede indicar la nota en los objetos de Scale. Las reglas de transferencia de la vinculación a la nota ID después de la división se establecen de acuerdo con el tratamiento del antiguo ID y el nuevo ID. Harmony y Extension Directions, incluido Chord, no están disponibles esta vez.

<a id="2026-11-28--note-splitterでsong音階と有効なkey参照を保持"></a>
## 2026-11-28 — Mantener en el Note Splitter la canción y las referencias clave válidas.

Mantener en el core 5.4.0 improvisation SongScale y Effective KeyScale. El primero examina el nivel de sonido de la canción explicada, y el último coincide con los cambios de clave en el intervalo medio abierto y en el principio válidos. Ambos SDK no cambian el significado de las declaraciones de nota, clave y sonido existentes y no adjudican el resultado desconocido. Se han actualizado las especificaciones, las API y los ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Se mantienen direcciones que utilizan cambios clave en la zona y en la parte sonora de la OSTFP para la división y la re-codificación. Explicar la falta de sonido de la canción y rechazó el modo desconocido dentro de la zona, y concluyó Tick confirmó que ninguna desacuerda no está incluida en la resolución de la zona. No se realizó la reconstrucción de los materiales distribuidos y la restauración del producto real de Studio.

En el siguiente proyecto, HarmonyScales verifica el rango, la repetición y la vinculación de objetos a la escala con horario que se refiere. El tratamiento de Harmony Scale, vinculado directamente a la nota dividida, requiere una decisión separada. La dirección de expansión no está disponible.

<a id="2026-11-28--note-splitterでexplicitscaleのimprovisationを保持"></a>
## 2026-11-28 — Mantener la improvisación de explicitScale en el Note Splitter

Mantener el explicitScale de improvisación en el objeto de edición de Core 5.4.0 en el seguimiento. Examinar la no repetición de los intervalos semiconductor, estricto/preferido, rango semiconductor Tick, y la misma dirección sin repetición. El pitch de la nota anterior no cambia. Actualizado el diseño de especificaciones, API y ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Después de la división y la reutilización de OSTFP 1.4, la dirección y el pitch coincidieron, rechazando la falta de intervalos 0 y la repetición de intervalos. No se realizó la reconstrucción y distribución de los productos reales de Studio.

En este caso, se ha comprobado el número de datos 5.4.0. EffectiveKeyScale utiliza cambios de clave y clave válidos, mientras que SongScale requiere una línea de sonido clara. HarmonyScales utiliza el horario de la escala referida y no tiene prioridad en la secuencia de las referencias. La respuesta a estos tipos de referencia de almacenamiento y extensión Dirección no está completa.

<a id="2026-11-28--note-splitterでpitchrange-directionを保持"></a>
## 2026-11-28 — Mantener la dirección de pitchRange en el Note Splitter

Mantener el pitchRange en el objeto de edición de Core 5.4.0. En ambos SDK se verifica la inclusión en el área de Tick semi-abierto, no reproducción entre el mismo tipo de zona, 0-127 por orden superior inferior, y el área de audio de los instrumentos especificados. Las especificaciones de área sonora de reproducción y generación se mantienen en el texto original y no cambian el pitch original con una división de notas específica. Se han actualizado las especificaciones, las API y los ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Después de la recopilación de OSTFP 1.4 se mantiene el pitch de Notas dividido con Dirección y se rechaza la conversión del límite superior. La reconstrucción de las distribuciones y la restauración de los productos reales de Studio no se realizaron.

En el siguiente trabajo, se divide el vocabulario de la improvisación en explicitScale que tiene directamente dentro de la dirección y en la forma en que se refiere a la canción clave y la armonía. El Improvisation y Extension Direction en Track no están disponibles.

<a id="2026-11-28--note-splitterでvisit-partのplayingrole置換を保持"></a>
## 2026-11-28 — Mantenga la reemplaza de playingRole en Visit Part con Note Splitter

El CORE 5.4.0 se divide en un solo clip directo de Notas para tratar el playingRole Direction de Track editado y los replacesDirectionIds de Limited Visit Part. El lugar de reemplazo pertenece al mismo Track y se limita al playingRole que cruza con la zona de fuente de Visit. Las funciones competitivas requieren sustituciones claras. La parte original de la dirección y visita no puede ser cambiada. Se han actualizado las especificaciones, las API y los ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Se ha confirmado que OSTFP 1.4 puede ser dividido y reabsorbido para mantener las indicaciones de dirección y Visit, rechazando la designación de roles competidores y de identidades desconocidas. La reestructuración de la distribución, la restauración de los productos de Studio real no se realizó esta vez.

En el siguiente trabajo, se confirmó la definición de Improvisation y PitchRange que aún no se admite entre las direcciones estándar que se colocan en el Track de edición. Verificar la relación entre la división de las notas y el vocabulario de piezas y los límites del área de sonido, y determinar el rango que puede mantener otros tipos de direcciones.

<a id="2026-11-28--note-splitterで有限performance-planを保持"></a>
## 2026-11-28 — Mantener un plan de rendimiento limitado en Note Splitter

Se ha permitido mantener el Plan de Desarrollo Limitado con la división de notas directa de Core 5.4.0. En ambos SDK, el ID de Plan y Visit, el número de secuencias, el área de fuente y la sección de referencia, el seguimiento de la parte y el modo de jugar. La dirección de la dirección es un proyecto diferente. Para la diagnosis de Limited Visit, se reutilizó el orden existente y el examen de alcance de fuentes. Se han actualizado los diseños de estándares, API y ejemplos de uso.

Se han aprobado 58 edificaciones de TypeScript y 47 de Python. Después de guardar y descargar el OSTFP 1.4 dividido, el Plan coincidió y los resultados de las elecciones sonoras no sonoras, selecciones almacenadas y elecciones exclusivas de Visit se mantienen en tres Visits. Se rechaza el plan de duplicidad. La reconstrucción de las distribuciones y la restauración de los productos realistas de Studio no se realizó esta vez.

En el siguiente proyecto, se investigará las referencias de dirección que se sustituirán por la parte Visit de Core 5.4.0 y se establecerá el control de la propiedad y el alcance para mantener el significado de la función especificada antes de la división.
