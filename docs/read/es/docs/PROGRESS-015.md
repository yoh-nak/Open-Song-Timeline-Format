<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-015.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-015.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-015.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-015.md)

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

[Todos los registros](PROGRESS.md) · 1401–1500

<a id="録音リージョンのテンポ変更を確認した記録を検証"></a>
## Verificar la aceptación de un cambio de tempo en una región grabada

Desde develop en 345386d1, la operación de referencia muestra el SHA-256 de la revisión completa, con las posiciones en segundos y los silencios. Solo crea un registro de aceptación si el resultado actual coincide con la revisión aportada. Pasaron diez pruebas, incluidos cambios solo de espacios en MusicXML, un Manifest distinto con el mismo Core y diferencias de identificadores WAV. Se conservan los archivos originales. El candidato se genera en una operación posterior. El siguiente paso es convertir la región aceptada en un candidato OSTFP con referencias actualizadas. Publicación formal en espera. [Crear y verificar el registro de aceptación](../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

<a id="録音を含むostfpのテンポ変更を事前に比較"></a>
## Previsualizar cambios de tempo en un OSTFP con una grabación

Desde develop en eaeef902, una herramienta de referencia de solo lectura compara la posición en segundos, el fin de lectura y el silencio antes y después del cambio de tempo de una región grabada nativa. Pasaron seis pruebas, con eventos de tempo posteriores, aritmética fraccionaria a 120,1 BPM y rechazo de discrepancias de Comp o WAV. La CLI conservó el OSTFP original. El siguiente paso es definir identificadores y vigencia para la aceptación explícita. La aplicación al archivo guardado y la publicación formal quedaron pendientes. [Revisar una región grabada antes de aplicar el tempo](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

<a id="ネイティブ録音のフレーム位置を元coreの十進bpmで計算"></a>
## Calcular posiciones de fotogramas de grabación con el BPM decimal de Core

Desde develop en ecce90be, Python y JavaScript calculan posiciones de reproducción de Visit y cortes de Audio Comp a partir del BPM del JSON original. A 120,1 BPM el fotograma final ideal fue 12002000/1201. Otro ejemplo a 9608 Hz coincidió exactamente con los fotogramas [4400, 5600). Pasaron la comparación entre lenguajes, la compilación de TypeScript, 84 pruebas de JavaScript y 72 de Python. El siguiente paso es definir cuándo aplicar el cambio tras revisar el desplazamiento de la grabación. La prueba en una DAW real y la publicación formal quedaron pendientes. [Reproducir la comprobación de fotogramas](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

<a id="録音リージョンの秒位置と素材フレームを別々に照合"></a>
## Comparar por separado el tiempo de la región y los fotogramas de origen

Desde develop en 5f079ead, las pruebas compararon grabaciones nativas que usan los mismos fotogramas WAV a 120 y 108,125 BPM. El inicio pasó de 1/2 a 96/173 segundos y al tempo más lento se agotaron antes los fotogramas seleccionados. Python y JavaScript coincidieron en las comprobaciones de Visit. La importación OSTFP existente marcó para revisión Production con una región grabada. A 120,1 BPM la posición fraccionaria de Python difirió ligeramente del cálculo con el decimal exacto del JSON. El siguiente paso es revisar cómo leen el tempo ambos SDK. El renderizado y la publicación formal quedaron pendientes. [Regiones grabadas y tempo](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

<a id="ostfpのテンポ保存と復元をjavascriptとpythonで照合"></a>
## Comparar el guardado y la restauración del tempo OSTFP en JavaScript y Python

Desde develop en 2fa66c63, el anfitrión de referencia JavaScript también usó el OSTFP candidato generado en Python. Cada anfitrión usó su propia base SQLite para probar conflicto, guardado, Deshacer y Rehacer. Coincidieron las revisiones, los SHA-256 de ZIP, Core, Production y WAV, y el enrutamiento de salida. Python confirmó cuatro recibos de JavaScript y la ausencia de recibo en el conflicto. El siguiente paso es comprobar los desplazamientos en segundos al conservar fotogramas de origen en Production con una región grabada nativa. Quedaban pendientes las pruebas en una DAW real y la publicación formal. [Reproducir las comprobaciones en ambos anfitriones](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

<a id="ostfpのテンポ取り込みを条件付き保存とundoに接続"></a>
## Conectar la importación de tempo OSTFP al guardado condicional y Deshacer

Desde develop en cd2e5733, el anfitrión de referencia Python reprodujo un guardado concurrente en el que otra conexión cambió el título del Manifest mientras el Core incluido permaneció igual. Rechazó el candidato basado en el ZIP anterior. Tras recargar, guardó el tempo y los símbolos conservando el nuevo título. Deshacer y Rehacer restauraron ambos ZIP byte a byte. Tras reabrir, también verificó el WAV, las vinculaciones de recursos, el enrutamiento y los hashes de referencia. El siguiente paso es repetir las comprobaciones en el anfitrión JavaScript. Las pruebas en una DAW real y la publicación formal quedaron pendientes. [Diagrama de guardado y restauración](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

<a id="musicxmlの冒頭テンポをostfp候補に反映"></a>
## Preparar el tempo inicial de MusicXML en un candidato OSTFP

Desde develop en 09921092, un ejemplo de referencia previsualiza los identificadores de OSTFP, del Core incluido y de MusicXML, junto con los miembros que cambiarían. Tras comprobarlos genera un candidato. Actualiza las referencias de Production con enrutamiento estático y del Manifest, y conserva WAV y vinculaciones. Diagnostica automatización, datos de revisión de Core y metadatos de Manifest fuera del alcance. Pasaron siete pruebas, la validación del esquema 6.0 y la reapertura y resolución de WAV en JavaScript. Guardar sobre un OSTFP existente y Deshacer quedaron pendientes. Publicación formal en espera. [Diagrama de preparación del candidato OSTFP](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

<a id="単体coreのテンポ保存をjavascriptとpythonで照合"></a>
## Comparar el guardado de tempo de Core independiente en JavaScript y Python

Desde develop en 4a3e6f24, el anfitrión de referencia JavaScript guardó el candidato generado en Python. Cada uno usó su propia base SQLite para probar conflicto, recarga, guardado, Deshacer y Rehacer. Coincidieron las revisiones y el SHA-256 de Core. Python verificó cuatro recibos de JavaScript y la ausencia de recibo para el guardado rechazado. El siguiente paso es estudiar el impacto sobre Manifest y los documentos auxiliares de OSTFP. El guardado en DAW real y en OSTFP seguía sin verificarse. Publicación formal en espera. [Reproducir las comprobaciones en ambos anfitriones](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

<a id="musicxmlのテンポ取り込みを条件付き保存とundoに接続"></a>
## Conectar la importación de tempo de MusicXML al guardado condicional y Deshacer

Desde develop en 58ecd776, el anfitrión de referencia Python usó dos conexiones SQLite para probar un cambio de título justo antes de guardar. Rechazó el candidato obsoleto sin emitir recibo. Tras recargar y regenerar el candidato, guardó juntos el tempo inicial y los símbolos, conservando el título y los eventos de tempo posteriores. Deshacer y Rehacer restauraron ambas partituras byte a byte. La reconexión confirmó el resultado final. Quedaba comparar el guardado y Deshacer en JavaScript. El soporte para OSTFP y la publicación formal estaban pendientes. [Diagrama y pasos para un conflicto de guardado](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

<a id="musicxml冒頭テンポのcore候補を生成"></a>
## Preparar el tempo inicial de MusicXML en un candidato Core

Desde develop en 15af8b9c, la generación verifica ambos SHA-256 de la vista previa y añade a Core el tempo inicial y los símbolos que faltan. Siete pruebas comprobaron la conservación del JSON ajeno al cambio y de los decimales, la identidad exacta con el original si no hay cambios y el rechazo ante modificaciones o conflictos. El candidato de la CLI superó la validación 6.0 y la reapertura en ambos SDK. La escritura sobre el original, Deshacer y OSTFP seguían pendientes. El siguiente paso era el guardado condicional en el anfitrión de referencia. Publicación formal en espera. [Preparar y reabrir el candidato](../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

<a id="musicxml冒頭テンポの適用プレビューを追加"></a>
## Previsualizar la aplicación del tempo inicial de MusicXML

Desde develop en fa86f58d, un ejemplo de referencia Python lee MusicXML y el Core existente para decidir si añade o reutiliza un tempo inicial y un símbolo en el compás de Notation indicado, o si comunica un conflicto. Registra el SHA-256 de origen y el motivo de cada decisión. Pasaron diez pruebas, con diferencias decimales, representaciones numéricas equivalentes, colisiones de ID y símbolos vinculados a eventos. Después se comprobarían los bytes originales y se prepararía un candidato Core que conserve el JSON ajeno al cambio. Escritura, API pública y publicación formal pendientes. [Vista previa de la importación](../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

<a id="musicxmlの冒頭テンポの保存先をcoreサンプルで確認"></a>
## Mostrar dónde se guarda el tempo inicial de MusicXML en Core

Desde develop en f50aae5d, un ejemplo situó el tempo de reproducción de 108,125 BPM en el tick 0 de Core y la marca de negra con puntillo = 90 al comienzo del compás de Notation. Las fracciones exactas coincidieron con la lectura de MusicXML. El ejemplo superó la validación 6.0 y la lectura de notas en Python y JavaScript. La detección de conflictos y la escritura en proyectos existentes quedaban pendientes. Después se comprobaría un candidato frente al tempo y al ID de compás existentes. Publicación formal en espera. [Ubicación en Core y comprobaciones](../examples/sdk/musicxml-playback/README.md#tempo-placement)

<a id="musicxmlの冒頭テンポを読み取る参照ツールを追加"></a>
## Añadir un lector de referencia del tempo inicial de MusicXML

Desde develop en 7b133ad3, una herramienta de referencia lee las indicaciones iniciales de MusicXML 4.0 y devuelve en JSON la posición de origen, la marca impresa, el equivalente en negras, el tempo de reproducción explícito y el origen seleccionado. Pasaron cuatro pruebas con 23 casos de diagnóstico, la comparación con tres muestras y cuatro visitas de Core. El siguiente paso era comprobar la correspondencia con Core y Notation antes de escribir. La API pública, la escritura de Core, la reproducción y la publicación formal seguían pendientes. [Lector de referencia y diagnósticos](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

<a id="musicxmlの表示テンポと明示再生テンポを別々に照合"></a>
## Comprobar por separado el tempo impreso y el tempo explícito de MusicXML

Desde develop en dacbf78c, se compararon 135 BPM, 108 BPM y la ausencia de tempo explícito de reproducción. Se conservó la indicación de negra con puntillo = 90 y se confirmó que el primer compás de 2/4 duraba 10/9 segundos con 108 BPM explícitos y 8/9 segundos con 135 BPM derivados de la marca. Los tres casos superaron el XSD oficial 4.0 y el verificador. El siguiente paso era definir entradas y diagnósticos de la importación acotada. El convertidor, la salida de audio y la publicación formal estaban pendientes. [Tiempos esperados y código de verificación](../examples/sdk/musicxml-playback/README.md)

<a id="musicxmlの記譜と再生を照合するサンプルを追加"></a>
## Añadir un ejemplo para verificar la notación y reproducción de MusicXML

Desde develop en 9a44e76f, un ejemplo MusicXML contiene un crescendo solo para flauta, una indicación de negra con puntillo = 90, reproducción explícita a 135 BPM y casillas de primera y segunda vez. Superó el XSD oficial 4.0 y el verificador. El SDK Python abrió un Core preparado con los valores esperados y confirmó el inicio y fin de las notas en el orden 1→2→1→3. Después se añadiría un ejemplo en que el tempo explícito difiere del equivalente en negras. Quedaban pendientes el convertidor, la reproducción en una aplicación real y la publicación formal. [Diagramas y pasos de reproducción](../examples/sdk/musicxml-playback/README.md)

<a id="全トラックの一括解除を実daw向けの採取検証に追加"></a>
## Añadir la descongelación de todas las pistas a la verificación de capturas de DAW

Desde develop en db56f2e8, `--all-track-unfreeze` comprueba 13 etapas OSTFP con MIDI y audio, 59 WAV y el registro de revisiones. Verifica el estado congelado y los faders tras un guardado concurrente, ambas señales y los WAV conservados tras volver al original, y los ZIP tras Deshacer y Rehacer. Pasaron 29 pruebas sintéticas que detectan descongelación parcial, ZIP restaurado alterado, avance de revisión en un rechazo y señal MIDI incorrecta. La captura de una DAW real seguía pendiente de un adaptador compatible. Publicación formal en espera. [Capturar la descongelación de todas las pistas](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

<a id="一括解除の保存とundoを参照ホストで検証"></a>
## Verificar la descongelación global, el guardado y Deshacer en los anfitriones de referencia

Desde develop en 877a8616, un ejemplo de referencia descongela MIDI y audio simultáneamente en una revisión. Tras un conflicto de guardado, el ZIP conserva ambos registros de congelación y el valor de fader guardado por el otro editor. Tras recargar, se rechazan solicitudes basadas en el ZIP antiguo y se guarda una sola vez contra el ZIP actual. Un lector del formato público resolvió ambos WAV. Deshacer y Rehacer restauraron los ZIP anterior y posterior con exactitud. Los dos anfitriones coincidieron en 16 etapas guardadas. Reproducción en DAW real y publicación formal pendientes. [Diagrama de descongelación global, guardado y Deshacer](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

<a id="全トラックのフリーズを一括解除するsdk-apiを追加"></a>
## Añadir API del SDK para descongelar todas las pistas juntas

Desde develop en a271b9fe, `stageDraftTrackUnfreezeAll` y `stage_draft_track_unfreeze_all` comprueban que todas las pistas congeladas puedan recuperar las entradas originales y preparan un OSTFP candidato sin los registros de congelación. Se conservan los WAV y el mezclador. Si faltan entradas, se rechaza el candidato. Pasaron nueve casos en ambos SDK, entre ellos MIDI con audio, comparación por pista, ZIP de entrada obsoleto y actualización de referencias DSP. El siguiente paso era integrar el guardado condicional y Deshacer. Pruebas en DAW real y publicación formal pendientes. [Diagramas y ejemplos de descongelación global](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

<a id="再レンダーを実daw向けの採取検証に追加"></a>
## Añadir renderizados de reemplazo a la verificación de capturas de DAW

Desde develop en 69c1f849, `--rerender` verifica 12 etapas OSTFP, 48 WAV y los registros de revisión. Comprueba el fader guardado primero, el rechazo de entradas obsoletas, las vinculaciones e IDs de selección de ambos WAV y los ZIP tras Deshacer y Rehacer. Se mantiene el formato de captura existente. Pasaron 24 pruebas sintéticas para MIDI y audio, que detectan errores en hashes de entrada, señal maestra, IDs de selección y ZIP restaurados. La captura en una DAW real seguía pendiente de un adaptador compatible. Publicación formal en espera. [Capturar un renderizado de reemplazo](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

<a id="再レンダーの条件付き保存とundoを参照ホストで検証"></a>
## Verificar el guardado condicional y Deshacer al reemplazar renders

Desde develop en 726a4103, otra conexión guardó el fader después de preparar un candidato de reemplazo. El guardado en conflicto no emitió recibo y, tras recargar, el anfitrión siguió rechazando la propuesta basada en el ZIP anterior. El reemplazo basado en el ZIP actual se guardó en una sola revisión. Al reabrir se verificaron el nuevo WAV y el valor de fader que prevaleció. El WAV anterior siguió accesible y Deshacer y Rehacer restauraron exactamente cada ZIP. Node.js y Python coincidieron en 12 etapas guardadas. La prueba en una DAW real seguía pendiente. El siguiente paso era incorporar estas observaciones al procedimiento de captura independiente. Publicación formal en espera. [Diagrama de guardado y reapertura](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="再レンダーでフリーズ音声を差し替えるapiを追加"></a>
## Añadir API del SDK para sustituir audio congelado mediante un nuevo render

Desde develop en cf2dfaa3, `stageDraftTrackRerender` para TypeScript/JavaScript y `stage_draft_track_rerender` para Python preparan un WAV nuevo y su referencia en Manifest a partir del ZIP congelado. Actualizan solo el registro de congelación seleccionado en su misma posición y conservan el WAV anterior, otras congelaciones y las ediciones de mezcla. Ambos SDK superaron diez casos de reemplazo y 74 de congelación existentes. Quedaba comprobar el guardado condicional, la recarga y Deshacer en el anfitrión de referencia. Las pruebas en una DAW real aún requerían un adaptador compatible. Publicación formal en espera. [Diagrama y ejemplo de API](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

<a id="dawアダプターの起動と出力の照合を接続"></a>
## Ejecutar un adaptador de DAW y verificar su salida

Desde develop en f5d6ee52, `--host-adapter` pasa la solicitud JSON y el destino al adaptador de DAW y comprueba la salida en la misma ejecución. Tras verificarla, registra el SHA-256 del adaptador, de la solicitud y de cada salida. También acepta capturas previas. Un adaptador simulado cubrió captura básica y ampliada, salida anómala, tiempo agotado, resultados incompletos y destino ocupado. Faltaba probar una DAW real. El siguiente paso era conectar un adaptador a una DAW. Publicación formal en espera. [Comando del adaptador y campos JSON](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

<a id="実daw向けの採取検証にフリーズ中の編集を追加"></a>
## Verificar ediciones durante la congelación en capturas de DAW

Desde develop en 2838ec3b, `--device-edit` comprueba 11 etapas OSTFP, 44 WAV y el historial. Verifica que un rechazo conserva el estado guardado, que la descongelación y la edición se guardan juntas y que Deshacer y Rehacer restauran el ZIP y la señal. Sigue disponible la verificación original de seis etapas. Pasaron 12 pruebas sintéticas para MIDI y audio que también detectan revisiones, señales y ZIP restaurados incorrectos. La DAW y los plug-ins reales seguían sin verificar. El siguiente paso era obtener datos reales con un adaptador compatible. Publicación formal en espera. [Procedimiento ampliado de captura y verificación](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

<a id="フリーズ中の編集と解除を伴う編集の保存を照合"></a>
## Comparar ediciones durante la congelación y guardados con descongelación

Desde develop en 9dc1f9f5, los anfitriones de referencia de Node.js y Python compararon los cambios de fader con los cambios en controles del dispositivo original durante la congelación. Cambiar el fader conservó el WAV congelado. Editar solo el control original se rechazó. Descongelar y editar se guardó de forma condicional en una sola revisión. Un fallo al editar conservó el ZIP y el estado de notificaciones. Deshacer y Rehacer restauraron cada ZIP con exactitud. Coincidieron nueve etapas y dos rechazos. Faltaba verificar una DAW real y añadir las operaciones al procedimiento de captura independiente. Publicación formal en espera. [Diagrama de edición y guardado](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

<a id="途中で有効になるデバイスのフリーズ依存関係を検査"></a>
## Comprobar dependencias de congelación de dispositivos que se activan después

Desde develop en b14149a0, la preparación aplica en el mismo tick los pasos de automatización de activación y bypass, y comprueba los recursos DSP y el estado nativo que requieren los intervalos activos. La congelación excluye el tick final y la descongelación verifica toda la línea de tiempo activa. Ambos SDK superaron 74 casos, incluidos nueve nuevos. También pasaron las pruebas del anfitrión de referencia, de la ruta de señal y siete capturas simuladas. La ejecución DSP y una DAW real seguían sin verificar. Quedaba comparar los guardados al editar controles originales o faders durante la congelación. Publicación formal en espera. [Dependencias de candidatos de guardado](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

<a id="portable-dspの依存素材を検査してフリーズ解除を保存"></a>
## Verificar recursos de Portable DSP al preparar congelación y descongelación

Desde develop en 5b45bed4, la preparación verifica los grafos activos de Portable DSP, su asignación a canales y referencias a recursos como coeficientes. Actualiza conjuntamente la referencia SHA-256 de Production y los hashes del Manifest, conservando definiciones y archivos de coeficientes. Ambos SDK superaron 65 casos. También pasaron el anfitrión de referencia, la ruta de señal y siete capturas simuladas. La ejecución DSP y el ciclo en una DAW real seguían sin verificar. El siguiente paso era comprobar recursos activados más adelante por automatización de activación o bypass. Publicación formal en espera. [Diagrama de recursos y guardado](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

<a id="元のpcm-wavと素材の宣言値を照合"></a>
## Comparar el WAV PCM de origen con los metadatos declarados

Desde develop en 8ffbcba8, la preparación rechaza WAV PCM enteros compatibles cuando los fotogramas, los canales o la frecuencia de muestreo reales difieren de Production. Con tres casos nuevos, ambos SDK superaron 58 pruebas, además de las del anfitrión de referencia, la ruta de señal y siete capturas simuladas. Quedaba inspeccionar los recursos guardados en la ruta de reproducción de los dispositivos que usan Portable DSP. Probar en una DAW real requería un adaptador compatible. Publicación formal en espera. [Comprobación del recurso de origen](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="フリーズと解除の保存前に元の音声範囲を検査"></a>
## Comprobar los límites del audio antes de preparar congelación o descongelación

Desde develop en 1e9416ad, TypeScript/JavaScript y Python rechazan regiones que exceden los fotogramas declarados y fundidos cuya suma supera la longitud regional. Las comprobaciones existentes también rechazan referencias a pistas Core inexistentes. Pasaron 16 casos de congelación, diez de descongelación, 29 de metadatos y WAV congelados, el anfitrión de referencia y siete capturas simuladas. La decodificación de origen y una DAW real seguían sin verificar. El siguiente paso era cotejar WAVE PCM entero con los valores declarados usando `examples/sdk/track-freeze/check-stage.py`. Publicación formal en espera. [Diagrama y límites de preparación](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="オーディオトラックのフリーズで元のwavと配置を照合"></a>
## Comprobar el WAV de origen y su posición al congelar una pista de audio

Desde develop en fcc5fb8c, el verificador admite una sola región de audio. Resuelve el WAV mediante Manifest, prepara 22 500 fotogramas teniendo en cuenta por separado el desplazamiento dentro del recurso y el tick inicial, y los compara con la señal capturada y el WAV congelado. En la simulación, el fotograma de origen 1500 se colocó en el 3750 de la línea de tiempo y se verificó silencio a ambos lados. Detecta un desplazamiento de origen erróneo o cambios de región al descongelar. Capturar MIDI y audio de una DAW real aún requería un adaptador compatible. Publicación formal en espera. [Configuración y reproducción de la prueba](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="実dawのmidiフリーズ計測を照合する手順を追加"></a>
## Verificar capturas de congelación MIDI de una DAW

Desde develop en 4f6583f1, una herramienta compara seis etapas OSTFP y 24 WAV de un anfitrión externo. Comprueba la partitura y recursos originales, el WAV congelado, envíos pre y posfader y la señal maestra. Tras rechazar una descongelación obsoleta, y tras descongelar con la revisión actual y usar Deshacer, el ZIP debe coincidir con el del cambio de fader guardado. Cuatro capturas sintéticas comprobaron el resultado correcto y detectaron cambios de ZIP, tomas de envío intercambiadas y doble reproducción. Las pruebas en DAW y plug-ins reales aún requerían un adaptador compatible. Publicación formal en espera. [Pasos de captura y verificación](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="midiフリーズと2種類のセンドの信号を検証"></a>
## Verificar la congelación MIDI y las dos señales de envío

Desde develop en 06b16bc6, la inspección de reproducción en TypeScript/JavaScript y Python devuelve los envíos pre y posfader guardados. El anfitrión Python comparó el WAV congelado con 360 000 fotogramas PCM generados por el instrumento de prueba y la inserción. Durante la congelación se omitieron ambos procesos. Al reducir el fader a la mitad, el envío prefader siguió en 1920 y el posfader bajó de 1920 a 960. Al descongelar volvieron ambos procesos y se conservó el fader. JavaScript comprobó los envíos en cada etapa. Se repitieron 50 casos de congelación, seis etapas SQLite y 55 pruebas Python de bytes. Faltaba verificar la señal y los plug-ins en una DAW real y capturar audio, guardado y Deshacer con un adaptador compatible. Publicación formal en espera. [Ruta de señal y reproducción de la prueba](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

<a id="参照ホストでフリーズの条件付き保存undoと音声選択を検証"></a>
## Verificar guardado condicional, Deshacer y selección de audio al congelar

Desde develop en 55f769fb, se añadieron `examples/sdk/track-freeze/check-host.py` y un anfitrión Node.js. Una conexión SQLite independiente verificó datos guardados y registros de operación. Ambos SDK coincidieron en seis puntos de guardado. Un guardado de descongelación en conflicto conservó el ZIP existente y al reabrir se mantuvo la ganancia guardada primero. Deshacer restauró el ZIP anterior byte a byte. El ejemplo de una región solo leyó las muestras PCM renderizadas antes del fader mientras estaba congelada. Pasaron los 50 casos existentes. Faltaba verificar audio y plug-ins en una DAW real y reproducción MIDI. Después se comprobaría la ruta de instrumento, inserción y envíos. Publicación formal en espera. [Ejemplo de anfitrión de referencia](../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

<a id="フリーズ解除候補でミキサー設定と元の素材を保持"></a>
## Conservar el mezclador y los recursos originales al preparar la descongelación

Desde develop en 1a3b2a8b, TypeScript/JavaScript y Python preparan un OSTFP de borrador que descongela el canal elegido. Los candidatos coincidieron byte a byte y conservaron cambios posteriores de ganancia, panorama y envíos, congelaciones de otros canales, WAV existentes y referencias de Manifest. Si el canal ya estaba activo, se devolvía el ZIP original. Se rechazaban fuentes sin resolver o cambios del ZIP tras inspeccionarlo. Un lector OSTFP público abrió el resultado tras eliminar el último registro. Pasaron ocho casos de descongelación y 42 de congelación. El siguiente paso era conectar guardado condicional y Deshacer al anfitrión de referencia y comprobar la ruta de audio. Publicación formal en espera. [Ejemplo de candidato de descongelación](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

<a id="フリーズ音声を含む草案ostfpの保存候補を作成"></a>
## Preparar un OSTFP de borrador con audio congelado

Desde develop en 38e55655, TypeScript/JavaScript y Python empaquetan el WAVE PCM del anfitrión y los registros de congelación en un ZIP candidato. Se comprueba el SHA-256 del ZIP usado para renderizar y se conservan partitura, WAV previos y ajustes de mezcla. Los candidatos MIDI y de audio coincidieron byte a byte. Pasaron 13 casos de preparación, 11 de inspección con audio y 18 de declaraciones. Guardado condicional y reproducción corresponden al anfitrión. Quedaba usar `examples/sdk/track-freeze/check-stage.py` para comprobar un candidato que descongela el canal elegido y conserva el render y otros registros. Publicación formal en espera. [Diagrama y ejemplo de preparación](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="草案ostfpのフリーズ音声とフレーム数を照合"></a>
## Verificar el audio congelado y su número de fotogramas en un OSTFP de borrador

Desde develop en 8c571e2b, TypeScript/JavaScript y Python disponen de API de inspección para OSTFP de borrador. Resuelven el WAV incrustado mediante vinculaciones explícitas de Manifest y verifican canales, frecuencia de muestreo y fotogramas PCM. Los fotogramas necesarios se redondean al alza con exactitud a partir del BPM decimal y los cambios posteriores. Pasaron 18 casos de declaraciones y 11 de audio en ambos SDK. Los lectores públicos existentes siguieron rechazando el borrador. También pasaron la compilación de TypeScript, pruebas de duración de intervalos y comprobaciones del índice API. Reproducción y aplicación de congelación o descongelación pendientes. El siguiente paso era usar `examples/sdk/track-freeze/check-bound.py` al guardar el WAV, las vinculaciones de Manifest y el registro juntos. Publicación formal en espera. [Diagrama y ejemplo de inspección](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

<a id="保存済みトラックフリーズの宣言を両sdkで検査"></a>
## Inspeccionar las declaraciones guardadas de congelación en ambos SDK

Desde develop en 4b6910a3, TypeScript/JavaScript añadió `inspectDraftTrackFreezes` y Python añadió `inspect_draft_track_freezes`. Las API leen los ID de canal y recurso y el tick final de los registros guardados de Production. Informan de partituras obsoletas, declaraciones ausentes o duplicadas y discrepancias de canales, conservando el JSON original de Production. Pasaron la compilación TypeScript y 18 casos compartidos. El ejemplo comprobó además el SHA-256 de la partitura de un OSTFP existente. Estaban pendientes la resolución de recursos del Manifest, las comprobaciones PCM y de fotogramas, y la escritura de congelación o descongelación. El siguiente paso era conectar el resolutor del Manifest con la inspección PCM y de tempo. Publicación formal en espera. [Ejecutar el ejemplo de inspección](../examples/sdk/track-freeze/README.md)

<a id="音声付きostfpの同一性比較を小さな区間に分割"></a>
## Comparar archivos OSTFP con audio en bloques acotados

Desde develop en 59c7aa0b, las sesiones externas de TypeScript comparan bytes de OSTFP al editar o recargar en bloques de hasta 64 KiB. Las copias idénticas cargadas por separado no emitieron notificación de recarga. Se pudo confirmar un cambio de un byte al final y Deshacer restauró los bytes originales. Pasaron la compilación de TypeScript, las regresiones específicas y las pruebas de referencia VST3 en Windows con OSTFP con audio y Core independiente. Se mantuvieron las API públicas y las reglas del formato. Publicación formal en espera y sincronización con DAW de terceros pendiente de un adaptador. [Ejecutar el ejemplo de recarga](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="第三者dawの同期記録を照合するチェッカーを追加"></a>
## Añadir un verificador de registros de sincronización de DAW de terceros

Desde develop en 21fde66a, `examples/sdk/tools-editing/check_project_sync.py` comprueba nueve etapas desde la apertura de dos Tools hasta el cambio de permisos, el descarte de notificaciones y respuestas obsoletas, guardado, Deshacer/Rehacer y recarga. Comprueba también el OSTFP guardado y reabierto. Pasaron cuatro pruebas, incluida una con un adaptador simulado en otro proceso. El verificador rechazó información fuera de alcance, lecturas con suscripciones retiradas, notificaciones de más durante el guardado, audio alterado y referencias incoherentes de Production Session. La prueba con una DAW de terceros esperaba un adaptador compatible. El comando previsto era `check_project_sync.py --vst3 … --host-adapter … --host-build … --evidence …`. Publicación formal en espera. [Verificación en una DAW externa](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="redo後のvst3提案を両sdkで検証"></a>
## Verificar una propuesta VST3 después de Rehacer en ambos SDK

Desde develop en 0ce7661a, el plug-in VST3 de referencia en Windows propuso cambiar la velocidad de 75 a 65 tras Rehacer. Node y Python rechazaron la propuesta antes de editar con el permiso de lectura limitado a la altura. Con el permiso de edición de notas aplicaron y guardaron la misma propuesta una sola vez. Ambos Tools consultaron la revisión 5 una vez y la vista limitada recibió solo la altura sin cambios. Los OSTFP coincidieron y conservaron el WAV original y los recibos anteriores. Pasaron las pruebas de referencia de Windows, tanto con OSTFP con audio como con Core independiente, y la verificación del índice API.

La comparación previa del perfil de edición también superó 40 casos JSON y 30 casos VST3 de Windows en ambos anfitriones de referencia. En ese punto terminaron las comprobaciones de sincronización de referencia. Quedaba una prueba de interoperabilidad en una DAW de terceros mediante sus rutas reales de notificación, guardado y Deshacer/Rehacer. No había un adaptador compatible. El procedimiento utiliza `examples/sdk/tools-editing/check.py --vst3 … --host-adapter … --host-build … --evidence …` y registra las notificaciones y lecturas de las dos suscripciones en la DAW. Publicación formal en espera. [Verificar en una DAW externa](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="再接続後のredo保存と古い保存改訂の拒否を検証"></a>
## Verificar Rehacer tras reconectar y rechazar una revisión de guardado anterior

Desde develop en 73958a21, Node y Python guardaron Rehacer tras deshacer una edición del título hecha después de reconectar. El OSTFP con el título editado se restauró byte a byte y ambos Tools VST3 consultaron la revisión 4 una vez. Guardar no provocó otra lectura. Se verificaron por separado los recibos de edición del título y Rehacer. Se rechazó escribir desde una revisión de guardado anterior aun con contenido idéntico. En Windows pasaron las pruebas de OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. El siguiente paso era añadir una propuesta nativa de velocidad y comprobaciones de permisos al flujo posterior a Rehacer de `examples/sdk/tools-editing/project-sync-saved.mjs`. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再接続後の曲名編集をundoし保存内容を照合"></a>
## Deshacer una edición del título tras reconectar y verificar el contenido guardado

Desde develop en 20e16d95, Node y Python deshicieron y guardaron una edición del título tras reconectar. El OSTFP del guardado previo de velocidad, con su WAV, se restauró byte a byte. Se comprobaron por separado los recibos de la edición de velocidad, de la edición del título y de Deshacer. Los Tools VST3 de notas y de solo altura consultaron una vez la revisión 3 sin repetir la lectura al guardar. En Windows pasaron las pruebas de OSTFP con audio y Core independiente. Faltaba verificar DAW de terceros y la publicación formal quedó en espera. El siguiente paso era guardar Rehacer con `examples/sdk/tools-editing/project-sync-saved.mjs`, seguir la revisión 4 y rechazar escrituras desde una revisión anterior. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再接続後の初回編集を両vst3インスタンスに反映"></a>
## Reflejar la primera edición tras reconectar en las dos instancias VST3

Desde develop en f0a862d4, un proceso independiente reabrió el OSTFP, editó el título con un permiso nuevo y lo guardó. Los Tools VST3 de notas y de solo altura consultaron una vez la revisión 2. Las notificaciones duplicadas no provocaron otras lecturas. La vista de notas mantuvo la velocidad 75 y la vista limitada recibió la misma altura. Node y Python guardaron resultados idénticos y conservaron el WAV y el recibo de velocidad. En Windows pasaron las pruebas de OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. El siguiente paso era usar `examples/sdk/tools-editing/project-sync-saved.mjs` para deshacer la edición del título, restaurar el OSTFP del guardado de velocidad y verificar un recibo distinto. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3再接続時に音程側が先に表示できることを確認"></a>
## Permitir que el Tool de altura lea primero al reconectar VST3

Desde develop en e57d7bd3, se reprodujo dos veces que la vista de notas recién reconectada aún no podía leer la revisión 1. El Tool de altura leyó primero una vez y el de notas esperó. Al quedar disponible su respuesta, este leyó una vez la velocidad guardada sin otra notificación. Windows superó las pruebas de referencia para OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. El siguiente paso era editar el proyecto reabierto con `examples/sdk/tools-editing/project-sync-saved.mjs` y comprobar que cada suscripción VST3 alcanza la revisión 2. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込後のノートと音程をwindows-vst3で照合"></a>
## Comparar las vistas de notas y altura tras recargar en VST3 para Windows

Desde develop en 2222fbfd, se reconectaron las instancias VST3 de notas y de solo altura con las vistas que Node y Python obtuvieron tras guardar y recargar. Ambas consultaron una vez la revisión 1 y rechazaron antes y después un aviso de la revisión 10 de la conexión anterior. La vista de notas incluía velocidad 75 y la vista restringida recibió solo la misma altura. En Windows pasaron OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. Después se retrasaría la respuesta inicial de notas con `sdk/cpp/tests/tools_project_sync_vst3.cpp` para observar el efecto sobre la lectura de altura. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存したベロシティを別プロセスで再読込"></a>
## Reabrir la velocidad guardada en un proceso independiente

Desde develop en b769c7b6, procesos separados de Node y Python reabrieron el OSTFP guardado por el otro. Las suscripciones de título, solo altura y notas comenzaron en la revisión 1 y rechazaron las notificaciones e ID de lectura del proceso anterior. La vista de notas devolvió velocidad 75. La vista restringida devolvió solo la misma altura. También coincidieron las identidades de OSTFP y WAV y los recibos de Rehacer y de edición de velocidad. En Windows pasaron las pruebas de OSTFP con audio y Core independiente. Faltaba probar la reconexión inmediata de VST3 y las DAW de terceros. Después se reproducirían las nuevas suscripciones VST3 con `sdk/cpp/tests/tools_project_sync_vst3.cpp`. Publicación formal en espera. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="音程のみの権限からのベロシティ編集を拒否"></a>
## Rechazar cambios de velocidad con permiso de solo altura

Desde develop en 243fcd60, el mismo cambio de velocidad se envió primero desde una suscripción de solo altura. Node y Python lo rechazaron antes de invocar la edición y conservaron la revisión 9 y el OSTFP guardado. No hubo recibo nuevo ni lectura adicional de VST3 en Windows. Al reenviar idénticos ID y contenido con un permiso de edición de notas, se aplicó y guardó una sola vez. En Windows pasaron las pruebas con OSTFP con audio y Core independiente. La DAW de terceros seguía sin verificar y la publicación formal quedó en espera. Quedaba usar `examples/sdk/tools-editing/project-sync-saved.mjs` para reabrir el OSTFP final en otro proceso y verificar las vistas por permiso y los recibos. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後のベロシティ編集と音程のみの購読を照合"></a>
## Comparar un cambio de velocidad con una vista de solo altura tras resolver un conflicto

Desde develop en 2e8fac95, la prueba OSTFP con audio añadió un permiso separado de edición de notas tras guardar Rehacer en Node y Python. La velocidad de la nota cambió de 90 a 75. El Tool VST3 de solo altura en Windows leyó una vez y recibió solo la altura sin cambios. Los OSTFP guardados por ambos SDK coincidieron byte a byte y conservaron el WAV y las referencias a documentos. Se cotejó el recibo con la revisión de almacenamiento del Rehacer anterior. En Windows pasaron OSTFP con audio y Core independiente. Seguían pendientes las DAW de terceros y la publicación formal. El siguiente paso era comprobar el rechazo desde solo altura y la aceptación con permiso de edición mediante `examples/sdk/tools-editing/project-sync-reopen.mjs` y `project_sync_reload.py`. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後のredoを保存し保存記録を個別に照合"></a>
## Guardar Rehacer tras resolver un conflicto y comprobar cada recibo

Desde develop en e490dbb0, Rehacer restauró la edición del título recuperada y guardó la revisión 9. Node y Python produjeron OSTFP idénticos byte a byte, con el WAV. Se comprobaron por separado el guardado intermedio de otro proceso y los recibos de edición de título, Deshacer y Rehacer. Se rechazó una escritura desde una revisión anterior incluso al coincidir los bytes con el OSTFP actual. En Windows ambos Tools VST3 leyeron una sola vez en Rehacer, sin otra lectura al guardar. Pasaron OSTFP con audio y Core independiente. Seguían pendientes las DAW de terceros y la publicación formal. Después se cambiaría la velocidad con un permiso distinto y se verificaría que queda fuera de la vista de solo altura y que el OSTFP conserva edición y audio. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再試行の競合から復旧した後のundoを保存"></a>
## Guardar Deshacer al recuperarse de un conflicto al reintentar

Desde develop en dce97f98, Node y Python deshicieron la edición del título recuperada y guardaron la revisión 8. El OSTFP guardado por otro proceso, con su WAV, se restauró byte a byte. Se pudieron comprobar el guardado anterior y el de Deshacer por separado, mediante revisión de almacenamiento e ID de operación, aun con la misma identidad OSTFP. Se rechazó un guardado basado en una revisión anterior con contenido idéntico. En Windows ambos Tools VST3 leyeron una vez al deshacer y no al guardar. Pasaron OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. Quedaba guardar Rehacer y comprobar el OSTFP con el título restaurado y el recibo. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再試行の競合から復旧し新しい保存改訂で編集を継続"></a>
## Recargar tras un conflicto al reintentar y editar desde la nueva revisión

Desde develop en e703e783, tras rechazarse el reintento se descartó explícitamente la edición pendiente y se recargó como revisión 6 el OSTFP guardado por el otro proceso. Node y Python llevaron un nuevo cambio de título a la revisión 7 y lo guardaron contra la revisión de almacenamiento recuperada. Se cotejaron por separado los recibos del guardado anterior y el nuevo, y la operación rechazada no tuvo recibo. Los dos Tools VST3 de Windows leyeron una vez al recargar y otra al editar, sin otra lectura al guardar. Pasaron las pruebas con OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. Después se desharía la edición recuperada, se restauraría el OSTFP exacto del otro proceso y se verificaría un recibo distinto por la restauración. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存失敗と再試行の間に別プロセスの保存が入る場合を検証"></a>
## Verificar un guardado concurrente entre el fallo y el reintento

Desde develop en ef9d00bf, se provocó un fallo de escritura del recibo y otro proceso guardó un OSTFP diferente antes del reintento. Node y Python rechazaron el reintento obsoleto con el mismo ID de operación y conservaron las vistas de título y altura en edición y el OSTFP guardado por el otro proceso con su recibo. El rechazo no dejó recibo. La reproducción en Windows VST3 confirmó que no hubo una lectura adicional. Pasaron OSTFP con audio y Core independiente. Las DAW de terceros y la publicación formal seguían pendientes. El siguiente paso era recargar explícitamente el guardado que prevaleció y continuar desde su revisión. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後の保存記録の書き込み失敗と再試行を検証"></a>
## Verificar el fallo al escribir un recibo y el reintento tras resolver un conflicto

Desde develop en ff243d08, se provocó un fallo al escribir el recibo en el primer guardado después de recargar. Node y Python mantuvieron las vistas de título y altura de la revisión 5, el estado guardado de la revisión 4 y el OSTFP y el recibo que prevalecieron. Al quitar el fallo, el mismo ID de operación guardó una vez contra la revisión recuperada. VST3 en Windows no hizo lecturas extra en el fallo ni al reintentar con éxito. Se recompiló la sonda C++ y pasaron OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. Después se comprobaría el rechazo de un reintento obsoleto si otro proceso guarda entre el fallo y el reintento. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合から復旧したあとに新しい編集を保存"></a>
## Guardar una nueva edición tras resolver un conflicto

Desde develop en 27acdc07, tras recargar el OSTFP que prevaleció en el conflicto, el anfitrión de referencia editó mediante su suscripción de título y guardó la revisión 5. Node y Python guardaron el mismo OSTFP contra la revisión de almacenamiento recuperada. Conservaron los bytes del WAV y la vista de solo altura. El guardado anterior y el nuevo tuvieron recibos distintos y el rechazado no tuvo recibo. Los Tools VST3 de Windows leyeron una vez tras editar y no volvieron a leer al guardar. Pasaron OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. Después se provocaría un fallo del primer recibo tras recargar para comprobar que se puede reintentar la misma operación conservando la edición. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込後の保存競合と明示的な復旧を検証"></a>
## Verificar un conflicto de guardado y la recuperación explícita tras reabrir

Desde develop en 30047d62, otro proceso guardó un OSTFP diferente mientras el anfitrión reabierto editaba un título nuevo. Node y Python rechazaron el guardado con una revisión de almacenamiento obsoleta y la recarga normal. Conservaron el título en edición, la suscripción de solo altura y el OSTFP y el recibo que prevalecieron. Descartar explícitamente y recargar mostró el título guardado primero y borró el historial anterior de Deshacer. Windows VST3 leyó una vez al editar y otra al recargar explícitamente. El conflicto no provocó otra lectura. Se recompiló la sonda C++ y pasaron OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. Después se comprobaría que una nueva edición pueda guardar con la revisión recuperada. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストで旧購読からの編集を拒否し新しい購読で保存"></a>
## Rechazar una edición de la suscripción retirada y guardar con el permiso nuevo

Desde develop en 3069b05f, Node y Python reabrieron el OSTFP guardado por el otro SDK y enviaron la misma edición del título en la nueva revisión 1 desde suscripciones retiradas y nuevas. El permiso retirado se rechazó antes de llamar al manejador y preservó el proyecto guardado y el recibo. La suscripción nueva confirmó la revisión 2 y guardó contra la revisión de almacenamiento cargada. En Windows, los Tools VST3 de título y altura leyeron una vez después de editar, sin lecturas adicionales al rechazar o guardar. Con la sonda C++ recompilada pasaron OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. Después se comprobaría que se conservan la edición y las lecturas y que es posible recargar expresamente si otro proceso guarda tras reabrir. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスで開き直したときの曲名音程の購読を検証"></a>
## Verificar las suscripciones de título y altura al reabrir en procesos independientes

Desde develop en a6933068, procesos separados de Node y Python reabrieron el OSTFP en la base WAL del otro SDK y cotejaron sus bytes exactos, el WAV y los dos últimos recibos. Las suscripciones de título y solo altura comenzaron con ID nuevos y revisión de proyecto 1. Se rechazaron las notificaciones de revisión 6 y los ID de lectura de la conexión anterior. En Windows, VST3 también ignoró los avisos antiguos antes y después de leer, y cada Tool leyó una vez de su nuevo origen. Con la sonda C++ recompilada pasaron OSTFP con audio y Core independiente. Las DAW de terceros seguían sin verificar y la publicación formal quedó en espera. Después, `project-sync-reopen.mjs` y `project_sync_reload.py` debían rechazar ediciones de suscripciones retiradas y comprobar que el anfitrión reabierto puede guardar una edición con un permiso nuevo. [Diagrama de especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再送拒否のあとに新しい曲名編集を保存"></a>
## Guardar otra edición del título tras rechazar un reintento

Desde develop 29926050, los hosts de referencia Node y Python guardaron la revisión 6 con el mismo permiso del título, otro ID de propuesta y otro título. Se recuperaron ambos recibos y el nuevo OSTFP coincidió byte por byte con lo esperado. En VST3 para Windows, las Tools de título y altura leyeron una vez la revisión 6. Guardar no causó lecturas adicionales. La sonda C++ recompilada pasó las pruebas con Core independiente y OSTFP con audio. Siguen pendientes los DAW independientes y el lanzamiento formal. Sigue la prueba WAL de `examples/sdk/tools-editing/project-sync-saved.mjs` para abrir el OSTFP desde otro proceso, renovar ambas suscripciones y comprobar que se ignoran los avisos a la conexión previa. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存済みの曲名編集を再送しても再適用されないことを検証"></a>
## Verificar que el reintento no vuelve a aplicar una edición del título guardada

Desde develop 223965eb, tras guardar la revisión 5, se reenviaron el mismo ID y título con un permiso válido y la revisión más reciente. Node y Python devolvieron `SDK.IDEMPOTENCY_CONFLICT` antes de editar y conservaron la vista, la revisión de trabajo, el OSTFP y el quinto recibo. VST3 para Windows no realizó lecturas adicionales tras el rechazo. La sonda C++ recompilada pasó las pruebas con OSTFP con audio y Core independiente. Siguen pendientes los DAW independientes y el lanzamiento formal. Después, usa `project-sync-reopen.mjs` y `project_sync_reload.py` para guardar otro título con un nuevo ID y comprobar que ambas Tools leen una vez la revisión siguiente. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="旧購読と読み取り専用購読からの編集拒否を検証"></a>
## Rechazar ediciones desde suscripciones retiradas y de solo lectura

Desde develop 47a83863, se envió el mismo ID y cambio de título desde una suscripción de notas retirada y una nueva suscripción de solo lectura de alturas. Node y Python los rechazaron antes de editar y conservaron la vista, la revisión, los bytes del OSTFP y los recibos existentes. Con el permiso de título vigente se confirmó la misma propuesta una vez. VST3 para Windows no mostró lecturas adicionales en las dos etapas rechazadas. La sonda C++ recompilada pasó con OSTFP con audio y Core independiente. Siguen pendientes los DAW independientes y el lanzamiento formal. Después, usa `project-sync-reopen.mjs` y `project_sync_reload.py` para reenviar el ID confirmado con el permiso de edición válido para la revisión 5. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="取得範囲の切り替え後も別のtoolで編集保存できることを検証"></a>
## Mantener la edición y el guardado en otra Tool al cambiar el alcance de lectura

Desde develop 2e3b6b4f, los hosts Node y Python limitaron la vista de notas a las alturas. La suscripción existente del título editó y guardó la revisión 5. Ambos SDK coincidieron en avisos y vistas, y otra conexión verificó el OSTFP y el quinto recibo. En VST3 para Windows, cada Tool leyó una vez la revisión 5. Guardar no causó lecturas extra y el origen anterior no recibió más solicitudes. La sonda C++ recompilada pasó con Core independiente y OSTFP con audio. Siguen pendientes los DAW independientes y el lanzamiento formal. Usa `project-sync-reopen.mjs` y `project_sync_reload.py` para enviar la misma edición desde las suscripciones de notas retirada y de alturas de solo lectura, y comparar la revisión, vista y recibos conservados. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="読み取りの保留中にノートの取得範囲を音程だけに切り替え"></a>
## Cambiar a solo alturas mientras hay una lectura de notas pendiente

Desde develop c6452f9d, los hosts Node y Python cambiaron la suscripción de notas en la revisión 4 a solo alturas y registraron la vista. Rechazaron las lecturas de la suscripción retirada y sus avisos antiguos no afectaron a la nueva. En VST3 para Windows se cambió el origen durante una lectura pendiente. Aunque el origen anterior se puso al día, no recibió más solicitudes y el origen de alturas se leyó una vez. La Tool del título conservó la vista de la revisión 4 y su recuento de lecturas. La sonda C++ recompilada pasó con OSTFP con audio y Core independiente. Siguen pendientes los DAW independientes y el lanzamiento formal. Usa `examples/sdk/tools-editing/project-sync-reopen.mjs` y `project_sync_reload.py` para guardar otra edición del título y reproducir las dos vistas en la revisión 5 con VST3. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="ノート内容が同じでも古い改訂の応答をvst3で拒否"></a>
## Rechazar una respuesta VST3 obsoleta con los mismos bytes de notas

Desde develop 52ad3582, la reproducción WAL devolvió la revisión 3 con los mismos bytes que la 4 mientras la Tool de notas esperaba la 4. La Tool descartó la respuesta, conservó su salida y siguió esperando. Al llegar la revisión correcta, capturó una vez sin otro aviso ni lectura del título. La sonda C++ recompilada pasó la reproducción de Core independiente y OSTFP con audio en VST3 para Windows con los registros de Node y Python. Siguen pendientes los DAW independientes y el lanzamiento formal. Usa `sdk/cpp/tests/tools_project_sync_vst3.cpp` con `--wal-sync` para acotar el origen de notas durante una lectura pendiente y aislar el origen y los avisos anteriores. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3でノートの取得元だけがredoに遅れる場合を検証"></a>
## Verificar un origen de notas VST3 retrasado tras rehacer

Desde develop 148c2968, la reproducción WAL de `sdk/cpp/tests/tools_project_sync_vst3.cpp` mantuvo solo el origen de notas en la revisión 3. La Tool de título leyó primero la revisión 4 de rehacer. La de notas hizo dos intentos sin devolver una vista y siguió esperando la revisión 4. Cuando el origen se puso al día, capturó una vez sin otro aviso. La sonda C++ recompilada pasó las pruebas de VST3 para Windows con OSTFP con audio y Core independiente usando registros de Node y Python. Siguen pendientes los DAW independientes y el lanzamiento formal. Después, verifica que la Tool siga solicitando la revisión 4 si una respuesta obsoleta contiene los mismos bytes de notas. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3でundoより先にredoが届く場合を検証"></a>
## Verificar la llegada de rehacer antes de deshacer en VST3

Desde develop 93ca7156, la reproducción WAL de `sdk/cpp/tests/tools_project_sync_vst3.cpp` cambió el orden de los avisos. Las Tools de título y notas mantuvieron la revisión 2 editada mientras se retenía el aviso de deshacer. Al llegar primero el aviso de rehacer, ambas capturaron una vez la revisión 4. El aviso de deshacer tardío y el de rehacer duplicado dejaron intactas las vistas y el número de lecturas. La sonda C++ recompilada pasó con OSTFP con audio y la prueba básica de Core independiente en VST3 para Windows usando los registros de ambos SDK. Siguen pendientes los DAW independientes y el lanzamiento formal. Después, mantén el origen de notas en la revisión 3 mientras el título avanza a la 4 y verifica una sola captura cuando se ponga al día. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="wal経路のundoredo通知をwindows-vst3で再生"></a>
## Reproducir avisos WAL de deshacer y rehacer en VST3 para Windows

Desde develop f3e77f33, los hosts Node y Python registraron avisos y vistas de título y notas en siete etapas WAL y reprodujeron cada traza en dos instancias VST3 para Windows. Las trazas coincidieron. Cada Tool capturó una vez al conectar, editar, deshacer y rehacer. Guardar no causó lecturas. El título siguió las operaciones y las notas seleccionadas se conservaron. La sonda C++ recompilada pasó con OSTFP con audio y Core independiente. Siguen pendientes los DAW independientes y el lanzamiento formal. Usa `sdk/cpp/tests/tools_project_sync_vst3.cpp` con `--wal-sync` para retrasar deshacer hasta después de rehacer y comprobar que los avisos tardíos y duplicados no alteren lecturas ni vistas. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードでredoまで保存し4件の保存記録を照合"></a>
## Guardar hasta Rehacer y verificar cuatro recibos WAL

Desde develop 9d841e9e, Node y Python guardaron tras rehacer con un cuarto ID. El OSTFP fue idéntico al del segundo guardado. Las suscripciones de título y notas alcanzaron la revisión 4, se verificaron los cuatro recibos y se rechazó una escritura con la segunda revisión sin crear recibo. Pasaron Core independiente y OSTFP con audio en Windows. Se verificaron las suscripciones WAL del SDK. Quedaban pendientes la reproducción VST3 dedicada, los DAW independientes y el lanzamiento formal. Usa `examples/sdk/tools-editing/project-sync-saved.mjs` y `project_sync_reload.py` para registrar las vistas y avisos de deshacer y rehacer y verificar en VST3 una lectura por operación y ninguna al guardar. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="過去と同じostfpを保存したundoの記録を照合"></a>
## Verificar el recibo de Deshacer con un OSTFP idéntico

Desde develop aec7676f, `examples/sdk/tools-editing/project-sync-saved.mjs` añadió guardar tras deshacer. Dos procesos Node y Python guardaron un título, restauraron las vistas de título y notas y guardaron un OSTFP idéntico al primero con un tercer ID. Los recibos inicial y de deshacer se distinguieron por su revisión e ID. Se rechazó una escritura obsoleta sin crear recibo. VST3 para Windows pasó con Core independiente y OSTFP con audio. Quedaban pendientes los DAW independientes y el lanzamiento formal. Guarda tras rehacer con `project-sync-reopen.mjs` y `project_sync_reload.py` y verifica la edición y los cuatro recibos. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで連続した2回の保存記録を照合"></a>
## Verificar los recibos de dos guardados seguidos en modo WAL

Desde develop ab9fa558, `examples/sdk/tools-editing/project-sync-saved.mjs` usó `verifyWalSaveSnapshot` para probar dos guardados de título en cada proceso Node y Python durante una lectura abierta. Esa conexión conservó el OSTFP original sin los recibos nuevos. Otra conexión vio el último archivo y ambos recibos. Se rechazaron las consultas con identidades intercambiadas. VST3 para Windows pasó con OSTFP con audio y Core independiente. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, guarda tras deshacer y verifica si la revisión y el ID distinguen dos recibos para el mismo archivo. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで保存記録の書き込み失敗と再試行を検証"></a>
## Comprobar un fallo al escribir el recibo y su reintento en WAL

Desde develop 5272bd9e, un disparador WAL provocó el fallo de escritura del recibo en Node y Python. Tanto la conexión lectora anterior como la nueva conservaron revisión y bytes originales sin recibo nuevo. Al quitar el disparador, el reintento avanzó una revisión y confirmó archivo y recibo juntos. VST3 para Windows pasó con Core independiente y OSTFP con audio. Quedaban pendientes los DAW independientes y el lanzamiento formal. Usa `examples/sdk/tools-editing/project-sync-saved.mjs` y `verifyWalSaveSnapshot` para mantener una lectura durante dos guardados y verificar ambos recibos y el último archivo desde otra conexión. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで保存中の読み取りを検証"></a>
## Comprobar las lecturas durante un guardado en WAL

Desde develop e17beee4, `examples/sdk/tools-editing/project-sync-saved.mjs` añadió una prueba WAL de SQLite. Tras guardar con Node o Python, la conexión abierta siguió viendo el OSTFP original sin recibo nuevo. Una conexión nueva vio el archivo guardado y su recibo, y la anterior vio ambos al terminar la transacción. VST3 para Windows pasó con OSTFP con audio y Core independiente. Quedaban pendientes los DAW independientes y el lanzamiento formal. Usa `verifyWalSaveSnapshot` para provocar un fallo en el recibo, comprobar que otra conexión vea solo el original y que el reintento se confirme una vez al retirar el fallo. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="未使用の保存操作idに異なるostfpが届く場合を検証"></a>
## Probar dos OSTFP distintos con un ID de operación nuevo

Desde develop e3dc42ad, Node y Python prepararon OSTFP válidos distintos y comenzaron a guardar a la vez con el mismo ID y revisión. Solo uno se confirmó y el otro devolvió `SDK.IDEMPOTENCY_CONFLICT`. La revisión avanzó una vez y el recibo coincidió con los bytes confirmados. VST3 para Windows pasó con Core independiente y OSTFP con audio. Quedaban pendientes los DAW independientes y el lanzamiento formal. Añade una base WAL específica a `examples/sdk/tools-editing/project-sync-saved.mjs` y compara las lecturas cuando se confirma un guardado durante una lectura. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="同じ保存操作が2つのプロセスから届く場合を検証"></a>
## Reproducir el mismo guardado desde dos procesos

Desde develop 3a668487, la prueba preparó ambos procesos antes de enviar el mismo ID, revisión y OSTFP. Ambos devolvieron la misma revisión guardada, que avanzó una sola vez. Al enviar otro OSTFP válido con ese ID, ambos SDK devolvieron `SDK.IDEMPOTENCY_CONFLICT` y conservaron el ZIP y el recibo. VST3 para Windows pasó con OSTFP con audio y Core independiente. Quedaban pendientes WAL, los DAW independientes y el lanzamiento formal. Usa `examples/sdk/tools-editing/project-sync-saved.mjs` y `verifyConcurrentSaveReplay` para probar OSTFP distintos con un ID nuevo. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存の確定待ちとロールバックを別接続から検証"></a>
## Comprobar lecturas mientras un guardado espera y se revierte

Desde develop 91053863, `examples/sdk/tools-editing/project-sync-saved.mjs` añadió un proceso de guardado separado mientras se mantenía abierta una lectura de SQLite. Mientras el escritor esperaba, se veía el OSTFP original sin recibo nuevo. Tras confirmar, se veían el archivo y su recibo de la misma revisión. Después de agotar la espera del bloqueo y revertir, se conservaron el original y su revisión de almacenamiento. Pasaron las pruebas de VST3 para Windows con OSTFP con audio y Core independiente. Quedaban pendientes WAL, los DAW independientes y el lanzamiento formal. Después, verifica que dos procesos con el mismo ID y bytes avancen una vez y recuperen el mismo recibo. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="同じostfpを別の保存操作が確定した場合を検証"></a>
## Distinguir otra operación que guarda bytes OSTFP idénticos

Desde develop 176dd212, la prueba con OSTFP con audio comparó un guardado interrumpido antes de escribir con otro proceso que guardó los mismos bytes. Solo este último obtuvo un recibo. Reintentar la operación interrumpida con una revisión antigua produjo un conflicto y conservó la revisión ganadora y el ZIP. Pasaron las pruebas conjuntas JavaScript y Python de VST3 para Windows con Core independiente y OSTFP con audio. Quedaban pendientes los DAW independientes y el lanzamiento formal. Usa `examples/sdk/tools-editing/project-sync-saved.mjs` y `project_sync_reload.py` para comprobar la lectura antes y después de confirmar y tras revertir. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="書き込み前と確定後の中断を保存記録で区別"></a>
## Distinguir con recibos una interrupción antes o después de confirmar

Desde develop 30768536, la prueba terminó el proceso hijo antes de escribir en SQLite. Ningún SDK encontró un recibo con el ID y la identidad del archivo previsto. Se conservaron la revisión, los bytes y los avisos de suscripción. Un reintento explícito se confirmó una vez y el recibo confirmó el éxito tras perderse la respuesta. VST3 para Windows pasó con Core independiente y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, distingue la operación interrumpida de otra que guarda los mismos bytes. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスの保存応答を失ったときの復旧を検証"></a>
## Recuperar el resultado de otro proceso cuando se pierde la respuesta

Desde develop c924928f, se perdió la respuesta de un guardado condicional desde un host independiente que reabrió una edición de velocidad. La preparación de solo lectura obtuvo la identidad del OSTFP previsto. Los procesos JavaScript y Python confirmaron el archivo y el recibo y salieron sin responder. El host original consultó el recibo con esa identidad sin reenviar. Adoptó la revisión y guardó otro título, conservando velocidad 90 y el WAV. VST3 para Windows y Python pasaron con OSTFP con audio. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después prueba una salida antes de escribir, cuando no hay recibo. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスの保存記録を後続の保存から独立して確認"></a>
## Verificar el recibo de otro proceso tras un guardado posterior

Desde develop 34d49807, el host reabierto guardó en SQLite el recibo ligado al ID al guardar condicionalmente un título. Aunque el host original guardó luego otro título, el proceso independiente verificó el resultado anterior con su revisión e identidad de OSTFP. Se rechazó la consulta con el ID antiguo y el OSTFP más reciente, que se conservó. Coincidieron JavaScript y Python, y VST3 para Windows pasó con Core independiente y OSTFP con audio. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, recupera una respuesta perdida desde el recibo sin reenviar. [Diagrama de la especificación](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合と復旧をwindows-vst3で再生"></a>
## Reproducir conflictos de guardado y recuperación en VST3 para Windows

Desde develop b8c06c91, las trazas de ambos SDK añadieron nueve etapas de conflicto y recuperación entre procesos. VST3 para Windows no leyó de nuevo al guardar desde otro proceso, rechazar un guardado obsoleto o una recarga, ni al guardar correctamente. Cada Tool leyó una vez tras deshacer localmente, recargar de forma explícita y editar el título. Coincidieron las 44 etapas. Pasaron la sonda recompilada y la prueba de OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, registra el guardado del otro proceso y verifica su resultado tras guardar de nuevo. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合後元のホストで新しい保存版を採用"></a>
## Adoptar el guardado ganador en el host original

Desde develop c4543fa7, el host original descartó el deshacer sin guardar de la revisión 24 y adoptó el guardado del otro proceso como revisión 25. Ambos SDK rechazaron la recarga ordinaria y la confirmación de descarte con revisión antigua. Las suscripciones siguieron activas y se borró el historial anterior de deshacer y rehacer. Con la revisión SQLite adoptada, el host guardó otro título como revisión 26. Otro proceso confirmó título, velocidad 90 y WAV intacto; coincidieron todos los miembros. Pasaron Core independiente y OSTFP con audio en VST3 para Windows con Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, reproduce el conflicto y la recuperación en VST3 y cuenta las lecturas. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストから条件付きで曲名を保存"></a>
## Guardar un título de forma condicional desde un host reabierto

Desde develop 5ac571d5, un proceso reabrió la edición de velocidad guardada y guardó de forma condicional la revisión 2 del título con la revisión de SQLite original. El host original mantuvo su deshacer local como revisión 24 y se rechazó su sobreescritura con una revisión antigua. Otro lector verificó título, velocidad 90 y WAV. La prueba con OSTFP con audio en JavaScript y Python pasó. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, descarta explícitamente el trabajo del host original y reanuda las ediciones y guardados desde la revisión ganadora. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストの最初の編集をwindows-vst3で取得"></a>
## Leer la primera edición del host reabierto en VST3 para Windows

Desde develop 23eac50c, los hosts JavaScript y Python reabiertos editaron localmente el título y publicaron la revisión 2. Las Tools de título y notas de VST3 para Windows leyeron esa revisión una vez desde la conexión nueva y rechazaron el aviso antiguo de la revisión 21. Apareció el título nuevo, se conservaron la velocidad 90 y el WAV, y no cambiaron los bytes del OSTFP en SQLite. Pasaron la sonda recompilada y las pruebas de Core y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, guarda desde el host reabierto y comprueba el conflicto con el original. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="独立ホストへの再接続をwindows-vst3で照合"></a>
## Verificar la reconexión con hosts independientes en VST3 para Windows

Desde develop 61c8e320, VST3 para Windows reprodujo las vistas de título y notas de hosts JavaScript y Python independientes que reabrieron un OSTFP. Ignoró el aviso retirado de la revisión 21 antes y después de la lectura nueva. Cada Tool leyó una vez la revisión 1, la nota conservó velocidad 90 y no se leyó de nuevo el origen retirado. Pasaron la sonda recompilada y la prueba de OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, captura en VST3 la primera edición del host reabierto. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存済みのベロシティ編集を別のsdkで開き直す"></a>
## Reabrir una edición de velocidad con el otro SDK

Desde develop 80e8425f, un proceso Python independiente abrió un OSTFP guardado por JavaScript y viceversa. En ambos sentidos coincidieron título, velocidad 90 de la nota seleccionada, identidades de ZIP y WAV y revisión SQLite. Cada host nuevo emitió una suscripción en la revisión 1 y rechazó las lecturas y avisos de revisión 21 del host anterior. No hubo escrituras. VST3 para Windows pasó con Core independiente y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, pasa las vistas del host independiente a VST3 y comprueba que los avisos antiguos no causen lecturas. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="ベロシティ編集済みのostfpを独立ホストで開き直す"></a>
## Reabrir el guardado de velocidad en un host independiente

Desde develop 49b116c2, otro proceso Node.js abrió el mismo almacén SQLite mientras seguía abierta la sesión original. El nuevo host se suscribió al título y a las notas desde la revisión 1 y rechazó avisos y lecturas antiguos de la revisión 21. Coincidieron la velocidad 90, las identidades del OSTFP y del WAV y la revisión guardada. No heredó el historial de deshacer o rehacer ni escribió en el almacén. VST3 para Windows pasó con OSTFP con audio. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, guarda y reabre con SDK distintos. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="履歴の切り替えを選択ノートのvst3ビューで照合"></a>
## Verificar cambios de historial en la vista de notas seleccionadas de VST3

Desde develop d1c5387e, se registraron nueve etapas de vistas de título y notas y se reprodujeron las trazas JavaScript y Python en VST3 para Windows. Una edición fallida, el rechazo de un rehacer antiguo y guardar no provocaron lecturas nuevas. Cada Tool leyó una vez por revisión confirmada. La velocidad pasó de 100 a 90 en la revisión 21 y volvió a 100 al deshacer en la 22. Pasaron las 35 etapas, la sonda recompilada y las pruebas de Core y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, reabre la edición desde otro proceso y verifica el audio y las nuevas suscripciones. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undo後の新しい編集でredo履歴が切り替わる条件を検証"></a>
## Verificar cuándo una nueva edición sustituye el historial de Rehacer

Desde develop 5f65c3db, tras quitar una escala con deshacer en la revisión 18, se intentó una edición VST3 de velocidad. Al fallar la preparación de la vista, ambos SDK aún pudieron rehacer la escala. Al volver al mismo OSTFP y pedir una propuesta nueva, la edición confirmada cambió la velocidad de 100 a 90 y dejó sin efecto el rehacer anterior. Los archivos de ambos SDK coincidieron, incluido el WAV, y deshacer la edición nueva restauró el ZIP original. Pasó la prueba de VST3 para Windows usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Reproduce después las vistas de notas y título en VST3 y verifica que los fallos y rechazos no causen lecturas añadidas. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoredoの失敗と再試行をwindows-vst3で再生"></a>
## Reproducir fallos y reintentos de Deshacer y Rehacer en VST3

Desde develop a3fcdc70, las trazas de avisos y vistas de ambos SDK llegaron a 26 etapas. VST3 para Windows no leyó de nuevo al fallar deshacer o rehacer ni al guardar. Cada Tool leyó su alcance una vez tras los reintentos confirmados en 16 y 17 y el deshacer de la revisión 18. Coincidieron revisiones, avisos y valores JSON. Pasaron la sonda recompilada, Core independiente y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, intenta editar tras deshacer y comprueba si el éxito determina que se conserve el historial de rehacer. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoとredoの表示生成が失敗しても再試行できることを確認"></a>
## Reintentar Deshacer y Rehacer tras fallar la vista

Desde develop 872b0912, se provocó un fallo al preparar la vista de secciones durante deshacer y rehacer en OSTFP con audio. Ambos SDK rechazaron la confirmación y conservaron las vistas de título, armonía y secciones, el OSTFP de trabajo, el ZIP y la revisión guardados. El fallo no envió avisos. Tras recuperar la proyección, se confirmaron deshacer en la 16 y rehacer en la 17 y se restauraron exactamente sus bytes; otro deshacer también funcionó. VST3 para Windows con Python pasó. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, compara las lecturas de VST3 durante el fallo y el reintento. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="編集候補を確定するまで既存の表示と保存済みの状態を保つ"></a>
## Conservar las vistas confirmadas mientras se prepara una edición

Desde develop 95ee7cbd, se solicitó otra operación mientras se preparaba el reintento de una propuesta VST3. JavaScript usó un controlador asíncrono y Python reentró en el síncrono. Ambos devolvieron la revisión 14 a las suscripciones existentes y rechazaron otra edición, guardado, cambio de suscripción o deshacer. Se conservaron el ZIP y los avisos hasta confirmar y guardar una vez la edición original como revisión 15. VST3 para Windows pasó con Core independiente y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, reintenta deshacer y rehacer tras un fallo al generar la vista. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="表示生成失敗からの再試行をwindows-vst3で再生"></a>
## Reproducir un fallo de vista y su reintento en VST3 para Windows

Desde develop 9fc36565, las trazas añadieron fallo de proyección, reintento y guardado, y deshacer y guardado. Las dos instancias VST3 para Windows no hicieron lecturas adicionales al fallar o guardar, y leyeron una vez en el reintento 15 y el deshacer 16. Coincidieron las trazas de título, armonía y secciones. Pasaron la sonda recompilada y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, retén un candidato preparado antes de publicarlo y verifica que el host solo devuelva vistas confirmadas. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読ビューの生成に失敗した編集を安全に再試行"></a>
## Reintentar una edición de forma segura si falla la vista de suscripción

Desde develop bd105766, la primera aplicación de una propuesta VST3 en la revisión 14 no pudo generar la vista de secciones. Ambos SDK rechazaron la confirmación y conservaron las tres vistas, el OSTFP de trabajo y el guardado, sin avisos. Tras arreglar la proyección, reintentar el mismo ID y revisión se confirmó una vez como 15 y se guardó. Se rechazaron reintentos posteriores. Guardar tras deshacer restauró el ZIP externo exacto. VST3 para Windows pasó con Core independiente y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, verifica las lecturas de VST3 durante el fallo, el reintento y deshacer. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案は失効したまま"></a>
## Deshacer hasta los mismos bytes no reactiva una propuesta antigua

Desde develop ae7dd9d7, se intentó aprobar una propuesta VST3 pendiente de la revisión 12 tras restaurar el mismo ZIP con deshacer en la 14. Ambos SDK la rechazaron antes de editar y conservaron la suscripción, el almacén y los avisos. Una propuesta nueva obtenida en la 14 devolvió los mismos bytes y pudo guardarse en la 15. Coincidieron todos los miembros, incluido el WAV. Guardar al deshacer restauró exactamente el OSTFP externo. VST3 para Windows con Python pasó. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, reintenta una propuesta nueva tras fallar la generación de su vista. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="両sdkの同期クライアントでundo後の応答を検証"></a>
## Comprobar respuestas de Deshacer en los clientes de sincronización

Desde develop 8ac2c393, ProjectSyncClient en JavaScript y Python se suscribió por separado a título, armonía y secciones y reemplazó la lectura pendiente de revisión 13 por el deshacer 14. Ambos rechazaron contenido antiguo, una respuesta obsoleta con los bytes restaurados y una respuesta 14 de otra suscripción. No devolvieron una vista lista mientras esperaban y finalizaron al recibir la respuesta 14 correcta. VST3 para Windows pasó con Core independiente y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, verifica que el contenido restaurado idéntico no reactive una propuesta antigua. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undo後に届く旧改訂の読み取り応答を拒否"></a>
## Rechazar respuestas de lectura antiguas tras Deshacer

Desde develop 9da4bc18, las Tools de VST3 para Windows que esperaban el deshacer 14 recibieron primero la vista 13 real y luego el contenido restaurado marcado como 13. Rechazaron ambas respuestas. Cada Tool de título, armonía o secciones siguió pidiendo la 14 y actualizó al recibir la respuesta correcta. Pasaron la sonda recompilada y OSTFP con audio con JavaScript y Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, prueba el mismo caso en ambos ProjectSyncClient. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoの通知が編集より先に届いたときの取得を確認"></a>
## Leer la vista restaurada cuando Deshacer llega primero

Desde develop 6f0fb532, se retuvo el aviso de edición 13 y se envió primero el deshacer 14. Aunque la vista restaurada coincidía con la 12, cada Tool VST3 leyó la 14 una vez. El aviso 13 no provocó lecturas antes ni después. Ambas trazas cubrieron mantener título y armonía y cambiar de armonía a secciones. Pasaron la sonda Windows y Core independiente y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, rechaza las respuestas de vista antiguas además de los avisos. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読切り替え失敗後の編集とundoをvst3で再生"></a>
## Reproducir edición y Deshacer tras fallar un cambio de suscripción

Desde develop 083354d9, las trazas JavaScript y Python pasaron a 15 etapas. VST3 para Windows no hizo lecturas adicionales al rechazar un alcance indefinido ni al guardar. Cada Tool leyó una vez al recibir edición 13 y deshacer 14 en la suscripción original. Se cubrieron título, armonía y el cambio a secciones. Pasaron la sonda Windows y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, entrega los avisos de edición y deshacer en orden inverso y verifica una lectura de la revisión nueva. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読の切り替え失敗時に既存の編集権限を維持"></a>
## Conservar permisos de edición si falla el cambio de suscripción

Desde develop 89b78eba, se probó cambiar a una vista indefinida en la revisión 12 tras restaurar un OSTFP externo con deshacer. Ambos SDK lo rechazaron y siguieron leyendo por la suscripción anterior. La propuesta VST3 pendiente invocó el editor original una vez y guardó la revisión 13. Se rechazó el reintento y guardar al deshacer restauró exactamente el ZIP externo. Coincidieron todos los miembros guardados. VST3 para Windows pasó con Core independiente y OSTFP con audio usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, cuenta las lecturas VST3 de los avisos de edición y deshacer. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="旧購読のvst3編集提案を適用前に拒否する"></a>
## Rechazar una propuesta VST3 de una suscripción retirada

Desde develop b245fd6b, tras recuperar un OSTFP con audio, se obtuvo una propuesta de escala desde una suscripción de armonía con escritura y se cambió a secciones de solo lectura en la misma revisión 10. Ambos SDK rechazaron aplicar desde la suscripción anterior y la nueva antes de editar, guardar o notificar. Una propuesta nueva con el mismo contenido obtenida con otro permiso de escritura sí se guardó. Pasaron las pruebas VST3 para Windows con JavaScript y Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, verifica que un cambio rechazado conserve los permisos y la propuesta inicial. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="sdkが発行したセクション購読をvst3で再生"></a>
## Reproducir en VST3 una suscripción de secciones emitida por el SDK

Desde develop f54b89b6, JavaScript y Python cambiaron armonía a secciones en la revisión 11. Rechazaron lecturas y consultas de avisos de la suscripción retirada, y los clientes rechazaron su respuesta y su aviso pendientes. Las reproducciones separadas en VST3 para Windows leyeron una vez en 11 y otra al deshacer en 12. El título siguió suscrito. Pasaron Core independiente y OSTFP con audio en VST3 usando Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, verifica que se rechace una edición pendiente de la suscripción retirada. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="和声の取得待ちで購読を解除する"></a>
## Desvincular armonía durante una lectura pendiente

Desde develop 33a4606b, VST3 para Windows desvinculó armonía durante la espera de la revisión 11. El origen desvinculado rechazó lecturas incluso tras ponerse al día. Se ignoraron avisos antiguos antes y después de reconectar a título en la misma revisión 11, y la Tool de título inicial mantuvo su recuento. Al deshacer, ambas suscripciones activas de título recibieron la revisión nueva. Pasaron la sonda recompilada y OSTFP con audio con JavaScript y Python. Quedaban pendientes los DAW independientes y el lanzamiento formal. Después, repite la reconexión con una vista de secciones emitida por el SDK. [Diagrama y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)
