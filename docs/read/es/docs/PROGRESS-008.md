<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-008.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-008.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-008.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-008.md)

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

[Todos los registros](PROGRESS.md) · 701–800

<a id="2026-11-29--rust-sdkのexpressiongenerationreproducibility素材参照"></a>
## 2026-11-29 — Rust SDK Expresión, Generación y Reproducibilidad

6.0 candidatos se conforman con la declaración de activos de Expresión 1.1.0 y Figura 5.4 de Expresión 1.0.0, Generación 1.1.0 y Reproducibilidad 1.0.0. Reproducibilidad es la prueba de ID ausente, recopilación y ciclo. 6.0 Generation Reproducibility en el candidato sigue la política de los documentos probables existentes. La base de referencia es el esquema de respuesta fija 5.4. `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` Reglas y reglas de vinculación. En Windows Rust 1.85.1 se realizaron nueve ensayos de ficción y uno (7 casos) en conjunto. 5.4 Expresión de la prueba del paquete real, el activo de dependencia se resuelve en un conjunto, y la verificación del significado de todo el documento permanece.


<a id="2026-11-29--rust-sdkの参照元文書の素材宣言検証"></a>
## 2026-11-29 — Rust SDK se refiere al documento original de la declaración de activos de verificación

Añadió una declaración de recursos en este artículo de Score, Production Session y Portable DSP y una entrada que combina la información sobre los activos de Manifest. En Windows Rust 1.85.1, el candidato obtuvo un activo de dos tipos de documentos anexos y rechazó la desacuerda de SHA-256 en el examen de puntuación compartida, la falta de declaración y el ID de repetición. Se realizaron nueve exámenes y seis exámenes. La declaración de la expresión, la generación y la reproductibilidad.

<a id="2026-11-29--rust-sdkの埋め込み素材バインディング"></a>
## 2026-11-29 — Rust SDK envasado de activos

Añadió una entrada para extraer los activos incorporados del pasaporte de documentos, tipos y ID de recursos en el Manifest. El documento y la declaración de los activos sujetos y las repeticiones pueden ser revisados y se pueden ver los activos después de que todos los miembros se encuentren en cuenta. En Windows Rust 1.85.1, obtuvo activos de la Sesión de Producción y el DSP Portable de la OSTFP candidato, para comprobar el trato de las diferencias de género y los ID no existentes. Se realizaron nueve exámenes y cinco exámenes. A continuación, se refiere a la declaración del documento anterior.

<a id="2026-11-29--rust-sdkのmanifest-jsonデコーダー"></a>
## 2026-11-29 — Rust SDK de decodificador JSON Manifest

Se ha añadido un decodificador JSON de Rust para leer la declaración de miembros locales. Examinar la gramática UTF-8, JSON, el límite de profundidad y la clave duplicada después de la solución escéptica, para obtener la longitud de la declaración como un número seguro no negativo. En Windows Rust 1.85.1 se han registrado nueve miembros únicos y todos los miembros de la OSTFP candidatos. Las candidaturas utilizan JSON y SHA-256 en su interior. A continuación, vea el vínculo y el activo.

<a id="2026-11-29--rust-sdkの内蔵sha-256"></a>
## 2026-11-29 — Rust SDK SHA-256

Añadió SHA-256 de la línea de bajas basada en FIPS 180-4 y sustituyó el tratamiento de hash externo con el test de manifiesto del candidato OSTFP. En Windows Rust 1.85.1, los valores conocidos de las entradas libres, las entradas cortas y los pedidos en múltiples bloques se han convertido en un solo y se han superado los 7 exámenes Manifest candidatos. A continuación, se resuelve el decodificador Manifest JSON y la referencia de activo que rechaza la clave duplicada.

<a id="2026-11-29--rust-sdkのmanifest素材識別検証"></a>
## 2026-11-29 — Identificación de los activos Manifest de Rust SDK

De la declaración Manifest analizada por el anfitrión, se añadió una API que devuelve la versión correspondiente, la falta y la repetición de los miembros locales, la longitud, SHA-256 y los bajos originales de Score. Utilizando el Manifest real de la OSTFP candidato en Windows Rust 1.85.1, los adaptadores de Node para el examen confirmaron que todos los miembros se han comprometido, que el hash de activo no coincide, que la longitud no existe y que la declaración de activo no existe. El estricto decoder JSON y la implementación de SHA-256 están equipados, la solución de referencia sigue siendo.

<a id="2026-11-29--rust-sdkの単一ディスクzip64"></a>
## 2026-11-29 — Un solo disco de Rust SDK ZIP64

ZIP64 ha añadido una API que combina terminales, locatarios, campos adicionales de 64 bits centrales y locales, y discrepancias firmadas y sin firmas. En Windows Rust 1.85.1 pasaron seis unidades y cuatro ficciones compartidas. ZIP64 activo se ha confirmado, la desacuerda de los locatarios y el aumento de la dimensión de la compresión 32 bits se ha negado. La siguiente es la combinación de Manifest y el activo SHA-256 .

<a id="2026-11-29--rust-sdkのdeflateコールバックと固定54原本"></a>
## 2026-11-29 — Rust SDK Deflate Callback y 5.4 Original

Se ha añadido un API de huésped que distribuye a los miembros de la compresión de ZIP32 en el resplandor de salida confirmado. En Windows Rust 1.85.1 y Node Zlib para prueba, se leía el activo candidato con seis originales de OSTFP de 5.4 comprimido fija y un discriptor firmado, y se confirmó el mantenimiento del original y el CRC de miembro. Se rechazó el fracaso del decoder y la incompatibilidad del CRC. Se realizaron seis acciones y tres ficciones. La implementación de Deflate, ZIP64 y Manifest de Rust permanecerá.

<a id="2026-11-29--rust-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — Rust SDK ZIP32 de los datos

Los discretores sin firma y sin firma de los miembros no comprimidos se determinan por la longitud hasta el siguiente título físico local o directorio central. En Windows Rust 1.85.1, se realizaron seis pruebas y dos pruebas de ficción compartida. Se confirmó el rechazo de la firma sin formato con el mismo valor de CRC que la firma, la conformidad de tamaño de CRC y la desacuerda de tamaño. A continuación, el límite superior de los miembros del Deflate.

<a id="2026-11-29--rust-sdkの非圧縮zip32検査"></a>
## 2026-11-29 — Rust SDK no comprimido ZIP32 prueba

Manteniendo el original y alineando el directorio central en orden físico para que los miembros dentro del límite de implementación puedan referirse después de la verificación CRC. El Rust 1.85.1 de Windows ha superado cinco pruebas normales y un examen de archivo real de la OSTFP candidato. En los exámenes de archivos reales, se rechazó la incompatibilidad del CRC, el corte final y el límite de tamaño. Siguiente: Responder a los discriptores de datos Deflate y verificar las declaraciones de Manifest.

<a id="2026-11-29--rust-sdkのostfp先頭ヘッダー検査"></a>
## 2026-11-29 — Rust SDK OSTFP primer título de prueba

A la conservación original de Rust, se añadió un API que identifica los header locales de Manifest, seguidos por el anterior no comprimido mimetype. El compilador oficial de Rust 1.85.1 y la biblioteca estándar han sido lanzados en los folletos de trabajo y se han llevado a cabo cuatro pruebas de Rust en Windows MSVC. Se han confirmado los trabajos originales, las cortes, las banderas no respaldadas y el diagnóstico del límite superior. Siguiente es el examen del directorio central de ZIP y el CRC de los miembros.

<a id="2026-11-29--juce接続試験のcmake再現"></a>
## 2026-11-29 — Reproducción de la prueba de conexión JUCE

Añadió cualquier objetivo JUCE a los huéspedes exteriores CMake. En MSVC 2022 de Windows y Ninja, JUCE 9.0.5 y SDK se conectaron en el mismo edificio y se confirmó la recuperación de los casos de distribución 5.4, candidatos 6.0, versión antigua de Studio y versiones inconsistentes. La integración de la consola de estudio en la pantalla de descarga sigue sin comprobarse.

<a id="2026-11-29--juce-fileinputstreamとc-sdkの接続試験"></a>
## 2026-11-29 — JUCE FileInputStream y C++ SDK

Se conectó la entrada de JUCE a la descarga offset absoluta de SDK y se añadió un ejemplo de referencia para volver a la posición original de la carcasa, tanto en el término normal como en el momento del error. Con el mismo JUCE 9.0.5 y MSVC 2022 C++20, se verificaron cuatro casos de distribución 5.4, candidatos 6.0, demostración de la versión anterior de Studio y desacuerda de la versión. JUCE rechazó MinGW y se aplicó en MSVC. La integración en la UI del estudio permanece.

<a id="2026-11-29--studioの入力ストリームとsdkの接続"></a>
## 2026-11-29 — La conexión entre el flujo de entrada del estudio y el SDK

El estudio `MainComponent::loadSong` y `songReader_` Confirmó y añadió a SDK un API de descarga con límite superior definido por absoluto offset. Se ha confirmado que Windows External CMake Host 5.4 no llamará de vuelta a las llamadas para descargar las versiones antiguas del candidato Studio, rechazar la descarga corta y exceder el límite superior. La barra de trabajo del lado de Studio tiene una edición no comprometida de los archivos de UI objeto y no se ha hecho ninguna modificación de la base en este proyecto. A continuación, conectar la muestra de referencia especial para el trabajo del lado Studio.

<a id="2026-11-29--c-sdkのホスト向け参照専用読込入口"></a>
## 2026-11-29 — C++ SDK para los huéspedes de referencia entrada de descarga especial

Combinación de ZIP, Unicode y JSON, límite de descarga explícito y distribución de versiones. `inspectOstfpReadOnly` Se ha reunido. Se ha cambiado el caso independiente y el anfitrión externo de CMake a la misma API, se ha confirmado el rechazo de la desacuerda de las versiones 5.4 y 6.0 de los candidatos en Windows, se ha distribuido a los lectores existentes de la versión antigua de Studio y se ha negado la desacuerda de las versiones de puntuación. A continuación, llame esta entrada en la aplicación Studio para verificar la aparición de las UI existentes y la distribución de las versiones.

<a id="2026-11-29--外部cmakeホストからのc-sdkリンク"></a>
## 2026-11-29 — Enlaces C++ SDK de CMake Host Exterior

El SDK `add_subdirectory` Entra y el anfitrión. `ostf::package` Se ha añadido un proyecto de prueba independiente que solo enlaza. En Windows C++17, se verificó el nombre de la versión 5.4 y el nombre de los candidatos 6.0, y se clasificó la demostración de la versión anterior de Studio como una ruta de lectores existente. La integración en la UI del estudio permanece.

<a id="2026-11-29--c-sdkのcmakeビルド入口"></a>
## 2026-11-29 — C++ SDK de entrada de construcción CMake

`ostf::zip` Para cualquier Windows. `ostf::package` Se añadió como meta de CMake. Componen y construyen los hosts mínimos en CMake, Ninja, LLVM-MinGW, Zlib y JSONCons existentes, y han confirmado la distribución de 5.4, 6.0 candidatos, y la demostración de las versiones antiguas de Studio. A continuación, se integra de CMake de Studio y verifica la descarga en la aplicación real.

<a id="2026-11-29--cのostfp参照専用ホスト例"></a>
## 2026-11-29 — OSTFP en C++ es un ejemplo de hostes dedicados.

Sólo la API pública de SDK ha leído el original con límite máximo y ha añadido ejemplos que devuelven en JSON un resumen especial de referencia o instrucciones para la descarga de host existente según la versión. En Windows C++17, se confirmó el 5.4 caso de distribución oficial, el 6.0 candidato, la salida de la demostración de la versión antigua de Studio y el rechazo de la discrepancia de la versión. A continuación, conectar este límite a la selección y exhibición de archivos en el centro de estudio y verificarlo con la aplicación real.

<a id="2026-11-29--cとtypescriptのサンプルフレーム分数の照合"></a>
## 2026-11-29 — C++ y TipoScript.

El multiplato de SDK de TypeScript ha generado cuatro tipos de PPQ, cuatro tipos de tasa de muestra y siete tipos de intervalos. En Windows C++17 todos los 112 puntos están de acuerdo. Con un pequeño número de BPM, incluye la adición de puntuaciones entre varias zonas, los límites de ritmo y las zonas vacías. Las entradas y la reproducción real de Studio, que superan el alcance de 64 bits de C++, están fuera del alcance de esta confirmación coherente.

<a id="2026-11-29--c-sdkのサンプルフレーム分数"></a>
## 2026-11-29 — Número de puntuaciones de cadro de muestra en C++ SDK

Reutilizó el procesamiento común entre las zonas de ritmo y agregó un API de conversión de cuadro de muestra que trata los valores de doble precisión de BMM como puntuación. En Windows C++17, se ha confirmado el diagnóstico de un marco completo, un número de punta de 1 tick de 44,1 kHz, un pequeño número de BPM y un límite de operación de 64 bits, y se ha superado el examen de regreso de OSTFP existente. Se mantiene la longitud multiplicada de TypeScript y la integración en la reproducción Studio.

<a id="2026-11-29--c-sdkのテンポ区間による経過秒"></a>
## 2026-11-29 — El ritmo de C++ SDK pasa por segundo.

Recogimos el rango de tick de los resultados por cada punto de cambio de BMM y añadimos una API que devuelve los segundos para la visualización. Si en Windows C++17 no hay un ritmo válido para varias zonas, límites de cambios, espacios o posiciones de inicio, se ha verificado la repetición de la posición de cambio. 5.4 casos de distribución, 6.0 candidatos, y la prueba de regreso de la demostración de la versión anterior de Studio también pasaron. El cálculo estricto de la ubicación de los muestras y la integración en el centro de estudio permanecen.

<a id="2026-11-29--c-sdkのセクションと調の参照専用概要"></a>
## 2026-11-29 — C++ y SDK, por ejemplo.

El alcance de la sección y`song.key` La primera y `timeline.keyChanges` Se añade el cambio a la C++. En Windows C++17 se confirmó la longitud de la sección, el escrito del bebé, el mantenimiento de los nombres de modo exclusivo, el cambio en la desorden y el rechazo a la modificación de la etiqueta 0. 5.4 casos de distribución, 6.0 candidatos, y la prueba de regreso de la demostración de la versión anterior de Studio también pasaron. A continuación, confirmar la conversión de tiempo para calcular el ritmo y la visualización real de Studio.

<a id="2026-11-29--c-sdkのテンポと拍子の参照専用概要"></a>
## 2026-11-29 — C++ SDK y Time Signature

Se añade el cambio de ritmo, el cambio de firma del tiempo, cualquier grupo de puntuación adicional, la longitud de la canción y los valores de declaración de la punta de inicio de bar. En Windows C++17, se confirmó el rechazo de un pequeño número de BPM y varias modificaciones, un grupo adicional de 7/8 y un punto de inicio de bar. 5.4 casos de distribución, 6.0 candidatos, y la prueba de regreso de la demostración de la versión anterior de Studio también pasaron. A continuación se muestran las secciones y la firma clave, la conversión de tiempo y la verificación de la integración en el console Studio.

<a id="2026-11-29--c-sdkの音符表示とsound-slot参照"></a>
## 2026-11-29 — Ver la nota de C++ SDK y Sound Slot

Se ha añadido la nota relativa y absoluta, la longitud, el pitch o el sonido slot, la velocidad arbitraria y el estado de valoración a la receta de puntuación. Windows C++17 confirmó que los marcadores relativos negativos se convirtieron en un lugar absoluto válido, el mantenimiento de la velocity descuidado y el rechazo de Sound Slot no declarado. 5.4 el caso de distribución, el candidato 6.0 y la versión anterior del estudio también pasaron el examen de regreso. A continuación, muestra la línea de tiempo y verificación en el console Studio, incluyendo la firma del tiempo y el ritmo.

<a id="2026-11-29--c-sdkのクリップ表示用概要"></a>
## 2026-11-29 — C++ SDK para mostrar el clip.

En el resumen de los resultados, se añadieron un clip ID, cualquier nombre, etiqueta de inicio, longitud, habilidad y número de notas. En Windows C++17 se encontraron dos clips de los ejemplos de la expresión musical distribuidos oficialmente en 5.4 y se confirmó el rechazo de una longitud cero. El candidato 6.0 y la versión anterior de la demostración de Studio también pasaron el examen existente. A continuación, el uso de la vista especial de referencia y la nota de este texto y la verificación de la referencia.

<a id="2026-11-29--c-sdkの参照専用score概要"></a>
## 2026-11-29 — C++ SDK de referencia para el Score

Los candidatos 5.4 y 6.0 han añadido una API para obtener nombres de canciones, PPQ, track ID, nombre y número de clips. En Windows C++17 se examinaron seis casos de distribución fija 5.4 y 6.0 candidatos, y track también confirmó los muestras legales vacíos. El campo objeto de la resumen se verifica, pero el clip permanece para comprobar el significado de este texto y de toda la canción. A continuación, verifique el uso de la página de estudio en una vista especial de referencia.

<a id="2026-11-29--c-sdkの単体score版識別と参照専用読込の拒否試験"></a>
## 2026-11-29 — Identificación de la versión de puntuación única de C++ SDK y el examen de rechazo de descarga especial de referencia

Añadió una API de identificación de versión común con OSTF y el Score integrado. El candidato Manifest y el SHA-256 de Score coincidieron, generando un OSTFP que sólo este artículo proclamó 5.4. Windows C++17 identificó ambas declaraciones individualmente y confirmó que las API de referencia rechazaron la incompatibilidad. 5.4 casos de distribución y 6.0 candidatos, también pasaron los exámenes existentes de la demostración de estudio. A continuación, se procederá a la verificación de la estructura de puntuación necesaria para la exhibición de referencia.

<a id="2026-11-29--studio向け参照専用scoreの受け渡し"></a>
## 2026-11-29 — Entrega de resultados para el estudio.

C++ SDK ha añadido una API dedicada a la referencia para evaluar la combinación de versiones 5.4 y 6.0 candidatos y revisar todos los títulos de los miembros de la declaración y devolver los bajos originales de los resultados. En Windows C++17 se han encontrado 6.4 OSTFP distribuidos y 6.0 candidatos, la identificación de las versiones del antiguo estudio de demostración y la clasificación de las versiones mixtas. A continuación, la exhibición especial de referencia en el centro de estudio y la verificación del significado de todo el Score que es su condición.

<a id="2026-11-29--studio読込経路に向けたc版識別"></a>
## 2026-11-29 — Identificar la versión C++ de la ruta de descarga de estudio

El estudio `src/ui/OstfpPreview.cpp` Confirmó las restricciones de la versión de Manifest y agregó API para la barra de control para leer la declaración de la versión en C++ SDK. En Windows C++17 se identificaron dos archivos de demostración de estudio: OSTFP 1.1.0/Core 5.1.0, OSTFP 1.2.0/Core 5.2.0 y el candidato OSTFP 2.0.0/Score 6.0.0. También se realizó el examen SDK. A continuación, se incluye la sección de lectura del centro de estudio y la integración de las indicaciones específicas de referencia.

<a id="2026-11-29--c-unicode-150公式正規化ケース"></a>
## 2026-11-29 — C++ Unicode 15.0 es una versión oficial.

Unicode Consortium 15.0.0 NormalizationTest.txt ha fijado SHA-256 en la norma. Los 95,370 entradas obtenidas de las cinco columnas de 19,074 líneas se han ido a través del pasaporte OSTFP de Windows C++17, confirmando la aceptación y el rechazo de acuerdo con la columna oficial NFC y la clave de foldos fija en la recepción. También se han realizado 302.718 diferencias tradicionales. A continuación, verifique la incorporación real de STUDIO a la ruta de descarga de OSTFP.

<a id="2026-11-29--c-unicode-15パス照合の差分試験"></a>
## 2026-11-29 — C++ Unicode 15 es un examen de diferencia.

Unicode 15 estándar generó los puntos de código total de registro, la disolución formal y varios caracteres de conexión, así como las expectativas de NFC de Python 3.13.9 y la casilla de caso estándar. En Windows C++17, 302.718 claves y resultados de rechazo no NFC coincidieron. No se realizó el test oficial de conformidad multi-título y la integración de estudio del Consorcio Unicode. A continuación, confirmar la integración y el rango de adecuación de las API de descarga en el anfitrión.

<a id="2026-11-29--c-sdkのunicode-15パス照合実装"></a>
## 2026-11-29 — Unicode 15 para C++ SDK

Reutilizó el rango de caracteres fija de los SDK existentes y la casilla de todo caso, generando datos de descomposición y síntesis regulares del mismo rango de caracteres para agregar un adaptador arbitrario de C++. En Windows C++17 se ha verificado el nombre de la lengua japonesa, el conflicto de los campos de todo caso, la síntesis de Hangul, las letras con acento y la orden de conexión de Kawi. 5.4 El caso de distribución y el candidato OSTFP también se reexaminaron. Unicode se integra con todos los datos compatibles y Studio.

<a id="2026-11-29--c-sdkのutf-8パスとunicode照合境界"></a>
## 2026-11-29 — C++ SDK con UTF-8 y unicode.

A la descarga de OSTFP de C++ se añadió un API que examinó la bandera, la simbolización y los pases relativos de UTF-8 y le atribuyó a los huéspedes el NFC, el rango de letras y la casilla de Unicode 15. Los nombres locales y centrales se comparan con los antiguos empleos. Con la implementación existente de los llamados de prueba de Windows C++17 y TypeScript, se confirmó el mantenimiento del nombre de activo en japonés y la rechazo de la colisión por parte de los campos de caso. La implementación de Unicode 15 para C++ y la autenticación integrada en los huéspedes reales permanecen.

<a id="2026-11-29--c-sdkのreproducibility依存グラフ"></a>
## 2026-11-29 — C++ SDK Reproducibility Graph de Dependencia

Cuando se obtiene el activo de reproducción, se verifica sin retorno el gráfico de dependencia en el documento. En Windows C++17 y TypeScript, se verificaron los mismos cuatro casos, se aceptó la cadena de dependencia y se rechazó la repetición y la circulación de la misma dependencia. 5.4 Se ha superado el examen de distribución oficial y el examen existente del candidato OSTFP. A continuación, se cubren las reglas de pasaporte no ASCII de ZIP y el rango de respuesta de la verificación de significado.

<a id="2026-11-29--zip64ディスクリプターのsdk間照合"></a>
## 2026-11-29 — Conexión SDK de discriptor ZIP64

Los discretores ZIP64 firmados y sin firmas y los 32 bits más altos de la dimensión de la compresión generaron diferentes fallos. Los mismos tres se han verificado con la descarga ZIP de Windows C++17 y TypeScript, y la obtención de los activos normales y el rechazo de los falsos. Los campos adicionales fuera de ZIP64 están fuera del alcance de compatibilidad con ambos SDK actuales. A continuación, el gráfico de dependencia de las reglas de paso y Reproducibility.

<a id="2026-11-29--c-sdkのzip64終端とメンバーサイズ"></a>
## 2026-11-29 — Terminal ZIP64 y tamaño de miembro de C++ SDK

Se ha añadido un único disco con límite ZIP64 API de descarga. Incluye la información de 64 bits de terminales, roqueros, directorios centrales y cabezas locales. En Windows C++17 se ha resuelto la referencia de activos de ZIP64 y se ha confirmado que se ha rechazado la ubicación errónea del locatario. Los exámenes dedicados de los discriptores ZIP64, los campos adicionales desconocidos y los pasos no ASCII permanecen.

<a id="2026-11-29--c-sdkのzip32中央ディレクトリ順とdeflateディスクリプター"></a>
## 2026-11-29 — C++ SDK ZIP32 Central Directory Order y Descriptor Deflate

Se trató el directorio central en orden offset de los header locales y se aseguró de que no dependió de la orden de registro del directorio central y coincidía con los registros físicos. En Windows C++17, todos los elementos de la directora se revertiron y se obtuvo el bito de activo correcto de la OSTFP con un discretor firmado en el activo Deflate final. Los discreptores no comprimidos tradicionales, 5.4 originales y el candidato OSTFP también se han reexaminado. A continuación, se trata de la información final de ZIP64 y el tamaño de los miembros.

<a id="2026-11-29--c-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — C++ SDK de ZIP32 de los datos

Se ha determinado un discretor de datos ZIP32 sin firma de miembros no precedentes en la longitud hasta el siguiente encabezado local o directorio central y se ha añadido un procesamiento que coincide con los dos tamaños de CRC. En Windows C++17, se verificó la negativa a la incongruencia de tamaño de la firma no comprimida y no comprimida, así como los casos de candidaturas tradicionales y distribución fija. Deflate y discriptor combinados de ficción individual, ZIP64, el orden de directorios es diferente de la orden física, el siguiente rango de verificación.

<a id="2026-11-29--c-sdkでdeflate付きostfp原本を読込"></a>
## 2026-11-29 — Descarga el original de OSTFP con C++ SDK

Añadió API y cualquier adaptador zlib que transmite la implementación de miembros de ZIP32 al anfitrión. En el Zlib 1.3.2 de Windows C++17 y Studio, se leyeron 6 distribuciones fixas 5.4 sin almacenar de nuevo, se unieron a todos los miembros de la declaración y 15 vínculos de activos para confirmar que se mantuvieron los bajos originales. También se han verificado flujos de aire, cortes, datos posteriores y discrepancias en el largo del desarrollo. ZIP64, discriptor de datos y gráficos de dependencia son los siguientes ramos.

<a id="2026-11-29--c-sdkで54正式配布例の素材照合"></a>
## 2026-11-29 — C++ SDK con 5.4 distribuciones de activos.

El ZIP de distribución fija y seis OSTFP de SHA-256 están localizados. En TypeScript SDK, cada OSTFP se distribuyó y se reabasteció en ZIP32 no comprimido para garantizar la total coherencia de los bajos de todos los miembros. En Windows C++17, se han realizado seis declaraciones Manifest, todos los miembros locales y 15 vínculos de activos. Los orígenes de OSTFP en el momento de la distribución incluyen los miembros comprimidos. Se mantiene la adaptación de Deflate necesaria para la descarga original de C++ y la verificación del gráfico de dependencia de recursos.

<a id="2026-11-29--c-sdkの付属文書リソース種別の照合"></a>
## 2026-11-29 — C++ SDK de los recursos de documentos adicionales.

Se examinó la combinación de versión 5.4 y candidato en C++ Resolución de referencia y se respondió a la expresión musical candidato y la música generativa y reproductividad 5.4. Se han confirmado tres ficciones de documentos anexos generados en Windows C++17, la falta de URI de los resultados y el rechazo de los diferentes tipos de fraude, la Sesión de Producción de candidatos existente y la solución de DSP Portable. A continuación, verifique los ejemplos de distribución fija 5.4 real y el gráfico de dependencia.

<a id="2026-11-29--c-sdkのscore素材バインディング試験"></a>
## 2026-11-29 — Examen de vinculación de activo de C++ SDK

En los escritores ZIP32 existentes de TypeScript, se han generado cuatro OSTFPs de prueba limitados a la Declaración de Recursos de Score. Windows C++17 ha confirmado que el activo puede ser obtenido de la declaración correcta, que el activo SHA-256 no es compatible, que la declaración no es compatible y que el activo se niega a la identificación repetida. También ha pasado la sesión de producción existente y el examen DSP portátil. A continuación, se cumplen con los tipos de recursos y campos obligatorios de otros documentos adjuntos.

<a id="2026-11-29--c-sdkの文書内リソース宣言の照合"></a>
## 2026-11-29 — C++ SDK en la declaración de recursos.

Para los resultados, la Sesión de Producción y el DSP Portable, se leía el documento de referencia de Manifest y se añadió un API que coincidió con el ID de recursos declarado y los metadatos de activos. En Windows LLVM-MinGW, C++17 ha resuelto las referencias de la Sesión de Producción y DSP Portable de los candidatos de OSTFP y ha confirmado la coherencia con los bajos obtenidos directamente con el ID del activo. Los exámenes de archivos reales de la ruta de puntuación, los exámenes de discrepancia de declaraciones de documentos, otros documentos adjuntos y la verificación completa de significado son los siguientes objetos:

<a id="2026-11-29--c-sdkのmanifest素材バインディング"></a>
## 2026-11-29 — C++ SDK de los activos Manifest

A la lectura de OSTFP candidato de C++ se añadió un API para obtener activos incorporados de los pasaportes de documentos, tipos de recursos y ID de recursos. Confirmar la declaración de documentos y activos en el Manifest y rechazar la vinculación repetida de la misma fuente de referencia. En Windows LLVM-MinGW, C++17 confirmó que todos los vínculos de la OSTFP candidatos devolverían el mismo bito que recibió directamente el ID del activo y rechazaron el vínculo no declarado del activo. A continuación, se incluye la declaración de los recursos y el vínculo de este documento.

<a id="2026-11-29--c-sdkの埋め込み素材id解決"></a>
## 2026-11-29 — C++ SDK, el ID de los activos.

Lea el ID de activos incorporados de Manifest en cualquier adaptador de jonsoncons y añade una API para obtener los activos de ID después de la colocación de los bajos de todos los miembros locales. Windows LLVM-MinGW C++17 alerta erróneos de control de los candidatos OSTFP y confirmó el rechazo de SHA-256 de todos los activos declarados, ID no existente, ID duplicado. A continuación, se incluye el activo vinculado con el documento de inicio. La integración de activos externos y productos Studio no se ha verificado.

<a id="2026-11-29--c-sdkの候補manifest-jsonデコーダー"></a>
## 2026-11-29 — C++ SDK candidato Manifest JSON decoder

Se añade un decodificador arbitrario a la parte del estudio que utiliza los jonsoncons existentes 1.5.0 (Boost Software License 1.0). Sólo C++ leía el texto Manifest de los candidatos OSTFP y llevó a cabo un encuentro de miembros reales, incluido el historial de los resultados, los activos y las historias, en Windows. Reproducción de la clave, incluido el escape, Reproducción de los intrusos, comentarios, posterior JSON, UTF-8 desactivado, se ha confirmado el rechazo de la profundidad. Verificación de significado y solución de referencia de todos los esquemas, la integración con los productos de Studio no se ha realizado.

<a id="2026-11-29--c-sdkのmanifestメンバー宣言の一括照合"></a>
## 2026-11-29 — La declaración de miembros Manifest de C++ SDK

Añadió una API que transmitió el Manifest original al decoder JSON del anfitrión. Para la declaración devolución, una combinación de versión fija 5.4 o candidato, un exceso de miembro, una longitud, SHA-256 para verificar y devolver los bajos de puntuación. Utilizando las declaraciones obtenidas de los candidatos Manifest en Windows, se verificó el sistema normal, la versión errónea, la desacuerda de hash, la falta de longitud del activo, el activo no declarado, el paso repetido y el límite de descarga. La integración de decoder JSON y la solución de referencia en C++ permanecen.

<a id="2026-11-29--c-sdkのostfpメンバー識別照合"></a>
## 2026-11-29 — Identificación de miembros OSTFP en C++ SDK

Se obtuvo el bito completo de los pases especificados con un límite máximo de ZIP32 sin compresión probada, para que se ajuste la longitud y SHA-256 . Construyó la versión de Windows y confirmó la coherencia con la Declaración Manifest sobre los resultados y los activos de los candidatos OSTFP, el pasaporte ausente, la longitud y la discrepancia de hash, y el límite superior. En los exámenes se obtuvo la Declaración Manifest en Python, y el análisis Manifest y la solución de referencia en C++ aún no se ha implementado.

<a id="2026-11-29--c-sdkの非圧縮zip32メンバー検査"></a>
## 2026-11-29 — C++ SDK no comprimido ZIP32 Test de miembros

Se ha añadido una API C++ que combina directorios centrales y encabezados locales, CRC, rango de miembros, número de piezas y límites de tamaño de distribución. Leía el candidato OSTFP en el LLVM-MinGW de Windows y confirmó el mantenimiento del original, la modificación de la declaración CRC y local no coincidencia, cortar, y rechazar el exceso de límite. El ZIP32 es compatible con el paseo ASCII sin compresión. Manifest este artículo, SHA-256 de los activos, la solución de referencia es el siguiente rango.

<a id="2026-11-29--c-sdkのostfp先頭検査"></a>
## 2026-11-29 — C++ SDK en el test de OSTFP.

Se ha añadido una API C++ que reconoce los heads locales de mimetype y Manifest que se comparte con el OSTFP fijo 5.4 y candidato. Utilizar los límites y diagnósticos de los mismos testes predefinidos como TypeScript y Python. En el LLVM-MinGW de estudio, los candidatos han comprobado ZIP, la superación de bajas, la diferencia de nombre de mimetype, la bandera del descriptor y la corte. El trabajo real de la Directora Central y Manifest es objeto de implementación posterior.

<a id="2026-11-29--c-sdkのwindows原本識別"></a>
## 2026-11-29 — Identificar el original de Windows en C++ SDK

Se ha implementado la API de identificación original de C++ con Windows CNG. Devolver la letra SHA-256 y la letra más larga. En el LLVM-MinGW de Studio, se realizó un edificio de alerta de error, que incluyó entrada libre, binaria después de la modificación del bufete anterior y entrada dividida de más de 16 MiB. Las expectativas de entradas binarias y divididas se calcularon en Node. La identificación y la lectura de otros OS no se ha implementado.

<a id="2026-11-29--c-sdkの上限付き原本保持"></a>
## 2026-11-29 — C++ SDK con límite superior.

A C++ se añade una copia independiente del original y una copia con un alcance superior. Se aplicó la misma gama de números integrados de seguridad, el tamaño superior y el orden de diagnóstico fuera de la gama de TypeScript y Python. Con el LLVM-MinGW de Studio, C++17 se construyó con el tratamiento de errores de alerta y se confirmó la separación de los cambios de entrada, la copia de rango, el rango vacío del final y la diagnóstico de fallos. En C++, SHA-256 y OSTF/OSTFP no se incorporan a la implementación de Studio.

<a id="2026-11-29--rust-sdkの原本保持プリミティブ"></a>
## 2026-11-29 — El Rust SDK tiene un original primitivo.

Rust realizó una copia de entrada, acceso especial para la lectura, una copia con un alcance máximo y una diagnóstico compartida. Aplicar los límites de seguridad y el orden de verificación de TypeScript y Python, y agregar pruebas para confirmar la independencia original y los límites de alcance. Por lo que Cargo y Rustc no están disponibles, la compilación y ejecución de Rust no se realizan. Verificó la selección de archivos objeto de análisis y distribución de fuentes de Cargo.toml. A la herramienta de distribución se añadió la excepción de la salida de construcción de Rust, y el README en japonés existente también se registró como objeto de distribución. A continuación, verifica en el ambiente de ejecución Rust y añade SHA-256 y la descarga de formato.

<a id="2026-11-29--cの公開iid診断と現行最小ホスト"></a>
## 2026-11-29 — Diagnóstico público de IID en C++ y el mínimo actual de host

Se añadió a la prueba de descubrimiento de C++ el fracaso de la imagen, el fracaso de la resolución de éxito, el fracaso de la obtención de tamaño, el fracaso de la copia, y la conservación de la salida y la liberación de la referencia. Con los header VST3 de los actuales LLVM-MinGW y JUCE 9.0.5 de Studio, se reconstruyeron y se ejecutaron los módulos de ensayo, host mínimo y ensayo. La diferencia entre la propuesta de edición del módulo de prueba y el VST3 habitual pasa. Velocity Shaper de los productos existentes descubrió, y la versión Scale Editor Effects confirmó de nuevo que los resultados 1 se devuelven en el IID. El compilador Rust no se encuentra en el PATH y la configuración predeterminada del entorno de trabajo, y la ejecución de Rust no se realiza.

<a id="2026-11-29--証拠付き候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — Proyecto de verificación de los candidatos de la OSTFP.

A ambos SDK se añadió un API que agregaba la adición de historias y la reedición de Generación y Reproducibilidad en una sola fuente probada. Reemitir ambos documentos en los archivos de candidatos que incluyen 6 roles y restaurar completamente el ZIP original de la historia almacenada. En TypeScript también se confirma el rechazo de la falta de identificación obligatoria, y el examen de adecuación candidato de ambos SDK fuentes termina con el código 0. A ambos convertidores se añadió un comando adicional con prueba de reedición. Los dos fuentes identificaron el nuevo ID de la Generación y Reproducibilidad en CLI, restaurando el ZIP original de las fuentes mutuas y confirmando la coherencia de SHA-256 . Añade el test de adición y recuperación para la distribución y el test de distribución de npm y rueda (sdk-distribution-d8ZuWL) se termina con el código 0. Además de la otra confirmación que reemitió ambas pruebas, el SHA-256 de ZIP reciprocamente recuperado coincidió con la entrada. Reunimos los registros de distribuciones, logos de adecuación de candidatos, el almacén público y el registro de Git.

<a id="2026-11-29--候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — Punto de verificación del candidato OSTFP.

A ambos SDK se añadió un API que añade el ZIP de entrada mismo con el ID de historia y los pases especificados. En TypeScript se ha confirmado el rechazo a la recuperación de la primera historia después de dos adiciones y la repetición del ID de la historia. En Python también se verifica la coherencia de los bites anteriores de la adición y restauración, y el examen de adecuación del candidato es el código final 0. Añadió el comando de adición a ambos convertidores y restauró el mismo ZIP de entrada de la salida de la fuente CLI entre sí para conectar SHA-256 . Los exámenes de regreso se dedican a la adición y restauración por ambos CLI. El código de distribución de la rueda npm (sdk-distribution-ZtuP3D) es el 0 final. Recuperar la salida reciproca y coincidir con la entrada de ZIP SHA-256 . De acuerdo con las pruebas, ambos CLI se negaron sin poder. Reunir el catálogo y los resultados y hacer la adición de las pruebas con la reedición de las siguientes tareas.

<a id="2026-11-29--候補ostfpの履歴スナップショットの復元"></a>
## 2026-11-29 — Recuperación de los snapshots de la historia del candidato OSTFP

Se ha añadido un API público para restaurar el ZIP candidato con ID de historial en TypeScript y Python SDK. El código final del examen es 0. Tanto el hash de ZIP almacenado en SDK y la conservación original exterior, los límites de tamaño independientes de la parte interna se confirmaron. TypeScript también rechazó el caso de declarar el candidato ZIP como una versión antigua. Se añade el comando de recuperación de historias a ambos convertidores. Ambos fuentes de CLI almacenados con el candidato ZIP y la fuente de bits completo coincidencia, identificador ausente y rechazo de la fuente existente confirmado. El test de distribución se ha completado con el npm y la rueda aislada de sdk-distribution-56Bo2w. El ZIP de recuperación de ambos convertidores fue el mismo SHA-256 que el ZIP almacenado. La distribución, el log de la correspondencia de los candidatos y el esquema previsto para la publicación se reafirman y se confirmaron en el registro de HEAD c360385 limpio al inicio y final. A continuación, vamos a considerar una API que añade de manera segura los snapshots candidatos.

<a id="2026-11-29--60候補識別子の開発基準を採用"></a>
## 2026-11-29 — 6.0 Identificar los estándares de desarrollo de los candidatos.

En D6-101, Core 6.0.0, Manifest 2.0.0 y el diseño público con versión se adoptaron como estándar de desarrollo para los candidatos. 5.4 El proyecto y el plan de respuesta de los candidatos se han puesto en el inicio del contrato de transición. Se reafirmó el registro de distribución de los candidatos y el esquema. No se realizó la entrega y el envío oficial. A continuación, se establecerá el límite de operación de la recuperación y proyección de historias que se apoyan por los candidatos.

<a id="2026-11-29--配布目録のgit作業ツリー記録"></a>
## 2026-11-29 — El registro de las árboles de trabajo de Git en el catálogo de distribución

El Git HEAD y el estado del árbol de trabajo se registran en el catálogo de verificación al inicio y fin de la implementación de la distribución. Git también trata la distribución de fuentes sin información y los catálogos tradicionales. El test de la escritura y el reanudación de los resultados anteriores. El comité 6cb0bd7 de la verificación de distribución aislada termina con el código 0. En el catálogo de sdk-distribution-HAt6z5 se registraron los mismos HEAD y clean:true como el comienzo y el final. NPM Wheel, el catálogo de esquemas, el log de la adaptación del candidato y las entradas sintéticas para la recepción de estudio también se reincorporaron.

<a id="2026-11-29--converterで候補のタイトル変更と証拠再発行"></a>
## 2026-11-29 — Converter cambia el título de los candidatos y redistribuye las pruebas

A los convertidores de ambos idiomas se añadió un subcomando para cambiar el título del candidato Manifest y redistribuir las pruebas. Ambos fuentes conservaron la misma entrada en CLI y el candidato Validator recibió ambas salida sin diagnóstico. Asegúrese de que las fuentes de salida existentes son el código final 1 en ambos CLI y que SHA-256 no cambia. También se añadió el examen de regreso del CLI distribuido. En la redimensionada npm (sdk-distribution-WaBZBz), las entradas identificadas con un nuevo ID de ambas pruebas se reincorporaron en el candidato Validator y se conectaron con el identificador de salida del informe. Si no hay ID, asegúrese de que ambos CLI devuelven el código final 1 y no pueden crear archivos de salida. El código final del examen es 0 . NPM Wheel, el proyecto, el candidato y el esquema previsto para la publicación, el log de la adaptación del candidato y las entradas sintéticas para la recepción de estudio se han reincorporado a la lista. A continuación, se cumplen las condiciones restantes de los productos y el rango de normas de la versión candidata.

<a id="2026-11-29--公開予定スキーマの配布ファイルを台帳化"></a>
## 2026-11-29 — Publicar los archivos distribuidos de los esquemas.

En el registro de transición se incluyeron 10 esquemas candidatos y 5 licencias de esquemas de origen fijo 5.4 para evaluar las deficiencias en los listas de calendarios públicos. Se añade un examen de regreso que rechaza los puntos extra y faltos en el catálogo. Se ha pasado la nueva generación y la compilación de 15 esquemas, la reinserción de los distribuidores existentes y el paso de TypeScript para el examen de adecuación de candidatos. Se conectó el mismo registro al generador y se negó antes de crear un directorio de salida si hay falta en el catálogo. Generar y compilar nuevas configuraciones y reexecutar los exámenes de regreso existentes y el código final 0. El público URI sigue siendo candidato.

<a id="2026-11-29--公開配置のmanifest履歴参照を照合"></a>
## 2026-11-29 — En el caso de los manifestantes, se puede consultar el historial del Manifest.

La evaluación de la planificación pública añadió una referencia a la historia y migración del Manifest y a la definición común de SHA-256 ID. Los 15 esquemas existentes han logrado un éxito en la compilación offline. El historial se cambió a la definición de migración real, rechazando la entrada derivada que también actualizó la longitud del catálogo y el hash. 4 Referencia Añade todas las líneas de incorrección al examen de adecuación candidato. Se refiere a los cuatro casos que cambian a la definición distinta real, la longitud del catálogo y la actualización de SHA-256 se rechazaron, y el examen de adecuación de los candidatos de la ruta TypeScript terminó con el código 0. No se realizó la contratación y divulgación oficial de los identificadores públicos.

<a id="2026-11-29--velocity-shaper製品の候補ostfp相互読込"></a>
## 2026-11-29 — Velocity Shaper Productos candidatos OSTFP reciprocamente descargado

La propuesta de producto real obtenida por el mínimo Windows Host se aplicó a la misma OSTFP candidato en ambos SDK de npm y rueda distribuida. Recopilar los resultados de almacenamiento reciprocamente y comprobar la compatibilidad completa de los bajos de la puntuación y el estado de almacenamiento VST3. Ambos los SDK rechazaron el antiguo identificador de archivos. La interoperabilidad de DAW y el CD Studio de terceros, así como la verificación del producto de Scale Editor permanecen.

<a id="2026-11-29--velocity-shaper製品提案の候補ostfp保存"></a>
## 2026-11-29 — Velocity Shaper Proyecto de producto candidato OSTFP almacenado

La propuesta real de la existente Studio Velocity Shaper, descubierta en el IID público, se confirmó en el candidato de npm aislado por OSTFP Writer. Modificar las notas seleccionadas en la re-codificación, notas no sujetas y bajos de estado VST3 almacenados y rechazar la reedificación con el antiguo identificador de archivo. Es la verificación mínima de los huéspedes, y se mantiene la verificación de ejecución de DAW y de estudio de terceros.

<a id="2026-11-29--証拠再発行のsdk保存例"></a>
## 2026-11-29 — Exemplos de archivo SDK de la revisión de pruebas

En la redistribución npm (sdk-distribution-Y57Hdd) se llevaron a cabo dos ejemplos de códigos indicados por el guía del mismo candidato OSTFP. La salida fue re-leadado con el candidato Validator, sin diagnóstico en ambos y confirmó la coherencia de SHA-256 de Score. El modelo se muestra a través de los procedimientos de SDK. A continuación, se realizará la recepción de productos en el edificio Scale Editor con IID público.

<a id="2026-11-29--証拠再発行の配布検証とstudio製品試験"></a>
## 2026-11-29 — Revisión de pruebas de distribución de verificación y prueba de productos de estudio

Sdk-distribution-Y57Hdd en el npm y la rueda aislada de los candidatos Manifest título de edición y revisión de pruebas de verificación de distribución incluida el código final 0 . Se reafirmó el logotipo de los resultados, los esquemas y los identificadores de la lista de candidatos. La fuente de previo de HEAD e9f97ca de la consola de estudio continúa aceptando Manifest 1.2.0. Probar individualmente los módulos de productos Windows existentes con un mínimo de host, Velocity Shaper (SHA-256 04c80d02328bb84c44950a9e40ee3554a4b88beab8b31a49c91ccebd6818ac98) se encontró en IID público, confirmando la propuesta de edición y hasta la revisión de OSTFP. El edificio de efectos del editor de escala (6d3d37cf443736737b150d7c8665e347ba493f10881d389a812a4b08cdf380e8) y el edificio de síntesis (7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6) devolvieron a QueryInterface 1 y no llegaron a los ensayos de edición del producto. El comité binario existente no está confirmado. Verificando ScaleEditor.cpp de Studio, se identificó que VST3 se encargó de dos IIDs dentro del estudio y que los IIDs públicos se entregarán a JUCE. En la guía de coordinación se añaden las condiciones de recepción del producto. A continuación, se volverá a probar en la construcción de productos que ofrecen un contrato público.

<a id="2026-11-29--候補manifestのタイトル変更と証拠再発行"></a>
## 2026-11-29 — Cambios en el título de los candidatos y la revisión de las pruebas

Ambos SDK han cambiado el título del candidato Manifest y han añadido una API pública que reedita las pruebas con un nuevo ID revelado. Conservado y re-leadado en un paquete de 6 funciones, y la salida de Python se ha vuelto a leer con TypeScript. La prueba JSON coincidió con el significado y los demás documentos y los activos coincidieron con el bito original. El SHA-256 de todo el ZIP entre SDK es diferente. El examen de tipo TypeScript y el examen de adecuación para ambos SDK fuentes se pasan. En la referencia de SDK API se añaden argumentos, fuentes y condiciones de rechazo. Después de la actualización, se inició la verificación de distribución por el npm y la rueda aislada y se confirmó el paso del edificio de TypeScript 5.9.3.

<a id="2026-11-29--6役割が共存する候補ostfpの適合"></a>
## 2026-11-29 — 6 Responses to Candidatos de la OSTFP

Se compone de un ZIP, que incluye todos los seis documentos, los resultados y los activos vinculados. Se han resuelto las referencias de producción y los dos objetos de prueba, y se ha mantenido el ZIP de entrada de npm y rueda aislada en un bit completo. Al cambiar sólo el título de Manifest, ambos SDK rechazaron las pruebas antiguas y en TypeScript también se negó a editar los títulos de puntuación sin la redistribución de pruebas. El examen de conformidad, que incluye la planificación local y pública del esquema candidato, tiene el código final 0. A continuación, se ampliará la revisión y verificación de la actualización.

<a id="2026-11-29--候補ostfpの同梱本文と役割の照合"></a>
## 2026-11-29 — El papel y el papel de los candidatos de la OSTFP.

El texto de Distributed Session, Generation y Reproducibility fue reemplazado por la versión anterior y el proyecto, manteniendo la declaración del candidato Manifest y confirmando su rechazo. También se añadió un ejemplo de que el papel de Reproducibility incluye un texto de generación apropiado en el esquema de candidatos. El hash original y el hash re-calculado se han probado, y el código de diagnóstico de la npm y la rueda de izolación coincidió. El examen de esquema y el examen de diferencias pasan. A continuación, verifique la dependencia y el límite de almacenamiento de los paquetes reales con 6 roles.

<a id="2026-11-29--候補manifestの6役割の版照合"></a>
## 2026-11-29 — Se han presentado seis funciones de la candidatura.

Se publicaron seis series de roles y versiones de la revista de transición en el proyecto de conformidad. En la configuración local y la planificación pública del esquema de candidatos, se confirmó la coexistencia de seis roles, la versión antigua, la versión del proyecto y la serie de proyectos de tres roles adicionales y el rechazo repetido. Sdk-distribution-gIKAJ3 se separa de npm y la rueda que especifica el examen de adecuación del candidato con el código final 0. A continuación, examinaremos la combinación de las ediciones antiguas y las versiones del proyecto sobre este texto de tres roles adicionales que coinciden no sólo con la Declaración del Manifest.

<a id="2026-11-29--候補単体scoreのinterchange検査"></a>
## 2026-11-29 — Examen de Interchange de los candidatos

Se conectan los candidatos de TypeScript y Python Reader a un examen Interchange existente. Referencia a los recursos adjuntos que se especifican en Interchange 1.0 de 5.4 estándar, SHA-256 y la integridad de la madre de la fuente coincide al cargar. No se ha añadido ningún proceso de descarga de activos externos de archivos individuales. El tipo de prueba y el test de diferencia de TypeScript pasan. En ambos SDK, se realizaron tres casos que correspondían al esquema de candidatos. La fuente correcta fue aceptada y la fuente ausente fue SDK.UNRESOLVED_RESOURCE, y el digesto de inconsistencia fue devuelto a SDK.STALE_ARTIFACT. El proyecto de conformidad explicó los límites del trabajo real que un solo Reader respecta y el OSTFP respecta. La verificación de la distribución de la npm y la rueda, incluida la implementación actual, se completó con el código final 0. sdk-distribution-gIKAJ3 reincorporó la identidad de los logos, npm, ruedas, proyectos, candidatos y esquemas publicitarios y ficción de prueba de estudio. En el caso de Validator, se añadió la confirmación de Interchange. En este caso, el texto está compuesto por una versión no establecida.

<a id="2026-11-29--候補参照診断の配布試験を追加"></a>
## 2026-11-29 — Adicionar el examen de distribución del diagnóstico de referencia.

Para el npm y la rueda de separación, se añadió un caso de prueba de los ejemplos que pueden ser resueltos por el reloj del Musical Model y el ancar de la Notation y los ejemplos que faltan con un solo Score y OSTFP. Compatible con el código de fin y el diagnóstico JSON con la designación clara y la determinación automática. El examen de la escritura de los escríptos de prueba, la generación de los esquemas de proyecto actual y el examen de los catálogos, el edificio de TypeScript 5.9.3 ha pasado. En el caso de la caza en el validator de la separación npm y wheel se ha comprobado la coherencia de los casos objeto (`artifacts/sdk-distribution-9rMPVv`y . La verificación total se extinguió en 180 segundos de la prueba posterior de Python CLI y el catálogo de verificación no se generó. En 600 segundos, la prueba completa se vuelve a realizar y los resultados se reanudarán después de completar.

<a id="2026-11-29--候補musical-modelnotationの参照検査"></a>
## 2026-11-29 — Exámenes de referencia para el Musical Model Notation

Verificó las reglas de referencia de 5.4 fija y conectó los exámenes de referencia de los proyectos existentes al modelo musical y la notación del candidato de un solo puntuación, y la notación del candidato de OSTFP. En los candidatos que se ajustan al esquema, el horario indicado por Time Map y la barra de eventos de Span se unen en ambos SDK, las referencias no existentes se rechazaron, y los ejemplos creados mantuvieron el byte original. A continuación, verifique el mismo test con el distribuidor instalado aislado Validator.

<a id="2026-11-29--候補special-tracksの配布validator適合"></a>
## 2026-11-29 — La distribución de los candidatos de Special Tracks se ajusta a Validator

En el npm y validator de ruedas de izolación, se examinaron los huecos especiales vacíos y los horos que se refieren a vocales no existentes en un solo puntuación y OSTFP. JSON aceptó y rechazó en la designación expresa y la determinación automática, y la referencia ausente fue devuelta a SDK.UNRESOLVED_RESOURCE. Se ha realizado una verificación de la distribución pública,`artifacts/sdk-distribution-DhpVnc/verification.json` Reincorporó el registro de los distribuidores y los esquemas. A continuación, se incluye la referencia de dependencia del Musical Model y Notation en el formato candidato.

<a id="2026-11-29--継承profileの照合と候補special-tracks参照検査"></a>
## 2026-11-29 — El perfil de la herencia y el candidato de las trazas especiales de referencia de prueba

La serie de 5.4 estándar 19 y la gama de los esquemas candidatos Reader se clasificaron en el tabla de respuesta SDK. En los resultados únicos de los candidatos y en la OSTFP, se aplicó el proceso de verificación existente a las pruebas de referencia de Special Tracks. Horus, que se refiere a un vocal que no existe en el esquema, rechazó ambos SDK con SDK.UNRESOLVED_RESOURCE. A continuación, confirmar la misma negativa de referencia en la versión distribuida del candidato Validator. Los productos de estudio no están verificados.

<a id="2026-11-29--validator診断の実測例と利用手順"></a>
## 2026-11-29 — El diagnóstico de Validator y los procedimientos

Se confirmó que el proyecto Core y PPQ entregaron el candidato Core de 0 a la npm y la rueda, y que ambos devuelven el mismo JSON con el código final 1. El experimento JSON, el flujo de juicio, el código de final y el tratamiento de las fases se publicaron en ejemplos de uso. Para cada perfil que se heredará de la fija 5.4, el candidato Reader, el esquema Validator y la gama de respuestas.

<a id="2026-11-29--単体coreのvalidator版自動判定"></a>
## 2026-11-29 — Validación automática de la versión de Validator.

En ambos CLI. `--auto-core` Se añadió. Core 5.4.0 y 6.0.0 los candidatos de la entrada normal de los mismos informes de la hora de la designación expresa, PPQ candidato injustamente rechazó el diagnóstico de la parte del candidato, y la versión del proyecto se negó en el diagnóstico del proyecto de identificación. El mismo caso se verificó en la fuente y el isolado npm. A continuación, se preparan los muestras de diagnóstico de CLI para el procedimiento de conformidad para el usuario.

<a id="2026-11-29--validator-cliのostfp版自動判定"></a>
## 2026-11-29 — Validator CLI de la versión OSTFP

Validación de npm y Python. `--auto` Se añadió. Seleccione la ficha 1.4 y el candidato 2.0 de Manifest. El error de identificación de vuelta a la diagnóstico del lector elegido. Ambos fuentes han combinado los informes de éxito y los identificadores de los candidatos en CLI. En el npm y la rueda de izolación, se confirmó el éxito de los candidatos fija, el rechazo del Manifest no respondiente, los candidatos y las declaraciones de la versión anterior y los cuatro grupos de diagnósticos que mezclaron este texto.`artifacts/sdk-distribution-kSsmAb/verification.json` Se ha vuelto a identificar el NPM Wheel. Esta vez, se descuida el esquema. A continuación, el procedimiento de operación de Validator y la lista de diagnósticos de los candidatos a la publicación.

<a id="2026-11-29--候補productionの版不一致と診断を照合"></a>
## 2026-11-29 — La versión de Production no coincide con el diagnóstico.

Se han añadido cuatro referencias a la Declaración de Producción de la versión fija y del proyecto, el texto del proyecto y la referencia de Producción que se refiere al core del proyecto. En el caso de que se colocara la correcta hash de miembro, los candidatos de NPM y Wheel Reader de la izolación confirmó que todos los SDK.INVALID_MANIFEST devuelven y que la estructura del esquema local y publico fue determinada. La versión de la candidatura y el diagnóstico se añadieron al documento de conformidad. A continuación, veremos la combinación de versión y diagnóstico de CLI que se detecta automáticamente de la misma manera.

<a id="2026-11-29--候補編集の操作別適合範囲を照合"></a>
## 2026-11-29 — La adaptación de los candidatos a la dirección es adecuada.

El candidato Core y la edición de OSTFP se han combinado de forma operativa y han agregado la versión, el alcance y la base de la respuesta en la tabla de respuesta SDK. Isolado npm, ruedas, 15 esquemas publicamente previstos, los identificadores de la lista de candidatos se reincorporaron. Anónimo VST3 verificación, verificación adicional de Limited Visit y estudio registró los restos de los productos reales. A continuación, se organizará la versión de la lista de candidatos que se publicarán Core Manifest Production y las declaraciones diagnósticas.

<a id="2026-11-29--候補note-splitterの有限performance-plan保持"></a>
## 2026-11-29 — SiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguienteSiguiente

Trasladó el proyecto de voz con un Plan de Performances fija 5.4 a la OSTFP candidato, comparando los bajos de activos de la planificación pre-división, la dirección de seguimiento, tres opciones de compo de Visit y el ranger existente. Las especificaciones claras sin sonido, las opciones guardadas, las opciones de Visit exclusivas se mantienen y los resultados del candidato que sustituyen la dirección no existente fueron rechazados. En los ambientes instalados de fuente y aislado, 13 TipScript y 11 Python pasan. A continuación, se adjuntará la gama de adecuación de la edición de los candidatos y la lista de los sujetos de la publicación.

<a id="2026-11-29--候補note-splitterの配布版相互再読込"></a>
## 2026-11-29 — La versión distribuida de Notes Splitter recién descargada.

Se dividió el mismo candidato OSTFP en npm y ruedas instaladas aisladamente, y se confirmó la consistencia de los bajos de puntuación y el mantenimiento del estado de VST3 con la reincorporación de ambos lados. Se añade un ejemplo de uso de Notes Splitter para ambos idiomas. También se realizó una verificación de distribución, incluida la planificación pública.`artifacts/sdk-distribution-THIOzk/verification.json` Reanunciaron el registro de los candidatos y los registros de los distribuidores. El funcionamiento de los productos de estudio no se ha comprobado. A continuación, se concordan con la conformidad del Plan de Desempeño Limitado y las referencias de división en el formato de candidatura.

<a id="2026-11-29--候補形式のnote-splitter保存"></a>
## 2026-11-29 — Salva el formato de Notes Splitter

En ambos SDK se ha activado la división directa de notas entre el candidato Core y el candidato OSTFP. Se confirmó la consistencia de los bits de puntuación de un solo y el paquete, el mantenimiento del estado de sonido y plug-in local, el rechazo de los antiguos identificadores ZIP. La escala harmónica de los escores individuales del candidato mantiene la referencia de la nota original y añade un nuevo ID de la división. Se han realizado 13 ediciones de TypeScript y 11 ediciones de Python. A continuación, revisar la división de los formatos candidatos con SDK instalado aislado.

<a id="2026-11-29--レビュー済み拡張の配布sdk検証"></a>
## 2026-11-29 — Revisión de la distribución de extensiones SDK verificación

Construcción de nuevos npm y ruedas off-line para instalarse aisladamente, revisar el registro de la extensión, mantener el bit de los candidatos y rechazar la competición de modificación de los dos ex ZIP y ZIP candidatos. Se utilizan 13 tipos de tipografía y 11 tipos de Python. Se incluyen dos tipos de SDK que se combinan con ZIP. También se ha terminado el control de distribución, incluido el esquema público.`artifacts/sdk-distribution-UO5h73/verification.json` El NPM Wheel, el log de candidatos y el catálogo de esquemas se reanudaron. Los productos de estudio no están verificados. A continuación, verifique el almacenamiento de Notes Splitter de los candidatos de la puntuación y su referencia.

<a id="2026-11-29--所有ホストのレビュー済み拡張を候補へ引き継ぐ"></a>
## 2026-11-29 — La expansión de los anfitriones se refiere a todos los candidatos.

Figura 1.4 y los identificadores de ambos candidatos OSTFP se unen, verifican el espacio de nombre original y la versión y luego añaden API para registrar los datos revisados a los candidatos a ambos SDK. Se confirmó el mantenimiento de los puntos del candidato y la rechazo de los antiguos identificadores de ZIP y ZIP candidatos. A continuación, se reexaminará el material de distribución aislado. Los productos de estudio no están verificados.

<a id="2026-11-29--固定54ホスト拡張の移行レビューと原本抽出"></a>
## 2026-11-29 — 5.4 Revisión de transición de la extensión de host fijo y extracto original

Se ha confirmado en ambos SDK el rechazo de la transición estándar desde 5.4 OSTFP con extension de estudio, la extracción de revisión con el paso de producción objeto, el bait original de ZIP y el documento, y el rechazo de exceder el límite de extracción. Se utilizan 13 tipos de TypeScript y 11 tipos de Python. Los anfitriones han confirmado su dependencia. A continuación, se le dará la posibilidad de transmitir a SDK la decisión de transferencia de los anfitriones con un identificador explícito del documento original y el objeto de la transferencia.

<a id="2026-11-29--ホスト拡張編集の配布検証とsdk使用例"></a>
## 2026-11-29 — Verificación de la distribución de la edición de la extensión del anfitrión y ejemplos de uso de SDK

En la nueva instalación de izolación de npm y ruedas confirmó el rechazo de la inscripción, reemplazo, eliminación y actualización de la expansión de la empresa de producción candidato con documentos dependientes. Se ha realizado una verificación de distribución, incluido el esquema público.`artifacts/sdk-distribution-e9Ok6D/verification.json` Reorganizar las listas, listas y listas de candidatos. Se han añadido ejemplos de uso de TypeScript y Python para los huéspedes. Un ejemplo es un piezo de código que explica el mismo API que el examen SDK. Los productos de estudio no están verificados. A continuación, se establece una transición que incluye la extensión de alojamiento desde el 5.4 fijo y se ajusta las condiciones para actualizar las referencias sin perder la extensión.

<a id="2026-11-29--候補productionのホスト拡張を登録削除"></a>
## 2026-11-29 — Registro y eliminación de la expansión de host de Production candidato

A ambos SDK se añadió el registro y la eliminación de los candidatos Production. No hay extensión de huésped para la producción se ha verificado la inscripción inicial, el rechazo de repetición, la descarga posterior después de la eliminación y el mantenimiento de los bajos de puntuación. El examen de conformidad del esquema previsto publico también añadió casos en los que se rechazaba la actualización cuando hay un DSP de expresión que se refiere a Production. A continuación, se verifica la inscripción, actualización, eliminación y rechazo de dependencia con distribuciones aisladas.

<a id="2026-11-29--候補productionの既存ホスト拡張を限定更新"></a>
## 2026-11-29 — Actualizar la ampliación de los huéspedes existentes de la Production

A ambos SDK se añadió un API que sólo sustituye los datos de la extensión existente especificada en el espacio de nombre y la versión. Mantenga las referencias de puntuación y actualice el hash de producción de Manifest. La configuración con la base de hash, la prueba incorporada y el render de audio modelo almacenado requiere una revisión. Los candidatos, incluidos los activos, confirmaron el rechazo de los antiguos identificadores ZIP, que coinciden con los resultados de la actualización y el archivo de estado de los primeros puntuaciones. Los distribuidores y los productos de estudio no están verificados. A continuación, se verifica el rechazo con documentos de dependencia y el nuevo registro de la extensión y el contrato de eliminación.

<a id="2026-11-29--候補productionのホスト拡張を適合試験に組み込み"></a>
## 2026-11-29 — Incorporar la expansión de host de Production en el examen adecuado

La versión de los candidatos regresó a la estructura del esquema de 5.4 en el registro de la herencia, y agregó un examen de diferencia entre el proyecto y los candidatos. A los exámenes de conformidad de los candidatos, se añadió el examen de formato del espacio de nombre, la expresión y la fusión de hash de DSP que se refiere a la producción, la lectura original de ambos SDK y la rechazo de proyección inversa. Se ha realizado una nueva prueba de distribución de NPM Wheel.`artifacts/sdk-distribution-s0IMOn/verification.json` NPM Wheel, el registro de la correspondencia del candidato y los identificadores de los esquemas 15 publicados se reincorporaron. Los productos de estudio no están verificados. A continuación, vamos a considerar el contrato para actualizar la extensión de host del paquete candidato sin cambiar las referencias de puntuación.

<a id="2026-11-29--候補productionのホスト拡張を読み取り可能に"></a>
## 2026-11-29 — Se puede leer la extensión de la producción de los candidatos.

En el esquema candidato y los lectores de ambos SDK aceptaron la estructura de la misma extensión de Production Host con 5.4 estándar, lo que permitió obtener en el espacio de nombre y la versión. El tiempo de cambio de puntuación, además de la almacenamiento limitada existente, revisó las actualizaciones de referencia de la generación y la proyección inversa. Los miembros de la producción y los trabajos originales de los candidatos se han conformado, no se ha detectado si las versiones son diferentes, se ha confirmado en ambos SDK el rechazo de almacenamiento limitado. El proyecto y el esquema de candidatos se han generado y se han confirmado en AJV la negativa y la aceptación de los candidatos para la misma extensión. A continuación, se realizará una verificación conjunta de los esquemas publicamente programados y las distribuciones aisladas.

<a id="2026-11-29--候補productionのホスト拡張制約を再現"></a>
## 2026-11-29 — Repita la restricción de expansión de los huéspedes de Production

El candidato incluyó una extensión de Production ininterrumpida de tipo Studio en la OSTFP, y también añadió los casos actualizados por el hash de documentos de Manifest a ambos SDK. El candidato Reader rechazó la extensión de host no vacío y confirmó que las API 5.4 fixas podían obtener el original y el original. Se utilizan 13 edificaciones de TypeScript y 11 de Python. A continuación, se define el alcance permitido para modificar simultáneamente el esquema candidato y el lector para la lectura, almacenamiento y transferencia.

<a id="2026-11-29--候補ostfpのベロシティ編集事前検査"></a>
## 2026-11-29 — El examen de velocidad de la OSTFP pre-editado

Se ha añadido la designación de candidato Reader a la API de prueba previa de TypeScript y Python. Los candidatos con cadena de producción devolveron el mismo identificador ZIP, y los candidatos con metadatos de paquete solicitaron una revisión previa y se aseguraron de que se negó a almacenar. Se han realizado 13 ediciones de TypeScript y 11 ediciones de Python. Los productos y las distribuciones no se han verificado. A continuación, se incluye la ruta de lectura de la extensión de Production Host de los candidatos OSTFP.

<a id="2026-11-29--studio-scale-editor向け候補形式の受入条件"></a>
## 2026-11-29 — Condiciones de admisión para el formato de candidato para Studio Scale Editor

El examen de admisión arbitraria del módulo de producto se extendió también a los candidatos OSTFP. Comparar los bajos de puntuación de un solo core y OSTFP con la misma propuesta pública VST3 para confirmar el rechazo de la confirmación competitiva y la recuperación completa de Undo. Se conectó a la npm de separación y se pasó el camino de recepción de las versiones antiguas y candidatas en el caso de contraste que incluyó VST3 anónimo en la casilla de especificaciones del producto. La compatibilidad del adaptador del producto no se ha confirmado. A continuación, se realizará el examen de admisión con un módulo de estudio con IID público y con hostes de terceros.

<a id="2026-11-29--匿名vst3提案の候補ostfp受入試験"></a>
## 2026-11-29 — Anónimo VST3 Propuesta de candidato OSTFP examen de admisión

En el examen distribuido CLI, la misma propuesta de escala obtenida de VST3 anónimo se confirmó en los hostes de referencia OSTFP candidatos de ambos SDK, y se añadió una ruta para verificar la coherencia de bites de puntuación, la rechazo de competencia y la coherencia original después de Undo.`artifacts/sdk-distribution-P8Oao1` Se ejecutó en el npm y la rueda de izolación, confirmando el antiguo OSTFP y el candidato OSTFP, reciclando y comprobando Undo. CLI, OSTF Tools y Render también pasaron los exámenes de transición y reintegraron la información de identificación de npm y wheel. En este caso, se ha eliminado el control de esquema. Estudio Sección-Tools-Windows en un flujo independiente con Escale Editor (SHA-256 `7d540c80319749317988faf6591df253cfdfe99e0e673e40afbc1d841eb19680`También se ha confirmado que la imagen de IID pública devuelve tresult 1. Para confirmar la redacción del producto se requiere un edificio con una interfaz pública.

<a id="2026-11-29--候補scaleの参照ホストと一括配布検証"></a>
## 2026-11-29 — Candidato Scale de referencia al anfitrión y la verificación de distribución única

El control de distribución que se prolongó se ha completado.`artifacts/sdk-distribution-JGbywS/verification.json` En el SDK aislado, se verificó el CLI, OSTF Tools, el proyecto y el esquema de candidatos y se reincorporó el identificador de los resultados y las listas. Después, se añadió la selección, etapa y confirmación de los candidatos OSTFP a los dueños de referencia Scale de ambos SDK. El rechazo de la confirmación de la competencia y la recuperación de los ZIP originales por parte de Undo se han confirmado en 13 testes de fuente de TypeScript y Python 11. La verificación de redistribución y los productos de estudio después de la adición de host de referencia no se han verificado. A continuación, se añade el examen de host de referencia de los candidatos que utilizan VST3 anónimos a la verificación de distribución.

<a id="2026-11-29--隔離インストール済みsdkで候補tools編集を検証"></a>
## 2026-11-29 — Configuración de las herramientas de edición de candidatos con SDK instalado aislado

Construcción de nuevos npm y wheel en línea,`artifacts/sdk-distribution-5d7AeK` Se instalaron antes de la separación. Escribe un SDK instalado para realizar el examen de OSTF Tools directamente, y pasa 13 tipos de Tipescript y 11 Python. Incluye el viaje de paquete individual de la escala del candidato y la salida de clips únicos de la Velocity del candidato. La prueba de distribución única supera los 180 segundos previstos en el proceso CLI, por lo que se prolonga la configuración y se lleva a cabo de nuevo por separado. La ruta de visualización de Studio ScaleEditor.cpp utiliza una interfaz dedicada y la verificación de los productos, incluidos los adaptadores públicos, continúa.

<a id="2026-11-29--候補coreostfpのscale-editor読み取りと保存"></a>
## 2026-11-29 — Leer y guardar el editor Scale de Core y OSTFP

Leía el código de creación de host del candidato Score en ambos SDK y guardó la misma propuesta de escala en un solo Score y el candidato OSTFP. Se confirmó la consistencia de los bajos de puntuación re-codificados, el mantenimiento del estado local y el rechazo del antiguo ID ZIP. Se han realizado 13 pruebas de TypeScript y 11 pruebas de Python. La distribución y el editor Scale de estudio no se han verificado. A continuación, revisaremos el recorrido de edición del candidato en SDK distribuido.

<a id="2026-11-29--候補ostfpのcomp出力ベロシティ保存"></a>
## 2026-11-29 — Conserva la velocidad de salida de comp de OSTFP

Los dos SDK se han puesto en contacto con los candidatos OSTFP con la API de almacenamiento de salida comp. En ZIP de producción 5.4, incluido Production, se salvó la velocidad de la nota de salida de Comp seleccionada y se confirmó el rechazo de las notas después de la descarga y fuera del rango. Se han realizado 13 pruebas de TypeScript y 11 pruebas de Python. Los productos y las distribuciones no se han verificado. El siguiente proyecto incluye una ruta de lectura y almacenamiento para el candidato Core y el editor Scale de OSTFP.

<a id="2026-11-29--候補ostfpの複数clipベロシティ編集を一括保存"></a>
## 2026-11-29 — Conservar varias ediciones de velocidad de clips de la OSTFP

Ambos los SDK pueden ser almacenados en API para designar el candidato Reader. Conservó dos diferentes clips en un ZIP candidato y comprobó los resultados de la edición de los puntos, el mantenimiento de los bajos de la historia del activo, el antiguo identificador ZIP y el segundo antiguo predecesor de la edición. Se han realizado 13 pruebas de TypeScript y 11 pruebas de Python. Los distribuidores y los productos de estudio no están verificados. El siguiente proyecto confirmará la relación de propiedad y el alcance de almacenamiento en el depósito candidato de la salida de Comp.
