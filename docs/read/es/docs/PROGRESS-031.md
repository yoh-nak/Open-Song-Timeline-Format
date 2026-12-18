<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-031.md)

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

[Todos los registros](PROGRESS.md) · 3001–3100

<a id="clapサイドチェインのコールバックを3つのレートで計測"></a>
## Medir la llamada de audio de la cadena lateral CLAP a tres frecuencias

El anfitrión WASAPI de referencia encaminó por separado el programa estéreo y el detector mono. Los 3900 bloques de las compilaciones Release a 44,1, 48 y 96 kHz y Debug a 48 kHz coincidieron con el PCM de referencia de la ABI C y conservaron la entrada del detector. El tiempo máximo fue de 2,389 ms en la ejecución continua de 3000 bloques a 48 kHz. No se observaron excesos de la duración del bloque ni E/S de proceso. El CRT de depuración registró cero asignaciones y liberaciones durante el procesamiento y seis de cada una en el control. El flujo de distribución de Windows incluye una prueba sin dispositivo de audio.

<a id="独立dawでサイドチェインの保存再生undoを検証"></a>
## Verificar el guardado, la reproducción y Deshacer de la cadena lateral en un DAW independiente

Un DAW independiente en Windows x64 cargó el programa estéreo y el detector mono existentes. El detector alimentó el compresor CLAP con su salida principal desconectada. Los 3000 cuadros a 48 kHz coincidieron con la referencia antes de guardar, después de reabrir y después de deshacer la desconexión. Sin la ruta, la exportación coincidió con la señal seca. El hash del estado guardado del complemento coincidió con la referencia. La nueva comprobación de reproducción del proceso WASAPI también coincidió exactamente en ambos canales. Windows Performance Recorder rechazó el inicio de la traza del sistema y quedan pendientes las esperas del hilo.

<a id="clapコールバックの時間メモリー確保ioを実測"></a>
## Medir el tiempo, la asignación de memoria y la E/S de CLAP

Un dispositivo de Windows a 48 kHz alojó el grafo fijo CLAP. Tres pruebas de 300 bloques a 44,1, 48 y 96 kHz y una prueba continua de 3000 bloques a 48 kHz coincidieron con el PCM de referencia. Ninguna llamada superó la duración observada de su bloque. La llamada más larga de la prueba de 3000 bloques duró 3,7654 ms y hubo un exceso independiente del plazo estimado de la cola del anfitrión. El CRT compartido de depuración registró cero asignaciones y liberaciones en 300 llamadas a 48 kHz y 15 de cada una en el control de activación y desactivación. Los contadores de E/S de Windows no registraron actividad durante las llamadas. Queda por medir las esperas individuales del hilo y otros asignadores.

<a id="独立dawでゲイン平均化フィルターディレイを照合"></a>
## Verificar la ganancia, el filtro de promedio y el retardo en un DAW independiente

El grafo fijo de Portable DSP se añadió como ejemplo CLAP. Las pruebas de bloques divididos y reinicio pasaron a 44,1 y 48 kHz. El validador CLAP independiente aprobó 18 casos y omitió 26. En un DAW independiente de Windows x64, los 96 000 cuadros del impulso estéreo a 48 kHz coincidieron con la onda esperada. Guardar y reabrir en formato nativo dio una salida idéntica. La captura WASAPI del proceso también coincidió tras alinear el inicio. Quedan por medir la duración, la asignación de memoria y la E/S bloqueante durante las llamadas de audio.

<a id="独立dawでportable-dspのclapゲインを保存再読込"></a>
## Guardar y reabrir la ganancia CLAP de Portable DSP en un DAW independiente

Un perfil aislado de Transit detectó la ganancia CLAP y guardó el ajuste de 0,5. La reproducción avanzó en el sistema de audio silencioso. Las exportaciones estéreo Float32 a 48 kHz, antes de guardar y después de reabrir, coincidieron con la mitad de la amplitud de control en los 96 000 fotogramas. Con un dispositivo abierto mediante WASAPI, la captura del proceso también coincidió exactamente en ambos canales tras alinear los 96 000 fotogramas. Quedan por medir la salida analógica, el tiempo de ejecución, la memoria y la E/S durante la llamada de audio.

<a id="同一のdawprojectを2つの独立dawで保存再読込書き出し"></a>
## Guardar, reabrir y exportar el mismo DAWproject en dos DAW independientes

Dos DAW independientes en Windows x64 colocaron el mismo clip DAWproject en los fotogramas 12 000–42 000 y verificaron el movimiento, deshacer, guardar y reabrir en formato nativo. Con la sesión y la exportación a 48 kHz, Float32 coincidió con la forma de onda esperada a −3 dB, con un error absoluto máximo de 1,12×10⁻⁸ y silencio fuera del clip. Exportar de 44,1 a 48 kHz superó la tolerancia. El flujo de distribución verifica la referencia de pista y la conservación del WAV. Pasaron las 15 pruebas locales.

<a id="同じdawprojectを別のdawで取り込めるトラック構造に変更"></a>
## Exportar una estructura de pistas que otro DAW pueda leer

Transit v0.7.6 indicó que omitía un clip de audio al abrir la estructura anterior. Al exportar con la referencia a la pista en el nodo Lanes superior, importó el mismo WAV en los fotogramas 12 000 a 42 000. Se verificó el guardado, el movimiento al inicio, la acción de deshacer y la reapertura del proyecto nativo. Los valores Float32 del recurso guardado coincidieron exactamente con los del PCM original tras la conversión. Ambos canales del render estéreo coincidieron con la referencia a −3 dB, con error absoluto máximo de 1,12×10⁻⁸ y silencio fuera del clip. Las dos estructuras pasaron las pruebas de esquema oficial y de navegador.

<a id="独立dawのfloat32書き出しを配線ゲイン込みで照合"></a>
## Comprobar la salida Float32 de un DAW independiente con la ganancia de su ruta

Con la sesión y la exportación a 48 kHz, las exportaciones PCM16 de la mezcla y de la pista individual difirieron del WAV de origen. La mezcla Float32 coincidió con la referencia a −3 dB sin desplazamiento, con un error absoluto máximo de 1,12×10⁻⁸ y silencio exacto a ambos lados. El verificador aceptó −3 dB y detectó una discrepancia en el fotograma 12 005 con 0 dB. Pasaron la comparación exacta PCM16 existente y las ocho pruebas unitarias.

<a id="dawprojectの直接取込で配置とundoを照合する試験を追加"></a>
## Añadir una comprobación de la colocación y la acción de deshacer al importar DAWproject

En Windows x64, Fender Studio Pro 8.0.0.110141 abrió directamente el archivo DAWproject y extrajo el WAV con el mismo hash. Los eventos guardados confirmaron la colocación inicial, el movimiento al comienzo y la restauración al deshacer. La sesión guardada volvió a abrirse. La mezcla mono PCM16 a 48 kHz difirió del WAV original desde el fotograma 1 del silencio inicial. El verificador aceptó el registro de colocación e informó de la diferencia en el PCM. Se superaron seis pruebas unitarias y la prueba existente de importación del WAV.

<a id="保持済みwavを独立dawのネイティブバンドルに保存"></a>
## Guardar el WAV retenido en el paquete nativo de un DAW independiente

El WAV retenido y verificado se colocó en una pista de muestras de LMMS. El paquete creado por el DAW incluyó el WAV y lo referenció mediante una ruta relativa. Al reabrirlo en otro proceso y al trasladar la carpeta se volvió a obtener exactamente el mismo PCM estéreo a 48 kHz. La salida permaneció en silencio fuera de los fotogramas 12 000 a 42 000. La diferencia máxima con el WAV original en la posición prevista fue de 355 unidades PCM16. Al desplazar un fotograma la ventana interior, la diferencia máxima bajó a una unidad. La colocación exacta por muestra, la importación directa de DAWproject y la acción de deshacer quedan por verificar.

<a id="独立dawのプロジェクトで保存した音色を再現"></a>
## Recuperar un preset guardado en un proyecto de un DAW independiente

En Windows x64, LMMS 1.3.0-alpha.2 guardó un proyecto nativo con el banco 3 y el preset 42 resueltos a partir de la visita y una nota A4 de prueba. Al reabrirlo en otro proceso se reprodujeron exactamente los 192 000 fotogramas de PCM16 estéreo a 48 kHz. El control con el banco 5 y el programa 17 de origen quedó en silencio. Volver a vincular explícitamente la copia del recurso reprodujo el mismo PCM. El guardado nativo conservó una ruta absoluta y el DAW rechazó la prueba con referencia relativa. La importación directa de OSTFP, la acción de deshacer y el funcionamiento en tiempo real quedan por verificar. [Procedimiento de aceptación](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="保存した音色の対応表を別プロセスで再読込"></a>
## Reabrir el mapa de sonidos guardado en otro proceso

Otro proceso de referencia volvió a abrir el mapa, el OSTFP y el SoundFont externo, eligió el mismo preset en la Visit y reprodujo el PCM Float32 exacto. Se rechazaron el mapa, el recurso y el archivo modificados, el recurso ausente y un banco inválido. Los rechazos no crearon el directorio de salida. [Pasos para reproducir](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="保存されたbankprogramを外部音源の別の音色に対応付ける"></a>
## Mapear un banco y programa guardados a otro preset del instrumento receptor

Dos receptores usaron la misma Visit con banco 0:5 y programa 17. Uno recuperó su estado CLAP y el otro seleccionó el banco 3 y preset 42 de un SoundFont externo autorizado. Tras verificar el ID y el hash del recurso, FluidSynth reprodujo y liberó la nota. Rechazó los números de origen directos. JavaScript volvió a comprobar las identidades guardadas del mapa, recurso, partitura y PCM. [Procedimiento de prueba](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="project-syncの読み直し中に不正な応答を診断"></a>
## Diagnosticar respuestas malformadas durante una actualización de Project Sync

Los clientes Project Sync de JavaScript y Python diagnostican respuestas malformadas durante una lectura pendiente y mantienen la solicitud. Siguen ignorando respuestas destinadas a otra suscripción, revisiones anteriores y respuestas tras completar la lectura o desconectar el cliente. Los paquetes npm y wheel anteriores reprodujeron excepciones de ejecución. Los paquetes reconstruidos aceptaron la revisión 2 y la revisión 3 de deshacer en los mismos ejemplos. [API Referencia](../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

<a id="受け側のプロジェクト試験用に照合済みのwavと配置を用意"></a>
## Preparar WAV verificados y posiciones para probar el proyecto receptor

Tras verificar el WAV incorporado al DAWproject, el comando genera el WAV original a 48 kHz, un WAV silencioso para delimitar la exportación e información de colocación. El material existente reprodujo el clip de 30 000 muestras y el intervalo previsto. El control en el navegador siguió pasando. Audacity portátil mostró avisos de asociación de archivos y búsqueda de plugins. Tras reiniciar, el canal de comandos no estuvo disponible dentro del tiempo de espera. No se observó guardado ni reapertura en Audacity. [Pasos para reproducir](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

<a id="独立プレーヤーのwasapi出力を別プロセスで照合"></a>
## Comprobar la reproducción WASAPI desde otro proceso

En Windows se capturó la salida WASAPI de FluidSynth 2.6.3 por proceso como PCM Float32 a 48 kHz. Se verificaron el hash del SoundFont externo y los datos de interpretación, así como el intervalo y la liberación de las notas. Con presión, el pico izquierdo fue cerca del 50,4 % del control y el derecho coincidió. Ninguna captura tuvo discontinuidades de paquetes ni errores de marcas de tiempo. [Pasos para reproducir](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="独立プレーヤーで外部soundfontとmpeを再生"></a>
## Reproducir SoundFont externo y MPE en un reproductor independiente

La interpretación de OSTFP se entregó a un proceso independiente de FluidSynth como archivo MIDI estándar. Se verificó primero el SoundFont externo obligatorio. El PCM confirmó el inicio, la liberación y la presión en un canal. Se probó el renderizado rápido y el controlador de archivo con periodos de 128 y 512 muestras. La salida de dispositivo y las devoluciones de llamada de un DAW siguen sin verificar. [Pasos para reproducir](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="配布sdkから外部プリセットの引き継ぎを確認"></a>
## Comprobar la transferencia de presets externos con SDK instalados

El host de referencia vuelve a verificar la identidad del OSTFP seleccionado antes de leer el preset autorizado. Un proceso separado comprobó una selección coincidente y un archivo sustituido. La comparación entre sistemas incluye los informes del preset obligatorio ausente, incorrecto y correcto. [Procedimiento y criterios de aceptación](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

En Windows, FluidSynth 2.6.3 renderizó el SoundFont externo verificado. Las 10 240 muestras a 48 kHz produjeron el mismo hash de PCM Float32 que la carga directa. Se rechazaron los recursos ausentes y discrepantes, y se conservaron los bytes de la partitura y del archivo.

<a id="必須外部素材をホストから渡してostfpを開く"></a>
## Abrir OSTFP con los recursos externos obligatorios del host

Los SDK de desarrollo de TypeScript y Python abren OSTFP con recursos obligatorios tras verificar el SHA-256. Ambas pruebas cubrieron datos ausentes, hashes coincidentes o incorrectos, hashes sin declarar, ID no declarados y límites excedidos. Se conservaron la identidad y las entradas originales. El acceso y procesamiento en un producto real siguen sin verificar. El siguiente paso es registrar los resultados de importación en una aplicación de terceros. [API y el uso.](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="受け側の配置undo再読込をwav照合に追加"></a>
## Añadidas colocación, deshacer y reapertura a la comparación WAV

El registro receptor vincula colocación, deshacer, rehacer y reapertura con los hashes del DAWproject original, el proyecto guardado y el WAV exportado. El control del navegador y un registro elaborado pasaron; se rechazó un deshacer que no restauró la posición. El guardado y la exportación en una aplicación independiente siguen sin verificar. [Pasos para reproducir](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

<a id="wasapiの遅延対照で波形と音声イベントを同時確認"></a>
## Comparadas la forma de onda WASAPI y los eventos durante un retraso deliberado

El retraso del bloque 80 vació la cola y ambos canales quedaron en silencio en la muestra relativa 33.123. ETW vinculó dos objetos al proceso y no registró eventos seleccionados de interrupción o descarte. Se rechazó como control una ejecución con una diferencia anterior. [Pasos para reproducir](SDK_ADOPTION.md#compare-an-intentional-buffer-stall-with-captured-samples)

<a id="wasapiのプロセスループバックで波形を照合"></a>
## Comparada la forma de onda del bucle WASAPI del proceso

El bucle de proceso en Windows x64 verificó las 96.000 muestras estéreo de 48 kHz procesadas con ganancia, filtro y retardo y 64 muestras silenciosas a cada lado. Los controles rechazaron la pérdida de una muestra, un canal modificado y la falta de silencio. La salida física sigue sin verificarse. [Pasos para reproducir](SDK_ADOPTION.md#compare-the-process-loopback-waveform)

<a id="wasapiのキュー警告を音声エンジンのイベントと照合"></a>
## Avisos de cola WASAPI correlacionados con eventos del motor de audio

La salida de Windows procesó 1.800 bloques silenciosos. Se correlacionaron 1.805 notificaciones del mismo cliente. El bloque 851 tuvo una notificación durante el aviso de cola y ningún evento de interrupción o descarte seleccionado. La continuidad audible sigue sin verificarse. [Pasos para reproducir](SDK_ADOPTION.md#match-render-warnings-to-windows-audio-engine-events)

<a id="wasapiのdsp処理時間とバッファー提出時間を分けて確認"></a>
## Medidos por separado los tiempos de DSP y entrega del búfer en WASAPI

La salida Windows x64 procesó ganancia, filtro y retardo durante 6.000 bloques a 48 kHz, y cadena lateral durante 3.000 bloques a 44,1 kHz. Coincidió todo el PCM previo a la entrega. En la primera ejecución se observó un exceso del tiempo estimado de cola no vacía y tres lecturas de cola vacía. En la segunda no se observó ninguno. La medición no identifica interrupciones del dispositivo. [Pasos para reproducir](SDK_ADOPTION.md#measure-render-submission-separately-from-dsp)

<a id="winmmのmpe送受信時刻を照合する試験を追加"></a>
## Añadida la comprobación de tiempos MPE con WinMM

Se compiló la sonda en Windows x64. Se verificaron la enumeración, el rechazo de puertos inválidos y secuencias incompletas, y ocho casos de comprobación de trazas. Windows MIDI Services y un bucle dedicado no estaban disponibles en este equipo, por lo que no se enviaron mensajes. [Pasos para reproducir](SDK_ADOPTION.md#capture-mpe-timing-on-a-dedicated-winmm-loopback)

<a id="独立音源でmpeのプレッシャーとチャンネル再利用を検証"></a>
## Presión MPE y reutilización de canales verificadas en un sintetizador independiente

En Windows x64, FluidSynth 2.6.3 recibió bytes MIDI verificados contra OSTFP reabierto. La presión dejó el otro canal idéntico. Con inicialización, el canal reutilizado coincidió con una nota nueva. Al omitirla, la nota reutilizada quedó atenuada. All Sound Off silenció ambas notas activas en la muestra 5.120. MIDI-CI y la transmisión en vivo siguen sin verificar. [Pasos para reproducir](SDK_ADOPTION.md#compare-mpe-playback-in-an-independent-synthesizer)

<a id="mpeのメンバーチャンネルを参照音源で検証"></a>
## Canales miembro MPE verificados con un instrumento de referencia

El instrumento C++ en Windows x64 recibió posiciones en muestras y bytes MIDI. El PCM a 48 kHz confirmó presión y liberación individual de notas La4 superpuestas, reutilización de canales y silencio tras el reinicio. Se rechazaron la omisión de la inicialización, una nota incorrecta y un byte adicional. La negociación MIDI-CI y el envío en vivo siguen sin verificar. [Pasos para reproducir](SDK_ADOPTION.md#render-mpe-member-messages-with-a-standalone-receiver)

<a id="受け側dawのwav書き出しを絶対フレームで照合"></a>
## Comparación del WAV devuelto por un DAW en tramas absolutas

El verificador alinea la exportación al origen declarado y coteja el PCM conservado y el silencio alrededor. Los controles de Chrome fuera de línea pasaron con orígenes 0 y 250. Rechazó un retraso de una trama y la falta de silencio final. REAPER siguió en el escaneo VST pese a una configuración aislada y un índice existente, por lo que guardar y reabrir quedan pendientes.

<a id="dawprojectの保存位置でweb-audioの出力を照合"></a>
## Verificación de Web Audio en la posición guardada de DAWproject

Chromium sin interfaz colocó el clip conservado, confirmó el silencio a ambos lados y cotejó 30.000 tramas tras cuantizar a PCM16. Registró la diferencia máxima en Float32 y rechazó un clip desplazado porque sus límites no coincidían.

<a id="代替音声をdawprojectに配置して再読込を検証"></a>
## Colocación de audio conservado en DAWproject y verificación de la reapertura

El ZIP incorpora el WAV conservado de 30.000 tramas en el intervalo derivado de la partitura de 12.000 a 42.000. Al reabrir y validar con los esquemas oficiales Project y MetaData se comprobaron la posición en segundos, la ruta al master y el WAV incluido. Se rechazaron posiciones, destinos y WAV de comparación modificados.

<a id="曲の途中に置いた代替音声をwavの部分範囲から書き出す"></a>
## Exportación de un tramo WAV conservado situado más adelante en la partitura

La alternativa en el Source Tick 240 comprueba por separado las tramas 12.000 a 42.000 de la partitura, 11 a 30.011 de la entrada, 19 a 30.019 del recurso conservado y 3 a 30.003 del DSP compensado. Python, JavaScript y el lector multimedia de Windows coincidieron en la salida de 30.000 tramas, que excluye las muestras de control fuera del tramo.

<a id="windowsのメディア読み取り結果をostfpの代替音声と照合"></a>
## Verificación del PCM del lector multimedia de Windows frente a la alternativa OSTFP

Media Foundation leyó el WAV exportado. Las 36.000 tramas con cambio de tempo y las 48.000 con tempo fijo coincidieron byte a byte con la alternativa vinculada. El informe registra los Tick de la partitura, el intervalo del WAV y el intervalo del grafo tras compensar tres tramas. El SDK de Python publicado reprodujo el mismo PCM.

<a id="代替wavの書き出し結果をjavascriptの受け側で照合"></a>
## Verificación de la exportación WAV conservada con el receptor JavaScript

JavaScript cotejó la exportación de Python y su informe con el OSTFP original, el informe de transferencia, el WAV y PCM y el preajuste suministrado. Rechazó cada una de las cinco sustituciones de identidad. El SDK npm publicado verificó la misma transferencia.

<a id="外部素材のハッシュ不一致と引き継ぎレポートの変更を検出"></a>
## Detección de discrepancias de hash de recursos externos y cambios en el informe de transferencia

Si los bytes proporcionados por el anfitrión no coinciden con el SHA-256 declarado, se informa la ubicación exacta del campo del manifiesto. La exportación del WAV conservado puede cotejar los bytes exactos del informe con un hash suministrado aparte. Se rechaza un cambio de espacios y se conserva el WAV existente.

<a id="不足している外部素材をostfpの事前診断で特定"></a>
## Localización de recursos externos ausentes en la comprobación previa de OSTFP

Python y TypeScript informan del ID del recurso, el miembro del manifiesto y el puntero JSON a la entrada de la matriz. Si falta un recurso obligatorio, la lectura se bloquea y se conservan el hash y el número de bytes de la fuente capturada. Los recursos opcionales ausentes aparecen como advertencias.

<a id="反復境界を照合するostfpとwav受入素材を生成"></a>
## Material de aceptación OSTFP y WAV para el límite de repetición

El material reúne el OSTFP cotejado por Python y JavaScript, las entradas de detector y señal principal y las referencias WAV continua y con reinicio. Registra la diferencia de salida al convertir el detector a Float32 y detecta el primer error en la trama 55 si se usa la salida continua como resultado del reinicio. Queda pendiente una exportación del anfitrión receptor.

<a id="反復境界でコンプレッサーの状態維持とリセットを比較"></a>
## Comparación del estado del compresor y el reinicio en el límite de repetición

Se probó la liberación guardada de ocho tramas con un detector silenciado durante la repetición. Python, JavaScript y la ABI de C 1 confirmaron que el estado continuo conserva la atenuación inicial y que el reinicio explícito da ganancia unitaria desde la primera trama repetida. El borrado de la anulación y Undo conservan los mismos ajustes.

<a id="反復するvisitのモノ検出をネイティブabiで照合"></a>
## Verificación del detector mono de Visit repetido mediante la ABI nativa

Se compararon 110 tramas estéreo a 48 kHz con una selección Comp guardada, la repetición silenciada explícitamente y la anulación eliminada. El detector mono y su duplicación estéreo explícita produjeron bytes Float32 idénticos mediante la ABI de C 1. Coincidieron las divisiones de bloque en el límite de repetición y las que lo cruzaban. La diferencia absoluta máxima frente a la salida Float64 del SDK fue de unos 1,59×10⁻⁸.

<a id="独立ホスト向けのサイドチェインwav受入素材を追加"></a>
## Material WAV de cadena lateral para anfitriones independientes

El verificador vincula el grafo guardado, exporta WAV para la señal principal y el detector mono y compara las capturas con el detector activo, tras la reapertura y con el detector en silencio. En Windows x64 aceptó las referencias a 44,1 y 48 kHz y rechazó una captura incorrecta del detector en silencio y un archivo de entrada modificado. Queda por comprobar el guardado, la reapertura y la exportación en un DAW independiente.

El verificador devuelve diagnósticos legibles por máquina para exportaciones incompatibles y discrepancias de PCM. Una frecuencia de muestreo incorrecta en la captura del detector silenciado conserva los demás resultados.

<a id="visitのモノ検出配線を明示マトリクスで保持"></a>
## Conservar el detector mono de una Visit con una matriz explícita

Una matriz explícita del grafo guardado duplica el detector mono en los dos canales del compresor estéreo. Python y JavaScript conservan la ruta al seleccionar, borrar y abrir de nuevo la Visit, y comparan el detector y el PCM tras las repeticiones. Se rechaza una fuente estéreo conectada directamente a la entrada mono.

<a id="モノ検出のfloat64レンダーとネイティブfloat32出力を比較"></a>
## Comparación del detector mono entre Float64 y Float32 nativo

El renderizador serial admite un detector mono con programa estéreo. En 257 fotogramas por ruta a 44,1 kHz, el error máximo fue cero para ganancia, filtro y retardo y aproximadamente 1,49×10⁻⁸ para el compresor. El PCM nativo completo y por bloques desiguales tras reiniciar fue idéntico en ambas rutas.

<a id="選択dspグラフと実測したネイティブ経路を照合"></a>
## Comparación del grafo DSP seleccionado con la ruta nativa observada

A 44,1 kHz se compararon las configuraciones de ganancia, filtro y retardo y de detección mono antes de verificar sus registros WASAPI. Se rechazaron para cada ruta un grafo distinto, una frecuencia incorrecta y un ID ausente. La comparación de grafos obtuvo el mismo resultado con el lector público del SDK 1.0.0.

<a id="ostfpの事前診断に実行時abiの照会を接続"></a>
## Consulta de la ABI en ejecución durante la apertura de OSTFP

El ejemplo Python informa ahora de las versiones de documentos, la ABI cargada, las capacidades y los símbolos nativos. Coincidieron dos registros WASAPI a 44,1 kHz y se rechazaron cuatro con una frecuencia o un procesador distinto. Si falta la biblioteca, se puede preservar el original y la ruta nativa preparada aparece como no disponible.

<a id="テンポが変わるostfpの代替wavを照合"></a>
## Verificación del WAV conservado a través de un cambio de tempo

El SDK convierte 960 ticks, con un cambio de 120 a 240 BPM, en 36 000 fotogramas. Python y JavaScript coinciden en el intervalo y el PCM16 tras compensar tres fotogramas, tanto en desarrollo como con SDK 1.0.0. Se rechazó el paquete que cambió el tempo y los resúmenes sin adaptar los tramos WAV.

<a id="代替wavの再レンダーで遅延補償とテールを検証"></a>
## Verificación de la compensación y la cola al reproducir el WAV conservado

El grafo generó 48 007 fotogramas con un retardo y cola de siete y una compensación de tres. Al retirar los tres primeros, los 48 000 del intervalo de ticks guardado coincidieron con el WAV de referencia. JavaScript comparó el mismo PCM. Se rechazó una cola de dos fotogramas y se conservó el WAV existente.

<a id="ostfpの代替wavをportable-dspの再レンダーと照合"></a>
## Comparación del WAV conservado con una ejecución de Portable DSP

El grafo Portable DSP guardado procesó 48000 fotogramas mono a 48 kHz en un intervalo de 960 ticks a tempo fijo. El PCM16 de Python coincidió exactamente con el WAV de referencia. JavaScript repitió el cálculo y verificó el resumen Float64 y los bytes del WAV exportado. La comparación rechazó la forma de onda anterior, ajena a ese cálculo.

<a id="ostfpの代替音声を書き出すときに外部プリセットを照合"></a>
## Verificación del preset externo al exportar el audio conservado en OSTFP

La previsualización comprueba el preset facilitado por el host con el resumen declarado y conserva el OSTFP y el WAV. Rechaza los bytes incorrectos o demasiado grandes, la ausencia del resumen y los recursos obligatorios sin resolver. JavaScript compara byte por byte el WAV exportado por Python con el archivo original del paquete.

<a id="別環境のサイドチェイン検証で保存プロジェクトと配線記録を照合"></a>
## Vinculación del proyecto y el enrutamiento a la verificación de la cadena lateral

La comparación WAV registra los resúmenes del proyecto y el enrutamiento y permite recalcular un informe anterior. A 44,1 y 48 kHz se verificaron los informes previos y nuevos del host de referencia y se rechazó un registro de enrutamiento sustituido. Dos arranques de un DAW independiente con perfil aislado se detuvieron durante la búsqueda de plugins, antes de exportar.

<a id="wasapiのクライアントレートと実際のブロック長を比較"></a>
## Comparación de frecuencias de cliente y tamaños de bloque en WASAPI

En Windows x64 con mezcla compartida a 48 kHz, las rutas de ganancia, filtro y retardo y de compresión con detector mono procesaron 150 bloques cada una a 44,1, 48 y 96 kHz. El PCM antes del envío coincidió y ninguna llamada observada superó la duración de su bloque. A 44,1 kHz se observaron 441–889 y 441–448 fotogramas por bloque respectivamente. A 48 kHz ambas rutas procesaron 480 y a 96 kHz, 960–972.

<a id="wasapiトレース照合の適合試験を配布工程に追加"></a>
## Pruebas de aceptación de trazas WASAPI en la distribución

Cinco pruebas autónomas comprueban el cruce de trazas externas con datos de ejemplo. El flujo de distribución de Windows las ejecuta desde el ZIP de fuentes extraído de Portable DSP. El resultado cuenta los intervalos de procesamiento por debajo de la resolución QPC. El comprobador rechaza una observación sin intervalos medibles.

<a id="wasapiの処理窓を外部トレースと照合できるようにした"></a>
## Preparación de los intervalos de WASAPI para el cruce con trazas externas

Windows x64 registró el ID del hilo de audio y los intervalos QPC de dos rutas estéreo a 48 kHz, con 150 bloques cada una. Pasaron tres CTests, cuatro verificaciones de registros y ocho pruebas con trazas simuladas por ruta. Windows Performance Recorder no pudo habilitar el perfilado del sistema. Las esperas y la E/S síncrona quedan sin observación por ETW.

<a id="dsp処理区間のwindowsプロセスioを測定"></a>
## Medir la E/S del proceso de Windows durante el DSP

En Windows x64, la compilación Release observó 300 bloques por cada ruta a 48 kHz. Detectó una lectura síncrona de control en cada ejecución y ninguna lectura, escritura u otra operación durante el DSP. Pasaron las dos autopruebas y la verificación de los comprobantes.

<a id="wasapiのdsp処理中にデバッグcrtのヒープ操作を測定"></a>
## Medir la actividad de memoria del CRT de depuración durante el DSP de WASAPI

En Windows x64, la compilación Debug detectó cuatro operaciones de asignación y cuatro liberaciones al preparar y destruir el procesador de la DLL. A 48 kHz, 300 bloques por caso mostraron cero asignaciones y liberaciones en este CRT durante el procesamiento de ganancia, filtro y retardo y de cadena lateral. Pasaron tres pruebas sin dispositivo y la verificación de la medición guardada.

<a id="wasapi観測を実際にロードしたdllに紐付け"></a>
## Vincular las observaciones WASAPI con la DLL cargada

La salida compartida de Windows x64 midió 300 bloques estéreo a 48 kHz en cada caso, con ganancia, filtro y retardo y con cadena lateral de detector mono. El PCM coincidió y ningún procesamiento excedió la duración del bloque. La cadena lateral registró una observación de relleno cero. Se rechazaron otra ruta de DLL y las observaciones o calificaciones modificadas.

<a id="オフラインdspの拒否理由を要求内の位置に紐付け"></a>
## Localizar en la solicitud los rechazos de DSP sin conexión

Las API de renderizado de Python y TypeScript indican en la solicitud dónde se rechaza la frecuencia, el número de canales, el ID del grafo, la falta de detector o su puerto. El ejemplo registra la ubicación y la causa devueltas por el SDK.

<a id="midi-20レシーバーをsdk配布時の適合試験に追加"></a>
## Añadir el receptor MIDI 2.0 a la aceptación de la distribución del SDK

La aceptación en Windows x64 utilizó el SDK 1.0.0 publicado e incluyó el receptor nativo. Se verificaron 53 archivos. Pasaron cinco pruebas de comparación, entre ellas el rechazo de un binario distinto, un error excesivo y un reinicio fallido. Sigue pendiente la ejecución alojada en los tres entornos.

<a id="midi-20のumpをcレシーバーで鳴らす"></a>
## Renderizar UMP de MIDI 2.0 con un receptor C++

El receptor C++ para Windows x64 renderizó 2112 fotogramas a 48 kHz en un bloque y en bloques divididos. El PCM coincidió y el error máximo frente al cálculo independiente fue de aproximadamente 5,34×10⁻⁸. El reinicio durante una nota activa produjo silencio. Se rechazaron el canal incorrecto y la falta de inicialización.

<a id="midi-20で重なる同音を別々に消音する参照例を追加"></a>
## Añadir un ejemplo MIDI 2.0 que apaga notas superpuestas por separado

La segunda nota La4 se apagó antes que la primera. Su índice se reutilizó mientras se mantenía la presión de la primera nota. La versión de desarrollo y el SDK publicado 1.0.0 verificaron diez paquetes y cuatro rechazos. La salida a hardware sigue sin verificarse.

<a id="両サンプルレートで検出ルートだけを無効にしたostfpを照合"></a>
## Verificar en ambas frecuencias los cambios de OSTFP limitados al detector

La prueba de distribución CLAP en Windows x64 reabrió en procesos separados proyectos OSTFP a 44,1 kHz y 48 kHz tras cambiar únicamente el indicador de la ruta del detector. Los 3000 fotogramas de cada caso activo, reabierto y desactivado coincidieron exactamente. Se rechazaron los controles sin cambio de ruta o con el WAV principal alterado. La pantalla de inicio del DAW independiente mostró que la exploración de un VST3 instalado dejó de responder.

<a id="サイドチェインの配布試験に441-khzと無効ルートの対照を追加"></a>
## Añadir 44,1 kHz y un control sin detector a la prueba de distribución

La prueba de distribución CLAP en Windows x64 comparó 3000 fotogramas por caso para la salida original, la reapertura y el detector desactivado a 48 kHz, además de la reapertura a 44,1 kHz. Todos los errores absolutos máximos fueron cero. El nuevo intento con una configuración separada de REAPER se detuvo al explorar VST, por lo que aún no se ha verificado la exportación de un DAW independiente.

<a id="サイドチェインの再読込と検出ルート無効時のwavを個別に照合"></a>
## Comparar por separado los WAV tras reabrir y con el detector desactivado

En Windows x64 se compararon 3000 fotogramas de la salida CLAP de referencia a 48 kHz. Los casos con ruta activa, tras reabrir y con detector a cero coincidieron exactamente con lo esperado, y se rechazó el WAV procesado como control. Pasaron cuatro pruebas WAV. El DAW independiente se detuvo al explorar VST y su exportación sigue sin verificarse.

<a id="同じostfpのサイドチェインをvst3とclapで照合"></a>
## Verificar la cadena lateral de un OSTFP con VST3 y CLAP

En Windows x64, procesos separados VST3 y CLAP leyeron el mismo recurso detector mono de un OSTFP. Las 512 muestras por canal a 48 kHz coincidieron con los resultados esperados. La edición de ganancia solo afectó a VST3 y se recuperaron ambos PCM originales. Python y JavaScript superaron las pruebas con el SDK de desarrollo y el publicado 1.0.0. También pasó la prueba existente de enrutamiento VST3.

[Reproducir la prueba del detector compartido de VST3 y CLAP](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

<a id="他社daw向けのサイドチェインwav素材と照合を追加"></a>
## Se añadieron archivos WAV y comparación para la exportación de cadena lateral de otro DAW

Se prepararon WAV del programa estéreo y del detector mono desde un OSTFP verificado y se añadió la comparación de exportaciones. El anfitrión de referencia reabrió 3000 cuadros en otro proceso, con coincidencia exacta a 44,1 y 48 kHz. Se detectó un desplazamiento de un cuadro y la conversión a PCM24 quedó dentro de la tolerancia. Queda pendiente la exportación desde un DAW de terceros.

[Reproducir la comprobación WAV de cadena lateral](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

Al repetir la prueba de distribución se reprodujo un aviso del validador independiente de CLAP por el procesamiento lento de valores subnormales. La cadena lateral x86-64 los trata como cero durante el DSP y la prueba confirmó que tanto el éxito como el rechazo restauran el modo de coma flotante del anfitrión.

<a id="同じclapバイナリーの独立検証とostfp再現を照合"></a>
## Vinculación de validación independiente y reproducción OSTFP al mismo binario CLAP

En Windows, clap-validator 0.4.1 verificó el ciclo de vida del módulo de cadena lateral y aprobó 32 pruebas. Se guardaron los motivos de 12 omisiones. Con el mismo módulo se guardó y reabrió un OSTFP, y el anfitrión de referencia cotejó 4500 cuadros de PCM y la ruta del detector en otro proceso.

[Reproducir la validación independiente de CLAP y la reapertura OSTFP](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

<a id="独立ホストの編集ログを成果物と照合"></a>
## Cotejo de registros de edición del anfitrión independiente con artefactos

Un modo opcional del verificador de inicio de Tools coteja el registro del DAW con los artefactos de vista previa, guardado, reapertura y deshacer para Core y OSTFP. La captura del anfitrión de referencia en Windows y su revisión sin conexión verificaron cuatro casos y dieciséis eventos. Se rechazó un cambio en la reapertura incluso tras recalcular el resumen del registro. Falta una captura de un DAW de terceros.

[Verificar el registro de transacciones del anfitrión independiente](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

<a id="windowsの音声出力でモノのサイドチェインを照合"></a>
## Verificación de una cadena lateral mono en una salida de Windows

La salida compartida de Windows verificó 3000 bloques estéreo a 48 kHz. El detector mono independiente aplicó la misma atenuación a ambos canales y coincidieron todas las muestras de salida y del detector. El procesamiento superó una vez la duración del bloque y se observó dos veces un relleno de cola de cero. También pasaron las pruebas básicas y de cadena lateral sin dispositivo.

[Reproducir la prueba WASAPI de cadena lateral](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

<a id="windowsの共有音声出力で連続処理を観測"></a>
## Observación del procesamiento continuo en una salida compartida de Windows

La salida WASAPI predeterminada procesó 3000 bloques estéreo a 48 kHz. Coincidieron todas las muestras de ganancia, filtro y retardo, y el reloj de audio avanzó unos 30 segundos. La salida recibió silencio. Ningún procesamiento superó la duración de su bloque ni se observó la cola vacía. El mayor intervalo entre eventos fue de unos 29,05 ms.

[Reproducir la observación WASAPI](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

<a id="3つのosで受入試験を比較するci経路を追加"></a>
## Se añadió una vía de CI para comparar resultados de aceptación en tres sistemas operativos

La CI de distribución está configurada para guardar y cotejar seis grupos con el SDK instalado y la ABI C en cada SO. En Windows aprobaron los seis grupos con el SDK 1.0.0 publicado y se verificaron 44 archivos. Las pruebas unitarias comprobaron el rechazo ante un SO o código distinto, pruebas omitidas, cambios en PCM o una biblioteca incorrecta. Queda pendiente ejecutar la CI de Linux y macOS.

[Comparar resultados de aceptación entre sistemas operativos](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

<a id="参照受入試験の結果と成果物をまとめて保存"></a>
## Registro conjunto de resultados y artefactos de aceptación

Un punto de entrada ejecuta las pruebas existentes de capacidades, Portable DSP, Tools, MIDI y OSTFP. Registra por separado los resultados superados, fallidos y omitidos, y conserva el entorno, las trazas y los resúmenes. La verificación detectó archivos alterados, ausentes y adicionales.

[Matriz de aceptación de referencia](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

<a id="bankprogramを受信側の音色に割り当て"></a>
## Asignación de Bank y Program al sonido del receptor

El receptor cambió su asignación con el mismo OSTFP y restauró el sonido en otro proceso solo al coincidir bus, canal, banco y programa. Nueve rechazos diagnosticaron asignaciones ausentes o duplicadas, instrumentos o estados ausentes, estados alterados o selecciones de la partitura sin resolver y conservaron ambos archivos. Se verificó con Python y JavaScript en desarrollo y con el SDK 1.0.0 publicado.

[Reproducir la asignación de sonido MIDI](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

<a id="ostfpから音源の保存状態を復元"></a>
## Restauración del estado del instrumento desde OSTFP

El anfitrión de referencia CLAP en Windows x64 guardó el estado del instrumento y lo restauró desde OSTFP en otro proceso. Coincidieron las 64 muestras de cada canal a 48 kHz y los bytes del estado guardado de nuevo. La ausencia del instrumento, un ID distinto o una versión incompatible preservaron el OSTFP. Se rechazó un miembro alterado durante la lectura. Las pruebas pasaron con Python y JavaScript en desarrollo y en el SDK 1.0.0 publicado.

[Reproducir la transferencia del estado del instrumento](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="反復とテンポ変更をまたぐdspシークを照合"></a>
## Verificación de la búsqueda DSP en una repetición con cambio de tempo

En Windows x64, a 48 y 96 kHz, la salida continua y la salida tras volver a procesar el prefijo coincidieron byte por byte. El reinicio en la misma posición limpió el estado de retardo y ganancia. También se comprobaron el bypass con latencia alineada y la cola. El SDK 1.0.0 publicado y una biblioteca ABI 1 anterior reprodujeron los resultados por separado. Queda pendiente medir los callbacks en un anfitrión real.

[Reproducir las pruebas de búsqueda DSP](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

La prueba del heap en C++ con ganancia y retardos fijos superó la verificación. No se observaron reservas ni liberaciones de memoria de C++ durante el cambio de bypass, el procesamiento de la cola ni el primer proceso tras un reinicio fuera del callback.

Se midió por separado el anfitrión de referencia CLAP con cadena lateral a 48 kHz. Con 64 cuadros, 4 de las 20 000 llamadas CLAP excedieron el periodo del bloque. Con 1024 cuadros no hubo excesos. El PCM coincidió con el DSP directo en ambos tamaños.

<a id="clap参照音源で同音ノートの途中停止を検証"></a>
## Verificar la cancelación de notas solapadas en el instrumento CLAP de referencia

Las notas OSTF se asignaron a ID de nota CLAP. Al cancelar una nota, otra de igual altura siguió sonando. El host de referencia de Windows x64 comparó la salida con PCM renderizado de forma independiente y comprobó que variar los bloques conservaba la salida.

[Reproducir las pruebas de notas CLAP](SDK_ADOPTION.md#clap-note-identity-and-scoped-cancellation)

<a id="mpeの独立した発音とチャンネル再利用を照合"></a>
## Verificar notas MPE independientes y reutilización de canales

Se solaparon dos notas A4 y se comprobó la presión dirigida, la liberación independiente y la inicialización al reutilizar un canal. Se rechazaron seis condiciones que incluyen canales insuficientes y una Upper Zone heredada. El SDK de desarrollo y el SDK 1.0.0 publicado reprodujeron el resultado en Python y JavaScript.

[Reproducir las pruebas MPE](SDK_ADOPTION.md#mpe-note-identity-and-channel-reuse)

<a id="visit入口の音色選択をmidi-10とmidi-20で照合"></a>
## Comparar la selección de instrumento al entrar en una Visit con MIDI 1.0 y MIDI 2.0

Se comprobaron seis casos de Bank Select y Program Change al inicio de una Visit. La versión de desarrollo y el SDK 1.0.0 publicado coincidieron en Python y JavaScript. Con una ruta configurada se produjeron mensajes MIDI 1.0 o un UMP MIDI 2.0. La falta de datos, el orden empatado y las rutas sin resolver impidieron la salida.

[Reproducir las pruebas de entrada de Visit](SDK_ADOPTION.md#bank-and-program-at-a-visit-entry)

<a id="ostfp事前判定から代替wavの書き出しまで検証"></a>
## Verificar OSTFP desde el control previo hasta la exportación del WAV conservado

El host de referencia usó un informe de confianza y un intervalo solicitado para exportar los bytes originales del WAV conservado. Rechazó dependencias cambiadas, un resumen incorrecto y un informe incompleto. Los intentos simultáneos publicaron un solo archivo completo y conservaron el OSTFP y las salidas existentes.

[Instrucciones de exportación del WAV conservado](SDK_ADOPTION.md#export-the-checked-retained-wav)

<a id="ostfpの読み取りと原本保持を個別に判定"></a>
## Evaluar por separado la lectura y la conservación del original OSTFP

La API de comprobación previa se añadió a las versiones de desarrollo de Python y TypeScript. Ambas devuelven los mismos resultados para un OSTFP válido y otro con un resumen WAV incorrecto. La preescucha, el renderizado sin conexión y la ejecución en tiempo real requieren comprobaciones independientes.

[Contrato y ejemplos de comprobación previa](SDK_ADOPTION.md#ostfp-opening-preflight)

<a id="ostfp引き継ぎで保存済み設定と代替音声を照合"></a>
## Comprobar los ajustes guardados y el audio conservado al transferir OSTFP

En Windows x64 coincidieron el código de desarrollo y el SDK 1.0.0 publicado en Python y JavaScript. Se comprobó la conservación de ajustes si falta el complemento, el estado y resumen del preset externo y los 48.000 fotogramas de audio conservado. Los cambios en la entrada, el grafo, los ajustes o el intervalo solicitado se rechazaron antes de decodificar.

El validador correspondiente a la edición devuelve el código de error y la ruta del miembro si no coincide su SHA-256. Un error de integridad de bytes no tiene un JSON Pointer.

[Reproducir la transferencia de OSTFP](SDK_ADOPTION.md#ostfp-handoff-with-retained-audio)

<a id="同じ音高のノートを個別に制御する受入試験を追加"></a>
## Prueba de aceptación para controlar notas de la misma altura por separado

Los paquetes publicados del SDK 1.0.0 y el código de desarrollo coincidieron en los ID de nota, el destino de presión y los fotogramas al reabrir OSTFP con Python y JavaScript. La ABI C 1 en Windows x64 verificó el control y el fin de cada voz, el reinicio y la división de bloques. La pérdida en un canal MIDI 1.0 fijo se informa con ID y Tick.

[Reproducir la prueba de notas solapadas](SDK_ADOPTION.md#stacked-note-instrument-acceptance)

<a id="portable-dspの受入試験をc-abiに拡張"></a>
## Aceptación de Portable DSP mediante la ABI C

Una compilación nueva de Windows x64 y una DLL existente de la ABI C 1 coincidieron en ganancia, retardo, biquad y entrada lateral a 44,1 y 48 kHz. Se comprobaron las particiones, el reinicio y el rechazo de entradas no válidas. La prueba de memoria del procesador preparado se superó por separado. Queda por verificar la reproducción sostenida, los tiempos de las llamadas y la E/S en un host independiente.

En el host CLAP de referencia, otro proceso verificó 4.500 fotogramas, los ajustes guardados y el enrutamiento tras reabrir. Las mediciones registraron llamadas que superaron el período del bloque.

[Reproducir las pruebas de la ABI C](SDK_ADOPTION.md#native-processor-acceptance)

<a id="第三者向けのsdk受入試験を整備"></a>
## Preparar pruebas de aceptación del SDK para terceros

JavaScript y Python coincidieron en los hallazgos de capacidades y las salidas DSP. Las pruebas cubren ofertas acotadas, rechazos y salidas de ganancia, retardo y filtro. En Windows se guardaron y reprodujeron 62 casos pareados de Tools y 18 de descubrimiento e inicio.

[Adopción y aceptación para terceros](SDK_ADOPTION.md)

<a id="空のクリップにノートを保存する公開core-apiを追加"></a>
## Añadir una API pública de Core para preparar notas en un clip vacío

Los SDK de desarrollo de TypeScript, JavaScript y Python permiten preparar notas sobre un score revisado. La API verifica el clip y el SHA-256 de origen, cambia solo su lista de notas, y se usa en los ejemplos WAV. Pasaron dieciocho pruebas en Windows.

[Preparar un candidato Core desde WAV](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

<a id="音声フレームをsource-tickに変換するcore-apiを追加"></a>
## Añadir una API de Core para convertir marcos de audio a ticks de origen

TypeScript, JavaScript y Python convierten los marcos de audio en fracciones exactas reducidas desde un origen y una frecuencia de muestreo explícitos. Los ejemplos WAV usan esta API pública.

[Alinear los marcos de audio con el score](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

<a id="wavからcoreへの保存候補をjavascriptとpythonで照合"></a>
## Comparar candidatos WAV a Core en JavaScript y Python

Catorce pruebas en Windows cubrieron la alineación y preparación con instalaciones aisladas de los paquetes publicados del SDK 1.0.0. Coincidieron los límites fraccionarios, incluido el tempo decimal, y cada implementación produjo los mismos bytes Core con la revisión de la otra.

[Preparar un candidato en JavaScript](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

<a id="単音wavからcoreスコアの保存候補を作成"></a>
## Preparar un score Core desde un WAV monofónico

El ejemplo guarda las posiciones revisadas en un clip melódico vacío y modifica únicamente su lista de notas. Pasaron once pruebas con el SDK de Python 1.0.0 publicado. El validador no informó de diagnósticos para el Core generado a partir del WAV incluido.

[Crear un Core candidato](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

<a id="wavのノート候補をテンポマップに合わせる"></a>
## Alinear notas candidatas de WAV con el mapa de tempo

El SDK de Python 1.0.0 publicado convierte los límites de las notas candidatas en ticks de origen fraccionarios desde un origen de WAV elegido. Pasaron siete pruebas en Windows, con cambios de tempo, candidatos que colapsan en la cuadrícula y conservación de los archivos.

[Ejemplo de alineación de notas con ticks](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

<a id="単音wavのピッチ推定を追加"></a>
## Añadir estimación de la altura para WAV monofónico

El ejemplo en Python estima la altura en una o más ventanas de un canal seleccionado de un WAV PCM. El JSON conserva las posiciones de las ventanas sin estimación. Se superaron seis pruebas en Windows, incluidas la agrupación de ventanas contiguas y la separación mediante silencio. Ocho ventanas del WAV de nota sostenida incluido devolvieron entre 440,02 y 440,48 Hz.

[Ejemplo de análisis de altura en WAV](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

<a id="sdk-100を正式公開"></a>
## SDK 1.0.0 publicado

El mismo commit superó las pruebas de distribución y de nueve operaciones con las versiones mínimas de ejecución en Windows, Ubuntu y macOS. Se verificó la ABI C de Portable DSP y se cotejaron cinco descargas públicas con el paquete npm, la rueda de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. La especificación OSTF se mantiene en 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-1.0.0.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

<a id="sdk-100の正式公開候補を作成"></a>
## Preparar la versión candidata del SDK 1.0.0

Las pruebas aisladas de distribución de npm y wheel pasaron en Windows. Las API estables del SDK 0.15.0 no cambiaron y se añadieron dos API de repetición de OSTFP en TypeScript. La publicación requiere verificar el commit candidato en tres plataformas.

[Verificación y distribución](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="ostfpの反復apiをsdk-10の安定化候補に追加"></a>
## Candidatas para SDK 1.0 las API de repetición de OSTFP

Las dos API de repetición de OSTFP en TypeScript se verificaron como incorporaciones respecto al SDK 0.15.0 publicado. En Windows, nueve operaciones se ejecutaron con las versiones mínimas. Los ZIP candidatos de enrutamiento estático y revisión de grabaciones coincidieron con Python.

[Operaciones candidatas a estabilidad](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="sdk-0150を互換性検証の基準に採用"></a>
## SDK 0.15.0 como referencia de compatibilidad

Los paquetes npm y wheel publicados coincidieron con los hashes del registro. Se incorporó la importación de repeticiones en Core independiente al alcance de estabilidad propuesto. Las 16 entradas de TypeScript y 18 de Python de nueve operaciones conservaron sus declaraciones y formas de llamada. En Windows, la conversión de MusicXML pasó con las versiones mínimas y el cliente C de Portable DSP funcionó con la DLL candidata.

[Registro de publicación del SDK 0.15.0](../../../releases/receipts/SDK-0.15.0.json)

<a id="ostfpの反復プレビューで録音のフレームを確認"></a>
## Revisión de tramas de grabación en la vista previa de repeticiones OSTFP

TypeScript y JavaScript permiten revisar ventanas PCM WAVE nativas. El ejemplo compartido coincide con Python en las tramas de origen de cada Visit, el SHA-256 del recurso y el ZIP candidato. Rechaza revisiones modificadas y devuelve el ZIP original al reutilizar el plan guardado.

[Ejemplo de importación con revisión de grabación](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="typescriptとjavascriptでostfpにmusicxmlの反復を取り込む"></a>
## Importación de repeticiones de MusicXML en OSTFP desde TypeScript y JavaScript

Las instalaciones aisladas del paquete npm y la rueda de Python coincidieron en la vista previa y los bytes del candidato OSTFP con enrutamiento estático de Production. El caso verificó la conservación de recursos y el rechazo de archivos, mapas de compases o vistas previas modificados. La revisión de grabaciones sigue disponible en Python. No se ejecutó la CI alojada.

[Ejemplo de importación de repeticiones en OSTFP](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="sdk-0150を正式公開"></a>
## SDK 0.15.0 publicado

El mismo commit pasó las pruebas de distribución en Windows, Ubuntu y macOS. Se publicaron el paquete npm, la rueda de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. Las cinco descargas coincidieron byte por byte con los archivos verificados antes de publicar. La especificación es OSTF 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-0.15.0.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

<a id="sdk-0150の公開判定"></a>
## Evaluación del SDK 0.15.0

El SDK 0.15.0 incluye repeticiones finitas de MusicXML en Core independiente y ejemplos WAV de Portable DSP. Usa OSTF 6.0.0. Se comparan el commit candidato y sus paquetes en Windows, Ubuntu y macOS con el SDK 0.14.0.

<a id="typescriptとjavascriptで単体coreにmusicxmlの反復を取り込む"></a>
## Importación de repeticiones MusicXML a Core independiente desde TypeScript y JavaScript

La operación mapea los compases escritos de MusicXML al orden de reproducción de un Score Core 6.0.0 existente. Conversion en TypeScript y JavaScript ofrece API de vista previa y preparación. La vista previa y los bytes del candidato coincidieron con el ejemplo de Python. La propuesta de estabilidad mantiene sus nueve operaciones.

[Mapa de compases y ejemplo](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="sdk-10に向けて配布物と最低ランタイムを照合"></a>
## Preparación de paquetes y entornos mínimos para el SDK 1.0

El paquete npm y la rueda del SDK 0.14.0 construidos localmente pasaron nueve pruebas en Windows con Node.js 22.0.0 y Python 3.11.0. La verificación del ZIP de fuentes compara el alcance del SDK, el archivo de bloqueo npm y las versiones de los paquetes. El candidato formal requiere comprobar su commit exacto en tres plataformas.

[Evaluación de la versión candidata del SDK 1.0](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="sdk-10の安定化候補を言語別の対応表に掲載"></a>
## Operaciones candidatas del SDK 1.0 en la tabla por lenguaje

La tabla incluye las entradas y API públicas de nueve operaciones candidatas en TypeScript/JavaScript y Python. La comprobación compara las operaciones y los 32 enlaces a API en las cuatro ediciones con el alcance legible por máquina. La tabla recoge los resultados publicados del SDK 0.14.0 y las pruebas requeridas para los paquetes candidatos a 1.0.

[Operaciones candidatas a estabilidad en el SDK 1.0](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="安定api候補の差分を配布検証で確認"></a>
## La distribución comprueba los cambios en las API candidatas

Si cambia una declaración TypeScript o una forma de llamada de Python, se comprueban la operación, el nombre exportado, los hashes anterior y posterior y la justificación de compatibilidad. Las pruebas de la versión 0.14.0 y la comparación local pasaron sin cambios. Se rechazaron cambios sin revisar y registros duplicados u obsoletos.

<a id="sdk-0140を互換性検証の基準に採用"></a>
## SDK 0.14.0 como referencia de compatibilidad

El paquete npm y la rueda publicados del SDK 0.14.0 coincidieron con el registro y se compararon con paquetes recompilados en Windows. Las declaraciones TypeScript y las formas de llamada de Python coincidieron para las nueve operaciones candidatas. Un cliente C compilado del código publicado también produjo el mismo resultado con la biblioteca ABI 1 de trabajo.

[Informe de verificación publicado del SDK 0.14.0](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
