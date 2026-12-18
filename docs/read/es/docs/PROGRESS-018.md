<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-018.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-018.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-018.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-018.md)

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

[Todos los registros](PROGRESS.md) · 1701–1800

<a id="68の八分音符にキックとスネアを置く"></a>
## Colocar bombo y caja en posiciones de corchea en 6/8

Desde develop 1c2fde2a, Rhythm en ambos SDK genera ocho golpes en 6/8. En Windows pasaron 27 pruebas de generación cada uno de JavaScript y Python. El ejemplo a 480 PPQ releyó bombo en Source Tick 1440, caja en 2160 y charles en las seis posiciones de corchea. El Provider externo recibió 6/8 y se rechazó la posición 6 fuera de rango. Los SDK dieron el mismo Core de 1388 bytes sin diagnósticos. El lanzamiento formal seguía en pausa. [API de Rhythm](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

Después se generarían dos negras con puntillo en Melody en 6/8 y se cotejarían el Tick de cada pulso y el contexto del Provider.

<a id="34と68の拍を同じ進行で聞き比べる"></a>
## Comparar los pulsos de 3/4 y 6/8 con la misma progresión

Desde develop 1d53efb5, un ejemplo añade clics de 3/4 o 6/8 al mismo C, F, G, C. Pasaron cinco pruebas de escucha en Windows. A 120 BPM y 48 kHz, cada compás ocupa 72000 cuadros. Los clics caen en 0, 24000, 48000 para 3/4 y en 0, 36000 para 6/8. Cada WAV estéreo de seis segundos coincidió byte a byte con bloques de 257 y 4096 cuadros. El lanzamiento formal seguía en pausa. [Escucha y comparación de pulsos](../../../MUSIC_GENERATION_ENGINE.es.md)

Después se pondrían bombo y caja en las posiciones de corchea 0 y 3 del generador Rhythm en 6/8 y se cotejarían el contexto del Provider y las notas guardadas en ambos SDK.

<a id="固定68に1小節ずつコードを生成する"></a>
## Generar un acorde por compás en 6/8 fijo

Desde develop ddfcee59, ambos SDK generan acordes para cuatro compases en 6/8 fijo. En Windows pasaron 26 pruebas de generación por lenguaje. Con 481 PPQ, el Provider recibió 1443 Tick por compás y se conservó el 6/8 al guardar. Con 960 PPQ, C, F, G, C empiezan en 0, 2880, 5760 y 8640. Las salidas de 807 bytes coincidieron sin diagnósticos de Validator. El lanzamiento formal seguía en pausa. [API de Harmony en 6/8](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Después se compararía de oído la agrupación de pulsos de 6/8 y 3/4 al mismo tempo de negra con DSP independiente.

<a id="8音に対する128件のpitch-bendを測定する"></a>
## Medir 128 eventos Pitch Bend en ocho notas

Desde develop 49d14ee4, el host de referencia CLAP mide curvas densas. Pasaron ocho pruebas CLAP en la compilación Release de Windows x64. Con 128 eventos sobre ocho notas en 256 cuadros a 48 kHz, el Float32 estéreo de CLAP y el DSP independiente coincidió. En 20 000 mediciones, mediana y P99 fueron 26,2 y 130,7 µs para DSP independiente y 43,9 y 308,1 µs para CLAP. Nueve y 11 ejecuciones, respectivamente, superaron el período de unos 5333 µs. El lanzamiento formal seguía en pausa. [Pasos y valores de medición](../sdk/portable-dsp/README.md#measure-polyphonic-clap-bends)

Después se añadiría 6/8 fijo a Harmony sin conexión y se verificarían posiciones y longitudes en cuatro compases, conservando la indicación de compás.

<a id="独立clap音源でmidi-pitch-bendを再生する"></a>
## Reproducir MIDI Pitch Bend en el instrumento CLAP independiente

Desde develop 50e4d314, los instrumentos CLAP mono y polifónico admiten Pitch Bend por canal. Pasaron cuatro pruebas del host Windows y cuatro de clap-validator 0.4.1. El canal uno cambió a unos 493,88, 440 y 392,00 Hz y el segundo siguió a 440 Hz, con audio idéntico al DSP independiente. La primera prueba de conformidad alcanzó un límite de expansión. Al reservar de antemano el espacio pasaron todas las pruebas y tres repeticiones polifónicas. DAW reales y tiempos con curvas densas seguían sin verificar. El lanzamiento formal seguía en pausa. [Documentación de CLAP independiente](../sdk/portable-dsp/README.md#clap-sine-pitch-bend)

Después se medirían los tiempos y se cotejaría la salida con curvas densas en el host de pruebas CLAP.

<a id="coreの小数bpmからサンプル位置を正確に求める"></a>
## Convertir el BPM fraccionario de Core en posiciones de muestra exactas

Desde develop 8ceb273d, ambos SDK convierten Source Tick de Core en posiciones fraccionarias de cuadro y posiciones enteras de muestra. Reutilizan la integración de Audio Model y calculan con el BPM guardado en JSON. En Windows pasaron 121 pruebas JavaScript, 108 de Python y cinco de escucha. El ejemplo a 120,5 BPM dio los cuadros 11950, 23900, 35851, 51851 y 67851 en ambos lenguajes. El WAV coincidió entre lenguajes y bloques y Core Validator no dio diagnósticos. El lanzamiento formal seguía en pausa. [API de posiciones de muestra](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

Después se conectarían los cambios de frecuencia de Portable DSP independiente al adaptador CLAP opcional para cotejar la recepción de MIDI Pitch Bend y el audio en el host de referencia.

<a id="両sdkで同じpitch-bend試聴用データを作る"></a>
## Construir datos de escucha de Pitch Bend idénticos en ambos SDK

Desde develop 60124564, un ejemplo JavaScript lee el mismo Core y prepara JSON para DSP independiente. En Windows pasaron cinco pruebas. Los eventos coincidieron con Python tanto al cambiar de 120 a 90 BPM como al redondear 18112,5 cuadros a 18112 a 160 BPM. Los bloques JavaScript de 1024 y los de Python de 257 y 4096 dieron el mismo WAV byte a byte. El ejemplo JavaScript admite BPM enteros. El lanzamiento formal seguía en pausa. [Ejemplos de escucha en los dos lenguajes](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

Después se reutilizaría la integración de tokens BPM originales del cálculo de fase para que ambos SDK calculen posiciones exactas con BPM fraccionarios.

<a id="coreのpitch-bendを独立dspで試聴する"></a>
## Escuchar Pitch Bend de Core con DSP independiente

Desde develop d476bf2c, un ejemplo lee una nota y su Pitch Bend y crea JSON para DSP independiente con un rango receptor de ±2 semitonos. Pasaron tres pruebas en Windows sin diagnósticos de Core Validator. La frecuencia cambió en los cuadros 24000, 36000 y 52000. A 48 kHz se midieron unos 440,024, 493,870, 392,012 y 440 Hz. Los WAV coincidieron byte a byte con bloques de 257 y 4096 cuadros. El lanzamiento formal seguía en pausa. [De Core a WAV](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

Después se leería el mismo Core en el SDK JavaScript para cotejar su programa de eventos y WAV con Python.

<a id="ローカルmcpからノートの周波数を変える"></a>
## Cambiar la frecuencia de nota mediante MCP local

Desde develop d42d3a94, MCP local expone `note-frequency` en las herramientas monofónica, envío a retardo y grupo polifónico. Las pruebas Windows con DLL antiguas y nuevas pasaron hasta la inspección WAV independiente. En las tres herramientas, cambiar la frecuencia en el cuadro 3 produjo PCM16 −11585 en el cuadro 4. La DLL antigua omitió el evento, respondió `invalid_request` y no generó WAV. El lanzamiento formal seguía en pausa. [Documentación de MCP local](../sdk/portable-dsp/README.md)

Después se leería Pitch Bend de OSTF y se verificaría una escucha que convierte ticks de partitura en cuadros de DSP independiente.

<a id="wavのjsonプログラムで発音中の周波数を指定する"></a>
## Especificar en un programa JSON WAV la frecuencia de una nota activa

Desde develop ac3e2ae9, `note-frequency` aparece en las tres descripciones de programas WAV. Pasaron 14 pruebas en Windows con bibliotecas antiguas y nuevas. La salida coincidió con bloques de uno y ocho cuadros y el PCM16 del cuadro 2 fue 17378 en ambos canales. La DLL antigua no anunció la operación y la rechazó sin crear WAV. El lanzamiento formal seguía en pausa. [Guía del programa WAV independiente](../sdk/portable-dsp/README.md)

Después se reutilizaría la comprobación en MCP local para verificar la salida y el rechazo con DLL antiguas.

<a id="独立pythonから発音中のノートを調律する"></a>
## Reafinar una nota activa desde Python independiente

Desde develop 7300ffa4, los instrumentos Python mono y polifónicos admiten `note-frequency`. En Windows pasaron diez pruebas monofónicas, seis del grupo y 12 WAV existentes. Dividir el procesamiento donde cambia la frecuencia conservó la salida Float32 idéntica. Las DLL antiguas rechazan el evento sin cambiar el búfer de audio ni el estado. El lanzamiento formal seguía en pausa. [Guía de Python independiente](../sdk/portable-dsp/README.md)

Después se añadiría el evento al JSON de WAV y a la lista de capacidades, y se probarían bibliotecas antiguas y nuevas.

<a id="cから発音中のノートを調律する"></a>
## Reafinar una nota activa desde C

Desde develop e1aa94e7, el evento C existente añade `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY`. En Windows pasaron 14 pruebas de ejecución y un ejemplo C instalado. Se cotejaron muestras tras el cambio de frecuencia para una voz y para el grupo. Los 40 símbolos coincidieron entre DLL. La DLL antigua rechazó el tipo 4 y conservó el búfer y el estado de la nota. El lanzamiento formal seguía en pausa. [Declaración de evento C](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Después se cambiaría la frecuencia desde Python independiente y se comprobarían la ejecución por bloques y el rechazo con la DLL antigua.

<a id="独立c音源で発音中のノートの周波数を変える"></a>
## Cambiar la frecuencia de una nota activa en el instrumento C++ independiente

Desde develop b5167bf6, una nota activa admite `note_frequency`. En Windows pasaron 14 pruebas de ejecución y cuatro ejemplos C++ con la instalación. A 48 kHz, el cambio de 12000 Hz a 6000 Hz desde el cuadro 1 conservó fase y ataque. Ambos canales dieron 0,500, 0,530 y −0,500 en los cuadros 1, 2 y 5. El tamaño del bloque no cambió la salida y en polifonía solo se alteró la voz elegida. El lanzamiento formal seguía en pausa. [Ejemplo de cambio de frecuencia en C++ independiente](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

Después se añadiría la operación a la ABI C existente y se comprobarían la compatibilidad de DLL antiguas y la salida C independiente.

<a id="別プロセスのproviderで和声的短音階を生成する"></a>
## Generar menor armónico con un Provider en otro proceso

Desde develop de211496, ambos ejemplos del Provider local admiten `--harmonic-minor`. Pasaron cinco pruebas entre procesos en Windows. Con 3/4 y semilla 9, la respuesta del motor versión 3 incluyó el séptimo grado. Se guardó Am, Bdim, G♯dim y E con SHA-256 de Core coincidente. También pasaron las pruebas de salida predeterminada, ID de correlación, límite de tamaño y tiempo de espera. El lanzamiento formal seguía en pausa. [Documentación del Provider local](../../../MUSIC_GENERATION_ENGINE.es.md#local-harmony-provider)

Después se volvería al DSP independiente para comprobar cambios de frecuencia de notas activas en una posición de muestra.

<a id="4小節の編曲でgとgを聞き比べる"></a>
## Comparar de oído G y G♯ en un arreglo de cuatro compases

Desde develop c19dc140, ambos ejemplos de composición admiten menor armónico. Pasaron seis pruebas cruzadas en Windows. Para cada modo, los Core coincidieron byte a byte sin diagnósticos. El tercer compás cambió de Em a E y la segunda nota de la voz principal pasó de MIDI 67 a 68. El bajo y la batería se conservaron. El DSP independiente generó WAV idénticos a 48 kHz con bloques de 257 y 4096 cuadros. Las diferencias entre modos se limitaron a 180002–205712. El lanzamiento formal seguía en pausa. [Ejemplo de composición de cuatro compases](../../../MUSIC_GENERATION_ENGINE.es.md#compose-four-bars-offline)

Después se pasaría el modo a un Provider local de Harmony en otro proceso y se comprobaría su respuesta de séptimo grado en ambos hosts.

<a id="和声的短音階のコードを生成する"></a>
## Generar acordes en menor armónico

Desde develop 1e76a11d, las solicitudes Harmony de ambos SDK admiten `harmonic-minor`. En Windows pasaron la compilación TypeScript, 120 pruebas JavaScript y 107 de Python. Al reabrir el ejemplo en la se obtuvo Am, F, Bdim y E. Los grados de un Provider externo pasaron las mismas comprobaciones, incluidos los intervalos de Caug y G♯dim. Se conservan Key menor y Scale explícita y se rechazan escalas conflictivas. Los SDK escribieron Core idénticos de 1000 bytes sin diagnósticos. El lanzamiento formal seguía en pausa. [Contrato de operación de Harmony](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Después se elegiría este modo en el ejemplo de cuatro compases y se compararían las notas y posiciones de batería con los acordes.

<a id="ローカルmcpから発音中のノートのゲインを変える"></a>
## Cambiar la ganancia de una nota activa mediante MCP local

Desde develop 6035bfe2, las herramientas mono, envío a retardo y grupo de voces anuncian `note-gain` con DLL compatibles. Windows ejecutó MCP local y el inspector WAV separado con DLL nuevas y antiguas. Las tres herramientas nuevas dieron −8192 en el cuadro 3 y 8192 en el 5. La DLL antigua admite `note-choke` y rechaza cambios de ganancia con `invalid_request` sin escribir WAV. El lanzamiento formal seguía en pausa. [Documentación de MCP local](../sdk/portable-dsp/README.md)

Después se añadiría el menor armónico a Harmony de Music Generation y se verificaría su coherencia con tonalidades y escalas existentes.

<a id="ゲインの変更をwavのjsonプログラムで指定する"></a>
## Especificar cambios de ganancia en un programa JSON para WAV

Desde develop bdd982ac, `note-gain` está disponible en los tres modos de descripción WAV. En Windows pasaron 12 pruebas con tres versiones de la biblioteca. El PCM16 compatible dio 8192 en el cuadro 1 y 4096 en el 5 durante la liberación. Los bloques de uno y ocho cuadros produjeron WAV idénticos byte a byte. Con bibliotecas antiguas o eventos inválidos no se publicó un WAV. El lanzamiento formal seguía en pausa. [Documentación del programa WAV](../sdk/portable-dsp/README.md)

Después se conectaría la misma comprobación a MCP local y se compararían el descubrimiento y la salida con bibliotecas antiguas y nuevas.

<a id="独立pythonから発音中のノートのゲインを変える"></a>
## Cambiar la ganancia de una nota activa desde Python independiente

Desde develop 1d9e5949, las voces individuales y agrupadas admiten `SineEvent(..., "note-gain", ..., linear_gain=.25)`. En Windows pasaron ocho pruebas monofónicas, cinco del grupo y nueve WAV existentes. Se omitió una comparación WAV opcional con una biblioteca antigua. La salida Float32 del grupo coincidió al dividir en el cuadro del cambio. Las DLL anteriores al evento conservaron el audio y el estado tras rechazarlo. El lanzamiento formal seguía en pausa. [Guía de Python independiente](../sdk/portable-dsp/README.md)

Después se comprobaría la operación de la biblioteca antes de exponer el evento en la entrada JSON para WAV.

<a id="cから発音中のノートのゲインを変える"></a>
## Cambiar desde C la ganancia de una nota activa

Desde develop 16c37610, el `kind` del evento C existente incluye `PORTABLE_DSP_C_SINE_NOTE_GAIN`. En Windows pasaron 14 pruebas de ejecución y un proyecto C independiente con la biblioteca instalada. Los 40 símbolos exportados coincidieron entre DLL. La DLL antigua de ABI 1 rechazó el evento y conservó el búfer y el estado del instrumento. El lanzamiento formal seguía en pausa. [Declaración de evento C](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Después se usaría la operación en la voz única y el grupo de voces de Python independiente, con distintos bloques y la DLL antigua.

<a id="発音中のノートのゲインをサンプル位置で変える"></a>
## Cambiar la ganancia de una nota activa en una posición de muestra

Desde develop 3950f536, Sine Voice y Voice Pool de C++ independiente admiten `note_gain`. La nota elegida cambia de amplitud mientras suena, conservando otras voces y la fase del oscilador. En Windows pasaron 14 pruebas del entorno de ejecución y tres ejemplos C++ instalados. Los cuadros 1, 3 y 5 midieron 0,250, −0,250 y 0,125. El WAV existente de cuatro compases también coincidió byte a byte. El lanzamiento formal seguía en pausa. [Ejemplo de medición en C++ independiente](../sdk/portable-dsp/README.md#standalone-sine-note-gain)

Después se enviaría el mismo evento por la ABI C y se verificarían el ejemplo C instalado y las exportaciones de la DLL.

<a id="主音とモードを指定して4小節を作る"></a>
## Componer cuatro compases con una tónica y un modo elegidos

Desde develop 4accfa17, el ejemplo de composición admite `--key` y `--mode`. En Windows pasaron cinco pruebas para el código fuente y para las instalaciones aisladas con npm y wheel. Re bemol mayor dio D♭, B♭m, G♭, D♭ y mi menor natural dio Em, C, Am, Em. Las alturas MIDI confirmaron los cambios de fundamental. Ambos SDK produjeron Core idénticos en cada tonalidad y Validator no dio diagnósticos. Un conflicto con la tonalidad existente no generó salida y conservó la entrada. El lanzamiento formal seguía en pausa. [Ejemplo de composición con elección de tonalidad](../../../MUSIC_GENERATION_ENGINE.es.md#compose-four-bars-offline)

Después se haría que el cambio de ganancia afectara solo a una nota activa en C++ independiente, verificando las otras voces y la fase del oscilador.

<a id="生成した2つのスコアを図で比較する"></a>
## Comparar dos partituras generadas en un diagrama

Desde develop e942586b, un ejemplo lee Core guardado y dibuja los acordes y eventos de tres pistas. Dos ejecuciones en Windows produjeron SVG idénticos byte a byte. Se cotejaron ocho nombres de acorde, 40 nombres de nota de melodía y bajo y 72 golpes de ambas partituras, con diferencias de acorde en los compases dos y tres. Se verificó el renderizado y se incluyó la figura en los cuatro idiomas. El lanzamiento formal seguía en pausa. [Comparación y pasos de regeneración](../../../MUSIC_GENERATION_ENGINE.es.md#compose-four-bars-offline)

Después se elegirían la tónica y el modo en el ejemplo de cuatro compases y se verificarían tonalidades con bemoles y el menor natural.

<a id="既定とシード付きの4小節を試聴する"></a>
## Escuchar los cuatro compases predeterminados y con semilla

Desde develop 206ed578, el ejemplo de escucha admite `--bars 4`. Pasaron cuatro pruebas de escucha en Windows. Las variantes predeterminada y con semilla renderizaron 112 eventos de tres partes en 308571 cuadros estéreo a 48 kHz. Cada versión dio WAV idéntico byte a byte con bloques de 257 y 4096 cuadros. El último cuadro de cada compás quedó en silencio en PCM16. El lanzamiento formal seguía en pausa. [Renderizar cuatro compases a WAV](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars)

Después se leerían los acordes y las posiciones de melodía, bajo y batería en ambos Core generados para mostrar qué compases cambiaron.

<a id="コード進行から4小節をオフラインで編曲する"></a>
## Arreglar cuatro compases sin conexión a partir de una progresión

Desde develop 7204ddfd, un ejemplo guarda los acordes de Harmony y pasa posiciones y fundamentales a Melody, Bass y Rhythm. Pasaron cuatro pruebas en Windows con el código fuente y con npm y wheel aislados. El ajuste inicial da C, F, G, C. `--seed 4 --ending plagal` da C, Dm, F, C. Ambos SDK guardaron Core idénticos en cada opción y Validator no dio diagnósticos. Un clip final de batería inválido no generó salida intermedia y conservó la entrada. El lanzamiento formal seguía en pausa. [Ejemplo y flujo de composición de cuatro compases](../../../MUSIC_GENERATION_ENGINE.es.md#compose-four-bars-offline)

Después se habilitaría la escucha de esos cuatro compases mediante Portable DSP independiente.

<a id="独立dspで設計した係数をostfでも使う"></a>
## Reutilizar en OSTF los coeficientes del DSP independiente

Desde develop 6e83bd5d, un ejemplo coloca un paso alto de primer orden de 20 Hz, diseñado con la biblioteca independiente, en un nodo `biquad` existente. En Windows ambos SDK dieron Float64 idéntico para 4800 cuadros estéreo a 48 kHz. Al redondear a Float32, coincidió byte a byte con Biquad de la ABI C independiente. El OSTFP y los PCM anterior y posterior coincidieron en dos ejecuciones. Validator no dio diagnósticos. El lanzamiento formal seguía en pausa. [Ejemplo de integración y diagrama de procesamiento](../sdk/portable-dsp/README.md#high-pass-biquad-project)

Después se generarían cuatro compases de Harmony y se usarían para crear Melody, Bass y Rhythm conjuntamente.

<a id="制作セッション付きostfpに34のphraseを保存する"></a>
## Guardar una Phrase en 3/4 en un OSTFP con sesión de producción

Desde develop 0567f4b9, hay un ejemplo de entrada en 3/4 con rutas. En Windows pasaron 24 pruebas de generación por lenguaje en JavaScript y Python. Al reabrir aparecieron tres notas de melodía, dos de bajo y nueve golpes a partir de Source Tick 1440. Se comprobaron las tres rutas al máster, el adjunto `settings.txt` y las rutas del ZIP. Ambos SDK escribieron el mismo OSTFP de 6219 bytes y Validator no dio diagnósticos para entrada ni salida. El lanzamiento formal seguía en pausa. [Ejemplo de OSTFP en 3/4](../../../../examples/sdk/phrase-routing-waltz.ostfp)

Después se pasarían los coeficientes del paso alto independiente al nodo Biquad existente de Portable DSP y se cotejarían la salida nativa y las de ambos SDK.

<a id="ドラムの確認音を加えて3パートを試聴する"></a>
## Escuchar tres partes con sonidos de batería de referencia

Desde develop 9ced72a1, `--drum-cues` añade sonidos de referencia por ID de Sound Slot. Pasaron tres pruebas de escucha en Windows, cotejando posiciones de muestra para 18 golpes en dos compases de 3/4. El WAV estéreo a 48 kHz con seis notas de melodía, cuatro de bajo y 18 golpes coincidió byte a byte con bloques de 257 y 4096 cuadros. Las Sound Slot sin asignar se rechazan antes de crear salida. También pasaron en local las comprobaciones anteriores con npm y wheel aislados. El lanzamiento formal seguía en pausa. [Ejemplo de escucha de batería](../../../MUSIC_GENERATION_ENGINE.es.md#audition-three-parts-with-drums)

Después se aplicaría la Phrase en 3/4 a un OSTFP con sesión de producción y se cotejarían las rutas y los recursos guardados.

<a id="固定34の2小節を生成して試聴する"></a>
## Generar y escuchar dos compases en 3/4 fijo

Desde develop c02091d1, el ejemplo incluye una partitura en 3/4 con número de compás visible 1. Windows cubrió el 4/4 existente y el 3/4 nuevo en pruebas de generación y escucha. Ambos SDK guardaron el mismo Core en 3/4 sin diagnósticos de Validator. Al renderizar las dos partes tonales a 48 kHz, el segundo compás empezó en el cuadro 77143 y la salida totalizó 154286 cuadros. El WAV PCM16 estéreo coincidió byte a byte con bloques de 257 y 4096 cuadros. El lanzamiento formal seguía en pausa. [Partitura de entrada en 3/4](../../../../examples/sdk/phrase-two-bars-waltz.ostf)

Dos pruebas de generación también pasaron con paquetes npm y wheels de Python instalados por separado, sin usar los SDK del árbol de trabajo.

Después se asignarían sonidos de demostración a las tres ranuras de batería para escuchar las tres partes juntas.

<a id="固定34のドラムを生成し3パートを一度に保存する"></a>
## Generar batería en 3/4 fijo y guardar las tres partes juntas

Desde develop 2c89650a, Rhythm admite seis posiciones de corchea en 3/4 fijo y Phrase combina Melody, Bass y Rhythm. En Windows pasaron 118 pruebas JavaScript y 105 de Python. Al reabrir el ejemplo a 480 PPQ se vieron tres notas de melodía, dos de bajo y nueve golpes desde Source Tick 1440. Se rechazó la posición de corchea 6 por estar fuera de rango. Ambos SDK coincidieron en el Core de 2134 bytes y el OSTFP de solo partitura de 2759 bytes, sin diagnósticos en ninguno de los validadores. Un proyecto 3/4 con rutas de audio quedó sin verificar. El lanzamiento formal seguía en pausa. [API de Rhythm](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [API de Phrase](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Después se generarían dos compases consecutivos en 3/4 fijo y se conectarían a la escucha con Portable DSP.

<a id="固定34のbassに2つのノートを置く"></a>
## Colocar dos notas de Bass en 3/4 fijo

Desde develop e933b2e8, el ejemplo a 480 PPQ coloca la fundamental de 1440 a 2400 y la quinta de 2400 a 2880. En Windows pasaron la compilación TypeScript, 117 pruebas JavaScript y 104 de Python. Se comprobó que un Provider externo asigna alturas a dos espacios y que se rechaza una respuesta de tres. Ambos lenguajes escribieron el mismo Core de 970 bytes sin diagnósticos de Validator. El lanzamiento formal seguía en pausa. [API de Bass y ejemplo](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

Después se habilitaría la generación de Rhythm en el mismo 3/4 fijo con un kit de batería existente.

<a id="固定34のメロディーを既存クリップに生成する"></a>
## Generar una melodía en 3/4 fijo en un clip existente

Desde develop 464734a5, Melody propone una nota por pulso en 3/4 fijo. En Windows pasaron 116 pruebas JavaScript y 103 de Python. A 960 PPQ, el ejemplo puso do, mi y sol en Source Tick 2880, 3840 y 4800, con inicios relativos al clip de 480, 1440 y 2400. Se aceptaron tres alturas del Provider y se rechazaron cuatro. Ambos lenguajes escribieron el mismo Core de 1039 bytes y Validator no dio diagnósticos. El lanzamiento formal seguía en pausa. [API de Melody y ejemplo](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

Después se verificaría una receta de Bass en 3/4 fijo con la fundamental durante dos pulsos y la quinta durante uno.

<a id="固定34をローカルharmony-providerに渡す"></a>
## Pasar 3/4 fijo al Provider local de Harmony

Desde develop d228c51c, los ejemplos de host JavaScript y Python aceptan `--waltz`. En Windows pasaron cuatro pruebas del Provider. El proceso de prueba verificó 960 PPQ, 2880 Tick por compás y semilla 9. Con el proceso incluido, ambos hosts guardaron C, Dm, F, G en 0, 2880, 5760 y 8640, y el SHA-256 de Core coincidió. El lanzamiento formal seguía en pausa. [Ejemplo de Provider](../../../MUSIC_GENERATION_ENGINE.es.md#local-harmony-provider)

Después se examinarían los límites de compás y la construcción de notas de Melody, y se añadiría la generación de un compás en 3/4 fijo.

<a id="pcm16-wavのフィルター処理前後を独立に測る"></a>
## Medir de forma independiente el WAV PCM16 antes y después del filtrado

Desde develop 9c835915, el WAV generado por paso alto de primer orden puede compararse con un inspector independiente. Windows superó la prueba combinada de stdio e inspección con DLL nuevas y antiguas. Para entrada izquierda constante de 0,25 a 48 kHz y filtro de 20 Hz, las ventanas desde 25 y 75 ms dieron picos de unos 0,010803 y 0,000031. Se cotejaron cuatro ventanas de 1200 cuadros y el último cuadro con el PCM real. Los bytes del WAV original se conservaron. El lanzamiento formal seguía en pausa. [Medición y resultados](../sdk/portable-dsp/README.md#standalone-high-pass-measurement)

Después se comprobaría que los hosts JavaScript y Python del Provider de Harmony pasan la misma longitud del compás 3/4 fijo al mismo proceso y guardan Core idénticos.

<a id="ローカルmcpから一次ハイパスを呼び出す"></a>
## Llamar al filtro paso alto de primer orden mediante MCP local

Desde develop ba903685, MCP anuncia `portable_dsp_wav_high_pass` cuando está la función nativa necesaria. Pasaron las pruebas stdio en Windows con DLL nuevas y antiguas. El WAV de la nueva DLL coincidió byte a byte con la CLI directa. Se rechazaron las solicitudes en Nyquist y los nombres de archivo inválidos. La DLL antigua enumeró las herramientas existentes y devolvió `unknown_tool` al llamar a paso alto. El lanzamiento formal seguía en pausa. [Ejemplo de invocación MCP local](../sdk/portable-dsp/README.md#standalone-high-pass-over-mcp)

Después se usaría el inspector WAV para medir la atenuación de continua con entrada constante.

<a id="一次ハイパスをpcm16-wavに適用する"></a>
## Aplicar un filtro paso alto de primer orden a WAV PCM16

Desde develop 3f9dc69d, el comando WAV independiente admite paso alto de primer orden. Windows superó tres pruebas WAV nuevas y cinco regresiones de paso bajo. Con entrada de 48 kHz y corte de 12 kHz, los tres cuadros de salida fueron ±4096, 0 y ∓4096 entre izquierda y derecha. Los bloques de 1, 2 y 3 cuadros coincidieron byte a byte. Un corte inválido o una DLL anterior al diseño de coeficientes no generó un WAV. El lanzamiento formal seguía en pausa. [Comando WAV](../sdk/portable-dsp/README.md#standalone-high-pass-wav)

Después se ofrecería la misma operación WAV en MCP local solo cuando se cargara una DLL compatible.

<a id="独立pythonアプリから一次ハイパスの係数を取得する"></a>
## Obtener coeficientes de paso alto de primer orden desde una aplicación Python independiente

Desde develop 8f99b9e1, Python puede consultar los coeficientes a la biblioteca C independiente y pasarlos a Biquad. Con la DLL nueva de Windows pasaron seis pruebas. La salida Float32 de 4800 cuadros coincidió con bloques de 257 y 1024. La DLL antigua informó de la función ausente y pasó el recorrido existente de coeficientes directos. Obtuvo cinco pruebas aprobadas y una fuera de alcance. El lanzamiento formal seguía en pausa. [Enlace de Python](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

Después se especificaría el corte en el comando PCM16 WAV independiente para verificar la E/S de archivos y la continuidad entre bloques.

<a id="独立c-apiから一次ハイパスを設定する"></a>
## Configurar un filtro paso alto de primer orden mediante la API C independiente

Desde develop 492ff6be, C obtiene coeficientes de paso alto de primer orden y los pasa a Biquad. Windows superó 14 pruebas nativas y el ejemplo C instalado. Los ajustes inválidos conservaron los coeficientes de salida. La DLL retuvo 39 símbolos y añadió uno dentro de ABI 1. Otros entornos seguían sin verificar. El lanzamiento formal seguía en pausa. [Uso de la API C](../sdk/portable-dsp/README.md#streaming-dc-block)

Después se obtendrían los coeficientes desde el ejemplo Python independiente y se probarían las DLL actual y anterior.

<a id="ストリーミング音声のdc成分を抑える"></a>
## Reducir la continua en audio en streaming

Desde develop 73939c58, la API C++ independiente diseña coeficientes de paso alto de primer orden para Biquad. En Windows, Clang 23.1.6 superó 14 pruebas nativas y el ejemplo con la biblioteca instalada. Con una entrada estéreo constante a 48 kHz y corte a 20 Hz, tras 100 ms se obtuvieron unos 8,73×10⁻⁷ y −4,36×10⁻⁷. Los bloques de 257 y 1024 cuadros coincidieron muestra a muestra. El grafo DSP normativo no cambió. La verificación con otras herramientas quedaba pendiente. El lanzamiento formal seguía en pausa. [Ejemplo de C++](../sdk/portable-dsp/README.md#streaming-dc-block)

Después se exportaría el diseño de coeficientes como función adicional de la ABI C y se comprobaría su uso con Biquad existente.

<a id="34のharmonyを独立portable-dspで試聴する"></a>
## Escuchar Harmony en 3/4 con Portable DSP independiente

Desde develop 0b27a57e, un ejemplo de escucha pasa de 120 a 90 BPM a mitad del segundo compás en 3/4. En Windows pasaron cuatro pruebas de escucha. A 48 kHz se verificaron los inicios en los cuadros 0, 72000, 156000 y 252000. La ABI C instalada generó un WAV PCM16 estéreo de 348000 cuadros, idéntico byte a byte con bloques de 257 y 4096 cuadros. La escucha en otros sistemas seguía sin verificar. El lanzamiento formal seguía en pausa. [Reproducir el WAV](../../../MUSIC_GENERATION_ENGINE.es.md#audition-generated-harmony)

Después se estudiaría la eliminación de continua en streaming en el entorno independiente y se aclararía su uso frente a la resta de la media de todo el WAV.

<a id="固定34のharmonyを4小節生成する"></a>
## Generar cuatro compases de Harmony en 3/4 fijo

Desde develop 7bb0c278, Harmony lee el compás en Source Tick 0 y usa cuatro compases fijos de 3/4 o 4/4. En Windows pasaron la compilación TypeScript, 115 pruebas de JavaScript y 102 de Python. Se cotejaron longitudes de acordes y posiciones guardadas a 480 y 960 PPQ. Se rechazaron cambios de compás y solicitudes fuera del principio del compás. Ambos ejemplos `--waltz` releyeron C, F, G y C en 0, 2880, 5760 y 8640 con 960 PPQ. Melody, Bass, Rhythm y Phrase siguen con 4/4 fijo. El lanzamiento formal seguía en pausa. [API de Harmony](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Después se escucharía una progresión en 3/4 con Portable DSP independiente y se verificaría la igualdad byte a byte del WAV con distintos bloques.

<a id="生成位置と表示用の小節番号を分ける"></a>
## Separar las posiciones de generación de los números de compás visibles

Desde develop 7e334414, las posiciones de Harmony y de las partes se calculan desde Source Tick 0 según la sección 26 del Complete Manual heredado. En Windows pasaron la compilación TypeScript, 114 pruebas JavaScript y 101 Python. Con la numeración visible en 1, Harmony comenzó en 0 y las tres partes de Phrase en 1920. Se rechazó una solicitud desplazada un Tick. Reabrir el Core conservó el número. Se verificaron el índice de API y las páginas pertinentes en cuatro idiomas. Otros entornos seguían sin verificar. El lanzamiento formal seguía en pausa. [Posiciones de generación y números de compás](../../../MUSIC_GENERATION_ENGINE.es.md#generation-bar-numbering)

Después se ampliaría la generación de Harmony de cuatro compases a 3/4 fijo y se comprobaría junto al 4/4 existente.

<a id="両言語のホストからローカルproviderへシードを渡す"></a>
## Pasar la semilla al Provider local desde ambos lenguajes

Desde develop 91b85cc9, los ejemplos de JavaScript y Python pasan `--seed 9` al mismo proceso local. Pasaron tres pruebas del Provider en Windows. Ambos devolvieron C, Dm, F, G y el mismo SHA-256 de Core. Se comprobó el ejemplo existente sin semilla y el rechazo de identificadores de correlación incompatibles. El lanzamiento formal seguía en pausa. [Ejemplo del Provider local](../../../MUSIC_GENERATION_ENGINE.es.md#local-harmony-provider)

Antes de ampliar los compases admitidos se corregiría `barOrigin`. La sección 26 del Complete Manual heredado lo define como el número de compás mostrado. Sin embargo, ambos SDK en Windows reprodujeron el rechazo de Source Tick 0 y la aceptación de 1 como inicio con `barOrigin: 1`.

<a id="harmonyのコード進行をシードで選ぶ"></a>
## Elegir una progresión de Harmony mediante una semilla

Desde develop 726c1ccf, las solicitudes de Harmony y entradas del Provider aceptan una semilla opcional de 32 bits. En do mayor, `--plagal-ending --seed 4` da C, Dm, F, C. Windows pasó 113 pruebas de JavaScript y 100 de Python, con una comprobación adicional en TypeScript de la normalización de cero negativo a 0. Ambos SDK produjeron el mismo Core de 879 bytes sin diagnósticos y el ejemplo OSTFP releyó la misma progresión. Ambos SDK rechazaron semillas inválidas y discrepancias al adoptar. Se conservó la serialización de Core. El lanzamiento formal seguía en pausa. [Uso de semillas](../../../MUSIC_GENERATION_ENGINE.es.md)

Después se pasaría la semilla a un Provider local en un proceso separado para comprobar resultados iguales en los dos lenguajes de host.

<a id="tanh処理前後を独立wav検査で照合する"></a>
## Cotejar el antes y después de tanh con inspección WAV independiente

Desde develop 26ae1c00, el procesamiento tanh de MCP local se enlaza con un inspector WAV independiente. Windows superó las comprobaciones con la DLL nueva y otra anterior con solo recorte duro. El resultado nuevo comparó tres cuadros en ventanas de dos y uno. El pico izquierdo de la primera ventana fue de unos 0,74985 y el RMS de unos 0,63378, de acuerdo con el PCM leído. El WAV original se conservó byte a byte. GitHub Actions 47486504937 confirmó las tareas de DSP y CLAP del paso anterior. El lanzamiento formal seguía en pausa. [Ejemplo de inspección independiente](../sdk/portable-dsp/README.md#compare-standalone-tanh-saturation)

Después se haría que la misma semilla de Harmony reprodujera el candidato en Music Generation Engine y se cotejaría la semilla al adoptarlo.

<a id="ローカルmcpにtanhサチュレーションを追加する"></a>
## Añadir saturación tanh a MCP local

Desde develop 2a6b768d, MCP anuncia `portable_dsp_wav_tanh_saturation` cuando la biblioteca instalada lo ofrece. Windows probó tres DLL: con tanh, con solo recorte duro y anterior a ambos. La ruta nueva de tanh coincidió byte a byte con la CLI directa con tamaños de bloque distintos. Se comprobaron la ausencia de la herramienta con bibliotecas antiguas, el rechazo de un techo inválido y la conservación de WAV existentes. El lanzamiento formal seguía en pausa. [Ejemplo de invocación MCP](../sdk/portable-dsp/README.md#standalone-tanh-saturation-over-mcp)

Después se pasaría la salida tanh a un inspector WAV independiente para cotejar el pico y RMS con el PCM medido.

<a id="tanhサチュレーションをpcm16-wavに適用する"></a>
## Aplicar saturación tanh a un WAV PCM16

Desde develop 9beb5812, una CLI aplica tanh independiente a WAV PCM16 y ofrece una descripción legible por máquina. Windows superó dos pruebas WAV de tanh, tres WAV de recorte duro existentes y las regresiones MCP locales. Con drive 2, ceiling 0,5 y mix 0,5 se midieron ±20 439, ±10 335 y ±5834, con salida idéntica byte a byte en bloques de uno y dos cuadros. Una DLL anterior a tanh o una mezcla inválida no generó WAV. El lanzamiento formal seguía en pausa. [Instrucciones de la CLI WAV con tanh](../sdk/portable-dsp/README.md#standalone-tanh-saturation-wav)

Después se haría accesible el procesamiento tanh de WAV desde MCP local solo con una biblioteca compatible.

<a id="ハードクリップとtanhの入出力を図で比較する"></a>
## Comparar en una gráfica las curvas de recorte duro y tanh

Desde develop 686ed2a8, el procedimiento mide 257 puntos de −1 a +1 con la misma biblioteca Float32 instalada y crea un SVG con las curvas original, recortada y tanh. Una entrada de 0,25 dio 0,375 con recorte duro y aproximadamente 0,315398544 con tanh. Su error absoluto máximo frente a una fórmula exponencial independiente fue de unos 2,97×10⁻⁸. Dos generaciones del SVG en Windows coincidieron byte a byte y cada curva tuvo 257 puntos. Se comprobaron los enlaces desde cinco README y la visualización de la figura. El lanzamiento formal seguía en pausa. [Curvas medidas y comando de reproducción](../sdk/portable-dsp/README.md#measured-saturation-curves)

Después se reutilizaría el procesamiento PCM16 para una CLI WAV de tanh con entrada y salida legibles por máquina.

<a id="独立pythonからtanhサチュレーションを使う"></a>
## Usar la saturación tanh desde Python independiente

Desde develop 6baa8c43, Python expone `TanhSaturator`. En Windows, las DLL instaladas nueva y antigua superaron tres pruebas de tanh, tres de recorte duro y tres de WAV. El ejemplo transformó ±0,25 en aproximadamente ±0,315398544. Con la DLL antigua se informó de que tanh no estaba disponible y siguió funcionando el recorte duro. También pasaron DSP independiente y CLAP en GitHub Actions 47485400039. La comprobación completa de documentación aún tenía traducciones pendientes. El lanzamiento formal seguía en pausa. [Uso desde Python](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Después se medirían ambas operaciones con la misma biblioteca instalada y se compararían las curvas en un SVG.

<a id="独立c-apiからtanhサチュレーションを呼ぶ"></a>
## Llamar a la saturación tanh mediante la API C independiente

Desde develop 0ba6b21e, la ABI 1 exporta `portable_dsp_c_process_tanh_saturation`. Windows superó 14 CTest nativos y uno desde C con la biblioteca instalada. Se comprobaron la simetría con ±0,25, los búferes vacíos y la conservación de la entrada ante valores no finitos. Se conservaron las 38 exportaciones y solo se añadió la nueva función. El lanzamiento formal seguía en pausa. [Uso de la API C](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Después se ejecutaría desde Python y se medirían las curvas de entrada y salida del recorte duro y de tanh instalados.

<a id="独立cライブラリにtanhサチュレーションを追加する"></a>
## Añadir saturación tanh a la biblioteca C++ independiente

Desde develop 158df102, la señal procesada admite una curva tanh con mezcla ajustable de la señal original. Clang 23.1.6 en Windows pasó 14 CTest nativos y dos CTest con la biblioteca instalada, para recorte duro y tanh. Las muestras estéreo de escucha fueron ±0,7498323, ±0,3153985 y ±0,1780293. Se comprobaron la división en bloques dentro de una compilación, los búferes por canal y la detención ante entradas no finitas. El lanzamiento formal seguía en pausa. [Ajustes y ejemplo de C++](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Después se añadiría tanh independiente a la ABI C y se comprobaría la compatibilidad con los consumidores existentes.

<a id="ハードクリップ前後のピークとrmsを別のツールで比較する"></a>
## Comparar pico y RMS antes y después del recorte duro con otra herramienta

Desde develop 116936e7, un ejemplo pasa el WAV recortado a otro proceso de inspección que devuelve pico y RMS para el mismo intervalo. Pasaron las pruebas MCP locales de Windows con DLL nuevas y antiguas. Con la DLL nueva, el canal izquierdo de los dos primeros cuadros pasó de pico 1,0 a 0,75 y de RMS 0,790569 a 0,637377. El último cuadro se comparó en una ventana aparte. El WAV original coincidió byte a byte. GitHub Actions 47484790251 aprobó el DSP independiente en tres sistemas, incluido el enlace Python anterior. El lanzamiento formal seguía en pausa. [Ejemplo de procesamiento y medición](../sdk/portable-dsp/README.md#compare-standalone-hard-clip)

Después se reutilizarían la validación de E/S Float32 y la mezcla con la señal original para añadir saturación tanh a C++ independiente.

<a id="ローカルmcpからハードクリップを呼ぶ"></a>
## Llamar al recorte duro mediante MCP local

Desde develop e75a9e06, MCP local ofrece `portable_dsp_wav_hard_clip` si la biblioteca C independiente lo admite. Las pruebas en Windows usaron tres versiones de DLL. La nueva devolvió el mismo WAV y metadatos que la CLI directa con bloques de tamaño distinto. Se comprobaron los techos inválidos, el rechazo de sobrescrituras y la ausencia de la herramienta con DLL antiguas. El lanzamiento formal seguía en pausa. [Invocación mediante MCP local](../sdk/portable-dsp/README.md#standalone-hard-clip-over-mcp)

Después se pasarían ambos WAV a un inspector independiente para comparar los cambios de pico y RMS.

<a id="pcm16-wavにハードクリップをかける"></a>
## Aplicar recorte duro a un WAV PCM16

Desde develop fb5bc8af, una CLI aplica recorte duro a WAV PCM16 con Portable DSP independiente y devuelve ajustes y resultados en JSON. En Windows pasaron tres pruebas WAV y tres del adaptador básico. Con drive 2, ceiling 0,5 y mix 0,5, las muestras ±24 576, ±12 288 y ±6144 coincidieron con bloques de 1, 2 y 4096 cuadros. Rechazar un WAV truncado no creó salida. Se verificaron la conservación del original y el rechazo de sobrescrituras. El lanzamiento formal seguía en pausa. [Uso de la CLI para WAV](../sdk/portable-dsp/README.md#standalone-hard-clip-wav)

Después se anunciaría la operación en MCP local solo si la biblioteca instalada ofrece la función.

<a id="独立pythonからハードクリップを使う"></a>
## Usar el recorte duro desde Python independiente

Desde develop 675b2d3f, un ejemplo de la biblioteca estándar de Python llama al recorte duro de Portable DSP instalado. En Windows pasaron tres pruebas de recorte duro y cuatro de ganancia. Solo cambió la parte seleccionada del búfer Float32 y la entrada inválida la dejó intacta. Una DLL anterior informó de la función ausente y conservó la ganancia existente. El lanzamiento formal seguía en pausa. [Ejemplo de Python](../sdk/portable-dsp/README.md#standalone-hard-clip)

Después se añadiría una CLI de WAV PCM16 para que herramientas externas consumieran la descripción y la salida del mismo proceso.

<a id="独立c-apiにハードクリップを追加する"></a>
## Añadir recorte duro a la API C independiente

Desde develop 4e14884c, C ofrece `portable_dsp_c_process_hard_clip`. En Windows pasaron 13 CTest nativos y uno de un consumidor C con la biblioteca instalada. Se comprobaron la salida estéreo, techos inválidos y la conservación de la entrada ante valores no finitos. Se mantuvieron 37 exportaciones y se añadió solo una. La ABI sigue en 1. El enlace Python y la CI alojada quedaban para otra comprobación. El lanzamiento formal seguía en pausa. [API C y ajustes](../sdk/portable-dsp/README.md#standalone-hard-clip)

Después se llamaría desde el adaptador Python independiente y se comprobarían las bibliotecas antiguas y los límites del búfer.

<a id="独立portable-dspでウェット信号をハードクリップする"></a>
## Aplicar recorte duro a la señal procesada con Portable DSP independiente

Desde develop a5cc9622, el procesamiento C++ admite excitación, techo de la señal procesada y mezcla con la señal original. Clang 23.1.6 en Windows pasó 13 CTest nativos y la prueba C++ independiente con la biblioteca instalada. Se comprobaron umbral, división en bloques, E/S por canal y conservación de entrada con valores no finitos. En el ejemplo, la entrada ±1 pasó a ±0,75. Tras regenerar enlaces, GitHub Actions 47483668296 aprobó los paquetes SDK aislados en tres sistemas. La comprobación completa de documentación de Ubuntu aún tenía traducciones pendientes. El lanzamiento formal seguía en pausa. [Instrucciones de recorte duro](../sdk/portable-dsp/README.md#standalone-hard-clip)

Después se expondría el mismo proceso mediante la ABI C y se comprobaría la compatibilidad con las exportaciones existentes.

<a id="生成した2小節のメロディーとベースを試聴する"></a>
## Escuchar dos compases de melodía y bajo generados

Desde develop 5542fba9, un ejemplo convierte ocho notas principales y seis de bajo del Core generado en posiciones de muestra y escribe WAV con Portable DSP independiente. A 112 BPM el segundo compás empieza en el cuadro 102 857 y la salida PCM16 estéreo a 48 kHz tiene 205 714 cuadros. Los WAV coincidieron con bloques de 257 y 4096 cuadros y silencio al final de cada compás. En Windows pasaron cinco pruebas de escucha de Harmony y Phrase, incluido que un Core vacío no produce salida. Los DAW reales y otros sistemas seguían sin verificar. El lanzamiento formal seguía en pausa. [Instrucciones de escucha de dos partes](../../../MUSIC_GENERATION_ENGINE.es.md#audition-generated-phrase)

Después se implementaría el recorte duro de Portable DSP independiente y se comprobarían el umbral Float32 y la división en bloques.

<a id="mcpがライブラリごとに即時停止を公開する"></a>
## Anunciar la detención inmediata según la biblioteca en MCP

Desde develop feb5940c, las herramientas MCP locales mono, polifónica y de envío a retardo comprueban la detención de la biblioteca antes de ofrecer `note-choke`. En Windows se verificaron una DLL nueva, una polifónica anterior al evento y otra solo monofónica. Las tres herramientas con la DLL nueva dieron PCM16 en silencio desde el cuadro 3. Las DLL anteriores omiten el evento del esquema y lo rechazan con `invalid_request` sin crear WAV. Las conexiones remotas, los DAW reales y otros sistemas seguían sin verificar. El lanzamiento formal seguía en pausa. [Instrucciones de MCP local](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

Después se revisaría la CI de distribución tras la regeneración y se prepararía un ejemplo para escuchar la melodía y el bajo de Phrase con Portable DSP independiente.

<a id="phrase-apiリファレンスから2小節の実行例を開く"></a>
## Abrir el ejemplo de dos compases desde la referencia de Phrase

Desde develop 8e306e67 se regeneraron las referencias de Phrase para JavaScript, TypeScript y Python y sus ediciones en cuatro idiomas. Tras añadir el ejemplo, la CI detectó enlaces del índice que aún apuntaban al anterior. Pasaron las comprobaciones locales del índice de API, 168 páginas, 195 figuras y 2538 entradas de traducción. La CI alojada del commit seguía pendiente. El lanzamiento formal seguía en pausa. [Ejemplo de dos compases](../../../MUSIC_GENERATION_ENGINE.es.md#sequence-two-phrase-bars)

Después se ajustarían los eventos de detención inmediata que ofrece MCP a lo que realmente procesa la biblioteca compartida.

<a id="wavの発音プログラムで即時停止を使う"></a>
## Usar la detención inmediata de notas en un programa WAV

Desde develop 715593a5, el `note-choke` de JSON se aplica a la salida WAV y `--describe LIBRARY` indica los eventos admitidos por la biblioteca compartida real. Pasaron diez pruebas WAV en Windows y las regresiones MCP existentes. La nueva DLL detuvo en el cuadro 3. Con la antigua, la descripción solo mostró los eventos previos y no se creó un WAV cuando se rechazó el renderizado. La publicación dinámica en MCP quedó pendiente. La CI del ejemplo de dos compases reveló que había que regenerar el índice de referencia. El lanzamiento formal seguía en pausa. [Instrucciones de WAV](../sdk/portable-dsp/README.md#sine-voice-program-wav)

Después se regeneraría la referencia de API con el ejemplo nuevo y se reflejarían los eventos admitidos por cada biblioteca en el descubrimiento de MCP.

<a id="独立python音源からノートを即時停止する"></a>
## Detener notas de inmediato desde el instrumento Python independiente

Desde develop 5154f817, `SineEvent` de Python admite `note-choke`. En Windows pasaron seis pruebas monofónicas, cuatro polifónicas y ocho WAV existentes. Una nota en liberación se detuvo en el cuadro indicado y el grupo de una voz inició otra en ese mismo cuadro. Una DLL antigua de ABI 1 rechazó el evento conservando la salida y pudo seguir procesando notas normales. WAV JSON, MCP y CLAP quedaban para después. El lanzamiento formal seguía en pausa. [Instrucciones de Python independiente](../sdk/portable-dsp/README.md#python-sine-voice)

Después se detectaría si una biblioteca compartida instalada por separado admite el evento sin intervenir en un instrumento activo.

<a id="インストール済みsdkで2小節の作例を検証する"></a>
## Verificar el ejemplo de dos compases con los SDK instalados

Desde develop d2fd1bad, la validación de distribución ejecuta el ejemplo de dos compases con paquetes npm y wheels de Python instalados por separado. Windows local completó la validación, con coincidencia de bytes y sin salida cuando fallaba el segundo compás. La ejecución previa 47481816902 de GitHub Actions aprobó CLAP en Windows y los paquetes aislados del SDK en tres sistemas. La CI alojada del ejemplo nuevo quedaba pendiente. La comprobación completa de documentación de Ubuntu aún tenía traducciones pendientes. El lanzamiento formal seguía en pausa. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481816902)

Después se verificaría la detención inmediata de notas en el adaptador Python independiente de Portable DSP.

<a id="c-abiからもノートを即時停止する"></a>
## Detener una nota de inmediato mediante la ABI C

Desde develop c5acbae0, los instrumentos C mono y polifónicos aceptan `PORTABLE_DSP_C_SINE_NOTE_CHOKE`. En Windows pasaron 12 CTest nativos y ocho pruebas WAV de Python existentes. El ejemplo C comprobó silencio desde el cuadro elegido, reutilización en ese cuadro y rechazo de ganancia distinta de cero. Las 37 exportaciones coincidieron entre DLL. La DLL anterior rechazó el evento sin sobrescribir la salida y la actual detuvo el sonido en el cuadro 3. Quedaban pendientes Python, CLAP y otros sistemas. El lanzamiento formal seguía en pausa. [Uso del instrumento desde C](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

Después se añadiría el mismo evento al adaptador Python independiente.

<a id="独立c音源にノートの即時停止を追加する"></a>
## Añadir la detención inmediata de notas al instrumento C++ independiente

Desde develop f3e9f611, `note_choke` detiene inmediatamente una nota activa o en liberación en el cuadro indicado. El grupo puede reutilizar la voz liberada para un evento posterior del mismo cuadro. Clang 23.1.6 en Windows pasó 12 CTest, incluidos ejemplos existentes de ABI C. Se verificaron posición de corte, otros ID, conservación ante entrada inválida y reutilización con una voz. La exposición en ABI C y CLAP y otros sistemas quedaban para otra etapa. El lanzamiento formal seguía en pausa. [Uso de la API C++ independiente](../sdk/portable-dsp/README.md#sine-voice-pool)

Después se añadiría este evento conservando la compatibilidad con la ABI C existente.

<a id="1小節のphraseを2小節のアレンジにつなぐ"></a>
## Encadenar Phrases de un compás en un arreglo de dos compases

Desde develop 14891bd2, un ejemplo de Core genera en orden compases de C y F. La voz principal, el bajo y la batería ocupan clips vacíos separados en cada compás. El segundo parte del Core validado tras el primero. En Windows los SDK escribieron 4311 bytes idénticos y Core Validator no emitió diagnósticos. Dos pruebas con ambos lenguajes comprobaron las posiciones de 38 eventos y la ausencia de un Core intermedio ante un clip inválido del segundo compás. Las transacciones OSTFP de varios compases y los Providers externos en directo quedaban para otro trabajo. El lanzamiento formal seguía en pausa. [Ejemplo de dos compases](../../../MUSIC_GENERATION_ENGINE.es.md#sequence-two-phrase-bars)

Después se revisaría la CI de distribución de SDK y CLAP en Windows y se verificaría el ejemplo de dos compases con SDK instalados de forma independiente.

<a id="windowsのclapビルドとharmonyの改行別照合を修正する"></a>
## Corregir la compilación de CLAP en Windows y cotejar Harmony con ambos finales de línea

En develop cebae3ae pasaron las tareas WAV independientes en Ubuntu, Windows y macOS. Desactivar la expansión de macros de los encabezados de Windows corrigió el fallo de compilación del host CLAP visto en CI. Con Clang local en Windows pasaron ocho CTest de CLAP y 33 verificaciones independientes del instrumento de ocho voces, con 11 omisiones y cero avisos. Harmony ahora comprueba 879 bytes con LF y 895 con CRLF para respetar la conservación de saltos del SDK. Pasaron 17 pruebas por lenguaje en JavaScript y Python. Los resultados alojados de la corrección estaban pendientes. La comprobación general de documentación tenía entradas por traducir. El lanzamiento formal seguía en pausa. [Resultados de CI de WAV independiente](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481581072)

Después se revisarían los resultados actualizados de Windows y se usaría la API existente para determinar cuándo se pueden encadenar con seguridad candidatos de Phrase de un compás.

<a id="windowsとmacosのciで単体zipからwav合成を検証する"></a>
## Verificar la síntesis WAV desde el ZIP independiente en la CI de Windows y macOS

Desde develop 0b07f9d5, las tareas de Windows y macOS extraen el ZIP de código independiente y prueban síntesis WAV con la ABI C instalada. En Windows local, Clang 23.1.6 y la nomenclatura DLL de MinGW pasaron ocho pruebas siguiendo el flujo. La ejecución 47479999418 de GitHub Actions confirmó las tareas Ubuntu de ZIP, WAV y MCP. Quedaban pendientes MSVC alojado y macOS. Otra prueba CLAP en Windows fallaba al compilar en tres usos de `std::min` del host que incluía `windows.h`. El lanzamiento formal seguía en pausa. [Resultados de verificación en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47479999418/job/145548411275)

Después se corregiría la compilación de Windows en `sdk/portable-dsp/examples/clap/host_test.cpp` y se revisarían los resultados WAV y CLAP de GitHub Actions.

<a id="wav合成のイベント領域をブロック単位で確保する"></a>
## Reservar por bloque el espacio de eventos para sintetizar WAV

Desde develop dd5d55d7, el renderizador WAV independiente de Portable DSP dimensiona el almacenamiento nativo según el bloque con más eventos. En Windows la versión anterior rechazaba 1024 eventos repartidos con 4096 bytes. Tras corregirla, los bloques de 16 y 64 cuadros produjeron el mismo PCM esperado. Concentrar los eventos en un bloque se rechazó sin salida. Pasaron ocho pruebas WAV y las regresiones MCP locales. Los dos WAV de escucha mantuvieron su anterior SHA-256 con 4096 bytes. Otros sistemas y DAW reales seguían sin verificar. El lanzamiento formal seguía en pausa. [Síntesis WAV con DSP independiente](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

Después se comprobaría qué tareas de CI ejecutaban las mismas pruebas WAV con Portable DSP instalado y se completarían las faltantes.

<a id="終止形と調を選んでportable-dspで試聴する"></a>
## Elegir una cadencia y una tonalidad para escucharlas con Portable DSP

Desde develop 9438eced, el ejemplo de escucha acepta `--ending` y `--mode`. Pasaron tres pruebas en Windows. La ABI C de Portable DSP independiente renderizó C, Am, F, C y Am, F, Dm, Am como dos WAV PCM16 estéreo de ocho segundos a 48 kHz. Cada WAV coincidió byte a byte con bloques de 257 y 4096 cuadros, con silencio al final de cada compás. C, F, G, C conservó su SHA-256 anterior. El límite anterior de 4096 bytes no inicializaba el grupo de voces en ese equipo, así que se documentaron los 65 536 bytes verificados. Otros sistemas y DAW reales seguían sin verificar. El lanzamiento formal seguía en pausa. [Pasos para reproducir la escucha](../../../MUSIC_GENERATION_ENGINE.es.md#audition-generated-harmony)

Después se calcularía la cantidad máxima de eventos por bloque en `sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py` para procesar secuencias largas y dispersas con el mismo límite de memoria.

<a id="和声候補で下属和音から主和音に着地する"></a>
## Cerrar un candidato de Harmony de subdominante a tónica

Desde develop 4225d969, `ending` de Harmony admite `plagal`. Las progresiones integradas son C, Am, F, C en do mayor y Am, F, Dm, Am en la menor natural. Tanto con Providers integrados como personalizados, la generación y aplicación comprueban la subdominante del tercer compás y la tónica del cuarto. En Windows pasaron la compilación de TypeScript, 112 pruebas de JavaScript y 99 de Python. Ambos SDK produjeron Core idénticos de 879 bytes sin diagnósticos y volvieron a leer los mismos acordes y posiciones en el OSTFP existente. La IA en directo y los DAW reales seguían sin verificar. El lanzamiento formal seguía en pausa. [Instrucciones para generar armonía](../../../MUSIC_GENERATION_ENGINE.es.md)

Después se elegirían la cadencia y el modo en `examples/sdk/preview-generated-harmony.py` para compararlos escuchando el WAV del Portable DSP independiente.

<a id="単体ソースzipからclapのビルドまで検証する"></a>
## Verificar la compilación de CLAP desde el ZIP independiente

El ZIP independiente de develop 7b9e8d47 contiene 107 archivos. Tras extraerlo se comprobaron las sumas y 31 enlaces locales distintos del README. Fuera del árbol Git, Windows compiló la biblioteca y el módulo CLAP opcional y pasó 11 CTest de biblioteca y ocho de CLAP. La CI independiente de Ubuntu pasó de copiar el árbol de trabajo a crear y extraer el ZIP y verificar las sumas. La CI posterior de Ubuntu seguía sin confirmar. El lanzamiento formal seguía en pausa. [ZIP independiente e instrucciones de compilación](../sdk/portable-dsp/README.md)

Después se añadiría un cierre de subdominante a tónica a los candidatos de Harmony, conservando la compatibilidad con las opciones existentes.

<a id="portable-dspの単体ソースzipを作る"></a>
## Crear un ZIP independiente del código de Portable DSP

Desde develop 9ee7d19f, `python tools/package_source.py --portable-dsp` empaqueta el código confirmado, la licencia MIT y los ejemplos en un ZIP independiente. Dos compilaciones del mismo commit dieron el mismo hash. Tras extraer fuera del árbol Git en Windows, pasaron 12 CTest de biblioteca, ocho de C++ y uno de C independientes. El ZIP existente `--edition` del mismo commit coincidió byte a byte con el empaquetador anterior. Se comprobaron 38 enlaces locales del README. El ZIP se creó solo de forma local. El lanzamiento formal seguía en pausa. [Instrucciones de compilación independiente](../sdk/portable-dsp/README.md)

Después se volvería a construir desde un commit que incluyera el cambio y se verificaría que el diagrama FIR del README se pudiera abrir solo con el archivo.

<a id="テンポが途中で変わるコード進行を試聴する"></a>
## Escuchar una progresión de acordes con cambio de tempo

Desde develop 3eab2eb4, las duraciones de los segmentos de tempo se acumulan como fracciones. Cambiar de 120 a 90 BPM a mitad del segundo compás produjo inicios exactos en los cuadros 0, 96 000, 208 000 y 336 000. Pasaron dos pruebas de reloj en Windows, incluido el rechazo de un límite entre muestras. El WAV estéreo de 464 000 cuadros coincidió byte a byte con bloques de 257 y 4096 cuadros. El lanzamiento formal seguía en pausa. [Ejemplo de escucha con cambio de tempo](../../../MUSIC_GENERATION_ENGINE.es.md#audition-generated-harmony)

Después se crearía un ZIP local independiente del código de Portable DSP y se verificaría su compilación y uso fuera del repositorio OSTF.

<a id="8ボイス音源の処理時間を参照ホストで測る"></a>
## Medir el tiempo del instrumento de ocho voces en el host de referencia

Desde develop e09fcfe1, se puede medir el mismo audio durante 20 000 bloques por ruta, con API independiente y CLAP, a 48 kHz y 256 cuadros. Tres ejecuciones en Windows Core i5-6600 con ocho notas CLAP activas dieron medianas de 23,8–24,0 µs y percentiles 99 de 62,2–148,3 µs. En cada ejecución, 29–34 bloques superaron los 5,333 ms del período de búfer y el máximo de CLAP durante la emisión fue 17,456 ms. Las salidas coincidieron y pasaron ocho CTest de CLAP. Se midió en un hilo normal del host de referencia. Los DAW reales quedaron sin verificar. El lanzamiento formal seguía en pausa. [Reproducción y mediciones en cuatro idiomas](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

Después se comprobaría el reloj de escucha de Harmony con cambios de tempo para verificar la correspondencia entre Source Tick de OSTF y cuadros de muestra de DSP independiente.

<a id="独立した8ボイスのclap音源を追加する"></a>
## Añadir un instrumento CLAP independiente de ocho voces

Desde develop c2235cf1, un ID CLAP propio identifica un módulo que usa ocho voces de Portable DSP instalado. La primera compilación de Windows no cargó por faltar un ajuste de enlace estático. Tras corregirlo pasaron los ocho CTest de CLAP. El host comprobó A4 y E5 a la vez, liberar solo una nota, mantener la forma de onda al añadir una novena y restaurar la ganancia. El validador polifónico independiente registró 33 aprobadas, 11 omitidas y cero fallos o avisos. No se midieron la operación y la carga en DAW reales. El lanzamiento formal seguía en pausa. [Especificación del instrumento de ocho voces](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

Después se cronometrarían el instrumento directo y el adaptador CLAP con bloques repetidos de 256 cuadros en el host de referencia.

<a id="同時発音数を超えたときの処理を選べるようにする"></a>
## Elegir una política al superar el límite de voces

Desde develop 1f41902e, la asignación C++ puede conservar las notas activas y omitir solo las nuevas al alcanzar el límite, y ofrece el recuento omitido. En Windows pasaron 12 CTest. Omitir dos solicitudes en la prueba monofónica coincidió exactamente con renderizar solo los eventos aceptados. Los eventos inválidos rechazaron el bloque sin cambiar el recuento ni la salida. La política predeterminada y la ABI C siguen rechazando el bloque completo. El lanzamiento formal seguía en pausa. [API de gestión del límite de voces](../sdk/portable-dsp/README.md#sine-voice-pool)

Después se conectaría esta política al CLAP polifónico y se comprobarían la carga y el sonido en un módulo distinto de la versión monofónica.

<a id="生成したコード進行を独立dspで試聴する"></a>
## Escuchar una progresión de acordes generada con DSP independiente

Desde develop 4dab0eec, la aplicación convierte los acordes C, F, G y C adoptados en Core en 24 eventos de inicio y fin para la escucha. A 120 BPM, PPQ 960 y 48 kHz, los inicios se convirtieron a cuadros exactos y se comprobó el silencio final de los acordes. En Windows, el DSP independiente de tres voces produjo un WAV estéreo de 384 000 cuadros y 1 536 044 bytes, idéntico con bloques de 257 o 4096 cuadros. Los cambios de tempo y los DAW reales quedaron fuera de las pruebas. El lanzamiento formal seguía en pausa. [Ruta de reproducción y escucha en cuatro idiomas](../../../MUSIC_GENERATION_ENGINE.es.md#audition-generated-harmony)

Después se definiría un módulo para estas voces separado de la versión preliminar monofónica de CLAP.

<a id="ローカルmcpから複数ボイスで和音を鳴らす"></a>
## Tocar un acorde polifónico mediante MCP local

Desde develop 97e8bc12, las herramientas incluyen `portable_dsp_wav_sine_voice_pool`. La DLL actual en Windows renderizó un acorde de un segundo que coincidió byte a byte con la CLI. Se comprobaron los esquemas de entrada y salida, los errores de voces y memoria y el rechazo de sobrescrituras. Las DLL monofónicas o sin instrumentos no muestran la herramienta. El lanzamiento formal seguía en pausa. [Campos y ejemplo de MCP](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

Después la aplicación convertiría una progresión de Music Generation Engine en eventos de nota para comprobar la escucha mediante DSP independiente.

<a id="jsonの複数ノートを一つのpcm16-wavにする"></a>
## Renderizar varias notas JSON en un solo WAV PCM16

Desde develop ab8aca1f, `--voice-pool` procesa listas de notas con posiciones absolutas y varias voces. El ejemplo estéreo de un segundo a 48 kHz contiene tres inicios para C, E y G y tres finales separados. Windows produjo WAV idénticos con bloques de 257 y 4096 cuadros. Pasaron siete pruebas directas de WAV y las regresiones MCP actuales. El fallo al asignar la tercera nota no dejó un archivo de salida. El lanzamiento formal seguía en pausa. [Ejemplo de JSON y comando](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

Después MCP local detectaría las DLL polifónicas y ofrecería una herramienta separada del comando monofónico.

<a id="pythonの独立アプリから複数ボイスを呼び出す"></a>
## Llamar a un instrumento polifónico desde una aplicación Python independiente

Desde develop eff80eb7, Python llama a `SineVoicePool` con ctypes de la biblioteca estándar. En Windows pasaron tres pruebas de grupo, cuatro monofónicas, seis WAV y las regresiones de MCP local con la DLL actual. Con dos notas activas se puede liberar y reutilizar una voz. Si se rechaza un bloque por falta de voces, se conservan estado y salida. Con una DLL anterior de ABI 1 solo monofónica se conserva el uso de la voz única y se informa expresamente de la ausencia del grupo. El lanzamiento formal seguía en pausa. [Ejemplo Python en cuatro idiomas](../sdk/portable-dsp/README.md#python-sine-voice-pool)

Después se añadirían un comando y un ejemplo de comprobación para renderizar notas superpuestas en posiciones absolutas de cuadros en JSON a WAV PCM16 polifónico.

<a id="複数ボイスの音源をc-abiから使う"></a>
## Usar un instrumento polifónico mediante la ABI C

Desde develop d4076e03, la ABI C 1 añade creación, renderizado, reinicio y liberación para varias voces. En Windows pasaron 12 CTest de biblioteca y una prueba independiente de instalación en C. El ejemplo C verificó dos notas simultáneas y la reutilización tras la liberación. Exceder la capacidad o el límite de memoria conservó la salida. La DLL de Windows retuvo 33 exportaciones y añadió cuatro. El lanzamiento formal seguía en pausa. [ABI C y ejemplo](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

Después se llamaría al mismo grupo de voces desde Python y se detectarían las DLL anteriores que solo admitían monofonía.

<a id="cの音源に同時発音数とノートidによるボイス割当を追加する"></a>
## Añadir polifonía y asignación por ID de nota al instrumento C++

Desde develop 4bfd664f, `SineVoicePool` asigna voces libres por ID de nota y las reutiliza al finalizar la liberación. Al preparar se configuran voces, capacidad de eventos y memoria. Si faltan voces o hay eventos inválidos, se rechaza el bloque y se conservan estado y salida. En Windows pasaron 12 CTest de biblioteca y ocho del consumidor de la instalación independiente. Todas las muestras coincidieron con las del ejemplo de tres voces fijas. Se comprobaron salida por canal, liberación entre bloques y reactivación del mismo ID. El tiempo máximo de procesamiento seguía sin medir. El lanzamiento formal seguía en pausa. [API y uso desde C++](../sdk/portable-dsp/README.md#sine-voice-pool)

Después se expondría la misma asignación mediante la ABI C independiente, conservando los símbolos existentes de ABI 1.

<a id="独立したcアプリで3音の和音を鳴らす"></a>
## Tocar un acorde de tres notas desde una aplicación C++ independiente

Desde develop a96cbd0b, un ejemplo toca C4, E4 y G4 en tres instancias de `SineVoice` y libera cada nota por su ID. En 128 cuadros a 48 kHz, procesar todo junto o en bloques de 17 dio muestras idénticas, acordes con las amplitudes y las fórmulas de envolvente de cada nota. En Windows pasaron ocho CTest de aplicación independiente. En esta ocasión se omitió la regresión de WAV. La asignación automática y la reutilización de voces quedaron para después. El lanzamiento formal seguía en pausa. [Diagrama de acordes, liberación y ejemplo](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

Después se diseñarían la asignación y liberación de varias voces para sustituir la asignación fija de cada nota.

<a id="2言語のホストから同じharmony-providerを使う"></a>
## Usar el mismo Provider de Harmony desde hosts en dos lenguajes

Desde develop f9e9cef3, el host Python puede usar el mismo Provider de Harmony en otro proceso. Pasaron dos pruebas entre hosts en Windows. Core con C, F, Dm y G adoptados obtuvo el mismo SHA-256 en ambos lenguajes. Cada host rechazó ID de respuesta incompatibles, finales distintos, salida por encima del límite y tiempos de espera agotados. Python lee la salida estándar hasta el límite y termina el proceso si lo supera. La conexión con IA real y otros sistemas seguían sin verificar. El lanzamiento formal seguía en pausa. [Ejemplos ejecutables en cuatro idiomas](../../../MUSIC_GENERATION_ENGINE.es.md#local-harmony-provider)

Después se combinarían varias voces de Portable DSP independiente en C++ para verificar acordes y liberaciones de notas individuales.

<a id="clap音源の出力ゲインを保存復元する"></a>
## Guardar y restaurar la ganancia de salida del instrumento CLAP

Desde develop 954ab220, el instrumento CLAP independiente guarda la ganancia de salida en un flujo de estado de 12 bytes y la restaura en otra instancia. Se comprobaron lecturas y escrituras cortas, entradas truncadas, identidad del módulo, valores inválidos y bytes finales sobrantes. La automatización durante el procesamiento no sobrescribió el valor restaurado, que se aplicó a la siguiente nota A4. El efecto de ganancia conservó sus bytes de estado. En Windows pasaron seis CTest de CLAP. El validador independiente registró 33 aprobadas, 11 omitidas y cero fallos o avisos. El guardado en un DAW real seguía sin verificar. El lanzamiento formal seguía en pausa. [Formato de estado en cuatro idiomas](../sdk/portable-dsp/README.md#clap-sine-instrument)

Después se retomaría Music Generation Engine para verificar el uso del mismo JSON del Provider externo de Harmony desde un host Python.

<a id="clap音源にホストから操作できる出力ゲインを追加する"></a>
## Añadir ganancia de salida controlada por el host al instrumento CLAP

Desde develop c5c8297a, el instrumento CLAP independiente expone `Output Gain` de 0 a 1. El host dinámico envió MIDI y cambios de ganancia en el mismo bloque. Comprobó cambios simultáneos en ambos canales, prioridad del último cambio en la misma posición, actualizaciones fuera del procesamiento, rechazo de eventos fuera de rango y fase tras quitar el silencio. En Windows pasaron seis CTest de CLAP. clap-validator 0.4.1 registró 28 aprobadas, 16 omitidas y cero fallos o avisos. Los DAW reales y el guardado de presets seguían sin verificar. El lanzamiento formal seguía en pausa. [Instrumento y ganancia de salida](../sdk/portable-dsp/README.md#clap-sine-instrument)

Después se guardaría la ganancia de salida en el estado CLAP y se restauraría en una instancia nueva mediante el host dinámico.

<a id="別プロセスのharmony候補を既存のsdkで検証する"></a>
## Validar candidatos de Harmony de otro proceso con el SDK existente

Desde develop 9a758baa, un host JavaScript envía un contexto reducido de tonalidad y compás a un proceso Python independiente y valida los cuatro grados que devuelve como un Provider de Harmony existente. El host conserva los bytes originales, identificadores e intervalos protegidos. En Windows pasaron el ejemplo y dos regresiones, con los acordes C, F, Dm y G. Se rechazaron ID de correlación distintos, finales incorrectos, salida superior a 4 KiB y espera de tres segundos. Las API públicas y los esquemas normativos no requirieron cambios. Quedaban sin verificar los servicios reales y otros sistemas. El lanzamiento formal seguía en pausa. [Diagrama de diseño y pasos reproducibles en cuatro idiomas](../../../MUSIC_GENERATION_ENGINE.es.md#local-harmony-provider)

Después se revisaría cómo exponer parámetros en el instrumento CLAP independiente de Portable DSP y se verificaría su primera operación controlada por el host.

<a id="ローカルmcpで音源とディレイを一度に処理する"></a>
## Procesar un instrumento y su retardo juntos con MCP local

Desde develop 3107789b, MCP local ofrece `portable_dsp_wav_sine_delay_send` con la lista de notas y los ajustes de retardo. En Windows pasaron las regresiones stdio de la DLL actual, la inspección WAV independiente y las pruebas con dos DLL anteriores. El ejemplo de ocho cuadros dio bytes WAV idénticos con bloques de un cuadro por MCP y tres por CLI directa. Se comprobaron el rechazo de retardo o ganancia fuera de rango, las sobrescrituras y rutas fuera del directorio de audio y la ausencia de la herramienta con bibliotecas anteriores. El lanzamiento formal seguía en pausa. [Argumentos e instrucciones en cuatro idiomas](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

Después se estudiaría una conexión a procesos locales para Providers externos de Music Generation Engine que reutilizara la generación y validación de candidatos.

<a id="pythonから音源とディレイを一つのwavへ書き出す"></a>
## Exportar un instrumento y un retardo a un solo WAV desde Python

Desde develop ff5b2ca3, el instrumento y el retardo fijo de la ABI C suman señal directa y retorno antes de escribir PCM16. En Windows pasaron seis pruebas de renderizado directo y las regresiones MCP existentes. La salida de ocho cuadros coincidió con el ejemplo C++. Se verificaron la saturación tras la suma y el rechazo de ganancias inválidas y sobrescrituras. El ejemplo estéreo de un segundo, con 1920 cuadros de retardo, produjo el mismo WAV con bloques de 257 y 4096 cuadros. Quedaba sin confirmar la CI de otros sistemas. El lanzamiento formal seguía en pausa. [Entrada, salida e instrucciones legibles por máquina](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

Después se ofrecería la mezcla como herramienta separada de MCP local para elegir entre renderizar solo el instrumento o mezclarlo con retardo.

<a id="独立アプリで音源とディレイをミックスする"></a>
## Mezclar un instrumento y un retardo en una aplicación independiente

Desde develop 89400a3a, un ejemplo C++ con Portable DSP instalado mezcla señal directa y retorno de retardo. Las muestras coincidieron al procesar ocho cuadros estéreo a 48 kHz de una vez o en bloques de 3, 3 y 2. Ambos canales dieron −0,375 en el cuadro 3 y solo quedó el retorno de 0,125 en el cuadro 7. En Windows Clang 23.1.6 pasaron ocho CTest de la aplicación independiente, incluida la regresión WAV. Quedaba sin confirmar la CI de otros entornos. El lanzamiento formal seguía en pausa. [Flujo de señal y ejemplo ejecutable](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

Después se reproduciría el mismo procesamiento con la ABI C instalada y las herramientas WAV de Python existentes antes de ampliar el comando MCP.

<a id="clapリミッターで非正規化数を処理しホスト設定を復元する"></a>
## Procesar subnormales y restaurar los ajustes del host en el limitador CLAP

Desde develop ff33986d, los subnormales Float32 se tratan como cero solo dentro de la devolución de llamada de audio x86-64. En Windows clap-validator 0.4.1 reprodujo una advertencia de ralentización de 3,22 veces en una de cinco ejecuciones anteriores a la corrección y en ninguna de las cinco posteriores. La nueva prueba de host fallaba antes y después verificó silencio tras la latencia y la restauración de ajustes de coma flotante con éxito y con error. Pasaron seis CTest de CLAP y 11 de biblioteca independiente. Faltaban mediciones en otras arquitecturas y en un DAW real. El lanzamiento formal seguía en pausa. [Especificación del limitador CLAP](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

Para Portable DSP independiente, después se conectaría el instrumento a efectos y a un mezclador existentes en un ejemplo y se comprobarían los límites del procesamiento.

<a id="ostfpにリードベースドラムをまとめて反映する"></a>
## Aplicar juntos el solista, el bajo y la batería a OSTFP

Desde develop 41fe89be, TypeScript/JavaScript y Python permiten aplicar candidatos de Phrase juntos a un OSTFP existente. La API conserva tres rutas de mezcla y los adjuntos y actualiza las referencias de hash del Manifest para Score y Production. Rechaza discrepancias en el ZIP o Core integrado, cambios en el tercer candidato y proyectos con Audio Model. En Windows pasaron la compilación de TypeScript, 111 pruebas de JavaScript y 98 de Python. Las salidas de 5975 bytes coincidieron y Validator no emitió diagnósticos. El lanzamiento formal seguía en pausa. [Ejemplo y guía de API en cuatro idiomas](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Después se volvería a medir el procesamiento de señales subnormales del limitador CLAP independiente con clap-validator para reproducir el aviso previo. La comunicación con Providers externos y Phrase de varios compases quedarían para más adelante.

<a id="別のローカルmcp接続で発音と無音の区間を測る"></a>
## Medir notas y silencio mediante otra conexión MCP local

Desde develop 2b0078ab, un ejemplo pasa el nombre del WAV del renderizador a un servidor de inspección independiente. En Windows pasaron todas las regresiones MCP y cuatro pruebas de renderizado directo. Con ocho cuadros se verificaron pico, posición de pico y RMS por canal. El ejemplo de un segundo coincidió con el WAV de la CLI. De 20 ventanas de 50 ms, las de 450–500 ms y 950–1000 ms tuvieron pico y RMS cero. Los dos intervalos sonoros alcanzaron 0,25. Quedaba sin confirmar la CI de Linux. El lanzamiento formal seguía en pausa. [Instrucciones y gráfico de medición en cuatro idiomas](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

Después se revisaría la adopción de Melody en `sdk/typescript/src/package.ts` y `sdk/python/src/ostf_sdk/_package.py` y se definiría cómo aplicar las tres partes de Phrase al OSTFP conservando las rutas.

<a id="ローカルmcpから発音リストをwavにする"></a>
## Renderizar una lista de notas a WAV mediante MCP local

Desde develop 60ef12a6, el adaptador stdio ofrece `portable_dsp_wav_sine_voice` con la lista de notas como argumento JSON. Las pruebas MCP en Windows pasaron con la DLL actual y dos DLL anteriores de ABI 1. Ocho cuadros estéreo coincidieron byte a byte con el WAV de la CLI directa. La herramienta rechazó sobrescrituras y rutas fuera del directorio de audio y no se anunció con DLL antiguas. El lanzamiento formal seguía en pausa. [Guía de MCP local](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

Después se conectaría el inspector WAV independiente para que el cliente pudiera medir las muestras generadas mediante otra conexión.

<a id="jsonの発音リストを単独でwavに書き出す"></a>
## Exportar una lista JSON de notas a WAV con una herramienta independiente

Desde develop 6d2b2353, una CLI independiente recibe eventos de nota en cuadros absolutos y devuelve WAV PCM16 y un resultado legible por máquina. En Windows pasaron cuatro pruebas específicas, 27 existentes de PCM16 y las regresiones de MCP. El ejemplo estéreo de un segundo a 48 kHz tuvo 48 000 cuadros, cuatro eventos y 192 044 bytes. El WAV coincidió con bloques de 257 y 4096 cuadros. Se comprobaron orden de eventos, WAV vacío, planes inválidos, claves JSON duplicadas y conservación de archivos existentes. [Comando y ejemplo JSON en cuatro idiomas](../sdk/portable-dsp/README.md#sine-voice-program-wav)

Después se pasaría el mismo JSON como argumento de MCP local y se verificaría la coincidencia byte a byte con la CLI. El lanzamiento formal seguía en pausa.

<a id="独立したpythonアプリで単音音源を使う"></a>
## Usar un instrumento monofónico en una aplicación Python independiente

Desde develop f8658da6, un ejemplo ejecutable llama al instrumento monofónico de Portable DSP con ctypes de Python. Pasaron cuatro pruebas del instrumento en Windows, incluida la notificación de símbolos de instrumento ausentes en la ABI 1 antigua. La DLL instalada generó ocho cuadros con las amplitudes esperadas. Pasaron 31 pruebas de efectos existentes con el adaptador compartido y las regresiones de MCP. Se omitieron dos pruebas opcionales de otra DLL antigua. [API e instrucciones de Python](../sdk/portable-dsp/README.md#python-sine-voice)

Después se escribiría WAV PCM16 en modo independiente desde una lista de notas legible por máquina con posiciones de cuadro absolutas. El lanzamiento formal seguía en pausa.

<a id="独立したcアプリから単音音源を呼ぶ"></a>
## Llamar a un instrumento monofónico desde una aplicación C independiente

Desde develop 3c60d6c4, la ABI C 1 admite crear, renderizar, reiniciar y liberar el instrumento. Clang 23.1.6 en Windows pasó 11 CTest de biblioteca y uno de un consumidor C que solo usa los archivos instalados. La DLL conservó 29 símbolos y exportó cuatro más. El ejemplo C comprobó el inicio y la liberación estéreo, el rechazo a Nyquist, los límites de capacidad de eventos y la conservación de la salida ante eventos inválidos. [API C y ejemplo en cuatro idiomas](../sdk/portable-dsp/README.md#c-abi-sine-voice)

Después se usaría el mismo instrumento desde Python para comprobar la detección de la función con bibliotecas antiguas de ABI 1. El lanzamiento formal seguía en pausa.

<a id="独立clapインストラメントでmidiから発音する"></a>
## Tocar notas MIDI en un instrumento CLAP independiente

Desde develop d5562c4a, un instrumento CLAP estéreo independiente usa Portable DSP instalado. Clang 23.1.6 en Windows con CLAP 1.2.7 pasó seis CTest: A4 a 48 kHz, ignorar la liberación de nota de otro canal, liberar con velocidad cero y reiniciar. La primera validación detectó que el instrumento no se activaba a bajas frecuencias de muestreo. Tras la corrección funcionó a 8 kHz y omitió solo las notas que alcanzaban o superaban Nyquist. clap-validator 0.4.1 registró 19 aprobadas, 25 omitidas y cero fallos o avisos para el instrumento. [Entrada MIDI y código del instrumento en cuatro idiomas](../sdk/portable-dsp/README.md#clap-sine-instrument)

Los DAW de producción y el rendimiento en tiempo real seguían sin verificar. El limitador CLAP existente volvió a pasar CTest y el validador independiente avisó una vez de lentitud con entradas subnormales. Después se añadiría la ABI C del instrumento y se estudiaría esa lentitud por separado. El lanzamiento formal seguía en pausa.

<a id="単音音源をチャンネル別バッファーに出力する"></a>
## Renderizar un instrumento monofónico en búferes por canal

Desde develop 81811b6e, `SineVoice` admite salida Float32 por canal. Clang 23.1.6 en Windows superó 11 pruebas CTest de la biblioteca y seis de una aplicación independiente que usa la biblioteca instalada. Las dos disposiciones coincidieron y al cambiar entre bloques se conservaron la fase, el inicio y la liberación de las notas. Se rechazaron búferes solapados, cantidades de canales incompatibles y canales nulos, conservando la salida. [Ejemplo de salida por canal](../sdk/portable-dsp/README.md#standalone-sine-planar)

Después se crearía un instrumento CLAP independiente con esa salida y se probaría con eventos MIDI del host. El lanzamiento formal seguía en pausa.
