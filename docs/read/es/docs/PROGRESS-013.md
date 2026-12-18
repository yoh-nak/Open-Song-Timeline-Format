<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-013.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-013.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-013.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-013.md)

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

[Todos los registros](PROGRESS.md) · 1201–1300

<a id="プロジェクト内の基準音と外部テイクを照合"></a>
## Comparar una toma con el audio de referencia del proyecto

El candidato 0.10.0 de 99f62ce7 superó los cinco trabajos de CI tras reintentar el de distribución en macOS. En los tres entornos, los SDK instalados reprodujeron el barrido dentro de la tolerancia. El paquete npm, la rueda, el ZIP fuente, las mediciones y las sumas están en artifacts/sdk0100-preflight/assets. El ZIP coincide con el recibo del código limpio. La publicación espera autorización para esta versión.

En el SDK 0.11.0 en desarrollo, el proyecto contiene la referencia de 16 bits y el anfitrión entrega la toma de 24 bits. Ambos paquetes instalados en Windows midieron un paso en dos cuadros e identificaron subject como único recurso externo. Cada uno superó seis pruebas de recursos ausentes o modificados, límites y sustitución de la referencia vinculada. Las guías en cuatro idiomas reutilizan la figura estéreo porque los audios son los mismos. Sigue verificar las instalaciones de CI y volver a comprobar el registro de auditoría con el proyecto y la toma externa.

Los cinco trabajos de CI pasaron en f255e85f. Los registros de Windows, Ubuntu y macOS confirman el mismo código limpio al inicio y al final, el resultado del ejemplo independiente y la declaración wave-pcm-comparison en los dos SDK instalados.

`develop` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46438199951) · `f255e85fb657ee14473ae59cfebbcf50f036a7d3` · [0.10.0 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756) · [PCM](../../../guides/es/audio.md#pcm-depth) · [OSTFP](../../../../examples/sdk/pcm-depth/reference-project.ostfp)

<a id="16ビットと24ビットのテイクの最小差を測定"></a>
## Medir una diferencia de un paso entre tomas de 16 y 24 bits

Ambos SDK calcularon una diferencia máxima de 1/8 388 608 en la segunda muestra del canal derecho. Los ejemplos instalados desde npm y wheel en Windows imprimieron «unmet 2 1». Las pruebas compartidas cubren dos métricas, los extremos con signo, el relleno mono, una ventana de cuadros, la mezcla de profundidades y descripciones de decodificador incompatibles. La figura muestra los valores de las muestras reales.

A continuación se contrastarán las salidas instaladas en Linux y macOS y se comprobarán el decodificador y la capacidad de ambos paquetes. El trabajo macOS de la versión candidata de saturación se canceló antes de ejecutar sus pasos; solo se solicitó la repetición de ese trabajo.

`develop` · `31cc1a6fbdb6e44dc307cbf114674b1eb22d887f` · [PCM](../../../guides/es/audio.md#pcm-depth) · [JSON](../../../../examples/sdk/pcm-depth/report.json)

<a id="24ビット録音と参照用pcmを比較する"></a>
## Comparar grabaciones de 24 bits con referencias PCM con signo

El código candidato 0.10.0 indicó formato no admitido en siete casos, con dos métricas, en ambos SDK. Se verificaron por separado los valores de pico y RMS de cinco casos con aritmética racional exacta. El siguiente cambio ampliará la operación existente de comparación PCM. La versión candidata de saturación ya tiene su propio commit.

`develop` · `99f62ce7979d5e2dae3bdc07cd1462c9fcbe5983` · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756)

<a id="sdk-0100候補版の配布物を検証する"></a>
## Verificación de los paquetes candidatos del SDK 0.10.0

Los metadatos identifican la versión candidata. Se instalarán el archivo npm y el wheel para comprobar las versiones y capacidades DSP, repetir la medición estéreo y abrir el ZIP del código con ejemplos, datos de prueba, manuales e índice de API. La referencia publicada es el SDK 0.6.0.

`develop` · `4bfceefc92678d64d3ff5d63944cbddd0231dbc0` · [SDK 0.10.0](releases/SDK-0.10.0.md) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

<a id="sdkの案内から公開済みのインストーラーを開く"></a>
## Acceso al instalador publicado desde la guía del SDK

La guía del SDK apuntaba a una etiqueta sin publicar y mostraba una versión anterior. Se verificaron los paquetes npm y wheel de SDK 0.6.0 en GitHub Releases y se corrigió el enlace. El alcance de desarrollo enlaza con su propia verificación y las guías identifican la rama a la que pertenece.

En los tres sistemas de CI, ambos SDK cumplieron la tolerancia con las mismas 4098 muestras. Los bytes de JavaScript y Python coincidieron en Ubuntu; en Windows y macOS los hashes difirieron. Pasaron los cinco trabajos. El próximo paso es verificar los paquetes candidatos con su commit de origen.

`develop` · `b66fa4661eafdbf8634eb304d8b9e7cda7ba3f89` · [SDK](../sdk/README.md) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

<a id="インストールしたsdkでソフトサチュレーションの精度を測定"></a>
## Medición de la curva de saturación suave en los SDK instalados

En Windows se procesaron 2049 cuadros estéreo. Frente a una referencia decimal de 100 dígitos, los errores absolutos máximos fueron 1,39 × 10⁻¹⁶ en JavaScript y 7,04 × 10⁻¹⁷ en Python. Ambos cumplieron el límite de 2⁻⁴⁸ aunque los hashes PCM difirieron.

La verificación de paquetes registra los hashes de entrada y salida, el entorno de ejecución, el canal y el cuadro con mayor error. Hay que contrastar los informes de los tres sistemas de CI antes de fijar la versión candidata.

`develop` · `762fb2dcb04b6c434873627989e8f4861346d65c` · [PCM](../../../guides/es/audio.md#soft-saturation) · [Python](../../../../tools/measure_serial_tanh.py)

<a id="インストールした両sdkでtanhサチュレーションを検証"></a>
## Verificar la saturación tanh en los dos SDK instalados

En Windows, los dos paquetes de desarrollo instalados superaron 11 casos PCM calculados de forma independiente para cada una de dos ediciones DSP. Los ejemplos npm y wheel dieron los mismos valores estéreo con seis decimales. Los artefactos 0.9.0 devolvieron el diagnóstico de formato no compatible esperado para ese mismo grafo. Se conservan la especificación y la versión pública.

A continuación se medirá el error absoluto máximo de la curva en un intervalo de entrada más amplio y se registrará el entorno de ejecución. El hito anterior de C++ superó los cinco trabajos de CI, incluidas las pruebas nativas de grabaciones en Linux y macOS.

`develop` · `671934f0f2e8406e6236d7d289f3a1038bf2fc56` · [PCM](../../../guides/es/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json) · [C++ CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46424876437)

<a id="cとrustで同じ単体スコアの録音を照合"></a>
## C++ y Rust identifican la misma grabación independiente

El host C++17 en Windows superó las mismas 54 pruebas que Rust. El WAV original de Daybreak de 360 044 bytes coincidió con el archivo de la canción. La toma alternativa del mismo tamaño produjo SDK.STALE_ARTIFACT. Ambas llamadas conservaron los archivos. El commit anterior de Rust superó también las pruebas nativas en Linux y macOS.

A continuación se comprobará el host C++ en Linux y macOS. En paralelo se prepararán muestras PCM de referencia para el saturador tanh estático y se medirán frente a la tolerancia publicada de Portable DSP.

`develop` · `be83812e4b6ae87d46ca696eaff6461e3172de78` · [C++](../sdk/cpp/README.md) · [CI de Rust](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46423114115)

<a id="rustで選択した録音を単体スコアと照合"></a>
## Rust comprueba una grabación elegida explícitamente

En Windows, la vista previa de Rust superó los mismos 50 casos de recursos que JavaScript y Python y cuatro pruebas de Daybreak. Ambas ediciones identificaron el WAV original y rechazaron la toma alternativa de igual longitud. El host elige el archivo. Si falta el resumen, la API devuelve las identidades medidas.

A continuación, ejecutar los mismos casos en Linux y macOS y comprobar el par de grabaciones de Daybreak con la vista previa de C++.

`develop` · `4f5e69c30b68c30bfa177d0d25d6dc4ef33b5ced` · [Rust](../sdk/rust/README.md) · [check_native_core_resource.py](../../../../tools/check_native_core_resource.py)

<a id="sdk-090候補の配布物を照合"></a>
## Artefactos verificados del candidato SDK 0.9.0

Pasaron los cinco trabajos del candidato. Los informes de tres sistemas indican el mismo commit limpio y los resultados medidos de ambos ejemplos instalados. Están preparados el archivo npm, el wheel, el ZIP de fuentes, el informe y las sumas de comprobación. Otra instalación en Windows reprodujo el audio y las pruebas de MIDI, migración e intercambio. La versión pública sigue siendo la 0.6.0. La prueba del catálogo de Rust pasó también en Linux y macOS.

`6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46418855954) · [SDK 0.9.0](releases/SDK-0.9.0.md) · [CI de Rust](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46420105408)

<a id="rustプレビューで単体スコアの曲名を確認"></a>
## Metadatos de canciones independientes en Rust

En Windows se comprobó el catálogo de Rust con Daybreak en Core 5.4 y 6.0, sin WAV, con otra toma del mismo tamaño y con la toma original. Las seis ejecuciones dieron el título y las pistas esperados y conservaron el archivo musical y el audio presente. Esto comprueba la catalogación sin conexión. La siguiente operación nativa por estudiar identifica una grabación aportada por el anfitrión a partir de su ID y su resumen.

`develop @ 6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [Rust](../sdk/rust/README.md) · [Daybreak](../../../OVERVIEW.es.md#standalone-media)

<a id="3-osでハードクリップの出力が一致"></a>
## El recorte duro pasó las pruebas en tres sistemas

Los cinco trabajos de CI pasaron en el commit de implementación. Los dos paquetes públicos del SDK 0.6.0 abrieron el mismo proyecto e indicaron que el recorte duro no era compatible. La prueba del candidato ahora guarda el resultado de ambos ejemplos junto con las identidades de los paquetes. Falta cotejar los artefactos con el commit del candidato.

`develop @ 9c0ab617708649d0a30986203e4dbab36b959bbe` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46417660895) · [SDK 0.9.0](releases/SDK-0.9.0.md)

<a id="開発版sdkでハードクリップをレンダリング"></a>
## Recorte duro estático en el SDK en desarrollo

JavaScript y Python produjeron los bytes PCM esperados con las dos ediciones de DSP. Cada implementación pasó ocho casos de señal y diecisiete de parámetros o encadenamiento, con mono, estéreo y un retardo después del recorte. Los fallos numéricos conservan solo fotogramas completos. La nueva oferta abarca el recorte duro fijo. La automatización y tanh quedan pendientes.

En Windows, los paquetes npm y wheel superaron las pruebas después de instalarse por separado. Los ejemplos dieron 0.625 en el canal izquierdo y −0.625 en el derecho. Se cotejaron las 5136 entradas traducidas con el índice público. Falta la verificación en copias limpias de CI en tres sistemas.

`develop @ 8347f0cd70f1478de1bde24ae6784146b9e76d74` · [PCM](../../../guides/es/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="ハードクリップの適合試験を準備"></a>
## Prueba de referencia del recorte duro

Ambas implementaciones instaladas del SDK 0.8.0 abrieron el ejemplo estéreo e indicaron que el grafo no era compatible en las dos ediciones de DSP y los ocho casos de señal. Los vectores especifican la salida esperada y el primer fallo numérico para la siguiente implementación.

`develop @ 9bc50fceb9270b69358905cbb06075536b5b61d3` · [PCM](../../../guides/es/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

<a id="sdk-080候補の配布物を検証"></a>
## Verificación de los paquetes candidatos del SDK 0.8.0

Las cinco tareas de CI pasaron para el mismo commit y los tres sistemas registraron copias limpias. Se prepararon localmente el paquete npm, el wheel, el ZIP fuente, el informe y las sumas de verificación. Una instalación sin conexión pasó MIDI, recursos, migración, transferencia entre pares y compilación TypeScript estricta. La versión pública sigue siendo 0.6.0. Las dos posteriores esperan autorización específica.

`develop @ 06c2a8948be4b9f8d0c188ff0a3828fb86330a98` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46411938875) · [SDK 0.8.0](releases/SDK-0.8.0.md)

<a id="上限ぴったりのスコアを移行する"></a>
## Migrar un archivo Core justo en el límite de bytes

Los dos SDK en desarrollo migran el archivo Daybreak de 6288 bytes con un límite de 6288. Rechazan 6287 y conservan la grabación original de 360 044 bytes al migrar. Se verifican entrada y salida y se acota aparte el espacio temporal del borrador. Lo siguiente es cotejar paquetes, fuentes y resultados de CI del mismo commit candidato.

`develop @ 22beca8dbe208a980565ce3c2172ff028e2852a7` · [SDK 0.8.0](releases/SDK-0.8.0.md)

<a id="プロジェクト更新後に転送を再開する"></a>
## Reanudar la transferencia de un proyecto actualizado

Ambos receptores rechazaron un intervalo de una revisión anterior del mismo tamaño y restauraron la revisión actual con respuestas nuevas. Pasaron todas las combinaciones de 0.6.0 público y 0.8.0 en desarrollo. Otra comprobación mostró que migrar un Core de 6288 bytes requería ocho bytes de margen para el borrador interno. Lo siguiente es corregir el límite y probarlo por ambos lados.

`develop @ 6091bb440a0dadf1d38859a700b507d24d131e92` · [Daybreak](../../../guides/es/workshop.md#exchange)

<a id="javascriptとpythonでプロジェクトを受け渡す"></a>
## Intercambiar un proyecto entre JavaScript y Python

Las cuatro combinaciones de los SDK instalados, público y en desarrollo, restauraron el mismo proyecto de 7116 bytes en ambos sentidos. Cada receptor aceptó orden inverso y una retransmisión idéntica. Detectó un intervalo ausente, una respuesta para otra solicitud y un contenido modificado. La prueba usa una tubería local. El transporte en red y la autenticación se verifican por separado.

`develop @ 98803f005cfb51cb41d04fa4ef2ae578f546f8e2` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46407575316) · [Daybreak](../../../guides/es/workshop.md#exchange)

<a id="録音フォルダを保ってスコアを移行"></a>
## Actualizar el archivo Core y conservar la toma

Los dos SDK instalados migraron Daybreak de Core 5.4 a 6.0. Los bytes coincidieron con el ejemplo distribuido y se conservó el WAV de 360 044 bytes. Cada lenguaje pasó 22 casos de migración y 50 de comprobación de recursos. Ambos archivos cumplieron sus esquemas oficiales y el ejemplo TypeScript compiló en modo estricto. El siguiente paso es intercambiar un proyecto en dos partes entre JavaScript y Python en ambas direcciones.

`develop @ 14ccc0407b49cdb81e97d3dcc960d9e511363b1e` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404963276) · [API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

<a id="録音を参照する単体coreの移行条件"></a>
## Migración de Core con audio externo

Ambas bibliotecas instaladas informaron de un recurso sin verificar al migrar solo el archivo Core 5.4, con hash o sin él. La comprobación independiente del WAV conservó el original. El ejemplo sin recursos siguió la ruta existente. El próximo paso es permitir que el anfitrión aporte los archivos al migrar y detectar ausencias o cambios antes de la conversión.

`develop @ 3c6445e9da03143c8cea9a1ae4888589807fc9fe` · [Core](../../../OVERVIEW.es.md#edition-and-file-versions) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404326145)

<a id="単体coreの素材をidで照合する"></a>
## Cotejar un recurso de Core por ID

El SDK de desarrollo coteja los bytes recibidos con un recurso de Core por ID. Cada biblioteca pasó 50 casos de dos ediciones con ID duplicados, hash ausente, otra toma y límites de tamaño. Los dos esquemas publicados coincidieron en las 25 listas de recursos. Los ejemplos instalados verificaron el WAV de Daybreak y compiló el consumidor TypeScript en modo estricto. La edición de título pasó las cinco tareas de CI.

`develop @ 833dfd8eb3c7d11f80e50ffee27609716b738cb8` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46402454722) · [API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id)

<a id="曲名を変えたスコアから同じ録音を開く"></a>
## Abrir la misma grabación después de editar el título

JavaScript y Python produjeron archivos Core idénticos. Solo cambió el título. Se conservaron los bytes del original y del WAV. La URI relativa abrió el mismo WAV, y un segundo intento de guardar con el mismo nombre dejó intacto el archivo. La CI del ejemplo anterior detectó enlaces desactualizados en la referencia de API. Se regeneraron las entradas.

`develop @ 8fd9e43f373dbcec48792d5c36afe6cc2d39b7e6` · [Daybreak](../../../OVERVIEW.es.md#standalone-media)

<a id="単体coreと一緒に届いた録音を照合"></a>
## Verificar una grabación entregada con un archivo Core

Ambos SDK instalados distinguieron la grabación original de una toma alternativa de la misma longitud. También se comprobó la ausencia de hash o archivo y un ID desconocido. El ejemplo ilustrado usa la API de identidad existente. La próxima prueba comprobará que la URI y el hash sobreviven a una edición del archivo Core.

`develop @ 625956fcf29cc61c065a9acd1732c09e2151b6ff` · [Daybreak](../../../OVERVIEW.es.md#standalone-media)

<a id="インストール済みcliとスキーマの検証"></a>
## Pruebas de las CLI instaladas y de los esquemas

La lectura de eventos MIDI pasó las cinco tareas de CI en Windows, Ubuntu y macOS. Las pruebas de las CLI de Windows también pasaron con los mismos paquetes instalados. Agrupar los casos de recursos en un solo intérprete de Python conservó los 208 resultados en el mismo orden. El próximo caso comprobará el WAV entregado junto con un archivo Core independiente.

`develop @ e4658330ed65b43920336a0ce9428a32366ae484` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46398574228)

<a id="開発版sdkでmidiコントローラーレーンを表示"></a>
## Carriles de control MIDI en el SDK de desarrollo

Ambos SDK pasaron 50 casos de seis tipos de mensaje, intervalos semiabiertos, anticipaciones, bend y diagnósticos, además de los 30 casos anteriores de fonemas. El gráfico y los ejemplos muestran CC, presión y bend durante un re4. Los índices incluyen 390 entradas en TypeScript, 276 en JavaScript, 486 en Python, 89 en C++ y 37 en Rust.

Ambos paquetes instalados sin conexión reprodujeron los cuatro eventos ilustrados y el consumidor TypeScript compiló en modo estricto. Tras pasar 50 casos por lenguaje, el proceso local conjunto agotó tres minutos en las pruebas CLI existentes. Se repiten por separado.

`develop @ 9379a295d8c807719596e9e7e1d2d2ec633b5f4b` · [MIDI](../../../guides/es/score.md#midi-messages) · [API](../sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

<a id="クリップに記録されたmidiメッセージを読む"></a>
## Leer los mensajes MIDI escritos en un clip

Las cinco tareas de CI pasaron tras repetir macOS. Se verificaron cinco archivos y se creó la etiqueta local. La revisión automática bloqueó el envío a main y de la etiqueta hasta recibir autorización expresa para SDK 0.7.0.

Se verificaron 28 casos del esquema MIDI y siete ventanas previstas de la línea temporal con el ejemplo de la nota sostenida.

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698) · [JSON](../../../../sdk/fixtures/core-midi-event-window.json)

<a id="sdk-070-の配布検証"></a>
## Verificación de los paquetes del SDK 0.7.0

La primera ejecución de macOS alcanzó el límite de 15 minutos en los esquemas heredados. Pasaron las pruebas de distribución en Windows y Ubuntu y las dos pruebas nativas. Se reinició solo la tarea fallida.

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698)

<a id="2026-11-30sdk-070-音素区間の実装と資料"></a>
## 2026-11-30 Ventana de fonemas del SDK 0.7.0

Ambos lenguajes pasaron 30 casos compartidos. El ejemplo pasó el esquema publicado de Core 6.0.0. Las cuatro guías ilustradas y el índice incluyen 388 entradas TypeScript, 275 JavaScript, 484 Python, 89 C++ y 37 Rust. Siguen las pruebas de paquetes instalados en CI y el cotejo de las descargas.

`develop @ 424ae04079db5be92cd8473c80e972fffd5b4cc4` · [.github/workflows/sdk-distribution.yml](../../../../.github/workflows/sdk-distribution.yml) · [API](../sdk/API_REFERENCE.md#read-the-consonant-before-a-note)

<a id="2026-11-30sdk-060-正式公開"></a>
## 2026-11-30 Publicación del SDK 0.6.0

Los paquetes instalados pasaron los 16 casos de letra compartidos en Windows, macOS y Ubuntu. Pasaron las dos pruebas nativas. Una instalación sin conexión en Windows reprodujo el estribillo y compiló un consumidor TypeScript en modo estricto. Las cinco descargas públicas coincidieron byte por byte y en SHA-256 con los archivos verificados.

Commit publicado `0258b7f5c0b54965588183e8330a7696a8a4578c`

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278) · [SHA-256](../../../releases/receipts/SDK-0.6.0.json)

La siguiente propuesta es entregar a editores de canto eventos fonéticos escritos, con sus unidades, relojes y referencias.

<a id="2026-11-30sdk-060-歌唱ガイドと公開api"></a>
## 2026-11-30 Guía vocal y API pública del SDK 0.6.0

Se generó y cotejó el índice de símbolos públicos: 386 entradas TypeScript, 274 JavaScript, 482 Python, 89 C++ y 37 Rust. Las cuatro guías ilustran el estribillo, la selección y la letra. El ejemplo pasó el esquema publicado de Core 6.0.0. Siguen la verificación y la publicación.

<a id="2026-11-30sdk-060-歌詞区間の実装"></a>
## 2026-11-30 Implementación de la consulta de letra del SDK 0.6.0

Se añadió la consulta de letra en ambos lenguajes. Dieciséis casos comprobaron notas, grupos, límites, diagnósticos y conservación de la entrada. Siguen el índice, la guía de canto y las pruebas tras instalar.

<a id="2026-11-30litecoreの保存範囲とアプリでのsdkの呼び分け"></a>
## 2026-11-30 · Qué guardan Lite y Core y dónde se llama al SDK

Se añadieron la misma nota D4 sostenida en Lite y en Core y una comparación de estructura, tonalidad, escala, CC, presión, bend, voz y recursos. La guía indica dónde se guardan la producción y la colaboración. El diagrama distingue interfaz web, API HTTP propia, servidor Node.js o Python y vistas previas C++ o Rust locales.

Los botones de apoyo y contacto aparecen justo debajo del selector de idioma en las cuatro portadas. El diagrama JSON de Lite y Core se consulta en la página de visión general.

Los dos ejemplos pasaron la validación con sus esquemas publicados. TypeScript y Python devolvieron el mismo D4 en el estribillo (ticks 3840–7680). Se comprobaron los botones en cuatro lenguas, los límites del texto en 25 diagramas y los enlaces internos.

<a id="2026-11-30単体スコアと素材フォルダの保存例"></a>
## 2026-11-30 · Archivos Core con una carpeta de audio

Se revisaron el mapa general y el diagrama ZIP. Un ejemplo Core independiente referencia un WAV mediante una ruta relativa. Se verificaron ejemplos con los esquemas publicados de 5.3, 5.4 y 6.0 y se comprobó el SHA-256 del WAV de 6.0. Las figuras explican los usos. El apartado de compatibilidad recoge las referencias antiguas y los límites de migración del SDK.

<a id="2026-11-30日本語ガイドでのファイル名と用途の表記"></a>
## 2026-11-30　Nombres de archivos y contenido musical en japonés

Los botones japoneses indican formato y extensión. Las guías presentan OSTF Lite a partir de las progresiones de acordes, la melodía y las secciones. Los identificadores JSON y ejemplos conservan sus valores publicados.

<a id="2026-11-30規格全体の版とファイルに記録する番号の案内"></a>
## 2026-11-30　La edición y las versiones en los archivos de música

Las ilustraciones iniciales presentan tareas musicales y distinguen los cambios adoptados en 6.0 de las reglas heredadas de 5.4. Las cuatro guías incluyen una tabla de identificadores de Lite, Core y OSTFP y los pasos de migración. Los identificadores se cotejaron con los archivos JSON y manifiestos distribuidos.

<a id="2026-11-30作りたいアプリから選ぶsdk入門"></a>
## 2026-11-30　Elegir un SDK para una aplicación musical

El diagrama de selección del SDK recoge cuatro aplicaciones. En Windows, el lector de proyectos en C++ y el ejemplo de partituras en Rust devolvieron el mismo título y nombre de pista. Las guías de instalación y la referencia de API enlazan con los comandos y la salida esperada.

<a id="2026-11-30jsonプロジェクト構成と実行時の全体図"></a>
## 2026-11-30　Diagramas de JSON, proyectos y ejecución

Los cuatro README ofrecen botones para abrir documentos y ejemplos. Los diagramas muestran el JSON de Lite y Core, los miembros reales de dos proyectos OSTFP, la escucha y la confirmación de ediciones con Tools, la renderización DSP y operaciones por lenguaje del SDK 0.5.0. La partitura del proyecto 6.0 coincide byte a byte con el archivo independiente.

Se comprobaron las rutas JSON, los archivos del ZIP, las sumas SHA-256 y la referencia del dispositivo al grafo DSP en los ejemplos. Se verificó en el navegador que el texto cabe en los 16 diagramas y los 64 botones nuevos.

<a id="2026-11-30github-資料の多言語化"></a>
## 2026-11-30 · Documentación de GitHub en cuatro idiomas

El idioma elegido en el README se mantiene al abrir el mapa y su diagrama, las guías, la edición de lectura de la especificación y cada entrada de la API. Al cambiar de idioma se conserva el identificador de la API. Las cuatro ediciones comparten declaraciones y ejemplos. [Directorio](../README.md) · [Mapa](../../../OVERVIEW.es.md) · [Referencia de la API](../../../../sdk/reference/README.es.md)

Se añadieron comprobaciones de ejemplos, bloques de código, nombres públicos, enlaces y figuras. Las ediciones con traducción asistida enlazan al original. La actualización abarca la documentación del repositorio. Los archivos ya publicados de la especificación y del SDK conservan sus bytes. Los futuros cambios de API actualizarán las entradas correspondientes en cada idioma.

En 472 páginas de cuatro idiomas se verificaron 5.044 entradas de API (1.261 por idioma), 58.185 enlaces locales y 87 diagramas traducidos. Se renderizaron en el navegador 91 imágenes, incluidos los cuatro mapas de OSTF, y se comprobó que el texto cabe en los límites de cada imagen.

<a id="2026-11-30sdk-050-正式公開"></a>
## 2026-11-30 SDK 0.5.0 Publicado oficialmente

etiquetas `sdk-v0.5.0` El comité de emisión. `706fd8395183b200f1551cae15e13e27e636ff02`y Los test de distribución de Windows, Ubuntu y macOS y la previsión nativa de Ubuntu y macOS han logrado cinco empleos. En el paquete instalado de cada entorno distribuido, los 43 casos de juego, los 24 casos de posición de puntuación y los 13 casos de Lite pasaron en ambos idiomas. Además de la nueva introducción de Windows, los recortes tradicionales son cinco sonidos, el segundo consoante es cuatro sonidos, y los ejemplos publicados se confirman en JavaScript y Python, compilando el tipo público de TypeScript con configuraciones estrictas. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46349240209) · [Resultados y programas de reproducción.](../../../../examples/sdk/visit-note-window)

Los cinco archivos de GitHub Releases se obtuvieron a partir de la URL pública, y los archivos pre-distribuidos y el total de los bajos, la longitud y SHA-256 se unieron. Los manuales de la etiqueta en japonés y inglés, los gráficos de juego, los rasgos de muestra, los gráficos completos, el índice integral de API y el índice Python también coincidieron con los comités publicados en URL. La próxima vez, el software de la canción ordenará los requisitos para entregar las letras y notas almacenadas en las zonas especificadas de score. [Publicado el registro.](../../../releases/receipts/SDK-0.5.0.json) · [Descripción](../../../guides/es/score.md#visit-parts)

<a id="2026-11-30sdk-050-発行候補"></a>
## 2026-11-30 SDK 0.5.0 Candidato de emisión

El plan de juego limitado de Core 6.0.0 añadió ejemplos en los que cada parte de Visit cambiaba el juego fijo y el sonido de la pista. Mantener la señal de la búsqueda de orden de juego y verificar los mismos 43 casos en Título/JavaScript y Python, y los 24 casos de la búsqueda de posición de puntuación convencional. Si se necesita un juego externo y se queda una pista no especificada, se diagnostica, incluido Visit fuera de la gama. [Cambios en API](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [Caso común](../../../../sdk/fixtures/core-visit-note-window.json)

Desde la salida de SDK, el acompañamiento se detuvo durante la repetición y se produjo un gráfico en el que su melodía suena el otro take. 4 Modelo de uso de las lenguas, Guía de introducción y distribución. En relación con la declaración de API y los índices, se han verificado 42 páginas, 1.261 artículos, 7.902 enlaces internos, 10 gráficos musicales y 545 referencias en las páginas del manual de muestras 135. La definición de campo estándar es suficiente para la regla de parte existente de 6.0.0. A continuación, se realizará el examen de distribución de los candidatos. [Descripción y operación de ejemplos](../../../guides/es/score.md#visit-parts) · [La publicación de la nota](releases/SDK-0.5.0.md)

<a id="2026-11-30sdk-040-正式公開"></a>
## 2026-11-30 SDK 0.4.0 Publicado oficialmente

El comité de emisión. `e5d1349362e521b0b485b79b09baf6e4d7215999`El tag es `sdk-v0.4.0`y El test de distribución de Windows, Ubuntu y macOS y la verificación nativa de Ubuntu y macOS han sido exitosos. El test de distribución de macOS se terminó por primera vez en 15 minutos, y el mismo comité reemplazó el trabajo correspondiente. Con SDK instalado en ambos idiomas, 27 nuevos casos de búsqueda de orden de juego, 24 casos de búsqueda de posicionamiento de puntuación existente y 13 casos de búsqueda de Lite. Las referencias API de idiomas 42 han confirmado las referencias de 1.261 artículos, 7.899 enlaces internos y 9 dibujos que muestran comportamiento musical. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46344595467) · [Ejemplo de puntuación y ejemplo de lectura.](../../../../examples/sdk/visit-note-window)

Obtenemos 5 archivos de la URL pública y las distribuciones verificadas coincidieron con todos los bajos, longitud y SHA-256 . El gráfico completo, la página de explicación, el índice API y el índice Python también se han obtenido sin certificación y se han conformado con el contenido del comité de publicación. En la nueva introducción de Windows, los ejemplos publicados de JavaScript y Python producen cinco sonidos idénticos y pueden compilar el tipo público de TypeScript con configuraciones estrictas. La próxima vez, se añaden los casos en los que se mezclan el juego fijo y la pista sin sonido dentro del mismo Visit a ambos idiomas. [El registro de los archivos públicos.](../../../releases/receipts/SDK-0.4.0.json)

<a id="2026-11-30ostf全体図と仕様分野別api索引"></a>
## 2026-11-30 OSTF gráficos completos y especificaciones Indicadores de API

Un diagrama relaciona las hojas de acordes de Lite, el Score de Core para la interpretación, el proyecto OSTFP con sus recursos y las propuestas entre anfitriones y herramientas. Cada API indica su documento o contrato y las operaciones que cruzan áreas figuran en ambos índices. Los requisitos de conformidad siguen las definiciones publicadas. Clasificamos las 1.261 entradas de cinco lenguajes y verificamos 7.899 enlaces internos de 42 páginas de API, 11 destinos del diagrama general y 540 destinos de enlaces en 134 páginas de manuales y ejemplos. Comprobamos localmente el diagrama renderizado para la web. Se incluye en el paquete fuente del SDK 0.4.0. [Todo el mapa](../../../OVERVIEW.es.md) · [API Referencia](../../../../sdk/reference/README.es.md)

<a id="2026-11-30sdk-040-発行候補"></a>
## 2026-11-30 SDK 0.4.0 Candidato de emisión

Ex Comité `3d424fd`y Para los planes limitados fijables de Core 6.0.0, TipoScript/JavaScript `readCoreVisitNoteWindow` Y en Python. `read_core_visit_note_window`En ambos idiomas. `CoreVisitNote` y añadirlo. Se mantiene la API de Source Tick existente. Se repetieron 27 casos en total, se verificó el Visit Comp, la anécdota explícita, la sección de secuencia, el corte de las puertas, la máxima límite y el diagnóstico en ambos idiomas, y los 24 casos Core existentes también pasaron en ambos idiomas.[Escorpión](../../../../examples/sdk/visit-note-window/repeat.ostf) · [Contrato y parámetros.](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

El gráfico muestra dos melodías que salen de la misma posición de puntuación a partir del resultado de ejecución SDK. Actualizar los manuales de puntuación y ejecución de índices específicos, API específicos de idiomas, materiales de introducción, inglés y otros cuatro idiomas. Los estándares y las definiciones de todos los campos se mantienen en 6.0.0 para que sean suficientes con las reglas existentes de la nota de corte. La Declaración de C++ y Rust es el alcance de la previsión existente. El Comité de Candidatos para la Emisión se dirige al examen de distribución y descarga pública.

<a id="2026-11-30sdk-030のapiを音楽制作の目的から選ぶ"></a>
## 2026-11-30 Elegir API de SDK 0.3.0 para la producción de música

En el Índice de 5 idiomas se añade la API “Lo que quiero → llamado primero”. En el comienzo de cada elemento público se escribe el uso y los resultados obtenidos, y los miembros de argumento, valor de retorno y tipo se publican en un texto que puede ser buscado. En el C++, la zona de código sigue la zona que se utiliza para mostrar el espectro de código desde la función que abre el score.[El objetivo de la API.](../../../../sdk/reference/README.es.md)

La nota, la velocidad, el ritmo y el segundo antes de la división, el espacio de código, el cubo de expresión y la entrada y la salida de los DSP de la línea recta, y el diagrama de gama de Core y Lite también se publicaron en la operación correspondiente. En la división de notas, 20 tick en el mismo pitch, y en DSP, la salida de Python SDK confirma que el primer ejemplo +1 del canal izquierdo será −2 después de dos cuadros. El gráfico de ritmo es un ejemplo de cálculo que utiliza el ejemplo de verificación del reloj en C++. Los ocho cuadros fueron grabados en local.[Introducción y cálculo del gráfico.](../../../../tools/api_reference_music.py)

La comparación de reproducción con la Declaración Pública, las páginas 42 de 5 idiomas, los usos y resultados de 1.256 puntos, los gráficos y los enlaces de referencia mutua. No se han hecho cambios en el SDK, la reconstrucción de los distribuidores o las actualizaciones de las etiquetas publicadas. Al añadir la siguiente API, escribe el uso y los resultados, y el gráfico que describe el orden de reproducción y la ubicación de almacenamiento cuando vuelve a visitar la misma barra en Limited Visit, junto con el ejemplo de implementación correspondiente.

<a id="2026-11-30sdk-030-正式公開と図解リファレンスの検証"></a>
## 2026-11-30 SDK 0.3.0 Publicidad oficial y verificación de referencias

Commit publicado `34e9873cfacbd09ce21e701a5977a63fda7b70a5`Y el tag `sdk-v0.3.0`y Publicado la Declaración de TypeScript 381, la Exportación de JavaScript 272, el nombre público de Python 477 y la Declaración de Previsión C++ 89 (incluida la sobrecarga) y la Rust Previsión 37. En 42 páginas se analizaron 5.994 enlaces y 1.142 referencias SVG. La comparación de la regeneración con la declaración se realiza en tres ambientes de distribución CI. También se ha atribuido otra imagen y secciones a las funciones que incluyen la misma letra del tipo C++. [El lenguaje de referencias.](../../../../sdk/reference/README.es.md)

La distribución de Windows, Ubuntu y macOS y la verificación nativa de Ubuntu y macOS han logrado cinco puestos de trabajo. También Windows ha introducido la nueva npm y el círculo para la publicación, y ha publicado los ejemplos de introducción de TypeScript, JavaScript y Python, así como los 13 casos de 24 casos de Core y Lite en ambas implementaciones. El resultado de la reproducción del mapa de la zona es el mismo que el comité. C++17 y Rust 1.85.1 también se compilaron y ejecutaron. Los cinco archivos de GitHub Releases se han recuperado desde la URL pública y se han conformado con la longitud pre-distribución, SHA-256 y todos los bytes. [Los registros de verificación](../../../releases/receipts/SDK-0.3.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46335619232)

El siguiente paso es relacionar el orden de reproducción con Source Tick en un Score con Visit finitas sobre el mismo intervalo y un Comp por Visit. La norma es 6.0.0. El procesamiento avanzado de audio y la integración con motores externos continúan en el plan de cobertura.

<a id="2026-11-30sdk-030-発行候補と全公開apiの図解"></a>
## 2026-11-30 SDK 0.3.0 Candidato de publicación y diseño de API público completo

La búsqueda de un solo core se realiza en ambos idiomas y se verifica la frontera, el escopo, el empleo, el percusión, el error, etc. en 24 casos. En el índice API de 5 idiomas se han presentado declaraciones, ejemplos de uso y gráficos I/O. El comité de candidatos realizará la verificación de la distribución y, después de la publicación, se reunirá con las cosas públicas. [Diseño de referencias.](../../../../sdk/reference/README.es.md) · [El uso de ejemplo](../../../../examples/sdk/core-note-window)

<a id="2026-11-30sdk-020-正式公開と規格楽曲ライブラリ"></a>
## 2026-11-30 SDK 0.2.0 Publicación oficial y Biblioteca de Estándares y Música

Commit publicado `0b35ca83e6264ce060f213eda53320a97cf42434`Y el tag `sdk-v0.2.0`y El Windows, Ubuntu y macOS han verificado los paquetes de distribución y los esquemas en ambos idiomas y han logrado todos los cinco empleos de CI, incluyendo la previsión nativa de Ubuntu y macOS. La búsqueda de la zona Lite verifica 13 casos de entrada y las listas de capacidades en cada lengua. Introducir la nueva npm y la roda para Windows, una columna de pitch para el ejemplo de lectura. `[60, 67, 64]` Se ha confirmado la coherencia de los trabajos de reproducción. El texto estándar es 6.0.0.

En el ZIP de la fuente se incluyen las direcciones estándar, los dibujos, los 13 puntos originales de 5.4, el proyecto de puntuación de 6.0 y la fuente de audio audible de Daybreak. 5.4 de 13 puntos coincidió con el antiguo registro oficial de Git blob. Recupero todos los cinco archivos de la URL pública y comprobó la coherencia de bajos, longitud y SHA-256 con los archivos verificados. A continuación, se crean contratos de búsqueda intergénero y entradas comunes con varios track de Core y Take válidos. [Edición pública](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.2.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46331487998) · [El registro de los archivos públicos.](../../../releases/receipts/SDK-0.2.0.json)

<a id="2026-11-30正式規格デモ曲をリポジトリの入口に配置"></a>
## 2026-11-30 - Colocación de canciones normales y de demostración oficiales en la entrada del repositorio

Desde el top de 4 idiomas, 6.0.0 se puede avanzar directamente al texto, ZIP estándar oficial, lista de canciones y fuente de audio auditivo. 5.4 lo mismo que `docs/SPECIFICATION.md` En ella se publicó una versión de la lectura y los documentos heredados. El antiguo registro oficial. `examples/` Con un ZIP de distribución fija, 13 archivos. `examples/5.4/` Recogido como original. La antigua canción de demostración "A path into the chorus" se convierte en 6.0.0 en la ruta de transición de SDK y el proyecto Manifest 2.0.0 que incluye el mismo Score con un solo Score. `examples/6.0/` Recogido por ellos. En "Daybreak" se pueden comparar las diferencias entre la versión original y la edición parcial en dos WAVs. No hay cambios en los estándares y las funciones de SDK. [Guía de normas](SPECIFICATION.md) · [La canción de la manifestación](../examples/README.md)

Confirmar la total coincidencia entre la versión anterior de SHA-256 de 13 puntos y el largo de bytes, el single y el pacote de 6.0 en Windows. Leí los archivos de 6.0 2 canciones 4 en ambos Validator de TypeScript y Python y comprobó las referencias locales de 89 a 439 páginas. A continuación, verifique la distribución de los comités que incluyen esta configuración.

<a id="2026-11-30公開済み規格の出典リンクを配布検査で扱う"></a>
## 2026-11-30 Tratar los enlaces de origen de las normas publicadas por el test de distribución

El candidato del SDK 0.2.0 falló en la verificación de tres entornos al interpretar como archivo del ZIP la URL oficial citada en la especificación 6.0.0. Ahora se reconoce la URL oficial de esa edición y se siguen verificando las dependencias locales y los hashes del catálogo y los esquemas. No se publicarán los archivos del candidato que falló. La especificación, el SDK, los enlaces del manual y los diagramas no cambiaron.

<a id="2026-11-30区間検索の能力宣言"></a>
## 2026-11-30 Declaración de la capacidad de búsqueda interregional

Buscar el perfil de implementación. `lite-note-window` Me permitió que pudiera verlo. En ambos idiomas, las solicitudes para Lite requieren una confirmación de límites. `unknown`La petición de Core. `unsupported`y Esta diferencia se incluye en el examen de distribución. No se puede cambiar el gráfico que responde a las operaciones anteriores para mostrar los mismos resultados de búsqueda. Para la distribución de 0.2.0 se utilizan los comités que incluyen una declaración de capacidad.

<a id="2026-11-30sdk-020-配布候補"></a>
## 2026-11-30 SDK 0.2.0 candidato de distribución

Distribución de la versión 0.1.0 y la actualización de la guía `fd938ea` En el punto de partida, se implementó la búsqueda de zonas de la melodía Lite única en ambos idiomas. Heredará los límites de número, unidad y evento existentes de todas las canciones y verifica las entradas en el rango vacío. El número de datos está establecido en 5.4. `docs/OSTF_LITE.md` § 5–7, 6.0.0 D6-102 de este artículo. No hay cambios en los estándares y esquemas.

En Windows, se ha verificado la construcción de TypeScript, 13 casos cada en ambos idiomas (limite, sonido simultáneo, retención de entrada, rechazo, etc.). El piano roll y el código de reproducción que se dibuja a partir de los datos reales, los ejemplos de operaciones en cuatro idiomas, las referencias de ambos SDK y el nombre del paquete de los gráficos de introducción. Generó todos los índices de API y examinó las referencias de la página 87 de la muestra manual local. A continuación, el comité de candidatos realizará una verificación de distribución aislada de tres ambientes y recibirá las distribuciones exitosas publicadas en GitHub Releases. [El uso de ejemplo](../../../guides/es/score.md#note-window) · [La publicación de la nota](releases/SDK-0.2.0.md)

<a id="2026-11-30sdkのインストールとコード譜の実習"></a>
## 2026-11-30 Instalación de SDK y práctica de los códigos

Actualizado el guía de instalación de cuatro idiomas. La selección de los paquetes distribuidos y la confirmación de las versiones se muestran en el gráfico, y los códigos de 4 bar y los scripts de lectura se trasladan a cualquier práctica que trate de datos musicales. También se puede ver este curso de desarrollo por parte de la guía de desarrollo. [Guía de instalación](../../../guides/es/start.md) · [Ejercicios de código.](../../../guides/es/score.md#first-chart)

En el nuevo proyecto Node.js de Windows y en el entorno virtual Python, se introduce sin poner los scores o los escríptos de muestra, y ambos se descargan SDK `0.1.0` Confirmó que lo mostraron. Verificó los enlaces internos y ancaras de la página de guía y renderizó los 5 SVG actualizados.

<a id="2026-11-30配布版sdkの導入とai開発の図解実習"></a>
## 2026-11-30 Introducción de SDK distribuida y desarrollo de la AI

En cuatro idiomas, se añade una práctica de guiar desde la selección de archivos de GitHub Releases hasta la exhibición de los rastros de código Lite y una práctica de crear herramientas de aprendizaje con el mismo puntuación en el Código y el Código Claude. En los ejemplos de éxito de la implementación de SDK se publicó un resumen de la salida de ejecución, y en el desarrollo de la AI se publicó un mapa de procedimientos, una solicitud, una diferencia de referencia y las condiciones de conciliación. El antiguo guía de AI "preparado para la distribución" se ha publicado y se ha convertido en una línea de orientación a 0.1.0. Los otros 15 elementos de la finalidad se van desde el método de entrada, procesamiento y verificación a los gráficos de uso existentes y de implementación. [Instalación de la finalidad.](../../../guides/es/start.md) · [AI desarrollado](../../../guides/es/build.md) · [La fuente de la lectura.](../../../../examples/sdk/first-chart)

La verificación coincide con el registro de las manos de la rueda NPM y SHA-256 de la ronda oficial de Release. En los nuevos folletos, Node.js 24.19.0/npm 11.17.0 y Python 3.12.14 se introducen offline cada uno en el entorno virtual, y ambas versiones de SDK son 0.1.0. Las cuatro líneas de la copia original, la diferencia que hizo el último G de la copia en DM, el fracaso en las entradas incorrectas, la retención de los bajos de entrada, se confirmó con el ejemplo de la lectura de ambas lenguas y la diferencia de referencia. La fuerza que añade el final es la final. `[11520,15360) G`y No hay cambios en la distribución de la biblioteca.

Se han analizado 1278 enlaces locales (enlaces de 338) en 4 idiomas y las conexiones con los mapas de uso y implementación de cada 15 idiomas. También se ha superado el control de enlaces existentes del manual de distribución. El método de inicio de Codex es la ayuda local de CLI y el documento oficial, y el método de inicio de Claude Code se alinea con el documento oficial. No se mide la calidad de las sesiones de diálogo de ambos productos ni el código de producción. En el futuro, si publicamos la pantalla de operación de la máquina real, registramos la versión cliente, el idioma objeto y los ejemplos de operación confirmados.

<a id="2026-11-30図譜面音で追える6小節の制作実習"></a>
## 2026-11-30 Graba y puntuación de 6 bar de producción

Añade las prácticas de escucha a los manuales de 4 idiomas README y objetivo. En la canción de 6/8 "Daybreak" se puede compartir el código por Lite, pasar a Core 6.0.0, editar bares específicas y seguir el almacenamiento en OSTFP. Se ha realizado la visualización de código de JavaScript y la generación y descarga por Python en la versión distribuida de SDK 0.1.0. En otro caso fijo, se confirma que los eventos multiplicados de la Sesión Distribuida 0.7 se aceptan como uno y que los resultados de Daybreak de dos divisións coinciden con los 7116 bajos originales y SHA-256 . [La práctica](../../../guides/es/workshop.md) · [Introducción y código de procesamiento.](../../../../examples/sdk/workshop)

Reparación de la transferencia, separación y deficiencia por sonido artificial y, el software de sonido transmite el sonido para cambiar las configuraciones de pitch, duplicidad, resonancia, sonido infantil y respiración. El nuevo WAV 10 puntos, el original y la OSTFP después de la redacción, los tres puntos de reproducción dibujados a partir de los datos reales coinciden en unidades de byte. 2 take de la banda acompañada coincide con un PCM fuera del rango especificado, y la diferencia entre las canciones es sólo la nota de base de la 4 bar. La falta de 40 ms coincidió con el sonido original en el ciclo de 40 frame requerido por la parte superior, mientras que el sonido 2 take coincidió con el inicio del 1020 frame.

En la versión distribuida de ambos idiomas, Validator muestra el paquete con el original, el editor y los lyrics y el resultado. También se han superado los esquemas de Lite 1.0/Core 6.0, 962 referencias locales de 4 idiomas y 20 páginas (230 enlaces de ahorro) y los controles de enlaces existentes del manual de distribución. A continuación, cuando se añaden ejemplos que utilizan un juego real o un producto de canción, los activos autorizados, las versiones del motor, el audio original y los resultados de procesamiento. La calidad separada de la composición de la AI y los instrumentos reales, la precisión de la sincronización de la canción natural y las redes reales están fuera del objeto de medición de este material de enseñanza.

<a id="2026-11-30制作例と単機能の組み込み手順を図で対応付けた"></a>
## 2026-11-30 El modelo de producción y el procedimiento de integración de las funciones únicas se han resuelto en gráficos.

De README, tres personas crean los mismos 4 bares y avanzan en el procedimiento de implementación de cada capítulo. Se han añadido 15 ejemplos de producción para la entrada, el procesamiento, la salida o el gráfico de la división. En Japón, Inglés, Español y Simplificado, cada lengua china incluyó el SVG, y los cinco controles de la canción mostraron puntos para escuchar por separado.[Introducción y entrega de canciones del SDK.](../../../guides/es/score.md) · [Exemplos de improvisación automática.](../../../guides/es/sessions.md#adlib) · [El tiempo de escucha.](../../../guides/es/audio.md#warp)

Declaración de capacidad de conversión de Lite en la versión distribuida SDK 0.1.0, 4 bar de armonía, pronunciación vocal de 3 sonidos y pitch, hora de inicio (2500/3125/3750 ms), autorizador de sesión, y la salida de DSP. En el bar de G, cinco sonidos se acercaron dentro de la frontera, y cuando cambiaron a F, los candidatos volvieron vacíos como fuera del objeto. También se han realizado pruebas de esquema para Validator y Lite Core Audio Model. En las páginas 16 de cuatro idiomas, se han verificado 666 referencias locales y 90 enlaces, y se han dibujado 60 gráficos de ejecución.

Generar un WAV de 48 kHz y 440 Hz sintético para conectar todos los bajos. El número de cuadros es de 24000 y 36000, y la intersección de cero en dirección correcta es de 220 y 330 veces. Cada uno de los 12.000 cuadros de la primera y última parte coincidió. Los gráficos se crean a partir de 5 ms de RMS para ambos archivos.[Exemplos de WAV](../../../../examples/sdk/anchored_sustain.py)

Este resultado de audiencia es un ejemplo de un solo sonido con un ciclo conocido, y la calidad de la actuación o la canción no se mide. La próxima vez que añade un ejemplo de motor real, el activo objeto, la versión del motor, la zona de cambio y la fuente de sonido comparada se registrarán.

<a id="2026-11-304言語の目的別マニュアルと単機能の実装例"></a>
## 2026-11-30 Manual específico de cuatro idiomas y ejemplos de implementación de funciones únicas

Se puede leer en GitHub con tres manuales: inglés, japonés, español y chino. Si cambiamos el lenguaje de cada capítulo, vamos al mismo tema. En 15 gráficos, le presentó la letra, la progresión de la corda y la canción, la colaboración, la sesión distribuida, la creación de la cloud DAW y la AI, y le explicó las herramientas sonoras de un solo funcionamiento.[Espectáculos y canciones.](../../../guides/es/score.md) · [La colaboración y el](../../../guides/es/sessions.md) · [Editar la voz](../../../guides/es/audio.md)

En la versión distribuida de SDK 0.1.0, el 4 y sonido de Lite se distribuyó en ambos idiomas y se combinó con los ejemplos de lyrics y nota de respuesta, autorizadores de sesión y salida de Gayne Daley. Testado los resultados y las sesiones en Validator de ambos idiomas. Los nuevos muestras de Lite y Core y los cinco fragmentos JSON del Audi Model se han combinado con cada esquema. En el análisis de enlaces, se verificaron los referencias de 74 de los documentos y 283 de los dibujos y la navegación se crearon y se crearon SVG.[4 bares pequeños.](../../../../examples/sdk/four-bars.ostfl) · [3 Sonidos de la madre](../../../../examples/sdk/three-vowels.ostf)

A continuación, cuando se integra el motor real, para este ejemplo de diseño se registran I/O, mantenimiento fuera de la zona objeto y los resultados de audiencia junto con la versión del motor. El rango de verificación de esta vez es el documento y los ejemplos SDK, la naturaleza de la canción, la precisión de la separación del sistema y la sincronización a través de la red no se miden.

<a id="2026-11-30ostf-600-と汎用sdk-010を正式発行"></a>
## 2026-11-30 OSTF 6.0.0 y SDK multiplicado 0.1.0 oficialmente lanzado

Título independiente de SDK. `ostf-v6.0.0`、`sdk-v0.1.0` Los dos se han comprobado y los dos se han comprobado. `d64393976ac76e5874f2ac4789f5e077de8994b3` Se conectó a ella. La última verificación de npm, wheel y ZIP fuente se ha distribuido. El ZIP estándar, en conjunto con el catálogo de los mismos registros de auditoría y todos los 52 archivos, se ha empaquetado, reemplazado y revisado.

Obtuvo todos los 5 archivos de la URL pública de GitHub Releases sin autenticación y se conformó con el SHA-256 de todos los bajos. Identificación de cada archivo. `STATUS.json` y `publication.githubRelease` que se conserva. No se han hecho cambios ni reconstrucciones en el código SDK. Los siguientes desarrollos incluyen la ampliación de la previsión de C++ y Rust, el DSP adicional, la edición de audio avanzada y la coordinación de los motores externos. La inscripción en el npm y PyPI es un proyecto diferente. [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

<a id="2026-11-30ostf-60とsdk-010の発行準備完了"></a>
## 2026-11-30 OSTF 6.0 y SDK 0.1.0 están listos para la emisión

El comité de emisión. `d64393976ac76e5874f2ac4789f5e077de8994b3` En Windows Server 2022, Ubuntu 24.04 y macOS 15, se introdujo el npm y la rueda aislados, y logró la declaración de capacidad de SDK, CLI, prueba de conformidad y el archivo distribuido. El C++ y el Rust también se han probado en Ubuntu y MacOS. [3 Exámenes de distribución del medio ambiente y 2 Exámenes nativos del medio ambiente](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

Los dos ZIP de la misma comisión coincidieron en unidades de byte. Se han combinado 291 archivos de CRC y 290 hashes en el catálogo de Windows y se han recuperado 89 archivos de 5.4 fijos. El manual y los muestras han confirmado 61 de los 226 puntos de referencia. Nombre y longitud de los npm locales, ruedas y ZIP fuente SHA-256[Los registros de verificación](../../../../STATUS.json)y `releasePreparation` Y está.

La emisión oficial espera las instrucciones del propietario. El procesamiento adicional de DSP, la ampliación de las operaciones de C++ y Rust y la interacción entre los productos reales de OSTF Tools se seguirán como un desarrollo futuro.

<a id="発行準備対象のsdk-010と公開api索引"></a>
## SDK 0.1.0 y el índice de API público.

La versión distribuida de la SDK fue 0.1.0 y se preparó un ejemplo de introducción y una historia de cambios que corresponda a la versión.[Indicadores de API](../sdk/PUBLIC_API_INDEX.md)Se conectan a 376 declaraciones públicas de TypeScript, 1 adición de SQLite y 473 nombres públicos de Python. El test de distribución se combina con la fuente de índice. Si se descuida el pin de producción externo en el documento de producción, el pin de producción de contexto válido se combina con el documento real interno.

El RC5[3 Exámenes de separación del medio ambiente.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313275334)Se ha logrado. En Windows 0.1.0, 76 pruebas de TypeScript, 66 pruebas de Python, 18 esquemas y ambos pruebas de CLI, 61 materiales y 226 referencias han sido conectados con éxito. El nombre y la declaración que se han revisado también coinciden. Tras el cambio de Validator[Examen de distribución RC5](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313873041)También ha logrado. Los ficheros de distribución exactos de 0.1.0 y las pruebas en un entorno limpio se registran en el siguiente trabajo.

<a id="validatorで入れ子の生成スナップショットと再現性グラフを検査"></a>
## Validator para comprobar las imágenes de reproducción y los gráficos de reproducción de las entradas.

Se añadió la lectura y el análisis de contexto de la OSTFP que especificó las versiones en ambos idiomas. Abre la OSTFP interna en un límite superior independiente, comparando con el estado musical de los padres. Ambos Validator identifican automáticamente los nuevos formatos y examina las referencias de la afirmación, observación, recursos y procesamiento de reproductividad 1.1.0.[El fuego y el regreso.](../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

En Windows, los test de compatibilidad de ambos SDK, incluyendo el edificio de TypeScript y 18 esquemas, han sido exitosos. La finalidad normal de ZIP es 0. Los ejemplos de almacenamiento de otro puntuación en el interior y la actualización del diagrama de todos los miembros, y las observaciones que indican que no existe, ambos CLI y el mismo documento JSON Pointer devuelven el valor final 1. De nuevo se reanuda la entrada de ZIP. A continuación, el material que será objeto de emisión y la instalación aislada de los distribuidores SDK especificados.

<a id="分散生成再現性の全構造を持つ60文書"></a>
## Documento 6.0 con toda la estructura de distribución, generación y reproductividad

En el D6-103 se adoptaron tres versiones de los documentos anexos. Se limitará a los puntos permitidos para la diferencia con el esquema original 5.4 y se aceptará un documento de sesión preparado ligero y de prueba. A las entradas generales de ambos SDK se añadió la conexión de versiones, autorizadores y ID activo, y la verificación de la conexión de recursos.[Un ejemplo independiente.](../../../../examples/sdk/full_companions.py)

En Windows, la construcción de TypeScript y 76 pruebas, 66 pruebas de Python, compilación de todos los 18 esquemas, 59 materiales y 158 referencias, ambos pruebas de compatibilidad con el layout público por SDK, 19 series y 89 original de pruebas, y la versión de catálogo antiguo 6 re-codificación. Se han confirmado los recursos de snapshots compartidos en el nuevo ZIP, eventos de sesiones, mantenimiento de puntuaciones, autorizaciones y identidad de objeto y pin. El SDK es el RC5. A continuación, el candidato Validator verá la ruta en la que se trata de una combinación de nuevos roles y la verificación de distribución en la instalación aislada.

<a id="未知の補足文書と必須指定の保持"></a>
## Documentación no identificada y documentación obligatoria.

La descarga general de Manifest y SDK RC4 de la versión 6 del catálogo de distribución permitió el tratamiento de los documentos complementarios y metadatos de terceros. En Windows, ambos SDK eliminaron la binaria de los documentos arbitrarios y obligatorios y mantienen el ZIP original y la especificación obligatoria. No coincidencia con el conocido Lite texto, se negó a introducir la serie reservada en otro papel, editar la canción fuera del alcance de respuesta. 15 compilaciones de esquemas, la versión 5 de los distribuidores existentes, 59 materiales y 157 referencias se reanudaron.[Reglas de los documentos adicionales.](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

El RC3[Distribución separada](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46310922639)Se ha logrado. A continuación, se elaborará una forma de vincular toda la estructura de la sesión de generación, reproductividad y distribución de 5.4 a un nuevo proyecto 6.0.

<a id="自作のscoreからostfpを作成する"></a>
## Crear OSTFP a partir de su propio resultado.

SDK para RC3 `packageScore` / `package_score` Se añadió. Crea Manifest con el ID y el título especificado por el anfitrión, almacena los bajos originales de la puntuación y devuelve los resultados revisados por ZIP. Responde a las fiestas 5.4 y 6.0.[Escorpión vacío](../../../../examples/sdk/empty-score.ostf)y[Procedimiento de conservación de ambas lenguas.](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)Se añadió.

El examen de conformidad de los candidatos que utilizan Windows TypeScript Build 76 y Python 66 fue un éxito. El ZIP SHA-256 es un lenguaje independiente que tiene un puntual vacío. `7dd0fd71d0b0886488029a96f16b497da52f9ce799e799065e6f2f1e0971ea3f`Es el caso fijo 02. `2943310fbecb362774c5056f636c049cfb4a4ce9a98f3389f116d8d4a73acbd7` y se acordó. ID del proyecto. `p1`El título es “Traducción”. A continuación se verifica la introducción de RC3 aislada y la herencia de documentos que pueden ser utilizados activamente en 5.4.

<a id="継承時計拡張読込規則の採用"></a>
## El reloj, el reloj y las reglas de la extensión.

6.0 A este artículo se añadió el ámbito de aplicación y los ejemplos específicos de D6-102, 104-107, 110 y 111. Se puede leer el código original de 19 series, el tiempo determinado por el número decimal del texto original, el tratamiento de la expansión desconocida, la capacidad de operación, el mantenimiento de los bajos completos y el paso de unicode 15.0.0, independientemente de ambos SDK. También se ha añadido el examen de contratación antes de la publicación, que se encuentra en contacto con el registro de lectura mecánica.[6.0 El texto](../spec/6.0/SPECIFICATION.md#継承と適合性の判断)

Se compiló 15 esquemas en Windows y se examinó la configuración de distribución, incluyendo seis roles en ambos SDK y la transición de la versión anterior, 59 documentos y 156 referencias. El SDK RC2[3 Introducción de la separación del medio ambiente y ambos ensayos nativos](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46309115867)Los cinco trabajos han logrado. A continuación, se clasifican los procedimientos para comenzar a escribir un nuevo proyecto y las condiciones para utilizar los documentos en la actividad 5.4 en 6.0.

<a id="音声モデルの相互検査を配布環境で再現する"></a>
## Reproducir el examen mutuo de los modelos sonoros en un entorno distribuido

TypeScript permite que todos los casos generados sean transferidos a un solo proceso de Python. En ambos SDK se comparan los resultados de la lectura, el bit completo del activo, el código de diagnóstico y el documento JSON Pointer y el número de procesamientos. En Windows, se realizó un examen específico, que incluía los candidatos y los proyectos iniciales, y dos pruebas de diagnóstico, retención de render y retención de entrada de STFT por ambos CLI. A continuación, veremos los resultados del entorno de distribución de RC2 y el registro de evaluación de 6.0.

<a id="固定版と60を共通の入口から開く"></a>
## Se abre la versión fija y la versión 6.0 desde una entrada común.

TypeScript `0.1.0-rc.2` y Python `0.1.0rc2` en `openProject` / `open_project` Se añadió. Identificar los puntos únicos y los OSTFP en byte, aplicando el procesamiento de descarga y los límites superiores que coinciden con la declaración de entrada. El original se puede obtener con un trabajo completo. Se incluyen Core 5.4.0, 6.0.0 y Manifest 1.4.0 y 2.0.0. El proyecto inicial se abre en una entrada especial.[Exemplos de uso de ambas lenguas](../sdk/DEVELOPER_GUIDE.ja.md)

En Windows se han realizado 75 pruebas de fuente y 65 pruebas de Python. También se han registrado 89 archivos originales. El RC1[Versión distribuida de la fuente.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46307709069)En Ubuntu, la reproducción ZIP de fuente, la introducción de Windows y Ubuntu, ambos ensayos nativos fueron exitosos. En macOS, el subproceso de Python del modelo sonoro se ha desactivado en 30 segundos. A continuación, resumir el inicio del mismo vector de prueba para combinar la introducción de RC2 aislada y el alcance de adopción de este texto estándar.

<a id="正確なコミットから規格sdk資料をまとめるソース配布"></a>
## Distribución de fuentes para recopilar los datos SDK y los estándares de comisión exacta.

`python tools/package_source.py --edition` Lea los bajos almacenados en Git y graba las versiones estándar y las versiones SDK. Los índices y los semillas de verificación se generan dentro del ZIP distribuido. Recibe normas, SDK, herramientas, todas las muestras, exámenes, licencias y registros de progreso juntos.[uso después de obtener.](SCHEMA_AND_DOCUMENTATION.md#offline-field-reference)

Compromiso en Windows `4408634` El ZIP de los 285 archivos generados dos veces fue totalmente coherente. tamaño 8,016,664 bits, SHA-256 y `52022a9bacd434a3d2e1d99fdb93fb4777fc4b152fcecfdaea52ae3a4b8f1063`y En el momento de la implementación, se combinaron los archivos de verificación con 5.4 original 89 y se confirmaron 156 referencias locales de 59 muestras manuales y explicadas. Esta prueba de reproducción se ha añadido a la distribución CI de Ubuntu. Candidatos de SDK distribuidos[3 El uso de la izolación ambiental.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306323780)y[Versión de referencia del CI.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306927106)Es un éxito. A continuación, unir el registro de evaluación de los estándares y el rango de contratación para comprobar los procedimientos de uso de un solo Score y OSTFP en ambos SDKs.

<a id="60のオフライン項目リファレンス"></a>
## 6.0 Referencia de artículos offline

En la versión 5 del catálogo de distribución, se añadió un índice HTML y una serie de páginas generadas a partir de los esquemas de 15 que coinciden. Puedes leer el JSON Pointer, la limitación, el esquema sub, la división de condiciones y los puntos de referencia de cada elemento. Los documentos de la versión 5.4 también pueden ser consultados en el ZIP. El día en inglés.[Proceso de creación](SCHEMA_AND_DOCUMENTATION.md#offline-field-reference)Puedes crear el mismo material.

En Windows, se analizó HTML de forma independiente, con 16 páginas, 4.222 definiciones y artículos, y 5.394 enlaces. La compilación de 15 esquemas, la descarga de las últimas versiones de catálogo 4 y el examen de adecuación de la versión candidata de TypeScript y Python han sido exitosos. Se detectó una desigualdad en cada prueba de cambios en la falta de página, el cambio de byte y el re-calculado de hash. El examen CLI de RC1, que se introdujo en Windows, también se completó en ambos idiomas. A continuación, el resultado del entorno de distribución real y la gama de aplicaciones para los implementadores.

<a id="windowsの配布cliが報告するファイルの照合"></a>
## Windows distribuye los archivos informados por CLI

Distribución de candidatos.[CI 46305443007](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46305443007)El test de distribución de Ubuntu y MacOS y el test de C++ y Rust han sido exitosos. En Windows se introdujo el npm y la rueda, y el contenido de salida de Lite, SHA-256 y el tipo de medios coincidieron. Python y Node se llaman directorios temporales. `~` y `%7E` Por ello, la comparación de las letras de URI ha fallado.

En la revisión de introducción, devolver URI a los pases locales y comparar el vacío en la salida, la tida,`#`、`%` Además, añadió el caso de regreso. En Windows se ha restaurado el mismo nombre de archivo de la etiqueta de 3 ruedas. La comparación de los identificadores de contenido se refiere a todos los elementos como siempre. La prueba de nuevo del árbol de trabajo local limpio se interrumpió con el permiso de lectura de los materiales de desarrollo. Después de la modificación, concluye el examen de distribución de Windows y establezca una referencia de artículos 6.0 que se puede leer en línea.

<a id="汎用sdkの初回配布候補-010-rc1"></a>
## Candidato de distribución inicial de SDK multiplicado 0.1.0-rc.1

El TypeScript `0.1.0-rc.1`La distribución de datos de Python. `0.1.0rc1` Avanzó por adelante. El nombre del módulo, el nombre de CLI y la API pública se mantienen. La descripción de npm y wheel describió los procedimientos de instalación local, obtención de declaraciones de capacidad y verificación de puntuación única. El npm ha registrado la obtención de compiladores fija y el hash de la integridad en los archivos de bloqueo.[TypeScript](../sdk/typescript/README.md)y[Python](../sdk/python/README.md)

Windows Building, todos los 74 testes de TypeScript, todos los 64 testes de Python y 19 series de registros logrados. En ambos casos, se han encontrado cinco versiones de SDK y la misma versión de SDK. El examen de distribución de separación local logró la nueva instalación y versión de npm y ruedas, alcanzando un máximo de 180 segundos en el examen de CLI. La distribución de los estándares previos.[46303808089](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46303808089)y logró. A continuación, el candidato SDK se refiere a Windows, Ubuntu y macOS desde un comité limpio y se registra la gama de respuesta y el identificador de cada resultado.

<a id="配布目録から読める規格本文"></a>
## Es un texto que se puede leer desde el catálogo de distribución.

La versión de la catedral 4. `specificationEntryPoint` En la versión de documentos 6.0, prioridades de herencia, 19 series de originales, límites de transferencia, conservación y ejecución. El esquema original y el capítulo estándar pueden ser recuperados desde el ZIP original 5.4 de la misma paquete. Los documentos de verificación y conversión y cualquier proyecto de OSTF Tools también se incluyeron en la configuración offline. Abre la misma entrada en lengua japonesa y en inglés.[La versión preparatoria de este artículo.](../spec/6.0/SPECIFICATION.md)

Compiló 15 esquemas en Windows y confirmó que todos los enlaces de Markdown de este artículo se resolveron dentro de la configuración, 19 series de pases originales están en el registro fijo, rechazó el intercambio de entradas, traspaso y recuperación en ambos SDK. La versión 3 también se ha revisado. El certificado de distribución de la versión de la identificación.[CI 46303176593](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46303176593)y logró. El siguiente proyecto se llevará a cabo con la versión inicial del candidato SDK, el objeto de ejecución y los procedimientos de uso que se incorporan al paquete de distribución, y se verificará con la instalación de separación.

<a id="d6-101で60の文書版とスキーマ識別子を採用"></a>
## D6-101 adopta la versión de documento 6.0 y el identificador de esquema

Core `6.0.0` y Manifest `2.0.0` La unión, la versión de seis roles acompañados y los 10 nuevos esquemas URI han sido determinados por el lado estándar. En el caso de que se lea y escriba la versión, no hay necesidad de reescribir los datos asociados con la contratación. 5.4 y los proyectos iniciales se aplican cada una de las versiones tradicionales.[Decisión de normas.](../spec/6.0/DECISIONS.md#5-d6-101--60-のネイティブ識別子)y[La versión de la máquina.](../../../../registry/native-migration-draft-1.json)

En Windows, comparamos los catálogos de distribución antes de la contratación y todos los registros de esquemas 15 y licencias 1 coincidieron. En ambos casos, se realizaron 15 placas de esquema. Se han heredado 19 series de exámenes, 18 esquemas y 65 referencias exteriores del proyecto, y los dos exámenes de la versión candidata de la SDK han sido exitosos. Los exámenes incluyen el OSTFP que utiliza seis roles simultáneamente, la proyección a 5.4, la recuperación del ZIP original y el rechazo de los catálogos que han modificado la versión de los documentos anexos adoptados. Vamos primero.[DSP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301752100)y[Cinco ofertas de SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46302412589)La distribución también ha logrado. A continuación, se puede encontrar las diferencias entre los estándares de la serie 5.4 19 y 6.0 desde la entrada de la distribución que se puede leer en línea.

<a id="利用先から照会できるsdkの操作と制限"></a>
## Se puede usar y limitar el SDK.

En ambos los perfiles de implementación de SDK, se puede ver como ofertas separadas la conversión de un solo Lite, la obtención de la línea de Tick de la Expresión, la sugerencia de velocidad de nota, el rendimiento directo de DSP portátil y la creación de observaciones comparativas de OSTFP fijo. Los anfitriones, además de la serie, la versión y la operación, pueden leer los límites de cada reclamación. En la versión de la fuente de Windows, ambas declaraciones coincidieron con un esquema fijo y cinco ofertas y todas las declaraciones de dependencia.[Lista de operaciones](../sdk/API_REFERENCE.md#describe-this-implementation)

La construcción de TypeScript con todos los 74 pruebas, los 64 pruebas de Python y las 19 series de pruebas de registros heredados han sido exitosos. La declaración de conformidad después de la instalación de aislamiento también se añadió a la revisión de distribución. En este momento, no se han obtenido nuevos resultados de la revisión de distribución. El siguiente proyecto combinará la combinación de las versiones de Core Manifest y los documentos anexos con el texto normativo, el registro y la generación de esquemas para determinar los identificadores que pueden ser determinados antes de su publicación.

<a id="portable-dspのゲインと整数遅延から音声を出力"></a>
## Portable DSP genes y retraso total de audio.

A los tres cadenas de 48 kHz estero, se aplicó el doble del reverso de genes y el retraso de dos cadenas. Los cinco cadros de Tel incorporados en la versión fija y la versión trasladada de los candidatos coincidieron con el trabajo esperado. El subnormal es nulo y el subnormal es positivo. En el caso de la entrada no limitada y en el sobreflujo de subida, se reportó un canal de marco fallido y sólo se devolvió el marco terminado antes. El caso de la Resolución 04 fue rechazado como fuera del alcance de respuesta.[gráficos de entrada](../../../../examples/sdk/serial-delay.dsp.json)y[Condiciones de los dos SDK.](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

Creación de TypeScript en Windows, todos los 74 exámenes, todos los 64 exámenes de Python, la combinación de materiales fiables y registros de contratos, y el examen de esquemas fiables de DSP de muestras. Hay una ruta de ejecución limitada a todos los contratos de la versión fija 17. La compatibilidad de todo el módulo, la mezcla de Production, los instrumentos y otros nodos DSP se verifican por separado. A continuación, asegúrese de que las operaciones y limitaciones medidas se pueden leer en el Implementation Profile de SDK. La distribución de los proyectos de observación de la CI ha logrado éxito.[Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301049029)

<a id="保存結果の比較から新規observationを作成"></a>
## Crea una nueva observación de la comparación de los resultados de almacenamiento

En el caso fijo 09, se midió en TypeScript y Python que los activos de 25 bits se mantienen como se declaró, que no coinciden con los 36 bits de la referencia y que ambos valores JSON eran iguales. La nueva Observación registró los horarios de ejecución, los observadores, el entorno y la identidad comparada del activo y los valores falsos. La comparación, que bajó el límite de 61 bytes a 60, fue rechazada por ambos SDK. Tres de las primeras que se registraron. `not-run` La salida de ambas muestras, que se mantienen y se añaden un resultado de ejecución, pasó a un esquema fijo.[Tipos de Node / TypeScript](../../../../examples/sdk/observe_equality.mjs)y[Exemplos de Python](../../../../examples/sdk/observe_equality.py)

En Windows se han realizado 73 pruebas de TipoScript y 63 pruebas de Python. En el contrato de SDK 5.4 se realizó una implementación parcial de 16 operaciones. A continuación, en el PRIMITIVO compatible con el DSP Portable, introduzca un relojo de relojes y muestras claras para calcular la salida de voz real. Las comparaciones condicionadas y la reexecución de los procesos de producción permanecen. La interpretación de la expresión anterior también ha logrado éxito.[Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46300401463)

<a id="expressionのノート提案と競合を実行レポートに記録"></a>
## Notas de la expresión Propuestas y resultados en el informe de la competencia

En las versiones fijas 03 y 6.0, la propuesta de velocidad de la nota inicial permitida por el anfitrión fue de 60, y los valores almacenados fueron de 80. En el mismo nivel, los valores son diferentes por dos rayos. `priority-tie` Ambos los números no fueron devueltos y los números no fueron devueltos. En 14 casos de derivados comunes, se han confirmado las prioridades de la línea obligatoria, el promedio de peso, el círculo de pares, el clan, el Clip de propiedad y la posición de pronunciación.[Entrada del examen](../../../../sdk/fixtures/expression-velocity.json)

En Windows, la construcción de TypeScript con todos los 72 exámenes, los 62 exámenes de Python, los documentos fiables y los registros de contratos han sido un éxito. De los 17 contratos, 15 operaciones están parcialmente implementadas. A continuación, se mide de hecho la coherencia de bajos de los resultados de reproducción almacenada y se crea un registro de observación. Se mantiene el rendering real de la DSP Portable, el reloj de juego de Express y otros destinos. La distribución de los cálculos de Len previo CI fue exitosa.[Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46299582278)

<a id="固定版と候補版のmusical-expressionレーンを計算"></a>
## Calcular las versiones fiestas y candidatas de la versión musical de la expresión

En el caso fijo 03 y la versión de la candidatura, se calcularon los siete casos de Source Tick en ambos SDK. En las líneas lineales, 15, 360 0.5, 46,080 0.825 y 61,440 no tienen valor. El tren de etapa se mantuvo en 0.5 hasta el final. También se detectó un vocabulario desconocido, un límite inferior que contradice con el vocabulario de reserva, la repetición horaria y el exceso del campo de valor de los puntos posteriores. La velocidad de los resultados es de 80. En Windows se han realizado 71 pruebas de TipoScript, 61 pruebas de Python, 19 series de archivos fiables y 89 pruebas de índice.[Entrada común.](../../../../sdk/fixtures/expression-source-lanes.json)

A continuación, pida una sugerencia para la nota utilizando la pertenencia de la nota de caso fijo 03, la posición de pronunciación, la prioridad de múltiples rutas y el mapa numérico. La distribución de los proyectos de creación de sugerencias previas CI ha logrado con éxito en Ubuntu y macOS. En la ejecución pasada de Source Tick, los trabajos de distribución de macOS han fallado y las pruebas de distribución se han realizado con éxito en el proceso posterior del reloj de voz, el registro de contratos y la creación de propuestas.[Propuesta de CI.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46298442609)y[Ejecución del pasado.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

<a id="閉じた音楽スナップショットから編集提案を作成"></a>
## Crear una propuesta de edición de snapshots musicales cerrados

En ambos SDK, se creó una propuesta de 747 bits que cambió el nombre de la canción y la revisión sólo desde el caso fijo 08. El SHA-256 es el `349cdf46b53eeea51122260a04f05f19b9ab2174678b696e894b5b906a346ce1` De acuerdo, el destinatario pudo reconstruir la propuesta de los dos catálogos y los activos conservados y confirmar la gama de cambios en los documentos. Se rechazó el cambio de nombre de la canción protegida, el cambio no declarado y el mensaje de un bito mayor que el límite superior. En el caso de añadir y eliminar los activos de texto en la lyrics, las declaraciones de los activos y las referencias del lado del documento se combinaron con ambos SDK.[El uso y el envío.](../sdk/DEVELOPER_GUIDE.ja.md#編集前後のスナップショットから提案を作る)

En Windows se han realizado 70 pruebas de TypeScript y 60 pruebas de Python. La receta de la variedad de activos es un trabajo. 14 de los 17 contratos han sido parcialmente implementados, y 3 operaciones de interpretación de la expresión, renderización por DSP portátil y creación de documentos de observación no han sido implementadas. A continuación, se utilizan las reglas del vocabulario, la interpretación de la línea del caso fijo 03 para tratar los valores realmente calculados y las pruebas de la competencia. La distribución de las relojes sonoras que se inició fue un éxito.[Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46297334499)

<a id="17のsdk契約と公開apiの対応を照合"></a>
## 17 de acuerdo con el contrato SDK y la API pública.

La lectura de la gama de activos, los catálogos, los fragmentos, la preparación de las transacciones, la verificación, la destrucción y la recepción de empleos de producción se han conformado con el API público y los exámenes de ejecución. En el registro se registraron 13 operaciones. La creación de propuestas de edición, la interpretación de la expresión, el rendering de DSP portátil y la creación de documentos de observación de Reproducibilidad permanecen en la implementación. Si el alcance del objeto de SDK y los registros de progreso se dividen, la prueba que coincide con las operaciones de la versión fija 17 fallará.[El uso y la limitación de otras operaciones](../sdk/API_REFERENCE.md#sdk-contract-coverage)

En Windows se han realizado 69 pruebas de TypeScript, 59 pruebas de Python, 19 series de archivos fiables, 89 archivos y registros de contratos. A continuación, dos snapshots de música cerrados, que coinciden con el rango de permiso de edición y protección de los documentos para crear el original de la propuesta de Efficient Exchange. El original está en una distribución fija. `docs/SDK_CONTRACT.md` §3。[Procedimiento de la versión fija.](../baseline/README.md)

<a id="音声素材の時計で秒数上限を照合"></a>
## El reloj de audio acet tiene un límite máximo de segundos.

La versión de la versión 04 se trasladará a la versión de la producción. `source-audio` Con un WAVE de 48000 Hz PCM vinculado, se confirmó que el final de los 14 400 cajones coincidía con el valor de la decadencia de 0.3 segundos. En el marco 1 de la final, ambos SDK distinguieron dos límites superiores decimales entre 1 / 48.000 segundos. Si se entregó el finito fuera del alcance, entre las zonas vacías, el límite superior cero y el ID de los activos de la parte Manifest también se examinó en caso común.[Exemplos para los desarrolladores.](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)y[8 Casos comunes.](../../../../sdk/fixtures/source-frame-limits.json)

En Windows, los test de TipScript, el test de contrato de 46 bits y el test de Generation Exchange 9, el test de contrato de 42 bits de Python y el test de Generation Exchange 5 fueron exitosos. También se han realizado pruebas de referencia para los archivos de la serie 19 y 89 de documentos fiables. El rango de API candidato es el tiempo dentro de los activos de un total de PCM vinculado al paquete. La distribución del proyecto anterior se está llevando a cabo en el momento de este registro. A continuación, sobre las operaciones de SDK Contract 17, resolveremos la diferencia entre el estado de ejecución de la lectura mecánica y las pruebas existentes de ejecución.[La distribución del proyecto anterior.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

<a id="元の譜面と演奏順で異なる長さを比較"></a>
## Comparación de los resultados y las diferencias en el juego.

Para el candidato Core 6.0.0 Source Tick y el único Limit Visit Performance Tick, se adoptó la regla para comparar el BMM escrito en el original JSON con el límite superior de los segundos en proporción total a D6-104. Utilizando las mismas entradas en ambos SDK, Visit confirmó que el inicial 480 Tick fue de 0.48 segundos en la puntuación y de 0.24 segundos en la orden de juego. El cambio de ritmo es de 0.72 segundos y el límite máximo es de 0.72 segundos. `0.719999999999999999` También se ha identificado el exceso.[Exemplos de entrada](../../../../examples/sdk/decimal-clocks.candidate.ostf)y[Determinación del juicio](../spec/6.0/DECISIONS.md#8-d6-104--id時間変換)

En Windows, la verificación de la integración de los esquemas y SDK de la edificación de tipografía con 45 pruebas, 41 pruebas de Python, el proyecto inicial y la versión candidata fue exitosa. Los límites entre las zonas 128 y 129 se han comprobado, el final de la puntuación, la longitud no declarada y la incorrecta aplicación a las zonas 5.4. También se han encontrado los datos de la serie 19 y 89 de los archivos fiables. El siguiente trabajo es combinar la tasa de muestra real del activo de voz con el rango de Frame de fuente dentro del activo a la misma límite superior de segundos. La proyección de la música del proyecto anterior Snapshot fue exitosa en la distribución CI.[Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46295585170)

<a id="親プロジェクトから音楽スナップショットを作成"></a>
## Crea un snapshot de música desde su proyecto.

En ambos SDK se ha implementado una proyección fija de 5.4. Mantener el resultado, la producción, la expresión, el DSP y sus vinculaciones, excepto los activos dedicados a la generación, reproductividad, historia de intercambio y historia. El resultado es devolver el ZIP original y el pasaporte perdido. Se confirmó que si los documentos musicales y el historial se refieren al mismo factor DSP, el bite completo del factor y la vinculación de la parte musical permanecerán. Se conservan las proyecciones de los padres, incluidos los documentos auxiliares desconocidos y la extensión que no tiene sentido.[muestra](../../../../examples/sdk/musical_snapshot.mjs)y[Cuatro valores de acuerdo.](../../../../sdk/fixtures/musical-snapshot-projection.json)

En Windows, los test de TypeScript Building 44 y Python 40 han sido exitosos. El SHA-256 de ZIP de salida de la versión fija 03.09/10/12 coincidió en ambos idiomas. El ejemplo 10 de la muestra de ejecución dejó 8 miembros de los padres de 11 miembros y creó un catálogo para comenzar la edición. También se ha logrado el éxito de la lista de snapshots preparada. A continuación, para la comparación horaria de M5, se analizará el caso de la conciliación de los límites de diez y limitados de Visit en el 6.0 Candidate Score y el resultado de la comparación de la versión fija de Ofer.[El proyecto anterior de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46294597637)

<a id="準備済み音楽スナップショットをトランザクションの起点にする"></a>
## Preparado para hacer un snapshot de música en el punto de partida de la transacción

Los dos SDK crearon un catálogo de música de 3.589 bits de ZIP interno con 10 fijos fija y inicializaron los hostes de transacciones con el mismo SHA-256 . En la creación de contextos de producción y la creación de catálogos, se compartió el examen de pertenencia de los documentos musicales y los activos. En el caso de los recientes, la generación, la reproducción y el intercambio de historias permanecen. `musical-snapshot` rechaza la declaración.[Exemplos de uso de ambas lenguas](../sdk/DEVELOPER_GUIDE.ja.md#音楽スナップショットを編集の起点にする)

El test de TypeScript Build 43 de Windows y el test de Python 39 han sido exitosos. Los padres, incluyendo el historial de producción, revisaron el catálogo erróneo y los activos no pertenecidos. A continuación, se clasifican los registros de la historia de los padres y los recursos, y se crea una snapshot independiente que mantiene los activos que utilizan los documentos musicales. El proceso de transferencia de datos fue exitoso. El pasado `186692c` El examen de macOS se ha vuelto a ejecutar, pero el esquema de candidatos se ha vuelto temporalmente. En el mismo caso, la prueba de distribución fue exitosa.[Todos los proyectos de transferencia de catálogo CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46293137454)y[Recuerda los registros del pasado](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46289516827/job/141437162467)

<a id="固定54の全プロジェクトから転送目録を作成"></a>
## Crear un catálogo de transferencias de todos los proyectos de 5.4 fija

Ambas SDK identificaron a todos los miembros de seis ejemplos de OSTFP de la versión fija y crearon un BoundInventory de Eficiente Exchange 1.0.0. En el ejemplo 04, aparte del ZIP original, se obtuvo el catálogo de 3.540 bits y los registros de transferencia de 8.380 bits. El SHA-256 en el catálogo de ambas lenguas coincidió. También se examinó la conservación original de cualquier documento desconocido, el rechazo de documentos obligatorios desconocidos, los activos externos y el tamaño excesivo.[API y el uso.](../sdk/DEVELOPER_GUIDE.ja.md#ostfp全体を転送する目録を作る)

En Windows se realizó un test de referencia para los archivos TypeScript Build 42, Python 38 y serie 19 y 89 con éxito. También se incluye el paquete de pruebas de distribución. La respuesta de los activos previos fue exitosa. El siguiente proyecto es crear una lista de transferencias para comprobar la pertenencia de los Score, Production, Expression, DSP y los activos en las snapshots musicales sin historia.[Respuesta de activo en CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46291995063)

<a id="許可された素材からefficient-exchangeの範囲要求に応答"></a>
## Responde a las demandas de rango de Eficient Exchange de los activos permitidos

A ambos SDK. `readBlobRange`／`read_blob_range` Se ha implementado. El anfitrión evalúa el derecho de acceso a los clientes y SDK responde para verificar el identificador completo del activo, el intervalo medio abierto y el SHA-256 de la cancha. Calcular previamente los tamaños de la respuesta, incluyendo JSON y Base64, y si el límite superior se rechaza antes de obtener el activo.[Usar el ejemplo](../sdk/DEVELOPER_GUIDE.ja.md#許可した素材の一部を返す)

En Windows, los test de TypeScript Building 41 y Python 37 han sido exitosos. Las respuestas ex-004 y ex-010 en el caso fijo 08 coincidieron con los valores originales en ambos idiomas. También se han identificado activos vacíos, solicitudes no autorizadas, cambios fuera de la zona de selección y una diferencia de 1 bits en el tamaño de la respuesta. A continuación, la creación de Inventory de 1.0 estándar se seguirá a partir de la descripción completa del proyecto. El proceso de producción de entradas ha sido exitoso. En los trabajos de distribución de macOS del proyecto anterior, la prueba de candidatos alcanzó un tiempo de 15 minutos y volvió a funcionar el trabajo fallido.[El proyecto de entrada de la CE.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46291309849)y[Reapareció el objeto.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46289516827)

<a id="候補パッケージの生成入力を照合"></a>
## Conocer la capacidad de producción del paquete candidato.

Ambos SDK seleccionaron el contexto de producción activo de Manifest 2.0.0 para identificar los recursos de dependencia resuelto, el origen del contexto y los identificadores externos de ZIP. En ambos idiomas, los ZIP de diferentes bytes, incluyendo el mismo contexto, fueron reexaminados y se negó a reiniciar con el antiguo identificador de ZIP. Si se especificó el ID de reivindicación de reproductividad, si tiene un activo externo no resolto, también se negó la introducción del proyecto 1 .[Normas](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#アクティブな要求と結果の設計案)y[El uso de ejemplo](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

Se han realizado 36 pruebas de integración de Windows, TipoScript Building y 40 pruebas y Python. El primer proyecto de Python produjo un control de dependencia que voló, y los test existentes detectaron el retorno de la edición y restauraron la posición de llamada y reexerceron. El informe/proyecto de fuentes sonoras alternativas también ha sido exitoso. En el caso del SDK. `readBlobRange` Se trata de las licencias de acceso necesarias, la identificación completa de los empleos, el alcance y el examen de los chancos en ambos idiomas.[El proyecto anterior de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46290484426)

<a id="解釈レポートと代替音源の申告を継承"></a>
## La interpretación del informe y la declaración de fuentes alternativas.

El informe de interpretación de Expression y la evidencia de la identidad de activo, la relación y el fundamento de las fuentes alternativas de audio de DSP portátil se han vuelto a la misma estructura con el esquema de candidatos fija 5.4. 5.4 Abriendo las fuentes alternativas de audio almacenadas en ambos SDK, se puede obtener la relación y la base declarada por el autor. En el caso de la relación del ejemplo 5 y la entrada con declaración del creador de base, ambos SDK devolvió la misma declaración y la misma zona de elección del origen.[Normas](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)y[Exemplos de SDK](../sdk/DEVELOPER_GUIDE.ja.md#保存された代替音源の申告を表示する)

Los exámenes de TipScript Build 40 en Windows, los 36 exámenes de Python, los esquemas candidatos y los exámenes de SDK integrados han sido exitosos. Los valores de base informativa desconocida, el ID de evidencia repetido y la equivalencia sonora no definida fueron rechazados por Schema. La estructura de los informes de ejecución utilizó las entradas de ensayo y no se realizó la medición sonora. El proyecto de reproducción de los 19 archivos de la primera versión coincidió con el bit. A continuación, se trata del contexto activo y la identificación de las entradas de los candidatos OSTFP que se utilizan para la demanda de producción.

<a id="expressionとportable-dspの未知の拡張を原本で受け渡す"></a>
## Expresiones y extensiones desconocidas de DSP portátiles.

El esquema de candidatos restauró la ruta de documentos 5.4 y la extensión con el espacio de nombre del gráfico DSP. Tipos de script `readOstfpDocumentBytes` Y en Python. `read_ostfp_document_bytes` Combinando el paso exacto declarado en el Manifest con SHA-256 y devolviendo el original del documento y el paquete. La versión aplicable está establecida en 5.4, el proyecto 1 y los tres grupos de candidatos 6.0.[Diferencias de esquema.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)y[Exemplos de uso de ambos SDK](../sdk/DEVELOPER_GUIDE.ja.md#未知の拡張を含む同梱文書を取り出す)

Los exámenes de TipScript Build 40 en Windows, los 36 exámenes de Python, los exámenes de esquema y la integración SDK con el ID local/public del candidato del candidato han sido exitosos. En los tres paquetes creados desde el ejemplo fijo 03.04.05, la expansión se refirió al mantenimiento original y a la negativa a la edición que no pudo confirmar su significado. Los hechos equivocados, el conflicto de declaraciones por letras pequeñas de los pases y la combinación de versiones diferentes también fueron rechazados por ambos SDK. El registro de distribución del proyecto anterior v2 se ha superado por CI. A continuación, revisaremos los límites de tiempo de prueba que permanecen en el informe de la expresión y en la declaración de fuentes alternativas de sonido DSP, con el tratamiento de las pruebas.[El proyecto anterior de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46288907781)

<a id="インストール済みsdkの機能宣言を配布記録に収録"></a>
## Descargar la declaración de funcionalidad de SDK instalado en el registro de distribución

Los registros de verificación distribuida v2 almacenan individualmente los perfiles de implementación obtenidos de npm y wheel, combinando en línea las versiones de bait, SHA-256 e implementado ID y SDK. En Windows, 816 bits de TypeScript y 804 bits de Python, ambos archivos, esquemas candidatos y reproducción de catálogos. Se rechazó el cambio de 1 byte y los ejemplos que actualizaron el hash y cambiaron el idioma. Los antiguos registros v1 pueden ser verificados como historias y se rechazaron en el modo que requiere los registros actuales. Los registros de Windows se obtuvieron en un árbol de trabajo, incluidos los cambios.

La selección de ofertas del proyecto anterior también ha superado el test de distribución y nativo de Ubuntu MacOS. A continuación, se establece la estructura de la extensión heredada en Express y Portable DSP y una API de dos idiomas que extraen los documentos no interpretados como originales.[El proyecto anterior.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46286976383)

<a id="ホストが要求する操作を一つのofferで照合"></a>
## La operación que el anfitrión pide en una sola oferta.

A ambos SDK. `selectOffer`y`select_offer` Se ha implementado. El anfitrión puede especificar simultáneamente la versión contractual del módulo, la versión documental, la operación, el ID de funciones y los límites superiores. También confirmará la dependencia registrada en la declaración y devolverá la primera oferta que cumple con las condiciones y el diagnóstico del candidato examinado antes. Las funciones privadas que no se conocen no se resolverán. En el caso fijo, no se selecciona la primera solicitud que se cumplan junto con una oferta que puede ser reducida en local y una oferta que sólo puede verse.[Cuatro muestras de ofertas.](../../../../examples/sdk/implementation-offers.json)y[Código de la parte del anfitrión](../sdk/DEVELOPER_GUIDE.ja.md#複数のofferから選ぶ)

Creación de TipoScript con 40 pruebas en Windows, 36 pruebas de Python y un examen de integración de esquemas candidatos. La muestra ha pasado el esquema de Implementation Profile 1.0.0. La API de los trabajos anteriores ha logrado dos puestos de trabajo en Ubuntu y macOS. A continuación, la combinación de las versiones de los estándares candidatos y el alcance de respuesta de los documentos y operaciones que SDK trata se retirarán de la distribución.[El proyecto anterior.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46286053902)

<a id="sdkに対応する変換方向を問い合わせる"></a>
## Pregúntate sobre la dirección de conversión de SDK.

Las API públicas de ambos SDK devolverán una columna de bytes de Implementation Profile 1.0.0 que identifica la implementación llamada. La primera oferta se trata de la conversión doble de un solo Lite 1.0.0 y Core 5.4.0. Se puede leer la dirección de conversión de la reclamación, la versión objeto, los límites y las bases de la declaración propia. Las solicitudes de entrega directa de los candidatos con el Score 6.0.0 no serán objeto de esta oferta.[API](../sdk/API_REFERENCE.md#describe-this-implementation)y[El uso de ejemplo](../sdk/DEVELOPER_GUIDE.ja.md#sdkの対応機能を取得する)

El test de TypeScript 39 y el test de Python 35 son exitosos en Windows. En el examen de integración de los esquemas candidatos, se verificó la salida de ambos SDK en esquemas fijos, combinando diferentes ID de ejecución con una relación común de reclamación, oferta y dependencia. En el mismo examen se realizó una ampliación de los casos y una reducción estricta. El catálogo V3 de los proyectos anteriores también ha sido exitoso en la CI de Ubuntu y MacOS. A continuación, el ID de función individual solicitado por el anfitrión se combina con la reclamación en la oferta seleccionada.[El proyecto anterior de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46285527974)

<a id="候補配布物だけで固定版の規範を照合"></a>
## Sólo se cumplen las normas de la versión fija.

El catálogo de candidatos v3 incluye el ZIP oficial de 5.4.0, el bloqueo de la luz y el plan de estándar. Dos catálogos creados independientemente en Windows coincidieron en unidades de bytes y verificaron en línea siete tipos y 60 documentos con los esquemas ZIP 10 que se estendieron. Se confirmó también el rechazo de la modificación de ZIP y de la definición equivocada, la descarga del antiguo catálogo v2, el esquema de candidatos y el examen de ambos SDK.[La composición de los candidatos.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

El cambio de versión fija de los trabajos anteriores ha sido un éxito en cuatro puestos de trabajo de Ubuntu y macOS. A continuación, la Declaración de Funcionamiento a la que el Host de terceros se le interrogará a SDK y el alcance de implementación y verificación indicado en la Declaración. La combinación de los documentos activos de los estándares oficiales y el alcance de respuesta de los SDK públicos se mantienen.[El proyecto anterior de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46284867214)

<a id="独立交換形式の版とスキーマを60候補に結合"></a>
## Configurar la versión y el esquema de un formato de intercambio independiente con los candidatos 6.0

Para Plugin Context, Generation Exchange, Implementation Profile, Lite y Efficient Exchange, se establecieron los identificadores y las versiones para aplicar los esquemas fiables de 5.4 y se incluyeron en un cuadro de lectura mecánica. Se han vinculado siete tipos de documentos, incluyendo los informes de conversión y la inventaría de transferencia, a cada una de las rutas o definiciones. El ejemplo 08 y 13 extraen mensajes individuales del catálogo, y dos inventores examinan el hash y la longitud del antiguo bit.[Normas y Respuesta.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

Se registraron 10 esquemas originales en Windows en línea y se han verificado estructuralmente 60 documentos y mensajes. Cada versión. `6.0.0` Se rechazó la contradición sustituida y la contradición que cambió solo el resultado objetivo en el Contexto de Plugin a 6.0.0. El examen de Python y TipScript, de 19 series y 89 miembros, también fue exitoso. La modificación anterior de los códigos de repetición ha logrado con éxito en la distribución CI de Ubuntu y macOS.[C. El registro de la realización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46284094661)

A continuación, también se puede ver el esquema original de este libro de lectura mecánica y la versión fija de las distribuciones de candidatos que están en el escenario. La combinación de documentos activos de la versión oficial y el alcance de operación de SDK público es un desafío continuo.

<a id="コードのない小節を含むliteを厳密に往復"></a>
## Caminar de forma estricta a Little, incluyendo bares sin código

El desarrollo es `["C","G",null,null]` 4 bar, pero el SDK está equivocado. `["C","G"]` Recibió su candidatura y rechazó la conversión por desacuerdo en el momento de la reorganización. En ambos SDK, se modificó para asegurarse de que todos los códigos aparezcan en la misma relación de ubicación y etiqueta cuando el bar sólo se desplaza del ciclo de candidatura. Puede devolver la entrada efectiva según las especificaciones fiestas.[Exemplos y reglas de uso.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#厳密なlite書き出しの拒否)

Para cada SDK en Windows, todos los 9 840 bares de 1 a 8 bares que pueden ser creados sin código y C y G se combinaron con el cálculo de los ciclos más cortos independientes, así como la coherencia de los valores lógicos de los puntuaciones reimplementadas. Tipo de edificación,`bytes.test.mjs` 38 de Python. `test_bytes.py` Se han pasado 34 casos. Se añadieron cinco pruebas de distribución.

El proyecto anterior `b467acb` En Ubuntu 24.04 y macOS 15, el convertidor de ruedas npm aisladas confirmó tres tipos de pérdidas, la conversión del raper explicada y la mantenimiento de la salida existente. Se han logrado cuatro puestos de trabajo, incluyendo candidatos nativos.[C. El registro de la realización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46283592041)

En el siguiente proyecto, la identificación y la resolución de referencia de la forma independiente que se combina con 6.0, incluido el caso en que un esquema de versión fija, como el consuelo Lite y el informe de conversión, establezca varias formas de documento.

<a id="プロジェクトidを保持するostfplite変換を両converterに追加"></a>
## Mantener el ID del proyecto en OSTFP→Añadir la conversión Lite a ambos Converter

El SDK de TypeScript y Python devolverá el informe de conversión, aunque no puede especificar el ID dedicado al rapper.`ostf-convert collapse-package-lite` Mantener el ID del proyecto de forma estándar. Como resultado de la entrega del ejemplo oficial 03 en Windows, los informes de ambos CLI coincidieron con todos los puntos. Se confirmó la pérdida de instrucciones de juego, documentos de expresión y identificación del proyecto en el ejemplo de la versión fija 06. El rapper mínimo pudo generar un Lite formal con la expresión del ID, y los bajos guardados se mantuvieron en la reexecución que especificó la salida existente. El informe de éxito y rechazo se unió con la definición común de la versión fija y el esquema Lite.[Exemplos de ejecución](../examples/sdk/lite-expansion.md)

En Windows, se ha pasado el examen de la construcción de TypeScript y ambos SDK. Previo de los documentos. `f5a1828` La distribución también ha logrado.[C. El registro de la realización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46282894634)

A continuación, asegúrese de que el Lite válido, incluido un bar sin código, puede recurrir a la implementación y a la conversión estricta.

<a id="lite書き出しで失われる同梱文書をmanifestの順に特定"></a>
## Los documentos que se pierden en la escritura son identificados por el Manifest.

Ambos SDKs tienen una conversión de OSTFP fijo. `manifest.json` y `/documents` Además, devolverá los pases de los documentos que no pueden ser convertidos. 5.4.0 en el ejemplo oficial de la Figura 03 `expression.json`En el caso oficial 04 `production.json`、`dsp.json`、`example.json` He confirmado el. Cada elemento se refirió a todo el documento, y el informe SHA-256 y el director de trabajo coincidieron con la entrada ZIP. En 63 y 64 pruebas complementarias, se diferenció si el diagnóstico supera el límite máximo de 64 casos.[El uso de ejemplo](../examples/sdk/lite-expansion.md)

Creación de TypeScript en Windows.`bytes.test.mjs` 38 y Python. `test_bytes.py` Se han logrado 34 cosas. La respuesta a las pérdidas de MIDI se ha producido con éxito por los cuatro candidatos nativos distribuidos en Ubuntu 24.04 y macOS 15.[C. El registro de la realización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46282177317)

A continuación, se trata de si el origen de la llamada mantiene la información de identificación del proyecto original y se refiere a los tres tipos de pérdidas de la identificación del proyecto, como se muestra en el ejemplo oficial 06; instrucciones de juego; documentos de expresión; y las tres tipos de pérdidas de la identificación del proyecto.

<a id="記譜とmidi制御イベントをlite損失として個別に報告"></a>
## Los registros y los eventos de control MIDI se reportan individualmente como pérdidas de Lite

Aunque puede mantener la misma nota, Lite no puede registrar el CD64 de los espectáculos o el CD64 de los pedales de sustensión. Los dos SDK. `/notation` en `notation-data`、`/tracks/0/clips/0/midiEvents` en `midi-expression` Corregido para devolverlo. En Windows, se ha realizado un examen de conversión estricta de ambos idiomas. El caso de entrada se convirtió en el candidato Core después de la API de transición pública, y también se completó el examen con 15 esquemas de la configuración local y la planificación pública.[Entrada del examen común.](../../../../sdk/fixtures/lite-collapse-cases.json)

Justo antes `ade0410` La prueba de la pequeña de la rueda npm y el aislamiento añadido fue exitosa en las tareas de distribución de Ubuntu 24.04 y macOS 15. Los dos candidatos indígenas también han tenido éxito.`STATUS.json` El estado de almacenamiento de GitHub se ajusta a la realidad del desarrollador remoto, revelando la ausencia de lanzamiento oficial.[C. El registro de la realización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46281624693)

A continuación, cuando se incluye Production o Expression en OSTFP, el conjunto de los informes de rechazo del paquete puede identificar el documento y el significado del objeto con la versión fija de las reglas de conversión Lite. Los trabajos restantes de la publicación oficial son la confirmación de este texto y la versión de los estándares, la determinación del alcance de respuesta del SDK público, la verificación de las distribuciones objeto.

<a id="ostfp全体のlite書き出しで失われる位置を照合"></a>
## El OSTFP se encuentra en el lugar perdido en toda la letra Lite.

Un título que sólo existe en el Manifiesto. `manifest.json` y `/title` en `unsupported-field` Ampliar las dos reglas para informar. En el mismo informe. `arrangement/melody.ostf` Se ha conseguido la pérdida de varios track, o lyrics documentos y frases en posición. El informe de rechazo SHA-256 y el jefe de trabajo coincidieron con todo el ZIP de entrada. En Windows, se realizó un test de construcción de tipografía y conversión estricta 2 y un test de compatibilidad de Python 2.

En la audiencia de distribución se realizan estos cuatro exámenes de npm y wheel. El examen de Python también se encuentra en el lugar de los módulos que realmente se cargan. El anterior. `d4ec448` Fue un éxito en cuatro trabajos de Ubuntu y MacOS.[C. El registro de la realización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46280953809)

La confirmación siguiente incluye la revisión de distribución aislada de los comités que incluyen esta modificación y la clasificación de pérdidas en el caso de incluir registros y expresiones MIDI en una escritura pequeña estricta. La confección de la versión de los estándares oficiales y la operación de lanzamiento del SDK continúa.

<a id="liteで保持できないトラック歌詞サブタイトルを特定"></a>
## No se puede mantener en Lite, track, lyrics, subtítulos

Conversiones estrictas de dos SDK, con dos traces. `/tracks` en `multiple-tracks`En el caso de las traducciones y lyrics en japonés. `/lyrics/documents` y `/lyrics/phrases` en `lyrics-structure` Corregido para devolverlo. Antes de nada. `unknown-required-semantics` Y fue. Mantiene las condiciones de rechazo estructural existentes, la identificación de las entradas y no crear la salida.[Los dos idiomas tienen un examen común.](../../../../sdk/fixtures/lite-collapse-cases.json)

Añadió los subtítulos en la API de edición del candidato Core y luego proyectó en 5.4 para probar una conversión Lite rigorosa. El informe de rechazo de ambos idiomas coincide con todos los artículos y el esquema de versión fija. `$defs/ConversionReport` pasaron por el pasado. El objeto está en el centro de la proyección, y la posición. `/song/subtitle`y El test de conversión estricta que se refiere a la construcción de TypeScript en Windows, Python `test_bytes.py` El examen de los 34 candidatos fue exitoso. Antes de uno `dc02dd2` La distribución de Ubuntu y macOS y el número de candidatos nativos 4 trabajos han logrado.[C. El registro de la realización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46279527128)

A continuación, verificar la misma clasificación de pérdidas de Lite contra los miembros de los resultados de OSTFP y asegurarse de que las pérdidas generadas al mismo tiempo de la parte Manifest y la posición de cada documento permanecerán independientes.

<a id="19系列の候補対応表とliteからの往復"></a>
## 19 series de listas de candidaturas y viajes desde Lite

Para la serie 19 heredada a partir de 5.4.0, los documentos utilizados por candidatos, el alcance de intercambio en versión fija, el tratamiento de la conservación y la transferencia se han resumido en materiales compatibles.`tools/check_conformance_inventory.mjs` En la serie se incluyeron todas las versiones de 19 series, la falta de serie y la distribución fija de 89 miembros.[Documentos compatibles](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

Lyrics y horarios de puntuación en japonés. `examples/01-song.ostfl.json` Se distribuyó y se trasladó en ambos SDK, y los candidatos Core 2,459 bits coincidieron en ambos idiomas. El reproyecto de core fijo y el reimplemento de core después de la conversión de Lite estricta también coinciden con el bite. Se ha realizado un examen de candidaturas de 15 esquemas en Windows y se ha logrado tanto en la configuración local como en la planificación pública. Modificación de transición `f6f51a0` La distribución de la separación y los candidatos nativos también han logrado el éxito de Ubuntu y macOS.[Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46278913014)

A continuación, en el caso de que el resultado editado por el candidato no pueda expresarse en Lite, la posición de diagnóstico de conversión estricta y el mantenimiento original se ajustan en ambos idiomas. En la declaración oficial de lanzamiento se mantendrán las diferencias de reglas de cada serie, los identificadores públicos y las operaciones de respuesta de SDK.
