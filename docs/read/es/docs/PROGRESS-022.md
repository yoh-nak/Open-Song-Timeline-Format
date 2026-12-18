<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-022.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-022.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-022.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-022.md)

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

[Todos los registros](PROGRESS.md) · 2101–2200

<a id="進捗アーカイブ014の全100件を4言語の索引に掲載"></a>
## Incluir las 100 entradas del archivo 014 en los cuatro índices

Se tradujeron los registros 1390–1400 sobre propuestas VST3, conflictos de guardado tras deshacer y rehacer y reproducción de avisos en VST3 Windows. Las 100 entradas del archivo 014 se incorporaron a los cuatro índices. Seguía el archivo 021 desde 2025. La publicación formal seguía en espera.

<a id="進捗アーカイブ014のvst3通知と再接続を4言語化"></a>
## Revisar avisos y reconexión VST3 del archivo 014

Los registros 1380–1389 sobre reparto de avisos VST3, revisiones desordenadas, ámbito de lectura y propuestas antes y después de reconectar se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ014の保存引き継ぎと再試行を4言語化"></a>
## Revisar el traspaso y reintento de guardados del archivo 014

Los registros 1370–1379 sobre transferencia OSTFP entre JavaScript y Python, confirmación tras detenerse el coordinador, reintento con ZIP conservado y vistas de Tools VST3 se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ014の外部再読込と保存競合の復旧を4言語化"></a>
## Revisar recarga externa y recuperación de conflictos del archivo 014

Los registros 1361–1369 sobre recarga OSTFP, consulta tras perder una respuesta, protección de ediciones sin guardar y descarte y recarga tras conflictos se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ014のvst3同期とostfp保存undoを4言語化"></a>
## Revisar sincronización VST3, guardado OSTFP y deshacer del archivo 014

Los registros 1352–1360 sobre consulta de guardados, reemplazo de suscripciones VST3 y guardado, deshacer y sincronización de Core y OSTFP con audio se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ014の認証付き復帰とsqliteの保存確認を4言語化"></a>
## Revisar la recuperación autenticada y la verificación de guardado SQLite del archivo 014

Los registros 1344–1351 sobre recuperación y cancelación por HTTP autenticado, sesiones compartidas entre procesos y conflictos y recibos SQLite se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ014のdaw図解と生成依頼の復帰を4言語化"></a>
## Revisar los diagramas DAW y la recuperación de solicitudes del archivo 014

Los registros 1336–1343 sobre diagramas de extensiones DAW, conexión de IA, recuperación por Generation Exchange e índices de API se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="閲覧版検査で不足するアーカイブの範囲を表示"></a>
## Indicar intervalos incompletos en la verificación de las ediciones

La verificación compara ahora la cantidad de entradas y el intervalo del índice de cada archivo. Los registros 1332–1335 sobre extensiones DAW, lectura y sincronización, y sesiones compartidas se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ022を完成させ4言語の索引に掲載"></a>
## Completar el archivo 022 e incluirlo en los cuatro índices

Se tradujeron los últimos registros posteriores a 2180 y se generaron las cuatro páginas y sus índices. La publicación formal seguía en espera.

<a id="進捗アーカイブ022の生成保存済みオートメーションを4言語化"></a>
## Revisar generación y automatización guardada del archivo 022

En `develop` `12a77e3c`. Los registros 2171–2180 cubren pasaaltos de primer orden, generación en 3/4 y 6/8, automatización guardada, recuperación de conflictos al guardar y recarga multidispositivo. En 80 entradas en cuatro idiomas se cotejaron 320 encabezados, 188 enlaces locales, 112 anclas, 252 URL externas, código y cifras. No se comprobó disponibilidad externa. Los segmentos pendientes bajaron de 117 a 60. Seguía 2181. La publicación formal seguía en espera.

<a id="進捗アーカイブ022のauv3clap保存証跡とdspの記録を4言語化"></a>
## Revisar evidencia de guardado AUv3 y CLAP y DSP del archivo 022

En `develop` `f03e2bad`. Los registros 2181–2170 cubren evidencia de guardar AUv3 y CLAP en un OSTFP, reiniciar y deshacer, FIR, limitador e instrumentos de Portable DSP y generación sin conexión. En 70 entradas en cuatro idiomas se cotejaron 280 encabezados, 184 enlaces locales, 112 anclas, 252 URL externas, código y cifras. No se comprobó disponibilidad externa. Los segmentos pendientes bajaron de 186 a 117. Seguía 2171. La publicación formal seguía en espera.

<a id="進捗アーカイブ022のpcm24試聴と混在プラグイン検証を4言語化"></a>
## Revisar escucha PCM24 y pruebas de plugins mixtos del archivo 022

En `develop` `ff0269f2`. Los registros 2151–2192 cubren inversión, polaridad y corrección DC de PCM24, encadenamiento CLI y MCP, escucha de OSTFP con ruteo y edición, deshacer y guardado de referencia con VST3, CLAP y AUv3. En 60 entradas en cuatro idiomas se cotejaron 240 encabezados, 176 enlaces locales, 108 anclas, 244 URL externas, código y cifras. No se comprobó disponibilidad externa. Los segmentos pendientes bajaron de 315 a 186. Seguía 2181. La publicación formal seguía en espera.

<a id="進捗アーカイブ022の共通応答とwavコンテナの検証を4言語化"></a>
## Revisar respuestas comunes y contenedores WAV del archivo 022

En `develop` `f14d8d58`. Los registros 2141–2150 cubren respuestas comunes de Python y JavaScript y ganancia, fundidos, normalización, recorte, canales, concatenación y silencio en WAV de 24 bits válidos en contenedores de 32 bits. En 50 entradas en cuatro idiomas se cotejaron 200 encabezados, 144 enlaces locales, 84 anclas, 204 URL externas, código y cifras. No se comprobó disponibilidad externa. Los segmentos pendientes bajaron de 459 a 315. Seguía 2151. La publicación formal seguía en espera.

<a id="進捗アーカイブ022のpcm24処理とostf-tools応答検証を4言語化"></a>
## Revisar procesamiento PCM24 y validación de respuestas OSTF Tools del archivo 022

En `develop` `b525afd8`. Los registros 2131–2140 cubren FIR, saturación, compresor y limitador PCM24, render y medición de instrumentos y validación de catálogo, edición inmediata y deshacer en OSTF Tools. En 40 entradas en cuatro idiomas se cotejaron 160 encabezados, 104 enlaces locales, 52 anclas, 168 URL externas, código y cifras. No se comprobó disponibilidad externa. Los segmentos pendientes bajaron de 585 a 459. Seguía 2141. La publicación formal seguía en espera.

<a id="進捗アーカイブ022の旧c-abi互換性とpcm24ディレイを4言語化"></a>
## Revisar compatibilidad con ABI C antiguas y retardo PCM24 del archivo 022

En `develop` `a1b5d26a`. Los registros 2121–2130 cubren funciones de ABI C antiguas, compilación desde ZIP fuente, uso instalado en C, C++ y Python, exportaciones públicas y retardo fijo PCM24. En 30 entradas en cuatro idiomas se cotejaron 120 encabezados, 64 enlaces locales, 24 anclas, 132 URL externas, código y versiones. No se comprobó disponibilidad externa. Los segmentos pendientes bajaron de 687 a 585. Seguía 2131. La publicación formal seguía en espera.

<a id="進捗アーカイブ022の権限取り消しとwav処理を4言語化"></a>
## Revisar revocación de permisos y procesamiento WAV del archivo 022

En `develop` `0fdc95da`. Los registros 2111–2120 cubren revocación en aprobación MCP o tras preparar deshacer en SQLite, guardado OSTFP, evidencia MusicXML y procesamiento WAV autónomo. En 20 entradas en cuatro idiomas se cotejaron 80 encabezados, 48 enlaces locales, 16 anclas, 72 URL externas, código y cifras. No se comprobó la disponibilidad externa. Los segmentos pendientes bajaron de 786 a 687. Seguía 2121. La publicación formal seguía en espera.

<a id="進捗アーカイブ022の試聴とプラグイン権限を4言語化"></a>
## Revisar escucha y permisos de plugins del archivo 022

En `develop` `5c5eca08`. Los registros 2101–2110 cubren elección de pista y ranura de batería, escucha por CLI y MCP, evidencia VST3 y permisos de solo lectura VST3, CLAP y AUv3. Los enlaces entre archivos conservan el idioma. Se cotejaron 40 encabezados, 20 enlaces locales, 12 anclas y 16 destinos de archivo. Las 32 URL externas coincidieron con el original, sin comprobar disponibilidad. Los segmentos pendientes de 022 bajaron de 882 a 786. La regeneración de 001–021 señaló 1371 segmentos pendientes. Seguía 2111. La publicación formal seguía en espera.

<a id="進捗アーカイブ019の全100件を4言語の索引に掲載"></a>
## Incluir las 100 entradas del archivo 019 en cuatro índices

En `develop` `be5f7305`. Se tradujeron 1891–1900 sobre silencio PCM24, unión, separación y reunión de canales, ganancia, normalización, fundidos, recorte, mono, polaridad y eliminación DC. Se generaron 100 entradas y cuatro índices sin traducciones pendientes. Se cotejaron 400 encabezados, 448 enlaces locales, 384 anclas, código y cifras. La revisión de 588 páginas señaló ocho fallos por la ausencia del archivo 022 y sus índices. Seguía el archivo 022 desde 2101, con 882 segmentos pendientes. La publicación formal seguía en espera.

<a id="進捗アーカイブ019のカタログ同期とpcm24対応を4言語化"></a>
## Revisar sincronización de catálogos y PCM24 del archivo 019

En `develop` `4bedede1`. Los registros 1881–1890 cubren revisiones de catálogo por dispositivo, cambios autorizados y reintentos, rechazo tras desconexión, recuperación con notificación pendiente, factor de cresta WAV y análisis, extracción e inversión PCM24. En las primeras 90 entradas se cotejaron en cuatro idiomas 360 encabezados, 368 enlaces locales, 344 anclas, código y valores medidos. Los segmentos pendientes bajaron de 177 a 90. Seguía el registro 1891. El archivo 022 y la revisión general seguían pendientes. La publicación formal seguía en espera.

<a id="進捗アーカイブ019のパラメーター再照会と68拍子を4言語化"></a>
## Revisar la nueva consulta de parámetros y el compás 6/8 del archivo 019

En `develop` `17b1d83e`. Los registros 1871–1880 cubren la identificación de destinos de ganancia, Apply y deshacer ante cambios de catálogo, el compás 6/8 y el del Provider, la nueva consulta CLAP y cambios de nombre de parámetros VST3. En las primeras 80 entradas se cotejaron en cuatro idiomas 320 encabezados, 328 enlaces locales, 304 anclas, código y versiones. Los segmentos pendientes bajaron de 249 a 177. Seguía el registro 1881. El archivo 022 y la revisión general seguían pendientes. La publicación formal seguía en espera.

<a id="進捗アーカイブ019の複数デバイス保存と再読込を4言語化"></a>
## Revisar guardado y recarga multidispositivo del archivo 019

En `develop` `5f48245a`. Se añadieron 10 registros (1861–1870) sobre destinos OSTFP compartidos por VST3 y CLAP, identificación de instancias de un mismo producto, recarga y reversión de guardados externos, mediciones de volumen por nota CLAP, generación en 6/8 y detección de ganancia por ID semántico. En 70 entradas en cuatro idiomas se cotejaron 280 encabezados, 288 enlaces locales, 276 anclas, identificadores, cifras y código. Los segmentos pendientes bajaron de 330 a 249. Seguía el registro 1871. La publicación formal seguía en espera.

<a id="進捗アーカイブ019の点の挿入削除と複数デバイス同期を4言語化"></a>
## Revisar inserción y eliminación de puntos y sincronización multidispositivo del archivo 019

En `develop` `9e3d5824`. Se añadieron 10 registros (1851–1860) sobre insertar, eliminar y deshacer puntos guardados de automatización, un host de referencia con VST3 y CLAP, permisos y resultados separados por conexión y publicación de vistas tras confirmar. En 60 entradas en cuatro idiomas se cotejaron 240 encabezados, 244 enlaces locales, 240 anclas, identificadores, cifras y código. Los segmentos pendientes bajaron de 423 a 330. Seguía el registro 1861. La publicación formal seguía en espera.

<a id="進捗アーカイブ019の保存競合と応答消失からの復元を4言語化"></a>
## Revisar la recuperación de conflictos de guardado y respuestas perdidas del archivo 019

En `develop` `11fb2959`. Se añadieron 10 registros (1841–1850) sobre restaurar audio tras conflictos de guardado, recuperar respuestas de Apply y deshacer, reabrir y sincronizar plugins nativos, la API de validación de propuestas tipadas e insertar puntos de automatización guardados. En 50 entradas en cuatro idiomas se cotejaron 200 encabezados, 204 enlaces locales, 200 anclas, identificadores, cifras y código. Los segmentos pendientes bajaron de 492 a 423. Seguía el registro 1851. La publicación formal seguía en espera.

<a id="進捗アーカイブ019の保存競合再送権限失効を4言語化"></a>
## Revisar conflictos de guardado, reintentos y revocación de permisos del archivo 019

En `develop` `5590623b`. Se añadieron 10 registros (1831–1840) sobre volver a pedir propuestas VST3 tras conflictos o deshacer, edición numérica común y rechazo por precisión, aplicar reintentos simultáneos una sola vez, permisos por conexión y guardar y sincronizar estado confirmado en OSTFP. En 40 entradas en cuatro idiomas se cotejaron 160 encabezados, 164 enlaces locales, 160 anclas, identificadores, cifras y código. Los segmentos pendientes bajaron de 579 a 492. Seguía el registro 1841. La publicación formal seguía en espera.

<a id="進捗アーカイブ019の保存済みオートメーションとvst3-toolを4言語化"></a>
## Revisar la automatización guardada y el Tool VST3 del archivo 019

En `develop` `9880dc4d`. Se añadieron 10 registros (1821–1830) sobre reproducción de carriles guardados de VST3 y CLAP, límites de bloque y búsqueda, edición y deshacer durante conflictos de guardado y sincronización y propuestas del Tool VST3 nativo. En las 30 entradas en cuatro idiomas se cotejaron 120 encabezados, 124 enlaces locales y anclas, identificadores, cifras y código. Los segmentos pendientes bajaron de 687 a 579. Seguía el registro 1831. La publicación formal seguía en espera.

<a id="進捗アーカイブ019のパラメーター型とブロック自動化を4言語化"></a>
## Revisar tipos de parámetros y automatización por bloques del archivo 019

En `develop` `fce1b5c9`. Se añadieron 10 registros (1811–1820) sobre transporte Project Sync de VST3, catálogos y propuestas tipados, valores booleanos y opciones de VST3 y CLAP y automatización CLAP por bloques. En las 20 entradas mostradas en cuatro idiomas se cotejaron 80 encabezados, 84 enlaces locales y anclas, identificadores, cifras y código. Los segmentos pendientes bajaron de 804 a 687. Seguía el registro 1821. La publicación formal seguía en espera.

<a id="進捗アーカイブ019のプラグイン状態とproject-syncを4言語化"></a>
## Revisar el estado de plugins y Project Sync del archivo 019

En `develop` `3276bf29`. Se añadieron 10 registros (1801–1810) sobre parámetros simulados de OSTF Tools, comparación de audio VST3 y CLAP, guardado y restauración de estado en OSTFP, conflictos de guardado en SQLite y vistas de Project Sync limitadas por permisos. En cuatro idiomas se cotejaron 40 encabezados, 44 enlaces locales y sus anclas. Los segmentos pendientes bajaron de 912 a 804. Seguía el registro 1811. La publicación formal seguía en espera.

<a id="進捗アーカイブ018の全100件を4言語で公開"></a>
## Publicar las 100 entradas del archivo 018 en cuatro idiomas

En `develop` `11be9c1b`. Se tradujeron los registros 1781–1800 sobre ganancia y frecuencia por nota, menor armónica, posiciones de muestra exactas, Pitch Bend de CLAP y Harmony y Rhythm en 6/8. Se generaron 100 entradas y los cuatro índices. La regeneración de 017 y 018 no halló traducciones pendientes. En 018 se cotejaron 400 encabezados, 432 enlaces locales, 328 anclas, 12 externos, cambio de idioma e identificadores. La revisión completa señaló 12 fallos por la ausencia de los archivos 019 y 022 y sus índices. Seguía 019 desde el registro 1801. La publicación formal seguía en espera. [Archivo 018](PROGRESS-018.md)

<a id="進捗アーカイブ018の3パート編曲とノート別ゲインを4言語化"></a>
## Revisar el arreglo a tres partes y la ganancia por nota del archivo 018

En `develop` `6f69a834`. Se añadieron 10 registros (1771–1780) sobre generación de Phrase en 3/4, guardado en OSTFP y escucha con batería, cotejo de Biquad entre SDK, arreglo de cuatro compases con escucha y figuras comparativas y ganancia por nota. La sección de escucha de batería recibió un destino común en cuatro idiomas. En 80 entradas se cotejaron 320 encabezados, 312 enlaces locales, 284 anclas, 12 enlaces externos, IDs de commit y versiones. Los segmentos pendientes bajaron de 426 a 279. Seguía el registro 1781. La publicación formal seguía en espera.

<a id="進捗アーカイブ018の一次ハイパスと34生成を4言語化"></a>
## Revisar el pasaaltos de primer orden y la generación en 3/4 del archivo 018

En `develop` `941c757e`. Se añadieron 10 registros (1761–1770) sobre escucha de Harmony en 3/4, uso y medición del pasaaltos de primer orden en C++, C, Python, WAV y MCP y Harmony Provider, Melody y Bass en 3/4 fijo. Se mostraron 70 entradas revisadas en cuatro idiomas y se cotejaron 280 encabezados, 268 enlaces locales, 248 anclas, 12 enlaces externos, IDs de commit y versiones. Los segmentos pendientes del archivo 018 bajaron de 555 a 426. Seguía el registro 1771. La publicación formal seguía en espera.

<a id="進捗アーカイブ018のtanh実測とharmonyの種子拍子を4言語化"></a>
## Revisar mediciones tanh, semilla y compás de Harmony del archivo 018

En `develop` `e37690e2`. Se añadieron 10 registros (1751–1760) sobre curva tanh medida, procesamiento WAV y MCP, semilla de Harmony, posiciones de generación y numeración visible, y armonía en 3/4 fijo. Los enlaces con encabezados japoneses no llegaban a la sección correspondiente en otros idiomas; se añadieron anclas comunes a las cuatro guías. En 60 entradas se cotejaron 240 encabezados, 228 enlaces locales, 212 anclas y 12 enlaces externos. Los segmentos pendientes del archivo 018 bajaron de 699 a 555. Seguía el registro 1761. La publicación formal seguía en espera. [Posición de generación y números de compás](../../../MUSIC_GENERATION_ENGINE.es.md#generation-bar-numbering)

<a id="進捗アーカイブ018のハードクリップとtanhサチュレーションを4言語化"></a>
## Revisar el recorte duro y la saturación tanh del archivo 018

En `develop` `aed1eb10`. Se añadieron 10 registros (1741–1750) sobre escucha de Phrase de dos compases, compatibilidad de parada inmediata en MCP según la biblioteca compartida, recorte duro en C++, C, Python, WAV y MCP, y saturación tanh autónoma en C++. En 50 entradas revisadas en cuatro idiomas se cotejaron 200 encabezados, 188 enlaces locales, 176 anclas, 12 externos, IDs de commit y versiones. Los segmentos pendientes del archivo 018 bajaron de 831 a 699. Seguía el registro 1751. La publicación formal seguía en espera.

<a id="進捗アーカイブ018のwav合成2小節生成ノート即時停止を4言語化"></a>
## Revisar síntesis WAV, generación de dos compases y parada inmediata en el archivo 018

En `develop` `97174507`. Se añadieron 10 registros (1731–1740) sobre asignación de memoria en síntesis WAV y verificación en tres sistemas, generación de Phrase de dos compases y parada inmediata de notas en C++, C, Python y WAV. En 40 entradas revisadas en cuatro idiomas se cotejaron 160 encabezados, 148 enlaces locales, 136 anclas, 12 enlaces externos, IDs de commit y versiones. Los segmentos pendientes del archivo 018 bajaron de 975 a 831. Seguía el registro 1741. La publicación formal seguía en espera.

<a id="進捗アーカイブ018のclap音源と単体zipの記録を4言語化"></a>
## Revisar instrumentos CLAP y el ZIP autónomo del archivo 018 en cuatro idiomas

En `develop` `30d1e8da`. Se añadieron 10 registros (1721–1730) sobre WAV de varias voces, instrumentos CLAP y medición de tiempo de procesamiento, escucha con cambios de tempo, ZIP fuente autónomo y cadencia plagal. En 30 entradas revisadas en cuatro idiomas se cotejaron 120 encabezados, 120 enlaces locales, 108 anclas, IDs de commit y versiones. Los segmentos pendientes del archivo 018 bajaron de 1110 a 975. Seguía el registro 1731. La publicación formal seguía en espera.

<a id="進捗アーカイブ018のディレイclap状態複数ボイスを4言語化"></a>
## Revisar retardo, estado CLAP y varias voces del archivo 018 en cuatro idiomas

En `develop` `62f2efce`. Se añadieron 10 registros (1711–1720) sobre mezcla del instrumento y retardo, generación armónica en otro proceso, guardado y restauración de ganancia del instrumento CLAP y uso de varias voces desde C++, ABI C y Python. Las primeras 20 entradas revisadas se mostraron en cuatro idiomas y se cotejaron 80 encabezados y enlaces, sus anclas, IDs de commit y versiones. Los segmentos pendientes del archivo 018 bajaron de 1245 a 1110. Seguía el registro 1721. La publicación formal seguía en espera.

<a id="進捗アーカイブ018の単音音源とclapの記録を4言語化"></a>
## Revisar el instrumento monofónico de nota única y CLAP del archivo 018 en cuatro idiomas

En `develop` `d007c04f`. Se añadieron 10 registros (1701–1710) sobre salida por canal de un instrumento de nota única, entrada MIDI en CLAP, uso por ABI C, Python y MCP, aplicación de Phrase a OSTFP y tratamiento de subnormales en el limitador CLAP. En cuatro idiomas se cotejaron 40 encabezados y enlaces, sus anclas, IDs de commit y versiones. Los segmentos pendientes del archivo 018 bajaron de 1371 a 1245. Seguía el registro 1711. La publicación formal seguía en espera.

<a id="進捗アーカイブ017の全100件を4言語で公開"></a>
## Publicar las 100 entradas del archivo 017 en cuatro idiomas

En `develop` `804843cd`. Se tradujeron los registros 1681–1700 sobre limitador con anticipación, generación de melodía, bajo, ritmo y Phrase, y un instrumento sinusoidal autónomo. Se generaron las 100 entradas y los índices en cuatro idiomas, sin traducciones pendientes. Se cotejaron 400 encabezados, 472 enlaces locales, 396 anclas, 244 enlaces externos, cambio de idioma y valores SHA-256. Seguía el archivo 018 desde 1701, con 1371 segmentos pendientes. La publicación formal seguía en espera. [Archivo 017](PROGRESS-017.md)

<a id="進捗アーカイブ017の独立コンプレッサーと和声生成を4言語化"></a>
## Revisar la compresión autónoma y la generación armónica del archivo 017 en cuatro idiomas

En `develop` `366053c5`. Se incorporaron 10 registros (1671–1680) al catálogo sobre compresión autónoma por ABI C, Python y MCP, armonía sin conexión de cuatro compases, aplicación a OSTFP existentes y un limitador de picos C++. Se mostraron 80 entradas en cuatro idiomas y se cotejaron 320 encabezados, 348 enlaces locales, 316 anclas, 240 enlaces externos y valores SHA-256. Los segmentos pendientes del archivo 017 bajaron de 354 a 228. Seguía el registro 1681. La publicación formal seguía en espera.

<a id="進捗アーカイブ017のfirリミッター生成設計の記録を4言語化"></a>
## Revisar FIR, limitadores y el diseño de generación del archivo 017 en cuatro idiomas

En `develop` `c7599f96`. Se añadieron al catálogo 11 registros (1660–1670) sobre coeficientes FIR en OSTFP y WAV, limitador estéreo y anticipación, compresor autónomo y diseño de generación sin conexión. Las 70 entradas revisadas se mostraron en cuatro idiomas y se cotejaron 280 encabezados, 308 destinos locales y 216 enlaces externos conservados. Los segmentos pendientes del archivo 017 bajaron de 480 a 354. Seguía el registro 1671 y las páginas e índices se escribirían al reunir las 100 entradas. La publicación formal seguía en espera.

<a id="auv3とclapの保存再起動undoの証跡を確認"></a>
## Cotejar evidencia de guardado, reinicio y deshacer con AUv3 y CLAP

En `develop` `ae85b84d`. Pasaron las pruebas de formatos mixtos en macOS. Tanto las ediciones inmediatas como la reapertura de un OSTFP en otro proceso cotejaron PCM mono de AUv3, PCM estéreo de CLAP, los IDs de destino guardados y los resultados de deshacer. CI volvió a validar la evidencia y GitHub Actions tenía el artefacto `macos-au-clap-checkpoint`. Los DAW independientes y AAX seguían sin verificar. Faltaban 480 segmentos de traducción del archivo 017 para la CI de distribución. El siguiente paso era continuar desde el registro 1660. La publicación formal seguía en espera. [Resultados de verificación en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [Evidencia de verificación](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/artifacts/15988616486)

<a id="auv3とclapを同じostfpへ保存する参照試験"></a>
## Prueba de referencia para guardar AUv3 y CLAP en un mismo OSTFP

En `develop` `646248b5`. Pasó la variante de macOS entre procesos. CI añadió una prueba que asigna IDs distintos a AUv3 y CLAP, guarda ambos en un OSTFP, restaura tras reiniciar un proceso y comprueba deshacer. Coteja por separado el mono de AUv3 y el estéreo de CLAP y registra los IDs guardados, el estado nativo y la identidad de los módulos de prueba de distribución. Seguían el guardado macOS y sus evidencias. La distribución Ubuntu validó paquetes independientes y luego señaló la ausencia de los archivos 017, 018, 019 y 022 en cuatro idiomas. La publicación formal seguía en espera. [Prueba entre procesos de macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651319551/job/146087796685) · [Prueba de distribución para Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954556)

<a id="別プロセスから異なる形式のプラグインを編集する"></a>
## Editar formatos de plugin distintos desde otro proceso

En `develop` `cf995af7`. En macOS se verificaron AUv3 y CLAP en una sesión de referencia. La prueba mixta añadió `--pipe`. VST3 y CLAP en Windows negociaron solicitudes comunes desde otro proceso y devolvieron los resultados de Apply y deshacer por plugin. El host cotejó PCM real en la aprobación y el estado ajeno a la operación, y confirmó que ambos dispositivos se restauraron al salir el cliente. La variante macOS entre procesos se añadió a CI. Seguían ese trabajo y la CI de distribución. La publicación formal seguía en espera. [AUv3 y CLAP en una sesión](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

<a id="異なるプラグイン形式を1つのセッションで編集してundoする"></a>
## Editar y deshacer en varios formatos de plugin en una sesión

En `develop` `c944684a`. Una prueba del host de referencia edita y deshace dos formatos en secuencia. En Windows VST3 y CLAP coincidieron con todo el PCM esperado al 25% de ganancia y lo restauraron tras deshacer, conservando el audio y estado del otro dispositivo. El reintento devolvió el mismo resultado y hubo una aprobación por dispositivo para Apply y otra para deshacer. La prueba equivalente de AUv3 y CLAP para macOS se añadió a `tools-au-clap-reference`. La escucha OSTFP previa pasó CI en los tres sistemas. La distribución falló por un número de línea antiguo en un enlace de API al ejemplo y se regeneraron las referencias. Seguían la CI mixta y de distribución. Quedaban comprobar DAW independientes y las condiciones de conexión AAX. La publicación formal seguía en espera. [Prueba de formatos mixtos](../../../../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [CI anterior](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47650300811)

<a id="制作ルーティング付きの生成フレーズをostfpに保存して試聴する"></a>
## Guardar en OSTFP una frase generada con ruteo de producción y escucharla

En `0bdd7cbf`. La escucha OSTFP pasó CI en Windows, macOS y Ubuntu. Los ejemplos JavaScript y Python añadieron `--output-project`. En Windows ambos guardaron un ejemplo en 3/4 con salida idéntica, comprobaron el hash Core declarado, tres rutas al maestro y adjuntos, y rechazaron sobrescribir la salida. Escuchar el compás 2 del OSTFP en PCM24 por MCP coincidió byte a byte con el WAV del Core extraído y conservó el proyecto. Se añadió el ejemplo de guardado a la prueba del SDK instalado y se actualizaron las guías en cuatro idiomas. Seguían la CI de los hosts y la interoperabilidad con un host independiente o un cliente común. La publicación formal seguía en espera. [Componer y escuchar con ruteo](../../../MUSIC_GENERATION_ENGINE.es.md) · [CI de escucha OSTFP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47649854000)

<a id="ostfpのcoreスコアを開いて同じフレーズを試聴する"></a>
## Abrir la partitura Core de OSTFP y escuchar la misma frase

En `d6bcf81e`. La escucha PCM24 pasó CI en Windows, macOS y Ubuntu. El render directo y la escucha por MCP leen la partitura Core que declara el manifiesto de OSTFP 2.0. En Windows, el proyecto que declara `scores/reviewed.ostf` y la partitura independiente produjeron el mismo programa de notas. Un hash Core incorrecto se rechazó antes de escribir. MCP generó un WAV idéntico byte a byte para la misma frase PCM24 y conservó los bytes del proyecto. Se actualizaron las guías en cuatro idiomas. Seguían la CI y la prueba de OSTFP con documentos asociados. La publicación formal seguía en espera. [Escuchar la frase compuesta](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [CI de escucha PCM24](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47649356171)

<a id="生成したフレーズの試聴をmcpでpcm24にする"></a>
## Escuchar una frase generada en PCM24 por MCP

El ejemplo de escucha de Music Generation Engine incorporó `--sample-bits 24`. En Windows, renderizar solo el bajo del compás visible 13 con las velocidades guardadas dio los mismos 90,000 cuadros estéreo byte a byte por MCP con bloques de 257 y por render directo con 4,096. Se comprobaron muestras no nulas menores que un paso PCM16, PCM16 predeterminado, notas cortas, IDs de pista propios y colisiones de salida. Se actualizaron guías en cuatro idiomas. Se añadieron las pruebas de escucha a CI de Windows y macOS además de Ubuntu. Seguían la CI de los hosts y la lectura de Score desde OSTFP. La publicación formal seguía en espera. [Escuchar cuatro compases compuestos](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars)

<a id="cliとmcpをつないでpcm24を補正し出力を検査する"></a>
## Encadenar CLI y MCP para corregir e inspeccionar PCM24

Una prueba MCP autónoma en Windows recortó por CLI un estéreo de seis cuadros con 24 bits válidos en un contenedor de 32 bits y pasó cuatro cuadros desde la posición 1 a MCP. La corrección DC y la ganancia 0.5 produjeron picos `1 / 2^23` y `3 / 2^23`, con RMS comprobado y medias cero. PCM24 coincidió byte a byte con una expectativa independiente y se comprobó el archivo de entrada. Las guías en cuatro idiomas explican cómo encontrar formatos y encadenar operaciones mediante `artifact.name`. La CI previa de Ubuntu y Windows pasó y macOS seguía en revisión. Seguían la CI de la cadena y otro punto de interoperabilidad de los planes de Music Generation Engine y OSTF Tools. La publicación formal seguía en espera. [Guía WAV autónoma](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file) · [CI de corrección DC](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47648704001)

<a id="32ビットコンテナのpcm24-wavのdcオフセットを補正する"></a>
## Corregir el desplazamiento DC de WAV PCM24 en un contenedor de 32 bits

En `b8045d5e`. La inversión de polaridad pasó CI en Windows, macOS y Ubuntu. La corrección DC autónoma lee 24 bits válidos de un contenedor de 32 bits, resta la media de cada canal y escribe PCM24 de tres bytes. La CLI de Windows comprobó saturación, redondeo con ambos signos, entrada vacía, estéreo entre bloques y relleno inválido. MCP corrigió medias de 59 y −6 pasos PCM24 y la nueva inspección midió ambas en cero. Las operaciones WAV autónomas comparten detección de entrada y se actualizaron guías en cuatro idiomas. Seguían CI en tres sistemas y el encadenamiento sin documento OSTF. La publicación formal seguía en espera. [Eliminación del desplazamiento DC](../sdk/portable-dsp/README.md#center-a-wav-around-zero) · [CI de polaridad](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47648197792)

<a id="32ビットコンテナのpcm24-wavの極性を直接反転する"></a>
## Invertir la polaridad PCM24 directamente desde un contenedor de 32 bits

En `65c73628`. La inversión temporal pasó CI en Windows, macOS y Ubuntu. La inversión de polaridad autónoma lee 24 bits válidos de contenedores de 32 bits y escribe PCM24 de tres bytes. Windows comprobó mono, selección de cualquier canal, entrada vacía y saturación entre bloques. El relleno inválido del canal no seleccionado canceló la salida. MCP confirmó una muestra saturada al invertir solo el canal derecho y un residuo de un paso PCM24 al mezclar a mono. Se actualizaron guías en cuatro idiomas. Seguían CI en los tres sistemas y la entrada para corrección DC. La publicación formal seguía en espera. [Inversión de polaridad WAV](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [CI de inversión temporal](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647843150)

<a id="32ビットコンテナのpcm24-wavをフレーム単位で逆順にする"></a>
## Invertir cuadros de un WAV PCM24 en un contenedor de 32 bits

En `0502a8f5`. Añadir silencio pasó CI en Windows, macOS y Ubuntu. La inversión autónoma lee 24 bits válidos en contenedores de 32 bits y escribe PCM24 de tres bytes conservando las muestras y el orden dentro de cada cuadro. La CLI de Windows comprobó mono de bytes impares, entrada vacía y estéreo de 8,201 cuadros. El relleno inválido del primer cuadro no dejó salida aun si se detectó tras escribir bloques posteriores. Invertir dos veces por MCP recuperó los bytes PCM24. Se actualizaron guías en cuatro idiomas. Seguían la CI y la entrada para inversión de polaridad. La publicación formal seguía en espera. [Invertir un WAV](../sdk/portable-dsp/README.md#reverse-a-wav-in-time) · [CI de adición de silencio](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647475134)

<a id="32ビットコンテナのpcm24-wavに前後の無音を加える"></a>
## Añadir silencio a ambos extremos de WAV PCM24 en un contenedor de 32 bits

En `6e3c77f9`. La concatenación WAV pasó CI en Windows, macOS y Ubuntu. Añadir silencio lee 24 bits válidos de contenedores de 32 bits y escribe PCM24 de tres bytes conservando muestras y orden de canales. Windows comprobó mono con bytes impares, estéreo, entrada vacía, cero cuadros añadidos y relleno inválido. MCP añadió 4,103 cuadros al inicio y uno al final y recuperó los tres originales byte a byte desde la posición informada. Se actualizaron guías en cuatro idiomas. Seguían CI y la inversión de cuadros conservando el orden estéreo. La publicación formal seguía en espera. [Añadir silencio](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav) · [CI de concatenación](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647113329)

<a id="異なる格納形式のpcm24-wavを再生順に連結する"></a>
## Concatenar WAV PCM24 con distintos formatos de almacenamiento

En `b1c4c890`. La unión estéreo pasó CI en Windows, macOS y Ubuntu. La concatenación WAV autónoma admite PCM24 empaquetado y contenedores de 32 bits cuando coinciden frecuencia, canales y bits válidos. La CLI de Windows comprobó una o ambas entradas con contenedor, mono de longitud par e impar en bytes, entrada vacía y estéreo de 4,097 cuadros. El relleno inválido en cualquier entrada se rechazó sin salida. MCP añadió dos cuadros a tres y recuperó la segunda entrada desde la posición informada. Se actualizaron guías en cuatro idiomas. Seguían la CI de concatenación y la entrada para añadir silencio. La publicación formal seguía en espera. [Concatenación WAV](../sdk/portable-dsp/README.md#append-one-wav-after-another) · [CI de unión estéreo](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47646699187)

<a id="異なるコンテナのpcm24モノラルwavをステレオに結合する"></a>
## Unir WAV mono PCM24 de distintos contenedores en estéreo

En `d7707162`. La mezcla a mono y la extracción pasaron CI en Windows, macOS y Ubuntu. La unión estéreo autónoma admite WAV mono PCM24 con igual frecuencia y número de cuadros, combinando empaquetado de tres bytes y contenedores de 32 bits. Windows comprobó uno o ambos lados con contenedor en 0 y 4,103 cuadros, las muestras de ambos canales y el ancho de cada entrada. Se rechazaron iguales cantidades de bytes con distinto número de cuadros, y el relleno inválido tardío en cualquier entrada no dejó salida. MCP comprobó entradas mixtas y salida. Se actualizaron guías en cuatro idiomas. Seguían CI y la concatenación temporal. La publicación formal seguía en espera. [Unión estéreo](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo) · [CI de operaciones de canal](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47646343589)

<a id="32ビットコンテナの24有効ビットwavからモノラルを作る"></a>
## Crear WAV mono a partir de 24 bits válidos en un contenedor de 32 bits

En `e855b4b9`. El recorte pasó CI en Windows, macOS y Ubuntu. La mezcla a mono y la extracción de un canal leen 24 bits válidos de contenedores de 32 bits y escriben PCM24 mono de tres bytes. En Windows CLI y MCP coincidieron con la entrada empaquetada. La CLI comprobó fracciones positivas y negativas al promediar, extracción al cruzar 4,096 cuadros y cancelación de salida si el canal no seleccionado tenía relleno inválido. Se actualizaron guías en cuatro idiomas. Seguían CI en los tres sistemas y la unión de dos entradas mono compatibles. La publicación formal seguía en espera. [Mezcla estéreo a mono](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [CI de recorte](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645878129)

<a id="32ビットコンテナの24有効ビットwavの前後をトリムする"></a>
## Recortar WAV de 24 bits válidos en un contenedor de 32 bits

En `4ac3544b`. La normalización pasó CI en Windows, macOS y Ubuntu. El recorte autónomo lee 24 bits válidos de un contenedor de 32 bits y escribe el intervalo conservado como PCM24 de tres bytes. La CLI de Windows excluyó extremos justo en el umbral, conservó silencio interior y posición original, y comprobó estéreo al cruzar 4,096 cuadros, entrada vacía y relleno inválido en el tramo descartado. MCP extrajo tres cuadros desde el cuadro 1 de una entrada de cinco y comprobó las muestras tras un fundido posterior. Se actualizaron guías en cuatro idiomas. Seguían la CI de recorte y la entrada para mezclar estéreo a mono. La publicación formal seguía en espera. [Recorte WAV](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav) · [CI de normalización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645532673)

<a id="32ビットコンテナの24有効ビットwavのピークをそろえる"></a>
## Normalizar WAV de 24 bits válidos en un contenedor de 32 bits

En `8f02bc1e`. Los fundidos pasaron CI en Windows, macOS y Ubuntu. La normalización autónoma mide el pico de 24 bits válidos en un contenedor de 32 bits y escribe PCM24 de tres bytes. En Windows, CLI y MCP convirtieron una entrada corta de pico `2^-22` en los enteros `2097152, -1048576` con pico medido `0.25`. Se comprobaron límites asimétricos, silencio, datos vacíos, pico estéreo en un bloque posterior y relleno inválido. Se actualizaron guías en cuatro idiomas. Seguían la CI de normalización y el recorte conservando la posición original. La publicación formal seguía en espera. [Normalización WAV](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak) · [CI de fundidos](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645173479)

<a id="32ビットコンテナの24有効ビットwavを直接フェードする"></a>
## Aplicar fundidos directamente a WAV de 24 bits válidos en 32 bits

En `fac2002e`. La ganancia pasó CI de Ubuntu y macOS y seguía la revisión en Windows. Los fundidos WAV autónomos aceptan 24 bits válidos en contenedores de 32 bits y escriben PCM24 de tres bytes. Una prueba estéreo de 8,194 cuadros en Windows cotejó cada muestra de ambos fundidos al cruzar bloques. Un relleno inválido en la segunda mitad hizo fallar la operación sin dejar salida. MCP comprobó los enteros `0, 1, -1`, el pico `2^-23` y ambas profundidades. Se actualizaron las guías en cuatro idiomas. Seguían la CI de los hosts y la entrada de 24 bits válidos para normalización. La publicación formal seguía en espera. [Fundidos WAV](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav) · [CI de ganancia](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47644855131)

<a id="32ビットコンテナの24有効ビットwavにゲインを適用する"></a>
## Aplicar ganancia a WAV de 24 bits válidos en un contenedor de 32 bits

En `2c5b08eb`. Las respuestas del catálogo de OSTF Tools pasaron CI en Windows y macOS. La ganancia WAV autónoma de Portable DSP lee 24 bits válidos en contenedores de 32 bits y escribe PCM24 de tres bytes conservando frecuencia, canales y longitud. En CLI de Windows las ganancias 1, 0.5 y 2 coincidieron con la entrada empaquetada. Se comprobó mono, estéreo, datos vacíos, el límite de 4096 cuadros y relleno no nulo. MCP comprobó `-4194304, 1, -1` y las profundidades de entrada y salida. Se actualizaron las guías en cuatro idiomas. Seguían la CI en los tres sistemas y la entrada del fundido autónomo. La publicación formal seguía en espera. [Ganancia WAV](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file) · [CI de OSTF Tools](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47644311717)

<a id="未知の対象と形式不備のカタログ応答を外部クライアントで照合する"></a>
## Verificar con un cliente externo las respuestas a destinos desconocidos y solicitudes mal formadas

En `42aef0a6`. La prueba del canal externo confirmó `catalog: null` para una instancia desconocida e `invalid-request` para una solicitud sin ID de instancia. En Windows el host simulado de Node y el de referencia con VST3 y CLAP nativos coincidieron con las cinco definiciones publicadas. El dispositivo de solo lectura rechazó Preview y Apply sin registrar resultados ni cambiar la revisión. La documentación en cuatro idiomas sigue aplicándose. Seguían `portable-dsp-clap-validator` en Windows y `tools-au-reference` en macOS. La publicación formal seguía en espera. [Especificación de respuestas](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="pythonとjavascriptの参照ホストで応答スキーマを共通化する"></a>
## Compartir esquemas de respuesta entre los hosts de referencia Python y JavaScript

En `279f4c19`. La prueba de guardado AUv3 de macOS validó las cinco respuestas de edición inmediata. Las definiciones de referencia pasaron a un JSON y coincidieron con la estructura previa de Python. En Windows un cliente Python de otro proceso cotejó las definiciones y respuestas del host JavaScript, incluso con un dispositivo de solo lectura y un valor oculto. Deshacer restauró ambos PCM. Se actualizaron las especificaciones en cuatro idiomas. Seguían `check_parameter_pipe.py --require-reply-schemas` en `tools-au-reference` y el guardado AUv3 nativo. La publicación formal seguía en espera. [Catálogo de parámetros](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [Prueba de guardado AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47643918550/job/146064363599)

<a id="auv3の保存試験で即時編集の応答を検証する"></a>
## Validar respuestas de edición inmediata en la prueba de guardado AUv3

En `develop` `315012ee`. El cliente de la prueba de guardado AUv3 en macOS incorporó validación de respuestas de catálogo, Preview, Apply, recuperación y deshacer. Un host simulado en Windows verificó que Apply y la consulta devolvían revisión 2 y valor 25 y que deshacer restauraba 75 en la revisión 3. El cambio quedó en el cliente de prueba y sigue aplicándose la documentación en cuatro idiomas. Quedaba comprobar AUv3 nativo con `check_saved_au_mcp.py` en `tools-au-reference` de macOS. La publicación formal seguía en espera. [Procedimiento de referencia de guardado AUv3](../examples/sdk/tools-editing/README.md)

<a id="ostf-toolsの即時編集結果をクライアントから検証する"></a>
## Validar resultados de edición inmediata de OSTF Tools desde el cliente

En `develop` `2a33ea5a`. La validación del catálogo pasó la CI AUv3 de macOS y VST3 y CLAP en Windows. El canal de referencia y MCP incorporaron esquemas de respuesta para Preview, Apply, recuperación de resultados y deshacer. En Windows se cotejaron ediciones VST3 y CLAP nativas, propuestas antiguas, revocación, recuperación en SQLite DELETE y WAL y restauración exacta de OSTFP. Falló un resultado confirmado sin revisión y pasó una respuesta con notificación Project Sync pendiente. Quedaba comprobar las respuestas en las pruebas de guardado de macOS. Los DAW independientes y AAX seguían sin verificar. La publicación formal seguía en espera. [Especificación de respuestas](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [CI de respuestas de catálogo](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47643519928)

<a id="ostf-toolsのカタログ応答をmcpから検証できるようにする"></a>
## Validar desde MCP las respuestas de catálogo de OSTF Tools

En `develop` `e533a929`. El canal de referencia `read-catalog` y MCP `ostf_read_catalog` incorporaron un esquema JSON de respuesta común. VST3 y CLAP en Windows comprobaron respuestas autorizadas, de solo lectura y ocultas. Datos de prueba comunes cotejaron valores numéricos, booleanos y opciones, y rechazaron respuestas que incluyeran valores sin permiso de lectura. Las comparaciones WAV existentes pasaron la CI de Windows, macOS y Ubuntu. Seguían los resultados AUv3 de `check_timed_audio_mcp.py` en `tools-au-reference` de macOS y las definiciones de respuesta de Preview y Apply para edición inmediata. Seguían abiertas las comprobaciones de DAW independientes y hosts AAX. La publicación formal seguía en espera. [Catálogo de parámetros](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [CI de comparación WAV](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47642756740)

<a id="24有効ビットのwavを容器の違いが分かる形で比較する"></a>
## Comparar WAV de 24 bits válidos en distintos contenedores

En develop `342209c5`. La CI de Windows, macOS y Ubuntu validó el render PCM24 y su medición en otro servidor MCP. La comparación WAV devuelve bits válidos de ambos lados si alguno es PCM24, y bits de contenedor solo del lado con contenedor de 32 bits. Windows comprobó entradas empaquetadas frente a contenedores de 32 bits en ambos órdenes, PCM16 frente a PCM24 y cotejó con PCM el pico y RMS tras comprimir desde un contenedor de 32 bits a una salida empaquetada. Se actualizaron guías en cuatro idiomas. Hasta 1659 se cotejaron 236 encabezados, 248 enlaces localizados y 184 externos del archivo 017. Seguían la CI de comparación en tres sistemas y el registro 1660. La publicación formal seguía en espera. [Guía de comparación WAV](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json) · [CI de medición del instrumento](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47642173543)

<a id="pcm24音源を別のmcpサーバーで計測する"></a>
## Medir el instrumento PCM24 con otro servidor MCP

En develop `0ff08be7`. La CI de Windows, macOS y Ubuntu pasó el render PCM24 de nota única, envío al retardo y varias voces. Un cliente independiente con dos servidores MCP locales incorporó `--sample-bits 24`. En Windows un inspector WAV compilado aparte cotejó los bytes de audio de la biblioteca C instalada, el pico entero 32, su posición y RMS. Dos cuadros de retardo movieron el primer pico del cuadro 1 al 3. Se conectaron las CI de Windows y macOS al servidor de inspección y se actualizaron guías en cuatro idiomas. Hasta 1657 se cotejaron 228 encabezados, 240 enlaces localizados y 180 externos del archivo 017. Seguían los resultados en tres sistemas y el registro 1658. La publicación formal seguía en espera. [Guía de medición del instrumento](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp) · [CI de render del instrumento](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47641645479)

<a id="独立音源からpcm24-wavを書き出す"></a>
## Exportar WAV PCM24 desde un instrumento autónomo

En develop `0548726c`. La CI de Windows, macOS y Ubuntu pasó las pruebas del limitador PCM24 y de anticipación. Los instrumentos sinusoidales de nota única, envío al retardo y varias voces incorporaron `--sample-bits 24` en CLI y `sampleBits` en MCP. Pasaron 16 pruebas WAV en Windows y PCM24 coincidió entre CLI y MCP con las bibliotecas C actual y antiguas. Un sonido mono tenue conservó un pico entero de 32 y MCP pasó el WAV al retardo PCM24 para verificar el cambio de posición. Se actualizaron guías en cuatro idiomas. Hasta 1655 se cotejaron 220 encabezados, 232 enlaces localizados y 172 externos del archivo 017. Seguían la CI del instrumento en tres sistemas y el registro 1656. La publicación formal seguía en espera. [Guía del instrumento](../sdk/portable-dsp/README.md#render-a-json-note-program-to-pcm16-wav) · [CI del limitador](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47641057833)

<a id="pcm24-wavのピークリミッターで整数の上限と長さを保つ"></a>
## Conservar el límite entero y la duración al limitar picos PCM24

En develop `6bdcb3c9`. El compresor PCM24 pasó la CI en Windows, macOS y Ubuntu. Con o sin anticipación, el limitador de CLI y MCP admitió PCM24 empaquetado y, desde Python 3.12, 24 bits válidos en contenedores de 32 bits. Windows pasó 9 pruebas del limitador y 34 WAV comunes. Con un límite de 102.75 pasos PCM24, la magnitud de salida no superó 102. Una entrada de un cuadro, más corta que los cinco cuadros de anticipación, conservó su longitud tras compensar el retardo. CLI y MCP coincidieron con versiones actual y antiguas. Se actualizaron guías en cuatro idiomas. Hasta 1653 se cotejaron 212 encabezados, 224 enlaces localizados y 172 externos del archivo 017. Seguían la CI en tres sistemas y el registro 1654. La publicación formal seguía en espera. [Guía del limitador de picos](../sdk/portable-dsp/README.md#limit-peaks-in-a-pcm16-wav) · [CI del compresor](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47640565446)

<a id="pcm24-wavのコンプレッサーでリリースを測る"></a>
## Medir la relajación del compresor en un WAV PCM24

En develop `734412df`. La saturación PCM24 pasó CI en Windows, macOS y Ubuntu. El compresor en CLI y MCP admitió PCM24 empaquetado y, desde Python 3.12, 24 bits válidos en contenedores de 32 bits. Pasaron 7 pruebas WAV en Windows. Durante la relajación en estéreo a 48 kHz, una muestra pequeña de 128 pasó a 102 sin que cambiara el resultado al variar el bloque. CLI y MCP coincidieron con las bibliotecas C actual y antiguas, y el contenedor de 32 bits produjo las mismas muestras empaquetadas. Se actualizaron las guías en cuatro idiomas. Hasta 1651 se cotejaron 204 encabezados, 212 enlaces localizados y 164 externos del archivo 017. Seguían la CI del compresor en tres sistemas y el registro 1652. La publicación formal seguía en espera. [Guía del compresor](../sdk/portable-dsp/README.md#compress-pcm16-wav) · [CI de saturación](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47640174211)

<a id="ハードクリップとtanhサチュレーションでpcm24を処理する"></a>
## Procesar PCM24 con recorte duro y saturación tanh

En develop `e044525c`. FIR PCM24 y las funciones WAV existentes pasaron la CI de Windows, macOS y Ubuntu. El recorte duro y tanh de CLI y MCP incorporaron PCM24. En Windows pasaron 6 pruebas WAV, incluida la lectura con tanh de 24 bits válidos en un contenedor de 32 bits desde Python 3.12 y la escritura de PCM24 empaquetado. Ambas operaciones coincidieron entre CLI y MCP y conservaron amplitudes menores que un paso PCM16. Las bibliotecas anteriores a la saturación solo anunciaron las operaciones disponibles. Se actualizaron guías en cuatro idiomas y se cotejaron 196 encabezados, 196 enlaces localizados y 156 externos del archivo 017 hasta 1649. Seguían la CI en tres sistemas y el registro 1650. La publicación formal seguía en espera. [Guía de saturación](../sdk/portable-dsp/README.md#standalone-hard-clip-wav) · [CI de FIR con PCM24](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47639755580)

<a id="wavのfir処理でpcm24のインパルス応答を保持する"></a>
## Conservar la respuesta de impulso PCM24 al aplicar FIR a WAV

En develop `78ca77ff`. El retardo fijo PCM24 pasó la CI de Windows, macOS y Ubuntu. FIR en CLI y MCP admite PCM24 empaquetado y, desde Python 3.12, 24 bits válidos en contenedores de 32 bits. Windows pasó 7 pruebas FIR, 6 de retardo y MCP con bibliotecas C actual y antiguas. WAV y PCM coincidieron entre CLI y MCP hasta el último coeficiente FIR con bloques de distinto tamaño. En mono se comprobaron las muestras menores que un paso PCM16, el redondeo y el relleno impar. Se actualizaron las guías en cuatro idiomas. El archivo 017 hasta el registro 1647 sumó 188 encabezados, 188 enlaces localizados y 152 externos cotejados. Seguían la CI de FIR en los tres sistemas y el registro 1648. La publicación formal seguía en espera. [Guía de FIR](../sdk/portable-dsp/README.md#apply-a-fixed-impulse-response-to-a-pcm16-wav) · [CI de retardo fijo](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47639383958)

<a id="wavの固定ディレイでpcm24とテールを保持する"></a>
## Conservar PCM24 y la cola al aplicar un retardo fijo a WAV

En develop `9670dcaa`. La CI de Windows, macOS y Ubuntu cargó las 48 funciones públicas de la cabecera C instalada. CLI y MCP de retardo fijo aceptan PCM24 empaquetado y, desde Python 3.12, contenedores de 32 bits con 24 bits válidos. Para entradas de 24 bits se escribe PCM24 empaquetado con la cola solicitada. Windows pasó 6 pruebas WAV de retardo y 28 WAV comunes. MCP con bibliotecas actual y antiguas produjo el mismo PCM al variar el tamaño de bloque. Se actualizaron las guías en cuatro idiomas y se cotejaron 180 encabezados, 180 enlaces localizados y 144 externos del archivo 017 hasta 1645. Seguían CI en los tres sistemas y el registro 1646. La publicación formal seguía en espera. [Usar el retardo fijo](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python) · [Comprobación de exportaciones en tres sistemas](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638849797)

<a id="インストール済みのcヘッダーと共有ライブラリを照合する"></a>
## Cotejar la cabecera C instalada con la biblioteca compartida

En develop `4783e94a`. Tras reubicar, la CI de Windows y macOS pasó 1 prueba C, 15 C++ incluida la regresión WAV, Python externo y MCP con versiones actual y antiguas. Pasó la distribución autónoma de Ubuntu. La CI de los tres sistemas verifica que la biblioteca compartida exporte cada función de la cabecera C instalada. Las versiones reubicadas MSVC y Clang de Windows ofrecieron las 48 funciones públicas. Al combinar la cabecera actual y una DLL antigua, se informaron 8 funciones ausentes y la prueba se detuvo. El archivo 017 hasta 1643 sumó 172 encabezados, 172 enlaces localizados y 136 externos comprobados. Seguían las exportaciones en los tres sistemas y el registro 1644. La publicación formal seguía en espera. [Pruebas de reubicación en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638515452/job/146047235660) · [Pruebas de reubicación en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638515452/job/146047235795)

<a id="msvcでwavサンプルを修正しportable-dspのインストール先を移す"></a>
## Corregir el ejemplo WAV para MSVC y reubicar Portable DSP

En develop `7fd1e946`. En la CI de Windows, MSVC rechazó una constante referenciada por una lambda del ejemplo WAV. El ancho de búfer se definió donde se usa y RMS pasó a usar una constante estática en la plantilla de función. En macOS pasaron 1 prueba C y 14 C++. La regresión WAV no estaba registrada, por lo que se comprobó su registro con el Python activo en CI. Windows compiló con MSVC 19.44.35230.0 y movió la instalación a una ruta con espacios. Pasaron 1 prueba C, 15 C++ incluida WAV, 5 de retardo en Python y el audio por CLI y MCP. La revisión del archivo 017 hasta 1639 cotejó 156 encabezados, 156 enlaces localizados y 120 externos. Seguían la CI tras reubicar y el registro 1640. La publicación formal seguía en espera. [CI de Windows antes de corregir](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637921032/job/146045307058) · [CI de macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637921032/job/146045307202)

<a id="インストール済みのportable-dspを独立したcとcから使う"></a>
## Usar Portable DSP instalado desde programas independientes en C y C++

En develop `5209ccd3`. La CI de Windows y macOS pasó 37 pruebas externas de Python con la biblioteca actual y omitió 9 que necesitan otra edición antigua. En Windows se copiaron a otro directorio los ejemplos C y C++ del ZIP fuente y se compilaron con el paquete CMake instalado y Clang 23.1.6. Pasaron una prueba C y 15 C++, incluida la regresión WAV. Se añadió la misma integración a CI de ambos sistemas con las API públicas y las instrucciones existentes. Seguían la CI C y C++ de ambos sistemas y el archivo 017 desde el registro 1637. La publicación formal seguía en espera. [Compilación e instalación autónomas](../sdk/portable-dsp/README.md) · [Pruebas Python de Windows y macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637637561)

<a id="別ディレクトリのpythonからインストール済みのdspを検証する"></a>
## Verificar DSP instalado desde Python en otro directorio

En develop `f040ad70`. La CI de Windows y macOS compiló la edición actual desde los ZIP fuente y pasó MCP con ella y tres antiguas. Ambas plataformas añadieron pruebas Python que cargan la ABI C instalada desde otro directorio y cubren retardo, biquad, FIR, compresor, limitador de pico y senos de una y varias notas. En Windows pasaron 37 pruebas de la biblioteca actual y se omitieron 9 que requieren bibliotecas antiguas aportadas por separado. La revisión en cuatro idiomas de 1635–1636 dejó 36 entradas, 144 encabezados, 144 enlaces localizados y 108 externos. Seguían la CI de instalación y el registro 1637. La publicación formal seguía en espera. [CI de ZIP fuente en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637369554/job/146043557351) · [CI de ZIP fuente en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637369554/job/146043557373)

<a id="portable-dspの配布用zipから現行c-abiのmcp試験を実行する"></a>
## Ejecutar las pruebas MCP de la ABI C actual desde el ZIP fuente de Portable DSP

En develop `49b0812e`. La CI de Windows y macOS pasó las pruebas MCP de tres bibliotecas antiguas y 19 de compatibilidad WAV y ganancia. Windows compiló e instaló la biblioteca actual desde el ZIP fuente con Clang 23.1.6. Las pruebas incluidas verificaron operaciones de nota admitidas, PCM en CLI y MCP, respuesta del filtro y rechazo de WAV malformados. La CI de ambos sistemas usa las pruebas y dependencias del ZIP para la edición actual y las tres antiguas mediante el mismo procedimiento. Se cotejaron los registros 1629–1634 del archivo 017 en cuatro idiomas. Las 34 entradas revisadas sumaron 136 encabezados, 136 enlaces localizados y 100 externos. Seguían la CI con ZIP y el registro 1635. La publicación formal seguía en espera. [CI de compatibilidad en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636862567/job/146041963822) · [CI de compatibilidad en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636862567/job/146041963782)

<a id="旧c-abiのノート操作をmcpの機能一覧から照合する"></a>
## Comprobar las funciones de nota de ABI C antiguas en los listados MCP

En develop `302560c3`. La CI de Windows y macOS instaló bibliotecas previas a la ganancia por nota y a los cambios de frecuencia y pasó 14 casos de WAV sinusoidal y 5 de cambio de ganancia. Windows también probó el procesamiento MCP con DLL anteriores a note-choke, ganancia por nota y cambios de frecuencia. Los listados para una nota, con retardo y varias notas reflejaron la DLL cargada, y los eventos no compatibles se rechazaron sin generar WAV. Se añadieron las tres ediciones a la CI de ambos sistemas y se verificó la sintaxis. La revisión en cuatro idiomas de 1621–1628 dejó 28 entradas comprobadas, con 112 encabezados, 112 enlaces localizados y 76 externos. Seguían el trabajo de MCP y el registro 1629. La publicación formal seguía en espera. [CI de compatibilidad en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636070539/job/146039442137) · [CI de compatibilidad en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636070539/job/146039442192)

<a id="ノート操作を追加する前のc-abiを互換性試験に加える"></a>
## Probar la compatibilidad con ediciones de la ABI C anteriores a los eventos de nota

En develop `f64e63bd`. La CI de Windows y macOS pasó 5 pruebas de cambios de ganancia y 14 de WAV sinusoidal con bibliotecas antiguas, sin omisiones. Windows también compiló dos ediciones previas a la ganancia por nota y los cambios de frecuencia. Pasaron 14 pruebas de WAV sinusoidal, incluidas la ausencia de órdenes no compatibles en la definición y su rechazo sin escribir un WAV. Se añadieron ambas ediciones a la CI tras verificar la descarga superficial de cuatro commits y la sintaxis. Se cotejaron los registros 1613–1620 del archivo 017 en cuatro idiomas. Las 20 entradas revisadas cubrieron 80 encabezados, 80 enlaces localizados y 44 externos. Seguían la CI ampliada y el registro 1621. La publicación formal seguía en espera. [CI de compatibilidad en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635664073/job/146038110161) · [CI de compatibilidad en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635664073/job/146038110136)

<a id="旧c-abiとの互換性試験をciに組み込み履歴017を開始する"></a>
## Añadir compatibilidad con la ABI C anterior a CI e iniciar el archivo 017

En develop `36d14c93`. Los trabajos WAV de Portable DSP en Windows y macOS compilan dos ediciones fijadas anteriores a la API de estado de ganancia y a note-choke y las pasan a las pruebas de compatibilidad. Se comprobó que los commits estaban disponibles en el repositorio público y que la sintaxis del trabajo era válida. Windows pasó la repetición de MCP con WAV autónomo, además de los 19 casos anteriores de bibliotecas antiguas. Los registros 1601–1612 del archivo 017 se cotejaron en cuatro idiomas, con 48 encabezados, 48 enlaces localizados y 28 externos. La CI de distribución de Ubuntu dejó de señalar el archivo 016. Seguían faltando 017–019 y 022. Quedaban los resultados de compatibilidad de Windows y macOS y el registro 1613. La publicación formal seguía en espera. [Análisis estéreo de WAV](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav) · [CI de distribución en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635148151/job/146036455417)

<a id="開発履歴016を4言語で掲載し旧c-abiの互換性を再検証する"></a>
## Publicar el archivo 016 en cuatro idiomas y repetir las pruebas con la ABI C anterior

En develop `b5f6bc19`. Los registros 1587–1600 cubren recombinación estéreo, concatenación, inversión temporal, silencio, polaridad y extremos. Las 100 entradas del archivo 016 llegaron a los cuatro índices, con 0 traducciones pendientes. Se comprobaron 400 encabezados, 388 enlaces localizados y 236 externos. La verificación general dejó de señalar 016 y aún faltaban 017–019 y 022. Windows compiló por separado las bibliotecas ABI C 1 de `10d798f4` y `c5acbae0` y pasó 19 pruebas de cambios de ganancia y WAV sinusoidal. Los dos casos omitidos previamente comprobaron la ganancia fija y que note-choke no compatible no se anunciaba ni ejecutaba. Seguían la CI de Ubuntu y el archivo 017 desde el registro 1601. La publicación formal seguía en espera. [Registros 1501–1600](PROGRESS-016.md)

<a id="開発履歴016のチャンネル処理を4言語で照合する"></a>
## Cotejar el procesamiento de canales del archivo 016 en cuatro idiomas

En develop `198a2b8a`. Los registros 1573–1586 cubren extracción y fundidos, conversión a mono, desplazamiento DC, recorte, salida de un canal y unión estéreo. En 86 entradas se cotejaron 344 encabezados, 332 enlaces por idioma, 188 externos e identificadores PCM. Las traducciones pendientes bajaron de 507 a 261. En Windows se instaló la ABI C de Portable DSP con bibliotecas de ejecución MinGW enlazadas estáticamente y pasaron 22 pruebas de ganancia, WAV sinusoidal y compresión. Quedaron sin ejecutar dos pruebas de compatibilidad con una biblioteca antigua. Pasó la CI de WAV por ABI C en Windows y macOS. El siguiente paso era revisar 1587–1600 y publicar el archivo 016 en cuatro idiomas. La publicación formal seguía en espera. [Guía de Portable DSP](../sdk/portable-dsp/README.md) · [CI de ABI C en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47634097436/job/146033080768)

<a id="開発履歴016のwav解析加工を4言語で確認する"></a>
## Revisar el análisis y procesamiento WAV del archivo 016

En develop `2506ffeb`. Los registros 1557–1572 cubren pico y RMS, formas de onda, extracción, normalización y fundidos. En 72 entradas se cotejaron 288 encabezados, 276 enlaces por idioma, 132 externos e identificadores SHA-256. Las traducciones pendientes bajaron de 759 a 507. Pasaron las pruebas Windows de la CLI WAV compilada con Portable DSP instalado y un cliente MCP independiente. Pasaron en CI la distribución SDK para Windows y macOS y el procesamiento WAV por la ABI C. La distribución Ubuntu se detuvo al revisar la documentación. Seguía el registro 1573. La publicación formal seguía en espera. [Guía de Portable DSP](../sdk/portable-dsp/README.md) · [CI de distribución y WAV](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47633206710)

<a id="開発履歴016のclap接続とwav処理を4言語で確認する"></a>
## Revisar la integración CLAP y el procesamiento WAV del archivo 016

En develop `aac98091`. Los registros 1545–1556 cubren búsqueda, búferes, guardado de estado CLAP y conexión de CLI WAV con MCP. En las 56 entradas se cotejaron 224 encabezados, 216 enlaces por idioma y 68 externos. Las traducciones pendientes bajaron de 960 a 759. Un cliente MCP independiente en Windows volvió a probar la CLI WAV con Portable DSP instalado. Pasaron las pruebas autónomas y CLAP en Ubuntu, CLAP independiente en Windows y distribución SDK en macOS. La distribución Ubuntu se detuvo en archivos no publicados. Los registros DAW existentes no mostraban guardado ni audio después del escaneo VST al arrancar. Seguía el registro 1557 sobre pico y RMS. La publicación formal seguía en espera. [Guía de Portable DSP](../sdk/portable-dsp/README.md) · [CI de CLAP en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47632774080/job/146028885062)

<a id="開発履歴016のdaw診断とportable-dsp単体試験を照合する"></a>
## Cotejar diagnósticos DAW y pruebas autónomas de Portable DSP del archivo 016

En develop `3f659e5e`. Los registros 1529–1544 cubren errores de evidencia, condiciones de WAV extensible y pruebas C++ autónomas de Portable DSP. En las 44 entradas revisadas se cotejaron 176 encabezados, 168 enlaces por idioma y 20 externos. Las traducciones pendientes bajaron de 1152 a 960. Pasaron los 12 diagnósticos DAW de 12 kHz y 48 kHz. En Windows se compiló una copia de solo Portable DSP y pasaron 13 pruebas autónomas y 14 de una aplicación independiente con la biblioteca instalada. Pasaron la distribución macOS y Portable DSP autónomo en Ubuntu. La distribución Ubuntu se detuvo en un archivo histórico sin publicar. Seguía el registro 1545. La publicación formal seguía en espera. [Usar Portable DSP de forma autónoma](../sdk/portable-dsp/README.md) · [CI autónoma en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47632179303/job/146027007903)

<a id="開発履歴016のdaw出力検証と診断を4言語で確認する"></a>
## Revisar la verificación y el diagnóstico de salida DAW del archivo 016

En develop `9c6437bf`. Los registros 1513–1528 cubren cotejo de cuadros, salida a 48 kHz, historial de guardado, adaptadores externos y diagnóstico JSON. Se mostraron 28 entradas revisadas y se cotejaron 112 enlaces, encabezados originales e IDs de commit. Los segmentos pendientes bajaron de 1281 a 1152. Las capturas sintéticas de 12 kHz y 48 kHz pasaron la autoverificación de ambos SDK para posiciones de reproducción nativa e historial de guardado del host de referencia. Quedó pendiente capturar un DAW real. El paso siguiente era distinguir errores sintácticos y de contenido del JSON de evidencia desde el registro 1529. La publicación formal seguía en espera. [Verificar la salida del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="開発履歴016の録音テンポ検証12件を4言語で確認する"></a>
## Revisar en cuatro idiomas 12 comprobaciones de tempo grabado del archivo 016

En develop `3e81d222`. Los registros 1501–1512 cubren generación de candidatos, guardado condicional, deshacer y rehacer, varias grabaciones y verificación de salida para DAW. Se cotejaron los encabezados originales y 48 destinos de enlace de los 12 registros en cuatro idiomas. Las traducciones pendientes bajaron de 1401 a 1281. Pasaron 84 pruebas del ejemplo de reproducción MusicXML y las pruebas de plugins nativos en Windows y macOS. La distribución Ubuntu llegó a comprobar la documentación y se detuvo en páginas históricas pendientes. El siguiente paso era cotejar posiciones en cuadros desde el registro 1513. Seguían pendientes el archivo completo y la publicación formal. [Verificar la reproducción MusicXML](../examples/sdk/musicxml-playback/README.md) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631412149/job/146024577785)

<a id="永続化したundo準備と権限取り消しをwindows-ciで照合する"></a>
## Comprobar la preparación persistente de deshacer y la revocación en CI de Windows

En develop `d1151142`. La CI de Windows verificó la revocación después de que SQLite persistiera el registro de preparación de deshacer, con diario de reversión y WAL. En ese punto el registro no podía ejecutar deshacer. Tras restablecer el permiso se pudo confirmar el mismo pedido. En la misma ejecución pasaron las pruebas nativas AUv3 de guardado por MCP en macOS. Se confirmó que los registros 1501–1600 del archivo 016 eran el siguiente trabajo. Los DAW independientes, AAX y la publicación formal seguían pendientes. [CI de MCP en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553) · [CI de AUv3 en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848539)

<a id="sqliteがundoを準備した直後の権限取り消しを検証する"></a>
## Verificar la revocación justo después de que SQLite prepare deshacer

En develop `98cc7df1`. La CI de Windows validó la revocación justo antes de guardar y AUv3 nativo en macOS pasó las regresiones de guardado y deshacer. La prueba MCP en Windows revoca la escritura justo después de que SQLite registre la preparación de deshacer. Tanto con diario de reversión como con WAL, el registro sin recibo de guardado no se pudo ejecutar y OSTFP y revisión no cambiaron. Tras restablecer el permiso, el mismo pedido se guardó con el ID de operación del registro preparado. Se actualizaron las guías en cuatro idiomas. Quedaba revisar el caso nuevo en CI de Windows. La publicación formal seguía en espera. [CI anterior de Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630886835/job/146022910144) · [CI anterior de macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630886835/job/146022910176)

<a id="ostfp保存の直前にも書き込み権限を確認する"></a>
## Volver a comprobar la escritura justo antes de guardar OSTFP

En develop `4693a7ac`. La CI de Windows confirmó la revocación durante la aprobación. El host de referencia vuelve a comprobar el permiso después de preparar el candidato de guardado. Las pruebas MCP en Windows con VST3 y CLAP nativos cubrieron el diario de reversión de SQLite y WAL. Revocar el permiso durante la preparación rechazó Apply y deshacer, restauró el estado anterior del plugin y conservó el OSTFP guardado y su revisión. Las operaciones rechazadas no crearon recibo y deshacer funcionó tras restablecer el permiso. Se actualizaron las guías en cuatro idiomas. Quedaban las pruebas nuevas en CI de Windows y las de macOS con el host común. La publicación formal seguía en espera. [CI de revocación durante la aprobación](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630549547/job/146021866540)

<a id="mcpの承認中に書き込み権限を取り消す"></a>
## Revocar la escritura durante la aprobación de MCP

En develop `0b654cfa`. Las pruebas MCP con VST3 y CLAP nativos añadieron cambios de permisos durante la aprobación. Pasaron cinco modos en Windows. Cambiar VST3 a solo lectura durante la aprobación de Apply no produjo escritura, recibo, deshacer ni cambio de revisión. Cambiar CLAP durante la aprobación de deshacer conservó la ganancia confirmada y los bytes de estado interno. Ambos dispositivos siguieron legibles y el reintento no volvió a pedir aprobación. Se cotejaron las guías en cuatro idiomas. Quedaba comprobarlo en CI de Windows. Los DAW independientes, AAX y la publicación formal seguían pendientes. [Guía de verificación de MCP](../examples/sdk/tools-editing/README.md)

<a id="実auv3のmcp保存と読み取り専用権限をciで照合する"></a>
## Comprobar el guardado MCP y los permisos de solo lectura de AUv3 nativo en CI

En develop `c0251b7a`. En la CI de macOS, copy de solo lectura permaneció visible, rechazó ediciones y no generó aprobaciones ni recibos adicionales. En mix con permiso de escritura, después de cancelar la entrega de las respuestas de Apply y deshacer, el cliente recuperó las respuestas confirmadas en la misma conexión. El OSTFP coincidió exactamente tras deshacer, el PCM de ambos dispositivos coincidió y se mantuvieron los permisos al recargar. El paso siguiente era comparar la revocación del permiso de escritura por MCP durante una edición con las pruebas nativas existentes. Quedaban pendientes los DAW independientes, AAX y la publicación formal. [CI de MCP con AUv3 en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501)

<a id="auv3のmcp保存試験に読み取り専用インスタンスを追加する"></a>
## Añadir una instancia de solo lectura a la prueba de guardado AUv3 por MCP

En develop `7d132d42`. La CI de Windows verificó editar y deshacer VST3 nativo y preservar CLAP nativo de solo lectura en la misma conexión MCP. La prueba SQLite de guardado de AUv3 ahora cubre los mismos permisos mixtos. Comprueba el rechazo de edición en copy, la recuperación de las respuestas de guardado y deshacer de mix, el catálogo y el estado de copy y el PCM de ambos dispositivos. Pasó la prueba local de dos procesos con ganancia simulada y se cotejaron las guías en cuatro idiomas. El siguiente paso era la CI de macOS con AUv3 nativo. Seguían pendientes los DAW independientes, AAX y la publicación formal. [CI de MCP en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629873400/job/146019710116)

<a id="同じmcp接続で読み取り専用と編集可能な機器を扱う"></a>
## Usar dispositivos de solo lectura y editables en una conexión MCP

En develop `ec05dd65`. La prueba de referencia del cliente MCP independiente añadió permisos mixtos a VST3 y CLAP nativos. Pasaron cuatro modos en Windows. CLAP de solo lectura fue visible y legible y se rechazaron Preview y Apply. El rechazo no generó recibo ni cambio de revisión. Los valores y los bytes de estado de CLAP coincidieron tras editar y deshacer VST3. Pasaron las comprobaciones de CI de AUv3 en macOS y de sincronización VST3 en Windows para la revisión previa del canal. Quedaba comprobar la CI de MCP en Windows para este cambio. Seguían pendientes los DAW independientes, AAX y la publicación formal. [Prueba de referencia de MCP](../examples/sdk/tools-editing/README.md) · [Ejecución anterior de AUv3 en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629480251/job/146018458773)

<a id="外部ホストの機能宣言と応答を検証する"></a>
## Validar declaraciones de funciones y respuestas del host externo

En develop `ef7d7bff`. En la CI de macOS, AUv3 nativo rechazó Preview y Apply para copy de solo lectura. Pasaron la edición y el deshacer de mix y el cotejo de ambas salidas PCM. La CI de CLAP nativo en Windows validó bass de solo lectura. El verificador externo usa el analizador de declaraciones del SDK para validar la estructura de las operaciones admitidas antes de negociar. Las pruebas locales rechazaron `requiredHostFeatures` como cadena, claves duplicadas anidadas, `NaN`, terminadores ausentes, tamaños excesivos y respuestas que no fueran objetos. El host JavaScript pasó ambas configuraciones de permisos. Pasaron las pruebas repetidas de VST3 nativo y CLAP de solo lectura en Windows. Se cotejaron instrucciones e índices de API en cuatro idiomas. Quedaba revisar la CI nativa posterior a los cambios. Seguían pendientes los DAW independientes, AAX y la publicación formal. [CI de AUv3 en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) · [CI de CLAP en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228205)

<a id="auv3参照試験に読み取り専用ピアを追加する"></a>
## Añadir un dispositivo de solo lectura a la prueba de referencia AUv3

En develop `c0e8c7c5`. GitHub Actions validó el dispositivo de solo lectura de JavaScript y el CLAP nativo de Windows. La prueba de referencia del árbol de parámetros de AUv3 incorpora el mismo verificador externo para editar y deshacer mix mientras conserva copy en solo lectura. Comprueba que solo mix pide dos confirmaciones del host y que deshacer restaura el PCM y los catálogos de ambos dispositivos. Pasaron los dispositivos simulados en Windows y las pruebas OSTFP para AU. Quedó pendiente verificar AUv3 nativo en la siguiente CI de macOS. Se cotejaron las instrucciones en cuatro idiomas. Quedaban pendientes los DAW independientes y la publicación formal. [CI de CLAP nativo](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47628730660/job/146016072226)

<a id="同じ接続の書き込み可能な機器と読み取り専用機器を照合する"></a>
## Comprobar dispositivos de escritura y de solo lectura en una conexión

En develop `d919c42d`. El verificador para hosts externos permite marcar un dispositivo de la conexión como de solo lectura. Se pudo leer la ganancia de VST3 y CLAP nativos en Windows. Se rechazaron Preview y Apply para CLAP de solo lectura sin confirmación del host, escritura, recibo ni cambio de revisión. La edición y el deshacer de VST3 se ejecutaron una sola vez cada uno y se conservaron los bytes de estado de CLAP. Pasaron el host de referencia JavaScript y el caso existente de dos dispositivos con escritura. Se añadieron pruebas en CI e instrucciones en cuatro idiomas. Quedaban pendientes los DAW independientes, AAX y la publicación formal. El siguiente paso era verificar la misma prueba en GitHub Actions. [Comprobar permisos del host externo](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="開発履歴015を4言語の索引から読めるようにする"></a>
## Publicar el archivo 015 en los índices de cuatro idiomas

En develop `820a9d2a`. Se tradujeron las 23 entradas restantes sobre reconexión VST3, cambios de suscripción, conflictos de guardado y deshacer/rehacer. Se generaron las páginas y filas de índice en cuatro idiomas para los registros 1401〜1500. Se cotejaron 100 encabezados y 400 enlaces del texto y el archivo 015 quedó sin traducciones pendientes. Pasaron la distribución reciente de Windows y la sincronización VST3 en CI. Ubuntu pasó la instalación aislada y los esquemas y se detuvo en la verificación de documentación que incluía archivos aún sin generar. El siguiente paso era el archivo 016, empezando por la reproducción VST3 con demora al obtener la armonía. La publicación formal seguía en espera. [Registros de desarrollo 1401–1500](PROGRESS-015.md)

<a id="ciの試聴とvst3同期の保存証跡を照合する"></a>
## Comprobar la escucha en CI y la evidencia de guardado de sincronización VST3

En develop `75c21483`. El trabajo de Portable DSP en Linux pasó 13 pruebas de escucha y comparó los WAV de CLI y MCP con IDs personalizados. Una ejecución independiente verificó nueve etapas del artefacto previo de sincronización VST3 en Windows y los dos OSTFP guardados y recargados. Los ZIP coincidieron exactamente. Cambiar el commit de origen o un byte del ZIP recargado provocó el rechazo. Pasaron las distribuciones previas en Windows y macOS. Ubuntu pasó el SDK y los esquemas y se detuvo al revisar la documentación. Se añadieron siete entradas al archivo 015. Se comprobaron los primeros 77 encabezados y 308 enlaces en cuatro idiomas, con 141 segmentos por traducir. El siguiente paso era revisar las nueve etapas de conflicto de guardado y recuperación de VST3 en Windows. Quedaban pendientes los DAW independientes y la publicación formal. [Pruebas de escucha en Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627404987/job/146011891992) · [Evidencia de sincronización VST3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

<a id="独自のトラックとドラムスロットをcliとmcpで試聴する"></a>
## Escuchar pistas y ranuras de batería personalizadas por CLI y MCP

En develop `58885a18`. La CLI de escucha y el ejemplo de host MCP local admiten los mismos IDs que el ejemplo de composición. En Windows, los IDs personalizados produjeron los mismos bytes del programa de notas que los predeterminados y el informe incluyó las pistas reales. Se rechazaron ranuras sin asignar y pistas duplicadas sin producir salida. El render directo de Portable DSP y el de MCP dieron el mismo WAV estéreo de 90,000 cuadros que la escucha original. Se comprobaron las instrucciones en cuatro idiomas y los índices de API. Quedó pendiente revisar las pruebas de GitHub Actions y terminar el archivo 015. La publicación formal seguía en espera. [Generar y escuchar con IDs personalizados](../../../MUSIC_GENERATION_ENGINE.es.md#compose-after-an-intro)

<a id="作曲先のトラックとドラムスロットを選ぶ"></a>
## Elegir pistas y ranuras de batería para componer

En develop `9bfbad0e`. El ejemplo de composición sin conexión admite los IDs de pista de melodía principal, bajo y batería, además de tres IDs de ranura de batería. Lee el ID del kit en `drumKitId` de la pista de batería. Pasaron diez pruebas de distribución en Windows. JavaScript y Python coincidieron con IDs personalizados de pistas, kit y ranuras. Se conservaron la introducción y la definición del kit. Las ranuras desconocidas y las pistas duplicadas impidieron escribir la partitura. Se actualizaron las instrucciones en cuatro idiomas y los enlaces a ejemplos de API. Quedó pendiente revisar la distribución. La selección en el ejemplo de escucha y la publicación formal seguían pendientes. [Elegir pistas y ranuras](../../../MUSIC_GENERATION_ENGINE.es.md#compose-after-an-intro)
