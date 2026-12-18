<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-016.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-016.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-016.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-016.md)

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

[Todos los registros](PROGRESS.md) · 1501–1600

<a id="ゲイン処理でクリップした件数を出力wavの端点件数と比較する"></a>
## Comparar recortes por ganancia y extremos del WAV de salida

Desde `d373ee51`, las cuatro guías encadenan análisis, ganancia y nuevo análisis por MCP. Hay una muestra en un extremo de entrada, tres de salida y dos recortes durante el proceso. La muestra 16.384 llega exactamente a 32.767. El cliente MCP Windows y los ejemplos cotejaron PCM, recuentos y conservación del original. [Analizar antes y después de la ganancia](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

El CI Ubuntu de `ff87d287` superó la secuencia. Quedaba comparar muestras simultáneas izquierda y derecha en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Las referencias del producto escalar normalizado para señales idénticas, opuestas, ortogonales, un lado silencioso y rangos vacíos están en `artifacts/wav-stereo-similarity-reference-03yu1ryl/reference.json`. Los dos últimos casos dan `null` porque el cociente no está definido. Faltaba IA externa. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47291002192/job/144899122343)

<a id="wavでpcm16の端点に達したサンプルを数える"></a>
## Contar muestras WAV en los extremos PCM16

Desde `61f24589`, `--include-pcm16-limits` añade recuentos al análisis. JSON y MCP admiten `includePcm16Limits` y devuelven `pcm16Limits` por canal de −32.768 y 32.767. El recuento cubre el rango seleccionado independientemente de las ventanas de pico. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

Windows cotejó 4.103 fotogramas, nueve desde 4.094 y un rango vacío con entrada intacta. Pasaron dos CTest, MCP, JSON de las cuatro guías y generación. Quedaban Ubuntu y una prueba de ganancia en `test_wav_gain_mcp.py` para mostrar por separado extremos y muestras recortadas. Faltaba IA externa. La publicación seguía en pausa.

<a id="極性反転からモノラル化へつなぐ"></a>
## Conectar inversión de polaridad y mezcla mono

Desde `8c5f0d2c`, MCP invierte solo la derecha de tres fotogramas estéreo iguales y mezcla a mono. Windows dio PCM `[0, -1, 0]` y pico `1/32768` con entrada intacta. En el fotograma saturado, la media −0,5 se redondea a −1. Las cuatro guías incorporan el orden y ejemplo; pasó la generación. [Comprobar cancelación tras la inversión](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

El CI Ubuntu de `33c14294` superó la secuencia. Quedaba contar extremos PCM16 por canal en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Un extremo no permite deducir si hubo recorte anterior. Los recuentos para 4.103 fotogramas, nueve desde 4.094 y el rango vacío están en `artifacts/wav-pcm16-limits-reference-m39z52eb/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47286721622/job/144885049691)

<a id="ローカルjsonとmcpでwavの極性を反転する"></a>
## Invertir polaridad WAV por JSON y MCP

Desde `d8692fe2`, JSON añade `describe_polarity` e `invertPolarity`, y MCP `portable_dsp_wav_invert_polarity`. Permite elegir canal y devuelve otro WAV y el número de saturaciones. Pasaron dos CTest Windows y MCP. Los cuatro ejemplos JSON invirtieron solo la derecha y contaron una saturación. Pasó el CI nativo Ubuntu. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [CI nativo Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47285682626/job/144881692759)

Quedaba comprobar el adaptador en Ubuntu y combinar inversión unilateral y mezcla mono en `test_wav_gain_mcp.py` para verificar cancelación y límites PCM16. Faltaba IA externa. La publicación seguía en pausa.

<a id="独立cliでwavの極性を反転する"></a>
## Invertir la polaridad de WAV desde la CLI

Desde `7ced3a55`, `--invert-polarity` y `--describe-polarity` crean otro WAV con PCM16 negado en todos los canales mono o estéreo, o en un lado. Al negar −32.768 se satura a 32.767 y se contabiliza. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

Windows cotejó 4.103 fotogramas a izquierda, derecha y ambos canales y los recuentos 821, 821 y 1.642. Pasaron dos CTest con mono, vacío y rechazo de sobrescritura, además de MCP y las cuatro guías. Quedaban Ubuntu y conectar `--describe-polarity` a JSON/MCP. La publicación seguía en pausa.

<a id="mcpで無音追加後に元の音声を取り出す"></a>
## Recuperar el audio original tras añadir silencio con MCP

Desde `2c46aa2c`, las guías transfieren el nombre y los datos de fotogramas devueltos por el relleno a la extracción. Windows reprodujo los cuatro ejemplos y cotejó PCM y formato. MCP recuperó cuatro fotogramas desde el 2 en un WAV de siete. [Encadenar relleno y extracción](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

El CI Ubuntu de `187165a1` superó la secuencia MCP. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba un cliente real de IA. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284807292/job/144878797329)

Quedaba invertir la polaridad PCM16 en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Las referencias de 4.103 fotogramas para izquierda, derecha y ambas, y el recuento de saturación al negar −32.768, están en `artifacts/wav-polarity-reference-f21fd9yh/reference.json`.

<a id="ローカルjsonとmcpでwavに無音を追加する"></a>
## Añadir silencio a WAV por JSON y MCP

Desde `5f9eb8ea`, JSON ofrece `describe_padding` y `padSilence`, y MCP ofrece `portable_dsp_wav_pad_silence`. Windows comprobó ambos rellenos, entrada vacía, límites RIFF y rechazo de sobrescritura. Extraer desde la posición y longitud devueltas recuperó el PCM exacto. Las cuatro guías incluyen llamadas y conservan el diagrama. [Añadir silencio a un WAV](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

El CI Ubuntu de `2c46aa2c` superó CTest y MCP stdio. Los cuatro ejemplos de Windows coincidieron con 12.308 fotogramas de referencia. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284416370/job/144877538426)

<a id="独立cliでwavの先頭と末尾に無音を追加する"></a>
## Añadir silencio a los extremos de WAV desde la CLI

Desde `0f612f51`, `--pad-silence` y `--describe-padding` añaden la cantidad indicada antes y después de PCM16 mono o estéreo y copian el PCM intacto. Se genera otro WAV tras revisar los límites de cabecera. Se devuelven ambos rellenos y la longitud original. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

Windows añadió 7 fotogramas antes y 4.100 después de 8.201. El PCM de 12.308 fotogramas coincidió con `903a4761000afbf72b544e8047d7416ca49d2c53b189e4119a7ccec823c167ec`. Referencia: `artifacts/wav-padding-reference-swmsc4pf/reference.json`. Pasaron dos CTest, MCP y comandos de las guías, y Ubuntu independiente para `3c64d514`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47283029222/job/144872977689)

<a id="ローカルjsonとmcpでpcm16-wavを逆再生用に書き出す"></a>
## Invertir WAV PCM16 por JSON local y MCP

Desde `b51f034a`, JSON ofrece `describe_reverse` y `reverse`, y MCP `portable_dsp_wav_reverse`. Dos inversiones recuperaron los bytes exactos de WAV mono, estéreo y vacío en Windows. Se rechazaron rutas externas y sobrescritura. Las cuatro guías añaden JSON y conservan el diagrama. [Invertir un WAV](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

El CI Ubuntu de `0f612f51` superó CTest y MCP stdio. Los cuatro ejemplos Windows coincidieron con la referencia de 8.201 fotogramas. Faltaba probar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47282603822/job/144871574900)

<a id="独立cliでpcm16-wavを逆再生用に書き出す"></a>
## Invertir en el tiempo un WAV PCM16 desde la CLI

Desde `30a598d9`, `--reverse` y `--describe-reverse` leen bloques desde el final e invierten los fotogramas de cada bloque. El nuevo WAV conserva las muestras, el orden de los canales, la frecuencia y el total de fotogramas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Windows invirtió 8.201 fotogramas estéreo y cotejó el SHA-256 PCM `effc17f239e4e95c8a17753480303e0a59566de21f1bc2b6fffae01044ac49b8`. Referencia: `artifacts/wav-reverse-reference-k8hwg55f/reference.json`. Pasaron dos CTest, MCP y las cuatro guías. Ubuntu independiente pasó para `8c8047e3`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281968339/job/144869478126)

<a id="ローカルjsonとmcpでpcm16-wavを再生順につなぐ"></a>
## Concatenar WAV PCM16 por JSON y MCP

Desde `9a6ed3f7`, JSON añade `describe_concatenation` y `concatenate`, y MCP `portable_dsp_wav_concatenate`. CTest y stdio Windows comprobaron encadenar una extracción, ambos órdenes, el límite por fotogramas y entrada vacía. Las cuatro guías conservan el diagrama y añaden JSON. [Concatenar WAV](../sdk/portable-dsp/README.md#append-one-wav-after-another)

El CI Ubuntu de `30a598d9` superó CTest y MCP stdio. Los cuatro ejemplos JSON en Windows coincidieron con 4.103 fotogramas de referencia. Faltaba verificar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281558455/job/144868152828)

<a id="独立cliでpcm16-wavを再生順につなぐ"></a>
## Concatenar WAV PCM16 en orden de reproducción desde la CLI

Desde `c039d600`, `--concatenate` y `--describe-concatenation` concatenan WAV del mismo número de canales y frecuencia en el orden dado. Copian el PCM íntegro de ambas entradas. El recuento de la primera indica el punto de unión. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#append-one-wav-after-another)

Windows unió 4.097 y 6 fotogramas y cotejó los 4.103 con la identidad PCM `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb`. Pasaron dos CTest, MCP y comandos de las guías. Referencia: `artifacts/wav-concat-reference-j8w_94tu/reference.json`. Ubuntu independiente pasó para `8e437fc3`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280566756/job/144864865893)

<a id="mcpでステレオwavを左右に分けて再結合する"></a>
## Separar y reunir un WAV estéreo mediante MCP

Desde `7e06c87b`, las cuatro guías separan el estéreo y construyen la unión con los nombres de canales y archivos devueltos. Windows ejecutó cada guía y comprobó igualdad de PCM y formato. El cliente MCP confirmó que invertir el orden intercambia izquierda y derecha. [Reproducir la separación y unión](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

El CI Ubuntu de `c039d600` superó MCP. Para repetir, usar `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba verificar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280167336/job/144863541310)

<a id="ローカルjsonとmcpでモノラルwav-2本をステレオに組み立てる"></a>
## Unir dos WAV mono en estéreo mediante JSON y MCP

Desde `d33374d0`, JSON añade `describe_stereo_join` y `joinStereo`, y MCP `portable_dsp_wav_join_stereo`. CTest y MCP stdio en Windows verificaron que ambas entradas quedan en la carpeta y se rechazan discrepancias y sobrescrituras. Separar y reunir restauró el PCM original. Las cuatro guías incluyen llamadas y conservan el diagrama. [Unir dos WAV mono](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

El CI Ubuntu de `f946352b` superó CTest y MCP stdio. Windows ejecutó los cuatro ejemplos JSON. Una prueba aparte separó y reunió 4.103 fotogramas y coincidió con la referencia. Informe: `artifacts/wav-stereo-join-reference-oc47vdrm/round-trip-qbbqdmqx/report.json`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279567967/job/144861562380)

<a id="独立cliでモノラルwav-2本をステレオに組み立てる"></a>
## Unir dos WAV mono en estéreo desde la CLI

Desde `245a1b80`, `--join-stereo` y `--describe-stereo-join` toman dos WAV PCM16 mono con igual frecuencia y número de fotogramas. En el archivo nuevo, el primero aporta la izquierda y el segundo la derecha. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Windows cotejó 4.103 fotogramas con la identidad PCM `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb`. Se probaron diferencias de frecuencia y longitud, límites RIFF y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías, además de Ubuntu `portable-dsp-standalone` para `d33374d0`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279204269/job/144860367378)

<a id="ローカルjsonとmcpでステレオwavの片側を取り出す"></a>
## Exportar un canal estéreo por JSON local y MCP

Desde `9ce5bdb1`, JSON añade `describe_channel_selection` y `selectChannel` y MCP añade `portable_dsp_wav_select_channel`. CTest y stdio Windows cotejaron PCM izquierdo y derecho, canal, pico y rechazo de una selección inválida. Las cuatro guías conservan los diagramas e incluyen las llamadas JSON. [Exportar un solo canal](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Ubuntu CI de `e2940919` superó CTest y stdio. En Windows el JSON de las cuatro guías coincidió con el PCM de referencia. Faltaba verificar un cliente real de IA. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47278283334/job/144857301509)

La referencia intercalada de 4.103 fotogramas coincidió con el estéreo original. Las entradas con tasa o longitud distinta están en `artifacts/wav-stereo-join-reference-oc47vdrm/`. Quedaba implementar la unión en `sdk/portable-dsp/examples/standalone/wav_gain.cpp` y cotejar el SHA-256 de `reference.json`.

<a id="独立cliでステレオwavの片側を取り出す"></a>
## Exportar un canal WAV estéreo desde la CLI

Desde `39c26a52`, `--select-channel` y `--describe-channel-selection` copian PCM16 izquierdo o derecho a un WAV mono. El resultado identifica el canal y el pico de salida. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Windows cotejó 4.103 fotogramas de cada lado byte a byte. Pasaron dos CTest, MCP y las cuatro guías. Ubuntu `portable-dsp-standalone` pasó para `9ce5bdb1`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277957826/job/144856239489)

<a id="mcpでトリム後にフェードをかけて元の位置を記録する"></a>
## Fundir un recorte con MCP y conservar su posición de origen

Desde `20358b32`, las cuatro guías pasan el recorte al fundido y guardan el inicio original en el cliente. En Windows, los ejemplos coincidieron con cinco fotogramas PCM, del 2 al 6 de la fuente. MCP también rechazó un fundido más largo que el clip. [Reproducir la secuencia](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

Ubuntu CI de `594079b4` superó la secuencia MCP. Una prueba JSON separada está en `artifacts/trim-fade-reference-z_jw0ngg/report.json`. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba verificar un cliente real de IA. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277316857/job/144854116456)

Se extrajo PCM de izquierda y derecha de un estéreo de 4.103 fotogramas. Los SHA-256 y muestras en el límite están en `artifacts/wav-channel-reference-2dk1_0mj/reference.json`. Quedaba añadir la selección de canal en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`.

<a id="ローカルjsonとmcpでwavの先頭と末尾を切り詰める"></a>
## Recortar extremos de WAV por JSON local y MCP

Desde `89659873`, JSON añade `describe_trim` y `trim` y MCP añade `portable_dsp_wav_trim`. Se devuelven nombre, inicio en el original y ambos recuentos. Windows coincidió con el PCM y rechazó sobrescritura. El cliente MCP midió un WAV vacío, con pico y RMS cero en ambos canales. Los diagramas vigentes siguen mostrando el umbral y la selección en las cuatro guías. [Recortar extremos de WAV](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Ubuntu CI de `20358b32` superó CTest y MCP stdio. Windows ejecutó el JSON de las cuatro guías y cotejó el PCM de referencia. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276885711/job/144852689992)

<a id="独立cliでwavの先頭と末尾を切り詰める"></a>
## Recortar los extremos silenciosos de WAV por CLI

Desde `9aaabb51`, `--trim` y `--describe-trim` buscan el primer y último fotograma en que algún canal supera el umbral y copian el PCM intermedio a otro WAV. Si ninguno lo supera, el WAV tiene cero fotogramas. Se devuelven longitud original e inicio conservado. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Windows recortó 8.195 fotogramas estéreo y cotejó tres desde 4.095 byte a byte. Referencia: `artifacts/wav-trim-reference-vithhg9i/reference.json`. Pasaron dos CTest, MCP y comandos de las guías. Ubuntu `portable-dsp-standalone` pasó para `27670061`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276168674/job/144850331300)

<a id="ローカルjsonとmcpでwavのdcオフセットを補正する"></a>
## Corregir desplazamiento DC por JSON local y MCP

Desde `08a3ba74`, JSON ofrece `describe_dc_removal` y `removeDcOffset`, y MCP `portable_dsp_wav_remove_dc_offset`. Devuelve desplazamientos en orden de canal y total de recortes. Windows comprobó mono, PCM estéreo y residuo, número de recortes y rechazo de sobrescritura. MCP independiente volvió a medir el WAV y coincidió con el informe. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Ubuntu CI de `9aaabb51` superó CTest y MCP stdio. Windows ejecutó el JSON de las guías y cotejó el PCM estéreo. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba verificar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47275765289/job/144849008712)

<a id="独立cliでwavのdcオフセットを補正する"></a>
## Corregir el desplazamiento DC de WAV desde la CLI

Desde `469ef105`, `--remove-dc-offset` y `--describe-dc-removal` restan la media de cada canal, redondean a PCM16 entero y escriben otro WAV. Devuelven el desplazamiento medido antes y después y el número de muestras recortadas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Windows coincidió byte a byte con el PCM. Cuatro fotogramas mono quedaron con media cero. En 4.100 fotogramas estéreo hubo 2.050 muestras recortadas y residuos aproximados de −0,125008 y 0,125. Referencia: `artifacts/dc-removal-reference-ia21389v/reference.json`. Pasaron dos CTest, MCP y las guías. Ubuntu `portable-dsp-standalone` pasó para `31e8ecfa`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274918951/job/144846234130)

<a id="ローカルjsonとmcpでwavのdcオフセットを測る"></a>
## Medir desplazamiento DC por JSON local y MCP

Desde `0c081462`, JSON local y MCP aceptan `includeDcOffset` si el ejecutable lo admite. Con valor verdadero, añaden `dcOffsetLinear` por canal. Windows comprobó valores con signo, cero para rango vacío, rechazo de tipo inválido y compatibilidad con análisis y comparación predeterminados. El JSON de las guías dio 0,175 y −0,175 para cinco fotogramas desde 4.094. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Ubuntu CI de `469ef105` superó CTest y MCP stdio. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba probar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274473088/job/144844762140)

<a id="独立cliでwavのdcオフセットを測る"></a>
## Medir el desplazamiento DC de un WAV desde la CLI

Desde `d630b290`, `--inspect --include-dc-offset` devuelve la amplitud media con signo `dcOffsetLinear` por canal PCM16. Se puede combinar con un rango y ventanas de pico. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Windows comparó 4.101 fotogramas con desplazamientos globales `5129/32808` y `-769/4101`, y `7/40` y `-7/40` para cinco fotogramas desde 4.094. Se verificaron rango vacío, límites PCM16 y JSON predeterminado. Referencia: `artifacts/dc-offset-reference-0c8z097e/reference.json`. Pasaron dos CTest, MCP y las cuatro guías. Ubuntu `portable-dsp-standalone` pasó para `d64c1385`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273815411/job/144842598420)

<a id="mcpでモノラル変換したwavのレベルを測る"></a>
## Medir un WAV convertido a mono con MCP

Desde `efdbc178`, las cuatro guías pasan el nombre del WAV mono al análisis MCP. Windows ejecutó cada ejemplo. Coincidieron el pico 0,25 en los dos primeros fotogramas, silencio en los dos últimos y RMS global cercano a 0,1768. MCP verificó que el análisis conserva los bytes y el listado de la carpeta. [Reproducir la prueba](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

Ubuntu CI de `d630b290` superó la secuencia MCP. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba comprobar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273340438/job/144841022205)

<a id="ローカルjsonとmcpからステレオwavをモノラルへ変換"></a>
## Convertir WAV estéreo a mono por JSON y MCP

Desde `c97b2fc6`, JSON ofrece `describe_downmix` y `downmix`, y MCP ofrece `portable_dsp_wav_downmix`. Se crea un WAV mono en la carpeta de audio y se devuelven los recuentos de canales, nombre y pico. CTest y MCP stdio en Windows comprobaron PCM, esquema, rechazo de entrada mono y de sobrescritura. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Ubuntu CI de `2b68fdb8` superó CTest y stdio. Windows ejecutó el JSON de las cuatro guías y cotejó el PCM. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272753160/job/144839067683)

JSON local analizó la mezcla mono de 4.101 fotogramas y coincidió con el pico 1,0 y RMS cercano a 0,505 independientes. Informe en `artifacts/downmix-reference-xs1if33m/downmix-inspect-iajnpboz/report.json`.

<a id="独立cliでステレオwavをモノラルへ変換"></a>
## Convertir WAV estéreo a mono desde la CLI

Desde `add0f74e`, `--downmix` y `--describe-downmix` promedian las muestras PCM16 izquierda y derecha y redondean los empates lejos de cero. El nuevo WAV mono conserva frecuencia y fotogramas y devuelve el pico medido. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Windows cotejó 4.101 fotogramas con SHA-256 PCM `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7`. Se probaron cancelación, límites, redondeo, límite de 4.096 fotogramas, entrada vacía y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías, y `portable-dsp-standalone` en Ubuntu para `c97b2fc6`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272414558/job/144837971231)

<a id="mcpでwavを切り出して両端にフェードをかける"></a>
## Extraer un WAV y aplicar fundidos mediante MCP

Desde `a60b281f`, las cuatro guías pasan a la llamada de fundido el nombre devuelto por la extracción. En Windows, los cuatro ejemplos produjeron los seis fotogramas PCM esperados a partir de ocho. El cliente independiente comprobó nombres japoneses, conservación de la fuente y el recorte, y rechazo de un fundido demasiado largo. [Reproducir la secuencia MCP](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

Ubuntu CI de `516b92c9` superó MCP. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba comprobar un cliente real de IA. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47271694297/job/144835574115)

Para pasar estéreo a mono, una referencia de 4.101 fotogramas incluye redondeo de empates lejos de cero, cancelación y límites con signo. El SHA-256 PCM `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7` está en `artifacts/downmix-reference-xs1if33m/reference.json`. Quedaba implementar en `sdk/portable-dsp/examples/standalone/wav_gain.cpp` y comparar con la referencia.

<a id="ローカルjsonとmcpからwavにフェードをかける"></a>
## Aplicar fundidos WAV por JSON local y MCP

Desde `df1e299b`, JSON ofrece `describe_fade` y `fade`, y MCP `portable_dsp_wav_fade`. Crea un WAV en la carpeta y devuelve el nombre y pico medido. CTest y stdio Windows verificaron PCM, longitud inválida, solapamiento y conservación de salidas existentes. Las cuatro guías incluyen llamadas. [Aplicar fundidos a un WAV](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Ubuntu CI de `06053926` superó CTest y MCP. En Windows se extrajeron diez fotogramas desde 4.090 de 4.100 y se aplicaron fundidos a los dos primeros y tres últimos. Coincidieron los diez. Informe en `artifacts/fade-reference-n47jb99r/extract-fade-ji057ryn/report.json`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270993698/job/144833266296)

<a id="独立cliでwavの先頭末尾にフェードをかける"></a>
## Aplicar fundidos al inicio y al final desde la CLI

Desde `b2d96bf4`, `--fade` y `--describe-fade` usan una ganancia lineal común, contando los extremos 0 y 1. Cero omite el fundido. Los de un fotograma y los cruces se rechazan antes de escribir. GainTimeline y GainSmoother conservan el estado. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Windows cotejó cinco fotogramas iniciales y nueve finales de 4.100 estéreo con SHA-256 PCM `c0134d25f284a0cb9c2d8f2647fd574f1da55113fe3cdf69d8bd02f940c31fc6`. Pasaron dos CTest, MCP y las guías, y `portable-dsp-standalone` en Ubuntu para `df1e299b`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270610271/job/144832032975)

<a id="mcpでwavを正規化して前後を比較"></a>
## Normalizar por MCP y comparar antes y después

Desde `ccd5cec9`, las cuatro guías incluyen un generador estéreo y dos llamadas MCP. El cliente Windows compara con el nombre devuelto por la normalización. Los dos primeros fotogramas pasan de 0,5 a 0,25 y de 1 a 0,5; los dos del final siguen en silencio. Ambos RMS se reducen a la mitad y se conservan bytes. [Reproducir la comparación](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

Ubuntu CI de `bbe044fe` superó MCP. Windows reprodujo código y JSON de las cuatro guías. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba un cliente de IA real. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269892291/job/144829641221)

Una referencia independiente de 4.100 fotogramas estéreo calcula fundidos lineales de cinco al comienzo y nueve al final. El SHA-256 PCM está en `artifacts/fade-reference-n47jb99r/reference.json`. Quedaba implementar en `sdk/portable-dsp/examples/standalone/wav_gain.cpp` y verificar extremos silentes y el límite de 4.096.

<a id="ローカルjsonとmcpからwavのピークを正規化"></a>
## Normalizar picos WAV mediante JSON local y MCP

Desde `2138361b`, JSON ofrece `describe_normalization` y `normalize`, y MCP `portable_dsp_wav_normalize`. Crea otro WAV en la carpeta configurada y devuelve objetivo, pico medido y ganancia. En Windows, dos CTest y un cliente MCP stdio verificaron PCM mono y estéreo exacto, nombres japoneses, objetivos inválidos, rutas externas y conservación de archivos. [Normalizar el pico WAV](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Ubuntu CI de `42c08a2d` superó `portable-dsp-standalone`. JSON en Windows también cambió el pico 0,5 a 0,75 en 4.100 fotogramas estéreo y 33 ventanas. Resultado en `artifacts/portable-dsp-wav-inspection-reference/normalization-comparison-ymtt5d79/comparison.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269360855/job/144827882047)
<a id="wavのピークを指定値に正規化"></a>
## Normalizar WAV a un pico objetivo

Desde `f50ab092`, `--normalize` calcula ganancia común a partir del máximo absoluto y devuelve pico medido y muestras recortadas. En Windows, de 0,5 a 0,75 coincidió con el SHA-256 PCM independiente. Se probaron límites positivos y negativos, objetivo cero, silencio o entrada vacía, objetivos inválidos y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías. [Normalizar el pico WAV](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Ubuntu CI de `2138361b` superó `portable-dsp-standalone` con normalización. Repetir con `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268750407)

<a id="ローカルjsonとmcpからwavを切り出す"></a>
## Extraer rangos WAV por JSON local y MCP

Desde `724b506d`, se puede extraer PCM16 en la carpeta configurada. MCP en Windows comprobó esquema, PCM exacto, nombres japoneses, conservación de entrada y rechazo de sobrescritura. JSON rechazó rangos inválidos y rutas externas. Pasaron dos CTest, MCP y las guías. [Extraer un rango WAV](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

Quedaba normalizar picos. Para repetir, usar `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. La publicación seguía en pausa.

Ubuntu CI de `0235f76d` superó JSON y MCP. Para un pico de 0,5 y objetivo 0,75, la ganancia 1,5 y el SHA-256 independiente están en `artifacts/portable-dsp-wav-inspection-reference/peak-normalization-reference.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268083147)

<a id="pcm16-wavの指定範囲を別のファイルに切り出す"></a>
## Extraer fotogramas PCM16 a un nuevo WAV

Desde `835ef34f`, la CLI `--extract` escribe el rango en otro WAV. En Windows, 4095–4097 coincidió byte a byte con el WAV independiente y su SHA-256. Se probaron rango completo, vacío al final, nombres japoneses, límites inválidos y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías. [Extraer un rango WAV](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

Ubuntu CI de `724b506d` superó extracción CLI y regresión MCP. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267725240)

<a id="wavの解析範囲全体でrmsの変化を比較"></a>
## Comparar el cambio RMS de un rango WAV

Desde `f4fe54df`, CLI, JSON y MCP admiten RMS por canal en la comparación. Cinco fotogramas Windows con ganancia 0,5 coincidieron con diferencias independientes de −0,158113883 y −0,223606798. Se comprobaron picos, formato previo, cero para rangos vacíos, rechazo de RMS ausente y esquema. Pasaron dos CTest, MCP y las guías. [Incluir el cambio RMS](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

Quedaba extraer PCM16 exacto. Repetir MCP con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. La publicación seguía en pausa.

Ubuntu CI de `c5a40ee4` superó ejemplos y RMS por MCP. El WAV y SHA-256 independientes de los fotogramas 4095–4097 están en `artifacts/portable-dsp-wav-inspection-reference`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267074269)

<a id="ローカルjsonとmcpから2つのwavを直接比較"></a>
## Comparar dos WAV directamente por JSON local y MCP

Desde `b7394bca`, una operación de solo lectura compara picos por ventana en la carpeta configurada. En Windows se comprobó signo, esquema, conservación de ficheros y rechazo de rutas externas y tasas distintas. Pasaron dos CTest, MCP y las guías. [Comparar directamente](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

Ubuntu CI de `d8ea1c50` superó comparación JSON y MCP. La referencia RMS de cinco fotogramas está en `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/rms-reference.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47266421503)

<a id="wav加工前後の区間ピーク差をjsonで取得"></a>
## Exportar diferencias de pico WAV como JSON

Desde `6b85e77d`, el ejemplo devuelve pico original, procesado y diferencia por ventana. PCM independiente en Windows confirmó −0,25 y −0,5 en la primera ventana, cero en silencio y signo invertido al intercambiar entradas. Se comprobaron conservación, rechazo de sobrescritura, discrepancias, SVG, dos CTest, MCP y las guías. [Exportar diferencias de pico](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

Ubuntu CI de `b7394bca` superó las pruebas independientes y MCP. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47265999624)

<a id="wav加工前後のピークを同じ時間軸で比較"></a>
## Comparar picos WAV antes y después

Desde `5e909c15`, la vista previa acepta dos análisis JSON. En Windows, la ganancia 0,5 dio PCM de media amplitud y SVG de media altura en las mismas coordenadas. Se rechazaron tasas, canales, rangos y ventanas distintos. Pasaron SVG de una entrada, Chrome, dos CTest, MCP y las guías. [Comparar formas de onda](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

Quedaba devolver diferencias por ventana como JSON. Repetir con `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. Faltaban IA externa y acceso remoto. La publicación seguía en pausa.

Ubuntu CI de `824885fc` superó regeneración y MCP. Las diferencias calculadas de PCM se guardaron en `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/delta-reference.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47264606338)

<a id="wavの区間ピークをsvgで表示"></a>
## Dibujar picos de WAV en SVG

Desde `cba34c23`, el ejemplo Python dibuja las barras de cada canal desde JSON. En Windows, las ventanas de 2, 2 y 1 fotogramas dieron anchos 200, 200 y 100 y alturas acordes con los picos. Se verificó en Chrome, con regeneración idéntica, entradas inválidas o vacías y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías. [Dibujar la forma de onda](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

Quedaba comparar el antes y después en un mismo eje. Repetir con `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. Faltaban IA externa y conexión remota. La publicación seguía en pausa.

Ubuntu CI de `014be7be` superó regeneración y MCP. La comparación en `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200` incluye análisis y SVG. Una lectura independiente confirmó que la ganancia 0,5 reduce a la mitad los cinco fotogramas. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47263603136)

<a id="wavの波形プレビュー向けに区間ピークを取得"></a>
## Obtener picos por ventana para una vista de onda

Desde `bc90e027`, el análisis devuelve inicio, cantidad real y picos de cada canal. En Windows se probaron 4095–4099 en ventanas de 2, 2 y 1, cruce de bloque, rango vacío, tamaño inválido y límite de 4096 ventanas. Pasaron dos CTest, valores y errores MCP y las cuatro guías. [Usar picos de la forma de onda](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

Quedaba dibujar la onda independiente. Para repetir MCP, usar `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaban IA externa y acceso remoto. La publicación seguía en pausa.

Ubuntu CI de `acdfd449` superó ejemplos y MCP. `artifacts/portable-dsp-wav-inspection-reference/preview-layout-reference.json` asigna anchos 200, 200 y 100 a ventanas de 2, 2 y 1 en un total de 500. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47261930615)

<a id="wavの指定フレームだけを解析"></a>
## Analizar solo un rango de fotogramas WAV

Desde `a2e67643`, CLI, JSON y MCP aceptan inicio y longitud. En Windows, tres fotogramas desde 4095 de 4.100 coincidieron con picos 0,5/1,0 y RMS 0,408248290463863/0,577350269189626. Se probaron cero fotogramas al final, rangos inválidos, análisis completo y ganancia. Pasaron dos pruebas, MCP y las cuatro guías. [Seleccionar el rango de análisis](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Quedaban los picos por ventana. Para repetir, usar `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` y `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaban IA externa y acceso remoto. La publicación seguía en pausa.

Ubuntu CI de `cb7749a6` superó ejemplos y MCP. La referencia de cinco fotogramas desde 4095 en ventanas de dos se guardó en `artifacts/portable-dsp-wav-inspection-reference/envelope-reference.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47259809478)

<a id="wavの解析ゲイン結果にmcpの出力スキーマを追加"></a>
## Añadir esquemas MCP para análisis y ganancia WAV

Desde `a3a4695f`, la lista MCP incorpora esquemas de éxito de análisis y ganancia. Un cliente Windows verificó respuestas reales y rechazo de medidas fuera de rango y estructuras incorrectas. Quedaba seleccionar los fotogramas.

Ubuntu CI de `3d72429d` superó ejemplos y esquemas. En `artifacts/portable-dsp-wav-inspection-reference`, tres fotogramas desde 4095 tienen RMS aproximado 0,408248290463863 a la izquierda y 0,577350269189626 a la derecha. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258844690)

<a id="pcm16-wavのピークとrmsをclimcpで取得"></a>
## Medir pico y RMS de WAV PCM16 por CLI y MCP

Desde `d40854dd`, CLI `--inspect`, JSON `inspect` y MCP `portable_dsp_wav_inspect` comparten lector RIFF PCM16 en solo lectura y formato de resultado. Cuatro fotogramas estéreo a 48 kHz dieron picos 0,5/1,0 y RMS 0,3535533905932738/0,5. En Windows pasaron dos pruebas independientes y MCP con cruce de bloque en 4.100 fotogramas, mono, entrada vacía o dañada, conservación de bytes y ganancia. Se actualizaron las cuatro guías. [Medir pico y RMS](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Ubuntu superó las pruebas independientes y MCP. Para repetir, usar `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaban IA externa y acceso remoto. La publicación seguía en pausa. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258511632)

<a id="ローカルmcpからportable-dspのwav処理を呼ぶ"></a>
## Invocar Portable DSP WAV mediante MCP local

Desde `6cae72d7`, un adaptador separado expone la ganancia WAV por MCP. Se fija MCP Python SDK 1.30.0 (MIT) en un entorno aparte y se reutilizan entradas, procesamiento y errores. Un cliente JSON-RPC Python 3.12 en Windows comprobó inicialización 2025-11-25, descubrimiento, nombres japoneses, PCM, resultados estructurados y rechazo de sobrescritura, rutas externas y ganancia inválida. Se comprobaron dos pruebas independientes y las guías en cuatro idiomas. [Instrucciones de conexión](../sdk/portable-dsp/README.md#connect-a-local-mcp-client) · [MCP Python SDK oficial](https://github.com/modelcontextprotocol/python-sdk/tree/v1.30.0)

El CI Ubuntu de `12f82099` superó MCP independiente y C++ y WAV autónomos. También pasaron CLAP Ubuntu y el validador Windows. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47257646696)

Quedaba añadir análisis PCM16 de solo lectura con pico y RMS por canal. Para repetir MCP, usar `python -B examples/standalone/test_wav_gain_mcp.py <WAV executable>`. La conexión a aplicaciones de IA externas, la comunicación remota y reabrir CLAP en un DAW real seguían pendientes. La publicación seguía en pausa.

Se creó una prueba estéreo a 48 kHz de cuatro fotogramas en `artifacts/portable-dsp-wav-inspection-reference`. Dividiendo PCM16 por 32768, los picos esperados son 0,5 a la izquierda y 1,0 a la derecha; RMS 0,3535533905932738 y 0,5.

<a id="ローカルの外部ツールにwav処理を公開"></a>
## Exponer el procesamiento WAV a herramientas externas locales

Desde `25a9169c`, un adaptador local permite consultar y procesar WAV mediante JSON UTF-8. La consulta refleja formatos y rango de ganancia del ejecutable nativo. Recibe nombres dentro del directorio configurado y devuelve archivo nuevo y resultado o un código de error. Dos pruebas del consumidor con Python 3.12 en Windows comprobaron nombres japoneses, PCM, rutas absolutas y ascendentes, nombres de dispositivo, entrada ausente y rechazo de sobrescritura. Pasó la generación de las cuatro guías. [Herramienta JSON local](../sdk/portable-dsp/README.md#use-the-local-json-tool)

El CI Ubuntu de `45bb6b4a` superó cuatro pruebas del núcleo y dos del consumidor, incluido el rechazo de enlaces simbólicos a WAV fuera del directorio. Pasaron CLAP en Ubuntu y su validación independiente en Windows. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47256689281)

Quedaba conectar la interfaz a MCP por stdio y comprobar consulta, proceso y errores desde otro cliente. Para repetir, usar `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. Faltaban REST y reabrir CLAP en un DAW real. La publicación seguía en pausa.

<a id="外部pythonプロセスからportable-dspのwav処理を呼ぶ"></a>
## Invocar el procesamiento WAV desde un proceso Python externo

Desde `4e58a6ee`, un ejemplo con la biblioteca estándar de Python ejecuta la herramienta en un proceso separado. `--json-errors` devuelve códigos versionados. Pasaron dos CTest con la biblioteca instalada en Windows. Se verificaron descubrimiento, PCM, JSON y errores por ganancia inválida, entrada ausente, WAV dañado, formato no admitido, salida existente y ejecutable ausente. Pasó la generación de la guía en cuatro idiomas. [Cliente Python externo](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

El CI Ubuntu de `e6c30acd` superó cuatro pruebas del núcleo y dos independientes, incluido el cliente Python externo. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47255804945/job/144782678416)

Quedaba exponer descubrimiento y ejecución a herramientas locales por `sdk/portable-dsp/examples/standalone/wav_gain_client.py`. Para repetir, usar `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. Reabrir un proyecto CLAP seguía requiriendo un DAW aislado. La publicación seguía en pausa.

<a id="portable-dspのwav処理とパラメーターを取得"></a>
## Consultar las capacidades y parámetros del procesamiento WAV

Desde `f9f2f4f2`, `portable_dsp_wav_gain --describe` devuelve operación, revisiones del contrato y resultado, audio y número de canales admitidos, y unidad, representación y rango de ganancia. Pasaron cuatro pruebas del núcleo y dos independientes en Windows. Los valores límite produjeron las muestras esperadas. Quedaba verificar la consulta, ejecución y errores estructurados desde un cliente externo. [Instrucciones de uso](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

El CI Ubuntu de `6baf5a7e` superó cuatro pruebas del núcleo y dos independientes. Un aviso de GCC por los atributos de la función de cierre se resolvió envolviendo el cierre en una lambda. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254961970)

<a id="portable-dspでwavを加工する独立cli"></a>
## Procesar WAV con una CLI independiente de Portable DSP

Desde `e64b6392`, `portable_dsp_wav_gain` usa Portable DSP instalado para leer PCM16 mono o estéreo, aplicar ganancia lineal y escribir un WAV aparte y JSON. Clang 23.1.6 en Windows superó cuatro pruebas del núcleo y dos del consumidor. La biblioteca estándar de Python comprobó 4.100 fotogramas estéreo, JSON, recorte mono, bloques auxiliares impares, nombres japoneses, entradas truncadas y rechazo de sobrescritura. Pasó la generación de las cuatro guías. [Aplicar ganancia a un WAV](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

El CI de `f9f2f4f2` superó las pruebas independientes y CLAP en Ubuntu y la validación CLAP en Windows. Quedaban MCP, REST, otros formatos y reapertura CLAP en un DAW real. La publicación seguía en pausa. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254671339)

<a id="clapの状態復元と処理中のオートメーションを検証"></a>
## Comprobar la restauración CLAP durante la automatización

Desde `643cc847`, el anfitrión de prueba pausa el hilo de audio al leer eventos y restaura la misma ganancia, 0,5, en el hilo principal. Al reanudar, la automatización aplica 0 al bloque actual y el bloque siguiente usa 0,5. Pasaron el anfitrión Windows, `clap-validator` 0.4.1 y las guías en cuatro idiomas. [Guardar y restaurar la ganancia CLAP](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

El CI 47252970247 para `244f418e` superó los trabajos CLAP e independiente de Ubuntu, y el anfitrión y validador Windows. Se rechazó una variante local que no actualizaba la revisión. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47252970247)

REAPER 7.86 en entorno aislado agotó el tiempo de escaneo de VST3 al arrancar antes de ejecutar la prueba del proyecto. Quedaba verificar guardado, reapertura y PCM en un entorno limpio. Los archivos de preparación estaban en `artifacts/reaper-786-test`. La publicación seguía en pausa.

<a id="独立clap検証をwindows-ciに追加"></a>
## Añadir validación CLAP independiente al CI de Windows

Desde `4b06c25b`, una prueba opcional usa `clap-validator` 0.4.1 oficial. Windows comprobó el SHA-256 del ZIP y ejecutó 44 pruebas del efecto. Pasaron 32, 12 no aplicaban y no hubo fallos ni avisos. Se probaron bytes del estado, I/O parcial y automatización con posiciones de muestra. Las instrucciones en cuatro idiomas y CI usan la misma distribución. Faltaba reabrir un proyecto de DAW real. La publicación seguía en pausa. [Ejecutar la validación CLAP independiente](../sdk/portable-dsp/README.md#run-independent-clap-validation)

La ejecución 47247740907 para `3642f390` superó la validación independiente en Windows y los trabajos CLAP y sin CLAP en Ubuntu. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47247740907)

<a id="clapゲインの状態を保存して別インスタンスで復元"></a>
## Guardar la ganancia CLAP y restaurarla en otra instancia

Desde `5cc6de7f`, `clap.state` guarda y restaura la ganancia con un registro versionado de 12 bytes e I/O parcial repetida. Un anfitrión Windows verificó el 0,5 guardado, estado y audio de una nueva instancia y notificación al anfitrión. Probó errores de lectura/escritura, versión incorrecta, valores no finitos y bytes sobrantes. Una lectura inválida preservó la ganancia. Se actualizó la guía en cuatro idiomas. Faltaba reabrir un proyecto en un DAW real. La publicación seguía en pausa. [Guardar y restaurar la ganancia CLAP](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

La ejecución Ubuntu 47246977958 para `b5ae1246` superó guardado y restauración CLAP y las pruebas independientes sin CLAP. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246977958)

<a id="portable-dspの任意clapゲインエフェクトを試作"></a>
## Crear un prototipo de efecto de ganancia CLAP opcional con Portable DSP

Desde `8b9a40ae`, un proyecto CMake independiente solo requiere Portable DSP instalado y CLAP 1.2.7 oficial. Aplica Gain Float32 estéreo por fotograma y conserva el último valor si coinciden. Un anfitrión Windows cargó el `.clap` real y verificó salidas separadas, procesamiento en el mismo búfer, rechazo de eventos y cambios de parámetros. Las cabeceras se fijaron en `29ffcc273be7c7c651f6c9953b99e69700e2387a`. Se añadió CI Ubuntu y guía en cuatro idiomas. Quedaban el DAW real, el estado y una interfaz propia. La publicación seguía en pausa. [Ejemplo CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

La ejecución 47246172335 para `d46dd54d` superó carga y audio en el trabajo Ubuntu de CLAP y la ejecución independiente sin CLAP. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246172335)

<a id="portable-dspで別々の入力出力バッファーを扱う"></a>
## Utilizar búferes separados de entrada y salida

Desde `ceb25228`, el suavizador y el retardo por canal admiten salidas separadas. Se conservan las entradas independientes y solo se permite procesar en el mismo búfer si coincide exactamente y es del mismo canal. Se rechazan de antemano solapamientos parciales, entre canales y entre salidas. Windows comprobó igualdad de muestras, bloques mixtos, reintentos e historial del retardo. Pasaron cuatro pruebas y la aplicación con biblioteca instalada. Se actualizó la guía en cuatro idiomas. Faltaban anfitriones y tiempo real. La publicación seguía en pausa. [Contrato de salida separada](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

La ejecución 47245174093 para `12eb78da` superó compilación, pruebas, instalación y aplicación independiente en Ubuntu. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47245174093)

<a id="portable-dspでチャンネル別の音声バッファーを処理"></a>
## Procesar búferes separados por canal en Portable DSP

Desde `2b5abe32`, `GainSmoother` y `Delay` procesan cada array Float32 con `process_planar`. Los resultados coincidieron con el audio intercalado y el cambio de disposición conservó el estado. Se rechazaron canales nulos, eventos fuera de rango y números de canales incompatibles sin cambiar estado ni muestras. Pasaron cuatro pruebas Windows, una aplicación instalada y el trabajo independiente Ubuntu anterior 47243500937. Faltaba verificar anfitriones reales y tiempo real. La publicación seguía en pausa. [Procesar búferes separados por canal](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

La ejecución 47244326725 para `a63e504a` superó compilación, pruebas, instalación y aplicación independiente en Ubuntu. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47244326725)

<a id="portable-dspでシーク直後のゲインを復元"></a>
## Restaurar la ganancia de Portable DSP tras un salto

Desde `8bef4aa9`, `GainTimeline::restore_before` recupera el estado del suavizador justo antes del fotograma de reanudación sin reprocesar audio. Un evento en el punto de salto queda para el bloque ordinario. En Windows se reinició en cada uno de 14 fotogramas y coincidió con la reproducción continua. También se comprobaron rampas en curso, cambios de objetivo, el límite de 64 bits y ganancias iniciales inválidas. Pasaron tres pruebas, un consumidor de la biblioteca instalada y la generación de la guía en cuatro idiomas. Faltaba verificar anfitriones y tiempo real. La publicación seguía en pausa. [Restaurar la ganancia tras un salto](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

<a id="portable-dspでゲインの予定を音声ブロックに割り当てる"></a>
## Asignar cambios de ganancia programados a bloques de Portable DSP

`e58d0fff`. `GainTimeline` convierte fotogramas absolutos del anfitrión en `GainRampEvent` relativos al bloque. Los puntos del límite van al desplazamiento cero del siguiente bloque. Si falta capacidad, devuelve la cantidad necesaria sin consumir eventos y se puede reintentar el mismo bloque. Windows verificó posiciones mayores que 2 a la 53, límites de 64 bits e igualdad al procesar entero o por tramos. Pasaron tres pruebas, una aplicación independiente y la generación de la guía en cuatro idiomas. Restaurar el suavizador tras un salto y conectar un anfitrión nativo quedaron para después. La publicación oficial seguía en pausa. [Asignar ganancia programada a bloques](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks)

<a id="portable-dspでブロックをまたぐゲインのランプを処理"></a>
## Aplicar rampas de ganancia entre bloques con Portable DSP

`c87343ed`. `GainSmoother` lleva la ganancia de amplitud lineal al objetivo desde el fotograma del evento en el número de fotogramas indicado. Conserva el estado entre bloques y parte de la última ganancia aplicada si cambia el objetivo. El reinicio admite un valor fijo. En Windows se comprobaron procesamiento completo y dividido, interrupciones, bloques vacíos, reinicio y conservación ante eventos inválidos. Pasaron dos pruebas de biblioteca y una aplicación instalada. Se actualizaron ejemplos y diagramas en cuatro idiomas. Faltaba verificar la integración y el tiempo real. La publicación oficial seguía en pausa. [Aplicar rampas entre bloques](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

<a id="portable-dspでフレーム単位のゲイン変更を処理"></a>
## Aplicar cambios de ganancia en fotogramas concretos con Portable DSP

`3bf6e7b2`. `process_gain_events` cambia la ganancia de todos los canales desde un fotograma indicado. Los eventos justo en el límite van al desplazamiento cero del bloque siguiente. El procesamiento estéreo de una vez y por bloques coincidió en audio y ganancia transferida. Los eventos fuera de rango, repetidos, desordenados o no finitos se rechazan antes de cambiar muestras o estado. Pasaron dos pruebas Windows y una aplicación con la biblioteca instalada. Se actualizó la guía gráfica en cuatro idiomas. Quedaban la entrega desde el anfitrión y el contrato de suavizado. La publicación oficial seguía en pausa. [API de eventos de ganancia](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block)

<a id="portable-dspの単体cに固定長ディレイを追加"></a>
## Añadir un retardo fijo a Portable DSP C++ independiente

`cf4b999a`. `ProcessSpec` configura frecuencia, longitud máxima de bloque y canales. `Delay` retarda un número entero de fotogramas. La preparación reserva el historial y el procesamiento no asigna memoria. Procesar el estéreo de una vez o en tres bloques dio la misma salida y cola. Las llamadas inválidas conservaron el historial y el reinicio partió del silencio. Pasaron dos pruebas de Windows y una aplicación con la biblioteca instalada. La guía en cuatro idiomas añade ejemplo y diagrama. Faltaba verificar el anfitrión y el tiempo real. La publicación oficial seguía en pausa. [Retardar una señal entre bloques](../sdk/portable-dsp/README.md#delay-a-stream-across-blocks)

<a id="portable-dspの単体c実行を開始"></a>
## Ejecutar Portable DSP en una aplicación C++ independiente

`90b1b967`. El plan incorpora Portable DSP como componente independiente de OSTF SDK. En Windows se copió solo `sdk/portable-dsp` para compilar, probar e instalar con Clang 23.1.6 y CMake. Una aplicación C++ separada usó el destino instalado y produjo dos fotogramas estéreo `0.25, -0.25, 0.5, -0.5`. Se añadieron la guía en cuatro idiomas y el aviso MIT. El CI independiente en Ubuntu quedaba tras el envío a develop. Faltaban verificar adaptadores, tiempo real y migración de Studio. Quedaba diseñar el contrato de frecuencia, longitud máxima, preparación y reinicio. La publicación oficial seguía en pausa. [Vista previa de C++ independiente](../sdk/portable-dsp/README.md)

<a id="拡張wavヘッダーの整数pcmを照合できるようにした"></a>
## Verificar PCM entero con cabecera WAV extensible

`305510f1`. Los controles PCM de TypeScript y Python admiten `WAVE_FORMAT_EXTENSIBLE` entero de uno o dos canales con igual profundidad válida y almacenada. Verifican tamaño de extensión, subtipo y máscara de canales. La comprobación del DAW leyó un WAV mono de 16 bits y cotejó sus muestras y SHA-256 original. Pasaron 84 pruebas de MusicXML, la regresión estéreo de 24 bits en TypeScript y 64 casos de congelación entre SDK. Se actualizaron la guía en cuatro idiomas y el contrato de la API. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Guía de diagnóstico de DAW](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics) · [Especificación de la cabecera WAV extensible](https://learn.microsoft.com/en-us/windows/win32/api/mmreg/ns-mmreg-waveformatextensible)

<a id="dawの出音検証でriffwaveの構造も確認"></a>
## Comprobar la estructura RIFF/WAVE al verificar audio de DAW

`17748e3f`. El verificador usa los controles PCM RIFF/WAVE del SDK. Una tasa de bytes incoherente, un bloque de datos duplicado o bytes tras RIFF producen `wav-invalid` aunque coincidan las muestras. Se aceptan bloques auxiliares bien alineados. Pasaron localmente 83 pruebas de MusicXML y doce diagnósticos a 12 y 48 kHz. La guía en cuatro idiomas documenta la etiqueta de formato 1. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Diagnósticos de audio](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics)

<a id="daw診断を48-khzでも照合"></a>
## Comprobar los diagnósticos de DAW también a 48 kHz

`844a58c6`. La prueba genera seis casos a 12 y 48 kHz e incluye la frecuencia comprobada en el JSON de `--check`. El caso incorrecto de 48 kHz declara 12 kHz en la cabecera y conserva los fotogramas. Pasaron los doce casos locales y `expectations.json` a 12 kHz conservó exactamente sus bytes. Ubuntu ejecuta ambas frecuencias por separado y guarda los informes. La guía en cuatro idiomas incluye el comando de 48 kHz. La publicación oficial seguía en pausa. [Reproducir los diagnósticos](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)

La ejecución 47236406998 para `576311bb` pasó a ambas frecuencias y guardó los informes. Faltaba capturar audio de un DAW independiente. Cuando hubiera un adaptador, quedaba comparar audio e historial con la solicitud de 48 kHz. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47236406998)

<a id="dawアダプターの保存タイミング証跡を必須にできるようにした"></a>
## Poder exigir al adaptador evidencias de guardado y temporización

`3e33d1b3`. `run-adapter --require-evidence` exige historial, aceptación de temporización antes y después del conflicto y el MusicXML original. Los registros se cotejan con los OSTFP guardados y las ausencias se agrupan en JSON. La ruta que solo comprueba audio mantiene las evidencias opcionales. Pasaron 82 pruebas locales de ambas rutas y se cotejaron comandos y enlaces en cuatro idiomas. La ejecución anterior 47235036012 superó seis diagnósticos. La distribución Ubuntu se detuvo por traducciones pendientes. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Exigir evidencias al adaptador](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#require-adapter-evidence)

<a id="dawの書き出し診断を4言語で案内"></a>
## Explicar los diagnósticos de exportación del DAW en cuatro idiomas

La ejecución 47233073116 para `28e45e31` superó los diagnósticos, la distribución de Windows y macOS y las pruebas nativas de Ubuntu y macOS. La distribución Ubuntu se detuvo en la revisión de documentación. Una guía en cuatro idiomas relaciona seis procedimientos y sus códigos. Los seis pasaron localmente, incluido deshacer caducado con código 2 y revisiones 3 y 2. Quedaba usar el informe de `tools/render_reader_editions.py collect` para revisar términos, números y posiciones de muestras de MusicXML. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Guía de diagnóstico en cuatro idiomas](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) · [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47233073116)

<a id="daw診断のci成功を確認しオフライン配布資料のリンクを修正"></a>
## Confirmar los diagnósticos y reparar los enlaces de distribución sin conexión

La ejecución 47232017411 para `276ab9cf` superó el trabajo separado de diagnóstico y guardó sus seis informes JSON. La distribución Ubuntu superó el índice y se detuvo por un enlace externo al borrador de congelación en la especificación sin conexión. Se retiró esa sección de la entrada de la especificación y se regeneraron las cuatro ediciones. Pasaron localmente los esquemas candidatos y la estructura de distribución. La descripción general conserva el enlace. El nuevo informe por archivo e idioma confirmó los mismos 4.999 textos pendientes en 21 archivos. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Resultados de diagnóstico y distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47232017411)

<a id="ciを止めていたapi用例へのリンクを修正"></a>
## Reparar los enlaces a ejemplos de API que detenían CI

La ejecución 47231389051 de GitHub Actions para `42edd05e` falló en la comprobación de vigencia de la API TypeScript en los tres sistemas. Los puntos de llamada se habían desplazado y se regeneraron las páginas TypeScript y JavaScript. Pasaron localmente el índice y los seis diagnósticos. El diagnóstico de DAW pasó a un trabajo Ubuntu separado para poder consultar su propio resultado. El catálogo anterior a la nota aún tenía 4.990 traducciones pendientes. Quedaba revisar ese trabajo y completar el catálogo. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [CI antes de reparar los enlaces](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47231389051)

<a id="developのciで診断再現データを照合"></a>
## Comprobar los diagnósticos de DAW en el CI de develop

`35abf899`. La verificación Ubuntu del SDK genera y ejecuta los seis casos de diagnóstico y conserva el JSON. El mismo comando pasó localmente. Quedaba revisar el resultado de GitHub Actions y usar una solicitud de 48 kHz cuando hubiera exportaciones reales. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar los datos de diagnóstico](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="6つの診断例を実際の検証コマンドで一括照合"></a>
## Ejecutar seis casos de diagnóstico con la CLI de verificación

`d2087c8f`. `--check` ejecuta los seis casos y coteja los códigos de salida y los campos JSON de stdout o stderr. Emite un resultado JSON para cada caso aunque falle alguno. Restaurar solo el WAV ausente hizo que únicamente ese caso dejara de producir su error esperado. Quedaba automatizar el comando y conservar el JSON en el CI de develop. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar los datos de diagnóstico](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="アダプター向けの診断再現データを追加"></a>
## Añadir diagnósticos reproducibles para adaptadores

`17119917`. Una prueba a 12 kHz reproduce seis casos sin abrir un DAW. Un WAV ausente, frecuencia incorrecta, etapa incorrecta, revisión de deshacer caducada, aceptación antigua y JSON de historial inválido devolvieron los códigos y campos esperados. Pasaron 81 pruebas de MusicXML. Quedaba ejecutarlos juntos en CI. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar los datos de diagnóstico](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="証跡ファイルの読み取りエラーを切り分け"></a>
## Distinguir los errores de lectura de evidencias

`8458c94e`. Los errores de sintaxis, codificación y tamaño del JSON se distinguen de discrepancias en el historial o la aceptación. Se indica línea y columna, el desplazamiento en bytes o el límite, según el caso. Las evidencias opcionales se leen antes de comparar el audio. Pasaron 81 pruebas de MusicXML y las pruebas sintéticas a 12 y 48 kHz en ambos SDK. Quedaban ejemplos reproducibles de códigos y campos para adaptadores. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar diagnósticos JSON](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="保存履歴と受け入れ記録の失敗箇所をjsonで返す"></a>
## Devolver en JSON el punto de fallo del historial y la aceptación

Desde `fb90fac4`, para el historial se indican la operación y el campo fallidos, junto con los valores esperados y reales. Para la aceptación se indica el lado del conflicto, la etapa cotejada y las huellas OSTFP y MusicXML. La CLI detectó una acción de deshacer con una revisión antigua y reutilización de la aceptación anterior al conflicto. Pasó la autoprueba sintética a 48 kHz en ambos SDK. Quedaba separar la codificación o sintaxis JSON inválida del contenido que no coincide. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar diagnósticos JSON](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="wav書き出しの設定違いとアダプターの失敗を区別"></a>
## Distinguir los ajustes de exportación WAV y los fallos del adaptador

Desde `fffd70df`, las diferencias de frecuencia, canales, profundidad y número de fotogramas muestran valores esperados y reales. Hay códigos distintos para cabeceras inválidas, PCM truncado, archivos ausentes, salida fallida y tiempo de espera. Pasaron las pruebas sintéticas a 12 y 48 kHz en ambos SDK. Quedaba distinguir en JSON las etapas fallidas y los valores esperados y reales de los historiales y aceptaciones. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar diagnósticos JSON](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="取り違え診断をアダプター向けのjsonでも返す"></a>
## Devolver diagnósticos de archivos intercambiados como JSON

Desde `af3fda7f`, el verificador incorpora `--diagnostics-json`. Los códigos distinguen estado OSTFP, WAV de origen modificado, enlace de recursos y discrepancia de audio. El resultado puede incluir el primer fotograma distinto y candidatos coincidentes. El verificador emite un único JSON aunque el adaptador escriba en stderr. Pasaron 72 pruebas de MusicXML y la autoprueba sintética a 48 kHz de ambos SDK. Quedaba estructurar errores de ajustes, archivos ausentes y tiempos de espera. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar diagnósticos JSON](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="ostfpの保存段階と録音の参照先を診断"></a>
## Diagnosticar etapas erróneas del OSTFP y enlaces de las grabaciones

Desde `afdc9a63`, si se entrega un OSTFP de otra etapa, se muestra la etapa que coincide, aunque esté recomprimido. Si se conservan los dos WAV y solo cambia el enlace de una región, se muestran región, canal e ID de recurso real y esperado. Pasaron 70 pruebas de MusicXML y la autoprueba sintética a 48 kHz en ambos SDK. Quedaba devolver los diagnósticos como JSON para adaptadores. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Diagnosticar archivos intercambiados](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="書き出したwavのチャンネルと保存段階の取り違えを診断"></a>
## Diagnosticar un WAV exportado con canal o etapa incorrectos

Desde `afafadc9`, si cambia un WAV fuente dentro del OSTFP, se muestran nombre, canal y SHA-256 real y esperado. Si el render de un canal difiere, se comparan todos sus fotogramas con los WAV de referencia restantes. En una prueba, el WAV del guardado contenía el audio del guardado en conflicto. El diagnóstico mostró tanto el guardado en conflicto como deshacer porque coincidían. Pasó la autoprueba sintética a 48 kHz en ambos SDK. Quedaba diagnosticar etapas OSTFP y enlaces de recursos distintos. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Diagnosticar archivos intercambiados](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="アダプターの部分出力と時間切れを検出"></a>
## Detectar salidas parciales y tiempos de espera del adaptador

Desde `df53ee5b`, el verificador enumera todos los OSTFP, WAV y MusicXML que faltan. Rechazó un adaptador sintético que terminó con éxito sin tres archivos y comprobó los diagnósticos de tiempo agotado y código de salida 7. Se conservan las salidas parciales para inspección. Pasaron 66 pruebas de MusicXML y la autoprueba a 48 kHz en ambos SDK. Quedaba detectar etapas o canales intercambiados. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Ejecutar y verificar un adaptador](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="指定したdawアダプターを実行しその出力を照合"></a>
## Ejecutar un adaptador de DAW y cotejar su salida

Desde `14cde333`, el comando valida entradas y SHA-256, ejecuta un adaptador local y verifica los OSTFP, WAV y registros opcionales de guardado y aceptación. Un adaptador sintético de 48 kHz pasó en ambos SDK. Se rechazaron cambios de entrada, un destino existente y una aceptación caducada devuelta a pesar de una salida con éxito. Pasaron 64 pruebas de MusicXML. Quedaban las salidas parciales y los tiempos de espera. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Ejecutar y verificar un adaptador](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="外部daw向けに操作と出力を定義した依頼を生成"></a>
## Generar una solicitud con pasos y salidas para un DAW externo

Desde `beb009dc`, a 12 y 48 kHz, `prepare` registra los SHA-256 de OSTFP y MusicXML, seis operaciones con un conflicto y los nombres de cinco OSTFP y diez WAV. La solicitud no pide salida para el guardado rechazado. Define que deshacer restaura el estado del otro editor y rehacer el estado tras importar el tempo. Se verificaron las huellas a ambas frecuencias y pasaron 61 pruebas de MusicXML. Quedaba ejecutar un adaptador local y verificar su salida. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Solicitud para un adaptador externo](../examples/sdk/musicxml-playback/README.md#capture-adapter-request)

<a id="daw向けの再現データ一式を出力"></a>
## Exportar el conjunto completo para reproducir la verificación del DAW

Desde `502d5bfc`, el anfitrión de referencia exporta cinco OSTFP guardados en SQLite, diez WAV sintéticos, el historial, los registros de aceptación, MusicXML y la procedencia de la captura. El verificador estándar reabre los 19 archivos a 48 kHz y los dos SDK coinciden. La exportación conserva destinos existentes y la etiqueta de datos de referencia. Pasaron 60 pruebas de MusicXML. Quedaba incluir los nombres y pasos en una solicitud legible por máquinas. Todavía no se había capturado audio de un DAW independiente. La publicación oficial seguía en pausa. [Exportar la captura de referencia](../examples/sdk/musicxml-playback/README.md#export-the-reference-capture)

<a id="競合前後のテンポ受け入れ記録を照合"></a>
## Verificar las aceptaciones de tempo antes y después del conflicto

Desde `c7bcef5c`, el verificador coteja ambos registros con el OSTFP entregado y el MusicXML original. Detecta un registro caducado tras mover una grabación, un MusicXML reformateado y posiciones revisadas ausentes del guardado o de rehacer. La prueba sintética a 48 kHz comprobó el historial y las aceptaciones juntos. Pasaron 60 pruebas de MusicXML. Quedaba exportar los guardados reales del anfitrión de referencia junto con ambos registros. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Cotejar la evidencia de la nueva revisión](../examples/sdk/musicxml-playback/README.md#submitted-review-proof)

<a id="提出された保存履歴を5時点のostfpと照合"></a>
## Cotejar un historial de guardado con cinco estados de OSTFP

Desde `9244e69d`, la comprobación opcional verifica que el guardado rechazado conserva la revisión y que el reintento, deshacer y rehacer apuntan a revisiones y ZIP correctos. Se puede cotejar un ZIP de deshacer recomprimido si el historial registra su propio SHA-256. Ambos SDK verificaron el ejemplo sintético a 48 kHz y pasaron 58 pruebas de MusicXML. Quedaba verificar las aceptaciones anteriores y posteriores al conflicto. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Formato del historial de guardado](../examples/sdk/musicxml-playback/README.md#submitted-save-trace)

<a id="sqliteに保存したostfpを出音の検証に接続"></a>
## Verificar el audio con los OSTFP guardados en SQLite

Desde `c00f62ee`, las autopruebas de 12 y 48 kHz usan los guardados SQLite del anfitrión de referencia. Si otro editor guarda primero el desplazamiento de una grabación, el candidato y la aceptación caducados se rechazan antes de revisar de nuevo. Se leen cinco OSTFP de SQLite, incluidos guardado, deshacer y rehacer. Los SDK coinciden en identidades ZIP y posiciones. Pasaron 55 pruebas de MusicXML. Los WAV por canal eran sintéticos. Quedaba cotejar historiales externos con los ZIP. Todavía no se había capturado audio de un DAW independiente. La publicación oficial seguía en pausa. [Verificar el guardado y el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="提出されたostfpを両sdkで照合"></a>
## Cotejar los OSTFP entregados en ambos SDK

Desde `5a918798`, el comando sin conexión comprueba Visit nativo en Python y puede comprobar los mismos bytes en JavaScript. La prueba sintética a 48 kHz registró SHA-256 distintos para el ZIP recomprimido de guardado y el ZIP de rehacer generado por el SDK, con posiciones coincidentes en ambos SDK. Pasaron 55 pruebas de MusicXML y el caso de conflicto por desplazamiento. Quedaba conectar la prueba de 48 kHz con guardado, deshacer y rehacer en SQLite. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Verificar el guardado y el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="48-khzのsdk候補と再圧縮したostfpを照合"></a>
## Cotejar candidatos del SDK y OSTFP recomprimidos a 48 kHz

Desde `827237a2`, la autoprueba abre candidatos de guardado y rehacer a 12 y 48 kHz. Al recomprimir con DEFLATE el candidato de 48 kHz, se conserva el orden obligatorio de los dos primeros miembros del ZIP. Cambia el SHA-256, mientras el estado, los WAV de origen y el audio por canal coinciden. Se rechaza un proyecto con el segundo WAV original modificado y su hash actualizado. Pasaron 55 pruebas de MusicXML. Quedaba comparar en ambos SDK la reproducción de OSTFP entregados. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Ejecutar la comprobación a 48 kHz](../examples/sdk/musicxml-playback/README.md#capture-at-48-khz)

<a id="48-khzのdaw書き出しを照合できるようにする"></a>
## Verificar exportaciones del DAW a 48 kHz

Desde `94e5770b`, la prueba añade fuentes a 48 kHz y exportación PCM16 mono, y conserva la versión a 12 kHz. Python y JavaScript coincidieron en las posiciones de cinco etapas y dos canales a ambas frecuencias. Tras guardar a 48 kHz, la segunda grabación empieza en el fotograma 43200 y agota su fuente en el 59200. Pasaron 53 pruebas de MusicXML. Quedaba probar candidatos del SDK y ZIP recomprimidos. Todavía no se había capturado audio de un DAW independiente. La publicación oficial seguía en pausa. [Verificar el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="daw検証のフレーム位置を両sdkで照合"></a>
## Comparar en ambos SDK las posiciones de fotogramas para verificar el DAW

Desde `39d39e9c`, visit nativo de Python y JavaScript coincidió en cinco etapas y dos canales. El verificador muestra el primer fotograma distinto, los valores real y esperado y el error máximo. La entrada sintética reveló un retraso de un fotograma en 10800 y audio inesperado en 15000. Pasaron 52 pruebas de MusicXML. Quedaba añadir 48 kHz para los DAW que no exportan a 12 kHz. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Verificar el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="dawの保存ファイルとチャンネル別wavを照合する手順を追加"></a>
## Añadir una forma de cotejar guardados del DAW y WAV por canal

Desde `966bb830`, una comprobación sin conexión sigue un cambio de tempo, deshacer y rehacer en dos canales. Inspecciona cinco OSTFP y diez WAV mono y coteja WAV de origen, inicios, fotogramas de origen e intervalos de silencio. Pasaron 52 pruebas de MusicXML y la CLI. El verificador detectó un fotograma de retraso, sonido en un intervalo de silencio y una acción de deshacer que revirtió también la posición del otro editor. Faltaba obtener audio de un DAW real y la publicación seguía en pausa. Quedaba contrastar los valores esperados con Visit nativo de ambos SDK. [Verificar los guardados y el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="録音の配置を変更した相手の編集をundo後も保持"></a>
## Conservar tras deshacer la posición elegida por otro editor

Desde `ed3dfb9a`, un guardado en conflicto desplaza la segunda grabación del tick 1440 al 720. La nueva posición cruza el cambio a 144 BPM y una nueva revisión recalcula tiempos e intervalos de silencio. La grabación comienza a los `144/173` segundos tras el cambio de tempo y a los `3/4` segundos tras deshacer. Guardar, deshacer y rehacer conservan el tick elegido por el otro editor y ambos WAV. Los SDK coincidieron en ZIP y registros SQLite, y pasaron 48 pruebas de MusicXML. Quedaba definir un método para cotejar los guardados y el audio por canal de un DAW real. La publicación seguía en pausa. [Reproducir el conflicto al desplazar una grabación](../examples/sdk/musicxml-playback/README.md#multiple-recordings-move)

<a id="別の編集者が差し替えたwavを再確認とundoで保持"></a>
## Conservar el WAV reemplazado por otro editor al revisar y deshacer

Desde `d03dae2c`, otro editor modifica una muestra en el rango de lectura del segundo WAV, actualiza los hashes de Production y Manifest y guarda primero. Core, el primer WAV y las posiciones permanecen iguales. Ambos anfitriones rechazan el candidato antiguo y registran el hash nuevo al revisar de nuevo. Reaplicar, deshacer y rehacer conservan el WAV nuevo. Coincidieron ZIP y registros SQLite y pasaron 48 pruebas de MusicXML. Quedaba probar un conflicto de posición de la segunda grabación. Faltaba probar un DAW real y la publicación seguía en pausa. [Reproducir un conflicto por reemplazo de WAV](../examples/sdk/musicxml-playback/README.md#multiple-recordings-replacement)

<a id="複数録音のテンポ変更で保存競合とundoredoを照合"></a>
## Cotejar conflictos de guardado del tempo, deshacer y rehacer con varias grabaciones

Desde `3166c6cf`, ambos SDK reprodujeron que otro editor guardara primero el Manifest de un OSTFP con dos WAV. Aunque Core permaneció igual, la aceptación antigua caducó y solo se guardó un candidato revisado de nuevo. Deshacer y rehacer restauraron los ZIP exactos y conservaron las posiciones, WAV, tempos posteriores y signos de ambos canales. Python y JavaScript cotejaron los registros SQLite de la otra implementación. Pasaron 48 pruebas de MusicXML. Quedaba probar el reemplazo exclusivo del segundo WAV. Faltaba probar un DAW real y la publicación seguía en pausa. [Guardar y restaurar varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)

<a id="複数の録音を確認した記録からostfp候補を生成"></a>
## Generar un OSTFP candidato tras revisar varias grabaciones

Desde `14fced30`, el registro de aceptación de varias grabaciones permite generar un OSTFP candidato. Al reabrirlo se cotejan canal, posición, fotogramas de origen y WAV de cada región. La comparación de bytes solo encontró cambios en los BPM iniciales y los hashes de referencia afectados. JavaScript abrió el candidato y cotejó ambos canales con otro OSTFP de prueba. Pasaron 48 pruebas de MusicXML y la CLI. Quedaban los conflictos de guardado, deshacer y rehacer. Faltaba verificar la salida de un DAW real y la publicación seguía en pausa. [Generar el candidato con varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

<a id="複数の録音をまとめて確認済みとして記録"></a>
## Registrar la aceptación de varias grabaciones juntas

Desde `1b306d54`, un comando de referencia de Python registra la aceptación de toda la comparación y coteja los SHA-256 del OSTFP, Core, MusicXML y cada WAV original. Rechazó el cambio de una muestra del segundo WAV, un guardado exclusivo del Manifest y un cambio de orden de los WAV en el registro. Pasaron 47 pruebas de MusicXML, la emisión y revalidación por CLI y el cotejo de vistas previas en ambos SDK. Quedaba generar el candidato volviendo a comprobar todas las grabaciones aceptadas. Faltaba verificar la salida de un DAW real y la publicación seguía en pausa. [Aceptar y revalidar varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

<a id="チャンネルごとに異なるwavを使う録音の位置を両sdkで照合"></a>
## Cotejar grabaciones con WAV distintos en ambos SDK

Desde `7aa7ef84`, un OSTFP enlaza WAV independientes de 8.000 y 11.025 Hz. La vista previa de Python antes y después del cambio coincidió con Visit nativo de JavaScript. La segunda grabación se desplazó y conservó el rango `[1000,5000)` y `95/1764` segundos de silencio. Pasaron 45 pruebas de MusicXML, el cotejo previo de fotogramas y comp y dos ejemplos con una región. Quedaba definir un registro de aceptación para todas las regiones y WAV. Faltaba verificar la salida de un DAW real y la publicación seguía en pausa. [Cotejar varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="同じテンポ変更が複数の録音に与える影響を比較"></a>
## Comparar el efecto de un cambio de tempo sobre varias grabaciones

Desde `ae8cee26`, el ejemplo de Python incorpora `--all-recordings`. Se comprobaron dos grabaciones en canales distintos. La segunda queda dentro del tramo de 144 BPM y se desplaza en la línea de tiempo, con la misma duración y el mismo fotograma final de origen. Pasaron 45 pruebas de MusicXML y dos ejemplos de guardado y restauración en ambas implementaciones. La revisión de varias regiones era de solo lectura. Quedaba verificar dos WAV distintos con Visit nativo de JavaScript. Faltaba la prueba en un DAW real y la publicación seguía en pausa. [Reproducir la comparación de varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="録音区間の途中でテンポが切り替わる場合の保存と復元"></a>
## Guardar y restaurar una grabación que atraviesa un cambio de tempo

Desde `22f89c41`, una prueba introduce un cambio a 144 BPM en el tick 960, dentro de la grabación. JavaScript lee los BPM de Core como un valor racional y coteja el tiempo de reproducción entre tramos con los fotogramas obtenidos por el SDK. Python y JavaScript coincidieron en el conflicto, la reaplicación, deshacer y rehacer, las posiciones en segundos, las identidades WAV y ZIP y los registros SQLite. También se repitió la prueba anterior. Quedaba ampliar la revisión de solo lectura a varias grabaciones. Faltaba comprobar la salida de un DAW real y la publicación seguía en pausa. [Reproducir la prueba de tempo de grabación](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済み録音テンポの保存と復元を両sdkで照合"></a>
## Cotejar el guardado y la restauración del tempo aceptado en ambos SDK

Desde `4ac3af4c`, el anfitrión de JavaScript contrastó la aceptación con el ZIP, Core, MusicXML y WAV originales y reprodujo un conflicto de guardado, la reaplicación, deshacer y rehacer. Las identidades ZIP, posiciones e intervalos de silencio coincidieron con Python en cada paso. Cada implementación abrió la base SQLite de la otra y comprobó cuatro registros de guardado correcto y la ausencia de registro para el rechazo. Quedaba comparar una región con otro cambio de tempo dentro. Faltaba comprobarlo en un DAW real y la publicación seguía en pausa. [Reproducir la prueba en ambos anfitriones](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポを条件付き保存とundoに接続"></a>
## Conectar el tempo aceptado con el guardado condicional y deshacer

Desde `4c5c5b1a`, el anfitrión de referencia de Python reprodujo un conflicto en el que otro editor guardó solo el Manifest. El registro de aceptación caducó aunque Core seguía igual. Solo se pudo guardar un candidato reconstruido tras revisar de nuevo. Deshacer y rehacer restauraron el ZIP, la posición de la grabación y los intervalos de silencio de cada etapa. El WAV y los signos de tempo de la partitura coincidieron. Quedaba cotejar los registros y la posición de reproducción nativa en JavaScript. La publicación oficial seguía en pausa. [Guardar y restaurar el tempo de la grabación](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポからostfp候補を生成"></a>
## Generar un OSTFP candidato con el tempo aceptado para la grabación

Desde `b7dd2877`, el comando de referencia vuelve a comprobar el registro de aceptación y actualiza los BPM iniciales de reproducción y los hashes de referencia afectados. Conserva los ticks, el rango de fotogramas de origen, los tempos posteriores, los signos de notación y el WAV. Pasaron seis pruebas, la generación por CLI, el rechazo de registros obsoletos, la validación del esquema 6.0 y la relectura del WAV y de la posición nativa en JavaScript. Quedaban pendientes el guardado condicional, deshacer y rehacer. La publicación oficial seguía en pausa. [Generar el candidato con el tempo aceptado](../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)
