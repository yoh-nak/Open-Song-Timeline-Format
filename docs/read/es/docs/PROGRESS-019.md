<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-019.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-019.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-019.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-019.md)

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

[Todos los registros](PROGRESS.md) · 1801–1900

<a id="24ビットwavのdcオフセットを除去する"></a>
## Eliminar el desplazamiento DC de un WAV de 24 bits

Desde develop 275e9e49. La herramienta WAV autónoma conserva la media de cada canal PCM24 como fracción y la resta. La CLI en Windows comprobó valores intermedios positivos y negativos, recorte en ambos extremos, mono con número impar de bytes, estéreo de varios bloques, entrada vacía y protección de una salida existente. Una entrada con media corregida de 0 produjo en MCP la misma salida y mediciones que en CLI. El siguiente paso era investigar PCM con WAVE_FORMAT_EXTENSIBLE y definir condiciones de lectura que distingan el ancho del contenedor de los bits válidos. La publicación formal seguía en espera. [Corrección del desplazamiento DC](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

<a id="24ビットwavの極性を反転して飽和数を報告する"></a>
## Invertir la polaridad de un WAV de 24 bits e informar la saturación

Desde develop 3ccae5b1. La herramienta WAV autónoma invierte la polaridad de todos los canales PCM24 o de uno seleccionado. La CLI en Windows comprobó la saturación en el extremo negativo y su recuento, la conservación de canales no seleccionados, varios bloques, dos inversiones sin saturación y entrada vacía. MCP invirtió solo el canal derecho. Al convertir a mono se observó un residuo de un paso causado por saturación y la cancelación de las muestras ordinarias. El siguiente paso era verificar la media racional, el redondeo y la saturación al eliminar el desplazamiento DC de PCM24. La publicación formal seguía en espera. [Procedimiento de inversión de polaridad](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

<a id="24ビットの左右を平均してモノラルにする"></a>
## Promediar los canales estéreo de 24 bits a mono

Desde develop 4ddbb716. La conversión a mono de la herramienta WAV autónoma conserva la profundidad PCM24. La CLI en Windows comprobó cancelación entre canales, valores intermedios positivos y negativos, escala completa, entrada vacía, límites de bloque y rechazo de entrada mono. MCP validó una salida de tres cuadros y el pico medido. Pasaron las pruebas existentes. El siguiente paso era añadir inversión de polaridad PCM24 y verificar la inversión de un solo canal y la saturación en el extremo negativo. La publicación formal seguía en espera. [Procedimiento para convertir a mono](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

<a id="24ビットwavの前後をトリムして元の位置を記録する"></a>
## Recortar los extremos de un WAV de 24 bits y registrar la posición original

Desde develop c161949a. La herramienta WAV autónoma recorta los extremos de PCM24 y devuelve el inicio original y el total de cuadros. La CLI en Windows verificó la exclusión de cuadros justo en el umbral de ±1, mono de longitud impar, límites de bloque estéreo, silencio dentro del intervalo y entradas silenciosas o vacías. MCP registró el cuadro inicial 1 del original y pasó el resultado a un fundido posterior conservando la profundidad de bits. El siguiente paso era promediar estéreo PCM24 a mono y comprobar redondeo en valores intermedios y cancelación. La publicación formal seguía en espera. [Procedimiento de recorte](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

<a id="24ビットwavにフェードをかける"></a>
## Aplicar fundidos a un WAV de 24 bits

Desde develop 8e012b8c. Los fundidos lineales de la herramienta WAV autónoma conservan la profundidad PCM24. La CLI en Windows comprobó mono de longitud impar, entrada vacía, igualdad de bytes sin fundidos y estéreo de 8,194 cuadros. Ambos fundidos estéreo atravesaron límites de bloques y todas las muestras coincidieron con un cálculo independiente. MCP verificó el pico medido y el esquema, y el WAV coincidió byte a byte con el de CLI. El siguiente paso era recortar los extremos PCM24 y confirmar que los fundidos posteriores pueden usar las posiciones originales. La publicación formal seguía en espera. [Procedimiento de fundidos](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

<a id="24ビットwavのピークを指定値にそろえる"></a>
## Normalizar un WAV de 24 bits a un pico indicado

Desde develop de68e80f. La herramienta WAV autónoma normaliza a un pico objetivo conservando la profundidad PCM24. Las pruebas de CLI en Windows cubrieron el límite positivo, la escala completa negativa, las entradas silenciosas o vacías y los picos estéreo en distintos bloques de procesamiento. MCP verificó el pico medido y el número de recortes, y produjo un WAV idéntico byte a byte al de CLI. El siguiente paso era reutilizar la salida PCM24 en los fundidos y verificar extremos de intervalo y límites de bloque. La publicación formal seguía en espera. [Procedimiento de normalización](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

<a id="24ビットwavのゲインを調整する"></a>
## Ajustar la ganancia en un WAV de 24 bits

Desde develop c207b509. La herramienta WAV autónoma aplica ganancia fija conservando la profundidad PCM24. La CLI en Windows verificó la identidad de bytes con ganancia unitaria, el redondeo positivo y negativo a media ganancia, el recorte de tres muestras al duplicar la ganancia, el silencio total, la ganancia float32 máxima y estéreo de varios bloques. Los resultados y bytes WAV de MCP coincidieron con CLI. Pasaron las pruebas existentes, incluidas las de PCM16. El siguiente paso era conectar la normalización a un pico objetivo PCM24 con la misma operación de ganancia. La publicación formal seguía en espera. [Procedimiento de ganancia](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

<a id="24ビットステレオwavを左右に分けて再結合する"></a>
## Separar y recombinar un WAV estéreo de 24 bits

Desde develop 0eb0bac0. La selección de canales y la unión estéreo de la herramienta WAV autónoma admiten PCM24 de tres bytes. Separar y recombinar produjo el WAV original byte a byte con 4,103 cuadros y entrada vacía en la CLI de Windows, y con un ejemplo impar de tres cuadros en MCP. En CLI se verificaron el límite de bytes por segundo de salida y la mezcla de profundidades de bits. Pasaron las regresiones de análisis y procesamiento PCM16 en CLI y MCP. Quedó pendiente comprobar redondeo, saturación e informe de resultados al aplicar ganancia conservando el ancho PCM24. La publicación formal seguía en espera. [Separar y recombinar canales](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

<a id="24ビットwavをサンプル値を保って連結する"></a>
## Concatenar WAV de 24 bits conservando los valores de muestra

Desde develop b8c58313. La herramienta WAV autónoma concatena archivos PCM24 del mismo formato en orden de reproducción. Las pruebas de CLI en Windows cubrieron mono con cantidades pares e impares de bytes, estéreo de varios bloques y entrada vacía. Los dos intervalos extraídos del archivo resultante coincidieron byte a byte con sus respectivas entradas. Se rechazaron profundidades de bits diferentes antes de escribir, en ambos órdenes. En MCP se verificaron el esquema y los bytes de salida. El siguiente paso era verificar la separación y unión de canales PCM24. La publicación formal seguía en espera. [Procedimiento para concatenar WAV](../sdk/portable-dsp/README.md#append-one-wav-after-another)

<a id="24ビットwavの前後に無音を追加する"></a>
## Añadir silencio a ambos extremos de un WAV de 24 bits

Desde develop ea1a79e0. La herramienta WAV autónoma permite añadir silencio de la duración elegida antes y después del audio PCM24. La CLI en Windows comprobó mono de longitud impar, estéreo con silencio de varios bloques, entrada vacía y adición de cero cuadros. La extracción del intervalo original recuperó el WAV de origen. Se rechazaron solicitudes cuyos datos cabían, pero cuyo tamaño RIFF excedía el límite al incluir el relleno. MCP produjo los bytes esperados tanto al añadir silencio como al extraer el original, y pasaron las regresiones de CLI y MCP. El siguiente paso era concatenar archivos PCM24 del mismo formato y cotejar cada intervalo con su original. La publicación formal seguía en espera. [Procedimiento para añadir silencio](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

<a id="24ビットwavを逆再生用に書き出す"></a>
## Exportar un WAV de 24 bits para reproducirlo al revés

Desde develop e866b1d8. La herramienta WAV autónoma puede invertir el orden de los cuadros PCM24. La salida de CLI en Windows para tres cuadros mono, 8,201 cuadros estéreo y entrada vacía coincidió con WAV independientes. Al invertir dos veces se recuperaron los bytes originales. En MCP se comprobaron la ida y vuelta con tres cuadros y el esquema de salida. Pasaron las pruebas de CLI y MCP. El siguiente paso era añadir silencio a ambos extremos del PCM24 y tener en cuenta el relleno al calcular con el tamaño de cuadro y el límite RIFF. La publicación formal seguía en espera. [Procedimiento de exportación inversa](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

<a id="24ビットwavの指定区間を切り出す"></a>
## Extraer un intervalo de un WAV de 24 bits

Desde develop 547da118. La extracción WAV autónoma admite PCM24 de tres bytes. CLI, JSON local y MCP conservan los valores de muestra, profundidad de bits, frecuencia de muestreo y orden de canales. La CLI en Windows cubrió datos mono de longitud impar, intervalos vacíos, estéreo de varios bloques, solicitudes fuera de rango y protección de archivos existentes. Se verificó el esquema de salida MCP y la igualdad byte a byte con el WAV de CLI. Pasaron las pruebas PCM16 existentes. El siguiente paso era invertir los cuadros PCM24 con el mismo encabezado y comprobar los límites y el relleno. La publicación formal seguía en espera. [Procedimiento de extracción](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

<a id="独立wavツールで24ビットpcmを解析する"></a>
## Analizar PCM de 24 bits con la herramienta WAV autónoma

Desde develop 914d31db. CLI, JSON local y MCP analizan PCM entero de tres bytes en mono y estéreo. Pico, RMS, desplazamiento DC, factor de cresta y mediciones estéreo y Mid/Side usan 8,388,608 como escala completa. En Windows se comprobaron datos mono de longitud impar, lecturas que cruzan 4,096 cuadros, una diferencia de un paso entre canales, el desplazamiento DC frente a PCM16 y el rechazo de operaciones de salida PCM24. Pasaron las pruebas PCM16 existentes. Quedó pendiente revisar encabezados y relleno de bytes impares para preservar PCM24 al extraer intervalos. La publicación formal seguía en espera. [Procedimiento de análisis](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

<a id="通知待ちでも適用済みの結果を再取得する"></a>
## Recuperar un resultado aplicado mientras se espera la notificación

Desde develop 9fc65854. Un cliente autorizado puede recuperar el resultado confirmado de la misma solicitud con `sync: pending` mientras sigue pendiente la notificación de Project Sync. Las pruebas de referencia VST3 y CLAP en Windows comprobaron que no se repitiera la escritura, que se rechazaran cargas diferentes con el mismo ID y las consultas desde una conexión antigua, que se aplazaran nuevas ediciones y deshacer, y que se recuperara el resultado tras restablecer la notificación. Pasaron las regresiones de OSTFP, SQLite y Project Sync. El siguiente paso era verificar lectura y normalización PCM24 en el análisis WAV autónomo. Los transportes externos seguían sin verificar. La publicación formal seguía en espera. [Reproducir la comprobación](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="プラグインの読み取り中に切断された操作を止める"></a>
## Detener la operación si el cliente se desconecta durante la lectura del plugin

Desde develop 668784a3. El host de referencia común vuelve a comprobar la conexión y los permisos tras leer el estado del plugin. Al desconectar justo después de una lectura de VST3 o CLAP en Windows, se rechazaron las consultas al catálogo, la vista previa, la confirmación, la recuperación de resultados y deshacer. Se comprobaron el estado nativo, la revisión del proyecto y el historial de deshacer al producirse el rechazo. Pasaron las pruebas de OSTFP, SQLite y Project Sync. Quedó pendiente comprobar cómo la interfaz común distingue una notificación de sincronización pendiente de un resultado aplicado. Faltaba verificar DAW independientes y conexiones remotas. La publicación formal seguía en espera. [Reproducir la comprobación](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="処理前後のクレストファクターを比較する"></a>
## Comparar el factor de cresta antes y después del procesamiento

Desde develop df4faf1a. El factor de cresta se puede comparar en el mismo intervalo y las mismas ventanas. En un archivo real, la mitad de ganancia conservó la relación. Al duplicar la ganancia se recortó una muestra y la relación bajó de aproximadamente 1.8974 a 1.7888. La diferencia es null si una de las partes es silenciosa. Coincidieron los resultados de CLI y JSON local y pasaron las pruebas existentes, incluida la validación del esquema MCP. Quedó pendiente revisar PCM24 en el lector WAV autónomo. La publicación formal seguía en espera. [Procedimiento de comparación](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)

<a id="独立portable-dspでwavのクレストファクターを測る"></a>
## Medir el factor de cresta WAV con Portable DSP autónomo

Desde develop d921f7f7. Se puede obtener la relación pico/RMS de cada canal WAV PCM16 para una selección y por ventana. Un ejemplo estéreo de cinco cuadros dio √5 a la izquierda y √(5/2) a la derecha. Se comprobaron el silencio, una selección vacía y una última ventana corta. Coincidieron los JSON de CLI y MCP y pasaron las pruebas existentes de CLI, JSON local y MCP. El siguiente paso era comparar la relación en las mismas ventanas antes y después del procesamiento. La publicación formal seguía en espera. [Guía de análisis de Portable DSP](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

<a id="カタログ差分の読込失敗から再取得する"></a>
## Reintentar una lectura fallida de cambios de catálogo

Desde develop 5088a122. Se leyó un cambio del catálogo nativo VST3 o CLAP antes de fallar la lectura del otro. La respuesta unavailable omitió resultados parciales y el reintento entregó una vez cada cambio pendiente. Cambiar la suscripción durante la segunda lectura produjo closed tanto si la lectura tuvo éxito como si falló. Pasaron las regresiones de OSTFP, SQLite, deshacer y Project Sync para ambos formatos. El siguiente paso era medir el factor de cresta de un WAV a partir de pico y RMS en Portable DSP autónomo. La publicación formal seguía en espera. [Reproducir el reintento](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="閲覧権限のあるカタログだけ差分を取得する"></a>
## Obtener cambios de catálogo con permiso de lectura

Desde develop 918873a2. Los clientes suscritos del host de referencia pueden consultar cambios del catálogo. Se detectaron cambios de nombre en VST3 y CLAP sin avanzar la revisión de Project Sync. La respuesta omitió elementos sin permiso. En ambos sentidos se verificaron la consulta repetida, el reemplazo de la suscripción, la reconexión, la eliminación de un destino visible y la desconexión. Pasaron las regresiones de OSTFP, SQLite y Project Sync en ambos formatos. Quedó pendiente probar los fallos de lectura, la invalidación de la suscripción y el reintento durante una consulta. La publicación formal seguía en espera. [Reproducir la consulta de cambios](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="1つのプロジェクトで各デバイスのカタログ改訂を独立に扱う"></a>
## Mantener independientes las revisiones del catálogo de cada dispositivo

Desde develop ce5457ca. Con los dispositivos VST3 y CLAP de prueba abiertos juntos, cada notificación actualizó solo el catálogo de su emisor. El host rechazó su propuesta obsoleta y aplicó la propuesta ya previsualizada del otro dispositivo. La aplicación avanzó la revisión compartida del proyecto y rechazó propuestas antiguas. Deshacer restauró los bytes de estado de ambos dispositivos y mantuvo sus revisiones de catálogo independientes. Pasaron las regresiones de OSTFP, SQLite y Project Sync. Quedó pendiente detectar desde el cliente cambios autorizados del catálogo al margen de la revisión del proyecto. La publicación formal seguía en espera. [Reproducir con plugins de prueba](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="vst3のパラメーター名変更を共通カタログへ反映する"></a>
## Reflejar cambios de nombre de parámetros VST3 en el catálogo común

Desde develop 2cf5de8e, un módulo de prueba VST3 emite kParamTitlesChanged al restaurar estado. El host relee Recalled gain, incrementa en uno la revisión de catálogo y conserva el valor y la revisión de proyecto. Rechaza la propuesta antigua y Undo de una edición nueva restaura los bytes de estado. Pasaron la prueba equivalente CLAP, el audio VST3 normal y OSTFP, SQLite y Project Sync de ambos formatos. Después se comprobaría que un aviso de un dispositivo en el mismo proyecto no cambia la revisión de catálogo del otro. El lanzamiento formal seguía en pausa. [Pasos de reproducción VST3](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

<a id="clapのメタデータ通知でカタログ改訂を進める"></a>
## Actualizar la revisión del catálogo con avisos de metadatos CLAP

Desde develop e37949f5, un complemento CLAP de prueba cambia el nombre visible de Gain a Recalled gain al restaurar y emite juntos avisos de metadatos y valores. El host de referencia avanzó una revisión de catálogo y ambos SDK cotejaron el nombre nuevo. Se conservaron ganancia y revisión del proyecto y se rechazó la propuesta anterior. Otro aviso de valor dejó intacta la revisión de catálogo. Una edición nueva y su Undo permitieron cotejar los bytes originales. Pasaron 11 pruebas CLAP y regresiones de guardado y sincronización VST3/CLAP. Después se conectarían los cambios de título VST3 a la misma ruta. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

<a id="clapの状態復元で実機の値更新通知を受け取る"></a>
## Recibir avisos nativos de actualización al restaurar el estado CLAP

Desde develop 560c7e79, el host de pruebas CLAP informa al cliente del número de actualizaciones nativas de valores. Cada restauración válida produjo un CLAP_PARAM_RESCAN_VALUES. El estado dañado no causó aviso ni escritura. Al restaurar el 25% se conservaron las revisiones de catálogo y proyecto, se rechazó una propuesta antigua y se aplicó una nueva al 50%. Undo recuperó los bytes de estado del 25%. Pasaron diez pruebas CLAP y guardado VST3/CLAP, SQLite y Project Sync. Después se comprobarían por la misma ruta los avisos de metadatos y la revisión del catálogo. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#clap-value-rescan)

<a id="ローカルharmonyワーカーへ固定拍子を渡す"></a>
## Enviar el compás fijo a un proceso Harmony local

Desde develop f933dbf3, los ejemplos de proceso local de ambos SDK permiten elegir de forma explícita el protocolo 2. Otro proceso distinguió 3/4 y 6/8 de 2880 ticks y eligió la progresión según el compás. Se rechazaron respuestas de versión antigua y discrepancias entre compás y longitud. Con el proceso incluido, los hashes de Core en 6/8 coincidieron entre protocolos. Pasaron siete pruebas, incluido el protocolo 1 existente. Después se comprobarían en el host de referencia los avisos de actualización del catálogo de CLAP real. El lanzamiento formal seguía en pausa. [Ejemplo de proceso local](../../../MUSIC_GENERATION_ENGINE.es.md#local-harmony-provider)

<a id="harmony-providerへ固定拍子を渡す"></a>
## Enviar la indicación de compás fijo a un Provider de Harmony

Desde develop aec96133, ambos SDK envían el compás fijo en HarmonyGenerationContext.meter y distinguen 3/4 de 6/8 de igual duración. Un candidato anterior sin compás se puede aplicar tras cotejarlo con la partitura inicial; se rechaza un compás incompatible. Pasaron 145 pruebas JavaScript, 116 de Python y cinco del proceso local existente. Regenerar cuatro compases de 6/8 dio el mismo Core de 5622 bytes en ambos SDK y coincidió con el anterior. Después se añadiría una vía explícita de compás para procesos locales. El lanzamiento formal seguía en pausa. [Referencia de API](../sdk/API_REFERENCE.md)

<a id="固定68の4小節をコード生成から試聴までつなぐ"></a>
## Conectar generación de acordes y escucha en cuatro compases de 6/8 fijo

Desde develop 4a5ecddc, los ejemplos existentes de composición en ambos SDK usan una plantilla de 6/8 fijo. Con semilla 4, cada acorde de C, Dm, F, C dura 1440 Source Tick. Coincidió el Core de 5622 bytes con ocho notas principales, ocho de bajo y 32 golpes. Validator no dio diagnósticos. Portable DSP independiente renderizó 96 eventos en 288000 cuadros estéreo a 48 kHz, con WAV idénticos para bloques de 257 y 4096 cuadros. Pasaron siete pruebas de generación y composición y seis de escucha. Después se transmitiría el compás para distinguir 3/4 de 6/8 de igual duración en el Provider de Harmony. El lanzamiento formal seguía en pausa. [Diagrama y pasos de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="固定68の2小節を独立portable-dspで試聴する"></a>
## Escuchar dos compases en 6/8 fijo con Portable DSP independiente

Desde develop e6b1798f, los ejemplos de dos compases y de escucha de ambos SDK admiten 6/8 fijo. Coincidió el Core de 3397 bytes con cuatro notas de melodía, cuatro de bajo y 16 golpes. Ningún validador emitió diagnósticos. La ABI C independiente generó un WAV estéreo de 144000 cuadros a 48 kHz, idéntico byte a byte con bloques de 257 y 4096 cuadros. Pasaron seis pruebas de generación y cinco de escucha. Después se conectaría la generación de acordes con la escucha en 6/8 fijo en compose-offline de cuatro compases. El lanzamiento formal seguía en pausa. [Guía de generación y escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="カタログ更新後に旧undoの実機書き込みを止める"></a>
## Evitar la escritura de un Undo antiguo tras actualizar el catálogo

Desde develop 9884d42e, VST3 y CLAP en Windows confirmaron ganancia al 62,5% antes de cambiar la asignación de prueba. El Undo antiguo devolvió catalog-changed y conservó el estado nativo y la revisión. Una edición nueva al 12,5% usó el catálogo vigente y su Undo restauró exactamente los bytes del estado al 62,5%. Pasaron las pruebas existentes de OSTFP, SQLite y Project Sync. Después se generaría una Phrase de dos compases en 6/8 fijo con ambos SDK para escucharla con Portable DSP independiente. El lanzamiento formal seguía en pausa. [Prueba de referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="カタログ更新後の古いゲイン編集案を止める"></a>
## Bloquear propuestas de ganancia antiguas tras actualizar el catálogo

Desde develop ec01949e, los adaptadores VST3 y CLAP reprodujeron actualizaciones del catálogo tras la vista previa y tras la validación del host. Las revisiones antiguas devolvieron catalog-changed y los ID fuera del catálogo autorizado devolvieron denied. Ambos casos conservaron estado nativo, revisión y Undo. Una propuesta nueva con el mismo ID se pudo aplicar y deshacer. Pasaron las pruebas de audio real, OSTFP, SQLite y Project Sync de ocho pasos. Después se cotejarían un Undo antiguo y una edición nueva si el catálogo cambia tras Apply. El lanzamiento formal seguía en pausa. [Prueba de referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="意味idが同じ複数デバイスから操作先を選ぶ"></a>
## Elegir un destino cuando varios dispositivos comparten un ID semántico

Desde develop 670dafc6, si VST3 y CLAP exponen ganancia con el mismo ID semántico, el cliente espera a que se elija destino para proponer una edición. Se conservaron los bytes de ambos estados y la revisión 1. Las conexiones de solo lectura y sin acceso al destino tampoco propusieron cambios. Pasaron edición nativa tras la selección, Undo y las pruebas existentes de OSTFP, SQLite y Project Sync. Después se verificarían la nueva consulta y el rechazo si cambia la revisión del catálogo tras elegir destino. El lanzamiento formal seguía en pausa. [Prueba de referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="vst3とclapのゲインを意味idで見つける"></a>
## Encontrar la ganancia VST3 y CLAP por ID semántico

Desde develop 9eb0cbe8, ambos hosts publican la ganancia lineal de prueba con descripción, ID semántico y procedencia. El cliente coteja el significado y la unidad en el catálogo autorizado y propone con el ID propio del parámetro. En Windows, VST3 ID 17 y CLAP ID 0 verificaron la misma solicitud, audio al 25%, lectura y Undo. Pasaron los catálogos JavaScript y Python, guardado y restauración OSTFP, SQLite y Project Sync existentes. Seguían sin verificar vocabulario común, conexiones externas, DAW independientes, AU y AAX. Después se comprobaría que no se escribe al coincidir varios ID semánticos hasta elegir un destino. El lanzamiento formal seguía en pausa. [Prueba de referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="固定68のbassとphraseを生成する"></a>
## Generar Bass y Phrase en 6/8 fijo

Desde develop 733912f9, Bass genera una negra con puntillo para la fundamental y otra para la quinta. En el ejemplo a 480 PPQ empiezan en Source Tick 1440 y 2160 y duran 720 ticks. Se comprobaron los datos de pulso de 6/8 enviados a un Provider personalizado, la conservación de otras pistas y la reapertura de Phrase con dos notas de melodía, dos de bajo y ocho golpes. Los Core coincidieron byte a byte y no hubo diagnósticos. Pasaron 145 pruebas JavaScript y 116 de Python. El lanzamiento formal seguía en pausa. Después se comprobaría el límite operativo común entre formatos del host de referencia conforme al diseño multicomplemento. [Guía de generación](../../../MUSIC_GENERATION_ENGINE.es.md) · [Diseño de OSTF Tools](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="固定68のメロディーを付点四分音符2つで生成する"></a>
## Generar una melodía en 6/8 fijo con dos negras con puntillo

Desde develop 6cb56992, un clip vacío en 6/8 fijo admite la fundamental y la quinta durante un pulso cada una. El ejemplo de 960 PPQ comienza en Source Tick 2880 y 4320, con 1440 ticks por nota. Ambos SDK enviaron 6/8 y los intervalos de dos pulsos al Provider personalizado y generaron el mismo Core de 980 bytes. Reabrir un OSTFP de solo partitura dio el mismo Core sin diagnósticos de ambos validadores. Se rechazaron PPQ impares, zonas protegidas, cantidades de notas e intervalos incorrectos. Después se comprobaría Bass en 6/8 fijo con el mismo reloj. El lanzamiento formal seguía en pausa. [API de Melody](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

<a id="clap音源で1ブロックに128件の音量変更を処理する"></a>
## Procesar 128 cambios de volumen en un bloque en un instrumento CLAP

Desde develop 45804d58, los mismos eventos de volumen en DSP independiente y CLAP de ocho voces dieron salida idéntica en 128 bloques consecutivos de 256 cuadros a 48 kHz. El host Windows hizo tres ensayos con 20 000 llamadas por camino y ensayo. Las medianas de CLAP fueron 30,4–31,8 µs y P99 de 108,7–157,2 µs. Se superaron 5,33 ms 4, 4 y 1 veces. Pasaron la medición de Pitch Bend existente y las diez pruebas CLAP. Después se incorporaría el 6/8 fijo al generador Melody sin conexión. El lanzamiento formal seguía en pausa. [Condiciones y reproducción de la medición](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

<a id="独立clap音源で発音中のノートの音量を変える"></a>
## Cambiar el volumen de una nota activa en el instrumento CLAP independiente

Desde develop ea4a1c59, los instrumentos CLAP de una y ocho voces dirigen eventos de volumen con canal y tecla MIDI explícitos a `note_gain`. Se aplicaron 0,5, 2 y 0,5 a la ganancia derivada de velocidad, sin alterar la misma tecla en otro canal. Procesar 128 cuadros de una vez o por bloques de 64 coincidió muestra a muestra con DSP independiente. Un valor inválido conservó salida y estado. Pasaron diez pruebas CLAP en Windows. Después se medirían tiempo y salida bajo muchos eventos de volumen. El lanzamiento formal seguía en pausa. [Prueba con dispositivos reales](../sdk/portable-dsp/README.md#clap-sine-note-volume)

<a id="実機を元に戻せないときは旧セッションを終了する"></a>
## Cerrar la sesión antigua cuando no se puede restaurar el estado nativo

Desde develop e2985587, se hizo fallar la segunda restauración y también la reversión de la primera, tanto con VST3 y CLAP como con dos VST3 idénticos. El host no publicó ningún aviso y revocó suscripciones antiguas, consulta local, edición y recuperación de confirmaciones. Conservó exactamente el ZIP de revisión 14 y reabrió ambos estados desde él. La sesión nueva guardó una edición en revisión 15 y restauró el ZIP con Undo en la 16. Después se comprobaría el volumen por nota en el instrumento CLAP independiente de Portable DSP. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="再読込中に確定した新しい保存を保持する"></a>
## Conservar un guardado más reciente confirmado durante la recarga

Desde develop a32da9d8, los módulos reales restauraban la revisión 10 mientras otro proceso Node confirmaba la 11. Tanto VST3 con CLAP como los dos VST3 revirtieron el estado activo a los valores anteriores a la recarga y conservaron el ZIP de revisión 11 y la vista previa de sincronización. La sesión reabierta partió de la revisión 11, y la edición 12 seguida de Undo 13 restauró exactamente el ZIP ganador. Después se comprobaría la revocación de suscripciones y permisos cuando el propio rollback nativo falla. El lanzamiento formal seguía en pausa. [Pasos de reproducción](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="別プロセスが保存したostfpを複数デバイスに反映する"></a>
## Aplicar a varios dispositivos un OSTFP guardado por otro proceso

Desde develop 2433eb44, varios dispositivos pueden recargar el siguiente OSTFP guardado por otro proceso Node. Tanto con VST3 y CLAP reales como con dos VST3 iguales, al hacer fallar la segunda restauración también se revirtió la primera y se conservaron ZIP y revisión de sincronización. Un reintento correcto restauró ambos módulos antes de publicar una sola revisión. Undo tras editar restauró el ZIP del otro proceso. Después se probaría un guardado más reciente confirmado durante la restauración. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="同じvst3製品を2つ挿したときの状態を区別する"></a>
## Distinguir los estados de dos instancias del mismo producto VST3

Desde develop d01ba45d, el destino se puede indicar por ID de canal y de dispositivo. Dos instancias del mismo producto en un canal de Production verificaron guardados separados, Undo de la segunda y reapertura con módulos reales. Ambos SDK resolvieron las mismas referencias individuales. Undo conservó el primer valor y restauró el ZIP anterior al segundo guardado. Se rechazó asignar el mismo destino a dos instancias antes de restaurar. Pasaron guardado y automatización de VST3 y CLAP existentes. Después se aplicaría a todos los módulos abiertos un punto de control guardado por otro proceso. El lanzamiento formal seguía en pausa. [Pasos de reproducción](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

<a id="vst3とclapを同じostfpに保存する"></a>
## Guardar VST3 y CLAP en el mismo OSTFP

Desde develop 203a1f10, VST3 y CLAP reales comparten un punto de control OSTFP en SQLite. La prueba guardó VST3 al 50% y luego CLAP al 37,5%. Undo de CLAP restauró exactamente el ZIP anterior, con VST3 al 50%. Se conservaron la partitura, el WAV y el estado del otro dispositivo, y ambos SDK resolvieron las mismas referencias. Un valor no guardado en el otro dispositivo impidió publicar la vista, pero se mantuvieron tanto el ZIP confirmado como el valor. La edición y Undo también se verificaron tras reabrir. Después se identificarían por ID de dispositivo dos instancias del mismo producto. El lanzamiento formal seguía en pausa. [Pasos para dos dispositivos reales](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

<a id="複数デバイスの編集確定と同期ビュー発行をまとめる"></a>
## Unificar la confirmación de ediciones multidispositivo y la publicación de vistas

Desde develop 7a329955, Apply, Undo y publicación de vistas comparten ruta en el host de referencia con VST3 y CLAP reales. Vista previa, propuestas antiguas, operaciones tras desconexión y reintentos no emitieron revisión nueva. Al fallar la captura de vista, se conservaron el valor real y la última vista publicada y solo se reintentó la sincronización para entregar la nueva revisión. Pasaron las pruebas OSTFP existentes con 17 etapas por formato. La ruta común cubre cambios numéricos inmediatos en memoria. Después se unirían ambos formatos en un punto de control OSTFP y se comprobaría que guardar y deshacer conservan el otro dispositivo. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="複数デバイスの操作権限をproject-sync購読に結ぶ"></a>
## Vincular permisos multidispositivo a una suscripción de Project Sync

Desde develop 393da969, el host VST3 y CLAP vincula los permisos a la suscripción. Cambiar la suscripción de VST3 a solo título revocó lista, lectura, edición, recuperación de confirmaciones y Undo en la conexión antigua. Reconectar no recuperó los recibos anteriores. El cliente conectado leyó el resultado confirmado y editó y deshizo CLAP. Se cotejaron guardado OSTFP y Undo en 17 etapas por formato. El ejemplo publica la vista explícitamente tras confirmar. Después se unificarían confirmación y publicación y se comprobaría que los fallos o reintentos no emiten revisiones extras. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="接続ごとにデバイスの表示と編集結果を制限する"></a>
## Limitar la visibilidad de dispositivos y los resultados por conexión

Desde develop b7e8ad77, dos editores y un cliente de solo lectura se conectaron al mismo proyecto VST3 y CLAP. La visibilidad se limitó por cliente. Dos confirmaciones en el mismo VST3 con el mismo ID pudieron recuperarse por separado. Se rechazaron Undo ajeno, revisiones antiguas y ediciones de solo lectura, así como lista, lectura, reintentos y Undo del cliente desconectado. Un cliente restante deshizo VST3 y siguió editando y restaurando CLAP. Pasaron las pruebas directas, OSTFP, SQLite y Project Sync existentes. El lanzamiento formal seguía en pausa. Después se vincularían los clientes multidispositivo a suscripciones de Project Sync y se probarían cambios de alcance y revocación. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="1つのプロジェクトからvst3とclapのゲインを操作する"></a>
## Controlar la ganancia VST3 y CLAP desde un solo proyecto

Desde develop 1974b343, un solo host abrió VST3 y CLAP reales y el cliente JavaScript usó la misma secuencia de lista, vista previa, confirmación, lectura y Undo. Ambos formatos dieron audio al 25% y Undo devolvió el estado original. El otro dispositivo se mantuvo. Se rechazaron destinos ocultos, ID distintos, revisiones antiguas y Undo luego de revocar la escritura. Pasaron OSTFP, SQLite y Project Sync existentes. Las API públicas y el tratamiento del lanzamiento siguieron como en la etapa anterior. Después se separarían los permisos y resultados por usuario dentro del mismo proyecto. [Pasos de reproducción](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="保存済みの点の削除とundoを別toolに同期する"></a>
## Sincronizar la eliminación y Undo de un punto guardado con otro Tool

Desde develop 7ab2392a, Python, JavaScript y dos Tools VST3 reales compararon 12 etapas de eliminación, Undo, actualización competidora y nueva eliminación tras confirmar. Vista previa, permisos revocados, propuestas perdedoras, valores antiguos y solicitudes de eliminar el último punto no causaron lecturas adicionales. La selección CLAP se conservó y se comprobó el audio VST3 y CLAP y la sincronización de inserción y reemplazo. DAW independientes, AU y AAX quedaron sin verificar. El lanzamiento formal seguía en pausa. Después se usaría una entrada común del host VST3/CLAP para enumerar, consultar, editar y deshacer. [Pasos para reproducir la sincronización](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

<a id="実vst3-toolから保存済みの点を削除する"></a>
## Eliminar un punto guardado desde un Tool VST3 real

Desde develop 71aead03, la propuesta VST3 real usa el valor observado como `before` y `after: null` para eliminar el punto. Los bytes guardados coincidieron con ambos SDK. Cuando otra conexión guardó primero 0,75 en el punto, se rechazó la eliminación obsoleta. Undo de una propuesta basada en el último valor restauró exactamente el ZIP ganador. Se comprobaron revocación de permisos, borrado del último punto, audio y regresiones de sincronización al insertar y reemplazar. El lanzamiento formal seguía en pausa. Después se comprobaría que otro Tool recibe resultados confirmados de eliminación, Undo y conflicto. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="保存済みオートメーションの点を削除する"></a>
## Eliminar un punto de automatización guardado

Desde develop 3ad7636b, ambos SDK pueden eliminar un punto de un carril numérico escalonado de dispositivo. Quitar Source Tick 1 dio ZIP idénticos. VST3 y CLAP reales conservaron el valor precedente en los cuadros 1 y 2. Quitar el primer punto dejó sin resolver la referencia hasta el nuevo primero. Se rechazó quitar el último punto restante. Undo en otro proceso restauró ZIP y audio VST3 originales y pasaron las pruebas existentes de inserción, reemplazo y sincronización. Después se propondría la eliminación desde un Tool, cotejando el valor observado y el ZIP original. El lanzamiento formal seguía en pausa. [Contrato de la API](../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="挿入undo競合で確定した点を別toolに同期する"></a>
## Sincronizar inserción, Undo y puntos que ganan conflictos con otro Tool

Desde develop f42987ac, Python, JavaScript y dos Tools VST3 reales cotejaron 13 etapas: posición vacía, inserción, Undo, guardado de otro carril y conflicto en el mismo punto. El Tool que observaba VST3 leyó `null → 0.125 → null` y el valor ganador `0.375`. Vista previa, rechazo y reintento obsoleto no generaron lecturas adicionales. Pasaron la sincronización de reemplazo y la renovación de propuestas. El lanzamiento formal seguía en pausa. Después se eliminaría un punto existente y se comprobaría el valor retenido y Undo en ambos SDK. [Ejemplo de sincronización en dispositivos reales](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="実vst3-toolの挿入案で保存とundoを検証する"></a>
## Verificar guardado y Undo con la inserción de un Tool VST3 real

Desde develop 02d50f5b, un Tool VST3 real de Windows declara la inserción en un Source Tick libre y devuelve su propuesta por la interfaz común. Sus bytes coincidieron con ambos SDK. El Tool rechazó otro carril y solicitudes con `before` numérico. El host cotejó la respuesta, guardó en SQLite, rechazó el conflicto en el mismo Tick y recuperó el ZIP exacto con Undo. El lanzamiento formal seguía en pausa. Después se comprobarían la inserción confirmada, el guardado competidor ganador y Undo en la vista Project Sync de otro Tool. [Reproducción con el Tool real](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="空き位置への挿入をtoolから提案する"></a>
## Proponer una inserción en una posición libre desde un Tool

Desde develop 423a5845, un Tool puede proponer un punto en una posición libre mediante `insert-saved-device-automation-point` con `before: null`. Los bytes coincidieron entre SDK y el permiso de solo reemplazo no negoció la inserción. El host SQLite existente verificó vista previa, revocación, confirmación y Undo. Si otra conexión guardaba primero el mismo Tick, se rechazaba la propuesta antigua. Indicar el ZIP actual seguía dando `occupied-point`. Pasaron el audio de VST3 y CLAP reales y las pruebas de reemplazo y sincronización. Después se conectaría un Tool VST3 real que devolviera estas propuestas. El lanzamiento formal seguía en pausa. [Pasos para reproducir la propuesta](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="保存済みの空いているsource-tickに点を挿入する"></a>
## Insertar un punto en un Source Tick libre de la automatización guardada

Desde develop dd8bd82d, ambos SDK insertan un punto en una posición libre de un carril escalonado numérico de dispositivo. Insertar en Source Tick 2 produjo ZIP idénticos y solo cambió el cuadro de muestra 2 del VST3 real de Windows de 0,5 a 0,125. Se conservaron el audio CLAP, los puntos previos y los demás miembros. Undo restauró ZIP y audio. Tras reinsertar después de un conflicto, Undo conservó la edición CLAP guardada antes. Pasaron las regresiones de sustitución, sincronización e inserción en matrices de generación musical. Después se conectaría a una propuesta Tool que coteje la posición libre y el ZIP original. El lanzamiento formal seguía en pausa. [API](../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

<a id="型付きパラメーター提案の検証を両sdkで公開する"></a>
## Exponer la validación de propuestas tipadas de parámetros en ambos SDK

Desde develop a9f9e054, la validación de los ejemplos de referencia queda disponible directamente en los SDK de desarrollo TypeScript/JavaScript y Python. En 23 cambios inmediatos y 26 casos de automatización coincidieron el orden de rechazos, valores, unidades y límites de bloques y cuadros. Pasaron booleanos y automatización VST3 reales, opciones CLAP reales y las 17 etapas de guardado, Undo y reapertura en ambos formatos. Se actualizaron el índice de API y las cuatro ediciones de la documentación. El lanzamiento formal seguía en pausa. Después se insertaría un punto en un Source Tick libre de la automatización guardada y se comprobarían el tiempo y Undo. [Contrato de API](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

<a id="保存履歴17段階を実vst3-toolで読み直す"></a>
## Reproducir 17 etapas de guardado en Tools VST3 reales

Desde develop 070ab42c, cada historial de guardado VST3 y CLAP real entrega a dos Tools VST3 reales las vistas de Python y JavaScript para cotejar bytes en 17 etapas. Reabrir sustituyó ambas suscripciones y rechazó avisos de la conexión antigua y respuestas de revisión inferior a la solicitada. Los avisos duplicados y las ediciones rechazadas no causaron lecturas adicionales. La sonda recompilada pasó las regresiones existentes de sincronización de parámetros y automatización guardada. Después se incorporaría la validación de propuestas tipadas a las API públicas de ambos SDK. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集の保存と再オープンをjavascriptでも照合する"></a>
## Verificar en JavaScript el guardado y la reapertura de ediciones tipadas

Desde develop fb73cc7c, JavaScript lee las 17 etapas OSTFP que el host Python de referencia registró para cada formato VST3 y CLAP real. Coincidieron la identidad ZIP, la ganancia indicada, las revisiones y los avisos de sincronización en edición, Undo, conflicto y edición tras reabrir. Se rechazaron instantáneas de la instancia antigua. También pasó la prueba ABI VST3 real existente de ocho pasos. Después se reproduciría el historial nuevo mediante la ABI real y se comprobaría el cambio de suscripción al reabrir. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="最新の保存から新しい実プラグインを開き直す"></a>
## Reabrir el último guardado en nuevas instancias reales

Desde develop b48cfdd3, un OSTFP guardado se puede cargar en instancias nuevas y empezar una sesión separada de Project Sync conservando la revisión de guardado. Los nuevos procesos VST3 y CLAP de Windows restauraron la revisión 8 de SQLite y rechazaron propuestas de la sesión antigua. Una edición nueva y Undo guardaron las revisiones SQLite 9 y 10, mientras sync notificó las revisiones 2 y 3 de la nueva instancia. Undo restauró exactamente el ZIP y el estado nativo de la reapertura. Después se reproduciría el historial también en JavaScript. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="応答の回収より後続の保存が先だった場合に最新のzipを保つ"></a>
## Conservar el ZIP más reciente si otro guardado se adelanta a la recuperación de la respuesta

Desde develop 7ab4bc7a, Apply sobre VST3 y CLAP reales guardó la revisión 7 y otro proceso Node guardó la revisión 8 antes de la respuesta original. SQLite permitió cotejar el registro de revisión 7, pero no se publicó el aviso obsoleto y se mantuvieron el ZIP más reciente y el audio anterior. Vista previa y Apply exigieron reapertura, mientras que los resultados ya confirmados siguieron recuperables. Después se abriría una sesión desde el último guardado para rechazar solicitudes antiguas y comprobar edición y Undo nuevos. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="undoの保存応答が途切れたときに復元結果を回収する"></a>
## Recuperar el resultado de Undo tras interrumpirse su respuesta de guardado

Desde develop 2b928789, Undo coteja los mismos registros de guardado de SQLite. En VST3 y CLAP reales, una interrupción antes de confirmar conservó la edición previa y la posibilidad de reintentar Undo. Perder la respuesta tras confirmar notificó una sola vez la revisión 3, que restauró el ZIP original. Otro proceso recuperó el mismo recibo de Undo y el resultado inicial de Apply siguió disponible. Después se comprobaría un guardado posterior de otro proceso antes de recuperar la respuesta para exigir reapertura sin publicar un estado antiguo. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集の保存応答が途切れたときに結果を回収する"></a>
## Recuperar el resultado de una edición tipada tras interrumpirse la respuesta de guardado

Desde develop 73f4c0bd, una respuesta de guardado interrumpida provoca la comprobación del registro SQLite contra la revisión original, los bytes del candidato y el ID de operación. En VST3 y CLAP reales, interrumpir antes de confirmar revirtió el estado. Tras confirmar otra propuesta y perder la respuesta, se devolvió la revisión 2 guardada y se notificó una sola vez. La recuperación y el reintento no reescribieron el complemento ni SQLite. También pasaron Undo, conflicto y recarga. Después se perdería la respuesta de Undo tras confirmar para anunciar una vez el ZIP restaurado y la revisión. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="競合に勝った保存を再読込して編集を再開する"></a>
## Recargar el guardado ganador y reanudar la edición

Desde develop bef6c84b, el host de referencia puede recargar la siguiente revisión confirmada tras un conflicto de guardado. En VST3 y CLAP reales, la revisión 4 puso el objetivo al 37,5% y el otro dispositivo al 50%, notificó una vez y rechazó la propuesta perdedora obsoleta. La propuesta nueva al 62,5% se guardó en revisión 5. Undo restauró exactamente el ZIP ganador y el estado nativo y notificó revisión 6. Perder varias revisiones exigía reabrir y no actualizaba ni la vista ni el audio. Después se interrumpiría la respuesta tras confirmar para recuperar la revisión una sola vez desde SQLite. El lanzamiento formal seguía en pausa. [Pasos de recarga](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集が保存競合に負けたときの音声を復元する"></a>
## Restaurar el audio cuando una edición tipada pierde un conflicto de guardado

Desde develop a6584c7f, después de que la edición tipada cambiara el complemento real al 50%, otro proceso Node guardó el otro dispositivo en SQLite justo antes del guardado OSTFP. La edición perdedora devolvió `stale` en VST3 y CLAP reales y restauró el audio al 25% y los bytes de estado nativo. Se conservó el ZIP ganador de revisión 4, sin aviso ni Undo válido para la edición perdedora. Después se recargaría el guardado ganador en el host de referencia, se rechazaría la propuesta antigua y se verificaría la edición desde la nueva revisión. El lanzamiento formal seguía en pausa. [Pasos para reproducir el conflicto de guardado](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付きパラメーターの適用とundoを保存同期する"></a>
## Guardar y sincronizar Apply y Undo de parámetros tipados

Desde develop c4b31e7b, la referencia guarda el valor confirmado del complemento como estado del dispositivo en OSTFP antes de notificar a Project Sync. En VST3 y CLAP de Windows, cambiar el destino del 25% al 50% guardó revisión 2 y permitió que otro cliente leyera el 50%. El otro dispositivo quedó al 25%. Undo restauró el ZIP original y el 25% y notificó revisión 3. Vista previa, unidad incorrecta, solicitud obsoleta y reintentos confirmados no emitieron nuevos avisos. Después se provocaría un conflicto SQLite para comprobar que la edición perdedora restaura audio y no genera aviso ni Undo. El lanzamiento formal seguía en pausa. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="接続解除と同時にパラメーター操作の権限を閉じる"></a>
## Revocar el acceso a parámetros al desconectar un cliente

Desde develop b36ded60, el acceso a parámetros queda ligado a la suscripción de Project Sync. En VST3 y CLAP reales de Windows, desconectar un cliente bloqueó solo a ese cliente para catálogo, resultados, edición y suscripción. Reducir la suscripción a solo partitura o cerrar el proyecto también revocó la vía anterior. La reconexión usa un ámbito nuevo. Pasaron las pruebas existentes de guardado, reapertura, SQLite y sincronización VST3 real de ocho pasos. El lanzamiento formal seguía en pausa. Después se conectarían Apply y Undo tipados con los puntos de control guardados y se verificaría que otra conexión solo recibe valores confirmados. [Pasos de reproducción del host de referencia](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="クライアントごとに適用結果を分ける"></a>
## Separar los resultados de Apply por cliente

Desde develop e3d4b91a, el host emite ámbitos por cliente y solo acepta operaciones permitidas por el host y el cliente. En VST3 y CLAP reales de Windows, dos clientes usaron el mismo ID de forma independiente sin recuperar resultados ajenos. Se comprobaron ámbitos de solo lectura, revocados y reemitidos. Undo restauró los bytes de estado originales. Pasaron los reintentos simultáneos, guardado, SQLite y sincronización VST3 real existentes. El lanzamiento formal seguía en pausa. Después se revocarían consulta y acceso al resultado del cliente al desconectarlo del host. [Pasos de reproducción](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="適用中の同時再送を一つの変更にまとめる"></a>
## Agrupar los reintentos simultáneos durante Apply en un solo cambio

Desde develop 0c03ba9c, el host de referencia serializa consulta, Apply y Undo. En VST3 y CLAP de Windows se detuvo después de la primera escritura y antes de registrar el resultado, y se enviaron un reintento con el mismo ID y otra propuesta. Ambos esperaron la primera confirmación. La misma solicitud recuperó el resultado original y la propuesta distinta se rechazó por conflicto. Solo hubo una escritura nativa y un Undo restauró audio y bytes de estado. Pasaron SQLite y ocho pasos de sincronización VST3 real. El lanzamiento formal seguía en pausa. Después se ligarían los ID al ámbito del llamador emitido por el host para impedir que otro cliente recupere el resultado. [Pasos de reproducción](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="適用応答を失ったときに同じ結果を回収する"></a>
## Recuperar el resultado de Apply tras perder la respuesta

Desde develop b582505c, el host de edición tipada inmediata incluye ID de solicitud. En VST3 y CLAP reales de Windows, reenviar el mismo ID y bytes de propuesta devolvió solo el resultado inicial de Apply, incluso después de Undo. Las propuestas modificadas dieron conflicto y el acceso revocado fue denegado, sin escrituras adicionales. Pasaron guardado, reapertura, SQLite y ocho pasos de sincronización VST3 real. La referencia cubre llamadas secuenciales y retención en memoria por sesión. El lanzamiento formal seguía en pausa. Después se serializarían las llamadas concurrentes en `plugin_parameter_host.py` para comprobar una sola aplicación con reintentos simultáneos. [Pasos de reproducción](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="ネイティブ値の精度エラーでも直前のundoを保つ"></a>
## Conservar el Undo anterior tras un error de precisión del valor nativo

Desde develop dd1aea41, una edición tipada real de CLAP intentó pasar de 25% a 25,5%. La vista previa pasó por estar dentro del rango, pero la aplicación devolvió `invalid-value` porque la lectura Float32 no podía representarlo con exactitud. El audio quedó al 25%, revisión y bytes de estado no cambiaron y el Undo previo restauró el 37,5%. Pasaron las regresiones de guardado, reapertura, SQLite y Project Sync con VST3 y CLAP reales. El lanzamiento formal seguía en pausa. Después se reintentaría la misma solicitud por la entrada común al perder la respuesta y se comprobaría Undo. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="同じ型付き提案でvst3とclapのゲインを編集する"></a>
## Editar ganancia VST3 y CLAP con la misma propuesta tipada

Desde develop 6e8e4000, el host Python recibe propuestas tipadas directamente y coteja el catálogo autorizado común antes de aplicar y deshacer. En Windows se verificaron bytes de solicitud idénticos, audio real al 37,5%, 25% y 37,5%, y rechazo por ID no expuesto, unidad, permiso o antigüedad. Pasaron la reapertura, SQLite y ocho pasos de sincronización VST3 real. El alcance fueron ediciones numéricas inmediatas. AU, AAX y DAW independientes seguían sin verificar. El lanzamiento formal seguía en pausa. Después se reproduciría desde `check_native_parameter.py` el rechazo por precisión de CLAP y se verificarían la revisión y Undo existente. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="プラグイン形式を横断するostf-tools操作を設計する"></a>
## Diseñar operaciones de OSTF Tools para distintos formatos de complemento

Con develop 18614e30 como base, se revisaron Parameter Catalog, pruebas con VST3 y CLAP reales y documentación de los proveedores. La propuesta parte de una entrada común para consulta, aplicación, lectura posterior nativa y Undo gestionados por el host. Seguían sin verificar las pruebas AU reales y las condiciones para integrar AAX en un host independiente. Esta etapa actualizó la documentación. Después se comprobaría el límite común de escritura numérica inmediata con `examples/sdk/tools-editing/typed_parameter_gate.py` y los ejemplos reales. [Informe de investigación y diseño](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="保存競合と提案の再取得を実vst3-toolへ同期する"></a>
## Sincronizar conflictos de guardado y nuevas propuestas con un Tool VST3 real

Desde develop 3221eae9, se enviaron siete pasos de conflicto de guardado, renovación de propuestas y Undo desde los historiales de ambos SDK a dos Tools VST3 reales en Windows. Coincidieron los bytes de la vista y la cantidad de lecturas. Las revisiones confirmadas 2–5 se recargaron; las propuestas perdedoras y los reintentos obsoletos después de Undo causaron cero lecturas. Pasaron también las sincronizaciones reales existentes de siete pasos para estrechar el acceso y ocho de estado de parámetros. El lanzamiento formal seguía en pausa. Después se insertaría un punto numérico escalonado en un Source Tick libre y se comprobarían el momento y el Undo al ZIP original. [Sincronización en Tools reales](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="競合保存とundoの後に実vst3-toolから提案を取得し直す"></a>
## Volver a solicitar una propuesta a un Tool VST3 real tras un guardado en conflicto y Undo

Desde develop 93d69869, al confirmarse primero un guardado CLAP en la revisión 2, se rechazó la propuesta VST3 obsoleta. Una propuesta nueva del Tool real se guardó en la revisión 3. Undo en la revisión 4 dio el mismo ZIP que la revisión 2 y conservó el carril CLAP anterior y la salida al 12,5%. La propuesta de revisión 2 se rechazó aun con el mismo hash. Una propuesta renovada se guardó en la revisión 5. Se comprobaron los siete pasos de contención y actualización en ambos SDK, la coincidencia de recursos de estado nativo y la sincronización VST3 ABI real existente. El lanzamiento formal seguía en pausa. Después se entregarían los siete pasos al Tool real en `sdk/cpp/tests/tools_project_sync_vst3.cpp`. [Comparación por revisión](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

<a id="実vst3-toolから保存ポイントの編集提案を受け取る"></a>
## Recibir de un Tool VST3 real una propuesta de edición de un punto guardado

Desde develop 5afc7680, el módulo VST3 real de Windows declara la edición de puntos guardados, recibe seis campos de selección mediante la ABI común y devuelve el valor propuesto. Los bytes coincidieron con las propuestas de ambos SDK. El Tool rechazó otro carril CLAP y el host rechazó una respuesta con revisión sustituida. La propuesta real pasó permisos, contención, guardado, audio, Undo y Project Sync. La comparación existente de dos hosts pasó los 30 pares y 60 resultados. El lanzamiento formal seguía en pausa. Después se rechazarían propuestas obsoletas tras un guardado externo o Undo y solo se guardarían las obtenidas en la revisión vigente. [Reproducción de una propuesta de un Tool real](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

<a id="保存済みポイントの同期を実vst3-toolに届ける"></a>
## Entregar la sincronización de puntos a un Tool VST3 real

Desde develop 39fd196f, la ABI VST3 Project Sync de Windows reprodujo el historial de siete pasos de ambos SDK. Dos instancias Tool reales por historial cotejaron los bytes exactos de la vista al guardar y deshacer, el rechazo de respuestas antiguas y suscripciones retiradas y el número de recargas. Pasaron la sincronización nativa previa de ocho pasos, SQLite y las regresiones de audio real. La contención se comprobó en hosts SDK de referencia. El lanzamiento formal seguía en pausa. Después se conectaría la propuesta de edición a la ABI de solicitudes Tool VST3 desde `sdk/cpp/tests/tools_vst3_profile_fixture.hpp`. [Reproducción en Tools reales](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="保存とundoを購読中のtoolへ同期する"></a>
## Sincronizar guardado y Undo con Tools suscritos

Desde develop c33613a3, los puntos de control confirmados de automatización alimentan Project Sync en ambos SDK. Los datos visibles y avisos coincidieron en siete pasos de reproducción y tres de contención. VST3 pasó a 0,125 al guardar la revisión 2 y regresó a 0,25 con Undo en la revisión 3. Al limitar la vista al título se rechazaron respuestas y avisos de la suscripción anterior. Vista previa, rechazos, propuestas obsoletas y perdedoras no enviaron avisos extras; solo notificó la confirmación CLAP ganadora. Pasó la sincronización previa VST3 ABI de ocho pasos. Los puntos guardados se verificaron en hosts SDK de referencia. El lanzamiento formal seguía en pausa. Después se pasarían los siete pasos a Tools VST3 reales con `sdk/cpp/tests/tools_project_sync_vst3.cpp`. [Reproducción de avisos y alcance de la vista](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="toolの保存編集提案を権限改訂保存競合で照合する"></a>
## Verificar en propuestas de guardado de Tool permisos, revisiones y conflictos

Desde develop 86e35638, las propuestas Tool editan puntos de automatización guardados. TypeScript y Python produjeron bytes idénticos y no negociaron la edición con solo permiso de reproducción. El host Python verificó destino, ámbito, revisión, hash del ZIP y valor actual y volvió a comprobar el permiso justo antes de confirmar. Si otro escritor SQLite guardaba primero, no se sobrescribía el ZIP ni había Undo para la propuesta rechazada. Solo la edición aprobada cambió el audio a 12,5% y Undo en otro proceso devolvió el ZIP original y la salida de 25%. El lanzamiento formal seguía en pausa. Después se usaría `examples/sdk/tools-editing/native_parameter_sync.py` para notificar el guardado y Undo a Tools autorizados y comprobar que los rechazos no publican actualizaciones. [Contrato y reproducción de la propuesta](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="保存済みのデバイスオートメーションを編集してundoする"></a>
## Editar automatización de dispositivo guardada y deshacerla

Desde develop df07b393, TypeScript y Python generan candidatos de guardado que actualizan un punto numérico escalonado por Source Tick. Los ZIP candidatos coincidieron. Score, WAV y estado nativo mantuvieron sus bytes mientras cambiaban el valor previsto de Production y el hash del Manifest. VST3 pasó de 25% a 12,5% y CLAP conservó 25%. Después de reabrir la revisión 2 de SQLite, Undo en otro proceso recuperó el ZIP original y salida de 25% en revisión 3. Se rechazaron ZIP obsoletos, puntos ausentes, valores inválidos y carriles lineales. El lanzamiento formal seguía en pausa. Después se conectaría `examples/sdk/tools-editing/typed_parameter_gate.py` al guardado para cotejar propuestas Tool con permisos y revisiones actuales. [API y pasos de reproducción](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="シーク先の保持ゲインを復元してから再生する"></a>
## Restaurar la ganancia en el punto de salto antes de reproducir

Desde develop 3f4d14d4, los módulos de prueba VST3 y CLAP verificaron un salto a la muestra 2. Restaurar antes del render un estado nativo específico con el 50% guardado dio 0,5, 0,25, 0 y 0 en mono o el canal izquierdo. Una instancia sin preparar, el estado original al 100% o el de otro formato no iniciaron el renderizado. Pasaron la revisión de bloques contiguos y diez CTest de CLAP. Los procesos con historial de audio quedaron pendientes. El lanzamiento formal seguía en pausa. Después se editaría en Source Tick un carril guardado de pasos por la ruta existente de guardado y Undo, conservando Score y el estado nativo original. [Pasos de reproducción del salto](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="同じ実プラグインで隣接ブロックの値を引き継ぐ"></a>
## Heredar valores entre bloques contiguos en el mismo complemento real

Desde develop cf97c90a, las mismas instancias VST3 y CLAP reprodujeron bloques en las muestras absolutas 0, 4 y 8. La primera salida fue 1, 0,5, 0,5 y 0,25. El segundo bloque heredó 25% y se silenció en desplazamiento 0. El tercero, sin eventos, quedó en silencio. Tras completar el primero, ambos formatos rechazaron un segundo inicio erróneo al 100%. Pasaron los seis planes de ambos SDK, las pruebas VST3 de ganancia y descubrimiento y diez CTest de CLAP. El lanzamiento formal seguía en pausa. Después se compararía restaurar el valor al buscar con rechazar la reproducción no preparada. [Tabla de audio de bloques contiguos](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="保存レーンを途中から始まるブロックに割り当てる"></a>
## Asignar un carril guardado a bloques que empiezan a mitad

Desde develop f3db23d1, ambos SDK coincidieron en planes de cuatro cuadros desde las muestras 0, 1, 2, 4 y 5. Se arrastra el valor anterior; un cambio en el límite izquierdo queda en desplazamiento 0. El límite derecho pasa al bloque siguiente y un intervalo sin cambios solo tiene el valor inicial. Se volvieron a comprobar el rechazo por colisión de redondeo y el audio real del primer bloque. Los bloques posteriores se verificaron en el plan. El lanzamiento formal seguía en pausa. Después se reproducirían bloques contiguos desde 0 y 4 en las mismas instancias CLAP y VST3 con las sondas existentes. [Comparación de cinco bloques](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="保存したデバイスレーンを実プラグインで再生する"></a>
## Reproducir carriles guardados en complementos reales

Desde develop 643dedb8, los carriles de dispositivo VST3 y CLAP se guardaron en OSTFP y ambos SDK los reabrieron. A 48 kHz, los Source Tick 0, 1, 4 y 6, incluso con cambio de tempo, dieron posiciones exactas 0, 1, 3 y 4. Los adaptadores convirtieron valores normalizados a ganancia común y el audio coincidió. El cuadro 4 quedó para el bloque siguiente y las colisiones por redondeo se rechazaron antes de aplicar. Se cotejaron los bytes nativos originales y pasó la regresión de propuestas comunes. El lanzamiento formal seguía en pausa. Después se comprobarían valores iniciales a mitad de carril y límites en `examples/sdk/tools-editing/check_saved_automation.py` y `read-saved-automation.mjs`. [Reproducción del carril guardado](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="vst3とclapのオートメーション出力を照合する"></a>
## Comparar la salida de automatización de VST3 y CLAP

Desde develop 692890e8, VST3 tiene un modo de prueba multipunto. En Windows la misma propuesta llegó a la cola de parámetros VST3 y a la lista de eventos CLAP. La salida mono y el canal izquierdo coincidieron en cuatro muestras (1, 0,5, 0,5 y 0,25), con ganancia del 25% para el bloque siguiente. VST3 rechazó antes de aplicarla una cola con un desplazamiento inválido al final y conservó la salida y la ganancia. También pasaron las pruebas existentes de ganancia inmediata, opciones y descubrimiento de Tools en VST3 y diez CTest de CLAP. El lanzamiento formal seguía en pausa. Después se convertiría un carril guardado en Source Tick en una propuesta de bloque mediante la evaluación de automatización de Production y `readCoreSourceFramePositions`. [Reproducción en ambos formatos](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="clapで指定フレームにオートメーションを適用する"></a>
## Aplicar automatización CLAP en cuadros específicos

Desde develop 81aa6b63, las propuestas aprobadas llegan al módulo real CLAP Gain. Los cuatro cuadros de Windows tuvieron ganancias de 100%, 50%, 50% y 25% en ambos canales y se releyó el 25% final. Los SDK coincidieron. Previsualizar, revocar permisos y reenviar el mismo ID de bloque no produjeron otro renderizado. También se rechazó un valor nativo distinto del esperado. Pasaron diez CTest de CLAP. El lanzamiento formal seguía en pausa. Después se añadiría un modo multipunto a `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` para comprobar la salida mono de la misma propuesta. [Muestras de audio y pasos de reproducción](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="オートメーション提案をブロック単位で検証する"></a>
## Validar propuestas de automatización por bloque

Desde develop 3a250357, una propuesta de automatización lleva un ID de bloque emitido por el host y posiciones en cuadros. Ambos SDK coincidieron en 24 decisiones y pasaron 20 casos de edición inmediata existentes. Se exigen permisos de lectura y automatización. Se rechazan solo permiso de escritura, bloque vencido y posiciones duplicadas, fuera del rango o invertidas. La prueba cubre la decisión previa a aplicar. El lanzamiento formal seguía en pausa. Después se enviarían las propuestas validadas a `sdk/portable-dsp/examples/clap/host_test.cpp` para cotejar la salida estéreo. [Reproducción de la propuesta de automatización](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="vst3とclapで3択の提案を照合する"></a>
## Verificar propuestas de tres opciones en VST3 y CLAP

Desde develop ef478285, el módulo VST3 de tres opciones tiene un ID de clase propio. Los valores normalizados VST3 0, 0,5 y 1 y los enteros CLAP 0, 1 y 2 se asignan a los mismos ID de propuesta. En Windows se comprobaron silencio, ganancia unitaria y doble en VST3 mono y CLAP estéreo. Ambos SDK coincidieron en decisiones, restauración de audio y bytes con Undo y reproducción de ganancia doble en otra instancia. Pasaron las pruebas VST3 de booleanos, ganancia numérica y descubrimiento de Tools. El lanzamiento formal seguía en pausa. Después se verificarían la automatización por cuadro y los permisos explícitos a partir de `sdk/portable-dsp/examples/clap/host_test.cpp`. [Reproducción en ambos formatos](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="clapの3択をidで適用する"></a>
## Aplicar una de tres opciones CLAP por ID

Desde develop 1325873b, CLAP tiene un módulo de prueba separado de tres opciones con ID propio. El orden visible difiere del nativo y ambos SDK verificaron ID estables. En Windows, ganancia unitaria, doble y silencio produjeron el estéreo esperado. Undo restauró muestras y bytes de estado. Otra instancia reprodujo la ganancia doble guardada. Se rechazaron etiquetas visibles, números, ID desconocidos, permisos revocados y revisiones antiguas. Pasaron diez CTest de CLAP y los booleanos de CLAP y VST3. El lanzamiento formal seguía en pausa. Después se añadiría la prueba de tres opciones VST3 en `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp`. [Pasos de reproducción de opciones](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="vst3とclapで同じ真偽値の提案を照合する"></a>
## Verificar la misma propuesta booleana en VST3 y CLAP

Desde develop 4c40265f, el modo de prueba del interruptor VST3 tiene su propio ID de clase. En Windows, VST3 recibió la misma propuesta booleana que CLAP y rechazó tipos incorrectos, permisos revocados y revisiones antiguas. Cuatro muestras mono VST3 y cuatro por canal CLAP confirmaron silencio, restauración mediante Undo y silencio en instancias nuevas. Pasaron las pruebas de ganancia VST3 y detección de Tools. El lanzamiento formal seguía en pausa. Después se asignarían ID de opción a tres valores nativos desde `sdk/portable-dsp/examples/clap/gain_plugin.cpp`. [Reproducción en VST3 y CLAP](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="clapの真偽値で無音化undo再読込を照合する"></a>
## Verificar silencio booleano, Undo y reapertura en CLAP

Desde develop b627ebb0, el ejemplo CLAP de Portable DSP incluye un interruptor de prueba separado. Los valores 0 y 1 nativos se asignan a booleanos JSON y ambos SDK coinciden ante la misma propuesta. En Windows cuatro muestras por canal estéreo confirmaron silencio tras aprobar, restauración del audio y bytes de estado con Undo y silencio en una nueva instancia. Se rechazaron el 0 numérico, los permisos caducados y las revisiones antiguas. Pasaron nueve CTest de CLAP y las pruebas de edición numérica, almacenamiento y sincronización. El lanzamiento formal seguía en pausa. Después se añadiría en `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` un interruptor VST3 con ID aparte para comprobar la misma propuesta en ambos formatos reales. [Diagrama y reproducción del booleano](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="型付き提案を実プラグインのゲインに適用する"></a>
## Aplicar propuestas tipadas a la ganancia de complementos reales

Desde develop af304fe3, la comprobación del host Python se conecta a la ganancia VST3 y CLAP en Windows. Se rechazaron unidades incorrectas y permisos revocados, conservando el audio y los bytes de estado sin escritura nativa. Aplicar y deshacer tras aprobar dio 37,5%, 25% y 37,5% en ambos módulos. Pasaron reapertura OSTFP, contención SQLite y Project Sync de VST3. El lanzamiento formal seguía en pausa. Después se verificaría un booleano con valores nativos y audio a partir de `sdk/portable-dsp/examples/clap/gain_plugin.cpp` y `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp`. [Reproducción con complementos reales](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="型付きの編集提案を適用前に照合する"></a>
## Comprobar propuestas tipadas antes de aplicarlas

Desde develop bdec4d78, los ejemplos JavaScript y Python comprueban previamente las propuestas tipadas. Verifican ID, ambas revisiones, permisos actuales de lectura y escritura, valor anterior y tipo y rango del nuevo valor. Coincidieron en las decisiones de 20 casos y ambos pasaron las pruebas de edición numérica existentes. El alcance es la comprobación previa a aplicar. El lanzamiento formal seguía en pausa. Después se conectaría `examples/sdk/tools-editing/check_native_parameter.py` a la ganancia real para verificar que el rechazo conserva estado y audio. [Pasos para reproducir la validación](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="プラグインのパラメーターを共通の型で照会する"></a>
## Consultar parámetros tipados de complementos en un catálogo común

Desde develop 79f7abae, TypeScript y Python pueden leer catálogos de parámetros. Ambos SDK verificaron tipos numérico, booleano y de opción, rangos, unidades, valores actuales y permisos de lectura, escritura, automatización y modulación. Pasaron los 17 rechazos comunes. En Windows ambos SDK leyeron las ganancias VST3 y CLAP, aplicaron 25% desde 37,5% y deshicieron hasta 37,5%. Pasaron las pruebas existentes de guardado en conflicto y Project Sync de VST3. Quedaban sin verificar escrituras booleanas y de opción en módulos reales, automatización, modulación, AU, AAX y DAW independientes. El lanzamiento formal seguía en pausa. [Diagrama del catálogo](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

Después se partiría de `sdk/fixtures/tool-parameter-catalog.json` y `examples/sdk/tools-editing/plugin-parameter-host.mjs` para comprobar en el host el ID de destino, las revisiones, el permiso actual de escritura y el tipo de valor.

<a id="プラグイン状態ビューをvst3の同期インターフェースで届ける"></a>
## Entregar una vista de estado mediante la interfaz de sincronización VST3

Desde develop 27360ade, dos instancias VST3 Tool reales en Windows reprodujeron por separado las vistas de ocho pasos registradas por JavaScript y Python. Se verificaron los bytes recuperados, el rechazo de respuestas con revisiones antiguas y avisos encolados antes de reducir el permiso, y la ausencia de lecturas adicionales con duplicados o conflictos de guardado. Pasaron las pruebas habituales de sincronización VST3. El uso en DAW independientes seguía sin verificarse. El lanzamiento formal seguía en pausa. [Reproducción en VST3](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

Después se definiría un catálogo independiente del formato de host con tipos, rangos, unidades, conversiones y operaciones admitidas de los parámetros expuestos, y se verificaría en ambos SDK.

<a id="別のtoolへ許可範囲内でプラグイン状態を同期する"></a>
## Sincronizar estado con otro Tool dentro de sus permisos

Desde develop b040f67f, la reproducción SQLite de ocho pasos con estado real se conectó a Project Sync en ambos SDK. El Tool con CLAP seleccionado conservó su selección y actualizó en segundo plano VST3 del 25% al 62,5% y el Undo. El otro Tool recibió solo VST3. Las notificaciones incluyen únicamente ID de suscripción y revisión. Se comprobaron la lectura de una suscripción antigua y la respuesta diferida al reducir el acceso al título, los avisos duplicados y guardados rechazados por conflicto. El alcance fue la referencia en el mismo proceso. El lanzamiento formal seguía en pausa. [Diagrama de sincronización](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

Después se entregaría la vista a un Tool nativo con el transporte VST3 existente de Project Sync y se comprobaría que la vista revocada no reaparece.

<a id="状態の保存とundoをsqliteで競合させる"></a>
## Probar guardados de estado en conflicto y Undo con SQLite

Desde develop 3f4972ba, la sustitución de estado usa guardado SQLite condicional. Puntos de control separados retienen el ZIP original y la identidad editada. Otro proceso consulta el recibo y ejecuta Undo. Con diario de reversión y WAL en Windows, el Undo de revisión 3 coincidió con el OSTFP original. Si un guardado CLAP de otro proceso llegaba primero, se rechazaba el guardado VST3 obsoleto sin emitir Undo para la edición no confirmada. También se rechazó Undo obsoleto tras la revisión 6. Los ZIP reabiertos coincidieron en ambos modos. Los módulos reales confirmaron 25% y 25% en revisión 3, y 62,5% y 25% en revisión 6. La integración en DAW independiente seguía sin verificar. El lanzamiento formal seguía en pausa. [Diagrama de guardado y Undo](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

Después se publicaría el estado confirmado en vistas autorizadas de Project Sync para verificar revisiones obsoletas y revocación de permisos.

<a id="既存ostfpのvst3状態だけを差し替える"></a>
## Reemplazar solo el estado VST3 de un OSTFP existente

Desde develop 1f30a9b2, TypeScript y Python ofrecen una API para sustituir condicionalmente el estado nativo de OSTFP 2.0.0. En Windows los ZIP actualizados fueron idénticos. Las instancias nuevas recuperaron VST3 al 62,5% y CLAP al 25%. Core, el WAV no afectado y el estado CLAP se conservaron byte a byte. Se rechazaron identificadores ZIP antiguos y otros ID de complemento. Un estado idéntico devolvió el ZIP original y el cambio de longitud actualizó ambas declaraciones. El lanzamiento formal seguía en pausa. [Contrato de la API](../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state) · [Reproducción con módulos reales](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

Después se haría competir la sustitución con otras ediciones en un proyecto persistente y se cotejarían confirmación, Undo y reapertura.

<a id="ostfpからプラグイン状態と音声を復元する"></a>
## Restaurar estado y audio de complementos desde OSTFP

Desde develop ed10fb12, los estados de VST3 y CLAP reales se guardan en el mismo OSTFP y cada dispositivo de Production los resuelve mediante el Manifest. JavaScript y Python coincidieron en ID, longitud y SHA-256. Las instancias nuevas devolvieron el 25% y coincidieron en audio y bytes recapturados. Se rechazaron vínculos intercambiados, faltantes y bytes alterados del ZIP antes de restaurar. Los esquemas 6.0 actuales no dieron errores en Manifest, Production ni Core. Pasaron las ocho pruebas Windows de host y validador CLAP. La restauración entre DAW independientes seguía sin verificar. El lanzamiento formal seguía en pausa. [Diagrama de guardado y reapertura](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

Después se reemplazaría de forma condicional el estado de un dispositivo en un OSTFP existente para comprobar la conservación de otras ranuras y recursos.

<a id="保存したプラグイン状態を新規インスタンスで復元する"></a>
## Restaurar el estado guardado de un complemento en una instancia nueva

Desde develop 348a4b47, el estado confirmado se guardó en archivos temporales separados por formato y se leyó en instancias nuevas VST3 y CLAP en Windows. Ambas restauraron el 25% y el audio esperado. El estado vuelto a capturar coincidió con el original. Se rechazaron los truncamientos, cabeceras alteradas, datos extra al final y el formato contrario, conservando valor, audio y estado restaurados. Pasaron el caso 25,5% solo VST3 y ocho pruebas CLAP existentes. El guardado OSTFP y el DAW independiente seguían sin verificar. El lanzamiento formal seguía en pausa. [Diagrama de restauración de estado](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

Después se enlazaría el estado nativo a recursos pluginState del OSTFP y se restaurarían instancias nuevas con los bytes originales extraídos al reabrir.

<a id="同じ操作でvst3とclapの音声を照合する"></a>
## Comparar el audio de VST3 y CLAP con la misma operación

Desde develop 996930ec, la ganancia CLAP de Portable DSP independiente se conecta al host de referencia común. En Windows, el ID 17 de VST3 y el ID 0 de CLAP se asignaron a Gain y dieron 37,5%, 25% y 37,5% con la misma solicitud y resultado. Un Undo obsoleto preservó un cambio separado al 50%. CLAP rechazó previamente el 25,5%, que no se puede releer exactamente en Float32. La primera compilación LLVM-MinGW no resolvió la biblioteca de ejecución. El enlace estático pasó ocho pruebas de host y validador CLAP, además de la comprobación de puente de ambos formatos. DAW independiente y estado en OSTFP seguían sin verificar. El lanzamiento formal seguía en pausa. [Pasos para reproducir la comparación](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Después se capturaría el estado nativo editado y se restaurarían valor y audio en otra instancia del mismo módulo.

<a id="共通の編集要求とundoを実vst3に接続する"></a>
## Conectar la solicitud de edición común y Undo a un VST3 real

Desde develop 4e2c1aa2, el host Python validó solicitudes idénticas de ambos SDK y las aplicó a un VST3 abierto en Windows. Aplicar y deshacer devolvieron 35%, 25,5% y 35%, con cuatro muestras mono comprobadas por etapa. Se rechazaron permisos revocados y otra instancia. Tras un cambio externo al 50%, se rechazaron Undo obsoleto y escrituras con valor nativo antiguo, conservando el 50%. Quedaban guardado, reapertura, automatización y DAW independiente. El lanzamiento formal seguía en pausa. [Diagrama y pasos de reproducción](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

Después se usaría la misma solicitud para la ganancia CLAP de Portable DSP independiente y se compararía la lectura de parámetros y audio con VST3.

<a id="vst3の設定変更が音声に届くことを確認する"></a>
## Verificar que los cambios de parámetro VST3 llegan al audio

Desde develop 88eff80f, el efecto normal del módulo VST3 expone Gain. En Windows el valor del controlador por sí solo no alteró el procesamiento. Encolar el valor al inicio del bloque cambió cuatro muestras del 35% al 25,5% y de nuevo al 35%. El desplazamiento 1 se rechazó sin alterar salida ni valor del procesador. Pasaron el descubrimiento de Tools y las propuestas de velocidad. Quedaban la conexión con las propuestas de ambos SDK, el guardado y reapertura y un DAW independiente. El lanzamiento formal seguía en pausa. [Pasos de reproducción en Windows](../sdk/cpp/README.md#windows-native-module-smoke-test)

Después se enviaría la solicitud común al host nativo para comprobar un cambio autorizado y Undo en la misma instancia.

<a id="2つの参照ホストでプラグインの操作結果を照合する"></a>
## Comparar resultados de operaciones de complementos en dos hosts de referencia

Desde develop 62b298f5 se dispone de un host Python de referencia. JavaScript y Python reprodujeron los mismos 19 pasos y coincidieron en consultas, confirmaciones, rechazos, Undo y SHA-256 de las solicitudes. La mezcla confirmada fue del 25,5% y regresó al 35% con Undo. En Windows, JavaScript pasó 18 pruebas y Python pasó 12 existentes y la prueba común de 19 pasos. Las verificaciones usaron un backend simulado. El lanzamiento formal seguía en pausa. [Prueba común](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

Después se añadiría un parámetro público al módulo de prueba VST3 y se verificaría la operación del host en bloques de procesamiento reales.

<a id="模擬プラグインの公開パラメーターを操作する"></a>
## Editar un parámetro expuesto de un complemento simulado

Desde develop 78a30599, el host de referencia Node.js usó una propuesta existente de OSTF Tools para cambiar la mezcla de reverberación del 35% al 25% y volver al 35% con Undo. Windows pasó tres pruebas de referencia y 14 de negociación y edición existentes. La conexión nativa, el guardado y la reapertura seguían sin verificar. El lanzamiento formal seguía en pausa. [Pasos de reproducción](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

Después se conectaría la misma operación al host Python de referencia para cotejar solicitudes y resultados.
