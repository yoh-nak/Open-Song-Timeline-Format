<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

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

[Todos los registros](PROGRESS.md) · 1301–1400

<a id="和声の読み取り元が遅れても曲名側を更新"></a>
## Actualizar el título mientras se retrasa el lector de armonía

Desde develop 3397509d, solo el lector de armonía queda en revisión 10. Tras el aviso 11, el título leyó una vez. Armonía no devolvió vista antigua y mantuvo la solicitud 11 pese al aviso tardío 10. Cuando alcanzó la revisión leyó una vez sin otro aviso. Se reprodujeron registros JavaScript y Python. Pasaron sonda VST3 Windows, Core y OSTFP de audio con Python. No se verificaron DAW de terceros. Seguía revocar la suscripción de armonía en espera. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込と直後の編集の通知を逆順で再生"></a>
## Reproducir en orden inverso los avisos de recarga y edición posterior

Desde develop f8cb5abb, `sdk/cpp/tests/tools_project_sync_vst3.cpp` reproduce avisos JavaScript y Python fuera de orden. La escala confirmada en revisión 11 llega antes que la recarga 10 y luego llega un duplicado 11. Los Tools de título y armonía leyeron una vez la 11; recibir después la 10 no añadió lecturas. Pasaron la recompilación de Windows y OSTFP con audio y Python. No se verificaron DAW de terceros. Seguía dejar una fuente en revisión 10. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="javascriptとpythonの通知を同じwindows-vst3で照合"></a>
## Comparar avisos de JavaScript y Python en el mismo VST3 Windows

Desde develop c5d2c852, el host Python registra diez etapas de avisos y vistas en un SQLite independiente. Revisión, presencia de aviso y valores JSON coincidieron con JavaScript en todas. Al reproducir por separado ambos registros en dos VST3 Windows, un conflicto o un guardado no añadieron lecturas, y rehacer, recargar, aplicar escala y deshacer añadieron una cada uno. Pasaron OSTFP de audio en JavaScript solo y con Python. No se verificaron DAW de terceros. Seguía reproducir avisos tardíos de recarga y aplicación. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の競合と復旧をwindows-vst3の取得回数で照合"></a>
## Medir lecturas VST3 Windows durante el conflicto tras rehacer y su recuperación

Desde develop 34604bd0, `examples/sdk/tools-editing/project-sync-saved.mjs` registra avisos y vistas del host JavaScript. Al reproducirlos en dos VST3 Windows, cada uno leyó una vez al conectar, rehacer, recargar con confirmación, aplicar y deshacer. Guardado fallido, reintento, recarga rechazada y guardado exitoso no añadieron lecturas. Se recompiló la sonda C++ y pasó OSTFP con audio y Python. No se verificaron DAW de terceros ni reproducción nativa de avisos Python. Seguía reproducir registros independientes Python. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の保存競合から外部の保存版を読み込み直す"></a>
## Recargar el guardado externo tras un conflicto posterior a rehacer

Desde develop ff4bf29e, ambos SDK rechazaron recarga normal y confirmación de descarte obsoleta. Confirmar el descarte de revisión 9 cargó el OSTFP previo como revisión 10, conservó suscripciones y cerró el historial de deshacer y rehacer. La propuesta VST3 en revisión 11 conservó título y WAV externos. Coincidieron todos los miembros entre JavaScript y Python y guardar tras deshacer restauró el ZIP externo byte a byte. Pasaron VST3 Windows con Core y OSTFP de audio y Python. No se verificaron DAW de terceros. Seguía cotejar lecturas nativas. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo直後の保存競合を独立プロセスで検証"></a>
## Verificar un guardado externo justo tras rehacer en otro proceso

Desde develop 62bbecfa, `examples/sdk/tools-editing/project-sync-saved.mjs` y `project_sync_reload.py` permiten que otro proceso guarde primero. Ambos SDK rechazaron guardar y reintentar, conservando revisión guardada 8, revisión de trabajo 9 tras rehacer y vistas de título y armonía. No hubo avisos adicionales. Coincidieron todos los miembros del primer OSTFP, incluido WAV. Pasó VST3 Windows con audio. No se verificaron DAW de terceros. Seguía guardar otra propuesta tras descartar y recargar. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案が失効したままであることを確認"></a>
## Mantener caducadas las propuestas antiguas aunque deshacer restaure los bytes

Desde develop 9934a88f, el ejemplo VST3 Windows guarda dos pasos de deshacer y recupera exactamente el ZIP original. Ambos SDK siguen rechazando una propuesta nunca aceptada de la revisión antigua sin escritura ni aviso. Dos pasos de rehacer restauran primero título y luego título y escala. Las vistas de revisiones 6 y 7 y ZIP guardados coinciden con sus puntos. Pasaron ambas pruebas con SQLite. No se verificaron DAW de terceros. Seguía un guardado externo competidor tras rehacer. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="提案の取得後に入ったホスト編集を保護する"></a>
## Proteger una edición del host posterior a la propuesta

Desde develop d9dbaf5a, `examples/sdk/tools-editing/project-sync-saved.mjs` y `project_sync_reload.py` cubren un cambio de título y guardado mientras se espera aprobación. Ambos SDK rechazan la revisión antigua aunque la vista armónica y el ID sean iguales, sin cambiar almacén ni avisos. Pedir otra vez en la revisión nueva devuelve iguales bytes y guarda la escala conservando el título. Coinciden todos los miembros incluido WAV. Guardar dos pasos sucesivos de deshacer restaura exactamente los ZIP de solo título y original. Se usaron VST3 Windows y SQLite separados. No se verificaron DAW de terceros. Seguían propuestas caducadas tras deshacer a contenido idéntico y rehacer. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="読み取り専用で再接続したvst3-toolの提案を拒否する"></a>
## Rechazar propuestas de un Tool VST3 reconectado en solo lectura

Desde develop 51c11187, un mismo Tool VST3 Windows produjo propuestas de escala idénticas desde conexiones antigua, de solo lectura y editable. Ambos hosts rechazaron las suscripciones de solo lectura y sustituidas. Solo la editable aplicó y guardó. Coincidieron todos los miembros y los ZIP tras deshacer. Se recompiló la sonda y pasaron C++, Core y VST3 Windows con OSTFP de audio. No se verificaron DAW de terceros. Seguía intercalar una edición del host antes de aprobar. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後のvst3提案をjavascriptとpythonで照合"></a>
## Cotejar propuestas VST3 tras reconectar en JavaScript y Python

Desde develop aecd3eec, `examples/sdk/tools-editing/project_sync_reload.py` procesa la misma propuesta VST3 en Python. Con SQLite separados se rechazaron suscripciones antiguas y propuestas aceptadas sin nuevas escrituras ni avisos. Coincidieron todos los miembros OSTFP, incluidos WAV, y ambos ZIP coincidieron con la entrada tras deshacer y guardar. Pasó VST3 Windows con OSTFP de audio y Python. No se verificaron DAW de terceros. Seguía rechazar propuestas de solo lectura y aplicar la primera tras restaurar permiso de edición. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後に採用したvst3提案の再送とundoを検証"></a>
## Verificar reintento y deshacer de una propuesta VST3 aceptada tras reconectar

Desde develop f3ad3206, `examples/sdk/tools-editing/project-sync-saved.mjs` reenvía un ID nativo ya aceptado con la revisión vigente. Antes y después de deshacer, el SDK rechazó volver a aplicar sin otra escritura ni aviso. Deshacer notificó otra revisión y el guardado condicional restauró exactamente el OSTFP anterior, conservando el punto de control separado. Pasaron C++, VST3 Windows y Core y OSTFP con Python. Se probó la propuesta reconectada en JavaScript; Python y DAW de terceros seguían sin verificar. Seguía comparar con el host Python. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="同じ改訂番号の旧接続と新しい接続の提案を区別する"></a>
## Distinguir propuestas con la misma revisión en conexiones anteriores y nuevas

Desde develop be285dd1, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` reconectan un Tool VST3 y solicitan una escala. Ambas conexiones tenían revisión 1 y bytes de propuesta iguales. La suscripción revocada se rechazó sin escrituras ni avisos. Se aplicó y guardó la nueva propuesta, se cotejaron escala y WAV del OSTFP y se conservó el punto de control original. Pasaron unitarias C++, VST3 Windows y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía rechazar la aplicación repetida y verificar que deshacer restaure el original. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後の最初の編集をvst3-toolで読む"></a>
## Leer la primera edición tras reconectar en un Tool VST3

Desde develop 6b356443, la sonda VST3 Windows recibió el título recién editado. Pese a un aviso de revisión 4 de la conexión anterior, el Tool nuevo leyó una vez la revisión 2. Los duplicados no originaron lecturas ni se actualizaron Tools de la sesión original o de otro proyecto. Tras recompilar con LLVM-MinGW pasaron unitarias C++ y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía enviar al host la propuesta reconectada y distinguirla de la anterior. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り待機中に接続を失効させる"></a>
## Revocar una conexión VST3 durante la espera de lectura

Desde develop f3b86388, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` desconectan un Tool que espera revisión 4 y lo reconectan a un OSTFP guardado. Se descartaron avisos previos antes y después de reconectar y se rechazó el enlace anterior incluso tras actualizarse su fuente. La suscripción nueva leyó el título en revisión 1 y JavaScript rechazó la vista tardía. Los demás Tools no cambiaron sus lecturas. Tras recompilar con LLVM-MinGW pasaron unitarias C++ y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía verificar la lectura nativa de revisión 2 tras editar la sesión nueva. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り元が遅れても要求改訂を保持する"></a>
## Mantener la revisión solicitada mientras se retrasa el lector VST3

Desde develop e936e23b, el lector de secciones de Windows VST3 queda en revisión 2 al llegar un aviso de revisión 3. La primera lectura no devolvió vista y el otro proyecto siguió normal. Un aviso tardío de revisión 2 no redujo la solicitud. Al ponerse al día la fuente, el Tool leyó una vez sin otro aviso 3. Tras recompilar con LLVM-MinGW pasaron unitarias C++ y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía cambiar la conexión durante la espera para confirmar que la solicitud anterior no se transfiere. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="順不同のvst3通知でも各ostfpの最新改訂を取得する"></a>
## Leer la última revisión de cada OSTFP con avisos VST3 desordenados

Desde develop a5f3bd5f, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` crean revisiones 2 y 3 en sesiones distintas y mezclan avisos invertidos, repetidos, de otro proyecto y revocados. Cada Tool solo leyó una vez la revisión 3 e ignoró la 2 tardía. JavaScript rechazó vistas intermedias y las del mismo número de otro proyecto. Tras recompilar, pasaron unitarias C++ y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía reintentar con una fuente atrasada. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="別プロジェクトのvst3-toolに通知が混ざらないことを確認"></a>
## Verificar aislamiento de avisos VST3 entre proyectos

Desde develop 5f415dd0, la prueba Windows con OSTFP de audio añade un tercer Tool VST3 en otro proyecto. Se rechazaron avisos cruzados de ambos proyectos y JavaScript rechazó vistas de otra suscripción. El tercer Tool solo se actualizó por ediciones de su proyecto y los otros dos no releyeron. Tras recompilar con LLVM-MinGW pasaron unitarias C++, VST3 Windows y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía impedir que los avisos desordenados hicieran retroceder la revisión solicitada. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="c参照ホストでtoolごとの通知振り分けを共通化"></a>
## Compartir el reparto de avisos por Tool en el host C++

Desde develop 13d575e4, `sdk/cpp/tests/tools_project_sync_reference_host.hpp` liga los avisos pendientes a la conexión de cada Tool. Descarta avisos para otro Tool, una conexión anterior o un Tool desconectado, y preserva la conexión original si falla el cambio. En VST3 Windows, cambiar el ámbito de uno conservó la entrega de avisos válidos al otro. Tras recompilar con LLVM-MinGW pasaron unitarias C++, VST3 Windows y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía añadir un tercer Tool nativo en otro proyecto para comprobar el aislamiento. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="保存済みostfpへの再接続で旧セッションの通知を破棄する"></a>
## Descartar avisos de la sesión anterior al reconectar un OSTFP guardado

Desde develop 83f3453d, el Tool VST3 de secciones se desconecta tras guardar y se conecta a una sesión nueva que abre el mismo OSTFP de SQLite. Se descartó el aviso anterior de revisión 9 y la suscripción nueva leyó secciones de revisión 1. La fuente revocada rechazó lecturas y el Tool de título no hizo consultas adicionales. Se recompiló con LLVM-MinGW. Pasaron unitarias C++, VST3 Windows y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía reutilizar el reparto de avisos de `sdk/cpp/tests/tools_project_sync_vst3.cpp` en un host de referencia y confirmar conexiones independientes. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="ostfp再読込後にvst3-toolの閲覧範囲を差し替える"></a>
## Cambiar el ámbito de lectura de un Tool VST3 tras recargar OSTFP

Desde develop fddcf961, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` cambian un Tool de notas seleccionadas a secciones al recargar. El host Windows descartó avisos de la conexión anterior en la misma revisión; el lector revocado rechazó consultas y JavaScript rechazó respuestas antiguas. La suscripción de secciones no pudo editar el título y el otro Tool mantuvo su suscripción. La edición siguiente actualizó cada Tool una vez y guardar no añadió lecturas. Tras recompilar con LLVM-MinGW, pasaron unitarias C++, VST3 Windows y Core y OSTFP de audio con Python. No se verificaron DAW de terceros. Seguía conectar otro proyecto y probar los avisos pendientes del anterior. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="再読込後の編集と保存でvst3-toolの取得回数を照合"></a>
## Contar las lecturas VST3 de edición y guardado tras recargar

Desde develop 671005b0, la prueba VST3 de Windows edita el título tras recargar un OSTFP con audio y guarda de forma condicional. Cada Tool leyó una vez la revisión editada; guardar no produjo avisos ni lecturas adicionales. El título y las notas seleccionadas recargados desde otra conexión SQLite coincidieron con las vistas. Se recompiló el ejecutable nativo. Pasaron las unitarias C++ y las pruebas de Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía cambiar un ámbito y rechazar respuestas antiguas para la nueva suscripción. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="破棄再読込後の音声付きostfpを2つのvst3-toolで確認"></a>
## Comprobar OSTFP con audio tras descartar y recargar en dos Tools VST3

Desde develop c2b3444e, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` pasan vistas JavaScript antes y después de recargar a dos instancias Windows VST3 con sus permisos. Cambió el título y se conservó la selección de notas; ambos Tools rechazaron respuestas antiguas. Leer otra vez la revisión no consultó la fuente. Se recompilaron ejecutable, cargador y módulo con LLVM-MinGW. Pasaron unitarias C++ y Core y OSTFP con audio con Python. No se verificaron DAW de terceros. Seguía distinguir avisos de edición y guardado tras recargar. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpへの複数の保存操作の記録を分ける"></a>
## Separar los registros de varios guardados del mismo OSTFP

Desde develop f673bb48, dos operaciones registran por separado el intento de guardar bytes ZIP idénticos desde la misma revisión SQLite. En cualquier orden solo la confirmada recibe un recibo y la otra entra en conflicto. Reintentar la confirmada no altera revisión ni WAV. Pasaron las pruebas solo Node.js y con Python, que cubrieron tanto confirmar primero como perder la carrera. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. Seguía comprobar vistas de varios Tools VST3 Windows tras descarte y recarga explícitos. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpの保存再試行を両sdkで照合する"></a>
## Comparar el reintento con el OSTFP conservado en ambos SDK

Desde develop 7c456b15, Python lee el registro previo y el ZIP conservado por JavaScript y reintenta la operación original. Coincidieron resultados e identidades ZIP y WAV en cinco casos: confirmar, consultar recibo, conflicto, ZIP válido distinto y ZIP ausente. Sin ZIP o con identidad distinta no se escribió y el registro se conservó. Pasaron los procedimientos solo Node.js y con Python. Seguía verificar registros y recibos separados para varios guardados sin confirmar del mismo OSTFP. No se verificaron DAW de terceros ni archivos ordinarios. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpで停止した保存を再試行する"></a>
## Reintentar un guardado interrumpido con el OSTFP conservado

Desde develop de264403, `examples/sdk/daw-extensions/shared-session-processes.mjs` conserva el ZIP candidato aparte del registro previo para reintentar explícitamente. Otro proceso JavaScript verifica la identidad y usa ID y revisión originales. Sin cambios en el destino se confirma una vez; si ya se confirmó devuelve el recibo original; otro guardado genera conflicto. Repetir no avanzó la revisión y los WAV coincidieron con el original. Pasaron ambos procedimientos. No se verificaron reintentos Python, DAW de terceros ni archivos ordinarios. Seguía reintentar en Python y rechazar candidatos con identidad distinta. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="pythonが停止した音声付きostfpの保存をjavascriptで判定する"></a>
## Determinar desde JavaScript si se confirmó un guardado OSTFP interrumpido en Python

Desde develop 904e84c6, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` permite que Python escriba un registro previo y termine justo antes o después de confirmar SQLite. Ocho casos variaron el coordinador original y el guardado posterior. Ambos SDK coincidieron en el resultado, la revisión original y ZIP y WAV actuales. Pasaron las pruebas solo Node.js y con Python. No se verificaron DAW de terceros ni archivos ordinarios. Seguía comprobar que reintentar con un candidato conservado no duplique ni sobrescriba. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="停止後のostfp復旧結果をjavascriptとpythonで照合"></a>
## Comparar la recuperación OSTFP tras detenerse en JavaScript y Python

Desde develop 2575951e, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` consulta registros escritos por JavaScript. Cuatro casos cubrieron paradas antes o después de confirmar y antes o después del guardado de otro coordinador. Ambos SDK coincidieron en estado y revisión originales, título y revisión SQLite actuales, SHA-256 y tamaños ZIP y WAV. La consulta dejó intactos el registro y el guardado actual. Pasaron Node.js solo y el ensayo con Python. No se verificaron DAW de terceros ni archivos ordinarios. Seguía la dirección inversa, con escritura y parada en Python y recuperación en JavaScript. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="管理プロセスが停止した後に音声付きostfpを復旧する"></a>
## Recuperar OSTFP con audio tras detenerse el coordinador

Desde develop dd428a29, `examples/sdk/daw-extensions/shared-session-processes.mjs` detiene el coordinador justo antes y después de confirmar un OSTFP con audio. Otro proceso lee el registro previo SQLite para determinar si se confirmó. Otro guardado con contenido idéntico no confirma una operación pendiente y otro guardado distinto no elimina un recibo confirmado. Recarga y consulta no cambiaron el almacén; WAV coincidió con el original. Se ejecutaron pruebas entre procesos Core y OSTFP y pasó la recuperación con Python. No se verificaron DAW de terceros ni archivos ordinarios. Seguía leer el mismo registro en Python. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="別言語の管理役が先に保存した場合の競合復旧"></a>
## Recuperar cuando otro coordinador guarda primero

Desde develop caf87a51, un coordinador JavaScript guarda un título mientras Python edita un OSTFP con audio. Se rechazó el guardado anterior de Python y se conservaron su edición y el primer OSTFP. Tras descarte y recarga explícitos, Python guardó con la revisión nueva. Otro proceso JavaScript cotejó tres recibos confirmados, ausencia de recibo del rechazo, título, posiciones e identidades ZIP y WAV. Pasaron ambos procedimientos entre procesos. No se verificaron DAW de terceros ni archivos ordinarios. Seguía detener el coordinador antes de la respuesta y comprobar recibos y WAV al reiniciar. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="pythonで編集保存したostfpをjavascriptに戻す"></a>
## Devolver a JavaScript un OSTFP editado y guardado en Python

Desde develop 8286fe58, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` cambia y guarda el título con la revisión SQLite heredada como condición. Un coordinador JavaScript nuevo cotejó identidad ZIP, título, posiciones originales, SHA-256 y tamaño WAV y ambos recibos. Se rechazó el ID anterior en la sesión nueva. Pasaron Node.js solo y la prueba con Python. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. Seguía probar un guardado JavaScript competidor tras asumir Python el mismo punto de control. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="javascriptからpythonへ保存済みostfpを引き継ぐ"></a>
## Transferir un OSTFP guardado de JavaScript a Python

Desde develop b4498772, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` abre SQLite tras la recuperación JavaScript en un coordinador Python separado. Coteja SHA-256 y tamaños de ZIP y WAV, revisión y recibo del ID de operación. Una suscripción nueva leyó título y posiciones de sección; se rechazó el ID anterior. La revisión no cambió. Pasaron los procedimientos solo Node.js y con Python. Seguía guardar una edición con la revisión heredada y reabrirla desde JavaScript. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="独立プロセスで音声付きostfpの競合復旧と再起動を検証"></a>
## Verificar recuperación de conflictos y reinicio de OSTFP con audio entre procesos

Desde develop 84cc65e3, `examples/sdk/daw-extensions/shared-session-processes.mjs` incorpora recuperación de conflictos OSTFP con audio. Editor y efecto corren en procesos Node.js separados. Tras confirmar la revisión local, descartar y recargar, el coordinador conserva ambas suscripciones y rechaza respuestas antiguas. Se rechaza el descarte solicitado por el cliente. El siguiente guardado preserva WAV y otro coordinador reabre el mismo ZIP y emite suscripciones nuevas. Pasaron la prueba entre procesos y la comparación de SDK con VST3 Windows. Quedaban sin probar DAW de terceros, recuperación con archivos ordinarios y relevo mediante Python con la misma base. Seguía cotejar ZIP, revisión, vistas y WAV desde Python. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="競合後に手元の編集を明示的に破棄して再読込する"></a>
## Descartar explícitamente las ediciones locales y recargar tras un conflicto

Pasaron la compilación TypeScript, 83 pruebas JavaScript, 72 Python y la regeneración y comprobación del índice de API.

Desde develop f0bef2ea, las sesiones externas TypeScript/JavaScript y Python permiten descartar y recargar explícitamente. Una confirmación obsoleta o un fallo de vista conservaron edición e historial. El éxito avisó a suscripciones y usó la revisión SQLite recargada en el siguiente guardado. Pasaron Core y la comparación OSTFP de audio en VST3 Windows, con todos los archivos coincidentes en cinco OSTFP. No se verificaron DAW de terceros ni recuperación de archivos comunes. Seguía probar con clientes separados en `examples/sdk/daw-extensions/shared-session-processes.mjs`. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpを保存した別の操作と元の保存を区別する"></a>
## Distinguir el guardado original de otro que escribe el mismo OSTFP

Desde develop 6f20122f, JavaScript y Python cubren un guardado que no llegó a SQLite, seguido de otra operación con los mismos bytes ZIP. Se halló el recibo de la otra operación. La consulta y el reintento con el ID original dejaron el guardado original sin confirmar. Se conservaron datos guardados y ediciones locales sin aviso. Deshacer recuperó los bytes originales y emitió otra revisión, por lo que la recarga explícita siguió bloqueada. Pasaron Core y la comparación OSTFP con audio en VST3 Windows. No se verificaron DAW de terceros ni archivos ordinarios. Seguía definir e implementar descarte y recarga explícitos en ambos SDK. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込に失敗した場合の再試行"></a>
## Reintentar una recarga fallida de OSTFP con audio

Desde develop 285ceb77, ambos ejemplos simulan un fallo al generar vistas. Se conservaron revisión local, vistas y condiciones de guardado, y el archivo externo no cambió. La condición nueva solo se aplicó tras un reintento exitoso. Pasaron Core independiente y la comparación OSTFP con audio en VST3 Windows. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. Seguía probar en `examples/sdk/tools-editing/project-sync-saved.mjs` que otra operación con bytes idénticos no confirme un guardado pendiente. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="新しい保存のあとでも元の保存結果を確認する"></a>
## Confirmar el guardado original aunque haya otro posterior

Desde develop 5508eff6, los ejemplos JavaScript y Python pierden una respuesta y guardan enseguida otro título mediante otra conexión. La consulta devuelve la revisión de la operación original y SQLite conserva el archivo nuevo. El título nuevo aparece tras recargar explícitamente. Todos los miembros de cuatro instantáneas OSTFP coincidieron byte a byte entre lenguajes. Pasaron Core y OSTFP con audio en VST3 Windows. No se verificaron DAW de terceros ni recuperación de archivos normales. Seguía probar en `examples/sdk/tools-editing/project-sync-saved.mjs` un fallo de vista al recargar y reintentar con la revisión SQLite conservada. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="再読込後に失われた保存応答をsqliteで確認する"></a>
## Confirmar en SQLite un guardado cuya respuesta se perdió tras recargar

Desde develop 441674cd, el ejemplo JavaScript con OSTFP de audio descarta la primera respuesta de guardado tras recargar. Otra conexión SQLite consulta con ID de operación, revisión previa y bytes escritos y confirma revisión y contenido sin reescribir ni publicar otro aviso. Pasaron Core y OSTFP en VST3 Windows con comparación Python. Quedaban sin verificar la pérdida de respuesta en Python, la consulta tras otra confirmación competidora, DAW de terceros y recuperación de archivos comunes. Seguía añadir pérdida de respuesta a `examples/sdk/tools-editing/project_sync_reload.py`. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込と保存競合を両sdkで照合"></a>
## Comparar recarga y conflictos de OSTFP con audio en ambos SDK

Desde develop a55eefa2 se añadió `examples/sdk/tools-editing/project_sync_reload.py`. JavaScript y Python recargaron y guardaron por separado un cambio externo de título, conservaron una revisión nueva con bytes iguales y preservaron la edición local y el primer archivo en un conflicto posterior. Coincidieron nombre y contenido de todos los miembros ZIP, incluidos WAV, en tres OSTFP: guardado, sin guardar y competidor. Pasaron Core y OSTFP con audio en VST3 Windows. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. Seguía descartar una respuesta tras recarga en `examples/sdk/tools-editing/project-sync-saved.mjs` y consultar SQLite. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="ostfpの再読込でsqliteの改訂を保存条件に引き継ぐ"></a>
## Conservar la revisión SQLite al recargar OSTFP

Desde develop ccdd9bc2, el ejemplo OSTFP con audio recarga un título guardado por otra conexión y usa esa revisión SQLite para el siguiente guardado. Si los bytes son iguales pero la revisión avanza, cambia la condición de guardado sin aviso. Si otra conexión guarda primero otra vez, se preservan la edición local y la versión externa con audio. Pasaron Core independiente y OSTFP con comparación Python. Seguía cotejar la misma recarga y conflicto en Python. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="未保存編集を保護し外部の保存内容を明示的に再読込"></a>
## Proteger ediciones sin guardar al recargar de forma explícita

Desde develop b268f869, las sesiones JavaScript y Python tienen API de recarga. Rechazan ediciones sin guardar y revisiones antiguas, y conservan avisos e historial si los bytes son idénticos. Una nueva versión avisa a las suscripciones existentes y cierra el historial de deshacer anterior. El ejemplo SQLite conservó el estado si fallaba la vista y guardó sobre la base recargada. Pasaron TypeScript, 83 pruebas JavaScript y 72 Python, el ejemplo multiproceso, el conflicto OSTFP con audio en Windows y las referencias en cuatro idiomas. Seguía transferir el token de revisión al recargar OSTFP con audio. No se verificaron DAW reales ni archivos generales. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="ostfpの保存競合を検出し同期の余分な通知を防ぐ"></a>
## Detectar conflictos de guardado OSTFP y evitar avisos de sincronización de más

Desde develop 020b36eb, otra conexión SQLite guarda primero en el ejemplo OSTFP con audio. Se rechazaron el guardado del coordinador antiguo, su reintento y el guardado tras deshacer, preservando el primer paquete byte a byte. Solo rehacer y deshacer efectivos generaron avisos; los guardados fallidos no avanzaron revisión ni avisos. Pasaron los ejemplos Core y OSTFP con comparación en Python. Seguía verificar una recarga externa explícita que proteja las ediciones sin guardar. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpの保存とundoを両sdkで照合"></a>
## Comparar guardado y deshacer de OSTFP con audio en ambos SDK

Desde develop 8baa818d, los hosts JavaScript y Python solicitaron por separado la edición de escala al mismo VST3 Windows y guardaron en SQLite distintos. Coincidieron la solicitud, los bytes de propuesta y todos los miembros del ZIP guardado. Ambos restauraron el original tras deshacer. La sincronización VST3 usó la recarga JavaScript. Pasaron los ejemplos Core y OSTFP con audio y los 60 resultados de 30 casos nativos del Editing Profile. Seguían los conflictos de guardado y avisos con OSTFP de audio. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpでvst3の編集同期undoを検証"></a>
## Verificar edición, sincronización y deshacer de VST3 en OSTFP con audio

Desde develop c2d79b19, la prueba Windows usó `examples/sdk/mixer-sends/two-sends.ostfp`. Guardó la escala propuesta, recargó mediante otra conexión y cotejó hashes del manifiesto y Production Session. Conservó los bytes WAV, vínculos de IDs, regiones y configuración de mezcla. Deshacer restauró exactamente el ZIP original. Pasó la sincronización nativa con Core independiente y OSTFP. Seguía guardar el proyecto con el host Python y comparar ambos lenguajes. No se verificaron DAW reales. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="実vst3の提案をcore保存undo同期につなぐ"></a>
## Conectar propuestas VST3 nativas al guardado, deshacer y sincronización de Core

Desde develop 2f631639, la interfaz común pide añadir una escala al VST3 de prueba y usa su propuesta para guardar, deshacer y Project Sync. Se rechazó aplicar de nuevo con una revisión antigua. Se comprobó la escala guardada y Core coincidió con el original tras deshacer. Dos instancias de sincronización se iniciaron aparte de la solicitud. Con cargador y VST3 recompilados pasaron 60 resultados de 30 casos del Editing Profile en dos hosts. Seguía extender la prueba a OSTFP con audio y cotejar el manifiesto y los miembros intactos. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="保存したcoreの編集とundoを実vst3のビューで照合"></a>
## Cotejar ediciones Core guardadas y deshacer en vistas VST3 nativas

Desde develop 3c7765aa, se añadió una escala a Core, se guardó en SQLite y se releyó por otra conexión. Dos instancias VST3 recibieron vistas de la partitura guardada. La suscripción reducida solo recibió notas seleccionadas y la otra recibió cambios armónicos. Tras deshacer, guardar y recargar, Core coincidió con sus bytes originales. Se recompilaron ejecutable y VST3 con LLVM-MinGW y se ejecutaron las pruebas de sincronización y partitura guardada. Seguía recibir una edición de escala por la interfaz común VST3. No se verificaron DAW reales. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="別プロセスの参加者を接続したまま購読を差し替え"></a>
## Reemplazar una suscripción con otro proceso aún conectado

Desde develop 2388fb69, el ejemplo JavaScript con SQLite cambió a un editor activo a solo lectura de secciones sin desconectarlo. El mismo canal rechazó lecturas, avisos y ediciones con la suscripción anterior y otro participante no pudo usar el ID nuevo. Tras deshacer descartó el título tardío y solo consultó secciones autorizadas. La revisión de guardado SQLite no avanzó. Pasó la prueba JavaScript entre procesos. Seguía conectar la prueba VST3 Windows a vistas de la partitura guardada. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="sdkで読み取り範囲と編集権限を同時に切り替え"></a>
## Reemplazar juntos alcance de lectura y permiso de edición en el SDK

Desde develop e56fcf78, hosts Project Sync y coordinadores JavaScript y Python incorporaron una API de reemplazo de suscripción. Tras recargar un título de SQLite, se cambió de edición a solo lectura de secciones. La suscripción antigua no pudo leer, recibir avisos ni editar. Tras deshacer se descartó el título tardío y solo se consultaron secciones. Un alcance inválido conservó la suscripción anterior. Pasaron la compilación TypeScript, 83 pruebas JavaScript y 72 Python, ambos ejemplos y la revisión de API en cuatro idiomas. No se verificaron DAW de terceros. Seguía reemplazar con otro proceso conectado. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

<a id="実vst3の購読を切り替えたときに旧通知を破棄"></a>
## Descartar un aviso antiguo al cambiar una suscripción VST3 nativa

Desde develop 3f421ebf, una prueba de VST3 en Windows cambia el permiso al nuevo proyecto mientras espera un aviso de revisión 4 del anterior. El host descartó el aviso y la fuente revocada rechazó la lectura. Tool leyó secciones nuevas en revisión 1 y las actualizó tras el aviso de revisión 2. Pasaron el VST3 recompilado con LLVM-MinGW y las pruebas unitarias C++. Los DAW de terceros seguían sin verificar. Faltaba interoperabilidad con control, guardado y deshacer del host real. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

<a id="管理役が停止しても保存前の記録から結果を照会"></a>
## Consultar el resultado del guardado tras detenerse el coordinador

Desde develop 51072729, JavaScript y Python consultan guardados con SHA-256 y longitud en bytes. Se registró la operación en SQLite antes de guardar y se detuvo el coordinador JavaScript justo antes o después de confirmar para verificar la recuperación desde otro proceso. Con confirmación se obtuvo la revisión original. Sin registro siguió sin confirmarse incluso si otro coordinador guardó después bytes idénticos. Se ejecutaron la compilación TypeScript, pruebas específicas, ejemplos de consulta cruzada y el ejemplo JavaScript entre procesos. No se verificaron DAW reales ni recuperación de archivos generales. Seguía cambiar el alcance autorizado en la prueba nativa `sdk/cpp/tests/tools_project_sync_vst3.cpp`. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

<a id="javascriptとpythonで同じsqliteの保存記録を照合"></a>
## Cotejar los mismos recibos de guardado SQLite en JavaScript y Python

Desde develop cc5d0a7d, procesos JavaScript y Python abren por turno el mismo archivo SQLite. Guardan la misma partitura con IDs de operación distintos y verifican la revisión guardada por el otro. Repetir la misma operación mantiene la revisión 2. No se verificaron DAW reales ni recuperación de guardados en archivos generales. Seguía persistir la identidad antes de guardar en `examples/sdk/daw-extensions/shared-session-processes.mjs` y comprobar que el recibo pueda consultarse si el coordinador se detiene antes de responder. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

<a id="保存応答を失ってもsqliteの操作記録から確定を確認"></a>
## Confirmar un guardado desde el registro SQLite tras perder la respuesta

Desde develop 1dc96a70, los adaptadores SQLite de JavaScript y Python confirman juntos el punto de control y el recibo de guardado. El ejemplo JavaScript perdió la respuesta y confirmó el guardado original en una consulta sin reenviar. Recuperó la revisión de esa operación incluso tras un guardado posterior de otro coordinador. Ambos lenguajes verificaron IDs de operación distintos y reversión atómica si falla el recibo. Pasaron TypeScript, 83 pruebas JavaScript, 72 Python y la revisión de referencias en cuatro idiomas. No se verificaron DAW reales ni archivos generales. Seguía leer los mismos recibos SQLite desde JavaScript y Python. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

<a id="管理役が同じ保存先を使うときの上書き競合を検証"></a>
## Verificar conflictos al sobrescribir cuando varios coordinadores comparten destino

Desde develop 5f856bc8, una prueba rechaza la sobrescritura del coordinador antiguo si otro guarda primero en SQLite. Detectó el conflicto aun cuando el otro proceso restauró los bytes originales, pues la revisión había avanzado. Conservó la revisión 3 de edición y el contenido y revisión más recientes del almacén. Se ejecutaron el ejemplo JavaScript de procesos separados y los ejemplos compartidos en ambos lenguajes. No se verificaron DAW reales ni guardado condicional de archivos generales. Seguía perder la respuesta justo tras confirmar y consultar el guardado antes de reintentar. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

<a id="管理役の再起動後に保存済みスコアから復帰"></a>
## Recuperar una partitura guardada tras reiniciar el coordinador

Desde develop 452f9f8e, el ejemplo JavaScript se ejecutó en procesos coordinadores separados. Restauró byte a byte la partitura de revisión 2 de SQLite y la edición no guardada de revisión 3 no reapareció. Se rechazó la suscripción anterior y una nueva comenzó en revisión 1. La revisión SQLite no cambió al recuperar. Pasaron el ejemplo entre procesos y los ejemplos compartidos en ambos lenguajes. No se verificaron DAW reales. Seguía comprobar el conflicto cuando otro coordinador guarda primero en el mismo SQLite. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

<a id="daw拡張機能の共有セッションを独立プロセスで検証"></a>
## Verificar una sesión compartida de extensiones DAW en procesos separados

Desde develop 0a728950, el ejemplo JavaScript separa el editor y el efecto. Tras editar el título, el efecto releyó solo los tiempos de sección en la última revisión. Se rechazaron el ID de suscripción de otro proceso, ediciones sin permiso y una vista antigua demorada. Reabrir la sesión en memoria exigió otra suscripción. Se ejecutaron la prueba entre procesos en JavaScript y los ejemplos existentes en ambos lenguajes. Seguía reiniciar el coordinador en otro proceso y recuperar la partitura SQLite guardada. Los DAW reales y la publicación formal seguían pendientes. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="取消応答を失っても状態照会で受付を復元"></a>
## Recuperar por consulta la aceptación de una cancelación tras perder la respuesta

Desde develop eb613209, los SDK TypeScript/JavaScript y Python devuelven la aceptación de cancelación registrada por el proveedor. HTTP local autenticado en JavaScript y un adaptador local Python reprodujeron la pérdida de respuesta justo tras guardar en SQLite. Consultar tras reconectar mostró la aceptación sin reenviar la generación o cancelación ni cambiar la revisión del almacén. Se ejecutaron la compilación TypeScript, 9 pruebas JavaScript y 5 Python de Generation Exchange y tres ejemplos de conexión por lenguaje. Servicios y DAW reales y almacenamiento distribuido seguían sin verificar. Seguía separar en procesos a los participantes de `examples/sdk/daw-extensions/shared-session.mjs`. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="復帰した生成ジョブの状態照会と取消を認証付きhttpで検証"></a>
## Verificar el estado y la cancelación de un trabajo recuperado por HTTP autenticado

Desde develop 6a906c54, el proveedor de referencia JavaScript admite consulta y cancelación. Rechazó peticiones sin permiso, fuera de alcance o de otro usuario. Revocar justo antes de escribir en SQLite conservó la revisión. Una cancelación válida registró la aceptación y la consulta devolvió `cancelled` solo después de confirmarse el procesamiento. Se ejecutaron los ejemplos de reinicio y las pruebas de Generation Exchange en ambos lenguajes. Servicios y DAW reales y almacenamiento distribuido seguían sin verificar. Seguía recuperar la aceptación por consulta tras perder la respuesta después de guardar en SQLite y volver a autorizar. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

<a id="認証付きhttpで再起動後の生成ジョブに復帰"></a>
## Recuperar un trabajo de generación tras reiniciar mediante HTTP autenticado

Desde develop 31a2f7cf, los SDK de proveedor TypeScript/JavaScript y Python incorporaron una función para comprobar la autorización de recuperación. Pasaron la compilación TypeScript, 9 pruebas JavaScript y 5 Python de Generation Exchange y ambos ejemplos de reinicio. HTTP local en JavaScript recuperó el mismo trabajo con una nueva autorización y rechazó caducidad, revocación durante la consulta, otro proveedor, ámbito de canción o usuario y bytes distintos. La recuperación no reenvió la solicitud ni cambió la revisión SQLite. Seguían sin comprobar la autenticación real y los DAW reales. Seguía añadir consulta y cancelación autenticadas a `examples/sdk/daw-extensions/generation-ai-restart.mjs` y verificar que tras revocar no se guarda la cancelación. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

<a id="クライアント再起動後も生成依頼を再送せずに復帰"></a>
## Recuperar solicitudes de generación tras reiniciar el cliente sin reenviar

Desde develop 55969c55, el SDK guarda la identidad de la solicitud antes de enviarla y consulta el trabajo existente con una autorización nueva y los bytes originales. Los ejemplos TypeScript/JavaScript y Python arrancaron clientes separados y recuperaron el mismo trabajo tras perder la respuesta de aceptación, sin reenviar ni actualizar el destino. Se rechazaron la recuperación con otro sujeto autenticado o bytes distintos y el envío duplicado de una solicitud guardada. Seguía verificar revocación y reautorización con transporte autenticado. La publicación formal del SDK seguía en espera. [Diagrama e instrucciones](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

<a id="apiリファレンスの一覧を表に統一"></a>
## Unificar los listados de referencia de API en tablas

Desde develop 32f69639, las páginas por categoría, A–Z y área de TypeScript, JavaScript, Python, C++ y Rust usan tablas con el nombre de API, cuándo usarla y qué ofrece. Los miembros públicos y los índices de declaraciones también usan tablas. Se regeneraron las cuatro ediciones y se verificó la coincidencia de descripciones en GFM entre categorías y A–Z. La categoría Lite japonesa se renderizó a ancho de escritorio y móvil. El cambio abarcó documentación y generación. El trabajo del SDK continuó con la recuperación de la conexión de IA tras reinicio. [Referencia de API](../../../../sdk/reference/README.es.md)

<a id="受理応答を失った生成依頼を再送せずに復帰"></a>
## Recuperar una solicitud de generación sin reenviarla tras perder la respuesta de aceptación

Desde develop 7dd51505, TypeScript/JavaScript y Python pueden consultar un Submission guardado en solo lectura. El proveedor de referencia SQLite perdió la respuesta tras aceptar la solicitud y el cliente reconectó al mismo trabajo. Se rechazaron contenidos Submit distintos, otro solicitante o respuestas de otro mensaje. La recuperación no emitió otro Submit ni actualizó el destino. Seguía restaurar el vínculo entre autorización y solicitud tras reiniciar el cliente. Servicios y DAW reales seguían sin verificar. La publicación formal del SDK seguía en espera. [Diagrama y procedimiento de recuperación](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="sdkのai接続管理をgeneration-exchange-11へ接続"></a>
## Conectar la gestión de IA del SDK con Generation Exchange 1.1

Desde develop c30c1448, TypeScript/JavaScript y Python incorporaron un adaptador de Submit fijo. Con mensajes reales, un proveedor de referencia SQLite verificó discrepancias con bytes aprobados, rechazo de otros IDs de respuesta o solicitantes, prevención de reenvíos tras reconectar y estados de cancelación rechazada, aceptada y confirmada. Autenticación real, red, DAW reales y reinicio del coordinador seguían sin verificar. Seguía recuperar el mismo trabajo tras perder la respuesta de aceptación. La publicación formal del SDK seguía en espera. [Flujo de mensajes y reproducción](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="overviewのai接続図とsdkの共通接続管理"></a>
## Enlazar diagramas de IA desde la visión general y compartir la gestión de conexión en el SDK

Desde develop 6788d9a5, la visión general enlaza a diagramas en cuatro idiomas y TypeScript/JavaScript y Python incorporaron un gestor para el mismo proceso. Un proveedor simulado comprobó envíos fuera de alcance, otros llamantes, respuestas tras desconectar, envíos duplicados, consulta del mismo trabajo tras reconectar y cancelación pendiente frente a confirmada. Seguía conectar el adaptador con mensajes de Generation Exchange. Autenticación del proveedor, conexión a DAW reales y recuperación tras reiniciar seguían sin verificar. La publicación formal del SDK seguía en espera. [Diagrama](../../../OVERVIEW.es.md#generation) · [Ejemplo de referencia](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

<a id="ai接続切断を共通仕様として草案化"></a>
## Redactar un contrato común de conexión y desconexión de IA

Desde develop 3d466939, el borrador ilustrado cubre conexión de IA para DAW y extensiones, permiso de envío, adopción de candidatos, desconexión, cancelación y reconexión a un trabajo existente. Se cotejaron los diagramas y la navegación en cuatro idiomas. Los cambios del SDK y las conexiones reales quedaron fuera de esta etapa. El siguiente paso era reproducir revocación, descarte de respuestas tardías, confirmación de cancelación y reconexión al mismo trabajo con un proveedor simulado. [Borrador de conexión y desconexión de IA](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

<a id="overviewの全体図にostf非対応dawでの利用経路を追加"></a>
## Añadir a la visión general la ruta para DAW sin soporte OSTF

Desde develop 95535fa3, la visión general y sus diagramas en cuatro idiomas muestran cómo Core u OSTFP externo pasa por un plugin compatible y entrega audio al DAW. Describen el coordinador cuando hay varios participantes y el host compatible que confirma cambios de OSTF Tools. Se renderizaron cinco diagramas para comprobar el encaje del texto y la navegación. Fue un cambio de documentación. La prueba de referencia entre productos seguía en curso. [Visión general de OSTF](../../../OVERVIEW.es.md#daw-extensions)

<a id="ostf非対応dawで使うプラグインの動作を図解"></a>
## Ilustrar el uso de plugins en DAW sin soporte OSTF

Desde develop 145ac026, los diagramas muestran cómo sintetizar voces desde OSTF externo, avisar de revisiones y deshacer en sesiones compartidas y resolver conflictos de destino. Se renderizaron doce diagramas en japonés, inglés, español y chino simplificado y se comprobaron desbordamientos y solapamientos. El borrador, la visión general y la guía Tools enlazan a las ilustraciones. Fue un cambio de documentación. La comunicación entre productos y la sobrescritura condicional de archivos generales seguían pendientes. [Guía ilustrada](../../../guides/es/external-ostf.md)

<a id="ostf非対応daw向けの共有セッションをsdkに実装"></a>
## Implementar sesiones compartidas en el SDK para DAW sin soporte OSTF

Desde develop b6f74bd2, TypeScript/JavaScript y Python incorporaron un coordinador de sesiones compartidas. Con una partitura Core, se verificaron lecturas según permisos, rechazo de propuestas antiguas y duplicadas, confirmación, deshacer y rehacer, conflicto de guardado entre conexiones SQLite y exportar un .ostf con otro nombre. Se actualizaron diagramas, índice público de API, referencia y ejemplo. DAW reales, comunicación entre productos y sobrescritura condicional de archivos generales seguían sin verificar. El siguiente paso era separar procesos y vincular suscripciones a conexiones para comprobar revocación y reconexión. La publicación formal del SDK seguía en espera. [Diagramas y reproducción](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

Pasaron la compilación de TypeScript, 14 pruebas existentes de Tools, 12 de Tools en Python, el ejemplo de lectura y sincronización, la regeneración y comparación del índice público de API y las comprobaciones de enlaces de la especificación y los ejemplos.

<a id="ostf非対応dawでのファイル保存とプラグイン間共有を策定"></a>
## Definir guardado y uso compartido entre plugins en DAW sin soporte OSTF

Desde develop 7009b07f, el borrador describe importación independiente, intercambio de archivos y sesiones compartidas, participación explícita con un coordinador, edición y deshacer, conflictos de guardado y conservación de recursos referenciados. Se comprobaron la navegación en cuatro idiomas y el JSON de progreso. SDK, transporte y guardado externo seguían sin verificar. El siguiente paso era reproducir un conflicto con dos clientes de referencia y el coordinador siguiendo las pruebas del borrador. [Borrador de sesión compartida](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

<a id="daw拡張機能の読み取り同期プロファイルを具体化"></a>
## Precisar el perfil de lectura y sincronización de extensiones DAW

Desde `develop` en `02997877`, el borrador definió las operaciones de solicitar, conceder, leer y cerrar de la revisión 1, los intervalos en Source Tick, las vistas parciales y la revocación. Se compiló TypeScript SDK 0.12.0-dev.0. `node examples/sdk/daw-extensions/read-sync.mjs` verificó importación separada, lectura independiente de letra y secciones, confirmación y deshacer, descarte de respuestas antiguas, revocación, reconexión y una vista vacía válida. También pasó el ejemplo de sincronización de Tools.

La síntesis vocal y el procesamiento de audio reales, el transporte VST3 y M4L y la escritura en el host seguían sin comprobar. El siguiente paso era revisar el contrato de lectura en `sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp` y reproducir alcance, respuestas antiguas y revocación en un cliente nativo de referencia independiente. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md)

<a id="daw拡張機能のostf相互運用を草案化"></a>
## Redactar la interoperabilidad OSTF de extensiones DAW

Desde `develop` en `a5d84237`, el borrador definió importación, lectura del host, sincronización y propuestas de edición. Abarca instrumentos vocales, efectos y M4L, con permiso de lectura, cambios de estado en reproducción, confirmación y deshacer por el host. Se comprobaron la navegación en cuatro idiomas, los enlaces relativos entre borrador y guía y la sintaxis de STATUS.json. Los cambios del SDK y la ejecución de nuevas conexiones quedaron fuera de esta etapa. El siguiente paso era verificar lectura y sincronización de instrumento y efecto en el mismo proyecto según la matriz de conformidad.

[Borrador de interoperabilidad de extensiones DAW](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

<a id="ostf-toolsの仕組みを5枚の図で解説"></a>
## Explicar OSTF Tools en cinco diagramas

Se ilustraron en cuatro idiomas el descubrimiento y la negociación, la confirmación, la sincronización, el transporte VST3 y el almacenamiento.

[Cómo funciona OSTF Tools](../../../OVERVIEW.es.md#tools)

<a id="ostf-toolsの同期クライアントをsdkに実装"></a>
## Implementar el cliente de sincronización de OSTF Tools en SDK

A la parte de TypeScript y la herramienta de Python se añadió la revisión basada en las últimas modificaciones, la destrucción de las respuestas antiguas y la desactivación de la vista durante el corte. En ambos idiomas se ha realizado la misma edición de harmony con Undo y se ha asegurado de que las respuestas antiguas o otras respuestas de suscripción no entran en la vista de visualización. En realidad, VST3 también confirmó el rechazo de las respuestas antiguas, notificaciones repetidas y la reconectividad que cambió los permisos de lectura. La liberación oficial está reservada.

[Procedimiento de sincronización de la parte Tool.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

<a id="ostf-toolsの同期ホストをsdkに実装"></a>
## Implementación de hostes de sincronización de OSTF Tools en SDK

Añadió en TypeScript y Python un abono, notificaciones de modificación y snapshots con el alcance de lectura. A pesar de editar la harmonía, la harmonía interna se actualizó mientras mantenió la elección del lado de la nota, y Undo confirmó que llegará como una nueva modificación en ambos idiomas. La liberación oficial está reservada. Abriendo el mismo VST3 en Windows en dos instantes, se confirmó que las vistas se actualizan tanto en Editar como en Undo. Se mantendrá la confirmación en una DAW independiente.

[Proyecto de tiempo simultáneo.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="開いているostf-toolsのプロジェクト同期を策定"></a>
## Sincronización del proyecto de OSTF Tools abierto

Añadió especificaciones para notificar los cambios en el mismo proyecto a todas las herramientas que están abonadas, sin importar la gama de pantalla. Cada herramienta actualiza automáticamente los datos de fondo autorizados y no puede confirmar las sugerencias antiguas. El procesamiento de suscripción de SDK y la conexión con VST3 no se han implementado.

[Proyecto de tiempo simultáneo.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="第三者daw向けの受け入れ手順を公開"></a>
## Publicado el procedimiento de aceptación para la tercera parte DAW

Conectó a los huéspedes externos al examen común de VST3 real, para que pudiera conectar el almacenamiento, la redimensionamiento y la Undo de DAW. Se conectó al anfitrión de referencia a la entrada exterior para comprobar el testador. Los resultados de conformidad de la DAW de terceros se obtendrán realizando el mismo examen en el adaptador de la DAW.

[Procedimiento de prueba de terceros DAW](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

<a id="実vst3の共通提案とsqliteのundoを検証"></a>
## Recomendaciones comunes de VST3 real y verificación de Undo de SQLite

Anónimo Windows VST3 recibió tres propuestas de operaciones en el IID común, comparado con un solo Core y OSTFP. En Python, el anfitrión de referencia reconectó SQLite y confirmó la negativa a la modificación antigua, la consistencia original después de Undo y el mantenimiento de un proyecto distinto. En la DAW de terceros, se mantiene un trabajo para ver la misma entrada de prueba en la edición real y conectarse a Undo.

[Reproducción de los exámenes VST3](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

<a id="共通のostf-toolで2つの参照ホストを照合"></a>
## Con una herramienta de OSTF común, conectar a dos anfitriones de referencia

Se conectó la misma herramienta de prueba a los anfitriones de referencia de JavaScript y Python para comparar el resultado individual con la edición, la re-lead y la Undo en OSTFP. A continuación, se verifica la transferencia de plugins reales de la propuesta común y la conexión de almacenamiento de DAW independiente a Undo.

[2 Procedimiento de restauración del anfitrión.](../examples/sdk/tools-editing/README.md)

<a id="ostf-tools編集プロファイルを策定"></a>
## OSTF Tools para crear perfiles de edición.

Dos DAW definieron un contrato común para la operación de notas de la misma herramienta y para la confirmación, el almacenamiento y la reincorporación de los adicionamientos de audio. A continuación, conectar la ruta común al anfitrión de referencia y comparar los resultados de 2 anfitriones utilizando la misma herramienta y la entrada.

[Editar el perfil](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

<a id="フリーズと解除の保存仕様"></a>
## Conservación de frío y descarga.

Definición del estado de congelación de la Sesión de Producción, referencia a los renderes y cambio para mantener el track original, desactivar y tratar en caso de fracaso. El examen se realiza en piezas de esquema JSON. La implementación de SDK y el examen de movimiento de voz real son los siguientes proyectos.

[Freezer especificaciones](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="json構造図を4言語化し形式一覧と照合"></a>
## Localizar los diagramas JSON en cuatro idiomas y revisar la cobertura de formatos

Se generaron diagramas completos en inglés, japonés, español y chino simplificado. El índice abarca 19 familias y siete puntos de entrada JSON fijos. A los 57 esquemas se añadieron 13 borradores de desarrollo y un diagrama de los mensajes de ejecución de OSTF Tools.

Se confirmaron los mismos números de fila y destinos de referencia en los cuatro idiomas. El cambio documental no incluyó pruebas de ejecución del SDK. Las futuras modificaciones de esquemas deben actualizar también las traducciones y los diagramas.

[Abrir los diagramas JSON completos](../../../OVERVIEW.es.md#schema-trees)

<a id="全jsonパラメーターを仕様書の画像として図示"></a>
## Diagramar todos los parámetros JSON en imágenes

Las imágenes estáticas incluyen la jerarquía completa, las explicaciones y las referencias numeradas. El índice enlaza cada formato y el mapa de referencias.

[Diagramas JSON estáticos](../../../images/schema-diagrams/README.md)

<a id="全jsonパラメーターの参照ツリーを生成"></a>
## Generar árboles JSON enlazados desde los esquemas

El generador produce árboles navegables para la edición actual. El paquete opcional agrega todos los esquemas fijados en la base 5.4.

[Árboles de parámetros JSON](../../../OVERVIEW.es.md#schema-trees)

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## Diagramas de MIDI, notación y plugins

Seis diagramas cubren MIDI 2.0, expresión, DAWproject, MusicXML, signos y estado de plugins. La propuesta conserva los signos y documenta las decisiones de reproducción.

[Diseño de conversión y reproducción](../../../guides/es/score.md#format-exchange)

<a id="歌唱データと歌唱ソフトへの受け渡しを図解"></a>
## Ilustrar datos vocales e intercambio con editores

Tres figuras muestran la línea vocal, los controles y el intercambio con Synthesizer V y VOCALOID. La conversión nativa y la prueba de ida y vuelta quedan por verificar.

[DAW](../../../guides/es/score.md#vocal-arrangement)

<a id="曲とdawの保存項目を図示"></a>
## Mostrar el JSON de la canción y el proyecto

El diagrama usa un ejemplo real para mostrar ticks, notas relativas al clip, frames de audio y vínculos ZIP. También incluye transporte, repeticiones, tomas y automatización.

[DAW](../../../OVERVIEW.es.md#song-storage)

<a id="トラックからミキサーへの接続を図示"></a>
## Seguir los datos hasta el mezclador

El diagrama en cuatro idiomas relaciona pista, MIDI, voz, dispositivos, entrada grabada, controles y buses. El ejemplo incluye una salida directa y un envío del mismo canal.

[DAW](../../../OVERVIEW.es.md#track-connections)

<a id="2つのチャンネルから同じバスへ送る"></a>
## Enviar dos canales al mismo bus

La melodía y la grabación tienen un envío al mismo bus paralelo. Usa un ID único en todo el mezclador, también para envíos desactivados. El informe indica la entrada repetida con duplicate-send-id.

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="歌唱レーンとサーバーでの呼び出しを図示"></a>
## Mostrar carriles vocales y peticiones al servidor nativo

El panorama muestra melodía, coros, letra visible y pronunciación junto a sus campos. C++ abre un paquete OSTFP y Rust abre un archivo Core. Ambos devuelven el título y las pistas al navegador.

[Pistas del DAW](../../../OVERVIEW.es.md#daw-tracks) · [Ruta de la petición](../../../OVERVIEW.es.md#choose-sdk)

<a id="dawのトラックとマスターの保存先"></a>
## Dónde se guardan las pistas del DAW y el máster

La guía ilustrada relaciona cinco carriles del DAW con Lite, Core y Production Session. En el proyecto con producción, la melodía y la grabación van al mismo máster. El paquete con solo Core no lleva documento de producción. En Windows, ambos ejemplos nativos, C++ y Rust, leyeron el mismo título y la misma pista sin interfaz gráfica. La aplicación ofrece la interfaz web.

Los dos diagramas se renderizaron en cuatro idiomas y se comprobó que el texto cabe en sus paneles. La lectura del tempo original de Core superó los cinco trabajos de CI en Windows, Linux y macOS.

[DAW](../../../OVERVIEW.es.md#daw-tracks) · [SDK](../../../OVERVIEW.es.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## Situar un límite de audio con el tempo guardado

En Windows, los ejemplos de C++ y Rust superaron cada uno 65 pruebas, incluida la comparación con fracciones calculadas a partir de los decimales originales y el rechazo de entradas no válidas. El ejemplo C++ de identificación de grabaciones también superó sus 54 pruebas tras compartir el lector de archivos.

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

<a id="オーディオの選択境界で端数フレームを保持する"></a>
## Conservar las fracciones de trama al seleccionar audio

Rust leyó los tempos decimales originales y midió 441/10 tramas para un tick y 63504/1 para dos pulsos a 44100 Hz. En Windows pasaron 22 pruebas de biblioteca y se omitieron diez que requieren archivos externos. El ejecutable coincidió con 112 vectores de referencia de C++ y 72 duraciones calculadas independientemente con fracciones.

Los cinco trabajos de CI de la enmienda de extensiones Lite pasaron en Windows, Linux y macOS. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

El resumen de C++ guarda el tempo como double y calcula la fracción exacta para ese valor. A 480 PPQ y 44100 Hz, un tick a 120.1 BPM da 64651283713228800/1408547695956241 con el resumen de C++ y 55125/1201 al leer los bytes originales en Rust. A 120 BPM ambos dan 735/16.

<a id="liteの曲を-ostfl-で保存する"></a>
## Guardar una canción Lite como .ostfl

En la rama develop de 6.0 las canciones Lite nuevas se guardan con `.ostfl`. Los ejemplos de 5.4 con `.ostfl.json` se siguen abriendo. Solo cambia el nombre del archivo.

Ambos SDK expandieron los cinco ejemplos renombrados y el de 5.4 con el mismo contenido musical. En los seis casos, la CLI de Python conservó ese contenido en la ida y vuelta. Los cinco archivos renombrados conservaron su SHA-256.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## Medir una selección con la versión preliminar de Rust

La versión preliminar de Rust midió 1,44 segundos para dos pulsos a 62,5 y 125 BPM. En Windows pasaron 20 pruebas de biblioteca y se omitieron diez que requieren archivos de prueba externos.

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## Probar dos compases en 3/4

Ambos SDK instalados expandieron los dos compases ilustrados en 3/4 y recuperaron los mismos datos musicales. El informe de la CLI de Python coincidió con los bytes de entrada y salida. Nueve casos por implementación cubrieron claves duplicadas, redondeo, ID modificados, notas que sobrepasan la sección y las diferencias entre el idioma de la canción y el de la letra.

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

<a id="曲を切り替えても変換元を特定する"></a>
## Conservar el URI de origen al cambiar de canción

Se probaron las cinco conversiones públicas de JavaScript y un rechazo de proyecto. Los URI se leyeron mediante getters heredados. Tras seleccionar otro archivo, cada informe conservó la selección inicial y la ruta del score dentro del proyecto.

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [De Core a Lite](../../../guides/es/score.md#lite-projection)

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## Elegir la exportación según el archivo abierto

Los dos SDK declaran ofertas limitadas distintas para un score independiente y para un proyecto que solo contiene el score. Las dos pruebas de declaración y selección pasaron en cada lenguaje. Las pruebas de CLI que habían agotado el tiempo pasaron con los mismos paquetes instalados. Una comprobación de JavaScript mostró que cambiar de archivo durante la exportación podía asociar el URI nuevo con la huella del score anterior. El siguiente cambio conservará los URI del momento de la llamada.

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## Exportar cuatro acordes desde un proyecto que solo contiene el score

JavaScript y Python exportaron los cuatro acordes del score en music/rehearsal.ostf y registraron cada omisión autorizada. Las pruebas rechazaron omitir idiomas sin permiso, un ID de proyecto distinto y un documento adicional. Cada implementación calcula la huella sobre sus propios bytes de salida. Los tipos de TypeScript permiten consultar las omisiones del informe en modo estricto.

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

<a id="liteに書き出せないときに元の曲を残す"></a>
## Conservar la canción original si se rechaza la exportación Lite

Con permiso para omitir solo el subtítulo, ambos SDK anteriores devolvían la ruta de idiomas sin un informe de rechazo. Los SDK en desarrollo conservan en el informe la identidad del original, la política solicitada y el motivo restante. Pasaron tres pruebas específicas en JavaScript y tres en Python. Los cuatro manuales reutilizan la figura de esta progresión. El siguiente paso aplicará la proyección explícita a proyectos que contienen solo el score, conservando la identidad del paquete y la ruta exacta del miembro.

En Windows el paquete npm y el wheel instalados devolvieron el mismo informe de rechazo. El score y el informe de ejemplo pasaron sus respectivos esquemas. En un proyecto con solo el score, ambos lectores estrictos identificaron el archivo y localizaron el subtítulo y los idiomas en el miembro anidado.

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [De Core a Lite](../../../guides/es/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## Usar el validador instalado durante toda la verificación

El ejemplo PCM mixto y el intercambio de auditorías pasaron los cinco trabajos en d15fae7c. En 9b6edad0 la nueva prueba aislada intentó ejecutar el validador del árbol fuente, sin compilar en Linux. La prueba corregida usa el validador de la instalación npm para comprobar tanto el grafo como la auditoría.

Con la prueba corregida pasó la verificación local de los paquetes en Windows. El titular ha limitado esta ejecución al desarrollo en develop. La publicación queda aplazada.

Para el siguiente hito de Lite se reprodujo la falta del informe de rechazo: se pidió omitir solo el subtítulo de una canción que también tenía idiomas. Se obtuvo la ruta de idiomas, pero ningún informe identificó la entrada. La siguiente prueba comprobará la identidad de entrada, la política solicitada, la causa del rechazo y la ausencia de salida Lite.

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Conservar diferencias pequeñas en el RMS y preparar el candidato

En d15fae7c, 33 diferencias máximas seguidas de 34 diferencias de un paso dieron un RMS de 1.4036199695327995. Invertir los pares cambiaba el veredicto con una tolerancia de 1.4036199695328. Tras la corrección, ambos SDK dieron 1.4036199695328022 en los dos órdenes, igual que el cálculo independiente con enteros y Decimal. La prueba completa de observaciones también se ejecuta con los paquetes instalados.

Verifica el candidato SDK 0.11.0 desde el commit limpio. Coteja las identidades, capacidades, ambos ejemplos PCM y la auditoría bidireccional en los tres sistemas de CI. Inspecciona el ZIP fuente y sus sumas. Una vez fijado el candidato, continúa con una operación pendiente del plan.

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## Intercambiar una auditoría de canales incompatibles

En Windows, cada SDK instalado emitió una auditoría de un proyecto de prueba con una toma estéreo de 24 bits y una referencia mono de 16 bits. Cada validador comprobó el registro del otro SDK, incluidas las identidades del proyecto y de las dos grabaciones, y rechazó seis entradas inválidas. No se calculó un pico ni un RMS. Las guías en cuatro idiomas ilustran por qué el recuento de canales impide comparar los dos cuadros.

La CI de dedc7a76 detectó tres páginas de API generadas que aún enlazaban con la prueba anterior en vez del nuevo ejemplo ejecutable. Se regeneraron las páginas y sus traducciones. Sigue comprobar la distribución desde el código limpio y fijar el candidato con el alcance actual.

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/es/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
