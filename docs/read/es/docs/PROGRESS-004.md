<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-004.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-004.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-004.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-004.md)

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

[Todos los registros](PROGRESS.md) · 301–400

<a id="2026-11-28--試作ostfpの素材の完全性と参照先を照合"></a>
## 2026-11-28 — Comprobar la integridad y referencia de los activos de la OSTFP

Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` Ver las reglas de vinculación del activo. El mismo ZIP fue entregado a ambos SDK, y confirmó la aceptación de la declaración correcta y el rechazo de la vinculación a los recursos no declarados, con la diferencia de letras grandes y pequeñas de los pases, las diferencias en los presidentes de declaración, SHA-256 con la misma longitud de trabajo real diferente. Cuatro rechazados. `SDK.INVALID_MANIFEST`y Se realizó un test de esquema de prueba en Node 24.19.0, Python 3.13.9 y Ajv 8.17.1. No hay cambios en los centros de SDK y la reconstrucción de las distribuciones.

A continuación, se resuelve la vinculación de recursos core eficaz y se resuelve la desacuerda entre el tipo de medios y la longitud de hash del lado del documento.

<a id="2026-11-28--zip階層の通常ファイルとディレクトリを照合"></a>
## 2026-11-28 — Conexión de los archivos y directorios habituales de la capa ZIP

El directorio de los padres de manera clara y oculta y el caso con archivos normales que coinciden con los padres, al romper las letras de tamaño pequeño. En Node 24.19.0 y Python 3.13.9 ambos SDK se leen los dos primeros y los últimos. `SDK.INVALID_PACKAGE_HEADER` He confirmado el. Se añade un ejemplo a la prueba. No hay cambios en los centros de SDK y la reconstrucción de las distribuciones.

A continuación, se transfiere del examen de entrada ZIP de Manifest al examen de vinculación de activos y se diagnostica la incompatibilidad entre los pases de declaración y el trabajo real de activos con una entrada común.

<a id="2026-11-28--unicodeのzip名と衝突を両sdkで検証"></a>
## 2026-11-28 — Verificar el nombre ZIP y el impacto de Unicode con ambos SDK

Manifiesto Físico 1.4. `#/$defs/path` Y, de acuerdo con el procesamiento de Unicode 15 de SDK, se añadió un test para crear un ZIP común de dos personas que se enfrentan en el NFC, el nombre real de la forma de descomposición y el caso de Unicode. Node 24.19.0 y Python 3.13.9 ambos SDK aceptan el nombre de NFC, disolución y colisión. `SDK.INVALID_PACKAGE_HEADER` y se negó. También se realizó el test existente AJV 8.17.1. No hay cambios en el SDK.

A continuación, los nombres de la capa de los archivos y los directorios se encuentran en conflicto, así como el tratamiento de directorios claros y secretos.

<a id="2026-11-28--manifestの実メンバー参照を照合"></a>
## 2026-11-28 — Los miembros del Manifiesto de verdad.

Figura 5.4.0 Manifest `#/$defs/path` Y se ha referido a la procesamiento de nombres de ambos SDK y se ha descrito la total conformidad con el nombre real en las especificaciones de prueba. Nombre real `score.json` Sólo una declaración. `Score.json` Se añade un ZIP común. Ajv 8.17.1 acepta la forma de la declaración, y ambos SDK en Node 24.19.0 y Python 3.13.9 `SDK.INVALID_MANIFEST` y se negó. El SDK no ha cambiado.

A continuación, verifica la regularización de Unicode 15 y el conflicto de casillas con el mismo ZIP.

<a id="2026-11-28--任意補足文書の保持と移行診断"></a>
## 2026-11-28 — Conservación y diagnóstico de transición de documentos complementarios arbitrarios

Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` Y se ha referido a Manifest 1.4 y se ha registrado en la tabla de respuesta SDK las condiciones de aceptación de los documentos complementarios del Manifest de prueba. En ambos SDK, si la declaración de complementos conocidos incluye un texto JSON ilegítimo, el plan de transición se ha modificado para mantener el ZIP original y devolver el diagnóstico a los pases objeto.

En Ajv 8.17.1, Node 24.19.0 y Python 3.13.9 se incluyeron cuatro entradas. Los documentos adicionales arbitrarios conocidos se mantuvieron en pleno trabajo con la transición y la proyección 5.4, y los documentos adicionales obligatorios, desconocidos y falsos de este texto fueron rechazados por el plan de transición. La construcción oficial de TypeScript 5.9.3, 45 TipScript y 36 Python han sido exitosos. La reconstrucción de las distribuciones no se realizó.

A continuación, sobre la limitación de los pases de Manifest, el examen estructural del esquema de prueba y el nombre real de los miembros de ambos SDK y la determinación de los conflictos.

<a id="2026-11-28--manifest履歴参照を両sdkで照合"></a>
## 2026-11-28 — La historia de los manifestos se refiere a ambos SDK.

Añadió un test de desarrollo para transmitir el mismo OSTFP a TypeScript y Python. Ajv 8.17.1 no incluye campos de historia. `migration` Se negó y aceptó la estructura de referencia con una serie de historias vacías. No existe un ID de referencia ZIP, y ambos SDK en Node 24.19.0 y Python 3.13.9 `SDK.INVALID_MANIFEST` y se negó. También se realizó el examen de AJV.

A continuación, se comparará la aceptación de una familia conocida, el rechazo de la designación obligatoria, la conservación y el diagnóstico de una familia desconocida en el momento de la transición.

<a id="2026-11-28--coreとmanifestのスキーマ継承を照合"></a>
## 2026-11-28 — La herencia de los esquemas de Core y Manifest.

Para los esquemas de core fija 5.4.0 y OSTFP Manifest 1.4 se registraron las diferencias de prueba entre D6-101 y D6-103 en el registro de transición. A la prueba de los esquemas de producción se añadió la fusión de bajas fija y la fusión de posiciones diferenciales en dos direcciones, y en las especificaciones de prueba se describió el ámbito de cambios y el objeto de la prueba de significado.

Generó 18 esquemas en el nodo 24.19.0 y confirmó dos conexiones hereditarias en el ajv 8.17.1 y los ejemplos de transición, escritura y rechazo existentes. Otro directorio de pruebas en Core. `song` También se ha confirmado que se ha cambiado y se ha rechazado como una diferencia en el registro. Se ha comprobado la clasificación de las categorías 19 del Registro de Condiciones. No hay cambios en la fuente de SDK y no se realizó la reconstrucción de las pruebas lingüísticas y distribuciones en este proyecto.

A continuación, se comparará el tratamiento de los documentos complementarios arbitrarios de Manifest y las referencias mutuas de la declaración de historias, utilizando la misma entrada en el esquema y ambos SDK.

<a id="2026-11-28--配布検査の再実行と正式リリース条件の整理"></a>
## 2026-11-28 — Reorganización de las pruebas de distribución y el cumplimiento de las condiciones oficiales.

`tools/check_sdk_distribution.mjs` Se añadió. Configurar TipoScript y setuptools fija y construir archivos npm y Python en directorios nuevos fuera de Git control, instalar en línea y localmente, ejecutar un test CLI distribuido común. El tiempo de éxito `verification.json` En la versión del entorno de ejecución, ambos distribuidores SHA-256 y la longitud de los registros.

Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 y setuptools 77.0.3 ejecutó el guión y la construcción formal, la reinstalación de ambos distribuidores, la audiencia de los CLI y la verificación de Validator y Converter. En el plan de desarrollo, se registró el texto normativo 6.0, identificadores, transición y adecuación, el alcance de respuesta de cada SDK, el entorno objeto y los trabajos que permanecen en el punto de uso.

Luego se produjo un esquema fijo de 5.4.0 a 18 y se realizaron todos los testes existentes para AJV 8.17.1 Draft 2020-12. Los ejemplos trasladados 03.04.05 confirmaron los resultados esperados de la sesión de prueba, las pruebas y el resultado de la producción y los casos de rechazo, y los eventos fijos de 0.7 reeditados. A continuación, los cambios en el test Core Manifest de D6-101 y D6-103 se ajustan a 5.4.0 y se identifican las verificaciones adicionales necesarias para la formalización.

<a id="2026-11-28--インストール済みcliでのpcm監査検証"></a>
## 2026-11-28 — Verificación de auditoría PCM en CLI instalado

`tools/check_installed_sdk_clis.mjs` Extendido y instalado npm SDK de 5.4.0 caso09 para configurar OSTFP derivado y PCM sintético. Para los registros de auditoría local creados a partir de la desacuerda de los canales, se examinan en el CLI distribuidos seis casos de reexamen normal y tabla de diagnóstico común. Si usted ha entregado el paso de ejecución de Python, verifica la misma entrada en el punto de entrada de la rueda instalada.

El tipo de prueba se realizó con TypeScript 5.9.3 para corregir los errores de tipo, como ID de recursos de SDK, alcance de documentos y acceso a la serie. En Python 3.13.9 se escribió sobre las variables de los test de auditoría encontrados en la ejecución, se corregía la diferencia entre los vacíos JSON en el momento de la transición y los argumentos que no importaron los test de transición, la falta de proyección para los estándares antiguos. Las expectativas del vector común existente se mantienen.

Pasaron la compilación de producción de TypeScript, 45 pruebas sobre su salida, 45 sobre el código TypeScript y 36 sobre el código Python. Se instalaron por separado el paquete npm local y el wheel. Ambas CLI superaron las comprobaciones de distribución con una auditoría válida y seis casos de diagnóstico. Se verificaron las referencias de 19 categorías de conformidad. Las dependencias de compilación fueron TypeScript 5.9.3 y setuptools 77.0.3. Queda documentar el entorno aislado reproducible y revisar los requisitos de publicación pendientes.

<a id="2026-11-28--pcm監査cliの共通診断表"></a>
## 2026-11-28 — Tabla de diagnóstico común de la auditoría PCM CLI

Se añadió un tabla de diagnóstico que se lea desde los test PCM mixtos de ambos SDK. Para la falta de activos externos, la modificación, la falta de archivos de entrada, la repetición del ID de activos, el activo único de más de 16 MiB y el activo externo total de más de 64 MiB, verifica con el código final, la etapa y el código de diagnóstico. El examen de límite genera archivos temporales durante el test y almacena los números y las expectativas de diagnóstico en el repositorio.

Con el CLI de la fuente de TypeScript, se han verificado los resultados esperados de los seis casos y se han verificado las referencias de la clasificación de los registros de conformidad 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se establece una ruta de verificación que puede realizar el mismo caso en ambos idiomas con un CLI instalado.

<a id="2026-11-28--旧pcm監査レコードのcli範囲指定"></a>
## 2026-11-28 — Determina el rango de CLI del antiguo registro de auditoría PCM

Los dos SDK. `--pcm-audit` en `--scope` Se añadió. Incluso en los registros de versión 1 que no tengan un alcance de prueba, solo se puede elegir un activo directo o una combinación que incluya un entorno de dependencia, proceso y observación. En las auditorias que tienen un alcance conservado, se rechaza la designación explícita contradictoria. El comportamiento de la ignorancia designada y el límite superior de los activos locales externos se mantienen.

En los testes de tipo de PCM mixto, se confirmó el CLI que especificó la antigua auditoría y el rango de expresión, la ignorancia y la contradicción de la rango, y el rechazo de los toques duplicados. También se ha confirmado el número de referencias de la clasificación 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se resumen los límites de entrada de pruebas de CLI y el diagnóstico en caso de fracaso en una tabla de verificación de ejecución común en ambos idiomas.

<a id="2026-11-28--pcm監査のcli照合"></a>
## 2026-11-28 — La evaluación del PCM.

Validator CLI de ambos SDK `--pcm-audit` Se añadió. Entre el nombre de los miembros de la auditoría y el perfil de JSON, Claim ID, Indice de pruebas, OSTFP, y el informe, y el activo externo sólo lee un conjunto de identificadores de recursos y archivos locales explicados. Aplicar un límite máximo de 16 MiB y un total de 64 MiB para llamar a las API de auditoría de paquetes existentes. Utilizar el alcance de prueba conservado.

En el test de objetos de TypeScript, se verificó la coherencia entre los resultados de CLI y SDK, el código de final en falta de activo 1 y el código de final de ID externo duplicado 2. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, para los registros de auditoría de la versión 1 que no tienen un rango de prueba, se establece una especificación de rango explícita en CLI.

<a id="2026-11-28--パッケージpcm監査の一括照合"></a>
## 2026-11-28 — El paquete de control del PCM.

De acuerdo con la regla de fusión de recursos fija 5.4.0 y la regla de fusión de bites completos, se añadió un API de verificación de paquetes para ambos SDKs. El informe y cualquier identificador de OSTFP, la diferencia de suministro por Manifest, el conjunto de ID de activo de observación seleccionada, y la totalidad de los activos internos y externos. Utilice el mismo proceso de solución de activos que la API de recuento, sin obtener URI ni comparar PCM.

En los testes de PCM Mixed TypeScript, se confirmó el rechazo de la unificación, la falta y modificación de los activos externos, el límite de bits total y la diferencia de suministro correcta, si los activos dependientes necesarios no están disponibles en la lista de auditoría. También se ha confirmado el número de referencias de la clasificación 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se elaborará el alcance y los resultados de la prueba que puede ser utilizado por CLI.

<a id="2026-11-28--pcm監査レコードのostfp全体の識別子"></a>
## 2026-11-28 — Identificadores de los registros de auditoría de PCM de la OSTFP completa

De conformidad con el principio de fijo de 5.4.0 bits completo, los registros de auditoría de PCM generados de los paquetes en ambos SDK se aseguraron de que el SHA-256 y la longitud de todo el OSTFP se conservan arbitrariamente. Se puede guardar y descuidar de manera clara. El control de la diferencia de suministro de la auditoría se ajusta a un trabajo completo si hay un identificador. La versión existente 1 sin identificador combina el informe y la vinculación de Manifest en el ámbito tradicional.

En los testes objeto de TypeScript se confirmó que la aceptación del paquete original, el rechazo de reembolsos que cambió sólo la modificación de Manifest, y la revisión que ignoró el identificador, se confirmó que la misma vinculación de reembolsos puede coincidir. También se ha confirmado el número de referencias de la clasificación 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se establece el rango de diferencia de suministro y la cobertura que se puede comprobar en una sola operación.

<a id="2026-11-28--監査記録の供給区分とmanifestの照合"></a>
## 2026-11-28 — Diferencia entre el registro de auditoría y el manifiesto.

Utilizando la conexión de recursos de reproducción fija 5.4.0, se añadió un API que combina con el paquete ID de suministro externo de los registros de auditoría PCM en ambos SDK. Descripción completa de los datos y observaciones del informe, identificador de los activos y comprobación de la integración de los identificadores de suministro externo y la falta de vinculación Manifest para cada activo incluido en la lista de auditoría. Este examen no incluye la recuperación de los baitos externos ni la prueba de identidad de todo el ZIP.

En el test de TypeScript, se confirmó la aceptación de las diferencias de suministro correctas y el rechazo por la adición, ausencia o diferentes informes de ID externo. Se ha comprobado la clasificación de las categorías 19 del Registro de Condiciones. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se elaborará la forma de guardar el paquete original entero de manera arbitraria en los registros de auditoría.

<a id="2026-11-28--processと観測環境を含む監査範囲の共通検証"></a>
## 2026-11-28 — Verificación conjunta de los niveles de auditoría, incluyendo el proceso y el entorno de observación

De acuerdo con las secciones 5.4.0 de Reproducibility, los test PCM combinados de ambos SDK incluyeron tres activos: los parámetros del proceso, la dependencia de su flujo y la composición de un entorno de observación diferente. Recupera los registros de auditoría como JSON y reincorpora todos los activos sin especificar un rango adicional. Se rechaza si uno de los tres activos está ausente de la lista.

Se han realizado 45 pruebas de fuente de TypeScript y se han comprobado las referencias de la clasificación 19 de los registros de compatibilidad. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, el registro de auditoría establece la gama de ID de suministro externo que se puede conectar con la vinculación Manifest del OSTFP original.

<a id="2026-11-28--pcm監査レコードに検査範囲を保存"></a>
## 2026-11-28 — Conservar el alcance de prueba en los registros de auditoría PCM

5.4.0 Reproducibility de la observación y la diferencia y el control de la versión 1 del formato de auditoría local. `evidenceScope` Se añadió. Las entradas de ambos SDK se registran con tres valores falsos que incluyen los activos de la dependencia, el proceso y el entorno de observación. El examen de cobertura utiliza las condiciones registradas y se niega si la designación explícita de la parte convocante es contradictoria. En la versión 1 de los registros tradicionales, el lado de la llamada puede especificar el rango.

En los testes de TypeScript, se confirmó la recuperación de la gama de almacenamiento, la recepción de los registros de la versión anterior, la contradicción y el rechazo del tipo falso. Se ha comprobado la clasificación de las categorías 19 del Registro de Condiciones. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se establece un caso común de almacenamiento y reconciliación que añade efectivamente el activo del proceso y el entorno de observación.

<a id="2026-11-28--選択した観測に対する監査素材の網羅性"></a>
## 2026-11-28 — La cobertura de los activos de auditoría para las observaciones seleccionadas

Reutilizó el procesamiento existente que sigue las referencias de activos en los apartados 3, 5 y 8 de la Figura 5.4.0 Reproducibility, y agregó a ambos SDK un examen de rango selectivo de los registros de auditoría. El Implementation Profile resuelve los activos necesarios para la observación de PCM que se mantienen en pino y combina una lista de registros de auditoría con el conjunto de ID. La dependencia, el proceso y el entorno se incluyen por el llamador. También se pueden utilizar APIs que reincorporan sólo los activos en la lista existente.

En un test de objetos de PCM mixto, se confirmó la recepción de la lista correcta, la ausencia de activos seleccionados y el rechazo de activos fuera de la rango en que los bajos completos coinciden. También se ha confirmado el número de referencias de la clasificación 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se elaborará un método posterior compatible para mantener la declaración de alcance de prueba en los registros de auditoría.

<a id="2026-11-28--ローカル監査レコードの証拠再照合"></a>
## 2026-11-28 — Revisión de los registros de auditoría local

De acuerdo con los apartados 3. y 8. de la Reproducibilidad fija 5.4.0, se añadió un API que reincorporaba el informe en el registro de auditoría PCM de la versión 1 de ambos SDK y el bit completo del activo. Identificar el ID de observación, el ID de reclamación, el estado y la base del informe, y alinear cada activo enumerado con los registros de auditoría y las declaraciones de recursos del informe. La reexecución de la comparación o la cobertura de los activos enumerados en el registro de auditoría no se incluye en el ámbito de la prueba.

Se añadió a la prueba PCM mixta común la reincorporación después de la conservación de JSON, el cambio en el estado de informe y el rechazo de la falta de activos externos. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se elaborará un examen de que la lista de activos de los registros de auditoría cumple con el rango de elección.

<a id="2026-11-28--pcm比較不能のローカル監査記録"></a>
## 2026-11-28 — Un registro de auditoría local incomparable de PCM

5.4.0 Reproducibility de acuerdo con la identidad de pruebas y la diferencia de observaciones en los apartados 3 y 8, ambos SDK `PcmComparisonUnavailableError` Se ha añadido un API para convertir JSON en registros de auditoría locales. La versión 1 tiene la longitud de SHA-256 de los informes y los activos asociados, el ID de Claim y Observación, el estado de informe original y la base, los valores de incompatibilidad, el ID de suministro externo. No se incluyen las líneas bits originales y los valores de cálculo.

El test de objeto de PCM mixto añadió el movimiento JSON de los registros de auditoría, la identidad de los activos y el mantenimiento del estado de informe original. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se define el rango de reincorporar los registros de auditoría y los informes originales.

<a id="2026-11-28--比較条件が不一致の場合の照合済みpcm証拠"></a>
## 2026-11-28 — En caso de incumplimiento de las condiciones comparativas, la prueba del PCM

Figura 5.4.0 Reproducibility de conformidad con los apartados 3, 6.3 y 6.4, que no coinciden con las condiciones de comparación de PCM en ambos SDK `PcmComparisonUnavailableError` Se ha extendido. Cuando se cumple el trabajo completo, la declaración de decodificación y la ventana de selección, se mantiene la evidencia y los puntos y los valores de desacuerdo. Si se combinan los activos dentro y fuera del paquete, también se mantiene el ID de activos externo. Los códigos de diagnóstico SDK existentes heredan y no generan valores comparativos.

En los testes de tipo TypeScript, se encontró la diferencia entre el número de cuadros de canal y ritmo, el bits de entrada externa y el estado de informe, y el diagnóstico fuera del alcance. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se considerará una forma de explicación para la auditoría que puede permanecer sin la publicación de razones incomparables y resultados de verificación.

<a id="2026-11-28--混合pcmのレートチャンネル診断"></a>
## 2026-11-28 — Diagnóstico de canales de velocidad de PCM mixto

De acuerdo con las condiciones de comparación de las secciones 6.3 y 6.4 de Reproducibilidad Figura 5.4.0, los dos SDK diagnostican individualmente la inconsistencia entre las tasas de muestra, el número de canales y el número de ramas selectivas de PCM. En el vector común, se añadió la condición para comparar los activos de paquete de estereotipo de 48 kHz con los estereotipos externos de 44.1 kHz o monolares de 48 kHz. Las declaraciones de hash y decodificación de los activos externos se ajustan a cada WAVE para examinar las inconsistencias de las condiciones comparativas.

Tipo de prueba en los dos casos. `SDK.UNSUPPORTED_FORMAT` Se ha confirmado el diagnóstico, incluido las condiciones de prueba. También se ha confirmado el número de referencias de la clasificación 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se considerará la forma de resultado que mantendrá los hechos de los activos verificados en el momento de no ser comparable.

<a id="2026-11-28--混合pcmの無効な比較窓と診断位置"></a>
## 2026-11-28 — La ventana de comparación infiel y la posición de diagnóstico del PCM mixto

De acuerdo con Reproducibility 5.4.0 §§6.3–6.4, los vectores PCM compartidos cubren ventanas explícitas de distinta longitud para recursos internos y externos y una ventana externa que supera el fin de archivo. Ambos SDK incluyen en el diagnóstico de rango los JSON Pointer de la Claim y la ventana de comparación del informe.

Tipo de prueba en el test de tipo TypeScript, que no es compatible. `SDK.UNSUPPORTED_FORMAT` y fuera de la extensión. `SDK.UNRESOLVED_RESOURCE` Y bien `/claims/0/reference/selector/window` He confirmado el. También se ha confirmado el número de referencias de la clasificación 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se verifica la inconsistencia de los canales de tasa de muestra en PCM mixto y el rango de diagnóstico de cada uno.

<a id="2026-11-28--パッケージ内外のpcmと異なる開始位置のrms比較"></a>
## 2026-11-28 — Comparación de RMS de diferentes posiciones de inicio con PCM dentro y fuera del paquete

De conformidad con la fijación 5.4.0 Reproducibility 6.4 y 8, se añadió las condiciones para comparar el marco 1 de un vector PCM común con el marco 0 de referencia externa. En ambos test de SDK, se verifica la coherencia con los valores esperados de RMS 0.375 y el número de marco comparativo 1, y los valores de medición reportados. La ventana de comparación es un marco que combina un total de 104 bits de WAVE completo.

El test de los objetos de TypeScript fue exitoso y se confirmó el rechazo en 103 bits. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, verifica la longitud de la ventana de desacuerdo y el alcance fuera de la ruta que combina los activos dentro y fuera del paquete.

<a id="2026-11-28--パッケージ内外のpcm素材を併用する共通検証"></a>
## 2026-11-28 — Verificación común que combina los activos PCM dentro y fuera del paquete

De conformidad con la Figura 5.4.0 Reproducibility 3, 6.3 y 8, se añadió las condiciones para combinar las referencias comparativas entre los objetos dentro del paquete y la oferta externa a la vector común PCM existente. Ambos los test de SDK compone WAVE de la misma columna de PCM estereotipo para recualificar el error absoluto máximo en la OSTFP derivada sin vinculaciones Manifest de los activos externos. Se examinan dos cuadros, un límite de 104 bytes en total, la falta de activos externos y la modificación del mismo tamaño.

Se han realizado 45 pruebas de fuente en TypeScript. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, verifique las ventanas de apertura de diferentes posiciones de inicio con la misma configuración de activo y graba el rango de verificación de ejecución de SDK.

<a id="2026-11-28--明示的に供給したパッケージ外証拠の照合"></a>
## 2026-11-28 — El pacote que se presenta fuera de la evidencia.

De acuerdo con la identidad de los recursos de Figura 5.4.0 Reproducibility Secciones 3, 8 y el tratamiento de URI, se añadió un mapa de activo externo a las API de recuento de los paquetes de ambos SDK. Sólo aceptar el ID no vinculado en el rango de elección, y combinar los activos vinculados de Manifest con un límite de bits común. El resultado de los recuerdos devuelve el ID utilizado en la oferta externa. No hay cambios en la URI ni en el Manifest.

En los testes de objetos de TypeScript se confirmó la completación de la dependencia externa, el límite del límite superior compartido, la modificación de la misma longitud, la inscripción de la identificación vinculada y el rechazo de la identificación externa. También se ha confirmado el número de referencias de la clasificación 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se elaboran los datos de verificación comunes de la computación PCM que combina el paquete y los activos externos.

<a id="2026-11-28--パッケージ内証拠による観測値の再計算"></a>
## 2026-11-28 — Redescubrir los valores de observación por prueba en el paquete.

De acuerdo con las versiones 5.4.0 de Reproducibility 3, 6 y 8, se añadió un API para recualificar los valores de observación de los activos vinculados al Manifest en ambos SDK. Reutilizado para la comparación existente, el activo no vinculado es un error. Antes de copiar el activo, se aplicó un límite de bits individual y total, y en PCM se obligó a un límite de marco. El rastreo de dependencia está en funcionamiento por defecto y no obtendrá ningún activo de URI.

En el test de objetos de TypeScript, se verificó la comparación de bajas en el paquete y el recuento de los errores máximos de PCM, la dependencia no vinculada, el límite de bajas y la especificación del límite de cuadro de PCM. La implementación de Python y la construcción oficial de TypeScript no se han realizado. A continuación, se considerará el contrato de conciliación en el caso de que la parte expresa de los activos fuera del paquete lo llame.

<a id="2026-11-28--選択した観測のパッケージ内素材可用性"></a>
## 2026-11-28 — Disponibilidad de activos en el paquete de observación seleccionado

Física 5.4.0 `docs/REPRODUCIBILITY.md` De acuerdo con los versículos 3, 5 y 8, ambos SDK seleccionaron las observaciones que el perfil de implementación dejó pino, y agregaron una API para confirmar la falta de vinculación Manifest del activo necesario. Compartir el proceso de selección de los activos existentes y la complejidad completa de los activos existentes. En la configuración inicial, la dependencia incluye los activos del proceso y el entorno de observación en la opción. URI no se puede obtener.

Se han realizado 45 pruebas de fuente en TypeScript. Devolver 2 activos vinculados y 1 activos de dependencia no vinculados, excluir declaraciones no relacionadas, y verificar si sólo elegir activos directos. La verificación de ejecución de Python y la construcción oficial de TypeScript no se han realizado. A continuación, elaboraremos una API para recalcularse utilizando los activos suministrados en el paquete a partir de este resultado.

<a id="2026-11-28--manifestで束縛されていない証拠素材"></a>
## 2026-11-28 — La evidencia no está vinculada por el Manifiesto.

Física 5.4.0 `docs/REPRODUCIBILITY.md` 3o y 10o. `docs/PACKAGE_AND_MIGRATION.md` Confirmó la vinculación de los recursos. El OSTFP Validator de ambos SDK devolverá hasta 32 recursos de Reproducibility no vinculados a Manifest en el momento de la prueba de paquete exitosa. CLI también extrae la misma información de disponibilidad y el código final se mantiene con éxito. La URI se mantiene y no hace ninguna estimación de obtención o identidad.

En los testes de objetos de TypeScript y CLI, 32 de los 33 añadidos y la bandera descuidada se devuelven, y los diagnósticos habituales confirmaron que el código final en el vacío era 0. También se ha confirmado el número de referencias de la clasificación 19. La verificación de ejecución de Python y la construcción oficial de TypeScript no se han realizado. A continuación, se elaboran los activos necesarios para la observación seleccionada y las conexiones de disponibilidad limitadas a su dependencia.

<a id="2026-11-28--大規模依存グラフとostfpの所見上限"></a>
## 2026-11-28 — Los límites de dependencia masiva y los límites de OSTFP.

Física 5.4.0 `docs/SPECIFICATION.md` y `docs/PACKAGE_AND_MIGRATION.md` He confirmado el. En el Manifiesto 1.4 se utilizó un único informe de Reproducibilidad para comprobar el límite superior, ya que hasta un documento activo de la misma función. En ambos SDK, el OSTFP Validator ha convertido el examen de dependencia de los recursos en una etapa especial para resolver el problema que antes terminó el examen de miembros en un ciclo. Las entradas normales rechazan el ciclo como siempre.

Se han realizado 45 pruebas de fuente en TypeScript. Se han confirmado 12.000 ciclos de auto-circuito en el final de la cadena de dependencia, 32 ciclos independientes dentro de la OSTFP y diagnósticos de límite superior, y rechazo de descarga normal. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se seguirá el examen en el informe para verificar la gama de pruebas que no pueden ser diagnosticadas por los vínculos de recursos de Manifest.

<a id="2026-11-28--独立した循環の集約"></a>
## 2026-11-28 — Un círculo independiente.

Figura 5.4.0 Reproducibility se extendió el test no circular de la sección 5 para que cada componente de conexión sólida que circula en ambos SDK regresara su visión. Las diferencias de ruta dentro del mismo componente no se repiten y el número de identidades del mismo componente es máximo de 16 unidades. No se utilizan los reembolsos, el límite máximo de la recogida se comparte con el diagnóstico de referencia.

Un vector común `sdk/fixtures/reproducibility-cycles.json` Utilizando, en dos pruebas de Tipescrit se han identificado dos componentes de los recursos y el proceso, excepto las líneas que dependen de la circulación, un límite superior y dos límites. La verificación de ejecución de Python y la construcción oficial de TypeScript no se han realizado. A continuación, verifique el límite de diagnóstico en un paquete con gran gráfico de dependencia y varios informes.

<a id="2026-11-28--依存配列の位置と循環の診断"></a>
## 2026-11-28 — Diagnóstico de la posición de la secuencia de dependencia y el ciclo.

De acuerdo con el parágrafo 5 de Reproducibilidad 5.4.0, los dos SDK devuelven el Pointer JSON con la etiqueta en los elementos no resoltos y repetidos de la secuencia de dependencia. El mismo tipo de análisis se utiliza para el examen de ciclo. El diagnóstico de la circulación incluye un máximo de 16 IDs de la ruta circular real, y las líneas que sólo se refieren a la circulación son excluidas de la ruta.

En el test de objetos de TypeScript, se verificó simultáneamente el ciclo que llega a los elementos no resueltos, los elementos reproducidos y la misma secuencia de dependencia. También se ha confirmado el número de referencias de la clasificación 19. La verificación de ejecución de Python y la construcción oficial de TypeScript no se han realizado. A continuación, se establece la gama y el vector de verificación para reportar independientemente varios ciclos.

<a id="2026-11-28--資源依存とprocess単位の診断"></a>
## 2026-11-28 — La dependencia de los recursos y el diagnóstico de las unidades de proceso

De acuerdo con el capítulo 5.4.0 de Reproducibilidad, se ha hecho que las dependencias de recursos y de proceso sean verificadas en unidades en ambos SDKs. El examen de referencia relacionado del proceso se independizó de la dependencia, para que no desapareciera el diagnóstico de una línea por falta de otra. El ciclo se verifica en una lista de dependencias que se puede resolver. Los problemas de la lista se solucionan excepto en el caso de los problemas.

En un test de TypeScript, se comprobaron que cuatro referencias no resueltas en los recursos, software, proceso y Claim regresan al mismo tiempo con una ubicación. También se ha confirmado el número de referencias de la clasificación 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se añade a la diagnóstico el identificador que está involucrado en las adhesiones y en el ciclo de la lista de dependencia.

<a id="2026-11-28--reproducibilityの複数所見と上限"></a>
## 2026-11-28 — Reproducibilidad y límite de reproducción.

Se permitió agregar los controles de referencia independientes dentro del informe de 5.4.0 en ambos SDKs. El límite superior de la API estándar será determinado por el lado de la llamada. OSTFP Validator devolverá un máximo de 32 casos y, si se detecta una observación adicional, dará un diagnóstico límite. Los primeros errores tradicionales también se mantienen. Correción del error en la variable de ubicación de Claim Observation en la implementación anterior de Python.

En el test de objetos de TypeScript y en el CLI, se verificaron las referencias no resueltas de Clam y medio ambiente en la misma Observación. También se han confirmado los límites de la línea 1 y 2 y las clasificaciones del registro de conformidad 19. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, los diagramas de Proceso y Recursos que se reúnen en un solo grupo se devolverán a cada punto independiente.

<a id="2026-11-28--reproducibility参照エラーの位置とcli照合"></a>
## 2026-11-28 — Reproducibility referencia de la ubicación del error y la conexión CLI

De acuerdo con la estructura de informes fija 5.4.0, ambos SDK han añadido JSON Pointer, que ha puesto el punto de partida de los miembros del informe en la diagnóstico de referencia de Claim, Observación, Proceso y activo ambiental. El diagnóstico que no pertenece a un solo campo, como un ciclo, se refiere a todo el miembro. Luego, comienza realmente el CLI de TypeScript y lo mismo que el SDK sobre el paquete derivado de la versión fija 09 `/observations/0/claimId` Confirmó que lo devolvió. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, agregar varios errores de referencia independientes con un límite superior.

<a id="2026-11-28--ostfp-validatorへのreproducibility参照検査の統合"></a>
## 2026-11-28 — Integración de los test de referencia Reproducibility a OSTFP Validator

Física 5.4.0 `docs/REPRODUCIBILITY.md` El examen de referencia del informe que corresponde a los apartados 3 a 5, 7 a 8 se integró en el OSTFP Validator de ambos SDK. ZIP, Manifest, miembro y estructura de los recursos después de la prueba `reproducibility-graph` ejecutarlo . Devolver los nombres de los miembros del informe fallido, el puntero de ruta, el código de diagnóstico y los detalles, y mantener archivos y proyectos descargados.

En TypeScript se ha verificado el paquete derivado que ha recualificado Manifest para cambiar el ejemplo fijo 09 y sólo la referencia de Claim en Observación. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, añade el JSON Pointer para identificar el error de referencia en el informe y devolver la misma posición con CLI y SDK.

<a id="2026-11-28--reproducibility報告書全体の局所参照検査"></a>
## 2026-11-28 — Reproducibilidad de los datos de la revisión local.

Física 5.4.0 `docs/REPRODUCIBILITY.md` De acuerdo con los apartados 3 a 5, 7 a 8 y el esquema correspondiente, se añadió API de prueba que no necesitaba la elección de la observación a ambos SDK. Verificar la circulación de recursos y procesos, los activos ambientales y las referencias locales del proceso. En la siguiente obra, las referencias a los elementos de Claim, el activo, el método, el proceso y la observación, el medio ambiente, el proceso y las pruebas también se incluyeron en el objeto de la prueba. Mantener el informe original.

En el test de objetos de TypeScript, se confirmó la recepción del caso fijo 09, los bajos originales, los ciclos de proceso no seleccionados y el rechazo de Claim no resuelto. La verificación de ejecución de Python y la construcción oficial de TypeScript no se han realizado. A continuación, el OSTFP Validator llama a este examen y le conecta a los miembros objeto.

<a id="2026-11-28--公式developへの保存と再計算時の証拠範囲"></a>
## 2026-11-28 — El rango de evidencia de la conservación y el recuento en el desarrollo oficial

Conectar local a GitHub oficial y comprometerse con los estándares de desarrollo, SDK, documentos y pruebas `dbc0e26` Como `develop` Puso en el pulso. La operación se ha registrado en AGENTS.md. El ZIP original de fijación 5.4.0 coincide con el SHA-256 pinado y se excluye el directorio de referencia desarrollado.

A la comparación de equivalencia y al recuento de los errores de PCM, se añadió un argumento que permite elegir la combinación de la dependencia indirecta, el activo de proceso y el activo ambiental de observación en ambos SDK. Antes de comparar el balance de bajas de los activos seleccionados, compare los límites existentes. En el test de tipo TypeScript, se confirmó el recuento con el activo ambiental y la diagnosis de la falta de activo. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, el gráfico de declaración de reproductividad 5.4.0 está establecido para determinar el rango de verificación de Validator sin elecciones de observación.

<a id="2026-11-28--observationが指定する環境素材の完全バイト照合"></a>
## 2026-11-28 — La observación de los activos medioambientales.

Física 5.4.0 `docs/REPRODUCIBILITY.md` En el capítulo 3, 4, 8 y los esquemas correspondientes se han comprobado los Environment, Software y RandomStream. En ambos SDK, el entorno de Observación declaró la composición, los resultados del software, las cifras de descuento y el estado inicial, para que se pudiera combinar completamente con opciones individuales. Se puede utilizar si no hay proceso. Cada ID de activo se conta sólo una vez dentro del límite superior común, y si se combina el rastreamiento de dependencia, los activos ambientales también se añaden al punto de partida. Las evaluaciones humanas que no especifican el medio ambiente devolverán una lista de ID vacío.

Los testes de fuente de TypeScript han sido exitosos. Se han confirmado activos compartidos, seguimiento de dependencias, bajas de activos y ausencia de declaraciones, límite total. La verificación de ejecución de Python y la construcción oficial de TypeScript no se han realizado. A continuación, se organizan los ejemplos de uso en caso de especificar el proceso, cada rango de prueba del entorno de observación a la vez y el rango de aplicación para las API de recuento de informes.

<a id="2026-11-28--process由来の素材の完全バイト照合"></a>
## 2026-11-28 — La totalidad de los activos procedentes del proceso.

Física 5.4.0 `docs/REPRODUCIBILITY.md` Se ha visto los apartados 3 a 5, 8 y el esquema correspondiente, y se ha implementado la opción de agregar los activos procedentes del proceso a las pruebas de ambos SDK. A excepción de las repeticiones por ID de activo, se verifica la longitud y el SHA-256 en los límites superiores individuales y totales existentes. Cuando se combina la opción de seguimiento de dependencia, los activos añadidos también son el punto de partida. Luego se analizó el punto de inicio y el resultado de la dependencia.

En Node 24.19.0 se han realizado 44 pruebas de fuente de Tipecrist. Se confirmó la falta de bajas, la modificación, el límite total y la combinación de seguimiento de dependencia en los testes objeto. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, considerar el rango independiente de los activos que se refiere directamente desde el entorno de Observación sin Proceso.

<a id="2026-11-28--processと実行環境の局所参照"></a>
## 2026-11-28 — Ver el proceso y el entorno de ejecución.

Física 5.4.0 `docs/REPRODUCIBILITY.md` 4o, 5o y 8o. `schema/ostf-reproducibility-1.0.schema.json` De acuerdo con esto, ambos SDK examinan los procesos accesibles que Claim y Observation se refieren. Asegúrese de que no hay círculos en el gráfico de dependencia del proceso, y resolver el software y los flujos de desigualdad dentro de un entorno especificado. A continuación, se añadió un proceso para resolver la configuración, los archivos de ejecución, las cifras de desigualdad y el ID de activo de estado inicial en el registro de recursos. Los resultados de la prueba de referencia `provenance` devolver como

En 44 pruebas de fuentes de TypeScript, se han verificado referencias no resueltas en el orden de llegada, la circulación, el software y el sido. La verificación de ejecución de Python y la construcción oficial de TypeScript no se han realizado. El siguiente proyecto es la llamada de recursos procedentes del Proceso y la verificación de API y límites superiores, que se incluyen claramente en la conexión de bit completo por parte de la parte.

<a id="2026-11-28--観測証拠の間接依存素材"></a>
## 2026-11-28 — Propiedades indirectas de la evidencia de observación.

Física 5.4.0 `docs/REPRODUCIBILITY.md` 3o, 5o y 8o. `schema/ostf-reproducibility-1.0.schema.json` y `Resource.dependencies` A continuación, se añadió la opción de combinar el bit completo de los activos dependientes que llegan directamente de los activos en ambos SDK. Las dependencias compartidas se cuentan una vez por ID y se aplican los límites superiores individuales y totales existentes. La evaluación de la circulación reutilizó el gráfico de los recursos del paquete. Entonces, se devuelve el ID de punto de inicio y el ID de dependencia de cada activo para la auditoría. Las llamadas existentes hacen una conexión directa con las tradicionales.

Los testes de tipo TypeScript y los testes de fuente han sido exitosos. Confirmó la dependencia compartida, los límites de los límites de suministro, la falta de empleo de suministro y declaración, el ciclo y los resultados de la auditoría. En la sección 19 de la lista de datos se ha registrado el número de referencias. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, el artículo 5 de la norma. `Process` y la observación del entorno local.

<a id="2026-11-28--外部手法評価プロトコルの証拠照合"></a>
## 2026-11-28 — Proyectos externos y pruebas de protocolo de evaluación

Física 5.4.0 `docs/REPRODUCIBILITY.md` 3o, 7o y 8o. `schema/ostf-reproducibility-1.0.schema.json` En ambos casos, la evidencia de los SDK. `methodResourceId` y `protocolResourceId` Se añadió. El activo corresponde a los activos completos dentro del límite de bits existente, manteniendo el informe original y el activo. Para el juicio humano. `human-decision` Recuerda y devuelve la pregunta original. Como siguiente proyecto, se añadió un proceso para confirmar la integridad en el informe a partir de los valores de medición, unidades y valores de la metodología reportada. La verificación de la repetición de la metodología y el valor de medición permanece en el exterior.

En los testes de fuente de TypeScript, se encontró una falta de activo externo, un cambio en el mismo tamaño, una desacuerda de la base de la evaluación, una falta de valores de informe, una desacuerda, una desacuerda y una diferencia de unidades. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, se utilizará el gráfico de dependencia de los recursos en el capítulo 5 para tratar el total de la dependencia que llega directamente del activo como otro ámbito de prueba.

<a id="2026-11-28--pcm誤差の再計算と測定記録の照合"></a>
## 2026-11-28 — Reparación de los errores de PCM y el registro de medición.

Física 5.4.0 `reference/ostf-5.4.0/docs/REPRODUCIBILITY.md` 6.3 y 6.4 y 8 de la misma versión. `schema/ostf-reproducibility-1.0.schema.json` He visto a la. En ambos SDK, se implementó una API que recuenta el error absoluto máximo y el error RMS de 16 bits PCM WAVE utilizando un decodificador explicado. Verificar la declaración de descuento y bits completos de los activos suministrados y tratar las ventanas conjuntas, conjuntas y individuales. En la siguiente fase, se realizó la combinación de los valores, unidades, cuantía de ramas y número de canales de Measurement. La unidad de comparación es la espesor de normalización, y devuelve separadamente los resultados de la complejidad de los registros de medición y el estado recuestionado.

En el nodo 24.19.0, 44 pruebas de fuente de TypeScript han sido exitosas. Un vector común `sdk/fixtures/pcm-observation-comparison.json` En el error máximo de 0.5, RMS alrededor de 0.3535533905932738, selección de rango, límite superior, datos metadatos no coincidencia se confirmó y la coherencia de rango de medición, inconsistencia y desigualdad también se confirmó en el test objeto. Python Runtime y la edificación oficial de TypeScript no se ejecutan. A continuación, las normas fiestas. `identified-method` y `human-protocol` Compatible con los resultados externos y el contenido de los informes, manteniendo la información que pertenece a la ejecución y la evaluación humana.

<a id="2026-11-28--等価比較の測定記録との照合"></a>
## 2026-11-28 — Comparar los valores con los registros de medida.

Física 5.4.0 `REPRODUCIBILITY.md` El capítulo 8 y `ostf-reproducibility-1.0.schema.json` y `Measurement` En el caso de las dos SDK, se ha hecho un recuento independiente para comprobar la comparación de tipos, unidades y valores falsos de los registros de medición correspondientes. Incluye la falta, el tipo y la falta de unidad, los candidatos múltiples, la coherencia y la desacuerda en el resultado. De nuevo, la contradicción con el estado de informe no cambia el informe original.

El Node 24.19.0 ha realizado 44 pruebas de fuente. Utilizando los informes de derivados de los ensayos elaborados en el caso fijo 09, los valores de medición coinciden con el recuento, pero el estado de informe confirmaron los casos contradictorios, los números 0, las diferencias de unidades, las diferencias de género comparado y las mediciones repetidas. Python y la edificación oficial de TypeScript no se implementan. En la investigación de la siguiente obra, se confirmó que el procesamiento PCM existente se encarga principalmente del examen de los activos y la información de marco. A continuación, se define las condiciones de entrada y decodificación que pueden redimensionar los errores de PCM en las secciones 6.3 y 6.4 de la norma fija.

<a id="2026-11-28--reproducibilityのバイトjson値比較"></a>
## 2026-11-28 — Comparación de los valores JSON de Reproducibility

Física 5.4.0 `REPRODUCIBILITY.md` 6.1 y 6.2 y `ostf-reproducibility-1.0.schema.json` En el caso de que los dos actores se encuentren en un SDK. `bytes-equal` y `json-value-equal` Se ha añadido una API para re-calcular. Tratar el rango de bajos, JSON Pointer, ID local y repartir el estado de informes y los resultados de recuento. No hay referencia comparativa. `preserved-result` La comparación de empleo verifica el identificador total del objeto.

El Node 24.19.0 ha realizado 44 pruebas de fuente. Se ha confirmado que el JSON de la etiqueta separada en el caso fijo 09 no es coherente con los bajos y coincide con los valores JSON. La gama y la selección de ID local, la identificación duplicada, los números que pierden la precisión y la falsificación de Unicode también se han verificado. Python y la edificación oficial de TypeScript no se implementan. A continuación, los tipos de comparación, unidades y valores incluidos en el Measurement del informe se combinan con el resultado de la recaudación.

<a id="2026-11-28--observationの対象証拠素材の直接照合"></a>
## 2026-11-28 — Observación de los objetos y la evidencia del activo.

Física 5.4.0 `REPRODUCIBILITY.md` 3o y 8o. `ostf-reproducibility-1.0.schema.json` y `Subject`、`Observation`、`Resource` En ambos casos, con SDK. `met`／`unmet` El objeto de observación reportada, referencias comparativas, activos obligatorios y pruebas adjuntas se ajustan a la longitud de SHA-256 de un bit completo suministrado. El mismo ID de activo se cuenta una sola vez, y también se verifica el observador y la evidencia del horario y las referencias del entorno. Los resultados de los informes no se recuentan y limitan el alcance de la prueba a una fusión directa de activos.

El Node 24.19.0 ha realizado 44 pruebas de fuente. Los datos derivados específicos de la prueba, elaborados en el caso fijo 09, incluyen la eliminación repetida de los activos, la falta de activos, la modificación de la misma longitud, el límite máximo de los bajos totales,`not-run` Confirmó su rechazo. Python y la edificación oficial de TypeScript no se implementan. A continuación, recualce los criterios de comparación de bajas de un estándar fijo y JSON con el activo objeto completo.

<a id="2026-11-28--implementation-profileの証拠参照照合"></a>
## 2026-11-28 — Implementation Profile de los datos.

Física 5.4.0 `IMPLEMENTATION_PROFILES.md` El número 9 y `REPRODUCIBILITY.md` Se ha visto el capítulo 8 y se ha combinado el SHA-256 byte de los documentos de prueba que se proporcionan en ambos SDK y se ha añadido una API para resolver la reclamación o observación de Reproducibility 1.0 con un ID de registro. Observation confirma las referencias a Claim en el mismo informe. Los informes externos devuelven el resultado completo del trabajo y no interpretan el contenido.

44 pruebas de fuente en Node 24.19.0 fueron exitosas y los testes de objetos que añadieron cambios de la misma longitud fueron exitosos. En el caso de los números de 07.09 `authored-fixture` y `not-run` Se ha confirmado el rechazo de la retención, la referencia anterior no coincide con la corrección de la ficha. Python y la edificación oficial de TypeScript no se implementan. A continuación, se concretará la coherencia de las pruebas y los objetos que tienen el informe de ejecución, evaluación independiente y decisión humana.

<a id="2026-11-28--implementation-profileの単一offer要求照合"></a>
## 2026-11-28 — Implementation Profile de una oferta única.

Física 5.4.0 `IMPLEMENTATION_PROFILES.md` De acuerdo con los capítulos 7 a 10, se añadió a ambos SDK un API que corresponde a una oferta que especificó el requisito de módulo, familia, versión y acción y condiciones digitales. Busca los Claims que responden a cada línea de solicitud y combina los límites superiores y los valores de respuesta. Si no se puede determinar el límite, si el límite exigido no es declarado, la oferta de producción específica no se resuelve. El uso de la dependencia y la declaración de conformidad se tratarán por separado.

En Node 24.19.0 se realizaron 43 pruebas de fuente. El caso fijo 07 confirmó la coherencia, el error de versión, las operaciones no declaradas, la violación de los límites superiores, las operaciones únicas para otras ofertas, la dependencia inaccesible y la generación de ofertas no resolvidas. Python y la edificación oficial de TypeScript no se implementan. A continuación, se procederá al tratamiento que coincida con la referencia de pruebas con el trabajo completo del informe presentado por el llamador.

<a id="2026-11-28--implementation-profileのoffer条件"></a>
## 2026-11-28 — Implementation Profile Condiciones de oferta

Física 5.4.0 `ostf-implementation-profile-1.0.schema.json` y `Limits` y `IMPLEMENTATION_PROFILES.md` A lo largo de los capítulos 7, 8 se aseguró de que ambos SDK se ajustaron a los límites de referencia y los valores de respuesta de la oferta. Devolver el conjunto de los valores mínimos y correspondientes del límite superior de los números y mostrar los elementos vacíos. La dependencia eliminará repetidamente con el ID sólo la parte de la Oferta y los Claims de referencia y mantendrá la disponibilidad en el momento de la declaración.

43 pruebas de fuente en Node 24.19.0 fueron exitosas, confirmando un límite superior más duro, una acumulación de sólo 48 kHz, una incompatibilidad de los canales, una separación con otras ofertas, la eliminación repetida de la dependencia y el rechazo de restricciones ilegales. Python y la edificación oficial de TypeScript no se implementan. Cuando se especifican las condiciones de familia, operación y número requeridas, se procede a un proyecto que cumpla con las condiciones de una oferta única o que coincida.

<a id="2026-11-28--implementation-profile-10の宣言検査"></a>
## 2026-11-28 — Implementation Profile 1.0 de la declaración

Física 5.4.0 `ostf-implementation-profile-1.0.schema.json` y `IMPLEMENTATION_PROFILES.md` De acuerdo con los versículos 2, 6 y 9, se añadió API de lectura a ambos SDK. Mantener la relación de trabajo completo de la entrada, la operación declarada y el alcance y la dependencia de Claim-Offer. Reproducir el ID local, rechazar las observaciones reportadas que se basan en referencias, la extensión de la familia, la confluencia sin límites y la reivindicación. La obtención de pruebas externas o la confirmación de pruebas no se incluyen en este examen.

Se han realizado 43 pruebas de fuente en Node 24.19.0. Con el trabajo de la 07a. `authored-fixture` La conservación, la falta de referencia, el alcance de la versión, el alcance y la base de la falta de información, así como los resultados de las pruebas de objeto incluidos en los límites también han sido exitosos. Python y la edificación oficial de TypeScript no se implementan. A continuación, coincidir con los límites de la misma oferta y detectar las condiciones que no coinciden.

<a id="2026-11-28--固定07チェックポイントの共通バイト検査"></a>
## 2026-11-28 — Prueba de trabajo común de 0.7 puntos de verificación fija

Los dos SDK utilizan la misma entrada. `sdk/fixtures/baseline-session-checkpoint.json` Se añadió. El japonés incluye los resultados, los snapshots de preparación y los eventos de recepción en el bit original de UTF-8 y creó un código de producto y una configuración independiente con la longitud inmediata después de la preparación y después de la recepción del evento y SHA-256 . Se añadió el corte, la longitud excesiva, la diferencia de versión, los registros vacíos, la repetición de los registros de recepción y la modificación de los puntuaciones a las pruebas de descarga y actualización de ambos vínculos.

42 pruebas de fuente en Node 24.19.0 fueron exitosas y los testes de objetos después de la adición de caso de modificación de puntuación fueron exitosos. Se ha confirmado el cumplimiento completo de los requisitos de trabajo con las expectativas comunes y no se ha confirmado ninguna inscripción adicional de cada caso de daño. Python y la edificación oficial de TypeScript no se implementan, y los resultados de ejecución entre las lenguas no se confirman.

Verificamos los criterios del siguiente proyecto. Física 5.4.0 `IMPLEMENTATION_PROFILES.md` Los apartados 6 a 9 se refieren a la familia, la versión, la operación, el alcance, la dependencia y la evidencia individualmente. Por el contrario,`sdk/SCOPE.json` Es un registro de desarrollo independiente y no tiene un identificador de perfil oficial. La siguiente está estable. `ostf-implementation-profile-1.0.schema.json` Comenzar con la lectura segura de la declaración.

<a id="2026-11-28--固定07履歴の条件付き保存"></a>
## 2026-11-28 — 0.7 Conserva con condiciones de historia fija

Conforme a las reglas de modificación de estado de 5.4.0 fijo y de transferencia de prueba, ambos SDK están disponibles `EfficientCheckpointStorage` Se ha añadido un API de historias que se utilizan. Salva los resultados, las snapshots de preparación y los eventos de recepción en el trabajo anterior y verifica de nuevo cuando se lee. El concurso conservará y devolverá el historial almacenado y no se escribe la reenviada del mismo valor. En caso de pérdida de la respuesta, se verifica con la ficha de trabajo completa existente.

El Node 24.19.0 ha realizado 41 pruebas de fuente. Concurso con SQLite, recibiendo reenviado, la respuesta de la pérdida de respuestas y la retención de los bites después de reiniciar. Python y la edificación oficial de TypeScript no se implementan. A continuación, combinar el formato de almacenamiento de ambos idiomas con datos de prueba comunes y verificar la negativa de un marco ilícito y una contabilidad.

<a id="2026-11-28--固定07の状態履歴検証"></a>
## 2026-11-28 — Verificación de la historia del estado de 0.7

Física 5.4.0 `ostf-distributed-session-0.7.schema.json` y las reglas heredadas de «Event and authority» fundamentan una API de ambos SDK que verifica el historial de estado desde una instantánea preparada sin posición. Reutiliza las comprobaciones de autenticación, Score fijado, eventos y reintentos. Calcula las revisiones, Visit, dominios de reloj y asignaciones de Track en orden de aceptación. Limita la cantidad de entradas, los bytes totales y el recorrido de Visit, y conserva los bytes de cada evento en su primera aceptación.

El Node 24.19.0 ha realizado 41 pruebas de fuente. Se confirmó el inicio, la descompensación, el cambio de Visit, la reenviada después de la interrupción y el rechazo de eventos de nuevo estado después de diferentes dominios de relojes. Python y la edificación oficial de TypeScript no se implementan. Para la sostenibilidad, se ha publicado en el transitorio un proyecto de conservación que utiliza la comparación de las versiones de almacenamiento existentes y la actualización de una vez.

<a id="2026-11-28--固定07の受理済みイベント再送"></a>
## 2026-11-28 — Reenvío de eventos 0.7 aceptados.

De acuerdo con las reglas de la herencia de 5.4.0 fijo "Event and authority" y de la entrega de eventos aceptados, se añadió el argumento que transmite el original del registro de host a los controles de recepción de ambos SDK. La edición, la sesión y el puntuación se unen y reciben la modificación y verifican el valor JSON del mismo ID y luego se reenvian. El reenvio mantiene la actual modificación y devolve el trabajo completo de ambas entradas. Con el mismo ID, los valores son diferentes. `SDK.IDEMPOTENCY_CONFLICT`Una antigua modificación sin registro. `SDK.STALE_ARTIFACT` Serán los.

41 pruebas de fuente en Node 24.19.0 han sido exitosas y han confirmado eventos antiguos que no transmiten los valores equivalentes, fracasos de autenticación, conflictos de contenido y registros. Python y la edificación oficial de TypeScript no se implementan. A continuación, se añade un cálculo de transferencia de recibos 0.7 fija y se verifica el estado de autorización, visita, reloj y porcentaje en varios eventos.

<a id="2026-11-28--固定07の状態イベント内容検査"></a>
## 2026-11-28 — Revisión del contenido de los acontecimientos en el estado fijo 0.7

Física 5.4.0 `ostf-distributed-session-0.7.schema.json` y `sessionStateChangedPayload` y `position`Se trata de un evento y una autoridad. En el examen de recepción de ambos SDK, los participantes de la subida y Track, ubicación limitada en Visit, incertidumbre del reloj y ritmo efectivo se han identificado para que los tipos de inicio, cambio de Visit, subida y parada sean devueltos. También se ha corregido el error en la configuración condicional de Python que se introdujo en el proyecto anterior.

En el nodo 24.19.0, 41 pruebas de fuente fueron exitosas. Desconocido Track, la fuente de Visit Tick no está integrada, los resultados y los ritmos diferentes, los días de calendario no existen rechazado. Python y la edificación oficial de TypeScript no se implementan. A continuación, implementar el historial que coincide con el ID de evento aceptado y los valores JSON completos después de la autenticación y la verificación del pin de puntuación.

<a id="2026-11-28--固定07の状態イベント受信照合"></a>
## 2026-11-28 — Concepción de eventos de 0.7 estado fijo

Física 5.4.0 `ostf-distributed-session-0.7.schema.json` En base a la herencia "Event and authority", se añadió un API que combina el marco externo de los eventos de estado de 0.7 en ambos SDKs. Las autorizaciones creadas de snapshots, editores certificados, registros de participantes, puntuación completa de puntuación, plan limitado, el anfitrión actual de la modificación y mantener las 3 entradas originales. Se añade un ejemplo de sucesos que se reincorporan en la parte receptora.

El Node 24.19.0 ha realizado 41 pruebas de fuente. En caso de inconsistencia de autorización, la modificación antigua, solo el final de puntuación cambió, el falso editor se negó. Python y la edificación oficial de TypeScript no se implementan. A continuación, se realizará un contrato de verificación de los pagos del evento de estado y la historia del reciente para tratar el reenvio de los ID recibidos.

<a id="2026-11-28--distributed-07再発行のスキーマ検査経路"></a>
## 2026-11-28 — Distributed 0.7 Recuperación de esquemas de ruta de prueba

`tools/check_native_draft_schemas.mjs` A continuación, se añadió un SHA-256 de esquema 0.7 fijo y se descargaron con la tabla, y se añadió un caso para examinar los snapshots de preparación que salieron de SDK y el inicio, cambio de visado, cambio de cuota y parada. El esquema sólo utiliza la versión fija en otra instancia AJV. Los test de ambos SDK añadieron evidencia de repetición y no uso, incertidumbre del reloj no limitado y rechazo de Tick innecesario para los eventos ubicados.

El Node 24.19.0 fue un éxito de prueba de fuente y confirmó la estructura del guión de prueba de esquema. Los módulos de AJV 2020, Python y TypeScript compiladores no están disponibles en este entorno, y la verificación de salida 0.7 de AJV estándar, Python es ejecutado y la construcción oficial no se realiza. A continuación, los permisos necesarios para la recepción y reexamen de eventos fiables 0.7 que se extienden, el pin de puntuación y las reglas de los eventos repetidos.

<a id="2026-11-28--distributed-sessionライフサイクルの07再発行"></a>
## 2026-11-28 — Distributed Session 0.7 ciclo de vida de la redistribución

Física 5.4.0 `ostf-distributed-session-0.7.schema.json` y `event`、`position`、`sessionStateChangedPayload` A la vez, ambos SDK han añadido un API que extiende el ciclo de vida de prueba como una nueva sesión 0.7. Compatible con los editores certificados, los registros, el historial de pruebas y el puntuación de proyección 5.4. Los cambios de inicio y visado requieren un reloj inseguro de la parte del usuario, y para la asignación y suspensión se requiere un Tick de actuación de la parte del usuario. El stopTick se extiende como un contexto de observación y la reenviada se acumula en un evento aceptado. Devolver los resultados de la entrada y el resultado de la reedición.

41 pruebas de fuente en Node 24.19.0 fueron exitosas y los testes de objetos, que añadieron una acción especial para la interrupción, también fueron exitosos. Se confirmó la conversión de UTC, la desacreditación y el cambio de Visit, la suspensión y el rechazo por falta de evidencia. Python se ejecuta, la prueba de salida 0.7 estándar por AJV, la construcción oficial de TypeScript no se ejecuta. A continuación, verifique los snapshots re-publicados y todos los tipos de eventos con un esquema 0.7 fijo.

<a id="2026-11-28--再生中の割当解除とイベントスキーマ"></a>
## 2026-11-28 — Descargar y desactivar los eventos.

Física 5.4.0 `ostf-distributed-session-0.7.schema.json` y `sessionStateChangedPayload` Se trata de cuatro tipos de pruebas. `native-session-event.draft-1.schema.json` Además, se añadió a los objetos de la producción de esquemas y pruebas estructurales. En ambos testes de SDK, después de la disolución de los dividendos durante la reproducción y la reinserción del mismo bits, Visit creó un historial de transición hacia adelante.

En el nodo 24.19.0, la prueba de fuente del objeto fue exitosa. El reenvio no consumió la modificación y confirmó que se mantuvieron los ancares del reloj antes de la entrega. La herramienta de generación ha emitido 18 esquemas y se ha convertido en referencia. El test de estructura en AJV, Python ejecutado y la construcción oficial de TypeScript no se ejecutó. A continuación, comparar las reglas de aceptación de eventos de 0.7 fija y el método de combinación de los eventos de prueba y definir la gama de registros que pueden ser explicitamente convertidos.

<a id="2026-11-28--distributed-sessionのtrack割当変更"></a>
## 2026-11-28 — Cambios en la Sesión Distribuida

Física 5.4.0 `ostf-distributed-session-0.7.schema.json` y `sessionStateChangedPayload` Con base en "Event and Authority" heredado, se añadió un registro de participantes a los esquemas de SDK y snapshots experimentales. El autorizado ha emitido. `assignmentChanged` Substituir la lista de seguimiento de los participantes en el registro fijo durante la preparación o reproducción. Mantener el Visit y el reloj y rechazar la operación de reemplazar el registro inicial con una proyección de 5.4 de los snapshots preparados.

41 pruebas de fuente en Node 24.19.0 fueron exitosas y los testes de objetos que confirmaron la coherencia de los registros en el momento de la proyección fueron exitosos. La actualización de la distribución en el estado de preparación, los participantes desconocidos, el rastreamiento, la distribución de la ubicación y el rechazo de la desacuerda de los emisores se confirmaron. Python y la edificación oficial de TypeScript no se implementan. A continuación, la disolución de las participaciones en la reproducción y la modificación de los eventos posteriores se incorporarán en un ciclo de vida de prueba continuado.

<a id="2026-11-28--distributed-sessionの前方visit切替"></a>
## 2026-11-28 — Vistas de la sesión distribuida.

Física 5.4.0 `ostf-distributed-session-0.7.schema.json` y `sessionStateChangedPayload` Y heredó. `COMPLETE_MANUAL.md` En base a "Event and authority", ambos SDK se han extendido la transición de pruebas limitada al vizito vecino a cualquier vizito delante. Se ajusta la orden del plan limitado establecido y el ancar de inicio de la llegada. Reverse, cambiar a la misma Visita, rechazar los objetos no declarados. Actualizó la descripción de SDK y draft.

En el test de objeto de Node 24.19.0, la fuente confirmó el desplazamiento de la visita 1 → 3 que vuelve a la fuente, la actualización de la visita acumulada y la modificación, la retrocesión y la negativa de la visita no declarada. Python y la construcción oficial de TypeScript no se ejecutan. La siguiente versión está estable. `assignmentChanged` En el caso de los participantes de la prueba, examinar las diferencias entre los registros de los participantes y especificar los contratos de autoridad y reparto.

<a id="2026-11-28--distributed-sessionのイベント再送"></a>
## 2026-11-28 — Reproducción de la sesión distribuida.

Física 5.4.0 `SPECIFICATION.md` 2o y 10o,`schema/ostf-distributed-session-0.7.schema.json`、`COMPLETE_MANUAL.md` Se trata de un “evento y autoridad”. En el ciclo de vida de prueba de ambos SDK, se modificó para tratar como aceptado incluso después de la interrupción de la entrega completa de bajas de los eventos recibidos. El reenvio no actualiza la versión de estado o el evento inmediatamente anterior y si los bajos son diferentes con el mismo ID. `SDK.IDEMPOTENCY_CONFLICT`Si se utiliza el nuevo ID en el estado antiguo `SDK.STALE_ARTIFACT` devolverlo . La cantidad y el tamaño de los recibos se aplican también a la entrega.

En el nodo 24.19.0 se realizó un test de un objeto. Reinserción antes de la interrupción, la orden y los bajos del evento anterior, el mismo ID que solo cambió el vacío, confirmó un nuevo evento antiguo. Python y la edificación oficial de TypeScript no se implementan. A continuación, se combina la migración de visitas vecina de la prueba y el esquí frontal de la versión fija.

<a id="2026-11-27--special-tracksの移行事前診断"></a>
## 2026-11-27 — Prediagnóstico de la transición de Special Tracks

Física 5.4.0 `COMPLETE_MANUAL.md`El análisis basado en los apartados 2 a 5 de Special Tracks Profile 1.0.0 se conectó con la previsión de transición de ambos SDK. El único core devuelve un diagnóstico especial, la OSTFP. `plan-migration` y `migrate-draft` Identificador de entrada, pasaporte de puntuación,`/specialTracks`Los diagnósticos incluidos en el JSON. Mantener el ZIP de entrada y no crear ZIP de salida si no se puede mover.

En el nodo 24.19.0, 41 pruebas de fuente fueron exitosas y se confirmó el código final del CLI 1, la diagnóstica, la retención de las entradas y la ausencia de la salida. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, verifique los límites de la transferencia y el ciclo de vida de prueba de la Sesión Distribuida 0.7 con la luz de las reglas y las normas fixas.

<a id="2026-11-27--special-tracksの試作移行と54逆投影"></a>
## 2026-11-27 — Traslado de prueba de Special Tracks y proyección inversa 5.4

Se aplicó a las transacciones de prueba Core y OSTFP únicas de ambos SDK y la proyección inversa, los Tracks Especiales de referencia y el control de conflicto de ID. Física 5.4.0 `COMPLETE_MANUAL.md`Los apartados 2 a 5 de "Special Tracks Profile 1.0.0" se basan en las condiciones de mantenimiento de los trayectos de transición de prueba. En el caso de TypeScript, se ha comprobado que el 5.4→Test→5.4Score coincide con un bit completo y que el OSTFP original del historial también será restaurado con un bit completo. El conflicto con el ID de otro título fue rechazado por los dos en el momento de la transición y en el momento de la proyección inversa.

Se han realizado 41 pruebas de fuente en Node 24.19.0. Los test de equivalencia de Python se describen y no se ejecuta la construcción oficial de TypeScript. A continuación, en la previsión de Converter se muestra esta razón de rechazo, para que el usuario pueda identificar el punto de solución antes de entrar en vigor.

<a id="2026-11-27--任意core機能のid宣言と局所id"></a>
## 2026-11-27 — Declaración de identidad de la función arbitraria Core y ID local

Establecimiento `schema/ostf-5.4.0.schema.json` y `COMPLETE_MANUAL.md` En el caso de los capítulos 11, 73 y 78 de la Coré heredada, se añadió la Biblioteca de Frases, la Presentación, las opciones de clips, el proceso de generación y la escala de la canción a la prueba de enfrentamiento especial de las dos pistas SDK. Los mensajes de contacto incluyen el JSON Pointer en la sección de declaración. Las notas, los ID de documento opacos y los ID de referencia en el Phrase Template no se tratan como conflictos.

En el nodo 24.19.0 se realizó un test de un objeto. Confirmó el consentimiento del mismo nombre de Template, Role Definition, Candidate, Local Notes, Document ID y Referencias. Python y la edificación oficial de TypeScript no se implementan. A continuación, examinar si se pueden mantener las tracciones y voces especiales en la ruta de 5.4→6.0 prueba→5.4 y verificar las referencias de Core que se ha leído de nuevo.

<a id="2026-11-27--段階別validatorのspecial-tracks検査"></a>
## 2026-11-27 — Evaluación de los pasos de Validator.

Tanto los SDK están en fase de OSTFP Validator y CLI de un solo core. `special-tracks` Se añadió. En el grupo Take se verifica y, al pasar, se dirige a Interchange. Establecimiento `schema/ostf-5.4.0.schema.json` Descargar la declaración y agregar los temas de la canción, créditos, cambios de armonía, curvas de voz, phoneme, registros de historia, etc. a los objetos de conflicto de identidad. La versión fija. `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” Sección 2 y heredado por Core “11. Global Core ID Uniqueness.

En los testes de objetos de TypeScript, se confirmó el paso normal de la OSTFP y la diagnóstico gradual por conflicto con el título de la canción y la retención completa de los bajos de ZIP de entrada. Python y la edificación oficial de TypeScript no se implementan. A continuación, se establecen las reglas para distinguir las declaraciones en la Biblioteca de Frase, Presentación y Clip Choices, entre el ID local y las referencias.

<a id="2026-11-27--special-tracksの所有関係とostfp往復"></a>
## 2026-11-27 — La propiedad de Special Tracks y los viajes de OSTFP

Física 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” Secciones 2, 4 y heredado por Core “11. En base a Global Core ID Uniqueness, el procesamiento de referencia de Voice, Alignment y VocalPerformance se comparte con el test Core existente en ambos SDKs. El ID de Special Tracks se alinea con las declaraciones core como Notes, Clips, Directions, Voice y Visit. Los identificadores o objetos de referencia en los extensiones o en otros perfiles no se añaden a este objeto de referencia.

En Node 24.19.0, 41 pruebas de fuente fueron exitosas y los testes de objetos después de la adición de los casos de viaje de OSTFP fueron exitosos. Confianza con Note ID, notas de VocalPerformance desconocidas, OSTFP confirmó el bit completo de los resultados después del viaje. Python y la edificación oficial de TypeScript no se implementan. Luego se conecta a Validator de paso y desciende la declaración de ID de Core desde el esquema fijo para complementar la declaración no correspondiente.

<a id="2026-11-27--special-tracks参照検査"></a>
## 2026-11-27 — Especial Tracks Exámenes de referencia

Desde el registro de 19 familias, se inició el experimento especial Tracks, que no había sido registrado. Física 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” de los apartados 3 a 5 y `schema/ostf-special-tracks-1.0.schema.json` Basado en ambos SDK, se añadió un API para examinar los documentos lyrics y el filtro vocal, la declaración vocal y las referencias a vocal de Chorus. Mantener el original core.

En el nodo 24.19.0 se realizó un test de un objeto. La referencia anterior confirmó que el rechazo de la voz que pertenece a los diferentes documentos de lyrics, no puede ser un miembro de la declaración de lyrics. Python y la construcción oficial no se han realizado. A continuación, examinar el conflicto de identidad y la propiedad de VocalPerformance con todo el Core y seguir adelante para confirmar el viaje del paquete.

<a id="2026-11-27--生成候補の採用前依存検査"></a>
## 2026-11-27 — Examen de dependencia antes de la contratación del candidato.

Aseguró que las API de empleo, tanto los candidatos de generación ordinarios como los candidatos de reemplazo Render, llegaron a una verificación de resultados común antes de la conservación. A los candidatos que quedan cualquier activo externo, se le otorga el identificador Contexto correcto. `SDK.UNRESOLVED_RESOURCE` Volvió y añadió a la prueba de ambos SDK que la versión del punto de verificación SQLite, el bit completo del proyecto y la receta de empleo eran los mismos. La base de la especificación es fija 5.4.0 `COMPLETE_MANUAL.md`"3.2 History-free context snapshot" y las condiciones de dependencia de la transferencia de prueba.

En el nodo 24.19.0 se realizó un test de un objeto. Python y la construcción oficial de TypeScript no se ejecutan. A continuación, revisaremos la verificación, los documentos y las implementaciones que no están suficientes para la preparación pública sobre la herencia de los estándares y la respuesta de prueba de 19 familias.

<a id="2026-11-27--試作context証拠と生成利用時の依存検査"></a>
## 2026-11-27 — Test de evidencia de contexto y dependencia en el uso de la producción.

Física 5.4.0 `COMPLETE_MANUAL.md`Se cotejó «3.2 History-free context snapshot» con el borrador de migración 6.0. Ambos SDK conservan la identidad byte por byte de la evidencia de Context del prototipo. Al usarlo como base de una solicitud o como resultado, rechazan recursos externos, declaraciones sin vincular, usos de recursos sin resolver y documentos obligatorios opacos. En el ZIP derivado con un recurso externo opcional se verificó la evidencia. Al crear la solicitud o el resultado se obtuvo `SDK.UNRESOLVED_RESOURCE` Se añadió la prueba a ambos idiomas.

Se han realizado 40 pruebas de fuente en Node 24.19.0. Después de la revisión del caso, se realizó un ensayo de éxito. Python y la edificación oficial de TypeScript no se implementan. A continuación, se confirmará el alcance en que se aplicará el examen de dependencia en la entrada de contratación del candidato de prueba y se reflejará en el registro de conformidad para el candidato.

<a id="2026-11-27--generation-exchangeと試作移行の閉包確認"></a>
## 2026-11-27 — Generation Exchange y la transferencia de pruebas.

De los ejemplos fiables 10 y 11, se crearon ejemplos de derivados que añadieron una declaración de factores no vinculados que no se utilizan en el gráfico a la DSP de los adhesivos en ambos idiomas. Los niños, los padres y los submit recuestionaron la longitud de los diagramas y añadieron pruebas para asegurarse de que todas las referencias de gráficos existentes se pueden resolver. Física 5.4.0 `COMPLETE_MANUAL.md`Un análisis común basado en "3.2 History-free context snapshot" que permite la creación de un contenido de submit en Tipescript y un contenido de prueba 6.0. `SDK.UNRESOLVED_RESOURCE` Lo devuelve.

Se han realizado 40 pruebas de fuente en Node 24.19.0. Después de la transferencia, un test fue exitoso. Python y la edificación oficial de TypeScript no se implementan. A continuación, la extensión que se demuestra por la evidencia de contexto externo de la prueba 6.0 que se crea directamente coincide con las condiciones que se aplican a los snapshots 5.4 cerrados del transitorio.

<a id="2026-11-27--組み込み生成スナップショットの閉包"></a>
## 2026-11-27 — Envasado para producir snapshots.

Se crearon ejemplos derivados que añadieron una descripción de activos externos a la insertadora de 10 casos fiables Manifest en ambos idiomas. Actualizando la longitud de hash ZIP de Manifest y Generation externo y manteniendo el activo musical tradicional, el Validator de etapa de Tipescritus `SDK.UNRESOLVED_RESOURCE` Devuelvo la entrada y aseguré que quedara. Física 5.4.0 `COMPLETE_MANUAL.md`De acuerdo con la "3.2 History-free context snapshot", las rutas de lectura compartidas por Generation Exchange y Validator de ambos SDK requieren un vínculo interno para los activos declarados sin referencia.

En Node 24.19.0 se han realizado 39 pruebas de fuente. Python y la edificación oficial de TypeScript no se implementan. A continuación, se verifica directamente la rechazo de la ruta de intercambio en el caso de derivados que tienen un activo declarado sin referencia y se confirma la respuesta con el examen de cierre de la transición de prueba 6.0.

<a id="2026-11-27--生成コンテキスト照合と親の任意外部素材"></a>
## 2026-11-27 — Producción de un activo de contextos y de los padres.

La etiqueta de activos externos de Manifest 1.4 no contiene información sobre los documentos de propiedad. En ambos casos, el SDK no se ha resuelto. `onMissing: "warn"` Se ha dejado en los resultados de la prueba y se ha modificado para verificar los activos necesarios desde el vínculo interno de los propietarios de música. El rechazo de los snapshots con activos externos se mantiene. La base está estable. `schema/ostf-package-manifest-1.4.schema.json` y `#/$defs/externalAsset`、`GENERATION_INTEGRATION.md` El quinto y `COMPLETE_MANUAL.md` 3.2 Historia-free context snapshot.

Se confirmó en TipoScript el rechazo de la fusión en caso de que los padres añadieran cualquier descriptor externo en el caso de Figura 10 y excepto el vínculo interno del factor DSP. En Node 24.19.0 se han realizado 39 pruebas de fuente. El test de Python está descrito y no se ejecuta la construcción oficial de TypeScript. A continuación, el caso derivado que pone la descrición externa en el lado de la snapshot, examinando de vuelta los requisitos de la dependencia cerrada.

<a id="2026-11-27--生成コンテキストのdsp素材差分"></a>
## 2026-11-27 — Diferencia de activos DSP en el contexto de producción

Desde el ejemplo de fija 5.4.0 10, un factor FIR de los padres cambió y se agregó a los dos testes de SDK, los ejemplos derivados que actualizaron conjuntamente los recursos DSP, los activos de Manifest y SHA-256 de los documentos DSP. Los resultados son Score, Production, Expression y Snapshots. Los padres y los snapshots tienen el mismo ID de la fuente en diferentes ramas de bajas, así como la validación de las fases. `SDK.STALE_ARTIFACT` Lo devuelve. La base es `docs/GENERATION_INTEGRATION.md` El capítulo 5.

En Node 24.19.0 se han realizado 39 pruebas de fuente de TypeScript. Python y la edificación oficial de TypeScript no se implementan. A continuación, se comparan las reglas de excepción de la historia de la misma sección si los activos no resolvidos pertenecen únicamente a la historia de los padres y los casos de dependencia musical de acuerdo con el esquema de Manifest fijo.

<a id="2026-11-27--固定版ostfpの生成コンテキスト照合"></a>
## 2026-11-27 — Contexto de la versión fija de OSTFP

Física 5.4.0 `docs/GENERATION_INTEGRATION.md` El quinto y `schema/ostf-generative-music-1.1.schema.json` Basado en ambos SDK, se añadió la generación-context a Validator de paso. Compartir API dedicado existente con procesamiento de conexión y utilizar el mismo proyecto familiar después de la estructura y las pruebas de referencia. En caso de fracaso, devolver el paso de documento, JSON Pointer, código de diagnóstico SDK y mantener el bit completo de ZIP de entrada. No hay cambios en los requisitos de la norma heredada.

En el Node 24.19.0, la CLI fuente pasó sin diagnóstico el caso fijo 03.04.05.09/10/12. Los 10 y 12 llegaron a la generación-context. Se añadió a los test de ambos idiomas un ejemplo de origen que cambió sólo la expresión de los padres desde el ejemplo fijo 10. Se han realizado 39 pruebas de fuente de TypeScript y se han producido ejemplos `SDK.STALE_ARTIFACT` Asegúrese de mantener el ingreso. También se ha registrado el registro de 19 familias. La implementación de Python y la construcción oficial de TypeScript no se han realizado. A continuación, se utilizará el caso de derivados que solo hayan cambiado los activos dependientes de DSP para comprobar si cada enlace está en vigor.

<a id="2026-11-27--試作履歴スナップショットの復元"></a>
## 2026-11-27 — Recuperación de la historia de pruebas de snapshots

Seleccionó el OSTFP de prueba con ID de historial en ambos SDK y agregó API que reembolsaba los límites de ZIP individuales y los identificadores para devolver el bit completo original. El re-snapshot del convertidor escribe los resultados en el procedimiento de salida exclusivo existente. Es una operación que especifica el historial de la versión de prueba, y los transitores de la versión fija son tratados con restore-source.

Después de la introducción offline del paquete npm utilizando el transpilo experimental de Node 24.19.0, se confirmó la recuperación de historias, ID no existente, rechazo de salida existente y rastreamiento de historias de Render rotas. Python y la construcción oficial no se han verificado. A continuación, se preparan para el lanzamiento de las familias de los estándares y se enfrentan a la falta de conformidad de alta prioridad.

<a id="2026-11-27--render来歴の段階追跡cli"></a>
## 2026-11-27 — Render Tracking Fase de la historia CLI

A los convertidores de ambos SDK se añadió el trace-render DRAFT.ostfp RENDER_ID [--max-hops N]. En los análisis de historias existentes, se evalúa la edición y la transición de los puntuaciones y se limita el número de parágrafos de ZIP de historias, el archivo acumulado y el extendido acumulado. Se llega a la versión fija, no está conectado con el historial, se divide en el estado de la conexión hasta el medio del camino y se devuelve la fase y el diagnóstico de la conexión con JSON.

Se han realizado 38 pruebas de fuente de TypeScript. En el caso fijo 05 se confirmó la historia de tres fases, el resultado en el camino por un punto superior, no conectado, rechazo del argumento negativo, mantenimiento de los bajos de entrada. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, verifique la recuperación completa de los pasillos instalados y el historial de prueba.

<a id="2026-11-27--不正render来歴の配布cli検証"></a>
## 2026-11-27 — Revisión de datos de Render Fake Distribution CLI

De los ejemplos de reemplazo de prueba existentes, el digesto de Production está en vigor pero Render no existe, y se ha añadido a la verificación de los CLI instalados. Si el CLI de ambos SDK no puede comenzar la conexión con la versión de paquete, por ejemplo, los invalidos y los SDK devuelven el diagnóstico en JSON. En este caso, el pasaporte y el punter serán null.

Introducido en local el paquete npm con la transferencia experimental de Node 24.19.0, sin ID de historias falsificadas, registro de transición, diferencia de versión del paquete y mantenimiento de entrada. Python y los edificios oficiales de TypeScript no están verificados. A continuación, añade un CLI de lectura de la historia de Render con varios historias.

<a id="2026-11-27--移行済みrenderのcli照合"></a>
## 2026-11-27 — El CLI de Render trasladado.

Se añadió la verify-render-migrations DRAFT.ostfp a los convertidores de ambos SDK. El registro de Render derivado de la transición se combina con el Validator existente y devolve el ID original, el ZIP histórico y el identificador de la salida almacenada de Render verificable y la diagnóstica en JSON. Si no hay registros identificables, el absent se devolverá. No se producen archivos de salida ni re-rendering.

Se han realizado 38 pruebas de fuente de TypeScript. Render de reedición de casos derivados de caso fijo 05 se conformó con los resultados de SDK y los resultados de CLI, la entrada ZIP de mantenimiento de bit completo, sin registro de transición se confirmó absent. No hay tiempo de Python. Los exámenes de Python, la construcción formal y la historia anormal del CLI no se han verificado. A continuación, se ampliará el diagnóstico de historias ilegales y la verificación de los distribuidores.

<a id="2026-11-27--converterのaudio-render再発行オプション"></a>
## 2026-11-27 — Opción de reedición de Audio Render de Converter

A los plan-migration y migrate-draft de ambos SDK se añadió --reissue-audio-renders. Incluye valores de selección en JSON de plan y salida. Se admite por escrito la combinación con archive-reproducibility y se niega a la repetición de la misma opción. Utilizando la valoración negativa de las transferencias de prueba existentes, al tiempo de la reedición se mantiene el bito de la salida almacenada y el ZIP original.

Se han realizado 38 pruebas de fuente en TypeScript. En el caso de audio modelo derivado, creado en base al caso fijo 05, se confirmó la rechazo estándar, la redistribución explícita, la coherencia total de la salida de SDK y CLI, y la rechazo de la repetición. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, añade un recorrido para leer y verificar la historia del Render trasladado en CLI.

<a id="2026-11-27--converter-cliでの計画確認と試作移行"></a>
## 2026-11-27 — Converter CLI confirma el plan y la transición de prueba

En ambos SDKs, se añadió el plan-migration y el migra-draft a los convertidores. JSON incluye el identificador de la fuente de transición, la versión objeto, la posibilidad de transición y el diagnóstico. Si se necesita la redistribución de las pruebas en la ruta estándar, no se puede extraer y sólo los documentos de Reproducibilidad explicados pueden ser registros en --archive-reproducibility. En el momento de la creación, se utilizan los procesamientos exclusivos existentes.

Se ha realizado el rechazo estándar del caso fijo 09, la planificación y la transición con una historial explícita, y la restauración completa de los bajos del ZIP anterior en el CLI de Node. Después de la introducción offline del paquete npm con transpilar experimental, se confirmó la transición, el rechazo y la recuperación. Los edificios oficiales de TypeScript y Python no se han verificado. A continuación, verás el CLI y los ejemplos fiables que pueden revelar la redistribución de Audio Render.

<a id="2026-11-27--converter-cliでの移行元復元"></a>
## 2026-11-27 — Recuperación de conversiones en Converter CLI

En ambos SDKs se añadió el restore-source DRAFT.ostfp OUTPUT a ostf-convert. Aplicar un límite de ZIP estándar independiente a la historia y extraer el ZIP original probado. Utilice el mismo procesamiento de salida exclusivo con el convertidor existente para incluir el ID de historia y el identificador de ZIP original en los informes de éxito.

Introducir en línea el paquete npm local con la transferencia experimental de Node 24.19.0 y comprobar el Validator instalado, la extracción original, la recuperación de bites completos del ZIP de la transmisión, y la rechazo de la salida existente. La confirmación oficial de los edificios de TypeScript, Python Runtime y Wheel no se ha realizado. A continuación, se añade la ruta CLI para crear un ZIP de prueba de la confirmación del plan de transición.

<a id="2026-11-27--共有素材の保持と移行元zipの復元"></a>
## 2026-11-27 — Conservación de activos compartidos y recuperación del ZIP de la transición

Ambos SDK identificaron 1.4.0 OSTFP originales de la migración.sourceHistoryId de la OSTFP de prueba y añadieron una API que devuelve los bajos completos sobre un otro ZIP superior y un subconjunto de identificación. En el caso fijo 09 se confirmó que los recursos de Reproducibility y Score se vincularon a un mismo activo, y que sólo los activos de Score pueden ser resueltos en la colección actual después de la historialización. Los activos dedicados permanecen en el ZIP.

Se han realizado 38 pruebas de fuente de TypeScript. Se ha confirmado la coherencia de los bajos de recuperación de los casos fiables y derivados y el límite superior del ZIP interno. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, conectar el conversor CLI y la recuperación ZIP original para la verificación de los distribuidores.

<a id="2026-11-27--reproducibility履歴と新規対象の分離"></a>
## 2026-11-27 — Reproducibilidad y la separación de nuevos objetos.

De acuerdo con las reglas de REPRODUCIBILITY.md de 5.4.0 y el historial de prueba, se añadió una opción de transición para mantener el documento de Reproducibility especificado en ambos SDK al ZIP anterior. Elimina los activos vinculados que no se comparten con los documentos antiguos, la vinculación y otros documentos de la colección actual de la versión de prueba. Las pruebas externas de los nuevos objetos tienen un nuevo ID y un desconocido, sin reescritar las observaciones antiguas. El rechazo previo de transición continúa.

Se han realizado 38 pruebas de fuente de TypeScript. En el caso fijo 09 se confirmó la evidencia de nuevas pruebas, los identificadores de los documentos antiguos, el bit completo del ZIP antiguo y la historialización de los activos dedicados. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, verifica el mantenimiento de los activos compartidos y establece una ruta para retirar claramente el ZIP original.

<a id="2026-11-27--expression履歴不一致と後続候補の検証"></a>
## 2026-11-27 — Expresiones de historias incompatibles y verificación de los candidatos posteriores

Se añadieron 12 pruebas derivadas de ambos casos fijos de SDK. Los informes de expresión en el ZIP de historias se faltan o cambian, y aunque los Manifest y los dijetos de historias se integran, el candidato se niega a retirar el informe actual. Los candidatos que han mantenido claramente el historial de los ejemplos fiables han creado el siguiente candidato de cambio de nota de los resultados adoptados y han confirmado que el trabajo completo del ZIP de la historia original coincide.

Se han realizado 38 pruebas de fuente de TypeScript. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, el ejemplo fijo 09 se prepara para la historia de observación de Reproducibility y la redistribución de un nuevo identificador de objetos.

<a id="2026-11-27--履歴保持を伴うexpression報告の整理と候補採用"></a>
## 2026-11-27 — Elaboración y contratación de los informes de expresión con el mantenimiento del historial.

A la creación de candidatos de prueba de ambos SDK se añadió la opción de eliminar el informe autorizado-fixture del antiguo Score de la colección actual de los candidatos, a menos que el llamador haya explicado el paso del documento. Requiere la coherencia de ZIP de la historia fijo 1.4.0 del transitor, el paso de su documento de expresión y el informe en su conjunto. La verificación del candidato reafirma las mismas condiciones y no permite cambios en ZIP de historial ni otros empleos reales. No hay resultados de evaluación nuevos.

Se han realizado 38 pruebas de fuente de TypeScript. En el caso fijo 12, se confirmó el rechazo predeterminado, la conservación de un historial explícito, 1 cambio de nota y la contratación de candidatos. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, se añaden los casos de falta de informes anteriores y de cambios en el contenido.

<a id="2026-11-27--移行済み要求の候補とexpression報告の再発行"></a>
## 2026-11-27 — Reeditar los candidatos de solicitud transferida y el informe de la expresión

Para el caso fijo 12, se creó un nuevo requisito que se refiere a la nota inicial en todo el estándar de la salida transitoria Contexto, y sólo se cambió el piezo manualmente. Se confirmó que la creación de candidaturas se rechazó debido a la necesidad de redistribuir los informes de expression.json. A ambos errores SDK se añadió el pasaporte de documento y los campos correspondientes, manteniendo el código de diagnóstico SDK tradicional. Cuando no se creó la candidatura, se comprobó que el ZIP y el historial de recepción de la tienda de contratación no cambiaron.

Se han realizado 38 pruebas de fuente en TypeScript. No hay tiempo de Python. En el caso de los casos fijos, la capacidad de salida y la contratación de los candidatos no se ha logrado debido a que no se ha implementado la reedición del informe Expresion. A continuación, diseñar una redistribución y historialización explícita que combine la claridad del informe y el mantenimiento de las pruebas originales y conectarla con la creación de candidatos.

<a id="2026-11-27--移行済みcontextを基準とする新規要求"></a>
## 2026-11-27 — Requisitos nuevos que se basan en el contexto

A ambos SDK se añadió un API para crear nuevas solicitudes, combinando el contexto de prueba y la historia del candidato original. El rastro, el rango de clic y las instrucciones se introducen claramente desde la fuente de llamada y se niegan a reutilizar el ID de solicitud anterior. Prueba ZIP y Contexto externo en el mismo bit de obtención, y devolve los requisitos y la historia de la obtención separadamente.

Se han realizado 38 pruebas de fuente de TypeScript. Revertió las solicitudes de prueba creadas en el caso fijo 12, y confirmó el rechazo de las nuevas instrucciones, los identificadores de contexto externo y el ID de solicitud de historia. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, se crean los candidatos y resultados de la síntesis de este requisito a los estándares y se verifica el alcance de la redacción y los límites de la contratación.

<a id="2026-11-27--新規contextとgeneration候補の来歴照合"></a>
## 2026-11-27 — El nuevo Contexto y la nueva generación.

A ambos SDK se añadió un API que especificaba claramente el nuevo Contexto y los candidatos anteriores. Para el Contexto de los candidatos seleccionados se devuelve el identificador del proyecto antiguo y el documento de la generación, solicitud y candidato, el identificador del Contexto, el nuevo Contexto y el identificador del ZIP de prueba. Verificar la coherencia de ZIP de la historia, ejecutar de nuevo la transición de prueba desde el anterior snapshot para conectar el identificador de salida. No se realizan copias o solicitudes de solicitud.

Se han realizado 38 pruebas de fuente de TypeScript. El ejemplo 12 confirmó la concordancia de las fuentes con el Contexto y la negativa en caso de que el mismo documento nuevo cumpliera con el Contexto estándar. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, veremos los caminos que se utilizan como el criterio de las exigencias de prueba para crear claramente un nuevo contexto.

<a id="2026-11-27--移行スナップショットからの新規context作成"></a>
## 2026-11-27 — Crear un nuevo Contexto desde Snapshots de transición

En ambos SDKs, se especificó un contexto histórico de 5.4.0 fijo y se añadió una ruta para crear un nuevo contexto externo de generación para trasladar los snapshots anteriores en el proceso de transición de prueba existente. Solicita un nuevo ID y mantenga el ZIP de la anterior snapshot en su historia. Las solicitudes y los candidatos del proyecto anterior se tratan como historias y no se copian en el nuevo Contexto.

Se han realizado 38 pruebas de fuente de TypeScript. El contexto nuevo creado de la salida de 12 casos fiables Contexto se unió con la evidencia existente Validator, confirmando el bit completo de ZIP histórico y la negativa a reutilizar el ID. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, se relacionará con las operaciones de reedición que explican el contexto nuevo y los identificadores de solicitudes anteriores y candidatos.

<a id="2026-11-27--過去のgeneration要求候補とcontextの対応"></a>
## 2026-11-27 — Requisitos de las generaciones anteriores, candidatos y respostas a los contextos.

Figura 5.4.0 GENERATION_INTEGRATION.md y ostf-generative-music-1.1.schema.json se unen a la solicitud y el candidato, y añadió el registro de referencia de los candidatos y demandas para la preparación para la reedición de ambos SDK. Contexto de los criterios de la solicitud, los requisitos originales del candidato y los estándares y los resultados de la solicitud. Se diferencia y devuelve los diagnósticos derivados de la falta de referencia, la inconsistencia con los estándares y el examen de snapshots.

Se han realizado 38 pruebas de fuente de TypeScript. En los casos fiables 10 y 12 se confirmó la transmisión de diagnóstico de la ex límite de snapshots. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, implementar los pasos para crear un nuevo Contexto de la generación desde un snapshot musical trasladado.

<a id="2026-11-27--generation文脈の再発行準備"></a>
## 2026-11-27 — Preparados para la reinserción de la generación.

Basado en la generación_INTEGRATION.md fija 5.4.0, se añadió un API de planificación que coincide con los últimos contextos y snapshots en ambos SDKs. El resultado de la obtención de pruebas responde a los recursos del proyecto original, el identificador de trabajo completo, el pasado activeContextId, los hashes y las diagnósticas individuales de Score/Production. Aplicar un límite de ZIP independiente a los snapshots. Las designaciones activas pasadas no se aceptan como las reivindicaciones actuales, y la posibilidad de transición se ajusta al plan original.

Se han realizado 38 pruebas de fuente de TypeScript. Se han encontrado 10 y 12 puntos de punta y el límite superior. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, se verifica la respuesta de las solicitudes originales, los registros de candidatos y el Contexto y se conecta a la creación de un nuevo Contexto.

<a id="2026-11-27--移行前の証拠素材の台帳"></a>
## 2026-11-27 — La evidencia de los activos antes de la transferencia

De acuerdo con la Sección 3 de PACKAGE_AND_MIGRATION.md de 5.4.0 fijo, ambos SDK de la extración de pruebas coinciden con el pasaporte de documentos y el tipo de recursos y el ID de la vinculación de Manifest. Declaración de los recursos, Reproducibility dependencia ID, los pases de activos de los recursos vinculados y la devolución de los ingresos completos. Los recursos no vinculados también mantienen la declaración y no se obtiene la URI.

Se han realizado 38 pruebas de fuente de TypeScript. En el caso fijo 09/10/12, la identidad de los recursos, el hash del activo y la longitud y el bit completo. No hay tiempo de Python. Python, la construcción oficial y la reedición de pruebas no se han verificado o implementado. A continuación, incorporar el contexto de la generación en el punto de partida, los identificadores extraídos en un plan de reedición explícito.

<a id="2026-11-27--固定例の移行判定と証拠抽出"></a>
## 2026-11-27 — El proceso de transferencia y la obtención de pruebas.

Se añadió el caso de fijación 5.4.0 02 al caso de retorno de bit completo de Core y se añadió el caso 09/10/12 al caso en el que se necesitaba la redistribución de pruebas. Las nuevas API de ambos SDK, además del plan de transición, devuelven el antiguo bit y el identificador de los documentos Reproducibility/Generation que necesitan la reedición. La salida es el resultado de la prueba y la posibilidad de transición a la versión de prueba se determina por las reglas existentes.

Se han realizado 38 pruebas de fuente de TypeScript. Se ha confirmado la coherencia de bites completos por la proyección reversa del ejemplo 02, el identificador ZIP fijo del ejemplo 09, 10 y 12, el bites completo de los documentos sujetos y la negativa a la transición de no re-emitir. Python Runtime y los compiladores oficiales de TypeScript no están disponibles, y Python y la construcción oficial no están verificados. A continuación, se registran los activos que se refieren a los documentos de prueba y se vinculan con el procedimiento de reedición.

<a id="2026-11-27--インストール済みsdk-cliの検証手順"></a>
## 2026-11-27 — Procedimiento de verificación de SDK CLI instalado

Se añade tools/check_installed_sdk_clis.mjs. Instalar un OSTFP para la verificación desde el paquete npm instalado y conectar en directorios separados los bits originales de Validator, Converter y los identificadores, y las fuentes de salida existentes. Si usted ha transferido un entorno virtual de Python, identifica los console_scripts de los metadatos instalados y realiza la misma entrada y las expectativas.

El transpilo experimental de Node 24.19.0 introdujo un JS temporal offline con npm pack y npm install, y la verificación de la ruta npm instalada fue exitosa. El compilador oficial de TypeScript 5.9.3 no estaba disponible y no existía en la nueva cache offline. No hay tiempo de Python. La construcción oficial, el tipo de prueba y Python Wheel no se han verificado. No se ha enviado en ningún registro de distribución.

<a id="2026-11-27--原本抽出converter-cli"></a>
## 2026-11-27 — Converter CLI de la versión original

En ambos SDK se añadió el extract-original de ostf-convert FILE.ostfp SOURCE_ID OUTPUT. Reutilizar los límites de entrada de la API de extracción original existente y Validator, y después de escribir una salida temporal en el mismo directorio de padres, se confirma con la creación exclusiva de la ligazón de hardware. Mantener el punto de salida existente y devolver el identificador en JSON cuando la nueva salida sea exitosa.

El Node 24.19.0 ha realizado 38 pruebas de fuente. Converter subproceso confirmó el bito original y el identificador, el rechazo de salida existente y la retención de bito. También se ha confirmado el caso fija de Validator 04 y la ayuda de Converter. Python ha añadido implementaciones y pruebas, pero no tiene un entorno de ejecución. El edificio oficial y el CLI instalado no se han verificado. A continuación, se establece una verificación que permite la reproducción de ambos CLI desde el paquete.

<a id="2026-11-27--interchange保持原本の抽出と損失参照"></a>
## 2026-11-27 — Interchange Conserva la extracción y pérdida del original.

La versión fija de Interchange coincidió con los apartados 2 y 5 de la fuente y el perdido, así como los apartados 2 y 5 de la COMPLETE_MANUAL.md. Ambos SDKs han especificado el ID de fuente de OSTFP y han añadido la operación de devolución de los bajos originales, combinando las declaraciones de originalPreserved y el hash de vinculación. Se conectó el punto de conversión de los registros de pérdida maped/approximated a la barra de referencia. Las referencias omitted se mantienen como historias.

Se han realizado 38 pruebas de fuente en TypeScript. Se ha confirmado el original completo bits y identificadores, no existente Source, indisponible mapped referencias y omitted mantenimiento. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, conectar el extracto original a Converter CLI para proteger los archivos existentes de salida.

<a id="2026-11-27--interchange変換記録と損失申告"></a>
## 2026-11-27 — Interchange Conversion Records y declaración de pérdidas

La versión fija de COMPLETE_MANUAL.md coincide con el capítulo 5 de Interchange y el capítulo 1 de Schema/ostf-interchange-1.0.schema.json Conversion Loss. En ambos SDK se verifican las líneas obligatorias de la línea de pérdida, distinción, gravedad, referencia original y los registros de respuesta de cada característica declarada en semántico Subset. El OSTFP, que ha declarado la salida de almacenamiento, está vinculando sus recursos y la salida de almacenamiento de byteIdentical se alinea con el hash original de almacenamiento. La realización de la prueba de trabajo real y la conversión de las fuentes externas está fuera del objeto de esta etapa.

Se han realizado 38 pruebas de fuente de TypeScript. Se han confirmado las características no registradas, los datos originales inolvidables, la falta de vinculación de salida y la incompatibilidad de hash de byteIdentical. No hay tiempo de Python. Python, la construcción oficial y la conformidad con todos los estándares no se han verificado. A continuación, veremos las operaciones de salida que se utilizan para la conversión de tipo de línea de pérdida y el mantenimiento original.

<a id="2026-11-27--interchangeロケータの構文と元バイト範囲"></a>
## 2026-11-27 — Interchange Locator y el alcance de los trabajos anteriores.

La versión fija de COMPLETE_MANUAL.md incluye los versiones 3 a 4 de Interchange y el Locator de schema/ostf-interchange-1.0.schema.json. En ambos SDK, se verifica la forma del locatario, la decimocuarta de byteRange y midiEvent, los coordenados normalizados de PageRegion y el tipo de rango de letras del espacio de nombre. En relación con la longitud de los bajos de los documentos originales que se pueden obtener a partir de OSTFP, la longitud de los bajos de estale, unresolved y conflicted no se aplica de nuevo a los bajos actuales. Ningún selector incluido en XPath se ejecuta.

Se han realizado 38 pruebas de fuente de TypeScript. La longitud es cero, el final es más allá de la gama, se ha confirmado la conservación como una estación. No hay tiempo de Python. Python y la construcción oficial no se han verificado. A continuación, veremos los referencias de recursos en el registro de conversiones y los registros de pérdidas de Interchange.
