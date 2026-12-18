<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-021.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-021.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-021.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-021.md)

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

[Todos los registros](PROGRESS.md) · 2001–2100

<a id="プロジェクトのクリップidを使って4小節を生成する"></a>
## Generar cuatro compases con los ID de clip del proyecto

En develop `8714ded1`. El ejemplo acepta ID de clip distintos de la plantilla. Usa el ID predeterminado si cubre el compás; si no, elige el único clip válido y vacío que cubra el compás entero. En Windows se eligió otro clip tras una introducción con el ID predeterminado y se escribió la primera nota en Tick 120 de un clip que empezaba 120 ticks antes. Dos candidatos en el cuarto compás no produjeron salida y conservaron entrada. JavaScript y Python coincidieron. Se actualizaron cuatro idiomas y enlaces de ejemplo API. La publicación formal seguía en espera. [Clips e intervalo de generación](../../../MUSIC_GENERATION_ENGINE.es.md#compose-after-an-intro)

<a id="イントロを残して2小節目から4小節を生成する"></a>
## Generar cuatro compases desde el segundo conservando la introducción

En develop `900e0e10`. Los ejemplos JavaScript y Python añadieron `--start-tick`. Core en 3/4 y 480 PPQ generó C–F–G–C desde Source Tick 1440, preservando G y notas de introducción. Los SDK macOS instalados en Windows coincidieron y rechazaron solape y comienzo a mitad de compás. Ambos validadores dieron cero diagnósticos. Portable DSP autónomo produjo WAV estéreo idénticos de 308,571 cuadros con bloques de 257 y 4096. Se actualizaron ejemplos, cuatro idiomas y pruebas de distribución. Seguían pruebas en Actions. La publicación formal seguía en espera. [Generar y escuchar tras una introducción](../../../MUSIC_GENERATION_ENGINE.es.md#compose-after-an-intro)

<a id="portable-dspのソースzipからwav検証を再現する"></a>
## Reproducir la verificación WAV desde el ZIP fuente de Portable DSP

En develop `4b6a0cd1`. Se cotejaron el ZIP fuente y 135 hashes. Windows compiló la ABI C desde el ZIP y pasó 14 pruebas nativas y ocho de pasa bajos WAV instalado. Actions pasó DSP autónomo, WAV Windows y macOS, CLAP y validador Linux y distribución Windows y macOS. Ubuntu paró en documentación. Se tradujeron cinco registros de guardado WAL, reintento y deshacer y rehacer, y se cotejaron 280 encabezados y enlaces de los primeros 70 de 015. Los pendientes bajaron de 255 a 204. Seguía el conflicto de dos OSTFP con el mismo ID sin usar. La publicación formal seguía en espera. [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47625316294)

<a id="portable-dspのwav処理でフォーマットの矛盾を拒否する"></a>
## Rechazar campos WAV incoherentes en Portable DSP

En develop `42cddc8f`. Actions pasó Portable DSP autónomo, WAV Windows y macOS y CLAP y validador Linux. El ejemplo Python ABI C rechaza ancho, bits válidos, tamaño de cuadro y bytes por segundo incoherentes antes de procesar. Pasó PCM16 extensible válido y CLI y MCP reconfirmaron igualdad entre 24-in-32 y PCM24 empaquetado. Ocho suites Windows pasaron 38 casos. Los cuatro manuales cotejaron 321 ejemplos y 231 anclas. Seguían CI nueva y cuatro registros WAL Redo de 015. La publicación formal seguía en espera. [Procedimiento de procesamiento WAV](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

<a id="portable-dspのwav処理で不完全なフレームを拒否する"></a>
## Rechazar cuadros incompletos al procesar WAV en Portable DSP

En develop `693fc5f6`. El ejemplo Python ABI C comprueba la alineación antes de procesar. Antes se truncaba la cola PCM16 estéreo. Se rechazan un byte extra, una muestra de canal adicional o bytes parciales declarados faltantes, sin escribir salida. Ocho suites Windows pasaron 36 casos. CLI y MCP coincidieron para PCM24, 24-in-32 y relleno RIFF impar. Se conservan las figuras y se añadió texto en cuatro manuales. Seguía CI WAV. La publicación formal seguía en espera. [Procedimiento de procesamiento WAV](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

<a id="macosで作成したsdk配布物をwindowsで再検証する"></a>
## Reverificar en Windows los SDK compilados en macOS

En develop `36060edf`. La distribución Windows y macOS pasó tras corregir el índice. Ubuntu pasó instalación y esquemas, subió artefactos y se detuvo en traducciones e historial. Se cotejaron commit y hashes de npm y wheel macOS antes de instalar sin conexión en Windows. Pasaron reenvío exacto SQLite, relevo entre lenguajes, conflicto, recuperación sin respuesta y eventos desordenados. Dos checkpoints coincidieron en hash. Pasó CI autónoma Portable DSP, WAV y CLAP. Se añadieron cuatro registros y se cotejaron 260 encabezados y enlaces de los primeros 65; los pendientes bajaron de 291 a 255. Seguían guardado Redo WAL y cuatro registros. La publicación formal seguía en espera. [Paquetes SDK de macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

<a id="配布sdkで実vst3の同期と保存復旧を再検証する"></a>
## Reverificar sincronización y recuperación VST3 con los SDK distribuidos

En develop `77d5cf05`. Se instalaron npm y wheel del artefacto Ubuntu `15975421026` en entornos Windows aislados. Pasaron VST3 nativo con Core y OSTFP con audio. Se cotejaron reconexión, rechazo de avisos y propuestas antiguas, conflictos WAL y recuperación de respuesta, restauración exacta del ZIP y conservación de recursos al recargar con ambos SDK. Se tradujeron cinco registros de 015 y se cotejaron 244 encabezados y enlaces de los primeros 61. Quedaban 291 segmentos. Seguían distribución y rechazo de una vista antigua con notas iguales. DAW independientes, host AAX y publicación formal pendientes. [Artefacto de CI utilizado](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="共通操作照会のpython-api実例リンクを再生成する"></a>
## Regenerar el enlace de ejemplo de API Python para descubrir operaciones comunes

En develop `8b7c26e4`. Se regeneró el índice de Python Tools que detuvo la distribución en Windows, macOS y Ubuntu. El ejemplo `negotiate_draft_tool` apunta al verificador para hosts externos que coteja declaraciones. La comprobación sin `--write` confirmó un único cambio de enlace. Seguían los tres trabajos de distribución. La publicación formal seguía en espera. [Punto de fallo en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834820)

<a id="形式をまたぐ即時編集プロファイルを草案化する"></a>
## Redactar un perfil de edición inmediata entre formatos

En develop `1ccf3631`. La tarea macOS `145999834785` pasó descubrimiento en el host JavaScript, AUv3 nativo y guardado MCP. El borrador añadió un perfil optativo sobre propuestas tipadas, con declaraciones, lectura nativa, reintento, deshacer y evidencia de soporte. Se cotejaron vistas y enlaces de cuatro idiomas. Seguía medir lectura nativa o PCM y efecto en otro dispositivo en un DAW independiente. Soporte de host AAX independiente y publicación formal seguían pendientes. [Borrador del perfil de edición inmediata](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile)

<a id="外部ホストが宣言するプラグイン編集操作を照会する"></a>
## Consultar operaciones de edición declaradas por un host externo

En develop `d7485836`. La tarea macOS `145998982667` pasó el host JavaScript, AUv3 nativo y guardado MCP. Antes de consultar dispositivos el SDK verifica la declaración de edición numérica de revisión 1. Rechaza revisiones no compatibles, operaciones ausentes, otros destinos y requisitos no disponibles. Pasaron JavaScript y VST3 y CLAP nativos locales; se cotejaron cuatro idiomas. Seguía `tools-au-reference` con el cambio. DAW independientes y conexión AAX sin verificar. La publicación formal seguía en espera. [Prueba de referencia macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

<a id="プラグイン編集時に両インスタンスのカタログを照合する"></a>
## Cotejar ambos catálogos de plugins durante la edición

En develop `b5a57793`. La prueba de ganancia comprueba estructura, visibilidad, revisiones y valores en ambas instancias antes y después de Apply, reintento y deshacer. Pasaron VST3 y CLAP Windows y JavaScript. JavaScript también pasó con valor oculto y rechazó una respuesta que lo revelara u ofreciera revisión anterior para la otra instancia. Se cotejaron cuatro idiomas. Actions se detuvo antes de AUv3, por lo que se corrigió el orden de importación Python y se repitieron pruebas sin `PYTHONPATH`. Seguía `tools-au-reference`. DAW independientes, integración AAX y publicación formal pendientes. [Procedimiento de verificación común](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="配布sdkで保存応答の途絶と異なる書き込みの競合を検証する"></a>
## Verificar pérdida de respuesta y escrituras en conflicto en los SDK distribuidos

En develop `2185ad7f`. Las pruebas SQLite de Distributed Session 0.7 reabren con el otro SDK tras perder una respuesta. JSON con distinto espacio recuperó el mismo evento. Repetir el ID con otra asignación se rechazó, preservando revisión y bytes. Dos candidatos válidos en la misma revisión dejaron solo los bytes ganadores. Pasaron cuatro ejecuciones Windows con npm y wheel de Ubuntu. Pruebas VST3 y CLAP restauraron PCM tras interrumpir la primera publicación OSTFP y ZIP y ambos PCM tras interrumpir deshacer. Se actualizaron guías y cobertura. Seguían CI de distribución y archivo 015. Conformidad DAW independiente y publicación formal pendientes. [Recuperar una respuesta de guardado](../../../guides/es/sessions.md#session-save-recovery)

<a id="54互換出力でfirの再生を比較できるサンプルを追加する"></a>
## Añadir un ejemplo para comparar FIR en la exportación compatible con 5.4

En develop `aa29cb9b`. Los ejemplos FIR JavaScript y Python con coeficientes WAV añadieron `--candidate` y una comparación en cuatro idiomas entre original 5.4, candidato 6.0 y salida compatible 5.4. Los paquetes Ubuntu en Windows produjeron cuatro muestras Float64 iguales con cola por grafo en dos grafos y tres formatos. Se comprobó PCM24 y rechazo sin opción de candidato. Otro grafo realimentado devolvió el mismo `SDK.UNSUPPORTED_FORMAT`. Seguía en 015 la edición de título tras rechazar un reintento. Reproducción en DAW independiente y publicación formal pendientes. [Verificación FIR y compatibilidad 5.4](../../../guides/es/audio.md#wav-fir-projection)

<a id="配布sdkで54互換ostfpの素材と再生結果を照合する"></a>
## Comparar medios y reproducción OSTFP compatible con 5.4 en SDK distribuidos

En develop `8bbbc85c`. Los paquetes Ubuntu en Windows exportaron un candidato editado a Manifest 1.4.0 y Core 5.4.0. Coincidieron los ZIP y la validación cruzada no dio diagnósticos. Se conservaron título, subtítulo, WAV y coeficientes; se informó el historial omitido, retenido en el candidato original. Otro `serial-wav-fir.ostfp` se migró y proyectó de regreso. Dos grafos FIR serie produjeron PCM Float64 idéntico con colas en los tres formatos. Se añadieron tres registros a 015 y se cotejaron 56 encabezados y 224 destinos. Los pendientes bajaron de 360 a 339. Seguía guardar una edición tras rechazo de reintento. DAW independientes y publicación formal pendientes. [Exportación compatible con 5.4](../sdk/README.md#ostfp保持原本の出力)

<a id="配布sdk間で音声付きostfpの編集と原本復元を照合する"></a>
## Comparar edición y recuperación de OSTFP con audio en los SDK distribuidos

En develop `fb77435d`. Los paquetes npm y wheel hechos en Ubuntu e instalados por separado en Windows editaron título y subtítulo japoneses en orden inverso. Los ZIP finales coincidieron byte a byte y los validadores los reabrieron sin diagnósticos. Se conservaron hashes WAV y FIR. Ambos convertidores recuperaron del historial el OSTFP 5.4 original y rechazaron sobrescribir la salida, conservando el ZIP. Se añadieron cuatro registros de conflicto y reintento a 015 y se cotejaron 53 encabezados y 212 destinos en cuatro idiomas. Los pendientes bajaron de 384 a 360. Seguía recuperación por descarte y recarga. DAW independientes y publicación formal seguían pendientes. [Paquetes y proyectos de prueba usados](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="ubuntuのsdk配布物をwindowsで再検証する"></a>
## Reverificar los paquetes SDK de Ubuntu en Windows

En develop `ef884950`. De 155 elementos extraídos se cotejaron npm, wheel, perfiles, registros, esquemas y ejemplos con el commit `15572d8b`. Se rechazó otro commit y una mutación de un byte en una copia del wheel. Los paquetes originales se instalaron sin conexión en entornos Windows aislados; ambos SDK validaron Core publicado y OSTFP candidato sin diagnósticos. Se tradujeron cuatro registros de sincronización y se cotejaron los primeros 49 encabezados y 196 destinos. Los pendientes bajaron de 414 a 384. Seguía editar con la revisión nueva tras conflicto. DAW independientes y publicación formal seguían pendientes. [Paquetes y evidencia de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="ubuntuのsdk証跡保存とvst3再接続後の操作を確認する"></a>
## Verificar evidencia Ubuntu del SDK y operaciones tras reconectar VST3

En develop `15572d8b`. Ubuntu pasó instalación aislada, esquemas candidatos, cotejo y publicación de evidencia. La falta de traducciones detuvo el empaquetado completo según lo previsto. VST3 Windows local verificó reconexión, lectura por permisos, guardado condicional, deshacer y rehacer byte a byte y rechazo de revisión antigua en Core y OSTFP con audio. Se añadieron siete registros a 015 y se cotejaron 180 enlaces y encabezados de las primeras 45 entradas. Los pendientes bajaron de 483 a 414. Seguía el rechazo de velocidad con permiso de solo altura. DAW independientes y publicación formal seguían pendientes. [Evidencia SDK de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [Especificación de sincronización VST3](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="sdkの配布証跡を文書検査より先に保存する"></a>
## Guardar evidencia de distribución del SDK antes de revisar la documentación

En develop `554ba75e`. La CI ahora coteja y guarda primero la evidencia. Antes, Windows y macOS pasaron la distribución y Ubuntu pasó instalación aislada y esquemas, pero 9,478 traducciones pendientes bloquearon el artefacto. Se ejecutan ambas verificaciones de documentación; cualquiera que falle impide empaquetar las fuentes completas. Se comprobaron cuatro resultados de shell. Dos ZIP del mismo commit coincidieron en SHA-256 y se verificaron 2,578 hashes, 2,675 destinos en 995 documentos, 13 ejemplos heredados y dos formatos de canción 6.0. Se tradujeron tres entradas de 015 y se cotejaron 152 enlaces de las primeras 38. Seguían evidencia Ubuntu y propuestas VST3 tras rehacer. La publicación formal seguía en espera. [Comprobación anterior de distribución en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656/job/145985810416)

<a id="静的リンクしたclapとvst3の保存再起動undoを照合する"></a>
## Cotejar guardado, reinicio y deshacer con CLAP estático y VST3

En develop `66f7544d`. Un host Windows operó CLAP MinGW y VST3 nativo. Tanto guardar en SQLite como guardar OSTFP directo con recibos SQLite conservaron PCM tras reiniciar, rechazaron propuestas anteriores y restauraron mediante deshacer. Una verificación separada cotejó ambos registros y cuatro hashes de binarios. Pasaron en GitHub Actions CLAP Linux, CLAP y evidencias Windows, Portable DSP autónomo, Project Sync VST3, AU y la verificación cruzada. Se añadieron cinco registros de congelación a 015 y se cotejaron 140 enlaces de los primeros 35. Los pendientes bajaron de 573 a 519. DAW independientes y publicación formal seguían en espera. Seguían distribución y declaraciones de congelación. [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656) · [Procedimiento de guardado y reverificación](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="windowsのclapサンプルをコンパイラーのdllなしで読み込む"></a>
## Cargar ejemplos CLAP en Windows sin DLL del compilador

En develop `cd2e24c1`. Los módulos CLAP MinGW enlazan estáticamente los runtimes. Antes el instrumento sinusoidal de ocho voces daba error Windows 126 sin DLL del compilador. Con Portable DSP autónomo instalado y cabeceras CLAP 1.2.7 pasaron cuatro casos de host y siete de clap-validator 0.4.1. Los siete pasaron también con solo directorios de Windows en `PATH`. No quedan referencias a DLL del compilador y la única exportación es `clap_entry`. Se actualizaron instrucciones y cobertura en cuatro idiomas. DAW reales y publicación formal pendientes. Seguían congelación MIDI y dos envíos de 015 y la nueva CI. [Compilar y distribuir CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="portable-dspの独立ソース配布を検証しフリーズ履歴を整える"></a>
## Verificar la distribución fuente autónoma de Portable DSP y revisar el historial de congelación

En develop `c6a6d4c9`. Se verificaron el ZIP autónomo y 135 hashes SHA-256 del inventario. Windows compiló el ZIP y pasó 14 pruebas de biblioteca, 14 C++ con biblioteca instalada y una C. Sin el SDK OSTF en la ruta, MCP 1.30.0 procesó WAV, inspeccionó la salida ABI C y cotejó con CLI. Pasaron 64 candidatos Track Freeze por SDK. Se tradujeron 11 registros de 015 y se cotejaron los primeros 30 y 120 enlaces en cuatro idiomas. Los pendientes bajaron de 684 a 573. Seguían congelación MIDI y dos modos de envío. Captura DAW independiente y publicación formal seguían pendientes. [Compilación autónoma de Portable DSP](../sdk/portable-dsp/README.md#build-and-run)

<a id="履歴015の単体coreテンポ保存とフリーズ解除を4言語で照合する"></a>
## Cotejar guardado de tempo Core y descongelación del archivo 015

En develop `6c91da64`. Once registros cubren tempo MusicXML en Core, descongelación total y captura de otro render. Se generaron 19 en cuatro idiomas y se cotejaron 76 encabezados y enlaces. Los pendientes bajaron de 789 a 684. Python y JavaScript coincidieron en conflicto, recarga, deshacer y rehacer y recibos SQLite. Track Freeze verificó 16 etapas, tres conflictos, PCM de 360,000 cuadros y cuatro estados; pasaron 29 capturas sintéticas. Seguían DAW independientes, archivo completo y publicación formal. Seguía `726a4103` sobre guardado condicional y deshacer del nuevo render. [Procedimiento de referencia de Track Freeze](../examples/sdk/track-freeze/README.md)

<a id="履歴015のテンポ保存と録音確認を4言語で照合する"></a>
## Cotejar guardados de tempo y revisión de grabación del archivo 015

En develop `c9465029`. Se generaron las ocho primeras entradas en cuatro idiomas y se cotejaron commits, resultados y enlaces sin texto de reserva. Los pendientes bajaron de 858 a 789. Pasaron 13 revisiones de región y siete pruebas de candidatos OSTFP. Python y JavaScript coincidieron en posiciones, cuadros de origen, guardado condicional, deshacer y rehacer y recibos SQLite. Seguían el archivo completo, DAW independientes y publicación formal. Seguía `58ecd776` sobre importar tempo MusicXML a Core. [Guía de reproducción MusicXML](../examples/sdk/musicxml-playback/README.md)

<a id="開発計画を4言語で揃えportable-dspの単体テストを確認する"></a>
## Alinear el plan y verificar las pruebas autónomas de Portable DSP

En develop `cbde0258`. En los cuatro planes se resolvieron 165 segmentos sobre dependencias y alcance de Portable DSP, sincronización Tools, IA, extensiones DAW, Track Freeze, MusicXML y control multiformato. Quedaron 24 hallazgos de archivos 015–019 e índices. Windows Release con ABI C pasó las 14 pruebas CTest tras añadir las DLL de Clang al entorno de pruebas. Seguían DAW independientes y publicación formal. El siguiente paso era revisar en orden los 858 segmentos de `tools/render_reader_editions.py collect tools/reader_catalog --history-pages 15 --pending artifacts/ostf-reader-history-015-pending.json`. [Plan de desarrollo](DEVELOPMENT_PLAN.ja.md)

<a id="ostf-toolsのマルチフォーマット設計を4言語に揃える"></a>
## Alinear el diseño multiformato de OSTF Tools en cuatro idiomas

En develop `e388c426`. Se añadieron control externo, render temporizado, Portable DSP y migración compatible a japonés, inglés, español y chino simplificado. No faltaron segmentos. La revisión de 568 páginas bajó de 32 a 28 hallazgos. En MCP 1.30.0 con ABI C de Portable DSP se recuperó el resultado tras cancelar la respuesta, con 768,000 bytes PCM iguales para ganancia fija y rampas de 512 cuadros. Seguían DAW independientes e investigación AAX. La publicación formal seguía en espera. Seguía cotejar los bloques de `docs/DEVELOPMENT_PLAN.ja.md` y sus ediciones y repetir `tools/check_reader_editions.py`. [Diseño multiformato](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="マルチフォーマット設計を翻訳し承認中に終了した接続を閉じる"></a>
## Traducir el diseño multiformato y cerrar respuestas al acabar la conexión durante aprobación

En develop `0b275a9b`. Las cuatro ediciones alinearon contrato, responsabilidades del host y adaptador y alcance VST3, CLAP, AU y AAX. No hubo texto de reserva y se conservó Mermaid. Los pendientes bajaron de 609 a 366. El canal Windows reprodujo el error al responder a un cliente que salía durante aprobación y pasó a cerrar la respuesta. Pasaron clientes Python y Node.js VST3 y CLAP, consulta de recibo, deshacer, conflicto de aprobación y host JavaScript independiente. Seguían operación externa, tiempo y Portable DSP. DAW independientes y AAX sin verificar. La publicación formal seguía en espera. [Diseño multiformato](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="ai接続とdaw拡張の草案で言語切り替えを揃える"></a>
## Alinear el cambio de idioma de los borradores de conexión IA y extensiones DAW

En develop `8e532712`. Se normalizaron los selectores inglés, español y chino simplificado de ambos borradores. La revisión de 564 páginas resolvió seis hallazgos, de 38 a 32. Quedaban código del plan, historial y ediciones del diseño multiformato. El diseño tenía 609 segmentos pendientes. Seguían estructura común, capacidades y matriz de adaptadores. DAW independientes y publicación formal seguían pendientes. [Diseño multiformato](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="検査変換とtrack-freezeの仕様資料を4言語に揃える"></a>
## Alinear inspección, conversión y Track Freeze en cuatro idiomas

En develop `db0d18b4`. Las cuatro ediciones cubren inspección y conversión del tempo inicial y la temporización MusicXML, y candidatos, guardado y captura de Track Freeze. No quedaron omisiones en ocho páginas de dos capítulos. Se cotejaron bloques y 204 enlaces. Ambos SDK coincidieron en guardado condicional MusicXML y recibos SQLite. Track Freeze pasó 16 etapas de guardado y tres conflictos. Seguía revisar enlaces y encabezados del repositorio. DAW independientes y publicación formal seguían pendientes. [Inspección y conversión](../spec/6.0/INSPECTION_AND_CONVERSION.md) · [Borrador de Track Freeze](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="musicxml再生ガイドの4言語版を公開する"></a>
## Publicar la guía de reproducción MusicXML en cuatro idiomas

En develop `9f025721`. Se tradujeron captura DAW, salida a 12 kHz y 48 kHz, historial y aprobación, adaptadores y diagnósticos JSON. Las cuatro páginas completas eliminaron 363 segmentos pendientes. Se cotejaron 45 bloques, tablas y 60 enlaces locales. Se exportaron audio sintético y OSTFP guardado en SQLite a ambas frecuencias. Pasaron validación aparte con historial y aprobación y seis diagnósticos por frecuencia. Seguían CI de distribución y recuento global. Audio de DAW independiente sin verificar. La publicación formal seguía en espera. [Guía de reproducción MusicXML](../examples/sdk/musicxml-playback/README.md)

<a id="musicxmlの複数録音と競合時の保存手順を4言語に揃える"></a>
## Alinear grabaciones múltiples de MusicXML y guardado en conflicto

En develop `ef34f516`. Las cuatro ediciones cubren tiempos de varias grabaciones, aprobación, candidatos, guardado condicional y deshacer y rehacer tras sustituir WAV o mover una región. No hubo texto de reserva, coincidieron 36 bloques y los pendientes bajaron de 462 a 363. Coincidieron tiempos OSTFP, registros y recibos SQLite en tres ejemplos: varias grabaciones, WAV reemplazado por otro editor y traslado al tick 720. Seguían captura DAW y diagnósticos. La generación total, medición en DAW independiente y publicación formal seguían pendientes. [Importar varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="musicxmlのostfp取り込みと録音1件の確認手順を4言語に揃える"></a>
## Alinear la importación MusicXML a OSTFP y la revisión de una grabación

En develop `4d7476cb`. Las cuatro ediciones cubren crear y guardar condicionalmente candidatos OSTFP, revisar tiempos de región, aprobar y deshacer y rehacer. No hubo sustitución de traducción y coincidieron 26 bloques. Los pendientes bajaron de 645 a 462. Pasaron 27 pruebas de candidatos, tiempos y aprobación. Con y sin cambios de tempo, Python y JavaScript coincidieron en recibos, WAV, tiempos y deshacer y rehacer. Seguían varias grabaciones y su guardado. La generación total, medición DAW independiente y publicación formal seguían pendientes. [Revisión de tiempos de grabación](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

<a id="musicxmlの記譜再生テンポと単体coreの保存手順を翻訳する"></a>
## Traducir tempo escrito y reproducido de MusicXML y guardado de Core

En develop `d473f956`. Cuatro idiomas cubren tempo visible y de reproducción, extracción inicial, ubicación en Core, importación en partitura existente, conflictos, deshacer y rehacer. Coincidieron diez bloques y los enlaces al idioma correspondiente. Los pendientes bajaron de 906 a 645. Pasaron cuatro pruebas de tempo inicial, diez de plan y siete de creación. Python y JavaScript coincidieron en conflicto, recarga, deshacer, rehacer y recibos SQLite en Core. Seguían importación OSTFP y tiempo de grabación. No se completaron generación total ni medición DAW independiente. La publicación formal seguía en espera. [Guía original de reproducción MusicXML](../examples/sdk/musicxml-playback/README.md)

<a id="sdk-apiリファレンスの4言語版を再生成する"></a>
## Regenerar la referencia API del SDK en cuatro idiomas

En develop `ebeb3813`. Se tradujeron los 240 segmentos sobre estado de plugins, consultas y propuestas tipadas y puntos de automatización. Se regeneraron las cuatro ediciones y se cotejaron 684 enlaces y diez bloques. TypeScript pasó 19 pruebas de catálogo; Python tres de catálogo y tres de propuestas. VST3 y CLAP nativos comprobaron reproducción y búsqueda, inserción y eliminación de puntos, Project Sync y restauración exacta del ZIP al deshacer. Seguían CI de distribución y la guía MusicXML. DAW independientes y publicación formal seguían pendientes. [Referencia API del SDK](../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

<a id="外部ostfセッションとtrack-freezeのapiを4言語に揃える"></a>
## Alinear las API de sesiones OSTF externas y Track Freeze

En develop `f03bc123`. Se actualizaron recarga y suscripción de sesiones externas, validación de declaraciones de Track Freeze, audio incrustado, candidatos condicionales, reemplazo y descongelación. Se cotejaron enlaces y anclas y se corrigieron anclas duplicadas. Los pendientes bajaron de 420 a 240. Ambos SDK comprobaron alcance, recarga y conflictos SQLite; pasaron 93 pruebas de congelación, 16 etapas y tres conflictos. Seguía completar las secciones restantes y regenerar todas las páginas. La publicación formal seguía en espera. [Referencia API de Track Freeze](../sdk/API_REFERENCE.md#inspect-draft-track-freeze-declarations)

<a id="音楽生成apiの入力適用手順を4言語に揃える"></a>
## Alinear entradas y aplicación de la API de generación musical

En develop `caf849f9`. Se actualizaron cinco secciones en cuatro idiomas sobre acordes, melodía, bajo, batería y generación y aplicación de tres partes sin conexión. Se completó el tramo y se cotejaron Mermaid y enlaces. Los pendientes de la referencia bajaron de 618 a 420. JavaScript compilado y Python desde fuentes coincidieron en C–Dm–F–C con semilla, acordes con rutas, partes y frases en 6/8 y OSTFP con melodía enrutada y frase en 3/4. Seguían sesiones externas y Track Freeze. La publicación formal seguía en espera. [API de generación musical](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

<a id="track-freezeのmidi信号とdaw採取手順を4言語で公開する"></a>
## Publicar en cuatro idiomas señal MIDI y captura DAW de Track Freeze

En develop `93c04098`. Se tradujeron envíos MIDI pre y posfader, captura DAW y evidencia de edición, reemplazo y descongelación en lote. Se generaron cuatro páginas y los 333 segmentos pendientes llegaron a cero. Se cotejaron 28 bloques, tablas, cambio de idioma y enlaces locales. Pasaron MIDI de 360,000 cuadros, cuatro etapas de mezcla y 29 comprobaciones sintéticas de captura. Seguían pendientes DAW independientes y publicación formal. El siguiente paso era CI de distribución y la referencia API en cuatro idiomas. [Guía de Track Freeze](../examples/sdk/track-freeze/README.md)

<a id="フリーズ音声の差し替え解除undoの手順を4言語に揃える"></a>
## Alinear reemplazo de audio congelado, descongelación y deshacer

En develop `65607744`. Las cuatro ediciones incorporaron reemplazo de audio, descongelación individual y en lote, edición congelada, guardado condicional, deshacer y rehacer. Hasta edición congelada no hubo texto de reserva y coincidieron 16 bloques. Los pendientes bajaron de 423 a 333. `check-host.py` cotejó 16 etapas y tres conflictos en JavaScript y Python y restauró los ZIP de descongelación en lote con deshacer y rehacer. Seguían envíos MIDI, captura DAW, `check-signal.py` y regresiones. No se completaron captura independiente ni las cuatro páginas. La publicación formal seguía en espera. [Ejemplo de reemplazo y deshacer](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="track-freezeの検査と保存候補を4言語に揃える"></a>
## Alinear validación y candidatos de guardado de Track Freeze en cuatro idiomas

En develop `58ac3c11`. Las cuatro ediciones generan secciones de declaraciones de congelación, comprobación WAV en ZIP, candidatos condicionales y dependencias Portable DSP. El tramo no tenía traducciones pendientes y coincidieron seis bloques. En toda la guía los pendientes bajaron de 552 a 423. Pasaron las pruebas comunes JavaScript y Python: 18 declaraciones, 11 WAV, 30 congelaciones, 10 reemplazos, 15 descongelaciones y nueve en lote. Seguían reemplazo, descongelación y guardado y deshacer del host con `check-host.py`. No se completaron la generación total ni la captura en DAW independiente. La publicación formal seguía en espera. [Original y ejemplos de Track Freeze](../examples/sdk/track-freeze/README.md)

<a id="再読込のci通過を記録しsdkとcの入口を4言語で揃える"></a>
## Registrar la CI de recarga y alinear las guías iniciales de SDK y C++

En develop `11f3742a`. Pasaron recarga entre procesos en Windows (145957937376) y verificación Linux (145958325014). Las guías SDK y C++ cubren Portable DSP autónomo, ZIP fuente, compilación VST3 y verificación de audio en cuatro idiomas. Se completaron 39 segmentos de dos páginas y se verificaron diferencias y ocho enlaces al regenerarlas. Los binarios no cambiaron. Seguía revisar la guía Track Freeze por sección. DAW independientes y AAX sin verificar. La publicación formal seguía en espera. [Evidencia de GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/artifacts/15970358611)

<a id="project-syncを別プロセスで再読込する"></a>
## Recargar Project Sync en un proceso separado

En develop `1e91e8d3`. El host cierra el editor e inicia otro proceso Node.js, restaura la partitura desde SQLite y renueva suscripciones de notas y alturas. VST3 nativo pasó nueve etapas y los OSTFP coincidieron byte a byte. Sin registro SQLite falló recargar aunque estuviera el OSTFP. Pasaron verificación sin conexión y cuatro regresiones. Se añadieron diez textos ingleses que bloquearon Ubuntu CI; pasaron las cuatro ediciones objetivo y 195 figuras. En el repositorio seguían faltando 12,583 segmentos. Seguían CI Windows y Linux e inventario SDK por página. DAW independientes y AAX sin verificar. La publicación formal seguía en espera. [Procedimiento del host de referencia](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="project-syncの記録と検証スクリプトをgithub-actionsで照合した"></a>
## Cotejar registros Project Sync y el verificador en GitHub Actions

En develop `a15abce6`. Pasaron VST3 nativo Windows (145956293548) y la verificación Linux (145956679803). Coincidieron registro, dos OSTFP, commit de origen y SHA-256 del verificador. Seguía trasladar la recarga a otro proceso Node.js y restaurar desde SQLite tras cerrar el primero. DAW independientes y AAX sin verificar. La publicación formal seguía en espera. [Evidencia de GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609692203/artifacts/15970940969)

<a id="project-syncの記録を取得元のコミットと照合する"></a>
## Cotejar los registros de Project Sync con su commit de origen

En develop `1acfec95`. GitHub Actions pasó VST3 nativo Windows y nueve etapas sin conexión en Linux. Registro y verificación añadieron `--source-commit` para cotejar commit Git y SHA-256 del verificador. VST3 local verificó nueve etapas y dos OSTFP. Cuatro regresiones cotejaron informes anteriores y rechazaron commit o script distinto. Se actualizaron cuatro idiomas. Seguía la CI con esta comprobación. DAW independientes sin verificar. La publicación formal seguía en espera. [CI de Windows y Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609445820)

<a id="windows-ciで実vst3のproject-sync記録を取りlinuxで照合する"></a>
## Capturar registros Project Sync de VST3 en Windows CI y verificar en Linux

En develop `447f53c7`. CMake añadió una opción para compilar el VST3 de perfil de edición y su cargador. CI Windows ejecuta nueve etapas y guarda informe y tres salidas; CI Linux los descarga y verifica. En Windows local se compiló el perfil, cargador y VST3 de ganancia con MSVC y pasaron nueve etapas y comprobación sin conexión. Se actualizaron cuatro idiomas. Pasó CI previa en tres sistemas. El trabajo Windows nuevo, la verificación Linux y DAW independientes seguían sin comprobar. La publicación formal seguía en espera. [Instrucciones de CI y prueba](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="実vst3の提案と参照ホストのproject-sync記録を照合する"></a>
## Cotejar propuestas VST3 nativas y evidencia Project Sync del host de referencia

En develop `ba477a1e`. Se conectó al verificador externo el host SDK TypeScript y SQLite. VST3 nativo Windows produjo una propuesta de velocidad. Dos clientes ejecutaron nueve etapas de suscripción, avisos, permisos, deshacer, rehacer y recarga. Se exportaron dos OSTFP de SQLite y se reverificaron con el registro. Pasaron cuatro regresiones y CI previa en tres sistemas. Se actualizaron cuatro idiomas. No se ejecutaron aún la CI nueva del host ni DAW independientes. Seguía la cobertura CI con VST3 nativo del perfil de edición. La publicación formal seguía en espera. [Procedimiento del host de referencia](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="独立dawのproject-sync記録をオフラインで検証する"></a>
## Verificar sin conexión evidencia Project Sync de un DAW independiente

En develop `f708c3a7`. El comprobador conserva avisos validados y dos OSTFP mediante `--artifacts` y verifica con `--verify-evidence` sin abrir DAW. Pasaron cuatro regresiones en Windows. Se rechazaron SHA-256 de archivo incorrecto, WAV alterados aun con SHA-256 actualizado y cambios en los avisos del informe. Se actualizaron CI y guías en cuatro idiomas. Pasó la CI previa en tres sistemas. Nueva CI y mediciones de DAW independientes sin verificar. Seguía cotejar ambas. La publicación formal seguía en espera. [Procedimiento de verificación sin conexión](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="project-syncの保存試験とノート編集を4言語で揃える"></a>
## Alinear pruebas de guardado y edición de notas de Project Sync

En develop `50e9bd39`. Las cuatro ediciones cubren los comandos de guardado y deshacer y el traspaso de permisos de edición de notas y vistas de solo altura. Cada una conserva las 36 figuras y se cotejaron destinos y enlaces. Se resolvieron los 63 segmentos restantes. VST3 nativo en Windows con Core y OSTFP en ambos SDK verificó notas y alturas tras recargar, deshacer byte a byte y edición de velocidad tras rehacer. Pasó CI previa en tres sistemas. Seguía revisar herramientas de host independiente y sus requisitos de evidencia. DAW independientes sin verificar. La publicación formal seguía en espera. [Edición de notas y vistas de solo altura](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607798778)

<a id="walで購読範囲を絞った後の編集と保存を4言語で揃える"></a>
## Alinear la edición tras restringir una suscripción WAL

En develop `269bc804`. Las cuatro ediciones cubren pasar a solo altura, rechazar la suscripción antigua y continuar con otra tras recargar. Se movieron diagramas a sus secciones y se cotejaron figuras y enlaces. Los segmentos pendientes bajaron de 108 a 63. VST3 nativo Windows y ambos SDK revisaron rechazo de propuestas antiguas o de solo lectura, conflicto tras recargar, reversión del recibo y guardado tras recarga explícita. Pasó CI previa en tres sistemas. Seguían editar notas, conservar vistas de altura y revisar traducciones restantes. DAW independientes sin verificar. La publicación formal seguía en espera. [Cambio de suscripción](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607466689)

<a id="walの保存結果とundoredoの同期を4言語で揃える"></a>
## Alinear guardado WAL y sincronización de deshacer y rehacer en cuatro idiomas

En develop `52ba3fb6`. Las cuatro ediciones explican lecturas WAL antiguas y nuevas, fallo al escribir el recibo y guardados de deshacer y rehacer que restauran contenido idéntico. Se cotejaron cuatro diagramas y enlaces existentes. Los segmentos pendientes bajaron de 135 a 108. VST3 nativo Windows y ambos SDK revisaron lecturas durante dos guardados, reversión del recibo y un reintento, deshacer y rehacer con IDs distintos, avisos tardíos y vistas de ambos Tools. Pasó CI previa en tres sistemas. Seguían cambio de suscripción WAL, rechazo tras revocar y conflicto tras recargar. DAW independientes sin verificar. La publicación formal seguía en espera. [Diagramas WAL](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607152623)

<a id="条件付き保存と確定記録の照合を4言語で揃える"></a>
## Alinear guardados condicionales y verificación de recibos confirmados

En develop `623cea01`. Las cuatro ediciones cubren recarga tras otro guardado, lectura de un recibo previo y cuándo SQLite muestra juntos contenido y recibo. Se incorporaron tres secuencias y se cotejaron figuras y enlaces. Los segmentos pendientes bajaron de 171 a 135. VST3 nativo Windows y ambos SDK revisaron interrupciones, contenido idéntico con IDs distintos, guardados simultáneos con el mismo ID y confirmación y reversión durante lectura. Pasó CI previa en tres sistemas. Seguían lecturas y escrituras WAL y reversión del recibo. DAW independientes sin verificar. La publicación formal seguía en espera. [Diagrama del recibo confirmado](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606833117)

<a id="ビュー生成に失敗した編集undoredoの再試行を4言語で揃える"></a>
## Alinear el reintento cuando falla una vista al editar, deshacer o rehacer

En develop `24623458`. Las cuatro ediciones cubren revisión, historial, OSTFP guardado y apertura en otro proceso si falla una vista. Se añadió un diagrama de reintento y publicación a ambos Tools y se cotejaron enlaces y figuras. Los segmentos pendientes bajaron de 207 a 171. VST3 nativo Windows y ambos SDK verificaron conservar estado, actualizar una vez al reintentar, cambiar el historial de rehacer al confirmar velocidad y releer notas y WAV desde otro proceso. Pasó CI previa en tres sistemas. Seguían guardados condicionales y recibos entre procesos. DAW independientes sin verificar. La publicación formal seguía en espera. [Diagrama de reintento](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606500756)

<a id="redo後の保存競合とtoolの同期を4言語で説明する"></a>
## Explicar en cuatro idiomas el conflicto tras rehacer y la sincronización del Tool

En develop `d50958f3`. Las cuatro ediciones cubren revisión de trabajo, suscripciones, recarga explícita y deshacer si otro proceso guarda tras rehacer. Se añadió un diagrama y se cotejaron figuras y enlaces. Los segmentos pendientes bajaron de 246 a 207. VST3 nativo Windows y ambos SDK revisaron conflictos, suscripciones al recargar, avisos tardíos, cambios de permisos y vistas antiguas tras deshacer. Pasó CI previa de Windows, macOS y Linux. Seguían fallo de vista y reintento de deshacer y rehacer. DAW independientes sin verificar. La publicación formal seguía en espera. [Conflicto de guardado tras rehacer](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605998665)

<a id="外部ホストの公開パラメーターidで保存試験を実行する"></a>
## Probar el guardado con el ID público de un parámetro del host externo

En develop `37b8df78`. La prueba de guardado, reinicio y deshacer añadió `--gain-id`. Un host JavaScript sin etiquetas semánticas usó IDs propios y los VST3 y CLAP nativos usaron IDs públicos explícitos al guardar. Ambos registros pasaron sin conexión. Se rechazaron IDs intercambiados o vacíos e instancias ajenas. La recuperación inicial anterior pasó CI de macOS, Windows y Linux. Se actualizaron cuatro idiomas. Seguían CI nueva y conexión de DAW independientes. La publicación formal seguía en espera. [Especificar el ID](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

<a id="初回書き出しが中断したostfpを復旧する"></a>
## Recuperar una exportación inicial OSTFP interrumpida

En develop `2261a2e7`. Si se interrumpe la primera exportación tras confirmar SQLite, la recuperación coteja el recibo inicial y el temporal conservado. Pasaron cuatro interrupciones Windows, las de guardado inicial y deshacer con VST3 y CLAP, siete etapas directas y reverificación. Se rechazaron temporales alterados, interrupción previa al commit y borrado posterior del guardado. Pasaron cuatro verificaciones previas de AUv3, Windows y Linux. Quedaban la primera exportación macOS nueva y DAW independientes. Seguía la CI. La publicación formal seguía en espera. [Procedimiento de recuperación](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

<a id="auv3をostfp直接保存とundo中断の共通試験に接続する"></a>
## Incluir AUv3 en guardado directo OSTFP y deshacer interrumpido

En develop `f38ef698`. Los adaptadores AUv3, VST3 y CLAP comparten argumentos de guardado directo y recarga. La CI macOS añadió guardado nativo directo y deshacer interrumpido, y Linux coteja evidencias directas de Windows y macOS. En Windows se comprobaron dos unitarias de almacenamiento, interrupción VST3 y CLAP nativos, arranque del comando AUv3 e instrucciones en cuatro idiomas. Pasaron Windows, macOS y Linux previos. La CI AUv3 nueva y la reverificación directa seguían pendientes. No se verificaron DAW independientes. La publicación formal seguía en espera. [Procedimiento de prueba AUv3](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605083741)

<a id="実vst3clapでundoの保存中断と再起動を照合する"></a>
## Cotejar guardado interrumpido de deshacer y reinicio con VST3 y CLAP

En develop `2de26a7e`. CI Windows añadió interrumpir la exportación justo tras confirmar deshacer. En local, la solicitud original y el reintento exigieron recarga. El OSTFP recuperado coincidió con los bytes previos y volvió el PCM de ambas pistas. Tras reiniciar no se reutilizaron propuestas, recibos ni historial. La CI Windows previa falló al cargar SDK después del almacenamiento. Se corrigió el orden y se repitieron dos pruebas de almacenamiento y las nativas sin ajustes de entorno Python. Se actualizaron cuatro idiomas. Pasó AUv3 macOS previo. Quedaban CI nueva y DAW independientes. La publicación formal seguía en espera. [Procedimiento de prueba](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [CI Windows anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604792830/job/145940858599)

<a id="中断したostfpの書き出しを保存記録から復旧する"></a>
## Recuperar una exportación OSTFP interrumpida con el recibo

En develop `df063825`. El ejemplo de escritor único añadió recuperación explícita comparando el OSTFP anterior al guardado con el recibo confirmado. Pasaron dos interrupciones, siete etapas directas de VST3 y CLAP Windows y la reverificación. Al interrumpir la exportación tras confirmar SQLite, la recarga normal rechazó la discrepancia. La recuperación cotejó salida al 25% y PCM de la otra pista. Pasó la CI previa de Windows, macOS y evidencia. Quedaban la CI nueva, DAW independientes y recuperación inicial o con varios escritores. Seguía CI Windows. La publicación formal seguía en espera. [Procedimiento de recuperación](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604464361)

<a id="実vst3clapで直接保存したostfpを開き直す"></a>
## Reabrir un OSTFP guardado directamente con VST3 y CLAP nativos

En develop `2b37e934`. El adaptador añadió guardado directo OSTFP. Un SQLite contiguo registra revisión y recibos. Al reabrir se comprueba el OSTFP antes de restaurar plugins nativos. Windows pasó siete etapas directas, reverificación y la ruta SQLite existente. Se rechazó la recarga con un byte distinto o sin registro SQLite. Se actualizaron cuatro idiomas y CI Windows. Pasaron AUv3 macOS previo y evidencia de ambos sistemas. Quedaban nueva CI y DAW independientes. Seguía cotejar guardado directo en Windows CI. La publicación formal seguía en espera. [Procedimiento de reproducción](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Prueba anterior de macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604101985/job/145938682067)

<a id="ostfpの保存と再起動を実ファイルの証跡で照合する"></a>
## Cotejar el guardado y reinicio OSTFP con evidencia de archivos

En develop `28134af2`. Las pruebas estrictas verifican identidad de archivo y cotejan el OSTFP directo con el archivo final declarado. Windows ejecutó siete etapas VST3 y CLAP nativas con SQLite hasta reinicio y deshacer, reverificación y pruebas JavaScript predeterminadas. El guardado directo se comprobó con evidencia construida. Se rechazaron cinco casos: archivo ausente, vacío, informe solo en memoria, sobrantes tras fallo y hash directo incorrecto. Se actualizaron cuatro idiomas. Seguían evidencia macOS AUv3 y un host externo de guardado directo. DAW independientes sin verificar. La publicación formal seguía en espera. [Procedimiento de verificación](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="マルチプラグイン操作の現状と共通ホスト契約を整理する"></a>
## Documentar el soporte multiformato y el contrato de host común

En develop `8506af22`. La revisión cubrió referencias VST3, CLAP y AUv3, canal JSON local, MCP y condiciones de publicación AAX. El diseño documentó responsabilidades del contrato, host, adaptador y cliente y propuestas IA, aprobación y recuperación. Fue un estudio sin cambios de SDK ni normativos. Quedaban sin verificar las mediciones de DAW independientes y condiciones de host independiente AAX. Seguía cotejar evidencia de guardado, reinicio y deshacer con `check_parameter_checkpoint.py --host-adapter`. La publicación formal seguía en espera. [Notas de investigación y diseño](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="ネイティブ通知の振り分けと再接続後の提案を4言語で揃える"></a>
## Alinear el reparto de avisos nativos y las propuestas tras reconectar

En develop `f79adfc2`. Las cuatro ediciones cubren el reparto por token de conexión y las condiciones para aplicar propuestas tras reconectar. Ambos SDK probaron VST3 nativo en Windows. Un Tool reconectado mientras espera rechaza avisos y propuestas anteriores y lee una vez la revisión nueva. Coincidieron los miembros ZIP guardados y deshacer. Se cotejaron cuatro diagramas y 20 enlaces por idioma. Los segmentos pendientes bajaron de 282 a 246. [Repartir avisos nativos](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment) · [Aplicar una propuesta tras reconectar](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="手元の編集を破棄して保存済みostfpを開く手順を揃える"></a>
## Alinear el procedimiento para descartar cambios y reabrir OSTFP

En develop `324aafec`. Las cuatro ediciones documentan descarte y recarga explícitos. Si la recarga tiene éxito, publica a suscriptores, limpia deshacer y rehacer anteriores y conserva el token de guardado de esa lectura. Una confirmación obsoleta o un fallo de vista conserva la sesión. Se incluyeron los ejemplos VST3 Windows y Node.js entre procesos al cotejar tres secuencias, tres literales de API y comandos y 21 enlaces por idioma. Los segmentos pendientes bajaron de 312 a 282. [Especificación de descarte y recarga](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="保存管理プロセスの停止からの復旧を4言語で揃える"></a>
## Alinear la recuperación tras detenerse el coordinador en cuatro idiomas

En develop `166c5252`. Las cuatro ediciones explican consultar por separado el recibo original y el OSTFP actual tras detenerse el coordinador, y reintentar el ZIP retenido con ID y revisión originales. Se cotejaron dos secuencias y 21 enlaces por idioma. Los SDK en Windows coincidieron en ocho casos de parada, cinco de ZIP retenido y ambos órdenes para ZIP idénticos con IDs distintos. Los segmentos pendientes bajaron de 333 a 312. [Recuperar tras detenerse el coordinador](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops) · [Reintentar con el ZIP retenido](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="project-syncの再読込と保存応答の回復を4言語で揃える"></a>
## Alinear recarga Project Sync y recuperación de respuestas de guardado

En develop `921d6da3`. Las cuatro ediciones explican conservar la revisión de almacenamiento al recargar OSTFP y recuperar una respuesta perdida. Distinguen un guardado confirmado cuya respuesta se perdió de otro ID que guardó bytes ZIP idénticos. Por idioma se cotejaron tres secuencias, 22 enlaces locales y destinos de encabezado existentes. Los segmentos pendientes bajaron de 360 a 333. Pasó la verificación anterior de AUv3 y evidencia de guardado. [Especificación de recarga](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward) · [Recuperar respuesta de guardado](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="project-syncの購読切り替えと外部dawの検証手順を揃える"></a>
## Alinear cambios de suscripción de Project Sync y verificación de DAW externos

En develop `e9e6276a`. Las cuatro ediciones documentan sustituir suscripciones, conectar otro lector VST3, descartar avisos pendientes antiguos y comparar registros de guardado y recarga de un DAW externo. Se conservaron las anclas. Se cotejaron dos diagramas de secuencia y verificación y 24 enlaces por idioma. Los segmentos pendientes de Project Sync bajaron de 384 a 360. Pasó la verificación anterior de AUv3 y evidencia de guardado. [Verificar cambio de suscripción](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change) · [Verificar un DAW externo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#check-an-external-daws-project-sync-trace)

<a id="parameter-catalog全体を4言語で再生成できるようにする"></a>
## Permitir regenerar todo el catálogo de parámetros en cuatro idiomas

En develop `395d4408`. Las cuatro ediciones incluyen propuestas tipadas, reparto a varios dispositivos, automatización por bloques y vistas tras guardar. Se resolvieron 177 segmentos y se regeneraron las cuatro ediciones. Se cotejaron 15 encabezados, 169 literales de API y JSON y 31 enlaces locales por idioma y 21 referencias entrantes. Pasó la verificación anterior de AUv3 y guardado; la distribución Ubuntu se detuvo en la comprobación global de traducciones. [Catálogo de parámetros](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="パラメーターの識別と値の変換を4言語で揃える"></a>
## Alinear identificación y conversión de parámetros en cuatro idiomas

En develop `edcdece3`. La introducción del catálogo concuerda con las revisiones de proyecto y catálogo, los cuatro permisos de lectura, escritura, automatización y modulación, valores numéricos, booleanos y de opción, conversión lineal y límite de 65,536 bytes. Se cotejaron 38 literales de API y JSON, diez filas, el cambio de idioma y los enlaces. Los segmentos pendientes bajaron de 264 a 177. Pasó la verificación anterior de AUv3 y evidencia de guardado. [Identidad y capacidades](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#identity-and-capabilities)

<a id="保存点の置き換えとvst3提案の7項目を4言語で揃える"></a>
## Alinear el reemplazo guardado y los siete campos de propuesta VST3

En develop `462e862b`. El catálogo alinea el reemplazo de un punto guardado con la especificación. Una tabla enumera siete campos, entre ellos revisión como cadena decimal positiva, SHA-256 en minúsculas y valores normalizados anterior y nuevo. Se detallan seis campos enviados al Tool VST3, siete devueltos y las condiciones para confirmar y deshacer. En cuatro idiomas se cotejaron 13 literales y cuatro enlaces de reproducción. Los segmentos pendientes bajaron de 336 a 264. Pasó la verificación anterior de AUv3 y evidencia de guardado. [Especificación de reemplazo](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

<a id="保存済みオートメーションの挿入と削除を4言語で参照できるようにする"></a>
## Documentar en cuatro idiomas la inserción y eliminación de automatización guardada

En develop `375f75e6`. Las secciones de inserción y eliminación de puntos guardados del catálogo concuerdan con la especificación sobre ticks libres, valores retenidos, guardado condicional, conflictos y vistas tras deshacer. Se cotejaron 25 literales de API y JSON y cuatro enlaces de reproducción en cada idioma. Los segmentos pendientes bajaron de 438 a 336. Pasó la verificación anterior de AUv3 y evidencia de guardado. [Especificación de inserción](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-insertion) · [Especificación de eliminación](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-removal)

<a id="時間指定レンダーとpcm取得の契約を4言語で読めるようにする"></a>
## Documentar renderizado temporizado y recuperación de PCM en cuatro idiomas

En develop `2a96d7ac`. Las ediciones del catálogo en cuatro idiomas añadieron rampas lineales, consulta de ofertas temporizadas y PCM superior al límite en línea. Se conservaron las secciones previas y se cotejaron 62 literales de API y JSON, tres destinos de encabezado y enlaces a la prueba de referencia en cada idioma. Faltaban 438 segmentos del catálogo completo. Pasó la verificación anterior de evidencia AUv3, Windows y macOS. [Especificación de rampas lineales](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

<a id="ostf-toolsの保存と再起動の手順を4言語で更新する"></a>
## Actualizar en cuatro idiomas los procedimientos de guardado y reinicio de OSTF Tools

En develop `b08cfe9f`. Las guías en inglés, japonés, español y chino simplificado incorporaron evidencia de conflictos durante la aprobación, consulta de resultados, cotejo de dispositivos guardados y dos arranques desde la misma versión. Las cuatro conservan los comandos de prueba y no faltaban segmentos de la guía. Pasaron la CI macOS con AUv3 nativo y la verificación en Linux de evidencia de Windows y macOS. [Procedimiento de prueba](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [CI de AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925459254) · [Revalidar la evidencia de guardado](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925797418)

<a id="同じ保存版の再起動結果をオフラインで検証する"></a>
## Verificar sin conexión el reinicio desde la misma versión

En develop `56641aa9`. La evidencia de revisión 4 registra propuestas, rechazo, consulta de resultados, PCM, revisión guardada e identidad OSTFP al abrir el mismo paquete dos veces. La verificación rechazó cuatro alteraciones de resultado, recibo, PCM y hash OSTFP en los registros Windows. Se corrigió un problema de CI de AUv3 con varios parámetros seleccionando ganancia por su ID semántico publicado. [Procedimiento de reproducción](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="同じ保存版を開き直しても前の提案を拒否する"></a>
## Rechazar propuestas anteriores al reabrir la misma versión guardada

En develop `bf016ddf`. VST3 y CLAP en Windows reprodujeron la aplicación de una propuesta anterior al reabrir el mismo OSTFP. El host de referencia emite una identidad nueva en cada arranque. En el host nuevo la propuesta anterior devuelve `wrong-target`. No cambian resultados, versión guardada, SHA-256 del OSTFP ni audio. La evidencia nativa pasó a revisión 3 y se mantuvo la verificación de registros anteriores. [Procedimiento de reproducción](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="承認中に別のクライアントが保存したostfpを保つ"></a>
## Conservar el OSTFP que otro cliente guardó durante la aprobación

En develop `93e5b2c0`. Mientras un cambio VST3 por MCP esperaba aprobación, otro cliente del host cambió la ganancia CLAP del 50% al 12.5%. La propuesta VST3 aprobada quedó `stale` y solo el cliente que confirmó CLAP recuperó el resultado. Reabrir el OSTFP con otra instancia CLAP confirmó audio al 12.5%. Deshacer CLAP restauró byte a byte el OSTFP anterior. Windows cotejó el diario de reversión SQLite y WAL. [Procedimiento de reproducción](../examples/sdk/tools-editing/README.md#use-one-client-for-vst3-and-clap)

<a id="mcp経由で承認中の値の競合を確認する"></a>
## Verificar un cambio concurrente de valor durante la aprobación MCP

En develop `ebb3e1e3`. Otro proceso MCP reprodujo un cambio de ganancia durante la aprobación en VST3 y CLAP. La propuesta anterior devolvió `isError: true` y `stale`, conservando el valor cambiado. Se cotejaron la revisión confirmada, la otra instancia, la consulta del resultado y el efecto en deshacer. Se actualizó en el ejemplo AUv3 el enlace a la referencia Python trasladada. [Procedimiento de prueba MCP](../examples/sdk/tools-editing/README.md#use-one-client-for-vst3-and-clap)

<a id="承認中に変わったプラグインの値を保持する"></a>
## Conservar el valor del plugin si cambia durante la aprobación

En develop `dd199efd`. Una prueba cambia la ganancia del host al 12.5% durante la aprobación de OSTF Tools. La propuesta del 25% pasó a `stale` al comprobarla tras aprobar, conservando el 12.5% y la otra instancia. VST3 y CLAP nativos en Windows confirmaron que el rechazo no dejó revisión confirmada, resultado ni entrada de deshacer. Se añadieron el mismo caso y la comparación PCM a la CI macOS de AUv3. [Procedimiento de reproducción](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="古い提案と要求idの再利用を共通試験で照合する"></a>
## Comprobar propuestas antiguas y reutilización de ID en la prueba común

En develop `ce9e6980`. Se añadieron dos casos a la prueba común de ganancia. Reenviar una propuesta aplicada con otro ID devuelve `stale` sin guardar resultado. Usar el mismo ID para otra propuesta validada devuelve `request-id-conflict` y el resultado original se puede recuperar. VST3 y CLAP en Windows y el host JavaScript cotejaron revisiones, muestras de reproducción y deshacer. AUv3 macOS usa la misma prueba y quedaba verificarla en la CI actualizada. [Procedimiento de reproducción](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="開発記録19012000を参照できるようにする"></a>
## Recuperar el acceso a los registros 1901–2000

Desde `21d5e8e3` en develop, los cuatro índices enlazan con los registros 1901–2000. La página japonesa conserva el texto original y la inglesa incluye la verificación registrada en aquel momento. Las páginas en español y chino simplificado resumen cada entrada y enlazan a su evidencia en el mismo commit. El siguiente paso es cotejar las páginas faltantes y los enlaces existentes. [Índice del historial](PROGRESS.md)

<a id="最近の開発記録を4言語で復元する"></a>
## Recuperar el historial reciente

Desde `784500a1` en develop, el generador puede actualizar un archivo del historial sin renumerar los anteriores. Los cuatro índices enlazan los registros 2001–2023 sobre Portable DSP, la audición de Phrase y la persistencia de Tools. Se conservaron las filas anteriores. El siguiente paso es comprobar los archivos restantes de la misma manera. [Índice del historial](PROGRESS.md)

<a id="portable-dspの4言語マニュアルを揃える"></a>
## Sincronizar los cuatro manuales de Portable DSP

Desde `d87902be` en develop, los cuatro manuales cubren paso de banda, rechazo, EQ de campana, WAV de 24 bits, consulta de formatos por MCP y reproducción de OSTFP. Se comprobaron 321 bloques de código, 231 anclas de origen y 351 enlaces locales, incluidos los selectores de idioma. La comprobación exige que los ejemplos y las anclas coincidan con el original. Pasaron las pruebas de distribución de Windows y macOS y las de Portable DSP. Ubuntu se detuvo en la comprobación global de traducciones: faltaban 14.365 de 49.503 segmentos. Después se cotejará el historial generado con las ediciones existentes. [Manual de Portable DSP](../sdk/portable-dsp/README.md) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

<a id="sdkの4言語apiリファレンスを再生成する"></a>
## Regenerar las referencias de la API del SDK

Desde `02e56c56` en develop, se revisaron los textos de automatización guardada, Providers de generación, compás y validación de candidatos. Las 164 páginas generadas no tenían traducciones pendientes. Se comprobaron nombres, ejemplos, selectores de idioma y 63.331 enlaces locales. Las cuatro guías de operaciones incluyen seis resúmenes de congelación y enlazan a los contratos y ejemplos originales. Pasaron Portable DSP y la distribución de Windows y macOS; Ubuntu se detuvo en la comprobación global de traducciones. Quedan la guía completa y el historial. El siguiente paso es cotejar el manual de Portable DSP. [Referencia de la API por idioma](../../../../sdk/reference/README.es.md) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

<a id="music-generation-engineの4言語資料を文書索引につなぐ"></a>
## Enlazar las cuatro ediciones de Music Generation Engine

Desde `2f07cc3a` en develop, las cuatro ediciones existentes se registran como un documento. Al dejar de recopilar sus fuentes por duplicado, las traducciones pendientes bajaron de 18.802 a 15.946. Se comprobaron los cuatro índices, los selectores, diez anclas comunes, los enlaces locales y los enlaces de la API hacia cada idioma. Aún faltan traducciones y páginas de historial, y quedan ejemplos antiguos. Se restaurarán las demás ediciones a partir del catálogo. [Propuesta de diseño](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="wavツールの対応形式をmcpから取得する"></a>
## Consultar los formatos WAV por MCP

Desde `2e2545ae` en develop, `tools/list` publica los formatos de entrada y salida de los filtros y las herramientas WAV independientes. Pasaron las pruebas de ambos servidores en Windows. Identificaron PCM de 24 bits en 32 como solo de entrada y la inspección como una operación sin formato de salida. Portable DSP en Ubuntu pasó la prueba anterior de PCM de 24 bits en 32. Tras corregir los enlaces de API, pasaron Windows y macOS. Ubuntu superó el empaquetado y luego se detuvo con 18.715 segmentos sin traducir. Después se cotejará esa diferencia con el catálogo anterior. [Consulta de formatos](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593450748/job/145904919802)

<a id="32ビット枠に格納された24ビットwavを処理する"></a>
## Filtrar WAV de 24 bits en un contenedor de 32 bits

Desde `b9d4fe74` en develop, cinco filtros WAV admiten 24 bits válidos en PCM WAVE_FORMAT_EXTENSIBLE de 32 bits. Escriben PCM24 empaquetado e indican `sourceContainerBits: 32`. En Windows con Python 3.12, la CLI y MCP generaron archivos idénticos para la misma señal en ambos contenedores. Se rechazaron PCM de 32 bits, relleno no nulo y entradas truncadas sin escribir salida. Pasaron las pruebas de las DLL anterior y actual. El siguiente paso es comprobar GitHub Actions y armonizar los formatos declarados con las herramientas existentes. [Guía de uso](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

<a id="python-apiリファレンスのサンプル参照を更新する"></a>
## Actualizar los enlaces a ejemplos de la API Python

Desde `3e684023` en develop, se regeneraron los enlaces a las líneas de ejemplo de `inspect_native_ostfp_candidate` y `render_portable_dsp_serial`. Windows reprodujo el fallo de distribución antes de la corrección y después pasó la comprobación de solo lectura con `tools/check_public_api_index.mjs`. El siguiente paso es comprobar la distribución y PCM24 en CI. [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="ハイパスとローパスで24ビットwavを処理する"></a>
## Procesar PCM24 con filtros paso alto y paso bajo

Desde `d7f8a48f` en develop, paso alto y paso bajo aceptan y escriben PCM24 empaquetado. En Windows, con 481 fotogramas estéreo, el paso bajo conservó valores de continua con signo menores que un paso PCM16 y el paso alto los eliminó. Los bloques de 256 fotogramas en CLI y 127 en MCP dieron archivos idénticos con ambas DLL. Pasó Portable DSP; la distribución detectó texto obsoleto en la API Python de audio. Se comprobará con `tools/check_public_api_index.mjs`. [Guía de uso](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463708) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="3種類のフィルターで24ビットwavを処理する"></a>
## Procesar PCM24 con tres filtros WAV

Desde `2d9cb5e6` en develop, el EQ de campana, el rechazo y el paso de banda admiten PCM24 empaquetado en CLI y MCP local. En Windows, paso de banda conservó la señal mono menor que un paso PCM16, con resultados idénticos en bloques de 257 y 1024 fotogramas. Se comprobaron el relleno RIFF impar, la derivación de 0 dB idéntica, la atenuación del rechazo y la ausencia de salida si la entrada estaba truncada. PCM16 pasó con ambas DLL y Ubuntu pasó la reproducción OSTFP. Después se reutilizará esta E/S en paso alto y paso bajo. [Uso de PCM24](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47592487054/job/145901833356)

<a id="バンドパスをostfpに保存して再生する"></a>
## Reproducir un paso de banda en OSTFP

Desde `45ca264b` en develop, la comparación Biquad incluye `--band-pass`. En Windows Python y JavaScript coincidieron en 4.800 fotogramas estéreo Float64 a 48 kHz, y el redondeo a Float32 coincidió con la ABI de C. Con Q 5 se midieron 0,000 dB a 1200 Hz y −28,092 dB a 6000 Hz. Ambos validadores dieron cero diagnósticos y pasaron las tres comparaciones Python previas. Se comprobará Ubuntu y el uso compartido de E/S PCM24. Queda pendiente una DAW independiente. [Procedimiento de comparación](../sdk/portable-dsp/README.md#band-pass-biquad-project)

<a id="バンドパスをwavとローカルmcpから使う"></a>
## Añadir paso de banda para WAV y MCP

Desde `c40c753e` en develop, la CLI WAV PCM16 y `portable_dsp_wav_band_pass` en MCP aíslan una banda. En Windows con estéreo a 48 kHz se midieron 0,000 dB a 1200 Hz y −28,099 dB a 6000 Hz. La CLI con bloques de 1024 fotogramas y MCP con 257 produjeron WAV idénticos. Se verificaron valores inválidos, protección frente a sobrescritura y ausencia en la DLL anterior. Pasó el CI nativo de Ubuntu, Windows y macOS. El siguiente paso es añadir reproducción OSTFP en `examples/sdk/compare-high-pass-biquad.py`. [WAV y MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591945506)

<a id="portable-dspで周波数帯を取り出す"></a>
## Diseñar un paso de banda en Portable DSP

Desde `7ccea7f8` en develop, C++, la ABI de C y Python ofrecen diseño de paso de banda. En Windows pasaron 14 pruebas nativas y nueve de Python con cada DLL. A 48 kHz y Q 5, 1200 Hz dio 0 dB dentro de la tolerancia y 6000 Hz conservó menos del 5% de la amplitud. Float32 coincidió para 257 y 1024 fotogramas. Los valores inválidos en C conservaron los coeficientes. La prueba anterior de rechazo OSTFP y MCP pasó en Ubuntu, con trabajos WAV completados en Windows y macOS. Después se comprobará el CI y se conectará WAV. [Ejemplo de paso de banda](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591538708/job/145898831804)

<a id="ノッチフィルターをostfプロジェクトに保存して再生する"></a>
## Reproducir un filtro de rechazo en OSTFP

Desde `2ac10d54` en develop, `--notch` amplía la comparación Biquad. En Windows, Python y JavaScript coincidieron en 4800 fotogramas estéreo Float64 a 48 kHz; el redondeo a Float32 coincidió con la ABI de C. Con Q 1, los últimos 50 ms dieron −92,133 dB a 60 Hz y −1,597 dB a 120 Hz. Los validadores no emitieron diagnósticos y pasaron los ejemplos paso alto y de campana. Queda por comprobar `portable-dsp-standalone` en Ubuntu y una DAW independiente. [Comparación de OSTFP](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

<a id="ノッチフィルターをwavとローカルmcpから使う"></a>
## Aplicar un filtro de rechazo a WAV y por MCP

Desde `053fd2e4` en develop, la CLI PCM16 y `portable_dsp_wav_notch` usan el mismo procesador. En Windows, el RMS a 60 Hz bajó más de 75 dB en los últimos 100 ms de estéreo a 48 kHz; a 120 Hz cambió −0,076 dB. CLI con 1024 fotogramas y MCP con 257 produjeron WAV idénticos. Se verificaron ajustes inválidos, protección frente a sobrescritura y ausencia en la DLL antigua. Pasaron la suite de la DLL antigua y el CI nativo previo en Ubuntu, Windows y macOS. Quedan el CI actual y una DAW independiente. Después se comparará el filtro guardado con `examples/sdk/compare-high-pass-biquad.py` y su complemento JavaScript. [Ejemplo de WAV y MCP](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590570483)

<a id="portable-dspでノッチフィルターの係数を作る"></a>
## Diseñar coeficientes de rechazo

Desde `a6281992` en develop, C++, la ABI de C y Python diseñan el rechazo por frecuencia y Q. En Windows pasaron 14 pruebas nativas y ocho de Python y se comprobó la ausencia en la DLL anterior. A 48 kHz, los últimos 100 ms dieron −153,6281 dB a 60 Hz y −0,0765 dB a 120 Hz en otro canal. El resultado coincidió byte a byte con 257 y 1024 fotogramas. Se mantuvo el hash del OSTFP de campana anterior. Ubuntu pasó la reproducción previa y los validadores de ambos SDK. Después se comprobará el CI y se conectará con WAV y MCP. [Ejemplo de rechazo](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590128450/job/145894312007)

<a id="ピーキングeqをostfプロジェクトに保存して再生する"></a>
## Reproducir el EQ de campana en OSTFP

Desde `757ed729` en develop, `--peaking-eq` guarda coeficientes independientes en un OSTFP de 48 kHz. Dos ejecuciones en Windows produjeron los mismos archivos y muestras. Python y JavaScript coincidieron en los 4800 fotogramas estéreo Float64 y Float32 coincidió con la ABI de C independiente. La ganancia fue +6,000 dB a 1200 Hz y +0,241 dB a 6000 Hz. Ambos validadores dieron cero diagnósticos y pasó el paso alto anterior. Ubuntu pasó el ejemplo anterior de WAV y MCP. Queda probar la nueva reproducción OSTFP en Ubuntu. [Procedimiento de reproducción](../sdk/portable-dsp/README.md#peaking-eq-biquad-project) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589739274/job/145893052590)

<a id="ピーキングeqをwavとローカルmcpから使う"></a>
## Aplicar EQ de campana a WAV y por MCP

Desde `5161b52b` en develop, la CLI PCM16 y MCP local ofrecen EQ de campana. En Windows con estéreo a 48 kHz se midieron +6,000 dB a 1200 Hz y +0,241 dB a 6000 Hz. MCP con 257 fotogramas y CLI con 1024 coincidieron byte a byte. A 0 dB la salida fue idéntica a la entrada. Un centro o Q inválido no escribió un archivo y se conservaron las salidas existentes. La DLL anterior publicó paso alto sin el EQ nuevo. Después se comprobará MCP en Linux y se reproducirán los coeficientes en un Biquad de OSTF. [Entrada WAV y MCP](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589370819/job/145891864809)

<a id="portable-dspでピーキングeqの係数を作る"></a>
## Diseñar coeficientes de EQ de campana

Desde `ea60f838` en develop, `design_peaking_eq` acepta centro, Q y ganancia en C++, la ABI de C y Python. En Windows Release pasaron 14 pruebas nativas y siete de Python. A 48 kHz, +6 dB a 1200 Hz dio aproximadamente 1,995 veces la amplitud de entrada; Float32 coincidió con bloques de 257 y 1024 fotogramas. Se comprobaron ajustes inválidos y redondeo cerca de polos inestables. Pasó la audición anterior de notas cortas en Ubuntu. Se comprobarán Linux y macOS y la conexión con E/S WAV y MCP. [Ejemplo de EQ](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588841263/job/145890187282)

<a id="短いノートを元の長さの中で試聴する"></a>
## Escuchar notas cortas dentro de su duración guardada

Desde `13dff15f` en develop, la audición ajusta el ataque y la liberación comunes a la nota seleccionada más corta. Pasaron 12 pruebas en Windows. Una nota de bajo de 200 fotogramas en el segundo compás de 6/8 usó 100 fotogramas para el ataque y 100 para la liberación. La vía directa y MCP coincidieron en los 90000 fotogramas y hubo silencio tras la nota. Se conservaron los hashes WAV existentes. Después se comprobará en `portable-dsp-standalone`. [Procedimiento de audición](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

<a id="生成したフレーズのパートを選んで試聴する"></a>
## Escuchar partes de una Phrase generada

Desde `39614b13` en develop, la audición directa y MCP aceptan `--part`. Pasaron 11 pruebas en Windows; si una parte no existe, no se escribe salida. En el segundo compás de 6/8 con cambio de tempo, solo el bajo con velocidad dio 90000 fotogramas estéreo idénticos. Se conservaron los hashes de las mezclas completas con y sin velocidad. El diagrama de compases y pistas también sirve para el solo. Ubuntu pasó la audición previa con velocidad. Después se comprobará la selección en `portable-dsp-standalone`. [Procedimiento de audición](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

<a id="試聴でノートのベロシティーを反映する"></a>
## Aplicar la velocidad guardada de las notas

Desde `b270a5d8` en develop, la audición directa y MCP aceptan `--note-velocity`. Pasaron diez pruebas en Windows. El segundo compás de 6/8 con cambio de tempo y velocidades 64 produjo los mismos 90000 fotogramas estéreo PCM16 a 48 kHz con bloques MCP de 257 y directos de 4096. La ganancia normal conservó el hash del WAV. El diagrama sigue siendo válido porque el ajuste solo modifica la ganancia de cada nota. Linux había comprobado las evidencias de Windows y macOS. Después se comparará la audición en `portable-dsp-standalone`. [Procedimiento de audición](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [CI de Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

<a id="再起動後に保存済みデバイスとの対応を照合する"></a>
## Comprobar los vínculos de dispositivos tras reiniciar

Desde `b3569871` en develop, el host nativo enumera los identificadores de canal y dispositivo guardados para cada instancia. En Windows, VST3 y CLAP pasaron guardado, reinicio, deshacer y repetición con `--require-device-bindings`. Se rechazaron registros que compartían, intercambiaban u omitían vínculos conservando los ID de producto. Linux había cotejado el commit de origen y el comprobador de Windows y macOS. Después se comprobarán dos instancias AUv3 del mismo producto y su repetición en Linux. [CI de Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [Procedimiento de verificación](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="公開した検証記録を作成コミットと照合する"></a>
## Cotejar la evidencia publicada con su commit de origen

Desde `7884dc3a` en develop, `--source-commit` registra el SHA de fabricación en ambos hosts de CI. Linux comprueba ese SHA y la identidad del archivo del verificador. En Windows, VST3 y CLAP registraron y comprobaron el SHA de prueba y rechazaron cambios del SHA o hash del comprobador. Los registros previos siguen funcionando en el modo predeterminado. El trabajo Linux anterior reprodujo evidencias de Windows y macOS. Después se revisará el CI con SHA y el mismo método en otro host. [CI de Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)
