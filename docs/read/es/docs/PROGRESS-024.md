<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-024.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-024.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-024.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-024.md)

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

[Todos los registros](PROGRESS.md) · 2301–2400

<a id="sdkからサイドチェーンの接続ゲインを保存する"></a>
## Guardar la ganancia de la conexión de cadena lateral desde el SDK

Se añadió a TypeScript y Python una API para cambiar la ganancia de una conexión de cadena lateral en OSTFP. En Windows se comparó la salida de ambos SDK miembro por miembro y los 4.500 fotogramas reabiertos con CLAP nativo coincidieron con un cálculo independiente. Los siguientes pasos son las pruebas de referencia de GitHub en los tres sistemas operativos. La publicación formal sigue en pausa.

<a id="保存したサイドチェーンの接続ゲインを編集する"></a>
## Editar la ganancia guardada de la conexión de cadena lateral

El host de referencia de Windows guardó una reducción de unos 6,02 dB en la conexión del detector. Al reabrir, la amplitud del detector se redujo a la mitad y la salida CLAP coincidió con el cálculo independiente. Se conservaron byte a byte la partitura, los WAV y el estado del complemento. Se rechazaron revisiones obsoletas y ediciones dirigidas a otro dispositivo. La publicación formal sigue en pausa.

<a id="clapサイドチェーンの再生結果をos間で照合する"></a>
## Comparar la cadena lateral CLAP entre sistemas operativos

Se compararon los resultados de Linux en GitHub y los de Windows local. Los 4.500 cuadros estéreo coincidieron byte a byte antes de editar, tras guardar y al reabrir mediante el adaptador. También coincidieron el contenido guardado y el enrutamiento. Una tarea de CI ahora reúne y compara los resultados de los tres sistemas. La publicación formal sigue en pausa.

<a id="clapの保存と再読込を3つのosで共通検証する"></a>
## Compartir la verificación de guardado y reapertura CLAP en tres sistemas

Linux, macOS y Windows usan en CI la misma verificación de reproducción de referencia, guardado y reapertura del adaptador. La verificación pasó localmente en Windows y exportó el OSTFP guardado, 4.500 cuadros PCM, la observación de ruta y el recibo. GitHub ejecutará las nuevas comprobaciones en los demás sistemas. La publicación formal sigue en pausa.

<a id="clapの保存と再読込をホストアダプターで自動実行する"></a>
## Ejecutar el guardado y reapertura CLAP mediante un adaptador

En Windows el adaptador JavaScript de referencia se ejecutó por separado para guardar y reabrir. El verificador comparó el OSTFP guardado, los 4.500 cuadros PCM y la observación de la ruta, y rechazó un adaptador que modificó la copia de entrada. La comprobación de GitHub ahora exporta los resultados. La publicación formal sigue en pausa.

<a id="ホストによるostfpの保存と再読込を照合する"></a>
## Verificar el guardado OSTFP y la captura al reabrir de un host

La prueba de referencia de Windows reabrió un OSTFP guardado con los miembros ZIP reordenados y verificó que el archivo y los 4.500 cuadros PCM coincidieran con la edición CLAP esperada. Rechazó el audio anterior y un guardado con un cambio de ganancia ajeno a la edición. La publicación formal sigue en pausa.

<a id="clapの変更前と保存後を別プロセスで照合する"></a>
## Comparar CLAP antes y después de guardar en procesos separados

El host de referencia de Windows editó el umbral y la relación mediante OSTF Tools y guardó el estado en OSTFP. Un proceso nuevo reabrió el archivo. Las dos capturas coincidieron con el audio esperado en los 4.500 cuadros y se conservaron la conexión de cadena lateral y los recursos de audio. El verificador rechazó el audio o recibo original presentado como resultado guardado. La publicación formal sigue en pausa.

<a id="clapの実ポートと素材参照を接続記録で照合する"></a>
## Comparar el puerto CLAP activo y las entradas de audio en un registro de ruta

En Windows, el host JavaScript de referencia abrió CLAP y registró el puerto de detección utilizado, el origen, el estado, ambos recortes WAV y el PCM resultante. El verificador cotejó el registro con OSTFP y rechazó otro puerto, destino, recorte o identidad de captura incluso con el mismo PCM. La publicación formal sigue en pausa.

<a id="ホストのclap出力と入力ostfpを照合記録に残す"></a>
## Registrar la salida CLAP y el OSTFP de entrada en un recibo

En Windows se capturó la salida del host JavaScript de referencia y se generó un recibo con el nombre, la compilación y las identidades del OSTFP de entrada y del PCM. La nueva comprobación rechazó otro archivo de entrada y un recibo modificado para declarar el enrutamiento restaurado. El recibo registra la coincidencia del PCM y deja sin verificar el enrutamiento interno del DAW. La publicación formal sigue en pausa.

<a id="第三者ホスト向けにclap再生の検証セットを出力する"></a>
## Exportar una prueba de reproducción CLAP para otros hosts

El host de referencia de Windows exportó el OSTFP de entrada, el PCM de referencia y el recibo. Sin iniciar un complemento, el verificador resolvió la ruta y los recursos guardados y comparó 4.500 cuadros con un cálculo independiente. Rechazó el PCM modificado incluso con un hash actualizado. La comprobación de GitHub ahora exporta los archivos de referencia. La publicación formal sigue en pausa.

<a id="clap不在時の3つの方針を照合する"></a>
## Verificar tres políticas cuando CLAP no está disponible

El host de referencia de Windows verificó la entrada sin procesar, el silencio y la vista previa suspendida según sus políticas guardadas. Se descartaron los candidatos del mismo nombre con otro ID o con el mismo ID en otro formato. La edición del título conservó el estado y la conexión en cada caso. Al cargar el efecto CLAP original se reprodujo el mismo audio procesado. Pasaron siete pruebas de regresión de estado. La publicación formal sigue en pausa.

<a id="clapが利用できない環境でostfpを編集する"></a>
## Editar un OSTFP sin el complemento CLAP disponible

El host de referencia de Windows informó de la ausencia del complemento y ofreció una vista previa de la entrada sin procesar según la política guardada. Al cambiar el título de la partitura y guardar OSTFP, se conservaron el estado, la conexión y los recursos de audio. Un proceso CLAP nuevo reprodujo el audio procesado original muestra a muestra. Pasaron siete pruebas de regresión de estado. La publicación formal sigue en pausa.

<a id="javascriptとpythonで同じclap入力を復元する"></a>
## Restaurar las mismas entradas CLAP con JavaScript y Python

En Windows, ambos SDK resolvieron de forma independiente los recortes WAV de entrada principal y detección en el mismo OSTFP. Coincidieron la conexión y los recortes, y los 4.500 cuadros de salida estéreo de procesos CLAP independientes coincidieron byte a byte. Pasaron siete pruebas de regresión de estado. La publicación formal sigue en pausa.

<a id="clapの主入力と検出入力を別々の素材から復元する"></a>
## Restaurar la entrada principal y el detector CLAP desde archivos separados

El host de referencia de Windows restauró 4.500 cuadros de los WAV estéreo y mono de OSTFP desde distintos desplazamientos guardados. Con formas de onda distintas a izquierda y derecha, las salidas de bloque completo y bloques divididos coincidieron muestra a muestra. Tras la recuperación, ambos canales volvieron a la entrada principal guardada. Pasaron quince pruebas CLAP y siete de regresión de estado. La publicación formal sigue en pausa.

<a id="clapサイドチェーンのリリースを複数ブロックで照合する"></a>
## Verificar la recuperación de la cadena lateral CLAP entre bloques

El host de referencia de Windows leyó 4.500 cuadros de detección de una región WAV guardada. Dividir en el primer cuadro silencioso del detector y procesar el resto en bloques de 127 cuadros produjo el mismo resultado muestra a muestra que el bloque completo. Ambos canales coincidieron con un cálculo independiente durante la atenuación y la recuperación, y volvieron al nivel original. Pasaron quince pruebas CLAP y siete de regresión de estado. La publicación formal sigue en pausa.

<a id="clapサイドチェーンのフェーダーとミュートを照合する"></a>
## Verificar el fader y el silencio de la cadena lateral CLAP

El host de referencia de Windows reabrió seis archivos OSTFP y comprobó las diferencias entre la toma previa al fader, la posterior y la ganancia de la conexión en ambos canales. El seguimiento del silencio silenció el detector. La señal continuó al desactivar ese seguimiento y una conexión inactiva también envió silencio. Pasaron siete pruebas de regresión de estado. La publicación formal sigue en pausa.

<a id="保存したclapサイドチェーンの入力を復元する"></a>
## Restaurar la entrada de cadena lateral CLAP guardada

El host de referencia de Windows resolvió un cuadro WAV mono a partir de la conexión y el vínculo de recursos de OSTFP y lo envió al puerto CLAP real. Rechazó un ID de puerto distinto y suministró silencio a la instancia sin conexión. Verificó la salida tras guardar y deshacer. Pasaron quince pruebas CLAP y siete de regresión de estado. La publicación formal sigue en pausa.

<a id="clapサイドチェーンの設定をostfpで再現する"></a>
## Recuperar los ajustes de cadena lateral CLAP desde OSTFP

El host de referencia de Windows identificó dos instancias CLAP del mismo canal de mezcla por ID de dispositivo y guardó en OSTFP la instancia editada. Procesos nuevos reprodujeron los ajustes y la salida de audio de cada instancia. La partitura, el WAV y el estado de la otra instancia se conservaron byte a byte. Deshacer restauró el ZIP original. Pasaron quince pruebas CLAP y siete de regresión de estado. La publicación formal sigue en pausa.

<a id="ostf-toolsからclapサイドチェーンを操作する"></a>
## Controlar la cadena lateral CLAP desde OSTF Tools

El host de referencia de Windows leyó el umbral y la relación del compresor CLAP y los publicó en el catálogo de OSTF Tools. La vista previa conservó los ajustes y el audio. Con el detector activo, aplicar y deshacer el ajuste cambió la reducción entre 9 dB y 13,5 dB. Con el detector en silencio, la entrada principal pasó intacta. Pasaron las 15 pruebas CLAP. La publicación formal sigue en pausa.

<a id="clapサイドチェーンの処理中に設定を読み込む"></a>
## Cargar los ajustes de cadena lateral CLAP durante el procesamiento

El host de referencia de Windows cargó los mismos ajustes guardados durante el procesamiento. La automatización produjo 3 dB de reducción en el bloque activo y los ajustes recuperados produjeron 6 dB en el siguiente. El host recibió el aviso y leyó los valores recuperados. Pasaron las 15 pruebas CLAP. La publicación formal sigue en pausa.

<a id="clapサイドチェーンを別インスタンスで再現する"></a>
## Reproducir la cadena lateral CLAP en una instancia nueva

El host de referencia de Windows cargó el umbral y la relación guardados en una nueva instancia CLAP. Con la misma entrada principal y señal de detección, ambas instancias coincidieron muestra a muestra con el procesamiento directo en C++, en bloques completos y divididos. Pasaron las 15 pruebas CLAP. La publicación formal sigue en pausa.

<a id="clapサイドチェーンのしきい値と比率を調整する"></a>
## Ajustar umbral y relación en la cadena lateral CLAP

El host CLAP puede controlar el umbral y la relación. Cada cambio se aplica en el cuadro indicado y conserva la envolvente del detector. El host de referencia verificó guardado y recuperación del estado, varios cambios en una posición y la conservación de ajustes tras un bloque fallido. La publicación formal sigue en pausa.

<a id="clapホストでサイドチェーンを試す"></a>
## Probar una cadena lateral en el host CLAP de referencia

Se añadió a Portable DSP un ejemplo CLAP con entrada principal estéreo y detector mono. El host de referencia cotejó la ganancia controlada por el detector, los bloques divididos, el procesamiento in situ y el rechazo de conexiones inválidas con el procesador C++ directo. La publicación formal sigue en pausa.

<a id="2本のwavでサイドチェーンを実行する"></a>
## Ejecutar una cadena lateral con dos WAV

El compresor WAV independiente admite archivos separados para el programa y el detector. En Windows se verificaron entradas PCM16 y PCM24 mezcladas, salidas idénticas con distintos tamaños de bloque y el rechazo de frecuencias o longitudes distintas y de un detector WAV truncado. La publicación formal sigue en pausa.

<a id="pythonからサイドチェーンを使う"></a>
## Usar una cadena lateral externa desde Python

Se añadió la cadena lateral externa intercalada y planar al compresor independiente de Python para Portable DSP. En Windows se verificaron la igualdad con el procesamiento continuo al cambiar de disposición, la conservación del estado ante rutas inválidas y la compresión ordinaria con una DLL anterior. La publicación formal sigue en pausa.

<a id="c-abiからサイドチェーンを使う"></a>
## Usar una cadena lateral externa desde la ABI de C

Se añadió procesamiento de cadena lateral externa intercalada y planar a la ABI 1 de Portable DSP con identificadores de capacidad. En Windows, el ejemplo C independiente igualó el procesamiento continuo al cambiar de disposición y conservó el estado tras entradas inválidas o solapadas. La publicación formal sigue en pausa.

<a id="チャンネル別バッファーでサイドチェーンを使う"></a>
## Usar búferes por canal para la cadena lateral

El compresor C++ de Portable DSP admite búferes por canal para el programa y el detector. En Windows, cambiar de formato intercalado a separado durante el flujo coincidió con procesar de forma intercalada de principio a fin. Se rechazaron los búferes de detector y salida solapados y las muestras no válidas, conservando el audio y el estado. La publicación formal sigue en pausa.

<a id="独立cコンプレッサーでサイドチェーンを使う"></a>
## Usar una cadena lateral en el compresor C++ independiente

El compresor C++ de Portable DSP admite ahora un detector mono o estéreo separado para atenuar el programa. En Windows se verificó un resultado idéntico al dividir el bloque y cambiar de detector mono a estéreo. Una entrada no válida conservó el audio y el estado. La publicación formal sigue en pausa.

<a id="ostfpの処理前後を同じ時間軸で比較する"></a>
## Comparar el audio OSTFP antes y después del procesamiento

Se añadió un ejemplo que mide el WAV vinculado en OSTFP y el WAV renderizado en ventanas alineadas de 384 cuadros. En Windows, los cálculos independientes confirmaron los picos y el RMS de ambos archivos en las 176 ventanas. El SVG usa escalas comunes de tiempo y amplitud. El JSON registra las mediciones y las huellas SHA-256. La publicación formal sigue en pausa.

<a id="ostfpの再現音をwavで試聴する"></a>
## Escuchar como WAV la salida del OSTFP guardado

El ejemplo ahora escribe un `output.wav` PCM24 tras volver a abrir y procesar el OSTFP. En Windows, todas las muestras coincidieron con la salida de JavaScript y un inspector WAV independiente confirmó los picos en 176 ventanas de 384 cuadros. La comprobación detectó un WAV modificado incluso con su huella actualizada. La publicación formal sigue en pausa.

<a id="同梱wavから両sdkが独立にpcmを読み込む"></a>
## Decodificar el WAV del paquete por separado en ambos SDK

JavaScript también resuelve el recurso Core de OSTFP y decodifica el WAV PCM24 del paquete como entrada Float64. En Windows las entradas y salidas de ambos SDK coincidieron byte a byte. La comparación rechazó la entrada de referencia alterada, una sustitución por PCM16 y la ausencia del vínculo con el recurso Core. La publicación formal sigue en pausa.

<a id="試聴wavとエフェクトをostfpから再現する"></a>
## Reproducir el WAV de audición y sus efectos desde OSTFP

Se añadió un ejemplo que guarda el WAV de audición, un filtro pasaaltos de 880 Hz y una ganancia lineal de 0,5 en un OSTFP. En Windows, las salidas Float64 de Python y JavaScript coincidieron byte a byte en 67 584 cuadros estéreo. Frente al procesamiento independiente del WAV, la diferencia máxima fue de un código PCM24. Las dos comprobaciones del paquete terminaron sin diagnósticos. La misma comparación se añadió a GitHub Actions en Linux. La publicación formal sigue en pausa.

<a id="試聴wavのハイパスとゲインを実測で照合する"></a>
## Verificar el paso alto y la ganancia en el WAV de escucha

Se aplicaron un paso alto de 880 Hz y una ganancia lineal de 0,5 al WAV de escucha CLAP. Los picos antes y después se midieron en el mismo eje. En Windows, el RMS de salida del A4 final fue el 22,28 % del original frente al 22,35 % calculado. El lanzamiento formal sigue en pausa.

<a id="ノート図とwavの実測ピークを同じ軸で確認する"></a>
## Comparar notas y picos WAV medidos en el mismo eje

La escucha mide el máximo absoluto del PCM24 en ventanas de 384 cuadros y lo dibuja en la línea temporal de notas. En Windows, un inspector WAV independiente coincidió en las 176 ventanas y confirmó el silencio tras el acorde y tras el corte final. El lanzamiento formal sigue en pausa.

<a id="試聴版のノートイベントをフレーム軸で図示する"></a>
## Dibujar los eventos de la escucha sobre una línea de cuadros

La comparación genera ahora un SVG con los inicios de nota, cambios de tono y ganancia, liberaciones y cortes a partir del programa WAV. El manual incluye la figura de la escucha y las verificaciones de GitHub la regeneran y comparan. El lanzamiento formal sigue en pausa.

<a id="clapとc-abiの演奏を試聴できる長さに伸ばす"></a>
## Alargar la interpretación de CLAP y la ABI de C para escucharla

La versión de escucha de 1,408 segundos alarga los tiempos de las notas. En Windows, CLAP y la ABI de C renderizaron 67 584 cuadros estéreo y produjeron archivos WAV idénticos en PCM16 y PCM24. El lanzamiento formal sigue en pausa.

<a id="clapとc-abiで同じ演奏をwavにする"></a>
## Renderizar a WAV la misma interpretación con CLAP y la ABI de C

CLAP y la ABI de C renderizaron la misma interpretación de 640 cuadros con distintos tamaños de bloque. Los eventos incluían cambios de ganancia y afinación durante la nota y un corte. En Windows, todas las muestras de ambos canales coincidieron en PCM16 y PCM24. El lanzamiento formal sigue en pausa.

<a id="clapのブロック分割と終了通知の再送を照合する"></a>
## Comparar los bloques de CLAP y el reenvío de finales de nota

Se dividen los mismos 640 cuadros de tres formas para comparar ambos canales y cinco notificaciones de final de nota. Una ejecución adicional rechaza temporalmente una de dos notificaciones simultáneas y comprueba que solo esa se reenvía en el bloque siguiente. También se corrigió el código de prueba rechazado por GCC y MSVC en la ejecución anterior de GitHub. El lanzamiento formal sigue en pausa.

<a id="ノートオンと同時のclap演奏表現を検証する"></a>
## Comprobar la expresión de CLAP en el cuadro de inicio de nota

El tono y el volumen del mismo cuadro determinan el tono inicial y el ataque independientemente del orden. El host de referencia comparó un bloque de 64 cuadros con bloques de 16 y 48 y verificó dos notificaciones de final en el mismo cuadro. El lanzamiento formal sigue en pausa.

<a id="clapノートidで同じキーの重なりを区別する"></a>
## Distinguir notas de la misma tecla mediante el ID de CLAP

El instrumento de referencia de ocho voces usa eventos de nota nativos de CLAP. El host verificó afinación y volumen independientes en dos notas sobre la misma tecla y comprobó que las notificaciones de liberación y corte devolvieran el ID original. El lanzamiento formal sigue en pausa.

<a id="clap参照音源で一音の音程を変更する"></a>
## Cambiar la afinación de una nota en el instrumento CLAP de referencia

Los instrumentos CLAP de referencia monofónico y de ocho voces aceptan un desplazamiento en semitonos para las notas sostenidas. En Windows se verificó la combinación con la inflexión del canal, el aislamiento de la misma tecla en otro canal, el reinicio al iniciar la nota y la reversión de bloques con valores inválidos. El lanzamiento formal sigue en pausa.

<a id="和音の一音に演奏表現を適用する"></a>
## Aplicar expresión a una nota del acorde

El ejemplo WAV cambia la ganancia y eleva a F4 el E4 que está sonando. En Windows, las dos rutas de renderizado usaron distintos límites de bloque y coincidieron con una diferencia de hasta un paso de cuantización en los 49 152 cuadros estéreo de PCM16 y PCM24. El lanzamiento formal sigue en pausa.

<a id="独立cとc-abiの和音wavを比較する"></a>
## Comparar los WAV del acorde en C++ y mediante la ABI de C

En Windows, ambos renderizadores escribieron el mismo acorde de tres notas. Los 49 152 cuadros estéreo de PCM16 y PCM24 coincidieron con una diferencia máxima de un paso de cuantización. La comparación se añadió a las pruebas del ZIP en los tres sistemas operativos. Los resultados de CI están pendientes. El lanzamiento formal sigue en pausa.

<a id="独立cの和音をpcm24でも書き出す"></a>
## Exportar PCM24 empaquetado desde el ejemplo autónomo de acordes en C++

El ejemplo de acordes ofrece PCM24 empaquetado. Se vuelve a leer la misma interpretación en PCM16 y PCM24 para comprobar el número de fotogramas, la posición de las notas y una muestra pequeña que se redondea a cero en PCM16. La publicación formal queda en espera.

<a id="配布zipから和音とwavツールの試験を実行する"></a>
## En Linux, macOS y Windows, se comprueba que el ejemplo autónomo compilado contra la biblioteca instalada registre las dos pruebas: WAV de acordes y herramienta WAV. La publicación formal queda en espera.

Ejecutar las pruebas del acorde y de la herramienta WAV desde el ZIP de código fuente

<a id="独立cの和音サンプルから再生用wavを書き出す"></a>
## Exportar un WAV reproducible desde el ejemplo autónomo de acordes en C++

El ejemplo de acordes escribe un WAV PCM16 estéreo de 48 kHz y comparte la escritura de cabeceras y la creación exclusiva de archivos con la herramienta WAV. La prueba comprueba las posiciones de las notas, el silencio tras la liberación y la conservación de un archivo existente. La publicación formal queda en espera.

<a id="独立cの和音サンプルでボイスプールの分割処理を照合する"></a>
## Comparar las divisiones de bloques del banco de voces en el ejemplo autónomo de acordes en C++

El ejemplo envía los eventos del acorde al banco de voces en un bloque y en bloques de 8 y 17 cuadros. Los eventos que caen en un límite se procesan en el bloque siguiente. Cada salida se compara muestra por muestra con la mezcla de voces individuales. La publicación formal queda en espera.

<a id="clap参照ホストをwindows標準の検索パスで起動する"></a>
## Ejecutar el anfitrión CLAP de referencia con la ruta de búsqueda del sistema de Windows

El anfitrión CLAP de referencia compilado con MinGW enlaza estáticamente el entorno de ejecución del compilador. El anfitrión y el validador independiente se ejecutan con solo los directorios de sistema de Windows en la ruta de búsqueda. La publicación formal queda en espera.

<a id="先読みリミッターのブロック分割を照合する"></a>
## Comparar distintas divisiones de bloques del limitador con anticipación

El host CLAP de referencia divide la entrada estéreo a 48 kHz y 44,1 kHz en bloques regulares e irregulares y compara la salida muestra a muestra. También comprueba el procesamiento con el mismo búfer de entrada y salida. La publicación formal queda en espera.

<a id="試聴結果と計測svgに拍子変更を示す"></a>
## Mostrar cambios de compás en la escucha y en el SVG de medición

El reloj de la partitura informa del tick de origen y la posición exacta en fotogramas de cada cambio de compás del fragmento. El SVG de medición muestra la nueva métrica y comparte un marcador con el cambio de tempo si coinciden. La publicación formal queda en espera.

<a id="拍子が変わるスコアを小節番号で試聴する"></a>
## Escuchar compases numerados con cambios de métrica

Cuando el compás cambia en sus límites, la escucha resuelve números correlativos o visibles. La prueba que pasa de 6/8 a 4/4 compara los intervalos con la selección explícita de ticks de origen. La publicación formal queda en espera.

<a id="拍子が変わるスコアをsource-tickで区間試聴する"></a>
## Escuchar por ticks de origen un fragmento con cambios de compás

La escucha directa y mediante MCP acepta los ticks de origen inicial y final. Comprueba que las notas queden dentro del intervalo y usa el mapa de tempo para calcular los fotogramas de audio. La publicación formal queda en espera.

<a id="試聴wavのヘッダーと最終フレームを検査する"></a>
## Comprobar la cabecera y el último fotograma del WAV de escucha

Tras renderizar una escucha, el cliente abre el WAV y comprueba el formato de la cabecera y el número de fotogramas. Lee el último fotograma PCM para detectar archivos truncados aunque la cabecera indique el número correcto. La publicación formal queda en espera.

<a id="試聴wavの応答を要求した形式と照合する"></a>
## Comprobar el recibo del WAV de escucha con el formato solicitado

El cliente de escucha verifica el nombre del WAV, número de fotogramas, frecuencia de muestreo, número de canales y profundidad PCM de la respuesta. Cualquier discrepancia produce un error e interrumpe la comparación antes del siguiente renderizado. Las pruebas también aceptan la respuesta PCM16 anterior que omite la profundidad. La publicación formal queda en espera.

<a id="指定したクリップを含むostfpを再読込して試聴する"></a>
## Volver a abrir y escuchar un OSTFP con un clip reservado

La nueva prueba genera el segundo compás de un arreglo en 6/8 en un clip de dos compases, guarda el OSTFP y lo vuelve a abrir. Comprueba que los eventos de escucha y el WAV PCM24 coinciden con la disposición habitual y que el enrutamiento y el adjunto se conservan. La publicación formal queda en espera.

<a id="後続小節で指定したクリップを自動選択から外す"></a>
## Reservar clips asignados a compases posteriores

En el ejemplo de cuatro compases, la selección automática omite los clips asignados explícitamente a compases posteriores. Aplica las reglas habituales a los clips vacíos restantes o indica el compás y la pista si todos los candidatos están reservados. La publicación formal queda en espera.

<a id="生成先クリップの重複を作曲前に検出する"></a>
## Detectar clips de destino duplicados antes de componer

Si una parte del ejemplo de composición de cuatro compases repite el mismo identificador de clip, el ejemplo indica la parte y los compases afectados antes de componer. La nueva prueba comprueba que Core independiente y OSTFP rechazan el duplicado de un clip de dos compases y conservan los bytes de entrada. La publicación formal queda en espera.

<a id="作曲前に各小節の候補クリップを確認する"></a>
## Consultar los clips aptos para cada compás antes de componer

Se añadió `--list-clips` en los ejemplos de composición sin conexión de ambos SDK. La lista indica los identificadores de clip aptos y el rango de ticks de origen de cada compás. En Windows, Core y OSTFP devolvieron la misma lista, excluyeron clips desactivados y conservaron los bytes originales. La publicación formal queda en espera.

<a id="4小節の作曲で生成先クリップidを指定する"></a>
## Seleccionar los clips para una composición de cuatro compases

Ambos ejemplos aceptan destinos por compás desde un JSON `--clip-map` y los validan. Los compases sin selección usan las reglas habituales. Las pruebas de Core y OSTFP verificaron los destinos elegidos y que un clip de otro compás no genera salida. La publicación formal sigue en pausa.

<a id="作曲例が条件を満たす空クリップを選ぶようにする"></a>
## Seleccionar un Clip vacío elegible en el ejemplo de composición

Ambos compositores exigen que el clip preferido esté activo, vacío y cubra todo el compás. Usan una alternativa elegible única de la misma pista y rechazan candidatos ambiguos o compases con notas existentes. La publicación formal sigue en pausa.

<a id="ルーティング付きostfpの生成からpcm24試聴までを照合する"></a>
## Verificar la composición OSTFP con enrutamiento hasta la escucha PCM24

Se componen cuatro compases en un OSTFP preparado en 6/8 y se vuelve a abrir para comprobar Score, recurso y enrutamiento Production. Los eventos y el WAV PCM24 del compás 2 coinciden con el Core independiente. La publicación formal sigue en pausa.

<a id="作曲結果を新しいファイルへ保存して試聴する"></a>
## Guardar composiciones en una ruta nueva y escucharlas

Ambos ejemplos aceptan `--output`, rechazan sobrescribir archivos y no crean salida si falla el último compás. Se escucharon el OSTFP y el Core con los mismos ajustes y se compararon sus WAV PCM24. Se regeneraron los enlaces de ejemplos de la referencia API. La publicación formal sigue en pausa.

<a id="既存ostfpの4小節をルーティング付きで生成する"></a>
## Arreglar cuatro compases en un OSTFP existente con enrutamiento

Los ejemplos de composición sin conexión de ambos SDK abren un OSTFP existente y aplican Harmony y cuatro compases de Phrase. Se compararon en Windows los bytes del archivo entre los SDK y el Score Core independiente, y se verificó la conservación del enrutamiento y los recursos. El fallo del último compás no emite resultados intermedios. La publicación formal sigue en pausa.

<a id="フレーズ比較の2つの試聴を同じmcp接続で書き出す"></a>
## Renderizar ambas escuchas del fragmento en una sesión MCP

La comparación descubre el grupo de voces una vez y envía ambos programas con nombres WAV distintos mediante una sesión. La medición comienza tras ambos renderizados. La publicación formal sigue en pausa.

<a id="フレーズ試聴のピークとrmsを範囲全体で比較する"></a>
## Comparar pico y RMS de todo el fragmento de escucha

El ejemplo MCP acepta `--compare-summary-only`. Renderiza dos WAV temporales y usa el resumen WAV local para calcular diferencias de pico y RMS. La medición por ventanas ofrece posiciones de pico y SVG. La publicación formal sigue en pausa.

<a id="プラナーwav比較からmcpの範囲サマリーを利用する"></a>
## Usar el resumen MCP en la comparación WAV planar

El cliente planar descubre la herramienta de resumen de rango en modo resumen. Los inspectores anteriores usan una sola ventana y devuelven el mismo formato. Ambas rutas cotejan los picos medidos con los reportados al exportar. La publicación formal sigue en pausa.

<a id="ローカルjsonとmcpにwav比較サマリーを公開する"></a>
## Exponer el resumen WAV por JSON local y MCP

La comparación de pico y RMS se puede usar mediante `compare_summary` y `portable_dsp_wav_compare_summary`. Ambas utilizan la medición de la CLI y los clientes MCP pueden consultar los esquemas de entrada y salida. La publicación formal sigue en pausa.

<a id="ローカルwav比較で範囲全体の値だけを取得する"></a>
## Obtener solo el resumen de rango en la CLI WAV local

La opción `--summary-only` devuelve picos, RMS y diferencias por canal sin generar una lista de ventanas. Funciona con rangos de cuadros y archivos completos. La publicación formal sigue en pausa.

<a id="分割比較中のwav変更を検出する"></a>
## Detectar cambios de WAV durante la comparación por lotes

La CLI local coteja ambos archivos después de inspeccionar el rango completo y tras cada lote. Termina con `input_changed` si detecta cambios. Se probaron reescrituras de igual longitud y la eliminación durante la inspección. La publicación formal sigue en pausa.

<a id="ローカルcliで長いwavの比較を分割して測定する"></a>
## Comparar WAV largos por lotes en la CLI local

La CLI independiente divide rangos que superan el límite de ventanas y devuelve un resultado con las posiciones absolutas y la última ventana más corta. El RMS se mide sobre toda la selección. La publicación formal sigue en pausa.

<a id="ローカルcliから2つのwavを比較する"></a>
## Comparar dos WAV desde la CLI local

La herramienta WAV independiente recibe los nombres de entrada y salida con `compare` y devuelve picos y RMS alineados como JSON. `describe-comparison` informa de las entradas y opciones disponibles. La publicación formal sigue en pausa.

<a id="wav比較中の元ファイル変更を検出する"></a>
## Detectar cambios en el WAV de entrada durante la comparación

El cliente de comparación planar coteja la identidad, el tamaño y las marcas de tiempo de la entrada al exportar e inspeccionar. Descarta las mediciones si detecta cambios. La prueba reescribe un archivo de la misma longitud durante la comprobación previa, la exportación y la inspección, y confirma que el cliente se detiene en cada etapa. La publicación formal sigue en pausa.

<a id="wavの先読み上限をpcmの浮動小数点変換なしで調べる"></a>
## Consultar el límite de anticipación con los datos PCM originales

La comprobación del límite valida directamente los bytes PCM y omite la conversión a muestras de coma flotante. Comparte con el procesador las verificaciones de longitud y relleno de PCM de 24 en 32. Se probaron datos truncados y relleno distinto de cero en el segundo bloque. La publicación formal sigue en pausa.

<a id="wav比較で書き出し前に先読み上限を照会する"></a>
## Consultar el límite de anticipación antes de comparar WAV

Si se configura la anticipación o la memoria, la comparación de WAV consulta el límite por MCP antes de solicitar la salida e informa del máximo si se excede. Con una biblioteca anterior sin la consulta, el procesador verifica el presupuesto durante la preparación. La publicación formal sigue en pausa.

<a id="ローカルmcpでwavの先読み上限を調べる"></a>
## Consultar el límite de anticipación del WAV por MCP local

El servidor MCP local de Portable DSP informa del límite de anticipación de un WAV de su directorio de audio con el presupuesto indicado. En Windows, las pruebas por stdio coincidieron con la CLI, rechazaron una ruta de salida, una ruta fuera del directorio y una entrada inexistente, y comprobaron que no se crearon archivos. La publicación formal sigue en pausa.

<a id="wavを書き出す前に先読み上限を調べる"></a>
## Consultar el límite de anticipación antes de exportar el WAV

La CLI y el ejemplo Python de Portable DSP validan por bloques el WAV de entrada y determinan cuántos cuadros de anticipación admite el presupuesto de memoria antes de crear el archivo de salida. En Windows se verificó la exportación en el límite, el rechazo al superarlo por un cuadro, cero con un presupuesto pequeño, null con una biblioteca anterior y el rechazo de WAV truncados o con relleno 24-in-32 PCM distinto de cero. El siguiente paso es verificar el acceso a la comprobación desde MCP local. La publicación formal sigue en pausa.

<a id="指定した先読みで書き出したwavを比較する"></a>
## Comparar WAV procesados con una anticipación elegida

El cliente de comparación independiente pasa los ajustes opcionales de anticipación y memoria de historial a la herramienta WAV. Comprueba la latencia indicada y mide el WAV resultante mediante el inspector separado. La CLI rechaza estos ajustes en otros modos. La publicación formal sigue en pausa.

<a id="wav処理で先読みフレーム数と履歴用メモリを指定する"></a>
## Configurar la anticipación compensada en la cadena WAV independiente

La cadena WAV independiente acepta los ajustes de anticipación y memoria de historial por CLI, Python y MCP. Mantiene los valores predeterminados y el informe original. La anticipación mayor conserva la duración incluso en archivos cortos. Si se supera el presupuesto no se publica una salida. La publicación formal sigue en pausa.

<a id="独立pythonから先読みフレーム数の上限を取得する"></a>
## Exponer a Python independiente la consulta de anticipación nativa

El ejemplo Python consulta el límite nativo antes de crear el limitador. Distingue un símbolo opcional no disponible de un límite de cero cuadros y rechaza enteros que no caben en un tamaño nativo. En Windows se comprobó el límite de preparación, dos bibliotecas anteriores y la renderización estéreo existente. La publicación formal sigue en pausa.

<a id="c-abiから先読みフレーム数の上限を取得する"></a>
## Exponer la consulta de anticipación a través de la ABI de C

Los anfitriones C consultan la anticipación permitida sin crear el limitador. Una capacidad de la ABI 1 identifica el símbolo opcional. El ejemplo C verifica la creación en el límite, el rechazo del siguiente valor, la falta de anticipación disponible y un puntero de salida nulo. La publicación formal sigue en pausa.

<a id="履歴用メモリ上限から先読み可能なフレーム数を取得する"></a>
## Consultar cuántos fotogramas de anticipación permite la memoria

El limitador C++ consulta el mayor número de fotogramas de anticipación para un flujo y un presupuesto sin reservar memoria. La preparación usa el mismo cálculo. Las pruebas mono y estéreo recorrieron todos los presupuestos de 0 a 256 bytes y comprobaron el último ajuste aceptado, el primero rechazado y el cero para configuraciones no válidas. La publicación formal sigue en pausa.

<a id="独立cホストでパラメーターの範囲を表示する"></a>
## Mostrar rangos de parámetros desde el anfitrión C++ independiente

El ejemplo C++ instalado muestra los identificadores, las unidades y los límites inclusivos o exclusivos de los descriptores públicos. Las pruebas a 44,1 kHz y 96 kHz validaron el rango de corte. El ejemplo rechazó una frecuencia cero y texto no válido. La publicación formal sigue en pausa.

<a id="cでローパスとリミッターの設定範囲を公開する"></a>
## Exponer rangos tipados para preparar el filtro y el limitador en C++

El paso bajo y el limitador publican descriptores tipados de corte, techo, recuperación y anticipación en C++. La preparación usa los mismos límites. El ejemplo con la biblioteca instalada prueba el límite del corte a 48 kHz, los extremos y valores no válidos del limitador y el presupuesto de memoria de anticipación. La publicación formal sigue en pausa.

<a id="インストール済みcライブラリで左右別の処理をつなぐ"></a>
## Ejecutar un filtro y un limitador por canales con la biblioteca C++ instalada

El ejemplo C++ independiente encadena un paso bajo de un polo y un limitador anticipado sobre búferes estéreo del anfitrión. CTest con la biblioteca instalada comparó cinco tamaños de bloque con la referencia intercalada, incluidas entradas vacías y de un fotograma. El clip de siete fotogramas compensó dos fotogramas de retardo y alcanzó un pico lineal de 1.0. La publicación formal sigue en pausa.

<a id="wav全体のピークとrmsをmcpで要約する"></a>
## Informar el pico y RMS del archivo completo desde el cliente MCP

El cliente de comparación puede medir todo el rango en una solicitud y devolver solo los picos, RMS y diferencias de cada canal. El pico se coteja con el informe del procesador. Una prueba de entrada y salida estándar en Windows comprobó el RMS con un cálculo independiente sobre 8.193 cuadros PCM16 y un WAV vacío. La publicación formal sigue en pausa.

<a id="区間数の上限を超えるwavを分割して比較する"></a>
## Comparar WAV largos con varias solicitudes MCP de inspección

El cliente de comparación WAV consulta el límite de ventanas del inspector y combina las respuestas adyacentes en un informe con posiciones de cuadro. En Windows se probó un PCM16 estéreo de 8.193 cuadros y 4.097 ventanas, superando el límite de 4.096 por solicitud. Los picos de ambos canales coincidieron con el informe del procesador, incluido el pico derecho de la última ventana de un cuadro. La publicación formal sigue en pausa.

<a id="処理済みwavのピークを別のローカルmcpで照合する"></a>
## Verificar los picos del WAV con un segundo servidor MCP local

El cliente de ejemplo MCP pasa el WAV de la cadena a un servidor de inspección separado. Compara pico y RMS por ventana y coteja el máximo por canal con el informe del procesador. Las pruebas de Windows verificaron dos ventanas de un PCM24 estéreo de tres cuadros, incluido el pico del canal derecho en el último cuadro. El PCM16 mono vacío no produjo ventanas y su pico fue cero. La publicación formal sigue en pausa.

<a id="wav処理チェーンをローカルmcpから使う"></a>
## Usar la cadena WAV por canales desde MCP local

El adaptador MCP local opcional enumera la cadena WAV por canales cuando la biblioteca C instalada exporta las funciones necesarias de paso bajo y limitación anticipada. Las pruebas de entrada y salida estándar en Windows validaron el esquema y compararon el PCM24 estéreo y sus picos por canal con la CLI independiente. La biblioteca anterior conservó sus herramientas y devolvió unknown_tool para la cadena. La publicación formal sigue en pausa.

<a id="wav処理のサンプルピーク上限を指定する"></a>
## Elegir un techo de muestras para la cadena WAV por canales

El ejemplo WAV independiente acepta el techo de muestras desde la línea de comandos y Python. Utiliza el mismo valor en el limitador y en el cálculo compartido del techo PCM. En Windows pasaron seis pruebas de la cadena y nueve del limitador WAV. Con −12 dBFS, el informe coincidió con el PCM16 guardado. Con −9,25 dBFS, el PCM24 coincidió con la referencia intercalada. Los techos no válidos no crearon archivos. La publicación formal sigue en pausa.

<a id="wavに書き出したチャンネル別ピークを報告する"></a>
## Informar los picos escritos por la cadena WAV por canales

El ejemplo WAV informa `outputPeakLinear` por canal a partir de las muestras enteras escritas tras compensar la latencia. En Windows se comparó el informe con PCM16 y PCM24 decodificado de forma independiente, incluido un pico que solo aparece al vaciar los cuadros retenidos. También se verificaron entradas vacías, de un cuadro y de 24 bits en 32. Las seis suites WAV superaron 41 pruebas. La tarea WAV de macOS del cambio anterior pasó en GitHub. La publicación formal sigue en pausa.

<a id="左右別に処理するローパスと先読みリミッターをwavに適用する"></a>
## Procesar WAV con el filtro y el limitador por canales

El ejemplo en Python procesa WAV mono o estéreo en bloques y compensa dos cuadros de anticipación. En Windows se verificó que la salida estéreo PCM16 y PCM24 coincide byte a byte con la referencia intercalada para tres tamaños de bloque. Se probaron entradas vacías, de un cuadro y truncadas. Las tareas independiente y de WAV en Windows y macOS del cambio anterior finalizaron correctamente. La nueva comprobación del paquete se ejecuta en Linux, Windows y macOS. La publicación formal sigue en pausa.

<a id="単体pythonで左右別のローパスと先読みリミッターをつなぐ"></a>
## Encadenar un paso bajo y un limitador anticipado por canal en Python

Un ejemplo autónomo de Python comparte los búferes izquierdo y derecho entre un paso bajo y un limitador anticipado, añade la salida pendiente y retira la latencia inicial. Una entrada de siete fotogramas produjo el mismo audio Float32 que la referencia entrelazada con cinco tamaños de bloque.

<a id="pythonのローパスバイクアッドfirを左右別に使う"></a>
## Usar el paso bajo, biquad y FIR de Python con canales separados

Los tres filtros autónomos de Python procesan canales separados. Se usaron impulsos distintos para comprobar que el historial persiste al cambiar de disposición. Los tres también procesaron audio entrelazado con una biblioteca anterior a la API C por canal.

<a id="cのローパスバイクアッドfirをチャンネル別に処理する"></a>
## Procesar los filtros C paso bajo, biquad y FIR por canales separados

Los tres filtros C de Portable DSP admiten entradas y salidas por canal. El ejemplo externo en C usa un impulso distinto en cada canal y verifica que cada filtro conserva su historial al cambiar de disposición.

<a id="pythonから先読みリミッターの末尾を左右別に取り出す"></a>
## Extraer la cola del limitador anticipado de Python en canales separados

Los limitadores del ejemplo autónomo de Python procesan canales separados, y la variante anticipada extrae la cola por canal. Las pruebas alternan ambas disposiciones con el mismo identificador y verifican que se conserva la parte de la salida que no se escribió. Una biblioteca anterior también superó las pruebas entrelazadas.

<a id="先読みリミッターの末尾をチャンネル別バッファで受け取る"></a>
## Extraer la cola del limitador anticipado en búferes por canal

Las API C y C++ de Portable DSP extraen la cola del limitador anticipado en canales separados. El ejemplo externo en C alterna disposiciones durante la anticipación y recupera dos fotogramas pendientes, uno entrelazado y otro por canal.

<a id="pythonのコンプレッサーを左右別のバッファで使う"></a>
## Usar el compresor de Python con búferes estéreo separados

El ejemplo autónomo de Python `Compressor` incorpora `supports_planar` y `process_planar`. El procesamiento por canal y el entrelazado comparten la envolvente y distinguen los búferes inválidos y los valores no finitos con excepciones distintas. También se comprobó el procesamiento entrelazado con una biblioteca anterior al soporte por canal.

<a id="portable-dspのcコンプレッサーを左右別のバッファで使う"></a>
## Usar el compresor C de Portable DSP con búferes estéreo separados

La ABI C incorpora entradas y salidas de compresión por canal. El ejemplo externo en C verifica la atenuación vinculada por un pico a la izquierda y comprueba que la liberación continúa al volver al procesamiento entrelazado tras rechazar un solapamiento o valores no finitos.

<a id="pythonのディレイをチャンネル別バッファで処理する"></a>
## Procesar el retardo de Python con búferes por canal

El ejemplo autónomo de Python `FixedDelay` incorpora `supports_planar` y `process_planar`. Usa los búferes de los canales y comparte el historial del retardo con el procesamiento entrelazado en el mismo identificador. También se verificó el procesamiento entrelazado al cargar una biblioteca ABI 1 anterior.

<a id="portable-dspのcディレイをチャンネル別バッファで処理する"></a>
## Procesar el retardo C de Portable DSP con búferes por canal

La ABI C incorpora entradas y salidas de retardo por canal. El ejemplo externo en C usa señales distintas para izquierda y derecha y comprueba que el historial de dos fotogramas continúa al alternar y volver a la salida entrelazada. También comprueba salidas solapadas y un número de canales incorrecto.
