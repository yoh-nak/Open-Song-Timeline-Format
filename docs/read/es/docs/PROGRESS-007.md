<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-007.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-007.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-007.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-007.md)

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

[Todos los registros](PROGRESS.md) · 601–700

<a id="2026-11-29--候補production付きostfpの限定ベロシティ保存を検証"></a>
## 2026-11-29 — Verificar el almacenamiento de velocidad limitada de OSTFP con Production

En ambos SDK, se trasladó 5.4 ZIP con Production al candidato y se reincorporó después de la edición de velocity de un solo clip. Production ha confirmado que los cambios en este artículo son sólo SHA-256 de Score, y la política de uso ininterrumpido de la Hach Production de Manifest, los bajos del estado de activos y plugins, la orden de las herramientas y fuentes sonoras, el bipas y la utilidad. Se utilizan 13 tipos TypeScript y 11 Python. Los distribuidores y los productos de estudio no están verificados. El siguiente proyecto es el camino para determinar un conjunto de múltiples clips del candidato OSTFP.

<a id="2026-11-29--候補ostfpの限定ベロシティ確定"></a>
## 2026-11-29 — La velocidad limitada de la OSTFP.

Se añadió la designación de candidato a la API de almacenamiento de un solo clip de ambos SDK. El candidato Reader se examina pre- y posteriormente y se identifica con todo el identificador ZIP. 5.4 Candidato de origen ZIP confirmó el rechazo de la edición de los resultados, el mantenimiento de los activos y el historial, el antiguo identificador de paquete. Se han realizado 13 pruebas de diseño y objeto de TypeScript y 11 pruebas de Python. El viaje de los candidatos con el paquete Production, varios clips, estudio productos reales no se han verificado. A continuación, verifique el estado de los hashes y herramientas dependientes en la configuración con Production candidato.

<a id="2026-11-29--候補coreのベロシティ編集"></a>
## 2026-11-29 — La velocidad de la core.

En TypeScript y Python, se ha activado la solución de rango de sección de core 6.0.0 candidato y el almacenamiento de velocidad limitada de un solo score. Mantener los controles de dependencia tradicionales y confirmar el rechazo a los bajos después de la conservación, la reutilización, los valores antiguos y la extensión de dependencia. Se han realizado 13 pruebas de TypeScript y 11 pruebas de Python. La confirmación de los candidatos a la OSTFP y el viaje en los productos reales de Studio están fuera del objeto de esta verificación. A continuación, el contrato de conservación del candidato OSTFP y la ruta de reincorporamiento existente.

<a id="2026-11-29--限定編集から外れる保存結果の拒否を配布試験に組み込み"></a>
## 2026-11-29 — El rechazo de los resultados de la edición limitada se incluye en el examen de distribución.

Utilizando los paquetes que pueden ser aceptados en el candidato Reader, se añadió al proceso de distribución que el controlador de recepción de estudio rechazará la modificación adicional del título del paquete y la modificación del mixer que ha actualizado correctamente el hash de referencia. Se realizó un examen con cuatro grupos normales y se realizó una verificación de distribución de ambos SDK. El resultado es `artifacts/sdk-distribution-gFDJaD/verification.json` y `studioCandidateFixture.sdkUnexpectedChangesRejected` Se ha registrado. Los productos de estudio no están verificados. El siguiente proyecto se ajusta a la operación de los estándares y a las pruebas de distribución real.

<a id="2026-11-29--studio限定編集のcompanionを再束縛した期待値と照合"></a>
## 2026-11-29 — El estudio de Redacción Limitada de Companion se ha vuelto vinculado con el valor de las expectativas.

El controlador de recepción creó las expectativas de los miembros reales de los hechos de puntuación de la producción original y de DSP y los hechos de referencia de la producción existentes, comparando con los hechos conservados.`sdk-distribution-w8D1KM` Los tres ficheros de contraseña han pasado. Se ha cambiado el valor de mixer de Production, se ha creado un ZIP candidato válido que ha actualizado las referencias de Production de DSP y los hashes de impacto total de Manifest, y se ha confirmado que los controladores de recepción rechazan la modificación del contenido de Production. La redistribución y la reconstrucción de los productos de estudio no se han verificado. El siguiente proyecto se reunirá con los registros de recepción del producto y las últimas normas y pruebas de distribución.

<a id="2026-11-29--studio受入で限定編集以外のmanifest変更を検出"></a>
## 2026-11-29 — Descubra los cambios de Manifest en la recepción de estudio, excepto la edición limitada

La comparación Manifest de los controladores de recepción se extendió a todos los campos, excepto SHA-256 en el documento de encuesta con Score. El candidato Reader continúa conectando a los miembros reales con SHA-256`sdk-distribution-w8D1KM` Sólo el nombre de la canción, el nombre de la canción y el título secundario y el título secundario fueron enviados por el archivo de contraste OSTFP. Por otra parte, se confirmó que los controladores de recepción que han cambiado el nombre del paquete, metadatos y declaraciones de activos externos en ZIP que puede leer SDK se rechazan. La reconstrucción de la distribución y los productos reales de Studio no se han verificado. El siguiente trabajo se adaptará al alcance de la edición y el resultado de la recepción de la compañía almacenada en las mismas condiciones.

<a id="2026-11-29--副題のみの受入ケースを含む配布一括試験が通過"></a>
## 2026-11-29 — Sólo se realizan los exámenes de entrega, incluidos los casos de admisión.

Reestableció y instaló ambos SDK, y realizó los exámenes de CLI, OSTF Tools, Save Render, Proyecto y esquema candidato. El identificador de puntuación de OSTF y OSTFP, que cambió sólo el subtitulo, coincidió, y también pasó la recuperación original de 5.4 estándar. Sólo los nombres de la canción, los nombres de la canción y los subtipos y los subtipos, sólo cuatro grupos se verán publicados en el esquema previsto.`artifacts/sdk-distribution-w8D1KM/verification.json` Reincorporó la distribución de los resultados. Los productos de estudio no están verificados. El siguiente proyecto está en consonancia con las normas oficiales que permanecen para la inspección de almacenamiento en el caso de recepción del producto.

<a id="2026-11-29--副題だけを変更するstudio受入ケースを追加"></a>
## 2026-11-29 — Sólo cambia el subtitulo y añade el caso de admisión de estudio.

El controlador de recepción permitió que sólo los subtitulos pudieran examinar los cambios, y agregó el cuarto caso de contraste a la editación del estado inicial, la edición del nombre de la canción, el nombre de la canción y los subtitulos del examen de distribución. El npm existente. `sdk-distribution-R0ct2a` En el único OSTF y OSTFP editado, la puntuación del identificador de bit completo de los resultados, mantenimiento del nombre de la canción, restablecimiento de ZIP fija 5.4 confirmado. También se confirmó que cinco pruebas de esquema publicadas para los archivos de contraste solo subtitulos y que se rechazará si el nombre de la canción no ha sido cambiado en el caso de los nombres de la canción. No se realizó la prueba de distribución única y la prueba del producto real de Studio. El siguiente proyecto es la reconstrucción de los registros de distribución, incluido el caso 4 y las condiciones de recepción.

<a id="2026-11-29--studio受入チェッカーに指定ビルドの識別子を追加"></a>
## 2026-11-29 — Añadir un identificador de la construcción especificado al controlador de recepción de estudio

`--product-build` Se puede añadir y guardar el nombre de archivo especificado, SHA-256 y el tamaño de los bites. `declaredProductBuild` Me he hecho registrar.`sdk-distribution-R0ct2a` En el archivo de contraste de paquete único, los archivos de npm fueron entregados como archivos de identificación subcontrolada y se confirmó la conformidad con el SHA-256 solicitado por un comando distinto. También se confirmó la compatibilidad de los comandos existentes y el rechazo de la bandera repetida. El funcionamiento de los productos de Studio no se ha verificado. El siguiente proceso es determinar si los archivos y registros de ejecución obtenidos en la construcción del producto pueden ser verificados bajo las mismas condiciones de recepción.

<a id="2026-11-29--共通保存処理を組み込んだ配布版の一括検証が通過"></a>
## 2026-11-29 — La versión distribuida que se integra en el procesamiento de almacenamiento común ha sido verificada.

Reconstruido npm y wheel, incluyendo la versión de TypeScript que compartió el procesamiento de almacenamiento. En el caso de la versión de instalación aislada de Converter y el almacenamiento del anfitrión, se confirmó el mantenimiento de los activos, el rechazo de los antiguos identificadores de entrada y la no escritura en las fuentes de salida existentes. También se ha realizado una verificación única, incluida el diseño y el esquema de candidatos, el modelo de audio, las herramientas de OSTF y el examen de recibo de estudio, y los registros de distribución. `artifacts/sdk-distribution-R0ct2a/verification.json`y Los registros de los exámenes de productos de Studio se añaden a la guía de coordinación. No se realizó la verificación en los productos de estudio que respondieron a los candidatos. El siguiente proyecto se ajusta a la forma de almacenamiento de los resultados de la recepción del producto y el registro de adecuación de los candidatos.

<a id="2026-11-29--ローカル素材を保持するホスト編集保存例を追加"></a>
## 2026-11-29 — Añadir ejemplos de edición y almacenamiento de host para mantener un activo local

`examples/sdk/edit_candidate_subtitle_with_local_asset.mjs` Se añadió el SHA-256 de entrada, la redacción de subtitulos, la redistribución del activo core objeto, y el almacenamiento y descarga de archivos separados. Utilice el mismo procesamiento de salida nuevo que TypeScript Converter para crear una salida de un archivo temporal completado. Tanto el npm y el árbol de trabajo existentes, los identificadores de los activos han sido mantenidos, los antiguos identificadores de los archivos han sido rechazados y las no escritas a la fuente de salida existente han sido verificadas. Los exámenes CLI existentes, incluidos las ruedas de aislamiento, han pasado. La reconstrucción de la distribución después del movimiento de los ayudantes y los productos reales de Studio no se han verificado. El siguiente proyecto consiste en la reexecución de los nuevos resultados de distribución y la conexión con la recepción del producto.

<a id="2026-11-29--ローカル素材に束縛したcoreリソースの対照試験"></a>
## 2026-11-29 — Exámenes de contraste de recursos core vinculados a los activos locales

Creó dos OSTFP candidatos con el mismo puntuación, y agregó a uno solo una declaración de activos de Manifest y un activo de notas con hash.`sdk-distribution-5ZVhFF` En ambos CLI de npm y rueda de aislamiento, la lista de inventos no vinculados en el enlace se hizo vacía y confirmó que la edición de subtitulos y la proyección 5.4 logró. Después de la proyección, la declaración de activo, la vinculación y el trabajo completo resuelto coincidieron con la entrada. También se ha confirmado la negativa de la parte no vinculada y se ha actualizado el tabla de respuesta de operaciones. No se realizó la reconstrucción de los productos y distribuciones de estudio. El siguiente proyecto se adaptará a este caso de contraste con el procedimiento de lectura y almacenamiento del anfitrión.

<a id="2026-11-29--未束縛coreリソースに対する操作別対応を検証"></a>
## 2026-11-29 — Verificar la reacción de operaciones indefinidas a los recursos core.

`sdk-distribution-5ZVhFF` En el npm y la rueda de izolación, los candidatos OSTFP, incluyendo los activos de notas no vinculadas, han comprobado la edición de subtitulos de inventario y las proyecciones de 5.4. Después de la edición limitada del subtitulo, también se mostró el mismo ID no vinculado en la inventaría del anfitrión. 5.4 La proyección `SDK.UNRESOLVED_RESOURCE` No lo devuelven y no lo crearon. El original también fue mantenido en pleno trabajo. Se añadió una tabla diferente de operaciones al guía de cooperación de Studio, incluyendo la respuesta de activos externos y activos obligatorios. No se realizó la reconstrucción de los productos y distribuciones reales de Studio. El siguiente proyecto es el caso de contraste que explica la vinculación de los activos locales y la conformidad de las condiciones de recepción del producto.

<a id="2026-11-29--ホスト例で未束縛リソースを外部素材と区別"></a>
## 2026-11-29 — Diferenciar los recursos no vinculados con los activos externos en el ejemplo de host.

En el caso de la inventación del candidato OSTFP, se añadió una lista de pases de documentos, tipos e identidad de recursos no vinculados, y los pases de documentos necesarios de transparencia. Establecido. `sdk-distribution-5ZVhFF` En ambos Validator, se confirmó que los activos de notas no vinculadas declarados a los resultados aparecen en la pantalla del anfitrión y se diferencian de la lista de activos externos. Los caminos sin activos, los activos exteriores no resoltos de advertencia y el rechazo de descarga de los activos exteriores obligatorios también se han confirmado en el test CLI distribuido. La reconstrucción de la distribución y el estudio de los productos reales no se han realizado. El siguiente proyecto se adaptará a las diferentes condiciones de respuesta operativas que utilizan la misma inventaría con materiales de coordinación.

<a id="2026-11-29--外部素材を選択時のostfpに照合するホスト例を追加"></a>
## 2026-11-29 — Añadir el ejemplo de host que se corresponde con la OSTFP al elegir un activo externo

`examples/sdk/check_host_external_asset.mjs` Se añadió. Después de que el archivo SHA-256 sea elegido, el anfitrión lea con límite máximo los bajos de los activos locales preparados después de la aprobación. Los candidatos y los fijos 5.4 confirmaron el identificador de los activos de archivo y el hash de declaración. El número de candidatos que se presentan en el caso 5.4. `SDK.STALE_ARTIFACT` y se negó. En el primer examen, la rueda de aislamiento no pudo leerse de la caja de arena, por lo que se reexaminó con una conducción lectible,`sdk-distribution-5ZVhFF` El examen de adecuación de ambos SDK y el esquema público previsto ha sido aprobado. No se realizó la reconstrucción de los productos y distribuciones reales de Studio. El siguiente trabajo se ajusta a los casos de uso de los activos verificados y a las condiciones de recepción del producto.

<a id="2026-11-29--外部素材照合を候補固定54の隔離配布版で検証"></a>
## 2026-11-29 — Extensión de los activos exteriores para la verificación de la versión de distribución aislada de 5.4

El candidato con la misma declaración de OSTFP y de allí proyectado 5.4 OSTFP estándar, los ingresos del anfitrión se han probado en ambos SDK. No hay hash, no hay coherencia de hash, excede el límite superior, verifica otro tipo de ID de activo y confirma que los bajos devolucionados se mantendrán a pesar de cambiar el buf de entrada original. Verificando el identificador de cada archivo, la salida 5.4 SHA-256 coincidió con ambos SDK. Se realizó el examen de distribución y se realizó el registro de distribución. `artifacts/sdk-distribution-5ZVhFF/verification.json`y Los productos de estudio no están verificados. El siguiente proyecto es la combinación de las condiciones que el anfitrión entrega a la operación los activos adquiridos y los límites entre los vínculos almacenados.

<a id="2026-11-29--ホストが供給した外部素材のバイトを両sdkで照合"></a>
## 2026-11-29 — Los activos exteriores que los anfitriones proporcionan se suman a ambos SDK.

A TypeScript y Python se añadió un API que combina el ID de activo externo de la OSTFP probada con los bajos proporcionados por el anfitrión. Si hay SHA-256 declaración, se solicita la consistencia, y si no, se devolverá el resultado sin identificador de empleo obtenido y la declaración hash. No hay cambios en la adquisición o mantenimiento. En el examen de conformidad entre TypeScript Building y ambos SDK, se confirmó la consistencia, la desacuerda, el exceso de límite superior, el rechazo de la identificación local de activos y el mantenimiento de la lista no resuelta. En el test de Python, los límites superiores que se utilizaron equivocadamente en el argumento de posición se corregieron y reexaminaron para la designación de palabras clave. La reconstrucción de la distribución y el estudio de los productos reales no se han realizado. El siguiente proyecto se unió a la API con una versión distribuida aislada y fija 5.4.

<a id="2026-11-29--警告指定の外部素材を候補から54へ投影"></a>
## 2026-11-29 — Proyecto de los activos externos indicados de alerta a 5.4 del candidato

Como el Manifest 1.4 fija puede expresar los activos exteriores de alerta, ambos SDK han actualizado para mantener la declaración de alerta de alerta a través del examen de descarga, en el caso de las proyecciones de los candidatos. La falta de activos obligatorios y otras condiciones de bloqueo de proyección continúan aplicándose. En el primer edificio de TypeScript se detectó la repetición de nombres de variables, y después de la modificación, se pasó una verificación de distribución. En ambos distribuidos Converter se confirmó la declaración y el mantenimiento del ID no resuelto, la salida de 5.4 con subtitulos, el rechazo de los activos obligatorios. Los registros de distribución `artifacts/sdk-distribution-Dp5Dnr/verification.json`y Los productos de estudio no están verificados. El siguiente proyecto se adaptará a las fronteras de coordinación de los huéspedes que autorizan y solucionan los activos externos.

<a id="2026-11-29--未解決の外部素材を含む候補の操作別対応を照合"></a>
## 2026-11-29 — La respuesta de los candidatos, incluidos los activos externos no resueltos.

`sdk-distribution-pzs1th` En ambos distribuidos Converter, los activos exteriores indicados de alerta no se han resuelto, pero la edición de subtitulos del candidato ha sido exitosa y ha confirmado que mantendrá la declaración original y el ID no resuelto. 5.4 La proyección `unresolved-external-asset` y se rechaza. La primera prueba de proyección fue modificada en función de las condiciones de proyección claras de la implementación. La falta de activos es la falta de ambos. `SDK.UNRESOLVED_RESOURCE` No lo rechazan y no lo conservan. La reconstrucción de la distribución y el estudio de los productos reales no se han realizado. El siguiente proyecto confirmará la compatibilidad con las políticas de proyección de los candidatos con activos externos.

<a id="2026-11-29--外部ホストで未解決の外部素材を区別"></a>
## 2026-11-29 — Distinguir los activos externos no resueltos en el anfitrión externo

`sdk-distribution-pzs1th` En la izolación de npm y la rueda de ambos Validator, el candidato OSTFP confirmó las condiciones de ausencia de los activos externos. En la especificación de alerta se muestra un ID no resuelto y el número de vinculaciones locales existente y el traslado no han cambiado. Se debe designar. `SDK.UNRESOLVED_RESOURCE` De vuelta, el inventario no pudo. Ambos casos se añadieron al examen de CLI distribuido y actualizaron la guía de cooperación de estudio. La reconstrucción de la distribución y el estudio de los productos reales no se han realizado. El siguiente proyecto se adaptará a la respuesta operativa del anfitrión y a los registros de verificación de cada candidato y versión fija.

<a id="2026-11-29--外部ホスト向け候補インベントリ例を両validatorで検証"></a>
## 2026-11-29 — Verificar los ejemplos de inventos de candidatos para anfitriones exteriores en ambos Validator

En el caso de los huéspedes externos, además del identificador de archivo, se aseguró de que la versión pasada de Score, SHA-256 coincidiera.`sdk-distribution-pzs1th` En la izolación de npm y la rueda de ambos Validator, el candidato OSTFP muestra el número de vinculaciones de activos y los trasladores, y se confirma que si se especifica la versión anterior de la diagnosis de vuelta. El comando de inicio que no devuelve JSON también se ha probado independientemente. La reconstrucción de la distribución y el estudio de los productos reales no se han realizado. El siguiente proyecto coincidirá con la exhibición de host en el caso de que el activo externo del candidato no se resuelva y con el rango de respuesta de operaciones diferentes.

<a id="2026-11-29--sectionchord参照を含むostfpのnote分割を配布版で検証"></a>
## 2026-11-29 — Verificar la división de notas de OSTFP con referencia Section/Chord en versión distribuida

Se ha dividido y descargado de nuevo la OSTFP fija 5.4 compatible, incluida la extensión core que se refiere a una nota, sección Chord sin cambios al mismo tiempo. La extensión incluye el bit completo de los resultados, el hash de la producción de los resultados de Manifest después de la actualización y los activos resueltos por Production. También ha pasado el examen de distribución, incluido el esquema de candidatos y el examen de admisión de estudio. Los registros de distribución `artifacts/sdk-distribution-pzs1th/verification.json`y Los productos de estudio no están verificados. El siguiente proyecto coincide con la tabla de respuesta para los huéspedes externos y las condiciones reales del producto.

<a id="2026-11-29--変更対象外のsectionchordを参照する拡張の保持"></a>
## 2026-11-29 — Mantener la extensión que se refiere a Sección Chord fuera de los cambios.

En la edición de notas limitadas de ambos SDK, se trató Sección y Chord, que las auditorias de dependencia resolvieron unilateralmente, como fuera del objeto de cambio. En el ejemplo de trabajo compartido de Velocity Shaper, se negó a mantener los objetos y extensiones de ambos tipos y depender de la Sección no existente y los objetos alterados de Notas y Clip Track. Se han realizado 13 pruebas de TypeScript y OSTF Tools y 11 pruebas de Python. La reconstrucción de la distribución y el estudio de los productos reales no se han realizado. El siguiente trabajo se confirmará en la versión distribuida y, de acuerdo con las mismas condiciones de dependencia dentro del paquete.

<a id="2026-11-29--track依存のcore拡張を維持する限定編集を検証"></a>
## 2026-11-29 — Verificar la edición limitada para mantener la extensión core de la dependencia de track

Combinado con el tipo de referencia de la extensión de rutas 5.4 fija y probado la edición de subtitulos de los candidatos con la extensión actual válida que dependen sólo del Track existente. TypeScript y Python coincidieron con los resultados en OSTFP, manteniendo el contenido y la extensión completa de Track. El SHA-256 de ZIP producido por ambos SDK también coincidió. Se reafirmó en el npm y la rueda aislada, junto con el rechazo de edición de la extensión que depende de todo el documento, y se pasó el examen de distribución de esquema. Los registros de distribución `artifacts/sdk-distribution-q76YK5/verification.json`y No se ha realizado ninguna verificación del producto real de Studio. El siguiente proyecto corresponde a esta edición limitada y a la gama de respuesta de la edición que cambia el objeto de referencia.

<a id="2026-11-29--現在有効な文書依存core拡張を持つ候補の編集を保留"></a>
## 2026-11-29 — Documentos actuales dependen de la extensión core para el candidato de la edición reservada

Actualizó el nombre de la canción y el título secundario de los candidatos únicos OSTF y OSTFP en ambos SDK. Si hay una extensión de core que depende de todo el documento actual, se niega a cambiar los valores y mantendrá el bajto original con la reindicación del mismo valor. La forma de extensión de core 5.4 está mantenida. En el examen de conformidad de candidatos de TypeScript Building y ambos SDK, rechazó la modificación de los subtitulos de ambos formatos, incluida la extensión de dependencia de documentos que corresponde al esquema, y confirmó que la reidentificación de la canción del candidato ZIP devolvió el original. La dependencia `none` También se realizó el examen de mantenimiento de los activos. El siguiente proyecto es el rechazo en la versión de distribución aislada y el tratamiento de la dependencia del objeto. La reconstrucción de la distribución y el estudio de los productos reales no se han realizado.

<a id="2026-11-29--未知core拡張と未束縛素材の同時保持を照合"></a>
## 2026-11-29 — Extensiones de core desconocidas y mantenimiento simultáneo de activos no vinculados.

La entrada de la misma prueba de OSTFP, dependiendo del rango `none` Combinado con la expansión desconocida de core y los activos binarios no vinculados declarados. En los exámenes de compatibilidad de tipo TypeScript y Python, después de la edición del nombre de la canción y la proyección en 5.4 fijo, se mantienen las extensiones y los bajos de los activos, incluidos los indicadores de índice y el escape de Unicode, y los identificadores ZIP de proyección de ambos SDK coincidieron. También se reafirmó el rechazo de los miembros del ZIP. Este examen utilizó SDK de fuente y no se realizó la reconstrucción de la distribución y el estudio de los productos reales. El siguiente proyecto coincide con el alcance de la dependencia de la expansión desconocida y el tratamiento de la edición limitada.

<a id="2026-11-29--同一メタデータの再指定を再構築した配布cliで検証"></a>
## 2026-11-29 — Reconstrucción de la reindicación de los mismos metadatos con el distribuido CLI verificado

Se ha reindicado el nombre de la canción y el subtigo almacenado en el candidato OSTFP en el convertidor de npm y wheel. Se confirmó la compatibilidad completa de los bajos con el ZIP anterior, el mismo identificador I/O, la lista de reincorporados vacíos, la no-script para las fuentes existentes y la negativa a la eliminación si no hay subtitulos. Se ha realizado un examen de distribución, incluido el proyecto y el esquema de candidatos y el examen de recepción.`artifacts/sdk-distribution-aNw5T4/verification.json` Recuperar el logotipo y los resultados. Los productos de estudio no están verificados. El siguiente proyecto corresponde a las diferencias entre las normas oficiales y la implementación de los candidatos.

<a id="2026-11-29--候補ostfpの曲名副題に同じ値を指定した場合の保持"></a>
## 2026-11-29 — Si el nombre de la canción y el subtitulo del candidato OSTFP se especifican los mismos valores.

Los candidatos únicos devolverán el original cuando se especifican los mismos valores, mientras que los candidatos de OSTFP devolverán el error de redistribución de las pruebas del proyecto. En la API OSTFP de TypeScript y Python, los candidatos han permitido que después de la prueba exitosa, el ZIP original y el vazio se vuelvan ligados. La eliminación de los subtipos que no existen es igual a la única. `SDK.UNSUPPORTED_FORMAT` Se ha hecho. El examen de conformidad de los esquemas candidatos de TypeScript Building y SDK pasó, y la reindicación de los títulos y subtitulos confirmó el bit completo. No se realizó la reconstrucción de la versión distribuida aislada y el ensayo del producto real de Studio. El siguiente trabajo es la reindicación en el nuevo CLI de distribución, el identificador de salida y la incorporación no escrita.

<a id="2026-11-29--保存済みrender付き候補の副題編集拒否を検証"></a>
## 2026-11-29 — Recuerda el rechazo de la redacción del subtitulo del candidato con Render guardado

No hay evidencia de incorporación, y los candidatos que tienen un Audi Model Render reeditado,`sdk-distribution-LltG2w` Se ha probado la edición de subtitulos en ambos convertidores de npm y wheel. Ambos piden una revisión separada de Render. `SDK.UNSUPPORTED_FORMAT` Retorno, sin crear salida y mantener el trabajo completo del candidato y los resultados de verificación de los Render existentes. Se ha realizado un examen de fuente para el Audio Model. En este proyecto no se realizó la reconstrucción de la distribución y el examen de los productos de Studio. El siguiente proyecto corresponde a las diferencias entre el alcance de la respuesta de los candidatos y las normas e implementación que permanecen en la versión oficial.

<a id="2026-11-29--候補ostfpの副題編集に依存文書の拒否試験を追加"></a>
## 2026-11-29 — Añadir el examen de rechazo de documentos dependientes a la edición de subtitulos del candidato OSTFP

`sdk-distribution-LltG2w` En el npm y la rueda de izolación, los candidatos integrados con la prueba de la generación y los candidatos preparados con la sesión distribuida se examinaron. Ambos convertidores cambian el título. `SDK.UNSUPPORTED_FORMAT` Se negó, no creó archivos de salida y se aseguró de mantener el bit completo de la entrada. Se han establecido las condiciones de referencia de la API. El rechazo a la edición de subtitulos de los candidatos que tienen solo un Render de audio se examina independientemente en el siguiente proyecto. No se realizó el examen de los productos de estudio.

<a id="2026-11-29--副題編集後の54投影を両配布cliで照合"></a>
## 2026-11-29 — 5.4 Después de la redacción de subtitulos, las proyecciones se distribuyen en CLI.

`sdk-distribution-LltG2w` Utilizando el npm y la rueda de izolación para añadir, reemplazar y eliminar los subtipos de DSP portátil fijo 04 en cada etapa, se proyectó los dos OSTF y OSTFP individuales a 5.4 fijo. En la combinación de los estadios de SDK y edición de 6 rutas, se comprobó que el resultado después de la proyección coincidió completamente en los dos caminos y que se reflejaría el subtitulo especificado o su eliminación. Actualizamos la tabla de respuesta. La reconstrucción de la distribución y el examen de los productos reales de Studio no se realizó en este proyecto. El siguiente proyecto se adaptará al alcance de la respuesta de las operaciones candidatos y el caso de distribución adecuado.

<a id="2026-11-29--スキーマ付き配布一括試験の再実行が通過"></a>
## 2026-11-29 — La entrega de los exámenes en el circuito se reanuda.

Se han completado los exámenes de un máximo de 600 segundos. Audio Model y ambos Converter candidatos Render transferencia y verificación de reproducción, el CLI y el examen de edición de npm y rueda aislada, el examen de diseño y esquema candidato de conformidad, 15 esquemas de configuración pública y 15 archivos de control de recepción de estudio han pasado. `artifacts/sdk-distribution-LltG2w/verification.json` Se reanuda el logotipo de los resultados y las candidaturas. Comisiones de estudio. `d37a1d1` La previsión de Manifest se acepta hasta 1.2.0, por lo que el destino de los candidatos 2.0.0 por producto no se ha verificado. El siguiente proyecto es la última versión pública prevista y el examen de recepción en el ámbito de la adaptación, y la construcción de productos correspondientes.

<a id="2026-11-29--audio-model試験を単独で再検証"></a>
## 2026-11-29 — Reexaminar el modelo de audio por sí solo

El examen de la fuente de audio Modelo, que se refiere a la npm y la rueda, se llevó a cabo por sí solo, y se pasó uno en el Node 24.19.0. El tiempo total fue de 222 segundos y el límite máximo del subproceso anterior superó los 180 segundos. En las herramientas de distribución. `OSTF_DISTRIBUTION_TIMEOUT_MS` Añadió y mostró el comando y la salida obtenida en el momento de la salida del tiempo. En un máximo de 600 segundos se reanuda el examen de distribución con esquema. La confirmación de los registros de distribución y la confirmación del producto real de Studio se rastrean por separado.

Después de pasar el test de edición de CLI en la edificación de TypeScript y la versión de ambos instales, el subproceso del test de fuente de Audio Model se retiró en 180 segundos. Los casos de admisión en el establecimiento público se cumplen con los siguientes exámenes independientes: El examen se repite individualmente y luego se realiza de nuevo.

<a id="2026-11-29--studio受入対照ファイルを公開予定スキーマで照合"></a>
## 2026-11-29 — Estudio recibe los archivos de control publicados en el esquema.

En el examen de distribución con esquema, se añadió un proceso para examinar el estado inicial de los casos de recepción por DSP Portable, tres grupos después de la edición del nombre de la canción y después de la edición del título secundario en el esquema previsto para la publicación. El existente. `sdk-distribution-YUimYG` Se utilizó el npm y la colocación pública de izolación para pasar 15 DSPs Manifest, Score, Production y OSTFP. La primera lista de sujetos incluyó documentos complementarios arbitrarios, por lo que, después de la prueba del candidato Reader, se limitó a los sujetos de contacto con el esquema público a los documentos activos. El almacenamiento y la reproducción de los productos de Studio real no se ha verificado. El siguiente proyecto reexecutará el proceso de distribución después de la modificación y verificará la producción de los registros de verificación y la reincorporación de los resultados.

<a id="2026-11-28--公開予定スキーマの文書間参照を照合"></a>
## 2026-11-28 — En el caso de los documentos que se encuentran en el esquema público.

El Manifest, Production, Expression, Portable DSP, Preparado Distributed Session, Package Evidence y la especificación de la versión de puntuación de Production se incorporaron en el verificador de ubicación pública. Se realizó la compilación de los 15 esquemas de distribución existentes y la reincorporación de los resultados de distribución. Después de actualizar el catálogo, se negó el caso en que los subjetos de los resultados de la expresión y de la evidencia de paquete fueron reemplazados por otra definición válida, y el caso en que los resultados de la producción fueron devueltos a la versión del proyecto. La reconstrucción de SDK, la distribución de URL pública y la verificación de los productos reales de Studio no se realizaron. El siguiente proyecto utilizará el paquete de candidatos producido y el esquema público previsto para reunir las pruebas de adecuación de la gama de respuesta.

<a id="2026-11-28--公開予定スキーマのcompanion版結合を台帳に照合"></a>
## 2026-11-28 — La versión de la Companion de los esquemas está disponible en el registro.

Certificaciones de configuración pública, el manifiesto de 6 roles activos y la versión familiar del esquema de texto, y los documentos complementarios arbitrarios `required: false` Se le permitió entrar en el registro del contrato de transferencia. Se realizó la compilación de los 15 esquemas de distribución existentes y la reanudación de los resultados. La versión antigua de Production, la antigua familia de la Sesión Distribuida, la versión del proyecto de Package Evidence, el permiso de la versión antigua de Manifest y los cinco casos de eliminación de las restricciones obligatorias de los documentos complementarios se negaron a actualizar el catálogo. No se realizó la revisión de SDK y la verificación de los productos reales de Studio. El siguiente proyecto es el cumplimiento de las reglas de vinculación que fijan la versión de referencia entre los esquemas publicamente previstos y los casos de adecuación de candidatos.

<a id="2026-11-28--公開予定スキーマの名前空間と版結合を台帳に照合"></a>
## 2026-11-28 — El nombre de la versión y el espacio del esquema están listados en el registro.

El certificador de ubicación pública aseguró que el espacio de nombre del catálogo y las versiones de los descritores Core, Manifest y Score se conectaran con el registro de contrato de transición. El existente. `sdk-distribution-YUimYG` En la presentación pública, se compilaron 15 esquemas offline y se reincorporaron los resultados de distribución, incluidos el npm y la rueda. Se confirmó que cambiaron el espacio de nombre y se rechazaron los casos en los que cambiaron las versiones Score en Core o Manifest para actualizar la longitud del catálogo SHA-256 . Esta vez, no se realizó la reproducción de los consoles SDK y la configuración pública y la verificación de los productos reales de Studio. El siguiente proyecto confirmará la combinación entre la versión de Companion y la versión de Role-Family de Manifest.

<a id="2026-11-28--studio受入チェッカーで副題編集済み対照ファイルを検証"></a>
## 2026-11-28 — Control de recepción de estudio para revisar los archivos de contraste editados con subtítulos

Aceptar el checker. `--subtitle` Se añadió. La versión distribuida de NPM Converter, que ha editado el nombre de la canción y los subtitulos, se ha convertido en un único OSTF y OSTFP para confirmar la coherencia de los identificadores de bites completos de ambos Scores, el mantenimiento de la historia del activo y la recuperación de los bites completos de ZIP 5.4 fija. Se rechazó si se especificó el valor esperado de subtitulo en un archivo que no ha cambiado el subtitulo. El CLI de la npm y la rueda de separación, el esquema de diseño y candidato, la verificación de la planificación pública han pasado, y los resultados y los identificadores del log también se han reincorporado. Los registros de distribución `artifacts/sdk-distribution-YUimYG/verification.json`y No se realizó el almacenamiento y la reutilización de los productos de Studio. El siguiente proyecto revisará la combinación de las versiones de este texto de los estándares candidatos y el esquema previsto para la publicación, y llevará a cabo el mismo caso de recepción en el momento en que la construcción de productos Studio correspondiente pueda estar disponible.

<a id="2026-11-28--単体候補ostfの副題編集を両converterに追加"></a>
## 2026-11-28 — Añade la edición de subtitulos de OSTF de un solo candidato a ambos Converter

`set-candidate-core-subtitle` y `remove-candidate-core-subtitle` Se ha hecho público y se ha devuelto el ID de I/O en JSON. El test CLI de TypeScript 5.9.3 y la versión npm y Wheel se ha superado. Después de agregar, reemplazar y eliminar un subtitulo de Unicode, se confirmó que la salida única y el resultado en el OSTFP candidato coincidieron completamente con los bajos, que el identificador de JSON coincidió con los bajos reales y que la salida existente no cambió. Actualizó los ejemplos de uso de CLI y las condiciones de conformidad de los estándares candidatos. Los registros de distribución `artifacts/sdk-distribution-rMUp3N/verification.json`y El siguiente trabajo es pasar el archivo de contraseña editado subtítulo al controlador de recepción de estudio con la verificación de distribución con un esquema. La verificación de la distribución con esquema y el almacenamiento y la reutilización de los productos realistas de Studio no se realizaron esta vez.

<a id="2026-11-28--単体候補ostfの副題編集を両sdkに追加"></a>
## 2026-11-28 — Añade la edición de subtitulos de OSTF a ambos SDKs

Después de unir el identificador de bit completo de la entrada, se permitió agregar, reemplazar y eliminar los subtipos del OSTF candidato único. En el caso de DSP fijo, los candidatos confirmaron que cada cambio después de un solo Score y el Score dentro del OSTFP candidato coincidía completamente en los bits de TipeScript y Python. El examen de conformidad de TypeScript Building y el esquema candidato ha sido aprobado. El siguiente trabajo es la verificación de la respuesta y distribución del convertidor. Los productos de estudio no están verificados.

<a id="2026-11-28--候補ostfpの副題編集を配布converterで検証"></a>
## 2026-11-28 — Configurar la edición de subtitulos del candidato OSTFP distribuido con Converter

Se publicó la adición, reemplazo y eliminación de los subtitulos en ambos Converter. En la versión de npm y de rueda, unicode comparó la salida de tres etapas con SDK, confirmando la descripción completa de ZIP, el identificador de entrada y salida, el reinicio y la salida existente. Los registros de distribución `artifacts/sdk-distribution-lNqn8y/verification.json`y En este proyecto no se realizaron pruebas de distribución con esquema y los productos reales de Studio. El siguiente proyecto se reúne con la redacción de subtitulos de la OSTF y el mantenimiento del historial de los anfitriones.

<a id="2026-11-28--候補ostfpのscore副題編集を両sdkで公開"></a>
## 2026-11-28 — Publicado la edición de subtitulos de los candidatos de OSTFP en ambos SDK

También publicó la edición limitada de metadatos existente en el subtipo de la versión candidata y implementó la adición, sustitución y eliminación expresa. Los candidatos de DSP portátil fija se han configurado para reemplazar y eliminar los subtitulos de Unicode, así como la conservación de los nombres, historias y ZIP antiguos restaurados. El SHA-256 de ZIP candidato en cada etapa coincidió con ambos SDK y también pasó el examen de conformidad de TypeScript y el examen de conformidad de candidato. El siguiente trabajo verifica las operaciones de ambos Converter y la versión distribuida aislada. Los productos de estudio no están verificados.

<a id="2026-11-28--候補インベントリの外部ホスト用サンプルを追加"></a>
## 2026-11-28 — Añadir muestras para los anfitriones exteriores de la invitación del candidato

Creó una muestra de CLI para obtener la versión y el transitorio del candidato OSTFP. El QhDtjN utilizó el npm y la rueda de izolación para ser un candidato de DSP portátil fijo, el identificador, el número de vinculaciones y la salida de la historia coincidieron. 5.4 No se ha presentado la lista de entradas fija y no se ha informado de que no es candidato. El siguiente proyecto es la combinación de los archivos reales que el anfitrión del producto devolverá y el alcance de respuesta de los candidatos a la norma. El proceso de distribución completo con este esquema y el producto real de Studio no se han verificado.

<a id="2026-11-28--候補ホストインベントリをvalidator-cliから取得"></a>
## 2026-11-28 — Obtener la invitación de los candidatos al anfitrión de Validator CLI

`--candidate-inventory` Añadió a ambos los CLI para obtener documentos, activos, vinculaciones y historias de respuesta exitosa. Se confirmó que la lista de los candidatos en el npm y la rueda de separación coincide con SDK y se rechaza sin devolver la lista si se especificó erróneamente 5.4. La respuesta de los candidatos ordinarios también se confirmó como siempre. Los registros de distribución `artifacts/sdk-distribution-QhDtjN/verification.json`y El siguiente proyecto es el uso de ejemplos para los huéspedes externos y la gama de objetos de los estándares y los productos de estudio.

<a id="2026-11-28--ホスト用インベントリに候補ostfpの履歴を公開"></a>
## 2026-11-28 — Publican el historial de los candidatos a la inventaría de host.

Añadió información de identificación de historias y entradas a las entradas de host de TypeScript y Python. Incluso el candidato que ha falsificado la versión de ZIP en el paquete interno, puede obtener una declaración de historias revisadas por el exterior, y en la restauración se niega a la versión real. Se confirmó el examen de candidato, que incluye la coherencia entre las entradas históricas de ambos SDK y el esquema de configuración pública, el edificio de TypeScript. El siguiente proyecto es la verificación de la coordinación externa que utiliza la inventaría para el anfitrión. Las versiones de distribución de la nueva API y los productos reales de Studio no se han verificado.

<a id="2026-11-28--候補ostfpの適合証拠とstudio受入を対応付け"></a>
## 2026-11-28 — Candidato de pruebas de conformidad de OSTFP y la recepción de estudio.

En el candidato 2.0.0, la estructura, la integridad de los documentos, los activos, el historial, la planificación pública y las pruebas necesarias para los productos reales de Studio se reunieron en los documentos de conformidad. Se conectó desde la política de distribución a los registros de At6Sw9 más recientes y reincorporó los resultados de la distribución, los logs de conformidad, los datos de recepción y la configuración pública. No se ha realizado la prueba de adecuación de SDK en este proyecto. El siguiente trabajo es la confirmación de las referencias normales que permanecen y el registro de ejecución en los productos correspondientes. Los productos de estudio no están verificados.

<a id="2026-11-28--studio受入チェッカーのsdkによる対照試験を配布工程へ組み込み"></a>
## 2026-11-28 — Introducir los exámenes de contraste por SDK del controlador de recepción de estudio en el proceso de distribución

Se editó el nombre de la canción de los candidatos únicos OSTF y OSTFP en el convertidor de npm aislado para que ambos se entregaran al controlador de recepción. Compara los identificadores de los puntos editados en el paquete y compara los resultados de recuperación de los 5.4 ZIP originales con las expectativas. Los resultados de los exámenes de SDK `studioCandidateFixture.sdkControlChecks` y en el registro. La verificación de la distribución de la npm y la rueda aislada y la reanudación de los resultados han pasado, y los ensayos de contraste también han sido exitosos. Los registros de distribución `artifacts/sdk-distribution-At6Sw9/verification.json`y El siguiente proyecto consiste en que los candidatos OSTF y OSTFP que el producto ha conservado sean compatibles con las mismas condiciones, así como en que se establezcan los restos de este artículo de los estándares candidatos. La entrega de los productos del estudio no ha sido verificada.

<a id="2026-11-28--studioの候補受入データに54復元期待値を記録"></a>
## 2026-11-28 — Los datos de recepción de los candidatos de Studio registran 5.4 expectativas de recuperación.

Recuperó los datos de recepción 5.4 ZIP originales al momento de la generación y proporcionó una comparación entre las entradas y los bajos completos. Los valores de espera generados se registran con el ID de la historia y los identificadores, y se reincorporan con el historiador de la historia y con el registro original 5.4 fijo. El fjyrL5 ha reproducido los datos de recepción en la versión npm aislada y se ha logrado. A pesar de la actualización del hash de las expectativas de los registros de distribución, el cambio de las expectativas de recuperación se negó. El proceso de distribución completo y el producto real del estudio no se han realizado. El siguiente proyecto consiste en determinar la adopción de I/O de los productos y el alcance de su adecuación.

<a id="2026-11-28--studio受入の移行元を固定54の原典台帳と照合"></a>
## 2026-11-28 — La transferencia de la recepción de estudio está fijada con el registro original 5.4.

Actualizó el checker para adaptar el antiguo ZIP mantenido en la redacción del candidato OSTFP al SHA-256 bits de la versión portátil de DSP 04. El fjyrL5 aceptó el muestreo esperado en la versión npm de la izolación y rechazó la entrada que actualizó la información de identificación y almacenó otro 5.4 ZIP válido tanto para los candidatos como para después de la recuperación. El árbol de estudio es 7e1dbd8 y no se ha verificado el destino de los productos reales. El siguiente proyecto debe cumplir con las mismas condiciones de recepción que los archivos generados por el producto correspondiente, y establecer este artículo de normas de candidato.

<a id="2026-11-28--候補適合試験ログを配布記録へ追加"></a>
## 2026-11-28 — Añadir el registro de exámenes correspondientes al registro de distribución.

El certificado de distribución con esquema, el resultado de la prueba del esquema candidato y SDK. `candidate-conformance.log` Se conservaron y incluyeron los identificadores en el registro de distribución. Se realizó la verificación de la distribución con el esquema de la npm y la rueda de izolación y la reconciliación de los resultados. Se rechazó el caso de que el log se cambiara a la misma longitud. Los registros de distribución `artifacts/sdk-distribution-fjyrL5/verification.json`y Los resultados de los productos reales de Studio están fuera del objeto de este log. El siguiente trabajo es la conformidad de los estándares y la confirmación de la recepción del producto.

<a id="2026-11-28--候補ostfpの履歴idとパスの衝突を照合"></a>
## 2026-11-28 — Identificar el ID de la historia del candidato OSTFP y los pasaportes.

Se verificó el conflicto de diferencias de tamaño con otros pasajes de historial, los miembros de reserva de puntuación activa, y la repetición del ID de historial entre los pasajes separados en la NMApJR npm-wheel. A pesar de que los esquemas de presentación y publicidad permitieron, ambos Reader rechazaron cuatro casos. El siguiente proyecto será confirmado antes de la publicación del candidato, para organizar la adecuación del historial, los documentos y los activos y la recepción del producto. Los productos de estudio no están verificados.

<a id="2026-11-28--候補zipの履歴メンバー識別子の不一致を検証"></a>
## 2026-11-28 — Verificar la incompatibilidad de los identificadores de miembros del candidato ZIP

Mientras que la forma del Manifiesto se ajusta, los miembros de la historia SHA-256 y el director de trabajo y el ID de la transición crearon tres candidatos diferentes cada uno. La rueda de NMApJR de izolación npm rechazó todos los casos antes de avanzar en la recuperación explícita. Se ha pasado el examen de adecuación del candidato, incluido el esquema de candidaturas y la colocación pública. Los productos de estudio no están verificados. El siguiente proyecto revertirá si la edición y el almacenamiento de los candidatos con historias de transición pueden ser verificados en el estudio y cubrirá independientemente el rango de adecuación de los candidatos.

<a id="2026-11-28--候補履歴zipの外側読取と内側復元の検査を照合"></a>
## 2026-11-28 — La lectura externa y el examen de recuperación interna del ZIP.

Los miembros del historial declararon 1.4.0 y la entidad creó un OSTFP candidato 2.0.0. El npm y la rueda de NMApJR se separaron para mantener el historial en la lectura externa del candidato y devolvió SDK.INVALID_MANIFEST en el momento de la recuperación. 5.4 Proyectos de la situación actual para no reportaron el ID del historial objeto y los miembros del historial no salieron. Se reanuda el examen de adecuación. El siguiente proyecto organizará el I/O de los productos reales para los candidatos con historias y las condiciones de referencia de los estándares restantes. Los productos de estudio no están verificados.

<a id="2026-11-28--公開配置の対応表を作成し配布検証を再実行"></a>
## 2026-11-28 — Crea una tabla de respuestas y repita la verificación de la distribución.

Se muestra una serie de diagramas de estándar o 5.4 fija que coinciden con los esquemas 15 de la configuración pública. Se creó el npm y la rueda aislada de las fuentes actuales, se comprobaron los muestras de viaje, las diferencias en los esquemas de 6 heredados, las referencias de la colocación pública, los diseños y los exámenes de adecuación de ambos SDK. También se han recuperado los resultados conservados. Los registros de distribución `artifacts/sdk-distribution-NMApJR/verification.json`y El siguiente trabajo es la confirmación de las reglas de referencia y conexión de la versión que permanece en este artículo de normas y la recepción de productos en el edificio de estudio. La distribución pública de URL y los productos de estudio no se han verificado.

<a id="2026-11-28--公開配置の参照先定義をオフラインで照合"></a>
## 2026-11-28 — En el caso de la publicidad, se puede ver la definición en línea.

En el caso de los registros de la configuración pública, el esquema se ha verificado hasta JSON Pointer. VYLXzy confirmó la compilación de los esquemas 15 de la configuración pública y la redistribución de los resultados. A pesar de actualizar el catálogo, se negó a la definición de defectos dentro del mismo archivo y la definición de defectos dentro del archivo de dependencia 5.4 fijo. Todos los procedimientos de distribución y los productos reales de Studio no han sido revisados. El siguiente proyecto elaborará el documento estándar y la tabla de respuesta de los esquemas públicos y reexecutará los procedimientos de distribución.

<a id="2026-11-28--公開配置の継承スキーマとライセンスを原典照合"></a>
## 2026-11-28 — La licencia y el esquema de herencia de la disposición pública.

La prueba de la colocación pública también se ha vinculado a la fijación 5.4 de los registros originales. Compilaron los esquemas de 15 candidatos de VYLXzy y confirmaron la revisión de los resultados distribuidos. Se rechazó el esquema de herencia y las licencias, los dos casos que cambiaron el contenido y el catálogo de depósitos manteniendo el director de trabajo. No se ha vuelto a implementar todo el proceso de distribución del SDK. El siguiente proyecto confirmará la conformidad de los esquemas fiables dependientes y las normas de candidato, y seguirá las condiciones de recepción del producto de Studio.

<a id="2026-11-28--productionと関連3スキーマの継承差分を台帳化"></a>
## 2026-11-28 — La producción y los tres esquemas relacionados con la herencia.

En Production, Audio Model, Expression y Portable DSP, JSON Pointer ha listado las restricciones estructurales de la identificación, referencia y prueba de versiones que cambian de 5.4 a 5.4. El proyecto y los seis sujetos de los candidatos coincidieron, y el examen de candidato pasó con ambos SDK fuente y el esquema de alojamiento público. Los cambios no declarados en la limitación de propiedades adicionales de los esquemas adicionales 4 se rechazaron. El siguiente proyecto confirmará la identidad y la solución de dependencia de los esquemas asociados con una versión heredada. Todos los procedimientos de distribución y los productos de estudio no se han verificado.

<a id="2026-11-28--候補coreとmanifestの54継承差分を検証"></a>
## 2026-11-28 — 5.4 Diferencia de herencia entre Core y Manifest

El proceso de comparación de JSON Pointer utilizado en el proyecto también se aplicó a los esquemas candidatos. El identificador de la versión 5.4 está en contacto con el registro original y se ha confirmado que no hay diferencias no declaradas en los candidatos Core y Manifest. Los datos de prueba que cambiaron el límite de PPQ del candidato Core fueron reportados y rechazados. Los exámenes de candidatos tanto SDK de la fuente como del esquema de distribución pública han pasado. La verificación total de la distribución después de esta modificación y el producto real de Studio no se han verificado. El siguiente proyecto resuelve las diferencias de herencia entre Production, Expression y DSP de la misma manera.

<a id="2026-11-28--studio受入試験で移行元zipの復元を照合"></a>
## 2026-11-28 — En el estudio de admisión, se recupera el ZIP.

El controlador de OSTFP para los candidatos que examinan la edición de la canción de la puntuación se añadió el mantenimiento de la referencia de la transición y la recuperación de los bits completos de la 5.4 ZIP original. VYLXzy aceptó la salida SDK en la versión npm aislada y rechazó a los candidatos, excepto las referencias de la transmisión de Manifest, dejando el archivo de historial. El árbol de estudio está en 7e1dbd8 y el movimiento de los productos que responden a la OSTFP candidato no se ha verificado. El siguiente proyecto consiste en la toma de entradas después de la respuesta del producto y el ordenamiento de las condiciones de conformidad de los candidatos a los esquemas de herencia.

<a id="2026-11-28--互換経路の索引と往復サンプルを追加"></a>
## 2026-11-28 — Añadir un índice de ruta compatible y muestras de viaje

5.4 El proyecto y la transferencia de los candidatos, la proyección de 5.4 en el estado editado y la restauración del ZIP anterior se han resumido en un documento compatible. Fixed Portable DSP ejemplo 04 muestra de desarrollo y VYLXzy en la versión npm aislada ejecutó el mismo identificador. 5.4 En la proyección se confirmó el nombre de la canción después de la modificación, y en la recuperación del historial se confirmó el bit completo del ZIP anterior. Se conectó a la prueba de distribución para realizar muestras. El proceso de distribución completo después de esta modificación no se ha vuelto a aplicar. El siguiente proyecto combina el I/O real en Studio con los checers de recepción existentes o refleja el alcance de respuesta en el material de la versión candidata.

<a id="2026-11-28--配布converterで候補ostfpから54の元zipを復元"></a>
## 2026-11-28 — Recuperar el ZIP de 5.4 desde el OSTFP candidato con el convertidor de distribución

En ambos convertidores. `restore-candidate-source` Se añadió. Para los candidatos que han evitado la adición arbitraria a la historia, se confirmó el ID de la historia, el identificador del ZIP anterior, el bito de salida y la fuerza de salida existente en el npm-wheel. También se realizó la revisión de los resultados y la revisión de los resultados. Los registros de distribución `artifacts/sdk-distribution-VYLXzy/verification.json`y El siguiente proyecto agregará las condiciones de respuesta de la transición, proyección y recuperación de historias en el índice para usuarios de los estándares. Los productos de estudio no están verificados.

<a id="2026-11-28--候補ostfpから固定54の移行元を復元"></a>
## 2026-11-28 — Recuperar la transición de 5.4 fijo de la OSTFP candidato

El programa de recuperación de los candidatos se ha publicado en ambos SDK. Abre el historial de la transición del candidato en un límite superior independiente y devolver el trabajo completo en combinación con la versión 5.4 fija y el identificador. Portable DSP ejemplo 04 puede restaurar el original 5.4 de los candidatos editados, y se rechazó en ambos SDK si el límite de ZIP de la historia es de 1 byte. También se ha confirmado que TypeScript no ha rechazado la transferencia. El examen de esquema candidato por TypeScript Building y SDK de fuente ha pasado. El siguiente proyecto se publicará la recuperación directa de los candidatos en Converter y se confirmará en ambos CLI de npm y rueda aislada. Los productos de estudio no están verificados.

<a id="2026-11-28--converterで任意補足の退避と履歴復元を照合"></a>
## 2026-11-28 — Converter para evitar y restaurar el historial.

Los dos convertidores. `plan-migration` y `migrate-draft` en `--archive-optional-supplement PATH` Se añadió. En el npm y en la rueda de izolación, el informe de la designación de evasión, el rechazo de los documentos obligatorios,`restore-source` La recuperación completa de ZIP por 5.4 confirmó el mantenimiento completo de los bajos del ZIP anterior después de la transición de OSTFP candidato. También se realizó la revisión de los resultados y el control de la distribución. Los registros de distribución `artifacts/sdk-distribution-4McXK0/verification.json`y El siguiente proyecto está organizando las condiciones para tratar la recuperación de la historia del candidato OSTFP a través del SDK público. Los productos de estudio no están verificados.

<a id="2026-11-28--明示選択した任意補足文書を履歴へ退避"></a>
## 2026-11-28 — Evitar el registro de los documentos adicionales elegidos.

A la transición 5.4 de ambos SDK se añadió la designación de paso de los documentos complementarios arbitrarios. Eliminó los documentos desconocidos de la configuración activa y aseguró que mantuvieron el ZIP original en un historial completo. Se rechazó la designación de documentos obligatorios. El examen de conformidad entre el diseño y el diseño de TypeScript ha sido aprobado. El log `artifacts/optional-supplement-archive.log`y Esta modificación se ha verificado en la fuente SDK. El siguiente proyecto incluye las opciones de conversor, la recuperación de historias y la herencia de los candidatos a OSTFP en una versión distribuida aislada. Los productos de estudio no están verificados.

<a id="2026-11-28--未知補足文書を配布converterで抽出"></a>
## 2026-11-28 — Extracto de documentos extraídos desconocidos distribuido con Converter

`extract-migration-review` En el examen se añadió un complemento fijo 5.4 desconocido y un complemento obligatorio desconocido. Los antiguos ZIP y los documentos de extracción identificadores, códigos de diagnóstico, contenido, y la salida no en el momento de la reexecución se confirmaron en ambos CLI de npm y rueda aislada. También se realizó la revisión de los resultados y el control de la distribución. Los registros de distribución `artifacts/sdk-distribution-aeveE7/verification.json`y El siguiente proyecto incluye las condiciones de explicación en el caso de que se conservan los documentos arbitrarios de la versión anterior en el historial y las condiciones de mantenimiento de la dependencia obligatoria. Los productos de estudio no están verificados.

<a id="2026-11-28--54の不透明な補足文書を移行レビューで抽出"></a>
## 2026-11-28 — 5.4 Extracto de documentos complementarios no transparentes en la revisión de la transición

A la extración de revisión de transición de ambos SDK se añadieron documentos adicionales desconocidos y inapropiados y documentos necesarios de transparencia, y sólo se extrajeron una vez en múltiples diagnósticos del mismo paso. El proyecto de esquema ha examinado cinco casos de desacuerdo conocido, obligatorio conocido, desacuerdo desconocido, obligatorio desconocido y incompatible con este texto. En el caso de que se conserve la transferencia, se mantiene el ZIP y los documentos originales en pleno trabajo. El log `artifacts/supplement-review-final.log`y El siguiente proyecto es la revisión de la distribución de CLI de la extracción y el ordenamiento de la reversibilidad en caso de que las versiones antiguas se queden solo en el historial. Los productos de estudio no están verificados.

<a id="2026-11-28--候補の任意補足文書の互換性を照合"></a>
## 2026-11-28 — Compatibilidad de los documentos complementarios del candidato.

Sobre el documento adicional de DSP portátil fijo 04 se mantuvo la notación completa y el trabajo completo en la edición del candidato y la proyección 5.4. 402OA3 Npm Wheel se ha rechazado la familia desconocida, los documentos obligatorios y que el texto ha sido llevado a cabo. Los esquemas de candidatos y los esquemas de posicionamiento público también rechazaron la designación obligatoria con familias desconocidas, y confirmó que las condiciones del lado del texto serán revisadas por el Reader. El siguiente proyecto corresponderá a las condiciones de promoción para la revisión de transición y recuperación de historias para las entradas fixas 5.4 incluidas documentos desconocidos. Los productos de estudio no están verificados.

<a id="2026-11-28--共有素材修正版を配布検証し未束縛素材の保持を照合"></a>
## 2026-11-28 — Compartir los activos revisados para verificar la distribución y mantener los activos no vinculados.

Introducir nuevos npm y ruedas aisladas, comprobar la proyección de 5.4 de activos compartidos, el diseño y el esquema de candidatos, el almacén público y los datos de recepción de estudio. Los activos binarios no vinculados declarados se mantienen en bits completos incluso después de la edición de la canción y la proyección 5.4, y ZIP, que guardó la misma línea de bits sin declaración, ambos SDK se negaron. También se reanuda el resultado. Los registros de distribución `artifacts/sdk-distribution-402OA3/verification.json`y El siguiente proyecto coincidirá con los límites de compatibilidad de los documentos complementarios conocidos y los documentos desconocidos en el texto normativo del candidato. Los productos de estudio no están verificados.

<a id="2026-11-28--候補ostfpの共有素材を54投影で保持"></a>
## 2026-11-28 — Mantener el activo compartido de la OSTFP con una proyección de 5.4

Debido a que la proyección 5.4 de los candidatos de OSTFP aplicaba restricciones de recursos para un solo core, se modificó para usar la vinculación local del paquete de candidatos en ambos SDK. En las entradas que Core y Expression se refieren a los mismos activos, ambos vínculos y activos se mantienen después de la edición del nombre y la proyección 5.4, y la salida de ambos SDK coincidió con SHA-256 . Las proyecciones solas se rechazan como de costumbre, ya que no utilizan la vinculación local. El siguiente proyecto es la verificación de la distribución aislada del nuevo SDK y el mantenimiento de los miembros desconocidos. Los productos de estudio no están verificados.

<a id="2026-11-28--候補素材束縛の参照元を照合"></a>
## 2026-11-28 — El activo de los candidatos se encuentra vinculado.

El activo vocal de la candidata Expression fue resuelto a partir de la fuente de referencia declarada. Lopmog de la npm y la rueda aislada rechazó la obtención de otros documentos y diferentes pases de letras grandes y pequeñas. El candidato ZIP también rechazó cinco casos de otros documentos, discrepancias en tamaño y letra, recursos no declarados, duplicado de vinculación y activos no declarados en ambos SDK. En el proyecto de normas se establecen las reglas de referencia. El siguiente proyecto coincide con el caso en que varios documentos comparte el mismo activo y el rango de retención de miembros desconocidos en el examen de candidatura. Los productos de estudio no están verificados.

<a id="2026-11-28--候補manifestと実scoreの照合を追加検証"></a>
## 2026-11-28 — Conocer el manifiesto y la comparación de los resultados.

Manifest, que anuncia la versión candidata, ha creado seis casos en los que se establece 5.4, el proyecto y los resultados de diferentes formatos se almacenan y se mantiene la actualización del hash de las figuras. El Manifest solo confirmó que se ajustó y que el Real Score no se ajustó en los esquemas de presentación de candidatos y públicos. Lopmog, el npm y la rueda aislada rechazaron todos los casos. El siguiente proyecto organizará las relaciones de referencia y dependencia que no sean los resultados en el ZIP en este texto de normas y se ajustará con el objeto del examen de conformidad. Los productos de estudio no están verificados.

<a id="2026-11-28--候補アクティブ文書6役割の版とハッシュを照合"></a>
## 2026-11-28 — Documentos activos de candidatos 6 versión de roles y hash.

Production, Expression, DSP, Sesión Distribuida Preparación, Generación y Reproducibilidad se han intercambiado con la versión del proyecto y se han revisado los casos en que se ha mantenido y actualizado el hash de la descripción. En la rueda npm de LOpmog, los dos rechazaron 12 casos y el código de diagnóstico coincidió. El esquema de candidatos y el esquema de presentación pública también rechazaron las versiones documentales inapropiadas. El proceso de distribución completo y los productos reales de Studio no se ejecutan en este proyecto. El siguiente proyecto es el examen de las versiones de puntuación real y los descritores de puntuación de Manifest, y la regla de referencia de este artículo estándar.

<a id="2026-11-28--候補manifestとscoreの版結合を照合"></a>
## 2026-11-28 — La versión de los candidatos se asocia con el Manifest y el Score.

Figura 5.4, el proyecto, la versión Manifest candidato y los nueve conjuntos de la versión Score se compararon con el esquema de npm, el esquema de candidato y el esquema de posicionamiento público de LOpmog. Sólo los candidatos 2.0.0 y Core 6.0.0 se aceptaron en la ruta de descarga del candidato. Se añadió a la lista de documentos activos 6 roles. El siguiente proyecto coincidirá con el resto del papel con las condiciones que coinciden con la descripción del candidato Manifest y la versión de la versión real de Payout Hash. Los productos de estudio no están verificados.

<a id="2026-11-28--公開配置の実スキーマで候補版の組み合わせを検証"></a>
## 2026-11-28 — Comprobar la combinación de las versiones en el esquema público.

El examen de conformidad del candidato combinó el ID de esquema y la estructura de la colocación pública con el grupo del candidato para que se realizara el mismo caso de aceptación y rechazo en los archivos reales. El examen de candidata que utilizó el npm y la rueda de izolación de LOpmog ha sido aprobado. Modificó la versión de Core y rechazó la configuración que actualizó el hash de catálogo y la longitud del archivo como una desacuerda. El proceso de distribución completo después de esta modificación no se ha vuelto a aplicar. El siguiente proyecto agregará la unión de versión y las condiciones de herencia de la forma candidata en este artículo de normas y se ajustará a las condiciones de viaje del producto.

<a id="2026-11-28--配布検証の入力草案を現行ソースと照合"></a>
## 2026-11-28 — El proyecto de verificación de la distribución se encuentra en contacto con la fuente actual.

En el momento de la designación del esquema de verificación de distribución, se aseguró de que las copias de la entrada coincidieron con los proyectos reproducidos de la fuente actual. Reporta los archivos adicionales, faltados y de contenido diferentes en la lista y termina antes de entrar en el edificio SDK. En el antiguo bandel se identificaron y rechazaron dos archivos, Express y Portable DSP. En la actual banda se han pasado los test de conformidad de ambos SDK distribuidos, los test de esquema y la reanudación de los resultados almacenados. Los registros de distribución `artifacts/sdk-distribution-LOpmog/verification.json`y El siguiente proyecto es la confirmación de la integración de este texto y el registro de los estándares para la identificación pública de los candidatos 6.0 y la confirmación de la conexión de las versiones.

<a id="2026-11-28--曲名編集後の互換投影を配布cliで照合"></a>
## 2026-11-28 — Después de la redacción de la canción, distribuye la proyección de compatibilidad en CLI.

Creó un candidato a partir del modelo de DSP portátil fija 04 y aplicó la misma edición de canciones en el mismo puntuación dentro de los únicos OSTF y OSTFP. En el npm y la rueda de aislamiento, se confirmó que las proyecciones 5.4 únicas devuelven el mismo puntuación con un bit completo como las proyecciones 5.4 del paquete. En la tabla de respuesta de SDK se añaden las condiciones de aplicación de ambas rutas. En la fuente actual, se produjo un proyecto de 18 y 15 esquemas de candidatos, y se pasó el examen de adecuación del SDK distribuido y la revisión de los resultados. En el antiguo proyecto generado, la prueba de Expresión y DSP falleció, lo que describió los procedimientos de reproducción de la misma salida de control. Los registros de distribución `artifacts/sdk-distribution-quNkvA/verification.json`y El siguiente proyecto debe verificar la identidad de los objetos de prueba y los esquemas de producción actuales en el momento del inicio de la verificación de distribución. Los resultados de los productos de estudio no se han verificado.

<a id="2026-11-28--配布converterから候補単体ostfの曲名を編集"></a>
## 2026-11-28 — Editar el nombre de la canción de los candidatos únicos OSTF desde el distribuidor Converter

En ambos convertidores. `set-candidate-core-title` Se añadió. En el npm y la rueda de izolación, los identificadores de entrada y salida, la misma edición de los candidatos OSTFP, confirmó la completa coherencia de bit con el resultado, la no escritura de la salida existente. En el proyecto de normas se han identificado los objetos y los cambios. Los registros de distribución `artifacts/sdk-distribution-Dd3uV2/verification.json`y El siguiente proyecto es la revisión de los exámenes de transición y compatibilidad de los candidatos y la tabla de respuesta de los estándares y SDK. La entrega de los productos del estudio no ha sido verificada.

<a id="2026-11-28--候補の単体ostfを両sdkでタイトル編集"></a>
## 2026-11-28 — Redigir el título de los candidatos únicos OSTF en ambos SDK

Añadió en TypeScript y Python una edición de títulos dedicada a Core candidato. En los datos de recepción portable DSP, la salida del título de Unicode coincidió con los bits en ambos SDK y confirmó el rechazo de los diferentes identificadores de entrada y el mantenimiento de los bits completos del mismo título original. El edificio TypeScript y los controles de recepción de escores únicos existentes también han pasado. Las nuevas API en los productos reales de Studio y los paquetes distribuidos no se han verificado. El siguiente trabajo es la conexión con Converter y la verificación de distribución.

<a id="2026-11-28--studio受入チェッカーで候補の単体ostfを検証"></a>
## 2026-11-28 — Verificar el OSTF individual del candidato en el controlador de recepción de estudio

El estudio actual continúa. `7e1dbd8`y El alcance de recepción de Manifest para Preview es de 1.2.0 y el destino real del producto del candidato no se ha verificado. Asegúrese de que los cheques de edición de título existentes se ajustan a un solo OSTF, aceptan el Score y OSTFP editados creados por TypeScript SDK y rechazan los Score únicos diferentes del título esperado. El paquete también confirmó dos activos y un historial. El siguiente proyecto consiste en adoptar I/O real en un edificio que puede conectar a la conexión de candidato Reader de Studio y establecer un rango de conformidad de estándares y SDK que pueden avanzar independientemente.

<a id="2026-11-28--候補出典のrender再検証を配布cliから実行"></a>
## 2026-11-28 — Reexecutar la revisión de Render de la fuente del candidato distribuido por CLI

En ambos convertidores. `verify-candidate-render-projection` Se añadió. Tanto la npm y la rueda instaladas aisladamente, se confirmaron que se derivan las fuentes del candidato y el Render de la proyección 5.4 con la prueba incorporada y se rechazaron los diferentes candidatos en SDK.STALE_ARTIFACT. Los registros de distribución `artifacts/sdk-distribution-8KPC7T/verification.json`y No se realizó ninguna prueba de esquema y de estudio de los productos reales. El siguiente proyecto reafirma las condiciones de retorno del producto en la versión actual de Studio y prioriza la falta de coordinación.

<a id="2026-11-28--54保存renderの候補出典を再検証"></a>
## 2026-11-28 — 5.4 Revisar la fuente de los candidatos de Render.

Se añadió la designación de OSTFP candidato a la verificación de proyección Render de ambos SDK. Compare el ZIP de la fuente y re-proyectar y comparar todos los miembros de 5.4. En los ensayos compartidos, se confirmó la repetición de la conversión incorporada con evidencia en ambos SDK y se confirmó la coherencia entre la verificación única y la verificación única en ambos SDK. También se realizó la verificación de la distribución de npm. Los registros de distribución `artifacts/sdk-distribution-ri95Zj/verification.json`y La nueva opción de la fuente de candidato se confirmó en el examen compartido de la fuente. El siguiente trabajo incluye la verificación de fuentes de candidato de 5.4 de salida para Converter CLI.

<a id="2026-11-28--候補ostfpの保存renderを54へ投影"></a>
## 2026-11-28 — Proyecto de Render de OSTFP para 5.4

En ambos SDK, el candidato ZIP, que puede reproducirse completamente desde la historia del proyecto, mantenió el sonido de almacenamiento y se vinculó de nuevo a una puntuación de 5.4. De la prueba de transferencia compartida de TypeScript, Python también llamó y confirmó el rechazo de los candidatos integrados de la fuente de salida SHA-256 consistente, mantenimiento total de la voz y posterior edición. También se ha ido a través de la construcción de TypeScript. El paquete de distribución y el viaje de los productos reales de Studio en este proyecto no se ha verificado. El siguiente proyecto es una API de verificación que corresponde a la fuente de candidato desde la salida 5.4.

<a id="2026-11-28--準備済みセッションの投影を両配布cliから実行"></a>
## 2026-11-28 — Proyecto de sesiones preparadas a partir de ambas distribuciones CLI

`project-candidate --prepared-session FILE.json` Se añadió. Se estableció la misma lista de participantes y el límite superior del documento en el npm y la rueda instalados aisladamente, y se confirmó que 5.4 ZIP, 0.7 snapshots identificadores, y los ancares de Visit antiguos coinciden. Los registros de distribución `artifacts/sdk-distribution-bWNDdA/verification.json`y El siguiente proyecto establecerá el contrato de historia y evidencia en caso de proyectar el Render de almacenamiento de la versión candidato a 5.4.

<a id="2026-11-28--候補の準備済みセッションを54へ投影"></a>
## 2026-11-28 — Prepara la sesión de los candidatos para 5.4.

Añadió una proyección de 0.7 para mostrar a los participantes en ambos SDK de la OSTFP candidato. Los participantes, el estado, el plan y las referencias de puntuación de los candidatos, ambos SDK devuelven el mismo ID de 5.4 ZIP. Las especificaciones diferentes de la lista de participantes fijados se rechazaron en el examen TypeScript. La sesión de redacción y operación no ha sido aprobada. El siguiente proyecto permitirá que el CLI de distribución determine los límites superiores con los participantes.

<a id="2026-11-28--候補証拠の保持と抽出を配布cliで検証"></a>
## 2026-11-28 — Mantener y extraer las pruebas de candidatos distribuido por CLI

En ambos Converter, la información de identificación de las pruebas perdidas durante la proyección 5.4 con límite superior se ha añadido una ruta para extraer las pruebas especificadas por el candidato ZIP en un bit completo. Se confirmó el rechazo de un límite superior de menos de 1 byte del total en el npm y la rueda aislada, los informes en el mismo límite superior del total, los datos de extracción y el mantenimiento completo de los bytes del candidato original. Los registros de distribución `artifacts/sdk-distribution-LHYww2/verification.json`y El siguiente proyecto se adaptará a la versión candidata de la proyección 5.4 compatible de la sesión preparada.

<a id="2026-11-28--候補ostfpの54投影で埋込証拠を保持"></a>
## 2026-11-28 — Mantener las pruebas incorporadas en la proyección 5.4 de los candidatos OSTFP

El límite de conservación de las pruebas se publicó en la candidata OSTFP Projection API de ambos SDK. Los trabajos completos de Generation y Reproducibility se devuelven separados del candidato original, excepto los miembros de la prueba de la salida 5.4. Reexecutó el examen de conformidad de los esquemas de 15 candidatos, confirmó que la salida SHA-256 coincidió en ambos SDKs, el número total de bajas aceptó las especificaciones y rechazó la falta de 1 bajas. El siguiente proyecto publicará un recorrido proyectil que mantiene pruebas de la distribución CLI.

<a id="2026-11-28--候補ostfpの54投影を配布cliで検証"></a>
## 2026-11-28 — 5.4 proyección de OSTFP candidato distribuido por CLI verificado

`ostf-convert project-candidate` Publicado en público. Desde el candidato editado OSTFP, ambos CLI de la rueda y npm instalados aisladamente devolvió la misma salida 5.4, versión, información de identificación y ID de historia de descuento. También se ha confirmado el contenido de las fuentes existentes. Los registros de distribución `artifacts/sdk-distribution-yLs2if/verification.json`y El siguiente proyecto establecerá una ruta que se combinará con la proyección 5.4 sin destruir las pruebas de incorporación del candidato.

<a id="2026-11-28--候補ostfpの現行状態を54へ投影"></a>
## 2026-11-28 — Proyectar el estado actual de la OSTFP a 5.4

A ambos SDK se añadió una proyección de 5.4 de la OSTFP candidato. El caso estándar 04 se ha editado y luego proyectado el candidato derivado, el título editado, el bit completo del activo, el ID de descuento de la historia, y la coherencia de la salida SHA-256 de ambos SDK. Se confirmó en TypeScript que las proyecciones con la prueba de inserción del candidato se rechazaron. La distribución del CLI no está disponible. El siguiente proyecto conectará la proyección OSTFP candidato a CLI.

<a id="2026-11-28--候補coreから固定54への投影"></a>
## 2026-11-28 — Proyección de la parte del candidato a la 5.4 fija

A ambos SDK y Converter se añadió una proyección de 5.4 de un solo candidato Core. En el CLI de distribución aislada proyectó los candidatos derivados del caso fijo 04 y coincidió con el resultado original 5.4 con un bit completo. El caso de que la versión de unicode no puede reproducir el escape fue rechazado por ambos CLI y no se produjo la salida. Los registros de distribución `artifacts/sdk-distribution-7gdiv3/verification.json`y El siguiente proyecto está preparando un diagnóstico de 5.4 proyección para todo el candidato OSTFP.

<a id="2026-11-28--studio受入用データに単体の候補ostfを追加"></a>
## 2026-11-28 — Añadir un único candidato OSTF a los datos de admisión de estudio

El candidato de recepción emitió un OSTF único de los mismos bajos con el Score dentro de la OSTFP y se añadió al objeto de los valores esperados y los registros de verificación de distribución. Los dos modos de Validator de la versión npm almacenada regresaron el SHA-256 de la misma longitud. La copia de prueba que utilizó los registros de distribución pasados pasó a la actualización y se negó a cambiar el único OSTF con la misma longitud. Esta vez, no se realizó la reconstrucción de la distribución y la implementación de los productos Studio. El siguiente proyecto verifica ambos archivos con los productos que se ajustan a la forma de candidato.

<a id="2026-11-28--単体ostfの候補変換を両配布cliに追加"></a>
## 2026-11-28 — Añadir la conversión de candidato de OSTF individual a ambos distribuidos CLI

`ostf-convert migrate-candidate-core` Publicado en público. En el examen de la npm y la rueda de aislamiento, la información de identificación completa de la OSTF del candidato de la misma proyección de puntuación coincidió. También se ha confirmado que no se ha escrito sobre las fuentes existentes y que ya se ha rechazado la entrada de las versiones candidatos para no crear nuevas fuentes. Los registros de distribución `artifacts/sdk-distribution-EpK1EU/verification.json`y El siguiente proyecto añade las entradas y expectativas de OSTF únicas a los datos de recepción de estudio.

<a id="2026-11-28--配布validatorで単体の候補coreを検査"></a>
## 2026-11-28 — Distribución Validator para examinar un solo candidato Core

`--candidate-core` Se añade a ambos CLI. El npm y la rueda instalados aisladamente, la versión y la longitud de SHA-256 de un solo core obtenido por el candidato OSTFP del caso fijo 04 se han confirmado que el proyecto Core será SDK.UNSUPPORTED_FORMAT. Los registros de distribución `artifacts/sdk-distribution-PUs9wX/verification.json`y Esta vez se realizó el test de distribución de CLI, OSTF Tools y Render. El siguiente proyecto publicará la versión candidata de un solo core en CLI.

<a id="2026-11-28--公開用スキーマ配置を配布工程で再検証"></a>
## 2026-11-28 — Revisa el sistema de distribución de los sistemas públicos.

El catálogo de la colocación pública, la longitud SHA-256 y el ID y el paso de la colocación, se añadió un examen que coincide con los puntos de referencia. Se produjo simultáneamente en el ensayo de distribución aislada y compiló 15 esquemas en AJV. conservado. `artifacts/sdk-distribution-jfvKXa` En NPM, Wheel, Proyecto, Candidato y Publicidad, se reincorporó la entrada de admisión de estudio. El candidato modificado fue rechazado. La distribución y recepción de los productos en la URL pública no se realizan.

<a id="2026-11-28--公開予定のスキーマ配置をローカル生成"></a>
## 2026-11-28 — El plan de creación de los planos locales.

`--candidate-public-layout` Se ha generado un esquema de identificación pública, un archivo heredado de bit completo y un catálogo de información de identificación. Se ha registrado en AJV con la longitud de los 16 archivos generados y SHA-256 y se ha compilado offline con el ID de registro de los 15 esquemas. También se realizó la revisión de los proyectos existentes. La distribución de la URL no se realiza. El siguiente proyecto incluirá en el proyecto de distribución los ensayos que revertirán la colocación pública almacenada.

<a id="2026-11-28--候補スキーマの公開予定idをオフラインで検証"></a>
## 2026-11-28 — Verificar el ID público del programa de candidatos en línea

Los candidatos registraron los esquemas 15 en AJV, tanto con el nombre local como con la identificación pública, y coincidieron con las soluciones de referencia y los ejemplos de aceptación y rechazo existentes. También se ha comprobado la repetición del ID público y se ha mantenido el ID existente de 5.4 fijo. En ambos casos, se realizó el examen de transferencia y edición de candidatos. La distribución de la URL no se realiza. El siguiente trabajo es la generación y verificación local de los archivos de configuración pública.

<a id="2026-11-28--候補ostfpのタイトル編集を配布cliで検証"></a>
## 2026-11-28 — Candidato de la edición del título de OSTFP distribuido por CLI.

En ambos convertidores. `set-candidate-score-title` Se añadió. Se ha editado la misma entrada de candidato en npm y rueda instalados aisladamente, y se ha confirmado la total coherencia de los informes y ZIP de salida, la re-codificación y el rechazo de las fuentes existentes. El resultado de npm también fue entregado a la herramienta de comparación de recepción de estudio, confirmando que se conservaron dos activos y un historial. Los registros de distribución. `artifacts/sdk-distribution-riPrEf/verification.json`y La implementación del producto no se realiza. El siguiente proyecto es la conexión con el recorrido de lectura y almacenamiento de los candidatos del lado del producto.

<a id="2026-11-28--両sdkで候補ostfpのscoreタイトルを編集"></a>
## 2026-11-28 — Editar el título de los resultados de los candidatos OSTFP en ambos SDK

Conexió el candidato Reader con la editación y reiniciación de los metadatos de puntuación existentes. Editó los candidatos generados de la Figura 04 en ambos SDK y confirmó la consonancia de SHA-256 de ZIP de salida y el mantenimiento de un bit completo de la historia del activo. La redacción con la prueba incorporada fue rechazada en el examen de TypeScript. El siguiente proyecto se conecta a un CLI que puede llamar la edición del candidato en el lado del producto.

<a id="2026-11-28--studio再保存の比較ツール"></a>
## 2026-11-28 — Redes de estudio Redes de estudio.

Se añade un caso de recepción que solo modifica el título de puntuación en el caso Portable DSP 04. Examinar la vinculación en el candidato Reader y comparar los valores de los otros puntos, el contenido de las compañías, dos activos y un bit completo de la historia. Fue un éxito con la salida de contraste creada en SDK y rechazó que los títulos designados eran diferentes. No se ha realizado ninguna operación en los productos de estudio. El siguiente proyecto transmite la salida de productos que se adaptan a la forma de candidato a este instrumento de comparación.

<a id="2026-11-28--studio受入用入力を配布検証記録に関連付け"></a>
## 2026-11-28 — Estudio recibe la entrada de ingreso en el registro de verificación distribuida.

CLI de SDK de distribución aislada, la reproducción del historial de Render de conservación, el proyecto y el examen de conformidad de los candidatos se verificaron en la misma ejecución. El npm generó el OSTFP y las expectativas de los candidatos a la recepción,`artifacts/sdk-distribution-d1vsXN/verification.json` Recuerda información de identificación. Tras la conservación, el examen de unidad pasó y se negó a modificar la misma longitud del candidato OSTFP. No se realizó la implementación de los productos de estudio. El siguiente proyecto examinará las entradas de recepción en la ruta de producto que trata el formato candidato.

<a id="2026-11-28--配布converterで候補renderの再発行と履歴照合"></a>
## 2026-11-28 — Converter para la redistribución de los candidatos Render.

En el npm y el conversor de ruedas instalado aislado, se introdujo el mismo proyecto de OSTFP, que incluye Render de almacenamiento y la prueba de inserción. Ambos generaron el mismo ZIP candidato y comprobaron la reproducción completa del historial especificado. El Manifest cambió y ambos se negaron en STALE_ARTIFACT. Los registros de distribución. `artifacts/sdk-distribution-DVNzhI/verification.json`y El siguiente proyecto refleja la combinación de las versiones oficiales de los candidatos del CLI distribuido y el esquema candidato en los documentos de recepción del producto.
