<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-009.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-009.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-009.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-009.md)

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

[Todos los registros](PROGRESS.md) · 801–900

<a id="固定540のvalidatorでも歌唱参照を検査"></a>
## Validator 5.4.0 estándar para ver la referencia de la canción.

En TypeScript y Python, un solo core CLI y un gradual OSTFP Validator reportan voces no resueltas de entrada sin tracciones especiales en la etapa core-vocal-references. El diagnóstico del paquete mantiene el trabajo completo de la entrada. Ambos los CLI rechazaron el resultado de la prueba con el código final 1, y ambos SDK pasaron el examen de vuelta del paquete. El total de las versiones de Windows ha sido de 59 tipes y 49 Python.

<a id="候補readerでspecial-tracksがない歌唱参照を検査"></a>
## En el candidato Reader, no hay trámites especiales para revisar las referencias de la canción

Se conectó el examen de referencia de la canción a la ruta normal que abrió el único OSTF y OSTFP de la versión candidata. Se rechaza las referencias vocales no resueltas, incluso sin Special Tracks. En ambos SDKs, los paquetes y los paquetes han pasado de nuevo, y en Windows se han pasado todos los 59 TipScript y los 49 Python. La evaluación de la configuración pública del comité anterior e0dc2ae fue exitosa en el GitHub Actions 46234531573, así como en el MacOS de Ubuntu.

<a id="正式発行までの未確定事項を検証記録と対応づけ"></a>
## No confirmarse hasta la publicación oficial de los registros.

A la política pública, se respondió el texto y la versión de los estándares, el identificador de esquemas, el lado público de SDK, las rutas compatibles, las pruebas de prueba de los materiales y las obras restantes. Actualizó la política de verificación de idiomas y alojamiento adicionales de D6-109 a la actual política de no dependencia de productos. El registro correspondiente ha sido aprobado y el identificador y el estado público de la versión candidata se han mantenido.

<a id="公開配置の規範資料に未記載のファイルがないことを検証"></a>
## Verificar que no hay archivos no listados en los documentos normales de la configuración pública.

En la verificación de la colocación pública de los candidatos, se conformó con el conjunto regulado de los siguientes archivos normative y directorios intermedios. Se añade el caso de regreso que no ha sido escrito en el examen de adecuación. Se rechazó el material no registrado en Windows y se pasaron los resultados existentes y 15 esquemas.

<a id="候補公開配置の再生成を配布監査へ追加"></a>
## Reorganizar la distribución de los candidatos a la revisión.

Se ha generado una colocación pública de candidatos, incluido este texto de estándares, desde la misma entrada a dos directorios, y se ha asegurado que el bit completo del catálogo y la identificación de los archivos publicados coinciden. Esta información se agregó a la revisión de distribución y a la verificación de los resultados almacenados. También se ha superado el registro de distribución de Windows existente. Todo el CI, incluidos los trabajos adicionales, se confirmará en la siguiente ejecución.

<a id="候補コンパニオン6役割の原典と意味条件を整理"></a>
## 6 Compañía de los candidatos para el papel original y las condiciones de significado.

Reglas de paquete fija 5.4.0, la versión candidata del registro de transición, los identificadores de miembros activos y las condiciones de referencia se han ajustado a la función. Reproducir la colocación pública de los candidatos y confirmar el pacto de este texto de normas y la compilación offline de 15 esquemas. La emisión oficial no se realizó.

<a id="coreとmanifestの候補規則を固定原典へ対応づけ"></a>
## Se responden las reglas de los candidatos de Core y Manifest a un código original fijo.

Para la selección de la versión core de D6-106, la declaración de los resultados de Manifest, la vinculación de activos, los documentos complementarios y el historial, se han cumplido 5.4.0 puntos originales y las condiciones de candidatura y los ejemplos de sentencia. La transferencia de candidatos, la proyección inversa y la restauración original de los registros correspondientes y el caso de DSP portátil fijo se han reexecutado y pasado. El lanzamiento de Python 46233946396 fue un éxito para Ubuntu y MacOS.

<a id="候補sdk対応表に成果物再照合の証拠を反映"></a>
## El SDK de los candidatos muestra la evidencia de la reincorporación de los resultados

Actualizó los registros de prueba de Ubuntu y MacOS a 46233608780, incluido la revisión de resultados. La operación verificada de la revisión de Windows se ha separado de las referencias de canción entre SDKs y los viajes de activos PCM, y se ha añadido la respuesta de la tercera generación de Core que no necesita Tracks especiales para la revisión de referencias de la tabla de respuesta. Se ha pasado la conexión de los registros correspondientes, las distribuciones de Windows existentes y el rango de SDK compatible.

<a id="両非windows環境で保存済み成果物の照合まで完了"></a>
## Tanto los resultados que se han guardado en un ambiente no Windows están completados.

En GitHub Actions 46233608780, los empleos de Ubuntu y macOS de aproximadamente 4237c terminaron, y se pasaron los ensayos de conformidad de distribución aislada y la reconciliación de los resultados almacenados. Los resultados de Python se muestran en 46233946396 y los resultados se muestran en 46233946396

<a id="草案適合監査のpython起動を17回から1回に削減"></a>
## Reducir la inicialización de Python de 17 a una vez.

En Generation Exchange, los casos de gama y límite de tiempo de 17 se reunieron para una sola ejecución Python, manteniendo entradas y diagnósticos independientes. En el npm y la rueda de izolación de Windows, el examen completo de conformidad del esquema de diseño pasó y se confirmó la ejecución de 17 casos. El tiempo que se necesita en macOS se vuelve a funcionar.

<a id="macos監査の時間切れを確認"></a>
## Verificar el tiempo de la revisión de macOS.

Los trabajos de macOS en GitHub Actions 46232591868 terminaron con un subproceso de prueba de adecuación de 600 segundos y no llegaron a la revisión de los resultados almacenados. El MacOS ha ampliado el límite de subproceso a 900 segundos. Ubuntu tiene un límite de 600 segundos.

<a id="配布監査の長時間工程をログで識別"></a>
## Identificar las horas de trabajo de la distribución.

En el trabajo de Ubuntu de 46232591868, se confirmó el éxito de todo el proyecto, incluyendo la reincorporación de los resultados almacenados. MacOS Jobs está llevando a cabo una evaluación de distribución, incluida la conformidad del candidato en el momento de la confirmación. Para seguir los puntos de espera en la reexecución, se mostró individualmente el inicio del CLI, el esquema de candidatos y el viaje Score-OSTFP. Se realizó el examen de la estructura y el examen de diferencias.

<a id="各osの配布監査で保存済み成果物を再照合"></a>
## Recuerda los resultados de cada reparto.

La evaluación de distribución de Ubuntu y macOS añadió un trabajo para reincorporar y conectar los npm, ruedas, esquemas y logs generados en el mismo curso. En la lista de los resultados de las auditorias y los resultados conservados. Los resultados existentes de Windows han sido verificados. Los trabajos de CI añadidos se verán en el GitHub.

<a id="同梱台帳の不一致を候補適合試験で常時検査"></a>
## El examen de conformidad de los candidatos se realiza constantemente.

Se cambió el espacio de nombre del mismo paquete y la transferencia de la versión Production separadamente, y se añadió a la revisión del esquema candidato dos casos de retorno que rechazaron la longitud del catálogo, SHA-256 y recuerdos. El examen completo de adecuación de los candidatos en los npm y wheel de Windows existentes se ha superado, y también se ha revertido la compilación de los esquemas 15 con ID público.

<a id="候補配布に収録した移行台帳とスキーマ識別子を照合"></a>
## En el caso de los candidatos, se incluye el registro de transición y el identificador de esquema.

En la revisión de la distribución pública de la versión 2, el espacio de nombre del registro registrado, la colección de archivos candidatos y herederos y la transferencia de la versión de compañero se ajustan a los valores del generador. Se refleja en las reglas de distribución pública. Los resultados de auditoría Windows existentes pasaron y los dos exámenes que cambiaron el espacio de nombre y la migración de la versión de producción individualmente para redimensionar el SHA-256 en el catálogo fueron rechazados. La distribución y la publicación oficial de URL no se realizó.

<a id="候補版のsdk対応範囲と移行台帳を照合"></a>
## El SDK de la versión candidata y el registro de transición.

En el alcance de SDK, se registraron trabajos de auditoría distribuida de Ubuntu y macOS, comités de fuentes, sistemas de procesamiento y operaciones de prueba. La política pública respondió a las pruebas de la versión candidata, la transición y la proyección inversa desde el 5.4, y el tiempo de lanzamiento. Se han superado 19 clasificaciones y 89 documentos fiables en el registro correspondiente y se han superado los límites de SDK de la revisión de distribución de Windows. La versión oficial de los estándares de este texto y la identificación de esquema se seguirán.

<a id="linuxとmacosの隔離配布監査が通過"></a>
## El control de distribución de Linux y MacOS se ha superado

En el lanzamiento de GitHub Actions 46231857910, los empleos de Ubuntu 24.04 y macOS 15 de la bb38ea5 fueron juntos exitosos. Corregido los ejemplos y pruebas que leyeron los resultados de la construcción del árbol de trabajo existente y comprobado el CLI, el esquema candidato y el movimiento de los activos de la canción de Node 22.13.1 y Python 3.13.9. Para VST3 nativo de Windows, vea los registros de auditoría de Windows anteriores. A continuación, se cumplen los límites de respuesta previstos para la publicación y los reglamentos de este texto y el registro de transición compatible.

<a id="linuxとmacosの配布監査経路を追加"></a>
## Añadir las rutas de auditoría de distribución para Linux y macOS

Además de Windows, GitHub Actions ha añadido la configuración de Ubuntu 24.04 y macOS 15 para poder reproducir las mismas auditorias de distribución. Node 22.13.1 y Python 3.13.9 para implementar el código original fijo y realizar la instalación de separación existente y evaluar los esquemas candidatos. Debido a que no se puede acceder al tiempo de lanzamiento no Windows en Windows local, la decisión se hace con el log de ejecución en el anfitrión.

<a id="候補版の共通往復検証を製品非依存の名称に整理"></a>
## La versión de la solicitud de verificación de viaje común se clasifica en el nombre de producto no dependiente.

Como el examen de retención de los candidatos y la OSTFP fue una verificación común con el uso de los ejemplos de DSP portátiles fija, el guión, la salida del examen y los nuevos informes de auditoría fueron cambiados de nombre como la verificación de viaje de los candidatos. Los campos y los pases de resultados de los informes existentes se pueden seguir leyendo en el verificador. La generación después de la modificación de nombre, los resultados únicos y las pruebas de OSTFP, las auditorias de distribución existentes y el alcance de SDK de respuesta se han superado. No se realizó la revisión completa de la distribución en el nuevo nombre.

<a id="隔離配布物で歌唱素材と候補スキーマを再検証"></a>
## Revertir el activo de la canción y el esquema candidato con distribuciones aisladas

Se recompiló 4f5af9b4e2a8c90a36174d5150900fbebfb9f255 desde cero en Windows x64 con Node.js 22.13.1 y Python 3.13.9. La prueba de la CLI excedió los 180 segundos predeterminados. Con un límite de 600 segundos se completó la auditoría. Pasaron las pruebas de referencias de canto e ida y vuelta de PCM con npm y wheel aislados, la CLI, VST3 y los 15 esquemas candidatos en la distribución pública. Se cotejaron los archivos y registros de sdk-distribution-TCLJdj y las identidades de 19 archivos de borrador y 16 candidatos con la cobertura del SDK. En esta ocasión no se auditaron otros sistemas.

<a id="候補ostfp素材移行修正後の全sdk回帰検証"></a>
## Candidato OSTFP Aset Revisión de todos los SDK después de la modificación

Reestableció el TypeScript en el limpo 6d07c3765a97d5c82077c360da16369abffeb5d4 de Windows y llevó a cabo tres archivos de prueba registrados en package.json conOSTF_TEST_PYTHON. Se han pasado 59 casos. El descubrimiento más único de Python ha pasado por 49 casos. A continuación, reconstruir las distribuciones más recientes y adaptar la compatibilidad con los esquemas candidatos desde la instalación de aislamiento.

<a id="sdk間の歌唱素材往復でpcm-wavのフレームを照合"></a>
## Actuación de la canción entre SDK en el viaje con un marco de PCM WAV

Actualizado el activo de vinculación clara que se une a la referencia de la canción a un activo de 48 kHz, monoral y 16 bits PCM WAV válido. En el viaje OSTFP de TypeScript, los candidatos de TypeScript, Python y TypeScript utilizaron la valla estándar de Python y la prueba PCM de TypeScript para comprobar el formato y el valor de muestra de dos cuadros. Los test de Windows se han realizado en ambos idiomas. El objeto es la recuperación de la voz de prueba y la reproducción en el mercado de DAW no se ha verificado.

<a id="候補ostfpの歌唱データをsdk間で往復"></a>
## Transmite los datos de la canción del candidato OSTFP entre SDK

Descargar el OSTFP candidato almacenado en un SDK de Windows TypeScript en un SDK de Python y verificar las referencias vocales y los activos vinculados explicitamente. Reeditar y almacenar el nombre de la canción en Python, y re-lead en el lado de TypeScript para combinar el nombre de la canción, el voces, el activo de vinculación expresa y los bajos originales de la anexión sin vinculación. Se realizó un test de objeto que especificó OSTF_TEST_PYTHON. Los registros de mercado y la decoración sonora no se han verificado.

<a id="候補移行で明示束縛したcore素材を解決"></a>
## Se trata de un activo de core que se encuentra vinculado con la transición de candidatos.

5.4.0 OSTFP, que incluye referencias de canción y los activos de prueba de sonido derivados, repitió el defecto que se convirtió en standalone-resource-unverified en la transición del proyecto al candidato. Ambos los SDK se han modificado para que el test core de transición entregue la vinculación clara del paquete verificado. Se realizó un test de tipo TypeScript y de ambos idiomas. Después de cambiar el nombre de la versión candidata y re-codiar, se puede obtener el activos de la vinculación. Los viajes entre la decoración de voz y los anfitriones independientes no se han verificado.

<a id="候補ostfpの歌唱参照と素材保持を再読込で確認"></a>
## La canción del candidato OSTFP y el mantenimiento de los activos se vuelven a leer.

5.4.0 OSTFP se trasladó a un candidato a través del proyecto 6.0 y cambió el nombre de la canción de Score y se reincorporó después de guardar. Reexaminó el contenido de lyrics y Voice, así como un bito completo de voice.txt con el mismo nombre sin vinculación. En Windows se realizó un test de objetos existentes de TypeScript y Python cada uno y ambos pasaron. A continuación, verifique los resultados de los viajes, incluidos los activos relacionados con la canción vinculados claramente, y los resultados de los archivos de los diferentes anfitriones.

<a id="歌唱参照とパッケージ素材の境界を明確化"></a>
## La referencia de la canción y los límites de los activos de paquete.

5.4.0 es compatible con lyricDocument, lyricVoice, vocalProfile y vocalPerformance. Describió las reglas de herencia que no se conectan en secreto con el ID Core y el pasaporte del activo en el proyecto 6.0, y agregó ejemplos para extraer y examinar los resultados de la OSTFP candidata a la guía de desarrolladores. A continuación, se conectan los ejemplos de almacenamiento y recopilación de esta combinación a la prueba correspondiente.

<a id="歌詞歌唱のローカル参照検査を公開"></a>
## La canción Lyrics, el examen de referencia local.

En TypeScript y Python, Core 5.4.0, 6.0.0-draft.1 y candidato 6.0.0 le permitieron ver las referencias vocales y vocales sin Tracks especiales. devolver el ID y el trabajo original. Se realizó un test de tipo TypeScript y de ambos idiomas. A continuación, vea las referencias de lyrics asset dentro del paquete y los límites de los datos de la canción externa.

<a id="製品固有のsdk統合を撤去"></a>
## Eliminar la integración SDK de producto

Eliminó las especificaciones de integración y guías dedicadas al estudio de los materiales públicos. Eliminó las diferencias de los ensayos de recepción dedicados, los controles de expansión de producto fija, la binaria de producto y la configuración privada. Mantenido el contrato de OSTF Tools común y la ruta VST3 anónima. Utilizando el npm y el VST3 anónimos en Windows, el check_installed_sdk_clis.mjs se completó con el código final 0. También se han registrado 89 registros de clasificación y fijo. Eliminó las entradas de prueba dedicadas a la demostración del producto de C++ y trasladó el vector común de los límites del marco a cualquier argumento 4. No se realizó el test de C++. A continuación, vamos a ver la referencia de la canción común.

<a id="2026-11-29--製品非依存の配布監査で共通提案apiを検証"></a>
## 2026-11-29 — Revisión de distribución no dependiente del producto para verificar las propuestas comunes API

Es limpio. `618cdf9a035ec30fdd777e905f7279ed627a424c` Se reconstruyó en Windows x64 con Node.js 22.13.1 y Python 3.11.9. Las exigencias de extensiones que generan el npm y la API de ruedas de aislamiento coincidieron completamente, y VST3 independiente respondió. Se han cumplido con las propuestas de velocity tradicionales, se han rechazado operaciones no respondientes, se han aprobado 15 esquemas CLI, SQLite, Render y publicidad candidata.`sdk-distribution-rU8olV` La distribución y el log. A continuación, se seguirán las otras características comunes de la norma y la verificación en un entorno no Windows.

<a id="2026-11-29--共通提案要求を配布試験に接続"></a>
## 2026-11-29 — Conectar la solicitud de propuesta común a la prueba de distribución.

En el test de distribución independiente de VST3, la velocity y las exigencias de operación de extensión se instalaron para generar de TypeScript SDK. Si Python Wheel también se especifica, generar, analizar y comprobar que los bajos que se envían coinciden con la misma expansión. Se realizó el examen de escritura y la revisión. A continuación, se lleva a cabo un auditorio de distribución limpio utilizando el módulo de prueba.

<a id="2026-11-29--両sdkで共通提案要求を組み立てる"></a>
## 2026-11-29 — En ambos casos, los SDK han presentado propuestas conjuntas.

En TypeScript y Python, se creó una solicitud de sugerencia común a partir de los objetos negociados y las operaciones, y se añadió un API para examinar cuatro campos en la parte receptora. Mantener la operación de JSON inherente en el bit original y rechazar las operaciones no acordadas, las inconsistencias de los objetos, el tamaño excesivo, la clave adicional y la clave de repetición. Se han realizado 14 pruebas de TypeScript y 12 pruebas de Python. Los requisitos generados por ambos SDK coincidieron completamente, y Windows VST3 independiente devolvió la propuesta de operaciones de extensión no registradas. La verificación de entrada de procesamiento y operación de productos específicos se coloca en el lado de la llamada.

<a id="2026-11-29--sdkの公開面と配布検証から製品依存を除去"></a>
## 2026-11-29 — Eliminar la dependencia del producto de la parte pública y la verificación de distribución de SDK

Se ha visto el uso de TypeScript, Python y C++. No se ha confirmado ninguna función pública con el nombre de Studio ni la implementación de Core que fija el espacio de nombre de Studio. La extensión de la producción de API se mantiene para que la parte de la llamada especifique cualquier espacio de nombre y versión. El examen de referencia API y compartido eliminó el espacio de nombre de Studio y cambió la verificación de tablas de SDK en una auditoría de distribución sin producto real. La auditoría de los productos se mantiene como un registro integrado. Se han ido a través de 13 tipes, 11 Python, registros de distribución sin binarios de producto y registros de distribución de cualquier producto existentes.

En el experimento C++ de transferencia de propuestas comunes, se mantiene la IID de cada propuesta existente. Construyó una herramienta de prueba independiente de Windows y obtuvo las propuestas de velocity tradicionales con el mismo IID común y las operaciones de extensión de prueba no registradas, confirmando la negativa a las operaciones no compatibles. El examen de CLI de distribución aislada ha sido aprobado. La interoperabilidad de los transportes comunes por parte de los productos reales no se ha verificado.

<a id="2026-11-29--汎用sdkの開発方針と拡張交渉を確認"></a>
## 2026-11-29 — Confirmar las políticas de desarrollo y negociaciones de expansión del SDK

AGENTS.md y el plan de desarrollo reflejaron la prioridad del uso objetivo de SDK, las operaciones versátiles derivadas de Studio, la separación del procesamiento de productos y las condiciones de lanzamiento inicial. La actual prueba de sugerencias, la edición limitada y el almacenamiento se separan del algoritmo de selección de productos, y la dependencia de los módulos de Windows y los preceptos estándar está en cualquier prueba de distribución. La ruta propuesta existente de VST3 se describió en el proyecto de política para agregar transporte común para utilizar IID operativo. Sin registrar las operaciones en el Core, las operaciones de extensión, funcionalidad obligatoria y operaciones que solo una parte ofrece se han convertido en un vector común. Se utilizaron 13 tipos de tipografía y 11 Python. A continuación, mantendrá las operaciones existentes y prueba el transporte común, y la implementación de SDK de todo el estándar también se paraliza.

<a id="2026-11-29--studio本体で外部sdk作成の候補を開く"></a>
## 2026-11-29 — Se abre el candidato para crear un SDK externo en la consola de estudio

Estudio de Windows (SHA-256 `be74c79e3c4f655c8206dcc79170a09c0dcb37483e0def933b3145f3e6337b2d`En el caso de los candidatos que generan SDK aislados solo 6,0 y los candidatos que cambiaron el nombre de la canción en OSTFP, SDK, se pasó el examen de inicio para abrir OSTFP. Candidato tras cambio ZIP (SHA-256 `29f7c9b722853c030e39198424cb33e56c7735ec17e0aba6205dd7240ce490c7`Se han mantenido dos activos y un historial, y los trabajos posteriores que se abrieron en el estudio coincidieron. También se realizó el examen de línea de tiempo 5.4. La edición de los candidatos por parte del Centro de Estudios no ha sido verificada.

<a id="2026-11-29--studio実製品3種を同じ配布監査で検証"></a>
## 2026-11-29 — Estudios de 3 productos reales de la misma distribución de auditoría

En la primera revisión, el edificio paralelo actualizó Notes de estudio Split y detuvo y detuvo las inconsistencias de los hashes de entrada. En el caso de los trabajadores que no están dispuestos a distribuir, se establece un binario y se limpia. `f1da73fa06e4c06fe2461918ae0e55c22b456084` Y se ejecutó de nuevo.`sdk-distribution-I3XtxU` Recuperar el estado de Scale Editor, el movimiento de la lengua extranjera de Velocity Shaper, el almacenamiento, la re-crutación y la competición de Notes Split, y unir 15 esquemas públicos y distribuciones con comandos separados. También se registró el hash de los 3 módulos del producto real en la gama de respuesta de SDK. El estudio también ha pasado el examen de lectura de resumen existente y el examen de recorrido de disco de un solo core y OSTFP 1.4 de Notes Split. El almacenamiento de la redacción de los candidatos del Centro de Studio y el intercambio de DAW de terceros no se han verificado.

<a id="2026-11-29--studio製note-splitの提案を確定再読込undo"></a>
## 2026-11-29 — Recuerda y revisa las propuestas de Notes Split de Studio

Distribución de la auditoría CLI. `OSTF_STUDIO_NOTE_SPLIT_MODULE` Se añadió. El flujo independiente de Windows ha obtenido dos notas y cuatro pronósticos de los productos reales, para guardar los OSTFP de los candidatos 5.4 y 6.0 en un SDK de TypeScript y Python aislado y re-codificarse entre sí. El candidato se unió con los bajos de puntuación, la posición y la velocidad de las notas, las notas no seleccionadas, rechazó las elecciones y las competiciones antiguas en SQLite para mantener un proyecto distinto y confirmó la total coherencia del ZIP original en la reconectación después de Undo. Los viajes a través de la Fundación Studio y la DAW de terceros no se han verificado. A continuación, agregaremos los exámenes de los módulos de producto real 3 en una audiencia de distribución limpia.

<a id="2026-11-29--note-splitterの確定競合undoを独立ホストで検証"></a>
## 2026-11-29 — Note Splitter confirma, compite y verifica Undo con host independiente

La propuesta de división del examen VST3 obtenida desde el IID público se examinó para la modificación de la elección y el ID de reserva de anfitrión. Salvo con condiciones el candidato OSTFP en el API de punto de verificación SQLite existente y rechazó la reutilización de las opciones antiguas y competitivas basadas en la misma modificación. Manteniendo el espacio de nombre de un proyecto diferente, cerrar y reabrir SQLite después de Undo para comprobar la total conformidad con el ZIP original. Las rutas de almacenamiento de Undo de los productos DAW y Studio no se han verificado.

Modulo de Windows existente de Studio Notes Split (SHA-256 `9530fdfe4e641b62ecec5c7be6857edcd66fa45eb03223f7828ea694eb59dabd`Se encontró en un proceso independiente. Dos notas y cuatro pronósticos de la propuesta pública pasaron el examen de SDK de ambos idiomas. A continuación, esta propuesta de producto también pasa a la prueba de confirmación, reapertura y Undo del candidato OSTFP.

<a id="2026-11-29--公開vst3のnote-splitter提案をostfpに保存"></a>
## 2026-11-29 — Salva la propuesta de notas de VST3 en OSTFP

Los propuestos de división obtenidos por Windows Prolov independiente en el IID público de la prueba VST3 se guardaron en los OSTFP de candidatos 5.4 y 6.0 en un SDK de TypeScript y Python aislado. En la reciprocidad de re-codificación, los bites completos de los puntuaciones coincidieron, notas ID, tiempo y velocidad después de la división, notas de propuestas vacías y notas no seleccionadas mantenidos, y el estado de plug-in del candidato OSTFP mantenido. A continuación, la confirmación de las propuestas públicas se llevará a cabo en el recorrido que conecta la modificación de los huéspedes y Undo, y la verificación en los módulos de producto real.

<a id="2026-11-29--note-splitterの公開vst3試作iid"></a>
## 2026-11-29 — Noticias de la prueba VST3 de Split

En el estudio se ha comenzado a utilizar la prueba de las propuestas de división de notas por SDK. `split-notes` A continuación se añade el test de VST3. Implementó la interfaz pública de C++ y el asistente de host, y construyó una prueba de Windows VST3 y un flujo independiente. Las clases VST3 habituales fueron excluidas, y las propuestas obtenidas de la herramienta de prueba coincidieron con el vector común en los parcheres existentes de TypeScript y Python SDK. La adopción de los productos reales y la confirmación de la redacción y la conservación por las propuestas obtenidas por el IID público no se han verificado.

<a id="2026-11-29--lf版規範文書を含む配布監査完走"></a>
## 2026-11-29 — El control de distribución, incluido el documento de la versión LF está terminado.

Windows x64 Node.js 22.13.1 y Python 3.11.9 `7baff02fd942b84adc5520a5c1b823915ba812f0` De nuevo se realizó la revisión de distribución.`sdk-distribution-2GGbqT` La verificación de los esquemas npm, wheel, CLI, SQLite y Render ha sido aprobada y se han conformado con 15 esquemas candidatos públicos y 6 archivos de fuente estándar. La fuente de reglas que se ha incorporado está totalmente de acuerdo con el comité de generación Git blob. Las herramientas de OSTF que se utilizan para este ejercicio son las entradas de prueba.

<a id="2026-11-29--規範文書付き配布監査と改行の再現性"></a>
## 2026-11-29 — Revisión de los documentos normales y revisión de las modificaciones.

Es limpio. `6a2a6ab433fd6bdce2c9680786113c8264127a3d` En Windows x64 se utilizó Node.js 24.19.0 y Python 3.13.9. `sdk-distribution-TeARVU` La auditoría ha terminado. La restauración de la configuración de Scale Editor de los productos reales, el viaje alienígena de Velocity Shaper, la compilación de 15 esquemas públicos y la fusión de hash de la fuente de estándares similares han pasado. Luego se eliminó la diferencia derivada de la CRLF del árbol de trabajo y se distribuyó la fuente estándar en LF. Los seis archivos reproducidos coincidieron completamente con el mismo archivo de la comisión y 15 esquemas fueron compilados. La revisión de la distribución de unidad después de la modificación y el entorno fuera de Windows no se realizan.

<a id="2026-11-29--公開候補の規範文書を配布目録に束縛"></a>
## 2026-11-29 — Los documentos de los candidatos están vinculados a la lista de distribución.

En la versión de catálogo 2, se registraron los documentos de la norma de candidato 4, el registro de transición y las licencias CC0 en el paso relativo original, para que pudiera coincidir con la longitud y SHA-256 . Se confirmó la compilación offline de los esquemas, la verificación de los antiguos catálogos, la eliminación de la lista de documentos candidatos y el rechazo a la modificación de la misma longitud. A continuación, con un nuevo catálogo, se reexerce la auditoría de distribución y se procederá a la confirmación de los documentos necesarios para la publicación oficial.

<a id="2026-11-29--公開候補目録に版結合と継承元zipを固定"></a>
## 2026-11-29 — La lista de los candidatos está fijada con el ZIP y la unión de la versión.

Se añadió a la clasificación pública una combinación de Core, Manifest Score y una versión fija de ZIP 5.4 y su longitud SHA-256 . Los datos de identificación de todos los 16 miembros reproducidos fueron revisados y coincidieron con el JVPL03, y los esquemas 15 fueron compilados offline. Se rechazó la entrada de contraste que cambió la versión de catálogo, la unión de las versiones de los escores y el heredero ZIP Hash. También se ha comprobado el registro antiguo. A continuación, se seguirán los documentos candidatos que pueden rastrear las versiones del documento estándar y la verificación de la distribución fuera de Windows.

<a id="2026-11-29--公開配置コンパイル込みの低バージョン配布監査"></a>
## 2026-11-29 — Revisión de distribución de versión baja de compilación pública.

Node.js 22.13.1 y Python 3.11.9 en Windows x64, limpio `cd696ceebc773ad7d8ce96bc683c0132bb35a7c2` De nuevo se realizó la revisión de distribución.`sdk-distribution-JVPL03` Tras el examen de conformidad de los candidatos y los proyectos de npm, wheel, CLI, SQLite, Render, la colocación pública CLI informó de 15 compilaciones de esquemas. Se ha reincorporado la información de identificación de los esquemas de log distribuidos con otro comando. En la Carta de Desarrollo se añadieron las versiones de los candidatos, las prioridades de los estándares, los registros de transición y el rango de verificación. A continuación, fijar la versión del candidato y el texto de los estándares en el catálogo de distribución y continuar con la verificación de la distribución fuera de Windows.

<a id="2026-11-29--nodejs-22で公開配置の単独コンパイルを確実に実行"></a>
## 2026-11-29 — Con Node.js 22 se puede realizar una compilación individual de la configuración pública.

En Node.js 22.13.1 `import.meta.main` Debido a que no se ha definido, la presentación pública de la revisión anterior CLI terminó sin realizar compilaciones solas. Se modificó el punto de entrada y se aseguró que la auditoría de distribución confirmó que el CLI reportó el número de compilaciones. La última vez `Xfoc5I` La configuración pública se compiló en línea desde Node.js 22.13.1 y 24.19.0 en el CLI después de la modificación, confirmando los esquemas 15 en ambos. En Node.js 22.13.1 también se confirmó que el argumento falleció por falta de argumento.

<a id="2026-11-29--nodejs-22とpython-311で配布監査完走"></a>
## 2026-11-29 — Node.js 22 y Python 3.11 se han lanzado

Es limpio. `bf737d5220d30da5c7d584f70be34ed566f9e433` Desde Windows x64 Node.js 22.13.1 y Python 3.11.9 reconstruir la npm y la rueda, y se completó la revisión de CLI, las entradas de prueba de OSTF Tools, SQLite, Render, el diseño y los esquemas candidatos.`sdk-distribution-Xfoc5I` Se ha hecho la distribución de los hash y los logos. Se han realizado 48 pruebas de Python que utilizan la nueva rueda y una serie de 19.074 vectores de NFC, NFD y Unicode 15.0. En este auditoría de distribución no se ejecuta el nativo VST3. A continuación, la verificación de la distribución fuera de Windows y la verificación de la versión oficial de los estándares.

<a id="2026-11-29--python-311でunicode-15のzipパスを検査"></a>
## 2026-11-29 — Python 3.11 y Unicode 15 para el paso ZIP

La revisión se detuvo después de pasar por el Proyecto Render, y Python 3.11 se detuvo con la entrada de nombre no ASCII de la revisión del esquema de proyecto debido a que está integrado en Unicode 14. Complementó la clase de conexión de 10 caracteres añadida en Unicode 15 para mantener el impacto de las letras de la bandera UTF-8 y NFC. En Python 3.11.9 se realizó una prueba de regreso y se combinó con la clave de normalización y comparación de Python 3.13.9 con las entradas de 3,004. Luego, se crea la rueda después de la modificación y se vuelve a ejecutar toda la revisión de distribución.

<a id="2026-11-29--配布監査のrender試験からソースローダー依存を除去"></a>
## 2026-11-29 — Eliminar la dependencia de la carga de fuente del examen Render de auditoría de distribución

En Node.js 22.13.1 y Python 3.11.9 se reconstruyó la rueda npm, y los trabajos de CLI, edición de herramientas y SQLite pasaron. Debido a que el test de Render inició y detuvo el cargador de fuentes para Node.js 24, la revisión de distribución se modificó para descargar directamente el JavaScript instalado por separado. El examen de Render después de la modificación pasó en el mismo horario de carrera. A continuación, reanudará toda la audiencia de distribución con un comité limpio.

<a id="2026-11-29--windows-x64で最低版に近い配布実行を検証"></a>
## 2026-11-29 — Verificar la distribución en Windows x64 cerca de la versión más baja.

La combinación de Node.js 22.13.1 y Python 3.11.9 también concluyó el examen CLI en ambos idiomas. Se ha comprobado la redundancia de velocity y la recopilación de Notes Splitter.

El Node.js ha obtenido los nombres oficiales 22.0.0 y 22.13.1 para ser compatible con el SHA-256 distribuido, y también se ha desarrollado la distribución integrada de Python 3.11.9. Utilizando el npm de la evaluación existente, se completó el examen CLI de Validator Converter, diagnóstico de referencia del candidato, almacenamiento, transferencia y restauración en Node.js 22.0.0. Instalar la rueda existente en Python 3.11.9 fuera de línea y intercambiar puntos de verificación con Node.js 22.13.1, se ha pasado una recuperación de la pérdida de rescate, transferencia SQLite, competencia y rescate de respuesta. El examen se realizó con la distribución existente. En cada entorno se mantendrán los ensayos de reconstrucción y distribución fuera de Windows.

<a id="2026-11-29--ランタイム条件とsqliteの追加実測"></a>
## 2026-11-29 — Condiciones de tiempo de lanzamiento y pruebas adicionales de SQLite

En el examen de la contabilidad de conformidad, las versiones de SDK y las condiciones de tiempo de lanzamiento se ajustaron a las definiciones de paquetes de npm y Python. En Node.js 22 se añaden las condiciones para utilizar los adaptadores SQLite en el inicio estándar a la referencia API. En Node.js 24.22.3 y Python 3.13.9 se reexecutó el test de puntos de verificación de los distribuidores de separación existentes, y pasó la recuperación de la pérdida de rescate de repetición totalmente coherente, SQLite transferencia, competencia y almacenamiento. Node.js 22 y Python 3.11 se han convertido en un sistema de control.

<a id="2026-11-29--sdk対応範囲と配布監査を直接照合"></a>
## 2026-11-29 — El control de SDK y el control de distribución.

El resultado de la verificación. `--scope sdk/SCOPE.json` Se añadió. El existente. `sdk-distribution-OJG6jU` En cambio, los registros de los comités de fuentes, los tiempos de lanzamiento, los esquemas públicos de candidatos y las pruebas de los productos reales de Studio. En los exámenes de contraste, se rechazó la discrepancia entre el Runtime, la versión del candidato Manifest y el Comité de Fuente. A continuación, la combinación verificada se descargará en el entorno de respuesta y el alcance de operación de la versión oficial.

<a id="2026-11-29--sdkの機械可読な対応範囲を候補版に照合"></a>
## 2026-11-29 — La versión de SDK se puede ver con la versión de la máquina.

`sdk/SCOPE.json` En Windows x64 se ha registrado el rendimiento de la instalación de edificación y aislamiento, el tiempo de lanzamiento verificado, la combinación de la versión Core 6.0.0 y Manifest 2.0.0, las operaciones objeto de verificación del candidato. En el examen de la contabilidad de conformidad, se ajusta a la versión registrada de la contabilidad de transferencia y a la versión de la SDK de TypeScript con la definición del paquete. La emisión de los estándares oficiales, la declaración de respuesta de SDK y otros entornos se seguirán verificando individualmente.

<a id="2026-11-29--実製品を含む配布一式の監査"></a>
## 2026-11-29 — Revisión de la distribución, incluido el producto real.

`07fa1f02f57e9d8cfd59c7a84dc422766d3949ca` En un árbol de trabajo limpio. `sdk-distribution-OJG6jU` La auditoría ha terminado. La recuperación de configuraciones no estándar de Scale Editor y la reciprocidad de los candidatos de Velocity Shaper OSTFP pasaron por el npm y la rueda aislada. En un comando distinto, se incorporó el logotipo CLI, los distribuidores, los diseños y los esquemas de candidatos, el logotipo de los exámenes de candidatos y la información de identificación de las entradas para el estudio. En los ensayos de contraste de datos sintéticos se negó la modificación del registro de la misma longitud y la falta de registros de producto real. A continuación, la versión oficial de los estándares de este texto, el identificador de la versión y las operaciones que SDK demuestra su respuesta se ajustan con la prueba confirmada.

<a id="2026-11-29--配布cliログとネイティブ試験入力の識別"></a>
## 2026-11-29 — Distribución del logotipo CLI y la identificación de las entradas del examen nativo

La audiencia de distribución se instaló para salvar el log de CLI y su hash. Si se lleva a cabo un ensayo arbitrario de VST3, el módulo de ensayo y el módulo de producto real se ajusta antes de ejecutar el hash. El verificador de resultados responde al log y el papel de las entradas de ensayo especificadas. Verificar el nodo y la configuración existente. `sdk-distribution-jB3RIO` La verificación ha pasado. A continuación, el nuevo resultado de la auditoría combina los logos de producto reales y la información de identificación.

<a id="2026-11-29--実製品の非既定設定を復元"></a>
## 2026-11-29 — Recuperar la configuración no estándar del producto real.

En el estudio, Scale Editor de la versión Windows Synth cambió la anchura de ventanas del estado de componente estándar obtenido de 1120 a 1320. El producto real aceptó la configuración y guardó el estado de salida de nuevo en OSTFP y reaplicó el candidato de OSTFP desde un proceso distinto que se re-codió. Las configuraciones reincorporadas coincidieron con los bajos de almacenamiento originales y las propuestas públicas para el código también coincidieron. El estado del controlador, otras configuraciones y la restauración de la configuración por parte del producto DAW no se han verificado.

<a id="2026-11-29--scale-editorの実製品コンポーネント状態を再適用"></a>
## 2026-11-29 — Reaplicar el estado de componente del producto real en Scale Editor

Windows para la verificación. `--capture-state` Se añadió. Clases designadas. `IComponent::getState` Se obtuvo en un máximo de 65,536 bits y se utilizó el estado estándar obtenido por el Editor de escala de estudio para la vinculación de activos de los candidatos 5.4 y 6.0 de OSTFP. El candidato de la OSTFP se reinserció a la misma clase de un proceso diferente. `setState` En el caso de que se presentara la propuesta, se acordó la propuesta pública para el mismo código que recibió. En ambos idiomas, SDK también confirmó la coherencia entre los documentos de producción y el activo de estado. No se verifican las configuraciones fuera del valor estándar, el estado del lado del controlador y la recuperación en el producto DAW. A continuación, veremos la restauración de las configuraciones que se pueden distinguir entre el valor estándar y el valor.

<a id="2026-11-29--scale-editor構成を伴うostfpの編集保存"></a>
## 2026-11-29 — Salva la edición de OSTFP con la configuración de Scale Editor

La propuesta de producto real obtenida con el conocido IID del editor Scale de Windows Synth se confirmó con un SDK aislado de ambos idiomas para los candidatos OSTFP 5.4 y 6.0 con la Sesión de Producción. Después de la recopilación, los resultados, los documentos de producción, los bajos de estado vinculados se unen, las herramientas y el orden de la fuente sonora, los bipas, la política de tiempo inutilizable, la renuncia a la competencia y la Undo se confirmaron. El estado de la composición utilizó una columna de bytes ininterrumpida para el control de mantenimiento. A continuación, en el estado obtenido de los productos reales, se verifiquen las propuestas públicas para la restauración de configuración y después de la restauración a instantes diferentes.

<a id="2026-11-29--実製品scale提案を両言語の隔離sdkで比較"></a>
## 2026-11-29 — Comparación de la propuesta Scale de producto real con el SDK aislado de ambos idiomas

Se ha ampliado la prueba de cualquier producto de estudio de CLI instalado. La misma propuesta de escala obtenida de los productos reales se configure en el OSTFP de candidatos fija 5.4 y 6.0 en el separado TypeScript y Python. Los dos SDK re-codificados confirmaron que los puntos coincidieron en unidades de bajos, rechazaron la competencia y restauraron completamente el ZIP original en Undo. Los resultados están en adelante. `sdk-distribution-jB3RIO` Reutilizaron el uso. A continuación, el candidato OSTFP, que incluye la configuración de Production Session en Scale Editor, coincide tanto con los resultados establecidos como con las configuraciones de herramientas. Estudio `467a6cc064dca7b0689eb607cf27f28e86b9e7f9` Para que los candidatos de 6.0 utilizen una muestra de resumen dedicada a la lectura, el estudio y la prueba del producto real de almacenamiento y re-lead de DAW de terceros requieren un edificio de adaptación.

<a id="2026-11-29--配布一式の再検証とstudio製scale-editorの公開契約"></a>
## 2026-11-29 — Revisión de la distribución y el contrato público del Editor Scale de estudio

`3b02c192b2e4a087a66a5828381ad76022abfd74` En el árbol de trabajo limpio, se revertió el npm y la rueda aislada utilizando TypeScript 5.9.3 y Python 3.13.9. La primera vez que se instalaron, el proyecto CLI terminó en 180 segundos y la prueba de nuevo, cambiando el límite superior del subproyecto a 600 segundos, fue exitosa.`sdk-distribution-jB3RIO/verification.json` Y la información de identificación de las entregas, esquemas, logos de candidatos y entradas de examen para el estudio. También se confirmó el intercambio de idiomas con puntos de verificación fija de 0.7 y la recuperación de la pérdida de SQLite, la competencia y la respuesta.

En una segunda ejecución que utilizó la misma distribución aislada, descubrieron en el host la versión de Windows Synth del Editor Scale de estudio con un ID público y establecieron las sugerencias para el código creado por el host en el SDK TypeScript. Los candidatos 5.4 y 6.0 confirmaron la coherencia de los bajos de los bajos que se reincorporaron a partir de un solo puntuación y OSTFP, el rechazo de la edición anterior y la recuperación original de ZIP por parte de Undo. El estudio `tools/check_scale_sdk.py` Sin embargo, el mismo módulo de producto fue probado en Python Reference Host, y la propuesta, verificación, re-lead y recuperación original de Core 5.4 / OSTFP 1.4 pasó. El módulo SHA-256 `79db8c4e6827157423d0dc18a5fb16ff7803ec2759897e18f48bfd3d3dcf85e3`y Recuperar reciprocamente y restaurar la configuración de las herramientas de la aplicación Studio y la DAW de terceros no se ha verificado. A continuación, comparamos las mismas sugerencias de producto con el OSTFP candidato en la distribución aislada de Python.

<a id="2026-11-29--distributed-sessionのホスト適合条件を明文化"></a>
## 2026-11-29 — Distributed Session, la organización de la Sesión Distribuida.

En este artículo de conformidad se comparte el historial independiente, la permanencia, la certificación, el reloj y la entrega, y se describe el ID de autorización y el ancar del reloj que se otorga al anfitrión y las condiciones de verificación de la sincronización y la certificación real. Añadió la reapertura y la reenviada en caso de que los resultados de almacenamiento no sean conocidos en la referencia API. Se han realizado 19 series de registros de conformidad y 89 miembros fiables. El código de ejecución no ha cambiado. A continuación, se encuentran las restantes condiciones de los límites de productos y las condiciones de emisión de los SDK de estándares y distribución.

<a id="2026-11-29--sqlite保存応答喪失後の固定07復旧"></a>
## 2026-11-29 — Recuperación de respuestas de SQLite 0.7 fijo después de la pérdida

Simula la situación de la pérdida de respuestas de almacenamiento y re-codificación inmediata inmediatamente después de la inscripción de eventos en SQLite en los dos tipos de distribución de TypeScript y Python, SDK `unknown` Confirmó que lo devolvió. Abriendo el DB en el SDK de la otra parte y enviando el mismo evento de nuevo, se trató como un reenvio para mantener el estado de confirmación de la modificación 2 y la línea de bajas del vector común. Se realizó el examen de distribución y la revisión de los registros. No se ha verificado la restauración dentro del producto y la interrupción de la operación.

<a id="2026-11-29--sqliteチェックポイントの異言語プロセス間競合"></a>
## 2026-11-29 — Concurso entre los procesos transnacionales de los puntos de verificación de SQLite

Se conectó el TypeScript y Python SDK de distribución separada a la misma SQLite DB desde un proceso distinto, y ambos competieron con el mismo candidato de almacenamiento después de leer la modificación 1. Sólo uno de ellos logró la victoria y el rival regresó. La modificación final fue de 2 y el bit de almacenamiento coincidió con el registro confirmado. Se realizó el examen de distribución en su conjunto. Los huéspedes de productos, la recuperación en caso de incidente, el tiempo de sincronización del reloj y la entrega de comunicaciones son objeto de otra verificación.

<a id="2026-11-29--配布sdk間でsqliteの固定07チェックポイントを再開"></a>
## 2026-11-29 — Redireccionar los puntos de verificación fija de SQLite 0.7 entre SDK distribuidos

Preparado para SQLite DB con un SDK de distribución aislada, guardó el estado fijo 0.7, cerró la conexión y abrió el mismo DB en Python SDK y confirmó el evento. Reabierto con TypeScript, se ha confirmado la total conformidad con el vector común, la renuncia a la actualización por la antigua modificación de almacenamiento, la modificación en el momento de la reenviada y la conservación de las líneas de bajos. Se realizó el examen de distribución y el examen de conformidad. Esta vez se utilizó con una conexión de seguimiento a la misma DB local, y no se ha verificado la resistencia al alojamiento del producto, la certificación, el reloj de sincronización, la entrega de red y el acceso simultáneo.

<a id="2026-11-29--固定07チェックポイントの配布sdk間交換"></a>
## 2026-11-29 — Intercambio entre SDK de 0.7 puntos de verificación fija

En ambos SDK instalados aislados, leyeron los puntos de verificación de preparación almacenados entre sí y fijaron el mismo evento 0.7 fijo. Los registros de preparación de 1.748 bits y los registros de confirmación de 2.312 bits coincidieron con el vector común, asegurando que los registros de confirmación de Python se re-codaron y se reenviaron en TypeScript y no se escribieron adicionales. La prueba se incluye en la revisión de distribución. Se han realizado los ensayos adicionales y las pruebas de contabilidad, y no se ha realizado la reexecución de toda la revisión de distribución adicional. A continuación, se ajusta la ruta de almacenamiento real de los huéspedes y el rango de adecuación del reloj y la comunicación.

<a id="2026-11-29--固定07の独立履歴と共通チェックポイントを検証"></a>
## 2026-11-29 — Verificar el historial independiente de 0.7 fija y los puntos de verificación comunes

En el SDK de distribución aislada de TypeScript y Python, se introdujo un documento preparado fija de 0.7 y una API de historial independiente de cuatro eventos. El mismo estado de detención, modificación 4 y final Visit fue lanzado, no aceptó repetidamente el reenvio de los mismos bajos y rechazó la historia que se rompió en orden. Se ha realizado un proceso completo de presentación y documentación preparada. Además de la revisión del esquema del proyecto, se realizó cada uno de los testes de fuente de retención y rechazo de daños de puntos de control comunes en ambos SDK. El siguiente es el examen de intercambio directo de puntos de verificación de almacenamiento entre los SDK distribuidos.

<a id="2026-11-29--固定distributed-session-07のイベント保全"></a>
## 2026-11-29 — Distribuida Sesión 0.7 de eventos.

Los cuatro tipos de inicio, cambio de porcentaje, cambio de visado y interrupción que se re-emitiron a 0.7 fixos fueron incluidos en el ZIP de prueba de distribución 5.4 cada uno. El sistema de control de los diseños de TypeScript y Python SDK, con cuatro pruebas previas. `draft-companion-unsupported` De vuelta, se confirmó que los extractos para la revisión conservan el bit completo de los documentos de eventos y cada ZIP. Los registros y las transferencias de estado que se han registrado y guardado están fuera de este rango de verificación. A continuación, se incluye el examen de ciclo de vida independiente de la gama de distribución y la versión fija en el registro de conformidad.

<a id="2026-11-29--固定distributed-session-07の変換拒否と原本保全"></a>
## 2026-11-29 — Distribuida Sesión 0.7 de conversión y retención original.

Los documentos preparados de 0.7 fixos que se proyectaron claramente a 5.4 de los candidatos se examinaron con un SDK de TypeScript y Python instalado aisladamente. 5.4 La transición de la propuesta a la propuesta `draft-companion-unsupported` Y devolver el paso del documento, y Writer rechaza la conversión. El extracto para la revisión mantiene el bit completo del documento y el ZIP original, y se negó con la designación de que el límite superior sea inferior a un bit. La audiencia de los candidatos a la esquema ha pasado por completo. A continuación, verás los caminos y el rango de respuesta que conservan separadamente la serie de eventos en curso de 0.7 fija.

<a id="2026-11-29--役割別の変換診断と配布試験を対応付け"></a>
## 2026-11-29 — Se trata de un estudio de transformación y distribución.

El libro de la adecuación. `companionDiagnosticEvidence` Se registró el diagnóstico confirmado con un examen previo de 5.4 fijo y una proyección inversa de 5.4 del candidato. Reexecutar la revisión del esquema de candidatos con el TypeScript y Python SDK instalado aisladamente para comprobar por qué y los pases de cada miembro impiden la proyección reversa de la Generación, Reproducibilidad y Sesión Preparada. Los documentos fija 0.7 no se diagnostican de acuerdo con el proyecto, quedarán los exámenes de distribución dedicados a la función. A continuación, se confirma el rechazo de conversión de 0.7 fijo y la conservación del historial.

<a id="2026-11-29--付属文書の変換診断とrust証拠診断の整合"></a>
## 2026-11-29 — La integración de la Diagnóstico de Conversión del Documento Añadido y la Diagnóstico de pruebas de Rust

En el contrato de transición se describió la razón de otra interrupción de conversión y el diagnóstico de Writer. El candidato de Rust, Package Evidence, distingue las inconsistencias entre la falsificación estructural y el Manifest real, lo que hace que el último `SDK.STALE_ARTIFACT` Y lo hará. En Windows Rust 1.85.1 se han realizado 18 ensayos de integración compartidos, incluidos una prueba de evidencia válida y antigua. El API de conversión de TypeScript y Python no ha sido modificado. A continuación, la prueba de distribución que corresponde a la versión/diagnóstico se vincula con el registro.

<a id="2026-11-29--60候補のアクティブ付属文書を継承規則に対応付け"></a>
## 2026-11-29 — 6.0 Documentos de anexo activos de los candidatos para cumplir con las reglas de herencia

El Manifiesto ha listado seis roles individualmente y ha presentado una serie de 5.4 fijas, la versión familiar del candidato, las condiciones de reincorporamiento y el mantenimiento de la historia. Con la herramienta de registro de conformidad, el papel y la versión de la tabla se conectan con el registro de transferencia. Se han realizado 19 series, 89 miembros fijos, 19 archivos de bandas de proyecto y 65 pruebas de referencias entre archivos. Como el código y los valores del esquema de SDK no han cambiado, el examen de distribución se refiere a las pruebas existentes. Siguiente es el tabla de respuesta de la diferencia de la transformación y el diagnóstico.

<a id="2026-11-29--60候補の規範適用順を明文化"></a>
## 2026-11-29 — 6.0 Reglas de aplicación de los candidatos.

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` Se añadió el procedimiento de selección de los estándares de la unión de versión, la prioridad de las diferencias de 5.4 y candidato, la diferencia de proyecto retirado, la estructura y el significado de la unión, la reinición de la unión en la conversión, el tratamiento de la dependencia de la URL del candidato y el paquete. D6-106 se actualizó para la decisión de empleo para el desarrollo. Se han realizado 19 pruebas de conformidad y 89 pruebas de diferencias de los miembros fijos. No se realizó la prueba SDK distribuida por el cambio de documentos. A continuación, la versión activa de cada documento anexo y las condiciones de herencia se ajustan a una tabla.

<a id="2026-11-29--typescriptpythonの隔離配布監査を再実行"></a>
## 2026-11-29 — Reinicia el control de distribución de TypeScript y Python.

Es limpio. `cab2ce2` Se utilizó Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 y setuptools 77.0.3 La producción y la instalación de la rueda npm local, el CLI de ambos SDK, la ficción JSON de OSTF Tools, la transición y la recuperación, el proyecto 18 y los esquemas de 15 candidatos, la planificación pública y el control de recepción de estudio han pasado. Los registros de auditoría `artifacts/sdk-distribution-dkUdZW/verification.json`y Los viajes con la versión de producto Studio y la DAW de terceros no están incluidos en esta reexecución. A continuación, se determinará la adopción de este artículo de normas y el ámbito de verificación de las operaciones que se declaren oficialmente.

<a id="2026-11-29--候補スキーマ再監査とrust適合性台帳"></a>
## 2026-11-29 — Reexamen del esquema de candidatos y Rust Compatibility Register

Reproducido 15 esquemas de candidatos y 16 archivos de configuración pública, Node 24.19.0 y la diferencia de 5.4 en AJV 2020 local, ID de referencia pública y el examen de Reader de candidatos de TypeScript. El lanzamiento de Python no está disponible y la ruta de Python no se realiza en este examen. En Rust 1.85.1 pasaron 18 unidades y 10 unidades integradas, añadiendo la ubicación de las operaciones y los exámenes en el registro de conformidad. A continuación, revisar la ruta de distribución, incluida Python, y actualizar las condiciones restantes de la adopción de normas y operaciones objeto.

<a id="2026-11-29--rust-sdkの調性読取とリリース条件再点検"></a>
## 2026-11-29 — Reexaminar las condiciones de lectura y lanzamiento de Rust SDK

5.4 Cuerpo Físico `key`y`keyChange` De acuerdo con la definición, mantenerse la diferencia entre el ajuste inicial y el ajuste, la escritura de la voz principal, los nombres de modo no registrados, los ajustes independientes y los ajustes independientes. En Windows Rust 1.85.1 se han pasado 18 únicos y una integración de ZIP de creador de TypeScript. Confirmó las restantes condiciones de la política pública y registró la necesidad de identificar oficialmente y establecer este texto de normas, la adecuación de la declaración de respuesta en general, la verificación de la distribución por medio del entorno objeto. A continuación, se actualizará el registro de conformidad y la confirmación del esquema candidato.

<a id="2026-11-29--rust-sdkのspecial-tracks-id衝突とボーカル値域"></a>
## 2026-11-29 — Rust SDK Special Tracks ID y el área de valor vocal

En Python SDK, la prueba de referencia de Special Tracks se adaptará a Harmony, MIDI, History, Take Group, etc. y a la prueba de los conflictos entre las declaraciones no proyectadas y Special Tracks ID. Se evalúa en función de la intensidad de los componentes, las unidades y los parámetros, los valores limitados y el campo de valor normalizado y el evento de Breath Technique. En Windows Rust 1.85.1 se han pasado 17 unidades y una integración de ZIP de creador de TypeScript. Siguiente queda la verificación de referencia core y la revisión de las condiciones de lanzamiento.

<a id="2026-11-29--rust-sdkのspecial-tracksとchorusメンバー照合"></a>
## 2026-11-29 — Tracks especiales y miembros de Horus de Rust SDK

Fiesta de 5.4 `ostf-special-tracks-1.0.schema.json` Y, de acuerdo con el capítulo Special Tracks, los resumos de Lyrics, Vocal, Horus se vuelven en orden de declaración. Los documentos lyrics y la pertenencia de Voice, el Cor Track que responde a Voice, la repetición de la declaración vocal de la misma Voice, los miembros de Horus verifican que se refiere a la declaración vocal del mismo perfil. En Windows Rust 1.85.1, se han realizado 17 unidades y una integración de ZIP de creador de TypeScript. El conflicto de identidad con el área de core no proyectado, todos los elementos de esquema y el área de valor vocal son las siguientes obras.

<a id="2026-11-29--rust-sdkのボーカルイベント時刻とカーブ範囲"></a>
## 2026-11-29 — Horario de eventos vocales de Rust SDK y rango de carbón

De acuerdo con la regla del horario vocal de los manuales de todo el rango de 5.4 fija, se niega a repetir las mezclas no especificadas de orden y los valores de orden en el mismo evento de phoneme de Voice-Clip-Start-Tick. El inicio absoluto del evento, el final del clip, el aumento de la unidad de los puntos de curvo y el intervalo medio abierto dentro de la puerta de notas del punto de curvo de Pitch. Windows Rust 1.85.1 ha superado 17 unidades y una integración de ZIP candidato. A continuación, los referencias de los miembros de Horus y los límites de significado de los parámetros vocales.

<a id="2026-11-29--rust-sdkのボーカルカーブとイベント参照"></a>
## 2026-11-29 — Ver el vocabulario y los eventos de Rust SDK

De acuerdo con la regla de propiedad vocal del esquema 5.4 de core fijo y el manual de todo el rango, la reproducción vocal en el clip, la identificación de los clavos y eventos, las referencias claras a la nota de propiedad vocal, la nota con el pitch de la curva de Pitch, y la letra de los documentos del evento de Phoneme. Se añadió la curva de Pitch y el evento de Phoneme a los candidatos de generación de ZIP. En Windows Rust 1.85.1 pasaron 16 unidades y una integración. A continuación, ver la orden de eventos phoneme de la misma etiqueta, el rango de cables y los miembros de Horus.

<a id="2026-11-29--rust-sdkのvocal-performance所有参照と歌詞付き候補zip"></a>
## 2026-11-29 — Rust SDK Vocal Performance Propiedad de referencias y lyrics con candidato ZIP

Fiesta de 5.4 `vocalPerformance` De acuerdo con la definición, el Voice de la Performance pertenece al Track del clip y verifica que la lista de notas exhaustiva incluye sólo las Notas del mismo clip y todos los alignamientos locales del mismo Voice. Generó y leía ZIP de candidatos, incluyendo voces, voces, alignment y vocal performance con TypeScript SDK, y Rust también. En Windows Rust 1.85.1 se han realizado 15 unidades y una integración. Siguiente es una referencia al evento vocal y la composición de miembros de Horus.

<a id="2026-11-29--rust-sdkの歌詞内部とvoiceの参照検査"></a>
## 2026-11-29 — Lyrics de Rust SDK Interno y Voice Revisión

Fiesta de 5.4 `lyricPhrase`、`lyricUnit`、`lyricAlignment`、`lyricVoice` De acuerdo con la definición, el texto de referencia en los lyrics, el enlace a Notes Track, el documento de letra en Alignment que especifica voces y la pertenencia de Track. Los alignamientos sin voz se confirman. En Windows Rust 1.85.1 se han realizado 15 exámenes y 1 examen de regreso ZIP. Los ejemplos positivos de la ligazón se confirmaron en un solo examen. A continuación, las referencias a ZIP candidato con lyrics, Vocal Performance y el examen de las áreas coreas no correspondientes.

<a id="2026-11-29--rust-sdkの主歌詞文書参照と歌詞素材id"></a>
## 2026-11-29 — Rust SDK principal lyrics Documento de referencia y lyrics Asset ID

Fiesta de 5.4 `schema/ostf-5.4.0.schema.json` Con la canción de Python SDK,`primaryLyricDocumentId` El texto se refiere a la letra y vuelve a la resumen. Lyrics Documento, Frase, Unidad, Alignment, Voz y ID de la Declaración de Activo se añaden al índice de ID de la Resumen Core existente. En Windows Rust 1.85.1 se han pasado 15 únicos y una integración de ZIP de creador de TypeScript. A continuación, resuelve los enlaces dentro de lyrics y las referencias a Note Track.

<a id="2026-11-29--rust-sdkのscore主要idとメロディートラック参照"></a>
## 2026-11-29 — Rust SDK con el ID principal y la pista de melodías de los resultados.

De acuerdo con la regla de 5.4 Core ID y el control de referencia de la canción de Python SDK, se rechaza el colapso de identidad entre la sección Track, Clip, Note y Sound Slot. La lista de la melodia principal y la lista de la melodia, el seguimiento, la repetición en la lista, los elementos de la lista de la melodia principal también se examinan y se devuelven como resumen. En Windows Rust 1.85.1 se han pasado 15 únicos y una integración de ZIP de creador de TypeScript. A continuación, verifique las referencias del documento lyrics y otras áreas de Core ID que no están incluidas en el resumen.

<a id="2026-11-29--rust-sdkのクリップ表示とノートid照合"></a>
## 2026-11-29 — Rust SDK con un clip y una nota ID

En el resumen de los resultados, los nombres de visualización y el estado de activación de cualquier clip se vuelven. Fiesta de 5.4 `docs/COMPLETE_MANUAL.md` De acuerdo con las reglas de Core ID, los clip ID y note ID de los lectores se incorporan a lo largo de todo el Score. En Windows Rust 1.85.1 se han pasado 15 únicos y una integración de ZIP de creador de TypeScript. El examen de todo el documento, incluyendo otros tipos de ID, es el siguiente trabajo.

<a id="2026-11-29--rust-sdkのscoreノート概要"></a>
## 2026-11-29 — Rust SDK de nota de puntuación

5.4 y 6.0 los resultados de la nota proporcionan la posición relativa, la posición absoluta, la longitud, el pitch o el sonido slot, la velocidad o el estado de validez. La nota antes del comienzo del clip también se trata si la posición absoluta no es negativa. La declaración de Sound Slot se indexará y las notas no resueltas de referencia devolverán el diagnóstico. En Windows Rust 1.85.1 se han realizado 15 ensayos únicos y un examen de integración de ZIP para el creador de TypeScript. A continuación, el nombre de visualización y el estado de validez del clip, y el significado de la nota ID. La redacción de notas y la verificación de la compatibilidad de todo el Score son trabajos distintos.

<a id="2026-11-29--rust-sdkのscore概要に拍子とsectionを追加"></a>
## 2026-11-29 — Añadir Time Signature y Sección al resumen de los resultados de Rust SDK

En C++, se pueden encontrar las columnas Time Signature, el grupo de puestos, la sección, cualquier longitud de la canción y el punto de origen de la barra. Verificar el tiempo, la división y el conjunto de los grupos de la firma del tiempo y el ID y la zona de la sección. En Windows Rust 1.85.1 se han realizado 15 ensayos únicos y un examen de integración de ZIP para el creador de TypeScript. A continuación, la lectura de las notas individuales y la referencia Sound Slot.

<a id="2026-11-29--rust-sdkの参照用score概要"></a>
## 2026-11-29 — Resumen de Rust SDK de referencia

Consulte el resumen de referencia C++ de la coherencia de Studio y obtener los nombres, PPQ, la columna de ritmo, la pista, la zona de clip y el número de notas de los candidatos 5.4 y 6.0 con un solo resultado y la OSTFP verificada. En el recorrido ZIP, los candidatos también coincidirán con la versión de Manifest y Score. En Windows Rust 1.85.1 se han realizado 15 ensayos únicos y un examen de integración de ZIP para el creador de TypeScript. El tiempo de firma, la sección, el contenido de las notas y la integridad de las referencias son las siguientes pruebas.

<a id="2026-11-29--rust-sdkのprepared-session演奏位置api"></a>
## 2026-11-29 — Rust SDK Prepared Session (API)

Python SDK, que se ajusta a los resultados de la verificación de la sesión preparada y devolve el Visit verificado a su orden de juego. `candidate_prepared_route` Se añadió. Devolver el punto de partida de cada Visit, el punto de juego acumulado, la longitud y los estándares de snapshots de la posición de seguimiento de Visit. En Windows Rust 1.85.1 se han realizado 14 ensayos únicos y un examen de integración de ZIP para el candidato de generación de TypeScript, que tiene una orden de fuente y una orden de juego diferente. A continuación, analizaremos el tabla de respuestas de la lectura y verificación de significado de Rust y ampliaremos su gama de aplicaciones de estudio según las prioridades.

<a id="2026-11-29--rust-sdkのprepared-session有限演奏プラン検証"></a>
## 2026-11-29 — Rust SDK Prepared Session Limit Plano de Juego

El Python SDK `_ordered_finite_visits` y `_visit_source_ranges` Se refiere a Visit ID y se refiere a los límites superiores de la orden, zona o sección, repetición de zonas dentro de Visit, y el juego acumulado. La sección se indicará una vez cuando sea necesario. En Windows Rust 1.85.1 se han pasado 14 unidades y una integración de ZIP de creador de SDK de TypeScript. Los límites y los límites superiores de la sección se han comprobado individualmente. La verificación del significado de la API pública de la ubicación de juego y el Score entero permanecerán.

<a id="2026-11-29--rust-sdkのprepared-session参加者とトラック割当"></a>
## 2026-11-29 — Rust SDK Prepared Session y su participación en track

La lista de participantes de la Sesión Preparada se combina con el ID de pista de la Sesión Hereditaria 5.4. Si hay una tabla de participantes, se verifica la presencia de los autorizados de la sesión, la unidad del ID de los participantes, el tipo de reglas, la repetición de las participaciones en los participantes y la pista no definida. En Windows Rust 1.85.1 se han realizado 14 ensayos únicos y un test de integración de ZIP generado por TypeScript SDK. El examen de integración incluyó la proporción real de track. Siguiente es el orden de visita del plan de juego limitado, las referencias de zonas y la verificación de los tacos de juego.

<a id="2026-11-29--typescript生成候補zipとrust-sdkの相互運用"></a>
## 2026-11-29 — Creación de TypeScript para la interacción entre ZIP y Rust SDK

A través de la creación, adjuntamiento y transferencia de API de TypeScript SDK, se creó un ZIP candidato con la prueba de paquete de la Sesión Distribuida Preparada y la Reproducibilidad de la Generación. El candidato de TypeScript se examinó con el Reader y confirmó la conservación completa del ZIP original en Rust, la presencia de tres roles, el resultado y la referencia Visit, y el objeto de la prueba Manifest. En Windows Rust 1.85.1 se han realizado 13 ensayos de interoperabilidad y un ensayo de interoperabilidad. Se mantendrá la verificación del significado de la participación en Rust y el camino de juego.

<a id="2026-11-29--rust-sdkのpackage-evidence数値照合"></a>
## 2026-11-29 — Rust SDK de la prueba de paquete.

Comparación estructural entre los sujetos de los candidatos Manifest y Package Evidence, los números se unen como 10 puntos, sin girar en el número de puntos flotantes de doble nivel. Los valores no cero que superan el rango de 64 bits con un índice después de la normalización sólo se ajustan en el caso de los mismos toques de números. En Windows Rust 1.85.1 se han realizado 13 integraciones compartidas y una integración compartida. En el examen de integración ZIP, los nombres completos de los activos de Manifest coincidieron con los nombres pequeños de la parte de la prueba, y los sujetos antiguos rechazaron como siempre. Siguiente es el examen de interoperabilidad con el candidato ZIP de Sesión Preparación y Evidencia de Package de SDK generado existente.

<a id="2026-11-29--rust-sdkの候補package-evidence対象照合"></a>
## 2026-11-29 — El candidato de Rust SDK, Package Evidence

La lista de candidatos y Python. `_package_evidence.py` De acuerdo con los dos documentos de evidencia, excepto las descriciones del Manifiesto, la Generación y la Reproducibilidad. `subject` y se unen. Identificación, tipo y versión de la prueba y reproductividad. `assertion` También se inspecciona. El orden clave de los objetos JSON se ignora, pero la etiqueta de los números requiere la coherencia en la etapa actual. En Windows Rust 1.85.1, 12 unidades y dos integraciones compartidas pasaron, y los hechos de los documentos de prueba en sí fueron válidos y los objetos antiguos fueron rechazados. El siguiente es el examen ZIP de la Sesión Preparada y la prueba de evidencia generada por SDK.

<a id="2026-11-29--rust-sdkのprepared-distributed-session参照検査"></a>
## 2026-11-29 — Preparación de la sesión distribuida de Rust SDK

`spec/6.0/native-session-snapshot.draft-1.schema.json` Ver la serie de candidatos y Python candidato Reader para comprobar el reconocimiento de bit completo de la Sesión Distribuida Prepared 0.1.0, ID de documento de revisión, un plan de juego limitado y una referencia consensuada de Visit. Windows Rust 1.85.1 tiene 12 versiones únicas y 2 versiones integradas. El examen de snapshots es único y no se realizó la verificación del significado de los resultados de los snapshots en el ZIP candidato, la tabla de participantes y la ruta de juego. A continuación, se muestra el tema de la Package Evidence.

<a id="2026-11-29--rust-sdkの候補production-sessionピン検証"></a>
## 2026-11-29 — Candidato de Rust SDK Production Session Pine Verificación

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` Seguir la vinculación completa de empleo, el candidato con el API de puntuación. `productionSha256` También se inspecciona. No depender de la orden del documento, rechazar los documentos que han cambiado el empleo a pesar de la falta de referencia o el equivalente como JSON. En Windows Rust 1.85.1 se han realizado 11 unidades y dos integraciones. El estudio existente. `portable-dsp.candidate.ostfp` Entonces, el Pino de Producción y Score. A continuación, la verificación de referencias de Prepared Distributed Session y Package Evidence.

<a id="2026-11-29--rust-sdkの候補manifest文書idとscoreピン"></a>
## 2026-11-29 — Candidato de Rust SDK Manifest ID de documento y Pino de puntuación

En Python, el candidato Reader tiene la lista de documentos y los límites de ScorePin, y el candidato Manifest tiene la lista de documentos y la repetición del ID. `required` Examinar el tipo. También se añadieron las versiones Score, SHA-256 y API de Production Session, Expression y Portable DSP, que coinciden con la identificación de documento y el ID de revisión especificado. En Windows Rust 1.85.1 se han realizado 10 ensayos y dos pruebas compartidas. En el test de Expression, se confirmó que la vinculación del activo es válida, aunque los pinos de Score no coinciden. Siguiente es el pino adicional a Production, la conexión con los resultados de otros documentos anexos, en el ejemplo real.

<a id="2026-11-29--rust-sdkの60候補manifest役割検査"></a>
## 2026-11-29 — Rust SDK 6.0 candidato Manifest prueba de roles

`spec/6.0/DRAFT_SCHEMA_BUNDLE.md` Con Python candidate Reader, al leer la vinculación de OSTFP 2.0.0, el documento adjunto activo examina las reproducciones de 6 roles, la serie y la versión de cada rol, los documentos de propiedad y los tipos de vinculación de activos. Los casos de DSP complementarios se tratan arbitrariamente. La ruta 5.4 está en la misma forma que siempre. En Windows Rust 1.85.1 pasaron 10 unidades y 4 integraciones. A continuación, el texto de los documentos asociados de la candidatura con el enlace de los resultados, y el ID de los documentos Manifest, etc. Esta verificación no incluye la conformidad del significado de este artículo.

<a id="2026-11-29--rust-sdkのmanifest素材束縛一括照合"></a>
## 2026-11-29 — Rust SDK manifiesta el activo.

El documento pas, el activo, la índice de la vinculación con el ID de tipo y el activo, compartido con las referencias individuales existentes y la dependencia de la reproductividad 5.4. El nuevo API de unidad de luz reúne los vínculos claros del Manifest en el mismo documento y tipo y se alinea con la Declaración de este texto. Windows Rust 1.85.1 ha pasado nueve unidades y cuatro integradas (incluyendo seis distribuciones fixas de 5.4). Las declaraciones no vinculadas y la verificación del significado de todos los documentos no están sujetos. A continuación, el test de significado Manifest que se necesita para la lectura del paquete de candidatos 6.0 se ajusta a los SDK existentes.

<a id="2026-11-29--rust-sdkの共有依存と54-expression素材束縛の検証"></a>
## 2026-11-29 — La dependencia compartida de Rust SDK y la verificación de la vinculación de los activos de expresión 5.4

Se ha añadido una ficción compartida con la declaración de activos de Figura 5.4 Expression 1.0.0 y Reproducibility 1.0.0. Se confirmó el rechazo de la desacuerdo de SHA-256 en los activos de expresión, la eliminación y el orden de obtención de los ID dependientes compartidos en dos ramas, y sólo en los activos de dependencia. En Windows Rust 1.85.1 se han realizado nueve ensayos de ficción compartidos y dos ensayos de ficción compartidos. El paquete de prueba está destinado a la verificación de referencias de activos limitados y no se ha realizado ninguna verificación de conformidad para todo el documento. A continuación, Manifest vinculación de un conjunto y mejoras en el índice de referencia.

<a id="2026-11-29--rust-sdkのreproducibility依存素材の一括参照"></a>
## 2026-11-29 — Rust SDK Reproducibility Dependent Asset.

Utilizando la relación de dependencia de los recursos de Reproducibility 1.0.0 fija y la vinculación de los activos de OSTFP 1.4.0, se agregó una API para agregar y obtener los bajos originales de los activos de dependencia inicial y progresiva. La prioridad de la declaración es la profundidad de la orden de inicio. En Windows Rust 1.85.1, se pasaron nueve ensayos de ficción compartidos y tres, rechazando la falta de vinculación y la circulación. En la actualidad, no se ha realizado ninguna verificación del significado del texto completo. 5.4 Expresiones de los activos vinculados y la verificación de los casos compartidos de dependencia.

<a id="2026-11-29--rust-sdkの固定54配布例での素材参照検証"></a>
## 2026-11-29 — Verificación de la referencia de los activos en el caso de distribución fija 5.4 de Rust SDK

5.4 ZIP en el tiempo. `examples/` En los seis originales de la OSTFP incluidos, se verificó el mantenimiento del trabajo original y la conformidad de los miembros de Manifest.`09-reproducibility.ostfp` dos cosas,`10-generative-portable-project.ostfp` Los cuatro DSP de Generación, Sesión de Producción y Portable lograron el mismo empleo que los miembros correspondientes.`03-musical-expression.ostfp` Sin embargo, la imagen que no ha sido vinculada ha vuelto a los resultados vacíos. Como este ejemplo de distribución no tiene un activo de expresión vinculado, el caso de expresión 5.4 es necesario separar. Se realizaron nueve ensayos de distribución en Windows Rust 1.85.1 y un test de distribución en Node. A continuación, un resumen que incluye los activos de dependencia.
