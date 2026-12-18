<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-032.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-032.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-032.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-032.md)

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

[Todos los registros](PROGRESS.md) · 3101–3200

<a id="wasapiのパケット時刻で欠落と波形差を区別"></a>
## Distinguir tramos no observados y diferencias PCM con las marcas de tiempo

En la captura divergente, el marcador se mantuvo separado por el equivalente a 48000 fotogramas en el reloj QPC. En el PCM concatenado apareció 1440 fotogramas antes en el tercer ciclo y 3840 en el cuarto. La comparación con el máster simultáneo de los tres primeros ciclos localizó 1440 fotogramas no observados y 64 recibidos con diferencias. Los otros 142496 coincidieron exactamente. El control continuo coincidió en los 144000 fotogramas.

<a id="マスター挿入エフェクトの出力も同時に照合"></a>
## Comparar la salida del efecto maestro en la misma medición

Un efecto CLAP con ganancia unitaria en la pista maestra de un DAW independiente aportó una tercera observación junto al instrumento y WASAPI. En cuatro mediciones completas, las tres formas de onda coincidieron exactamente y no se repitieron los desfases anteriores. Los controles que modificaron por separado el audio maestro y el de WASAPI fueron rechazados con el punto afectado y el primer fotograma distinto.

<a id="ループ波形のずれをインストラメントの後段まで絞り込み"></a>
## Localizar la diferencia del bucle después del instrumento

La salida del callback CLAP y el audio del proceso WASAPI se capturaron simultáneamente. En las tres mediciones completas, el PCM del callback coincidió con la referencia. En dos, la captura del proceso divergió en el segundo ciclo. El verificador indica la etapa donde difiere la forma de onda y rechaza los archivos PCM truncados. Aún queda por determinar si el desfase surge en la mezcla o la captura.

<a id="発音が残る区間を実際のdawでループ"></a>
## Medir un bucle nativo del DAW que cruza notas en curso

Un DAW independiente recorrió tres ciclos medidos a 48 kHz entre los fotogramas 12001 y 60000 inclusive. Cada C5 comenzó en 48000 y recibió Note Off con el mismo ID al volver a 12001. Tras la breve liberación, no se reconstruyó el A4 y hubo silencio hasta el siguiente C5. El segundo y el tercer ciclo coincidieron exactamente en PCM estéreo. La prueba rechazó un Note Off de otro ciclo y una forma de onda alterada.

El PCM de los ciclos correspondientes coincidió exactamente en dos de las tres mediciones. La restante registró los mismos tiempos de eventos, pero produjo audio en el intervalo que debía ser silencioso, en el fotograma 47041 del segundo ciclo. Se informa de la primera diferencia en las coordenadas de la canción y de la captura.

<a id="再生中に発音中のインストラメントを切り替え"></a>
## Cambiar instancias de instrumento activas durante la reproducción

Un DAW independiente ejecutó dos instancias y cambió ambas compuertas CLAP en el fotograma 42026 a 48 kHz. Los 126025 fotogramas estéreo coincidieron exactamente con el empalme previsto en vivo, sin conexión y tras reabrir. El Note Off saliente en 45000 no afectó a la voz entrante con el mismo ID local. Enviar Note Off a esa voz en ese momento falló en las comprobaciones de eventos y audio.

<a id="無音の事前処理を任意のサンプル位置で開く"></a>
## Abrir la preparación silenciosa en una muestra exacta

Un DAW independiente procesó el instrumento desde el principio con un interruptor CLAP en la salida. A 48 kHz, las formas de onda en vivo, sin conexión y tras reabrir coincidieron con la referencia continua desde 12001 y 12003. Un proceso nuevo reprodujo el render guardado para 12001. El silenciamiento del mezclador para ese mismo punto abrió 479 fotogramas tarde en vivo y 287 sin conexión, y fue rechazado en el modo exacto.

<a id="発音中のシークでノートを復元しない経路を実測"></a>
## Medir un salto que no reconstruye una nota en curso

Un DAW independiente retrocedió en reproducción al fotograma 12000 a 48 kHz. La traza CLAP registró Note Off para A4 y ningún reinicio de esa nota. La salida del proceso WASAPI quedó en silencio tras una liberación de 480 fotogramas. Las muestras posteriores coincidieron exactamente con el render en frío desde la posición de salto. El C5 siguiente sonó en el fotograma 48000. El verificador rechazó un ID de nota alterado y una muestra alterada en el intervalo de silencio.

<a id="dawprojectの受け取り前に代替wavの欠落を検出"></a>
## Detectar la ausencia del WAV alternativo antes de recibir un DAWproject

El ejemplo devuelve diagnósticos distintos si la identidad del DAWproject está desactualizada o si falta el WAV alternativo incluido. Ambos rechazos conservaron todos los bytes de la entrada y los archivos preparados. Al importar directamente el proyecto incompleto, un DAW independiente informó del audio omitido y no creó ningún clip de audio.

<a id="ostfpの内蔵素材が欠落したときに宣言位置を特定"></a>
## Localizar declaraciones de recursos OSTFP incluidos que faltan

La revisión previa de Python y TypeScript distingue los miembros ZIP ausentes de las rutas declaradas dos veces. El diagnóstico incluye el campo de ruta del manifiesto y el ID del recurso o documento complementario. Se conserva el código de error. La exportación a DAWproject rechazó entradas sin el WAV de origen, el WAV alternativo o el estado nativo y conservó byte por byte el OSTFP y la exportación previa.

<a id="必須プリセットの照合に失敗しても既存のwavを保持"></a>
## Conservar el WAV existente cuando falla la verificación del preajuste obligatorio

Los SDK instalados de Python y JavaScript volvieron a verificar la transferencia OSTFP. Los nuevos controles confirman que un preajuste obligatorio ausente o un hash incorrecto devuelve el mismo diagnóstico si ya hay un WAV, y conserva todos los bytes del OSTFP original y del WAV existente.

<a id="2つの独立dawで同じtool提案を照合"></a>
## Verificar la misma propuesta de Tool en dos DAW independientes

En Windows x64, dos DAW independientes usaron el mismo descriptor del Tool, solicitud, propuesta y candidato Core mediante scripts auxiliares. En ambos se verificaron el guardado nativo, la reapertura en otro proceso y deshacer. La nota seleccionada pasó de 100 a 90 y la otra conservó 96. Una edición concurrente a 101 provocó el rechazo de la propuesta anterior. Una sola acción nativa de deshacer en el segundo anfitrión revirtió esa edición. El siguiente paso es verificar el diagnóstico de datos ausentes y la conservación del original al transferir OSTFP con recursos, preajustes y renders alternativos.

<a id="独立dawでtoolのベロシティ提案を保存再読込"></a>
## Guardar y reabrir una propuesta de velocidad de Tool en un DAW independiente

El puente preparó en Core una propuesta de velocidad acordada y la aplicó a la toma MIDI correspondiente con la API de edición de un DAW independiente. Guardar y reabrir conservó el cambio de 100 a 90 y la otra nota en 96. Deshacer devolvió la primera nota a 100. Una edición concurrente a 101 provocó el rechazo de la propuesta obsoleta. El verificador comprueba la propuesta del Tool, el candidato, las observaciones del DAW y las identidades de los proyectos guardados.

<a id="原本と同じバイトに戻った後も古いプレビューを拒否"></a>
## Rechazar vistas previas obsoletas tras restaurar los bytes originales

El anfitrión SQLite de referencia guardó una edición concurrente tras la vista previa y luego restauró los bytes originales. Rechazó la propuesta de la revisión 1 en la revisión 3 sin añadir una entrada de deshacer. Tras reabrir el almacén, una vista previa nueva permitió aplicar la misma propuesta. Deshacer recuperó los bytes originales en la revisión 5. Las capturas SQLite conservadas verifican tres operaciones tanto para Core independiente como para OSTFP.

<a id="ostf-toolsで古くなったプレビューの適用を拒否"></a>
## Rechazar vistas previas obsoletas en OSTF Tools

Un nuevo control guarda una edición concurrente después de previsualizar un cambio de velocidad, una división de nota o una adición de escala. En Core independiente y OSTFP, la comprobación exige rechazar con base en el hash o la revisión de SQLite, conservar el proyecto concurrente y mantener la profundidad de deshacer. La evidencia conserva el candidato de la vista previa y el proyecto de trabajo observado al previsualizar.

<a id="ostfp補助文書の宣言と中身の不一致を特定"></a>
## Localizar discrepancias entre la declaración y el contenido de documentos complementarios OSTFP

La comprobación previa en Python y TypeScript distingue las discrepancias de formato y versión en el Manifest de las del documento enlazado o de su referencia de versión del Score. Los diagnósticos incluyen el ID del documento, la ruta del miembro y el puntero JSON. Los suplementos opcionales desconocidos se conservan con sus bytes originales.

<a id="ostfpの版不一致をフィールド単位で診断"></a>
## Diagnosticar versiones incompatibles de OSTFP por campo

La comprobación previa de OSTFP en Python y TypeScript distingue la versión del paquete, la versión del Score declarado en el Manifest y la versión del propio Score enlazado. Devuelve la ruta del miembro y el puntero JSON del campo incompatible. Si se bloquea la lectura, aún devuelve la identidad de los bytes originales ya capturados para que el anfitrión pueda conservarlos. Se aplica la misma regla a los campos de formato.

<a id="ネイティブ配布工程でシーク後の波形と失敗例を検証"></a>
## Verificar las formas de onda posteriores al salto y los controles de fallo en la distribución nativa

Los trabajos de distribución de Windows, Linux y macOS reproducen el historial anterior al salto con la ABI C y conservan la señal restaurada y dos controles de fallo. Release y Debug en Windows x64 produjeron bytes idénticos en cada caso. La salida restaurada coincidió con la referencia dentro de 7.46e-9. La rampa recortada y la envolvente vacía fallaron desde la primera muestra. Pasaron el comando de distribución en Windows y 19 pruebas específicas. La ejecución en Linux y macOS está pendiente.

<a id="処理区間の途中へシークするときのオートメーションを照合"></a>
## Verificar la automatización al saltar dentro de un intervalo de procesamiento

Un DAW de Windows x64 saltó al fotograma 4750 dentro de un intervalo de procesamiento. La referencia usó las rampas originales para los 654 fotogramas anteriores y los 11 intervalos medidos después del salto. Los 2346 fotogramas estéreo coincidieron con un error absoluto máximo de 7.46e-9. El control que acortó el intervalo del historial y recalculó su rampa superó la tolerancia en la primera muestra. Pasaron 18 pruebas y se reprodujeron los informes anteriores de saltos a límites.

<a id="シーク位置までの検出信号から圧縮状態を復元"></a>
## Restaurar el estado de compresión con el historial del detector en un salto

En un DAW de Windows x64, el adaptador procesó 704 fotogramas del detector antes de reproducir desde el fotograma 4800. Los 2296 fotogramas estéreo restantes coincidieron byte por byte con la captura continua. Sin historial se usaron los mismos 11 intervalos, pero la primera muestra superó la tolerancia y el error máximo fue de 0.025585. El verificador incorporó una comparación tras el salto y pasaron 18 pruebas específicas.

<a id="実再生で圧縮状態が区間をまたいで継続することを検証"></a>
## Verificar la continuidad del estado de compresión en reproducción real

La reproducción normal y el control con reinicios usaron el mismo DAW de Windows x64, el mismo módulo y los mismos 15 intervalos. La reproducción normal coincidió con la referencia dentro de 7.46e-9. El control superó la tolerancia por primera vez en el fotograma 4800 del proyecto y falló con un error máximo de 0.08818. Su captura coincidió con la referencia reiniciada dentro de 1.50e-8. Pasaron 17 pruebas específicas.

<a id="sdkから独立したサイドチェイン実装で参照波形を照合"></a>
## Comparar la señal de referencia con una implementación de cadena lateral independiente del SDK

Un procesador de referencia en C++ sin enlace a Portable DSP se ejecutó en reproducción real después de guardar y reabrir el proyecto en un segundo DAW. El procesador de referencia y el compresor del SDK coincidieron con las formas de onda de sus particiones dentro de 7.46e-9. Ambos registraron cero operaciones de heap y E/S en los intervalos medidos. El verificador puede exigir módulos distintos y rechazó el módulo repetido. Pasaron 16 pruebas específicas.

<a id="2つの独立dawでサイドチェインの実再生を照合"></a>
## Comparar la reproducción con cadena lateral en dos DAW independientes

El segundo DAW guardó y reabrió su proyecto. La captura de proceso WASAPI registró el audio y el observador midió 15 intervalos DSP dentro de callbacks de 480 fotogramas. El mismo módulo se usó en el anfitrión de 1024 fotogramas. Ambas ejecuciones coincidieron con sus referencias dentro de 7.46e-9. Las capturas difirieron en bytes y los recuentos de memoria y E/S observados fueron cero en ambas. El verificador recalculó los resultados a partir de la evidencia y rechazó un ejecutable duplicado y PCM modificado. Pasaron 16 pruebas específicas.

<a id="実再生のdsp処理区間ごとにメモリーとioを観測"></a>
## Observar memoria y E/S en cada intervalo DSP de la reproducción

En Windows x64 los controles detectaron una asignación, una liberación y una lectura antes de reproducir. El hook del CRT de depuración del hilo DSP y los contadores de E/S del proceso registraron cero eventos en todos los 9 y 30 intervalos del adaptador, con ajustes de 1024 y 144 fotogramas. Las dos formas de onda coincidieron con la referencia dentro de 7.46e-9. La verificación rechazó las coordenadas desplazadas y, en modo estricto, los recuentos sintéticos distintos de cero. Pasaron 15 pruebas. Quedan por verificar otros asignadores, las esperas bloqueantes y la seguridad en tiempo real del anfitrión completo.

<a id="独立dawの実再生で可変dsp処理区間を照合"></a>
## Comparar intervalos DSP variables en la reproducción de un DAW independiente

Se registraron por separado los callbacks del host y las llamadas DSP variables dentro del adaptador. En un DAW independiente Windows x64, callbacks de 1024 y 144 fotogramas produjeron 9 y 30 llamadas en el mismo intervalo. Ambas capturas estéreo de 3000 fotogramas a 48 kHz quedaron dentro de 7.46e-9 respecto de la referencia. Se rechazó un intervalo desplazado con la misma longitud. Pasaron catorce pruebas. Las longitudes variables son las llamadas del adaptador; los callbacks del host fueron fijos por ejecución.

<a id="可変ブロックの検証を3環境の配布ワークフローに追加"></a>
## Añadir la prueba de bloques variables al flujo de distribución en tres plataformas

Los trabajos de distribución de Linux, macOS y Windows conservan y revalidan el PCM del detector, la salida, los controles y la biblioteca ABI de C. El proceso Windows x64 se ejecutó localmente y dos bibliotecas Release y Debug separadas produjeron bytes idénticos. Se rechazaron la evidencia ausente y una etiqueta de sistema ajena. Pasaron once pruebas. Las ejecuciones de Linux y macOS quedan pendientes en CI.

<a id="可変ブロックで検出信号と圧縮状態の継続を照合"></a>
## Verificar la señal del detector y la continuidad del compresor en bloques variables

Las listas de bloques variables deben cubrir el intervalo exacto. La ABI de C en Windows x64 procesó 3000 fotogramas estéreo a 48 kHz en ocho bloques, incluidos bloques de un solo fotograma. Las mismas muestras del detector produjeron bytes idénticos en una llamada. El error máximo frente a la referencia fue 7.46e-9. Invertir el orden con el mismo total y reiniciar el compresor en cada límite fallaron por separado. Pasaron diez pruebas. La observación cubre la referencia nativa offline.

<a id="検出フェーダーのオートメーションを再生方式別に照合"></a>
## Comprobar la automatización del detector por separado en exportación y reproducción

La automatización en dB guardada en un DAW independiente Windows x64 coincidió con interpolación de amplitud lineal en bloques de 1024 fotogramas al exportar y 480 al reproducir. Una captura aislada del detector verificó la interpolación y una referencia de envolvente continua comprobó la salida. En 3000 fotogramas estéreo a 48 kHz, pre-fader fue exacto y post-fader tuvo un error máximo de 7.46e-9. Reabrir y deshacer coincidieron. Usar en reproducción la partición offline hizo fallar solo la comparación en vivo. Pasaron nueve pruebas.

<a id="検出トラックのフェーダーを変えてプリポストの動作を照合"></a>
## Comparar las tomas pre y post del detector tras cambiar el fader

Un DAW independiente Windows x64 cambió el fader del detector a −6.0206 dB. La forma de onda pre-fader se mantuvo idéntica y la atenuación post-fader cambió la compresión. En 3000 fotogramas estéreo a 48 kHz el máximo error post-fader fue 1.49e-8. La reapertura y la reproducción del proceso reprodujeron ambas formas de onda. Deshacer restauró la ruta post-fader y su salida exacta. Se rechazó un control que invertía la declaración de la toma. Pasaron ocho pruebas sidechain. Se midió un valor de fader estático guardado.

<a id="保存したサイドチェイン経路とdawの実再生を照合"></a>
## Cotejar la ruta sidechain guardada con la reproducción del DAW independiente

La comprobación coteja la ruta guardada con archivo OSTFP, dispositivo, estado y puerto y con las entradas importadas de programa estéreo y detector mono. En un DAW Windows x64 independiente coincidieron los 3000 fotogramas estéreo a 48 kHz de procesamiento, reapertura, detector desactivado y reproducción. Se rechazó un registro que conectaba el detector a la pista de programa. Pasaron siete pruebas. Se verificaron las entradas preparadas y la ruta guardada; mover el fader requiere otra comprobación.

<a id="独立dawの再生記録を固定dspグラフの事前診断に接続"></a>
## Incorporar la reproducción del DAW independiente a la comprobación previa del grafo fijo

Un comando de referencia compara la señal seca, procesada, reabierta y de reproducción para ganancia/filtro/retardo fijos. En un DAW Windows x64 independiente coincidieron 96000 fotogramas estéreo a 48 kHz. La repetición comprueba las identidades del host, del módulo DSP, del proyecto guardado y de las grabaciones. Sustituir el módulo hizo fallar la verificación. Pasaron siete pruebas y el OSTFP original conservó sus bytes. La observación cubre el PCM de salida del proceso.

<a id="dspを実行する前に参照コールバックの観測条件を確認"></a>
## Comprobar las observaciones del callback de referencia antes de ejecutar el DSP

Tras verificar el grafo DSP seleccionado y la implementación nativa, un requisito opcional evalúa por separado tiempo, heap y E/S del proceso. Se midieron 150 intervalos para cada ruta de ganancia/filtro/retardo y sidechain en Windows x64. Otra ejecución de la ruta de ganancia aumentó en uno el contador de E/S y falló el requisito. Con evidencia ausente o de otra ruta la decisión quedó pendiente, al igual que la calificación en tiempo real del host efectivo. Pasaron once pruebas y se conservaron los bytes del OSTFP de entrada.

<a id="独立dawの実再生でワーカーから待機音源へ引き継ぎ"></a>
## Cambiar al instrumento preparado en un DAW independiente durante la reproducción

Un proceso preparó 3120 fotogramas durante la reproducción en un DAW independiente para Windows x64. Con bloques medidos de 144 y 1024 fotogramas, se eligió PCM retenido en 6144, se mantuvo al llegar el aviso y se cambió en 9168. El PCM retenido coincidió exactamente y el error máximo de los otros tramos fue 5.96e-8. Las llamadas del instrumento tardaron como máximo 13.1 y 60.1 microsegundos, dentro del período del bloque. Al demorar la preparación, solo el tercer tramo quedó en silencio y falló la comparación. Se añadió la coincidencia exacta por pasada y pasaron las 42 pruebas MPE. La medición cubre el instrumento y la salida anterior al silenciamiento.

<a id="clap参照ホストで古い準備結果と更新後の代替pcmを照合"></a>
## Verificar la preparación obsoleta frente al PCM actualizado en el host CLAP de referencia

Un proceso real preparó el instrumento de reserva y publicó una vez la generación y la posición del siguiente evento. La ruta se mantuvo durante el ciclo. Tras cambiar el intervalo, en el límite siguiente se descartó la preparación obsoleta y se eligió el PCM del intervalo nuevo. Cuando se completó esa preparación, la salida del instrumento coincidió muestra a muestra con la referencia. Pasaron tres pruebas CLAP en Windows x64 y ocho reproducciones con OSTFP y SDK 1.0.0. Queda por verificar la publicación y los plazos del dispositivo en un DAW independiente.

<a id="独立dawの実再生で準備状態に応じた代替pcm選択を検証"></a>
## Verificar la selección de PCM retenido en la reproducción de un DAW independiente

Un DAW independiente para Windows x64 funcionó a 48 kHz con bloques de 1024 fotogramas. En el fotograma 6144 no había señal de disponibilidad y se eligió el PCM retenido verificado. La señal de prueba llegó en el 8000 y se mantuvo la ruta hasta el 9168, cuando se eligió el instrumento. El PCM retenido coincidió exactamente y el error máximo de los dos tramos de instrumento fue 5.96e-8. Se añadió la comparación Float32 y pasaron las 42 pruebas MPE. La publicación desde un proceso de preparación real y sus plazos quedan sin verificar.

<a id="独立dawで音源代替pcm音源の切り替え波形を照合"></a>
## Comparar la transición de instrumento a PCM y de vuelta a instrumento en un DAW independiente

Un DAW independiente programó dos instancias CLAP restauradas desde el mismo estado, con PCM retenido autorizado entre ambas. Los 9072 fotogramas coincidieron antes y después de guardar y reabrir. La nueva comparación de repeticiones rechazó la sustitución del primer fotograma central como un fallo de la segunda vuelta. Pasaron las 41 pruebas MPE.

<a id="待機音源が間に合わないループで検証済みpcmを使う"></a>
## Usar PCM verificado cuando se retrasa la instancia de reserva del bucle

El host de referencia retuvo al trabajador en el retorno y emitió una vuelta de 3024 fotogramas de PCM alternativo sin esperar. Seleccionó silencio cuando tanto la preparación como el PCM eran antiguos. El instrumento recién preparado coincidió con la señal continua en el siguiente retorno. Pasaron tres pruebas CLAP y cinco reproducciones verificadas de OSTFP en Windows x64.

<a id="待機clap音源の準備をワーカーで実行"></a>
## Preparar la instancia CLAP de reserva en un hilo de trabajo

Un hilo separado reinició la instancia de reserva y procesó el prefijo. La solicitud pendiente volvió sin esperar y, al completarse la preparación, las tres vueltas coincidieron con el PCM continuo. En ocho ejecuciones de Windows x64, la más lenta de las dos preparaciones por ejecución duró entre 0.1937 y 0.2574 ms. El controlador sin conexión espera antes del bloque del límite.

<a id="事前に状態を復元したclap音源へループ境界で切り替え"></a>
## Cambiar a un instrumento CLAP preparado en el límite del bucle

El host de referencia activó dos instancias CLAP y preparó la siguiente hasta el fotograma 3119. Cambió dos veces dentro de un bloque de salida de 509 fotogramas y las tres vueltas del bucle con notas sostenidas coincidieron con el PCM continuo. El control sin preparación no reprodujo el sonido inicial. Pasaron tres pruebas CLAP específicas en Windows x64.

<a id="別のdawでフリーズ区間の保持とレンダー精度を個別に照合"></a>
## Verificar por separado la conservación del audio congelado y la fidelidad en otro DAW

Un segundo DAW independiente guardó el WAV PCM24 con una referencia relativa y conservó todos los bytes tras trasladar el proyecto. Las salidas PCM16 inicial, reabierta y reubicada fueron idénticas, con actividad solo entre los fotogramas 12000 y 15023. La nueva comparación midió un error máximo de 121.53125 LSB con respecto al origen y lo rechazó con un límite de un LSB. Pasaron las 41 pruebas específicas de MPE.

<a id="javascript-sdkでもフリーズ音声の指定区間を照合して取り出す"></a>
## Recuperar un tramo verificado de audio congelado con el SDK JavaScript

Los SDK de JavaScript y Python instalados recuperaron WAV idénticos byte a byte e informes iguales para el tramo PCM24 medido y una prueba PCM16 aparte. JavaScript rechazó un hash de confianza distinto, un estado de instrumento modificado, un intervalo inválido y un destino existente. La verificación anterior de congelación y descongelación también volvió a pasar.

<a id="発音中のノートをまたぐループ区間をostfpから取り出す"></a>
## Recuperar de OSTFP un tramo de bucle que cruza notas sostenidas

El receptor extrajo el PCM desde el fotograma 3120 hasta justo antes del 6144 de una congelación verificada. Coincidió con un render que reconstruyó el instrumento hasta el fotograma anterior al inicio. Un DAW independiente colocó tres copias contiguas sin cargar el instrumento y coincidieron los 9072 fotogramas antes y después de guardar y reabrir. Se rechazó un hash de congelación distinto y un destino existente. Pasaron las 40 pruebas específicas de MPE.

<a id="mpeループ前に境界の発音と余韻を診断"></a>
## Comprobar notas sostenidas y colas antes de reproducir un bucle MPE

La secuencia OSTFP verificada ahora identifica antes de la reproducción las notas que requieren reconstrucción en un límite de bucle. La frase de 16384 fotogramas probada previamente en reproducción real fue aceptada con la cola de 480 fotogramas del instrumento de referencia. Se rechazaron con diagnósticos distintos un límite con notas sostenidas, un límite que corta un fotograma del estado de liberación y una cola desconocida. Pasaron las 38 pruebas específicas de MPE.

<a id="独立dawの実再生でmpeイベントを周回ごとに照合"></a>
## Comparar paquetes MPE vuelta por vuelta durante la reproducción real del DAW

Un DAW independiente reprodujo un bucle a 48 kHz y capturó tres vueltas de una sola activación CLAP. En el bucle de 16384 fotogramas, que incluyó todas las notas y colas de liberación, coincidieron los diez eventos de cada vuelta en orden y posición. El planificador descartó un Note Off inyectado de una generación anterior en cada vuelta. El control sin filtro llegó a once eventos por vuelta y fue rechazado. Pasaron 37 pruebas MPE y 17 de trazas de notas relacionadas.

<a id="clapとvst3で再生イベントの受け入れ判定を共通化"></a>
## Compartir la admisión de eventos de transporte entre CLAP y VST3

Ambos hosts usan la comprobación de referencia C++ de ruta receptora y generación del transporte. Las rutas distintas, las generaciones antiguas o futuras y los bloques llenos se rechazan dejando intacto el bloque saliente. Ambas rutas registraron el mismo diagnóstico y el PCM reanudado coincidió con el continuo. Pasaron cinco pruebas CLAP y VST3 en Windows x64.

<a id="vst3の再開時に古いノート操作を隔離"></a>
## Aislar eventos de notas antiguos al reiniciar VST3

El host VST3 de referencia en Windows x64 volvió al fotograma 4000 con dos notas de la misma altura aún activas y descartó por separado los eventos antiguos Note Off y Volume. El PCM estéreo hasta el fotograma 7299 coincidió con el render continuo. Cuando se enviaron al instrumento los eventos antiguos con el mismo ID de nota, aceptó ambos y cambió la forma de onda. Pasaron las pruebas de referencia directa y del módulo VST3 cargado.

<a id="mpeのループ再開で移動前のnote-offを破棄"></a>
## Descartar Note Off antiguos al reiniciar un bucle MPE

El host CLAP de referencia procesó tres veces el intervalo desde el fotograma 4096 hasta justo antes del 6500 con el instrumento activo. Al descartar el Note Off de la generación anterior antes de que llegara al instrumento, las tres vueltas conservaron el PCM del render continuo. El Note Off de la generación actual con los mismos bytes MIDI llegó en el fotograma 6144. En el control que reenvió el evento antiguo sin comprobar su generación, la nota sostenida terminó antes y cambió la forma de onda.

<a id="独立dawで無音の事前処理と再開波形を検証"></a>
## Verificar la reconstrucción silenciosa y la señal reanudada en un DAW independiente

Un DAW independiente usó un solo instrumento CLAP restaurado con el preset obligatorio. Al silenciar solo su salida antes de los fotogramas 3120, 4096 y 4301 se conservaron los diez eventos MPE y el PCM desde cada objetivo coincidió exactamente con el render continuo. La herramienta rechazó una salida sin silenciar y otra con el límite retrasado un fotograma. Pasaron las 36 pruebas específicas de MPE.

<a id="mpeのシーク先で状態を再構成し連続レンダーと照合"></a>
## Reconstruir el estado MPE en el salto y compararlo con el render continuo

El host CLAP de referencia saltó al fotograma 3120 durante notas sostenidas, al 4096 al reutilizar el canal y al 4301 durante la liberación. Reinició el instrumento, repitió los eventos y el procesamiento previos y descartó esa salida. El PCM estéreo desde el objetivo hasta el final coincidió muestra a muestra con el render continuo. El control que solo reenvió las notas activas y la presión actual en el punto de salto produjo un resultado diferente.

<a id="ブロック分割を変えてmpeイベントの位置と波形を照合"></a>
## Comparar el tiempo de los eventos MPE y la señal con bloques distintos

La prueba sin conexión en un DAW independiente cubrió llamadas observadas de 256 y 480 fotogramas. Los tres paquetes del fotograma 4096 llegaron en el mismo orden al cambiar su posición dentro del bloque de 0 a 256. En ambas configuraciones coincidieron, antes y después de reabrir, las posiciones y el orden de los diez paquetes, el preset obligatorio y el PCM decodificado. La opción nueva rechaza posiciones repetidas como prueba de un cambio de partición. Pasaron las 35 pruebas específicas de MPE.

<a id="ostfpから出力した順序で単一mpe音源を駆動"></a>
## Ejecutar un instrumento MPE en el orden exportado de OSTFP

Un solo instrumento CLAP en un DAW independiente recibió las posiciones de fotograma y el orden de paquetes exportados del OSTFP reabierto. Un clip de audio silencioso permitió un render sin conexión a 48 kHz sin importar MIDI. Llegaron los diez eventos, incluidos Note Off, presión inicial y Note On en ese orden en el fotograma 4096. El preset obligatorio coincidió tras guardar y reabrir y ambos PCM decodificados fueron idénticos. El modo nuevo rechazó una secuencia con paquetes intercambiados. Pasaron las 34 pruebas específicas de MPE.

<a id="単一mpeインスタンスで必須プリセットとノート別表現を照合"></a>
## Verificar el preset obligatorio y la expresión por nota en una única instancia MPE

Un DAW independiente guardó y reabrió una sola instancia MPE tras comprobar el preset externo obligatorio. Los diez eventos coincidieron en ambas capturas, incluidas las notas superpuestas de la misma altura en canales miembro distintos y el orden de liberación e inicialización dentro del mismo fotograma. El PCM antes y después de reabrir fue idéntico, con un error máximo inferior a 6,46e-8 respecto a la forma de onda independiente. La prueba usó una etapa de eventos propia del caso para conservar ese orden.

<a id="復元したclap音源でノート別プレッシャーを再現"></a>
## Reproducir la presión por nota tras restaurar el instrumento CLAP

Las dos notas superpuestas de la misma altura se asignaron a instancias separadas restauradas desde el mismo preset obligatorio. La traza del DAW independiente mostró presión solo para la primera nota en el fotograma 3600. Tras actualizar el instrumento de referencia, el PCM coincidió con la referencia que atenúa solo la primera nota, con error absoluto máximo inferior a 3,73e-9. El PCM se mantuvo idéntico tras guardar y reabrir. El control con ambas notas en una instancia difirió.

<a id="独立dawで必須プリセットを復元し保存再読込"></a>
## Restaurar el preset obligatorio en un DAW independiente y verificar la reapertura nativa

Un DAW independiente cargó el preset obligatorio. El estado guardado del instrumento y el estado tras reabrir en otro proceso coincidieron con los bytes originales. Los 24.000 fotogramas estéreo Float32 a 48 kHz coincidieron antes y después de reabrir. Otra ganancia produjo una forma de onda de control distinta y el anfitrión rechazó un preset para otro identificador de plug-in. La interpretación usó notas MIDI 1.0 en el mismo canal.

<a id="必須プリセットのバイト列から参照音源を復元"></a>
## Restaurar el instrumento de referencia desde los bytes del preset obligatorio

Se verificó el preset obligatorio contra el hash declarado y el estado guardado antes de entregarlo al anfitrión CLAP de referencia en otro proceso. Los 2.080 fotogramas PCM con expresión por nota coincidieron con el original. La ausencia, el hash incorrecto y un preset declarado con un estado diferente se rechazaron antes de cargar el instrumento.

<a id="必須プリセットを照合したdawprojectを独立dawで直接開く"></a>
## Abrir directamente un DAWproject exportado tras verificar el preset obligatorio

El clip importado directamente se desplazó de los fotogramas 12.000–42.000 al inicio y se comprobó su restauración con Deshacer y la reapertura en otro proceso. Ambos canales del estéreo Float32 a 48 kHz coincidieron con la referencia a −3 dB con un error máximo inferior a 1,12e-8. Se rechazó el informe de otro OSTFP con el mismo WAV por diferencias en el archivo, el informe de transferencia y el preset.

<a id="必須プリセットを照合してdawprojectに引き継ぐ"></a>
## Verificar un preset obligatorio y transferir el clip conservado como DAWproject

Se verificaron el preset externo y el informe de transferencia y se exportó el WAV alternativo como un clip DAWproject en los fotogramas 12.000–42.000 a 48 kHz. Un DAW independiente guardó el WAV en una pista de muestras. Tras reabrir y mover la carpeta, el PCM coincidió con la exportación inicial. La diferencia máxima respecto al WAV de origen fue de 355 unidades PCM16. En el control con inicio en cero también se observó una diferencia en el PCM después de reabrir.

<a id="必須プリセット付きostfpの代替wavを別の実装で照合"></a>
## Verificar en otra implementación el WAV alternativo de un OSTFP con preset obligatorio

Se añadió una vía que verifica el preset externo obligatorio suministrado por el anfitrión al abrir el OSTFP y exporta el WAV conservado. Si faltan los bytes del preset o no coinciden, se rechaza antes de crear el WAV. Python exportó el audio y JavaScript reabrió el mismo OSTFP y verificó las identidades del archivo, WAV, PCM y preset.

<a id="midi-ciの配布記録をos間で照合"></a>
## Comparar las capturas de distribución MIDI-CI entre sistemas operativos

La tarea de distribución vuelve a verificar el OSTFP y la negociación de cada captura y compara la partitura y el orden de los eventos. Se comprobó el proceso con dos ejecuciones independientes en Windows y una etiqueta de sistema simulada para la segunda. Se rechazaron siete casos por diferencias en el sistema operativo, el commit, la versión del SDK, la identidad de archivos o por pruebas duplicadas. Los resultados reales de los tres sistemas quedan pendientes de GitHub Actions.

<a id="保存したmidi-ciの試験結果を再照合"></a>
## Verificar los informes de prueba MIDI-CI guardados

El trabajo de distribución conserva el OSTFP y el plan MPE para comprobar los registros sin iniciar el interlocutor de referencia. En Windows x64 se verificaron once casos de sesión y cuatro de recuperación. Se rechazaron las siete alteraciones de la identidad de la partitura, un caso omitido, el orden de eventos, las notas activas, la notificación, un MUID retirado y el tráfico después de un rechazo.

<a id="midi-ciの接続と回復を配布検証に追加"></a>
## Comprobar la conexión y recuperación de MIDI-CI durante la distribución

La tarea de distribución usa el plan MPE del SDK instalado para verificar la conexión, la detención de la reproducción y la reconexión con un interlocutor de referencia. En Windows x64 pasaron 31 pruebas Python, 11 casos de sesión, cuatro de recuperación y la prueba CTest del analizador WinMM. Quedan pendientes GitHub Actions y las pruebas con un dispositivo MIDI dedicado.

<a id="配布用ソースzipから受入試験を再現"></a>
## Repetir las pruebas de aceptación desde el ZIP de fuentes de la edición

Se añadió un paso de distribución en Ubuntu que repite las pruebas de aceptación desde el ZIP de fuentes extraído con los SDK instalados de Python y npm. Comprueba la consulta de capacidades, el DSP sin conexión, la edición, el guardado, Deshacer y la reapertura en los anfitriones de referencia, además de las sumas de los archivos de evidencia. Coincidieron las sumas de los 2.963 archivos del ZIP del commit actual. El paso actualizado de GitHub Actions aún no se ha ejecutado.

<a id="midi-ciの応答からmpe経路を確定"></a>
## Confirmar la ruta MPE mediante respuestas MIDI-CI

Un respondedor de referencia en otro proceso intercambió SysEx MIDI-CI y confirmó el perfil, el soporte de presión y la asignación de canales antes de generar los eventos OSTFP. El MIDI coincidió byte a byte con el archivo de la prueba en tiempo real. Diez casos de rechazo, entre ellos la falta de respuesta y la asignación incorrecta, no generaron eventos. Se usaron MUID conocidos. Queda pendiente la verificación física de Discovery.

La prueba local entre procesos cubrió desde Discovery hasta el envío de la interpretación. Comprobó el destino y la ruta de salida antes de enviar. Una retirada o redimensión del perfil o una invalidación de MUID detuvo los eventos restantes. La prueba registró las notas ya iniciadas. Un informe de otro canal permitió enviar los diez mensajes.

El enlace local de referencia sustituyó el MUID invalidado, renegoció la ruta y volvió a reproducir desde el inicio. Rechazó el reinicio sin confirmación de liberación o si el interlocutor devolvía el MUID retirado. Una comprobación separada del instrumento CLAP reinició las dos mismas notas y verificó silencio, rechazo de Note Off antiguos y PCM idéntico al volver a reproducir.

Se añadió un adaptador WinMM para Discovery de MIDI-CI y negociación del perfil MPE con puertos indicados por nombre. Se comprobaron la enumeración, la identidad de los puertos, el límite de SysEx y los tiempos de espera sin abrir puertos físicos.

<a id="mpe音源のclap処理を計測"></a>
## Medir el procesamiento CLAP del instrumento MPE

El host de referencia de Windows x64 midió 980 llamadas CLAP MPE. Durante ellas no se registraron asignaciones ni liberaciones del CRT de depuración compartido ni E/S del proceso. La calibración detectó cinco asignaciones, cinco liberaciones y una lectura síncrona. El PCM coincidió con bloques de 257 y 509 fotogramas. También se confirmó el rechazo del canal incorrecto y el silencio tras el reinicio.

El instrumento reactivado se reprodujo por WASAPI en un DAW independiente. Con la etapa de ordenación, los diez mensajes llegaron según lo previsto y el error máximo de la captura fue inferior a 6.4e-9. Sin esa etapa, se detectaron un cambio de orden dentro del mismo fotograma y una diferencia en la forma de onda.

Se midió el instrumento CLAP del DAW independiente con bloques efectivos de 144 y 1024 fotogramas. Los máximos fueron 0,285 ms y 0,154 ms, respectivamente, y las 1619 llamadas observadas quedaron dentro de su período. Las dos configuraciones coincidieron en los diez eventos y sus posiciones, y produjeron PCM idéntico.

<a id="mpe音源なしでostfpの保存レンダーを再生"></a>
## Reproducir el render conservado en OSTFP sin el instrumento MPE

La reproducción MPE medida se alineó con un Score lineal de audición y se vinculó junto al estado del instrumento mediante el borrador de Track Freeze. Los SDK Python y JavaScript 1.0.0 generaron ZIP congelados idénticos y se rechazaron cambios en el Score o el estado del instrumento. Una pista sin efectos guardó y reabrió el WAV recuperado, y coincidieron los 10.240 fotogramas estéreo a 48 kHz.

Se regeneró el MIDI a partir del Score descongelado y se pasó al DAW con el estado conservado de ganancia 0,5. El instrumento CLAP recién cargado recibió los diez mensajes antes y después de reabrir y produjo el mismo PCM que el WAV congelado. Los ZIP candidatos de descongelación de Python y JavaScript coincidieron.

<a id="mpeの同一フレーム内の順序を保つdaw経路を検証"></a>
## Verificar una ruta en un DAW independiente que preserve el orden MPE dentro de un fotograma

Una etapa MIDI en un DAW independiente entregó Note Off, inicialización de presión y Note On al instrumento CLAP en el orden previsto y en el fotograma 4096. El MIDI se mantuvo intacto. Los diez mensajes coincidieron antes y después de reabrir y el PCM fue idéntico. El error máximo frente a la referencia fue inferior a 7e-8. La prueba ya compara juntas ambas trazas y ambos WAV.

Un OSTFP con el mismo Score enlazó un estado del instrumento con ganancia 0,5. Un puente local pasó los bytes verificados por el SDK al proyecto nativo del DAW. Al reabrir coincidieron el ajuste, todos los eventos y el PCM de referencia con ganancia 0,5. Se rechazaron la comparación con ganancia predeterminada, un ID de instrumento distinto y un miembro de estado alterado.

<a id="独立dawでmpeチャンネル再利用時の順序を検証"></a>
## Verificar el orden de reutilización de canales MPE en un DAW independiente

Otro DAW de Windows x64 mantuvo los canales y las posiciones previstas de los diez mensajes MPE antes y después de reabrir. En el fotograma 4096 adelantó la presión cero al Note Off. El PCM coincidió entre renders y empezó a diferir de la referencia en ese fotograma. Los scripts de aceptación ya exportan el MIDI para importarlo en un DAW y comparan orden y forma de onda.

El control retrasó un fotograma la inicialización y Note On de la siguiente nota. En el mismo DAW los diez mensajes coincidieron con el plan de control antes y después de reabrir, y el error máximo de la señal fue inferior a 7e-8.

<a id="mpeの保存済みプランをclap参照音源で再生"></a>
## Reproducción del plan MPE guardado con el instrumento CLAP de referencia

El instrumento CLAP procesó notas en los canales miembro 2 y 3. Las notas superpuestas de igual altura, la presión aplicada a una sola nota y el apagado al reutilizar el canal coincidieron con el plan OSTFP y tres voces de referencia. Windows x64 produjo PCM idéntico con bloques de 257 y 509 fotogramas, rechazó un bloque con canales fusionados y silenció una nota activa al reiniciar.

<a id="mpeの保存チャンネルとclapの受信チャンネルを照合"></a>
## Comparación de canales MPE guardados con los recibidos por CLAP

Se importó, guardó y reabrió el MIDI MPE en un DAW independiente. El proyecto guardado conservó los canales MIDI 2 y 3, mientras la ruta CLAP interna envió notas y presión por el canal 1. La nueva comparación con el OSTFP original detectó cambios de canal, orden y tiempo. En el control con FluidSynth, el canal fuera del destino de presión se mantuvo intacto.

<a id="vst3参照音源の処理コールバックを計測"></a>
## Medición del callback de procesamiento del instrumento VST3

El host de referencia Windows x64 midió 1.586 llamadas con notas superpuestas y expresión por nota. No se observaron asignaciones, liberaciones ni E/S del proceso. Los controles detectaron cinco asignaciones, cinco liberaciones y una lectura síncrona. También se verificó el PCM a 44.1 y 48 kHz. Falta medir en el hilo de audio de un DAW independiente.

<a id="保存ノートとvst3イベントを受入前に照合"></a>
## Comprobación de eventos VST3 contra notas guardadas antes de aceptar

La captura de eventos VST3 se vincula con las notas guardadas y los WAV, con diagnósticos sobre inicio, apagado, canal y destino de presión o Volume. En cuatro capturas de Windows x64, el primer Note On llegó en el fotograma 1 frente al 0 guardado. La comprobación de ondas con instancias separadas pasó y la prueba de eventos detectó la diferencia de un fotograma.

<a id="vst3のリアルタイム再生を書き出しと照合"></a>
## Comparación de reproducción VST3 en tiempo real con la exportación

Un DAW independiente en Windows x64 reprodujo cuatro casos a 48 kHz. Los eventos VST3 coincidieron en la posición del proyecto y el PCM de WASAPI coincidió exactamente tras alinear las ondas. También se reprodujeron el apagado temprano y Poly Pressure dirigido a la segunda nota. La comparación comprueba tiempo, destinatario, valor y resultado, y conserva los modos VST3 y los hashes de las trazas.

<a id="vst3の受信記録で早期消音とプレッシャーの対象を確認"></a>
## Detección de apagado anticipado y destino de presión en la entrada VST3

El DAW independiente envió el primer Note Off en el fotograma 2400 y Poly Pressure para la segunda nota en el 3600. El instrumento de referencia aplica la ganancia lineal a la nota identificada explícitamente. Al repetir la prueba, el PCM cambió desde el fotograma 3600 y llegó el Note Off posterior. Queda verificar un host que entregue la expresión a la primera nota.

<a id="vst3参照音源を読み込んで保存と再読込を検証"></a>
## Verificación de carga, guardado y reapertura del instrumento VST3 de referencia

La compilación de Windows añade un módulo de instrumento VST3. El host de referencia envía notas de igual altura y Volume por nota en una lista de eventos VST3 y comprueba el PCM. En un DAW independiente, las seis configuraciones coincidieron después de guardar y reabrir. Los dos casos de instancia única mostraron apagado anticipado. El control de instancias separadas coincidió con la suma de las ondas VST3 en solitario dentro de la tolerancia.

<a id="vst3のノートidと音量表現をportable-dspへ接続"></a>
## Conexión de los IDs de nota y Volume de VST3 con Portable DSP

El ejemplo envía eventos VST3 al instrumento existente de Portable DSP. Distingue las notas de igual altura por ID y compara Volume dirigido y apagado independiente con dos voces generadas por separado. Las pruebas pasaron en Windows x64 a 44.1 y 48 kHz con bloques de 257 y 509 fotogramas. También se verificó el rechazo de IDs ausentes o duplicados y expresiones incompatibles, así como la conservación del PCM y del estado de las voces tras el fallo.

<a id="clap参照音源のコールバック内メモリーとioを検証"></a>
## Verificación de memoria y E/S del instrumento de referencia CLAP

En una compilación de depuración Windows x64 se probó la superposición a 48 kHz con volumen y cancelación por nota. Los controles detectaron cinco asignaciones, cinco liberaciones y una lectura síncrona. En 599 callbacks no se observó ninguna operación de memoria CRT o E/S del proceso. El PCM coincidió al repetir la prueba. Falta medir el callback en un DAW independiente.

<a id="リアルタイムのclapノートを再生位置で照合"></a>
## Comprobación de notas CLAP en tiempo real mediante la posición de reproducción

La línea de tiempo en segundos de CLAP permitió comparar los eventos con las notas guardadas sin usar el primer Note On como referencia. En cuatro casos de reproducción a 48 kHz en Windows x64 se repitieron los resultados sin conexión del apagado anticipado y el destino incorrecto de la expresión. El control con instancias separadas pasó. La captura por proceso con WASAPI coincidió exactamente con el PCM sin conexión en los cuatro casos tras alinear las formas de onda.

<a id="保存ノートとclap受信記録を受入試験で照合"></a>
## Comparar las notas guardadas con la recepción CLAP en la prueba de aceptación

La comparación de notas guardadas y WAV admite un registro CLAP. Devuelve diagnósticos legibles por máquina sobre las posiciones, los IDs, los canales y el destino de la expresión durante cada nota. Las capturas de Windows x64 detectaron el apagado anticipado y el cambio de canal en una sola instancia. El control con instancias separadas pasó. No se añadieron API públicas ni formatos al SDK.

<a id="clap音源に届くノートidと消音位置を照合"></a>
## Verificación de los IDs de nota y la posición de Note Off en CLAP

En un DAW independiente de Windows x64, al reproducir dos notas A4 superpuestas en una instancia, el Note Off de la primera llegó con el Note On de la segunda en el fotograma 2400. Los cuatro eventos usaron el canal 0 incluso con canales guardados distintos. En instancias separadas cada nota duró 4800 fotogramas. Los tres PCM reabiertos coincidieron exactamente con la compilación sin registro. En otra prueba, el Poly Pressure guardado en el canal 0 llegó al ID CLAP de la segunda nota. El siguiente paso es verificar una ruta independiente que conserve la superposición y la expresión por nota.

<a id="保存したdawのノートと再読込後の出音を照合"></a>
## Cotejar las notas guardadas en el DAW con el audio tras reabrir

Un DAW independiente guardó y reabrió tres configuraciones: un canal, canales separados e instancias separadas. El proyecto guardado y las observaciones tras reabrir coincidieron en el tiempo y los canales de las notas. La presión polifónica de MIDI 1.0 conservó su canal y altura. Los registros guardados no mostraron identificadores individuales y la liberación anticipada se repitió al usar una única instancia.

<a id="音源の保存と再読込をノートidとpcmで照合"></a>
## Verificar el guardado y la recuperación del instrumento mediante los ID de nota y el PCM

La matriz de aceptación de los SDK instalados restaura el estado del instrumento CLAP desde OSTFP en un proceso nuevo. Conserva el PCM original y recuperado, el plan de notas y el preset externo para que JavaScript los verifique contra la partitura. Si MIDI 1.0 en un canal compartido no puede identificar una de las notas, la captura informa del evento y de las notas afectadas.

<a id="代替音声のディレイテンポ変更と素材オフセットを照合"></a>
## Verificar el retardo, el cambio de tempo y el desplazamiento del audio conservado

Se añadieron tres casos a la matriz de aceptación de los SDK instalados. El caso con desplazamiento comprueba por separado la línea de tiempo, el recurso de entrada, el recurso conservado y el grafo tras la compensación de latencia. El PCM verificado por el lector de Windows también se cotejó con un guardado y reapertura previos en Transit y una captura WASAPI.

<a id="配布sdkで代替音声と再生区間の拒否を照合"></a>
## Verificar el audio de respaldo y el rechazo del rango con los SDK instalados

La prueba de adopción reproduce el audio de respaldo y comprueba el rechazo de un rango un tick más largo. El wheel de Python y el paquete npm instalados verifican el OSTFP original, el informe, el WAV guardado y el PCM reproducido. Si el rango difiere, se devuelve el motivo y se verifica que no se creó el archivo WAV de salida.

<a id="ostfp付随文書の受入記録を保存ファイルから再照合"></a>
## Volver a comprobar las pruebas de adjuntos OSTFP a partir de los archivos guardados

Los resultados guardados se pueden verificar sin iniciar una herramienta ni un host. La comprobación admite mover el directorio y verifica las solicitudes, los OSTFP originales, los adjuntos, el guardado, la reapertura y la acción de deshacer. El flujo de distribución vuelve a comprobar las capturas de las tres plataformas en un trabajo separado y guarda resultados en JSON.

<a id="ostfpの付随文書と同時編集を受入試験で再現"></a>
## Reproducir ediciones OSTFP con documentos adjuntos y guardado concurrente

La prueba de aceptación genera paquetes OSTFP a partir de los ejemplos publicados. Los hosts de referencia en JavaScript y Python verifican el guardado, la reapertura, la acción de deshacer, la conservación del adjunto y el rechazo tras un guardado concurrente. El ejemplo de Python con mensajes enmarcados comprueba los documentos adjuntos y la selección antes de iniciar la herramienta. Si se guarda otra revisión durante la conexión, el host se detiene antes de solicitar una propuesta.

<a id="音階編集とノート分割の提案前にostfpを照合"></a>
## Comprobar OSTFP antes de solicitar escalas o divisiones de notas

La API común consulta los documentos adjuntos para editar la velocidad, añadir escalas o dividir notas. Si hay Expression activo, los hosts de referencia devuelven la ruta del documento y el motivo. Para dividir notas también comprueban restricciones conocidas de antemano, como la presencia de letra.

<a id="ostfpの付随文書をostf-toolsの編集前に照合"></a>
## Comprobar los documentos adjuntos de OSTFP antes de editar con OSTF Tools

El SDK comprueba las dependencias antes de editar la velocidad. Los hosts de referencia de JavaScript y Python usaron la misma solicitud con un OSTFP que contenía una ruta sencilla de Production y un adjunto vinculado. Se verificaron el guardado y la reapertura, los bytes exactos del adjunto y la restauración completa del OSTFP original al deshacer. Si hay Expression activo, se devuelve la ruta y el motivo antes de solicitar una propuesta. Pasaron trece pruebas. Ambos hosts de referencia ya comprueban las dependencias y se detienen antes de contactar con la herramienta, conservando el proyecto y el estado de deshacer.

<a id="ostf-toolsの編集前に選択範囲と能力を照合"></a>
## Comprobar selección y capacidades antes de editar con OSTF Tools

El ejemplo coteja el SHA-256 del proyecto al capturar la selección, el destino, la revisión 1 y las capacidades del anfitrión, para Core autónomo y OSTFP con solo partitura. Rechaza cambios de origen, notas inexistentes y capacidades retiradas antes de pedir una propuesta. Comparte la preparación de entradas del anfitrión de referencia y el codificador del SDK, de modo que puede verificar el hash de la solicitud conservando los bytes del proyecto.

<a id="ホストの事前照会で共有モードのレート変換を判定"></a>
## Detectar la conversión en modo compartido antes de ejecutar

La consulta informa por separado de la versión del grafo, la versión de la ABI de C, las frecuencias del cliente y de la mezcla, y los tamaños de bloque medidos. Al exigir conservar la frecuencia, se rechaza la conversión observada de 44,1 a 48 kHz. La ruta de 48 kHz en una mezcla de 48 kHz sí cumple el requisito. Sin observación, queda pendiente de verificación. La comprobación del callback, el render sin conexión y la conservación exacta se evalúan por separado.

<a id="既知pcmでwindows共有モードのレート変換を照合"></a>
## Comprobar la conversión de Windows con PCM conocido

Un control WASAPI independiente del DAW usó 48 kHz o 44,1 kHz para el cliente y la captura, con la mezcla predeterminada a 48 kHz. A 48 kHz coincidieron los 96 000 fotogramas. A 44,1 kHz se activó la conversión en modo compartido y la señal antes del envío coincidió, pero la captura fue distinta. En dos ejecuciones se repitió la primera diferencia y se registraron los hashes de la captura y del diagnóstico. El formato de reproducción que eligió el DAW se mide por separado.

<a id="441-khzの実再生で書き出しとの差を測定"></a>
## Medir la reproducción a 44,1 kHz respecto de la exportación

La sesión guardada a 44,1 kHz se reprodujo por MiniFuse 4 y WASAPI también capturó a 44,1 kHz. La captura registró cero discontinuidades y errores de marca temporal. Tras alinear en fotogramas enteros, el error absoluto máximo fue de unos 0,00116 y el verificador informó de la diferencia. Por separado se confirmó la igualdad sin conexión después de guardar, deshacer y reabrir.

<a id="独立dawの実再生を書き出しと照合"></a>
## Comparar la reproducción de un DAW independiente con su exportación

Abrimos directamente el DAWproject actualizado, volvimos a abrir el proyecto nativo y seleccionamos MiniFuse 4 como salida. La captura WASAPI del proceso coincidió con los 43 000 fotogramas de la exportación estéreo a 48 kHz. Se rechazó un desfase de un fotograma y la captura registró cero discontinuidades o errores de marca temporal. La medición abarcó la reproducción digital del proceso.

<a id="旧dawprojectのトラック参照を移し直接読み込みを検証"></a>
## Trasladar la referencia de pista antigua y verificar la importación directa

El DAW receptor omitió el clip porque el archivo antiguo guardaba su referencia de pista en Clips. El ejemplo mueve la referencia al contenedor Lanes y conserva el audio y los metadatos. El DAW abrió directamente el archivo actualizado. Se verificaron los intervalos y la exportación después de mover, deshacer y reabrir. La importación directa abrió una sesión de 48 kHz aunque la anterior usaba 44,1 kHz.

<a id="独立dawで代替音声を変換しundoと再読込を検証"></a>
## Verificar conversión, deshacer y reapertura en un DAW independiente

Un DAW independiente importó el audio verificado de 48 kHz en una sesión de 44,1 kHz. Mantuvo el inicio a los 0,25 segundos y redondeó el final hacia arriba para conservar 27 563 fotogramas. Las exportaciones antes de guardar, después de deshacer el movimiento y tras reabrir coincidieron exactamente, con silencio a ambos lados. El ejemplo compara ambos canales con el audio convertido guardado. Los bytes originales del OSTFP, el DAWproject y el WAV quedaron intactos.

<a id="代替音声を441-khzの受信側で再生"></a>
## Reproducir el audio conservado a 44,1 kHz en el receptor

El receptor abrió el audio de 48 kHz y lo remuestreó a 44,1 kHz con Web Audio de Chrome. El clip siguió comenzando a los 0,25 segundos y se descartó la fracción del último fotograma. Las 27 562 muestras coincidieron antes y después de colocar el clip, con silencio a ambos lados. La comparación PCM16 anterior también pasó a 48 kHz. Se rechazó un recurso sustituido antes de reproducirlo.

<a id="代替音声の長さを再読込したスコアと照合"></a>
## Comparar la duración del audio conservado con la partitura reabierta

La ruta del WAV conservado ahora coteja los Source Ticks con los fotogramas incluso cuando el anfitrión omite el render DSP. Si cambia el tempo y los hashes de documentos y recursos siguen siendo válidos, se rechaza la exportación cuando la duración del WAV ya no coincide. El diagnóstico identifica la alternativa, el campo coverage y los intervalos de fotogramas de la partitura y del recurso. JavaScript calcula las posiciones de forma independiente.

<a id="ノート単位の表現と音源の設定をostfpで引き継ぐ"></a>
## Transferir la expresión de notas y el estado del instrumento con OSTFP

El anfitrión de referencia reprodujo notas de igual altura y aplicó presión a una sola, y guardó un estado con ganancia de 0,5 en OSTFP. Otro proceso restauró el instrumento CLAP nativo y reconstruyó los eventos desde la partitura. Los 2080 fotogramas a 48 kHz y los bytes de estado coincidieron. Rechazó otro ID de instrumento y una versión de estado sin soporte. Detectó un recurso alterado antes de abrir el instrumento. Python y JavaScript verificaron el paquete y también pasó la ruta MIDI original.

<a id="同音高ノートの強弱をwavで検証"></a>
## Verificar la expresión de notas de igual altura con WAV

Se añadió una comparación WAV que atenúa solo la primera nota en el fotograma 3600. Detecta si la expresión se pierde al guardar, se aplica a ambas notas o llega a la nota incorrecta. La ABI de C en Windows generó WAV idénticos con bloques de 257 y 509 fotogramas. CLAP Validator registró 34 éxitos y 10 omisiones. Queda por verificar el envío a una nota concreta y la reapertura de un proyecto en un DAW.

<a id="独立dawで同音高ノートの消音とプリセット復元を検証"></a>
## Al superponer dos notas A4 en una instancia CLAP del DAW de Windows x64, ambas terminaron al soltar la primera, incluso en canales MIDI separados. La reapertura y la captura WASAPI del proceso reprodujeron la forma de onda. Con instancias separadas, la salida coincidió con la suma de las tomas individuales con un error absoluto máximo de 7,46 × 10⁻⁹. Se recuperó un preajuste nativo de ganancia 0,5 tras cambiarla a 0,75. Coincidieron los bytes de estado guardados y la forma de onda al reabrir. El comprobador WAV puede utilizarse en otros anfitriones.

Verificar el fin de notas superpuestas y la recuperación de un preajuste en un DAW independiente

<a id="独立dawでvst3サイドチェインとプリセットを復元"></a>
## Restaurar una cadena lateral y un preajuste VST3 en un DAW independiente

El complemento VST3 de referencia acepta ahora la entrada y salida de programa estéreo con detector mono solicitadas por el DAW independiente. Se volvió a verificar la ruta mono existente. Los 512 cuadros a 48 kHz coincidieron con la referencia tras reabrir el proyecto nativo y deshacer la desconexión de la ruta. Se guardó un preajuste de ganancia 0,5 y se recuperó después de cambiarla a 0,75. La nueva exportación y la reproducción del proceso WASAPI coincidieron exactamente con la forma de onda esperada.

<a id="vst3とclapで共有する検出音と比較用wavを追加"></a>
## Añadir WAV compartidos de detector y comparación para VST3 y CLAP

El mismo OSTFP puede generar los WAV a 48 kHz del detector mono, las entradas de programa y las salidas esperadas para VST3 y CLAP. Los archivos de 512 cuadros se comprobaron con el PCM de los anfitriones de referencia. El explorador de un solo módulo de un DAW independiente detectó VST3. El TUID en orden COM de Windows coincidió tras convertirlo al ID de clase canónico. La clase incorrecta se rechazó y ambos SDK comprobaron las discrepancias entre la entrada auxiliar y principal y entre mono y estéreo. El DAW seguía examinando otros complementos instalados, por lo que queda pendiente guardar y reabrir VST3 en formato nativo.
