<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-033.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-033.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-033.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-033.md)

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

[Todos los registros](PROGRESS.md) · 3201–3300

<a id="保存済みゲインの変化点とフィルターディレイの処理順を検証"></a>
## Verificar los cambios de ganancia y el orden del filtro y el retardo

La prueba convierte los pasos de ganancia de Production Session en posiciones de muestra y los procesa con un filtro promediador y un retardo mediante el ABI de C. El PCM a 48 y 96 kHz coincidió en cuatro particiones de bloques, incluido el cambio de tempo y la cola de cuatro fotogramas. Invertir la ganancia y el filtro cambió el fotograma 4 y la prueba rechazó ese orden guardado. [Prueba numérica y procedimiento de repetición](SDK_ADOPTION.md#render-saved-gain-steps-before-a-filter-and-delay)

<a id="代替レンダーのdaw検証を適合試験に追加"></a>
## Añadir la verificación del renderizado en las DAW a la matriz de aceptación

La matriz conserva los resultados de detección, proyectos guardados y mezclas de REAPER y Transit para repetir la prueba sin abrir las DAW. Registra por separado el renderizado numérico y la reapertura en cada DAW. Tras trasladar la evidencia, el comprobador rechazó cambios en el desplazamiento del audio fuente, la ganancia del mezclador y el audio copiado. [Repetir la matriz de aceptación](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="エフェクトが見つからないdawへ代替レンダーを引き継ぐ"></a>
## Transferir el renderizado conservado a una DAW sin el efecto guardado

El ejemplo receptor elige el audio procesado por ganancia, filtro promediador y retardo según el inventario de efectos. REAPER y Transit guardaron y reabrieron el proyecto y comprobaron los 30 000 fotogramas a través de un cambio de tempo. Los ajustes del efecto original se conservaron en OSTFP. [Repetir la verificación del renderizado conservado](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="凍結済みostfpのプリポストフェーダーセンドを引き継ぐ"></a>
## Transferir envíos anteriores y posteriores al fader desde un OSTFP congelado

El plan incluye envíos de pistas de partitura congeladas. El comprobador verificó los puntos de toma guardados en REAPER y Transit y comparó el PCM con la mezcla calculada a partir de la pista nativa y el WAV conservado. Rechazó los proyectos con puntos de toma cambiados incluso al actualizar sus huellas en el informe. [Repetir la comprobación de envíos](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="凍結済みostfpからバスとゲインを引き継ぐ"></a>
## Transferir el bus y la ganancia desde un OSTFP congelado

El plan de recepción incorpora el bus y las ganancias de canal de Production Session. REAPER y Transit guardaron el instrumento CLAP a través del bus y enviaron el WAV conservado directamente al máster. Cada DAW reprodujo su PCM tras reabrir. La prueba rechazó rutas modificadas, revisiones obsoletas y panoramización fuera del alcance, conservando el OSTFP y el ZIP existente. [Repetir la comprobación del bus y la ganancia](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="同じ複数トラックostfpを2つのdawで再現"></a>
## Reproducir el mismo OSTFP multipista en dos DAW

Transit seleccionó el estado del instrumento nativo y el WAV conservado del mismo OSTFP congelado, luego guardó y reabrió el proyecto. Entre REAPER y Transit, los 10 240 fotogramas difirieron como máximo en un paso PCM24. El comprobador rechazó seis cambios en las notas guardadas, la salida, el audio copiado o el renderizado. [Pasos para repetir la prueba en dos DAW](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="公開済みsdk-10と開発版のostfp試験を分ける"></a>
## Pruebas OSTFP separadas para el SDK 1.0 publicado y el de desarrollo

Los SDK publicados de Python y JavaScript 1.0.0 verificaron la migración, la conservación exacta, el audio conservado, el preajuste opcional y el rechazo si falta un preajuste obligatorio. Las pruebas de desarrollo comprueban por separado el diagnóstico previo, la reapertura autorizada y la colocación de audio externo. [Verificación con el SDK publicado](SDK_ADOPTION.md#check-the-published-sdk-10-ostfp-reader)

<a id="複数トラックの引き継ぎを保存済み資料から再検証"></a>
## Repetir la transferencia multipista con las evidencias guardadas

La prueba de conformidad verifica la selección de rutas y los proyectos guardados en la DAW. Comparó ambas capturas PCM sin iniciar la DAW y rechazó seis cambios en el estado o el WAV seleccionado, las rutas de salida o el audio capturado. [Procedimiento para repetir la transferencia](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="複数トラックのネイティブ音源と代替音声を同時に引き継ぐ"></a>
## Transferencia conjunta de pistas nativas y audio conservado

El ejemplo receptor selecciona una ruta para cada pista del OSTFP congelado. En REAPER una pista usó el instrumento nativo y la otra el WAV conservado. El renderizado inicial y el obtenido tras reabrir coincidieron con la suma de las pistas verificadas en los 10 240 fotogramas PCM. Se informó la ubicación del preajuste opcional ausente. El control con el preajuste obligatorio ausente se rechazó y conservó la salida existente. [Procedimiento de recepción multipista](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="保存済みostfpを受信アダプターで直接開く"></a>
## Apertura directa de un OSTFP guardado en el adaptador receptor

El receptor extrae el WAV conservado o el estado del instrumento a partir del OSTFP congelado, el comprobante revisado y el inventario receptor. En REAPER creó una sesión nativa nueva con la posición de nota y el estado del OSTFP. Las rutas alternativa inicial, alternativa tras reabrir y nativa coincidieron en los 10 240 fotogramas. Se conservó el OSTFP original. [Instrucciones de apertura directa](SDK_ADOPTION.md#open-the-frozen-audition-directly-from-ostfp)

<a id="別メーカーのdawでもostfpの代替経路を検証"></a>
## Verificación de la ruta alternativa de OSTFP en una segunda DAW

Un escaneo CLAP aislado en REAPER reprodujo las mismas selecciones que en Transit. Sin el instrumento, el renderizado inicial y el de reapertura en otro proceso coincidieron con los 10 240 fotogramas conservados. Con el instrumento presente se restauró el estado guardado y la salida nativa coincidió exactamente con la audición previa de la misma DAW. [Alcance de la verificación con dos anfitriones](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="ostfpの代替経路の選択を適合試験で再検証"></a>
## Reproducción de la selección alternativa de OSTFP en la matriz de adopción

La matriz de adopción conservó los inventarios del anfitrión receptor, los proyectos guardados, el estado extraído del instrumento y tres exportaciones de audio. Desde otra ubicación reprodujo la selección alternativa inicial, la selección alternativa tras reabrir y la selección nativa restaurada sin ejecutar la DAW. La consulta marca como verificada la selección por el adaptador receptor y como no verificada la selección nativa de OSTFP en la DAW. [Procedimiento de repetición](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="受信ホストの検出結果でostfpの代替レンダーを選択"></a>
## Selección de un renderizado alternativo de OSTFP con el escaneo del anfitrión receptor

El adaptador de referencia comparó el escaneo CLAP de la DAW con el formato y el identificador estable verificados en OSTFP. Sin el instrumento, seleccionó el WAV alternativo y obtuvo los mismos 10 240 fotogramas PCM24 antes y después de reabrir en un proceso separado. Con el instrumento, recuperó el estado guardado en una sesión nativa de prueba existente y no creó el WAV alternativo. Rechazó un inventario de otro formato y conservó el OSTFP original y el WAV existente. [Uso de los resultados de detección](SDK_ADOPTION.md#select-the-retained-audition-from-a-receiver-scan)

<a id="収録pcmの差をデバイス位置と同じ時刻軸で照合"></a>
## Localización de una diferencia del PCM capturado en el reloj del dispositivo

El loopback de proceso WASAPI registró los tiempos y fotogramas copiados de cada paquete. En el control de pausa de envío a 48 kHz, la hora QPC estimada de la primera diferencia en PCM cayó dentro de la pausa, entre las posiciones 37 920 y 41 760 del dispositivo. La comparación normal pasó y el control con evidencia de paquetes incompleta fue rechazado. [Instrucciones de comparación de relojes](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="デバイス位置とプロセスループバックを同じ実行で測定"></a>
## Medición de la posición del dispositivo y del loopback de proceso en la misma ejecución

El anfitrión de referencia WASAPI midió 250 veces la posición del dispositivo tanto durante la reproducción normal a 48 kHz como durante una pausa deliberada del envío. La captura normal coincidió con los 96 000 fotogramas de la señal de prueba. En el control, la posición avanzó durante la pausa y el PCM capturado difirió a partir del fotograma 33 123 del marcador. Los paquetes no mostraron marcas de discontinuidad ni errores de tiempo. [Procedimiento de medición y verificación](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="ホストのマスター出力とプロセス収録の連続性を検証"></a>
## Verificación de la continuidad del máster al loopback de proceso

Se comparó una ventana máster de 144 000 fotogramas con el loopback de proceso WASAPI en once capturas de Windows a 48 kHz. En siete coincidió todo el PCM. En una faltaron los primeros 1280 fotogramas. Tres controles que pausaron la captura a propósito generaron diagnósticos distintos para los fotogramas que faltaban y las diferencias de PCM tras reanudarla. La salida física y los plazos del anfitrión completo siguen pendientes de verificar. [Instrucciones de verificación de continuidad](SDK_ADOPTION.md#check-master-window-continuity)

<a id="サイドチェインの処理時間をホストのコールバック周期と照合"></a>
## Comparación del tiempo de proceso de la cadena lateral con el período del anfitrión

Las capturas de anfitriones a 48 kHz se volvieron a comprobar sumando los tiempos DSP dentro de cada llamada del anfitrión. Cinco llamadas de 480 fotogramas de Transit y dos de 1024 fotogramas de REAPER quedaron dentro del período. Las llamadas parciales se contaron por separado. Un control con tiempo DSP un nanosegundo por encima del período padre falló pese a que coincidía el PCM. Los plazos del anfitrión completo y del dispositivo de audio siguen sin verificar. [Procedimiento de prueba](SDK_ADOPTION.md#compare-actual-processor-spans-during-daw-playback)

<a id="float32の書き出しをpcm24の検査音声と照合"></a>
## Comparación de exportaciones Float32 con audio de prueba PCM24

El verificador común de reapertura comparó los WAV a 44,1 kHz de antes y después de reabrir. Comparó la importación directa de Studio Pro con VST3 y la ruta de Transit con CLAP mediante el puente MIDI. Compara las posiciones de inicio y las muestras cuando los valores Float32 pueden representarse exactamente en PCM24. Tras la conversión coincidieron los 196 000 fotogramas estéreo. La sesión de prueba de Studio Pro solo ofrecía 44,1 kHz. Queda por verificar la comparación de importación directa con VST3 a 48 kHz. [Comando para repetir la prueba](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="2つ目のdawでは最初のvst3発音がフレーム0"></a>
## El primer inicio de VST3 en la segunda DAW cae en el fotograma 0

En Windows x64 asignamos instrumentos VST3 de prueba a las dos pistas importadas en Fender Studio Pro 8.0.0.110141. La primera exportación a 44,1 kHz y la exportación tras reabrir en el mismo proceso coincidieron byte a byte en los 196 000 fotogramas estéreo Float32. Los dos primeros pulsos aparecieron en el fotograma 0 y las 16 notas coincidieron con los inicios calculados a partir del MIDI de notación. Los bytes de los datos de nota se conservaron al asignar los instrumentos. [Instrucciones de medición con VST3](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3の先頭発音差をホスト入力で確認"></a>
## Localizar la diferencia inicial de VST3 en la entrada del anfitrión

Capturamos los eventos que Transit 0.7.6 envió a los instrumentos VST3 de prueba. En ambos canales, el primer Note On llegó con desplazamiento 1 en el bloque del fotograma 0 del proyecto. Las posiciones de las 16 notas recibidas coincidieron con el PCM. El resultado se reprodujo con el primer guardado y al volver a abrir el proyecto. El registro no cambió el PCM. [Registro de entrada VST3](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3検査音源を追加し先頭の1フレーム差を測定"></a>
## Instrumentos VST3 de prueba y una diferencia inicial de un fotograma

Compilamos instrumentos VST3 de prueba separados para izquierda y derecha en Windows x64. El host de referencia verificó los inicios al comienzo y dentro de un bloque a 44,1 y 48 kHz. En Transit 0.7.6, renderizar el mismo proyecto importado directamente con VST3 retrasó solo el primer inicio de cada pista un fotograma respecto a CLAP. Los otros 14 inicios y el PCM a partir del fotograma 2 coincidieron. La diferencia persistió al reabrir el proyecto y se rechazó al comprobar la coincidencia exacta. [Instrumentos de prueba y resultados](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="dawprojectの直接取り込み後に音声を照合"></a>
## Verificar el audio tras importar DAWproject directamente

En Transit 0.7.6 sobre Windows x64 asignamos instrumentos CLAP de prueba a las dos pistas importadas directamente. Las 16 notas y los 213 333 fotogramas de PCM24 estéreo a 48 kHz coincidieron en el guardado nativo inicial y tras reabrir en otro proceso. Todos los inicios coincidieron con el MIDI de la aplicación de notación. El verificador rechazó un WAV retrasado un fotograma. [Alcance de la importación directa y la verificación de audio](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="dawprojectの再読込記録を再照合できるようにした"></a>
## Verificación de observaciones tras reabrir DAWproject

La comparación convirtió exactamente las observaciones de las dos DAW desde 480 y 960 PPQ y las contrastó con la vista previa y el MIDI independiente. Tras mover la matriz de adopción, se verificaron 78 archivos. Un cambio en el fin de la última nota del violonchelo fue rechazado incluso después de actualizar los hashes del inventario. Cada DAW se necesita para una captura nueva. Las observaciones guardadas se pueden verificar sin abrirlas. [Instrucciones de verificación](../examples/sdk/musicxml-playback/README.md#replay-saved-observations)

<a id="同じdawprojectを2つのdawで保存再読込"></a>
## Guardar y volver a abrir el mismo DAWproject en dos DAW

En Windows x64, Fender Studio Pro 8.0.0.110141 abrió directamente los mismos bytes de DAWproject que Transit 0.7.6. Guardó un archivo nativo, lo cerró, lo volvió a abrir en el mismo proceso y guardó una segunda copia. Las dos DAW coincidieron en las alturas, los inicios, los finales y las velocidades de las 16 notas de las dos pistas, así como en 108 BPM y el compás de 1/4, en el guardado inicial y tras volver a abrir. El MIDI de la aplicación de notación coincidió en alturas e inicios. La comparación detectó un cambio en la última nota del violonchelo en una copia de la observación. Los instrumentos estaban sin asignar y no se midió la renderización de audio. [Pasos para transferir a DAWproject](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="反復後の2トラックをdawprojectで引き継ぐ"></a>
## Transferir dos pistas con la repetición expandida mediante DAWproject

El plan finito de visitas se expandió a dos clips MIDI en pulsos dentro de DAWproject. Transit 0.7.6 en Windows x64 importó el archivo y abrió el proyecto guardado desde otro proceso. Coincidieron las 16 alturas, los inicios y finales de las notas, los 108 BPM y el compás de 1/4. La vista previa enumera las omisiones. El exportador rechaza una vista previa modificada o un intento de sobrescribir el destino. [Pasos para transferir a DAWproject](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="441-khzの反復レンダーと2レートの証拠を検証"></a>
## Verificar renders a 44,1 kHz y conservar pruebas de ambas frecuencias

En Windows x64, REAPER 7.86 y Transit 0.7.6 guardaron las mismas 16 notas. En las cuatro capturas a 44,1 kHz, antes y después de reabrir, coincidieron los 196 000 cuadros PCM. El informe de 48 kHz se reprodujo byte por byte y se rechazó una captura de otra frecuencia presentada como de 44,1 kHz. La matriz conserva los proyectos nativos, las notas y los WAV de ambas frecuencias y permite verificarlos sin iniciar los DAW. [Pasos para verificar la captura](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2つのdawで反復のノートとレンダーを照合"></a>
## Comparar las notas y los renders de la repetición en dos DAW

Transit 0.7.6 en Windows x64 importó 16 notas resueltas del mismo OSTFP y reabrió la sesión guardada en un proceso nuevo. Los 213 333 cuadros PCM coincidieron en los cuatro renders sin conexión a 48 kHz, incluidas las dos capturas de REAPER 7.86. La comparación rechazó el control con las salidas izquierda y derecha mezcladas. El verificador permite comparar las capturas de ambos DAW. [Pasos para verificar la captura](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="複数パートの反復をdawの保存再読込で照合"></a>
## Verificar la repetición de varias partes tras guardar y reabrir en un DAW

REAPER 7.86 en Windows x64 recibió las notas de la repetición resuelta del OSTFP en dos pistas. Al reabrir el proyecto en otro proceso, las alturas y los ticks de inicio y fin de las 16 notas siguieron coincidiendo. El PCM de prueba a 48 kHz coincidió en sus 213 333 cuadros. Cambiar la última nota del violonchelo en el control hizo fallar de forma independiente las comprobaciones de notas y audio. [Pasos para verificar la captura](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2パートの反復を楽譜アプリのmidiと照合"></a>
## Comparar las repeticiones de dos partes con el MIDI de una aplicación de notación

La exportación de MuseScore Studio 4.7.8 coincidió con los planes de repetición de ambos SDK en los ticks de inicio y las alturas de las 16 notas de piano y violonchelo. Al quitar las marcas del violonchelo o adelantar el inicio de la repetición un compás, ambos SDK señalaron una discrepancia en P2. Los materiales conservan el archivo exportado y los valores medidos. [Materiales de prueba de dos partes](../examples/sdk/musicxml-playback/README.md#notation-multipart-export)

<a id="楽譜アプリが書き出したmusicxmlで変換を検証"></a>
## Verificar la conversión con el MusicXML exportado por una aplicación de notación

En Windows x64, MuseScore Studio 4.7.8 exportó la partitura de prueba. Python y Node.js verificaron el original y confirmaron 108 BPM y ocho visitas a compases. Ambos informan de la posición del metrónomo y el formato de las dos casillas, y solo generan un candidato cuando se aprueban las omisiones. El archivo exportado se incluye intacto entre los datos de prueba. [Exportación original y pasos de reproducción](../examples/sdk/musicxml-playback/README.md#notation-app-export)

<a id="標準のmusicxml宣言付きでテンポと反復を取り込む"></a>
## Importar tempo y repeticiones con la declaración estándar MusicXML

Las versiones en desarrollo para Python y Node.js omiten la declaración estándar de MusicXML 4.0 Partwise al importar el tempo y las repeticiones. Con o sin la declaración se obtienen los mismos datos, y la vista previa identifica por hash el original completo. Se rechaza volver a aplicar la operación tras quitar la declaración, cambiar la DTD externa o definir entidades propias. Queda por comparar con archivos exportados por una aplicación de notación. [Condiciones de entrada y pasos de reproducción](../examples/sdk/musicxml-playback/README.md)

<a id="実装プロファイルの申告と音源の測定結果を照合"></a>
## La consulta devuelve la operación declarada por un Implementation Profile y la observación de la matriz en el mismo JSON. La declaración de ejemplo indica entrega UMP en un DAW independiente, y la captura vinculada sigue mostrando que no hubo entrega. El ejemplo de audio alternativo enlaza una observación verificada. Se impidió el enlace con otra operación del mismo informe y con un hash obsoleto.

Comparación de las declaraciones del Implementation Profile con las observaciones del instrumento

<a id="音源の対応状況を操作別の証跡から照会"></a>
## La consulta distingue la preparación de mensajes MIDI 1.0, la entrega MPE, la reapertura de archivos MIDI 2.0 y su entrega a la llamada de audio, y la salida de audio retenido. Se verificaron 148 archivos tras trasladar la matriz combinada de Windows x64. Se rechazó el cambio del resultado de no entrega de UMP a éxito en el host independiente incluso después de reconstruir el inventario.

Consulta de pruebas de adopción del instrumento por operación

<a id="2つのdawでライブ代替音声の収録を照合"></a>
## Comparación de capturas de audio alternativo en vivo de dos DAW

El módulo CLAP usó el mismo estado y PCM en el motor de audio nulo de Transit 0.7.6. Se registraron 60 llamadas a 48 kHz. Las tres capturas, con restauración, tras reabrir en un proceso nuevo y con la restauración retenida, coincidieron byte por byte con las de REAPER. La matriz de aceptación conserva las seis capturas y el OSTFP verificado, y repite las comprobaciones sin iniciar los DAW.

<a id="独立dawのライブ再生で代替pcmから音源へ復帰"></a>
## REAPER 7.86 en Windows x64 ejecutó con WASAPI el módulo CLAP que precargó el estado y PCM verificados. Se capturaron 214 llamadas con un tamaño de bloque informado de 144 muestras y se dividieron los bloques en dos límites. La salida fue PCM retenido, silencio y después el instrumento restaurado. Las capturas Float32 fueron idénticas al reabrir. El control sin restauración permaneció en silencio en el último ciclo y se rechazó una muestra no nula introducida en el ciclo obsoleto.

Restauración del instrumento nativo desde PCM retenido en la reproducción de un DAW independiente

<a id="同じ代替pcmで参照ホストのコールバック切り替えを検証"></a>
## Comprobación del cambio en la llamada del host de referencia con el mismo PCM retenido

Se cargaron el estado verificado y el PCM desde el OSTFP antes del procesamiento. En Windows x64, el host CLAP de referencia reprodujo el PCM exactamente durante el retraso, emitió silencio con ambos candidatos obsoletos y restauró el instrumento con una diferencia máxima de un paso PCM24. En 185 llamadas con bloques de 257 y 509 muestras no se observaron asignaciones del CRT de depuración compartido ni E/S. El cambio en vivo en un DAW independiente sigue sin verificarse.

<a id="代替音声の引き継ぎを2つのsdkで再検証"></a>
## Nueva verificación de la transferencia de audio retenido con dos SDK

El SDK 1.0 de JavaScript verificó el mapa de presets original y la partitura de audición, y reprodujo byte por byte la congelación OSTFP preparada en Python. El PCM capturado antes y después de reabrir el DAW sin el instrumento coincidió con el recurso vinculado en el OSTFP. La matriz conservó las capturas y verificó 98 archivos después de mover la carpeta. Un cambio de un byte en el PCM de reapertura se rechazó incluso tras reconstruir el inventario.

<a id="音源がないdawに検証済みの代替音声を引き継ぐ"></a>
## La audición verificada en dos hosts se preparó como una congelación OSTFP en borrador vinculada a la Visit y al estado de origen. Se rechazaron el WAV ausente o modificado, el estado alterado y un comprobante sin revisar. Transit 0.7.6 en Windows x64 importó el WAV sin el instrumento y reprodujo las 10240 muestras PCM24 por canal antes y después de guardar y reabrir. Al descongelar se conservaron el estado y el WAV.

La escucha verificada en dos hosts se guardó como una congelación OSTFP en borrador vinculada a la Visit original y al estado del preset. La comprobación rechazó WAV ausentes o modificados, cambios de estado y un registro sin aprobación. Transit 0.7.6 en Windows x64 importó el WAV sin el instrumento disponible. Los 10240 fotogramas de PCM24 coincidieron con el original antes y después de guardar y reabrir. Al descongelar se conservaron el estado original del preset y el WAV.

<a id="2つのdawで同じ音色状態と書き出しを照合"></a>
## Comparación del mismo estado de preset y del audio en dos DAW

Una conversión externa aplicó el mismo estado CLAP en Transit 0.7.6 sobre Windows x64. Los 12 bytes de estado coincidieron al reabrir y al volver a guardar sin el instrumento. Transit renderizó la misma nota de prueba que REAPER 7.86. Los dos DAW reprodujeron su propio PCM exactamente al reabrir. Entre hosts hubo una diferencia máxima de un paso PCM24 y ambas capturas sin instrumento fueron silenciosas. La matriz de aceptación permite volver a comprobar los dos conjuntos.

<a id="dawで音色マップの保存前と再読込後のpcmを照合"></a>
## Comparación del PCM del DAW antes y después de reabrir el preset

REAPER 7.86 en Windows x64 renderizó una nota con el estado de ganancia de 0,5 aplicado mediante conversión externa. El PCM estéreo a 48 kHz coincidió exactamente antes y después de reabrir. El inicio, la liberación y la relación de ganancia coincidieron dentro de un paso PCM24, y el control con instrumento no disponible fue silencioso. La matriz puede conservar y volver a comprobar los cuatro WAV sin cargar el instrumento. La importación automática y la entrega en tiempo real siguen sin verificarse.

<a id="音色マップを独立照合し参照音源で試聴"></a>
## Verificación independiente de mapas de presets y escucha con instrumentos de referencia

La prueba existente MIDI Entry ahora regenera los mapas de presets, los archivos OSTFP, los comprobantes y el SoundFont externo. En Windows x64, los SDK 1.0 de Python y JavaScript verificaron las mismas asignaciones. El host CLAP de referencia restauró una ganancia de 0,5 y FluidSynth 2.6.3 reprodujo el hash del PCM Float32 existente. Se rechazaron el comprobante obsoleto y el recurso ausente antes de cargar el instrumento. Quedan por verificar la aplicación y la entrega en un DAW.

La matriz de aceptación incorpora los resultados de la escucha. La verificación comprobó 83 archivos después de trasladar la carpeta y rechazó un cambio de un byte en el PCM del instrumento externo incluso después de reconstruir el inventario. La comprobación de los registros guardados se ejecuta sin los instrumentos.

Otra prueba trasladó los 12 bytes verificados del estado CLAP a un proyecto de REAPER 7.86 mediante una conversión externa. Al abrirlo de nuevo se confirmó una ganancia de 0,5 y al guardarlo se obtuvieron los mismos bytes de estado. Con una ruta de búsqueda vacía, el instrumento no estaba disponible y el proyecto guardado conservó el estado. Quedan por verificar la importación automática del mapa y la salida de audio del DAW.

<a id="音色の割り当てを共有する草案と事前検査"></a>
## Borrador y comprobación previa de un mapa de presets compartido

El borrador JSON vincula el mismo Program Change con un estado nativo de OSTFP o con un Bank y Program de un banco externo autorizado. El SDK 1.0 en Windows verificó ambas vinculaciones y rechazó partituras y estados obsoletos, recursos ausentes y motores no ofrecidos. La aplicación del estado y la reproducción se comprueban en el motor.

<a id="独立dawのmidi-20保存試験を受入マトリクスに保持"></a>
## Conservar la prueba de guardado MIDI 2.0 del DAW independiente en la matriz

El clip de origen, las exportaciones antes de guardar y tras reabrir, los archivos nativos y el control de presión con otro destino se pueden conservar juntos. La comprobación compara la interpretación antes y después de reabrir y recalcula las diferencias de conversión con el origen. En el control solo puede cambiar la dirección de la nota.

<a id="独立dawの保存再読込とmidi-20変換の損失を照合"></a>
## Comparar la reapertura en un DAW independiente y las pérdidas de la conversión MIDI 2.0

MultitrackStudio Lite 11.4.2 importó el clip corregido a 120 BPM. Un proceso nuevo abrió una copia trasladada del proyecto y el MIDI guardados. Las exportaciones anterior al guardado y posterior a la reapertura conservaron la misma secuencia de voz de canal. Frente al origen cambiaron el grupo, los atributos de afinación de Note On, algunos tiempos de eventos y el final del clip. Se rechazó un control que cambió solo la dirección de presión tras reabrir. La entrega a CLAP sigue siendo una prueba aparte.

<a id="独立dawの読み込みでmidi-20クリップのテンポ誤りを検出"></a>
## La importación en un DAW independiente reveló un error de tempo en el clip MIDI 2.0

MultitrackStudio Lite 11.4.2 importó el clip anterior a 1.200 BPM y conservó ese tempo al exportar. Tras corregir Set Tempo en el generador, JZZ conservó 120 BPM y siete UMP al guardar. Las primeras capturas siguen sirviendo para comprobar la entrega en posiciones de cuadro explícitas. La prueba CLAP del DAW independiente está pendiente por falta de acceso de escritura a la carpeta común de plug-ins.

<a id="保存したプロジェクト内のmidi-20クリップを照合"></a>
## Verificar un clip MIDI 2.0 dentro de un proyecto guardado

El verificador lee los UMP y sus tiempos desde un clip dentro de un proyecto ZIP y los comprueba independientemente de la igualdad de bytes. En Windows, UAPMD 0.7.0 mostró la ayuda y avisó cuando faltaba un proyecto. El ejemplo publicado y el control sin plug-ins agotaron el tiempo de espera antes de registrar el inicio de la carga. Se verificaron los siete UMP almacenados en el ZIP de control. No se observó la entrega desde el host.

<a id="midi-20の配送成功と未配送を保存済みの収録から再判定"></a>
## Verificar la entrega y la ausencia de MIDI 2.0 con capturas guardadas

La misma matriz de aceptación conserva dos capturas del host de referencia y las capturas de un DAW independiente antes de guardar y después de reabrir. Comprueba siete UMP, sus tiempos y el PCM en el caso de referencia, y verifica que el host independiente no anunció MIDI 2.0 ni entregó UMP. También verifica los hashes del proyecto guardado y del PCM. En Windows, UAPMD 0.7.0 agotó el tiempo de espera durante el inicio y el renderizado sin conexión. No se pudo observar la entrega de UMP.

<a id="設定外midiとプレッシャー誤配送の証跡を再検証"></a>
## Reproducir la evidencia del MIDI no asignado y la presión mal dirigida

Un solo conjunto de evidencias permite comprobar las posiciones de las notas guardadas y reabiertas, el inicio y fin de la nota del canal no asignado y la señal MPE configurada. El rechazo cambia solo la dirección de la presión y comparte el PCM original. La matriz recalcula ambos resultados desde los datos conservados.

<a id="設定外のmidiがclapの音声処理を止めないことを確認"></a>
## Verificar que el MIDI fuera de ruta no interrumpe el procesamiento CLAP

Los canales MIDI no asignados dejaron de consumir el límite de procesamiento de notas. En REAPER una nota del canal 9 apareció en las trazas de antes y después de reabrir. Los dos miembros MPE coincidieron sin error con el PCM de referencia. Al intercalar 257 mensajes de canales no asignados durante la reproducción, el host de referencia produjo el mismo PCM. El validador CLAP independiente en Windows registró 33 pruebas aprobadas, cero fallos y 11 omitidas.

<a id="同じclap音源でmidi-20とmpeの経路を照合"></a>
## Verificar las rutas MIDI 2.0 y MPE en el mismo instrumento CLAP

Un instrumento de referencia declara MIDI 2.0 y MIDI sin procesar. REAPER 7.86 entregó siete mensajes por la ruta MPE configurada. Los 8000 fotogramas estéreo coincidieron sin error con la referencia de la ABI de C antes de guardar y tras reabrir en otro proceso. El mismo módulo coincidió con los siete UMP y el PCM de referencia en el host MIDI 2.0. Una llamada con ambas codificaciones fue rechazada y conservó la salida previa.

<a id="独立dawのmidi-20宣言と配送を分けて確認"></a>
## Comprobar por separado la declaración MIDI 2.0 del DAW independiente y la entrega

REAPER 7.86 en Windows x64 cargó el instrumento CLAP exclusivo de MIDI 2.0 y abrió el proyecto en otro proceso. El control con archivo MIDI conservó las dos notas. El host declaró notas CLAP y MIDI 1.0 y no entregó UMP en 426 y 450 llamadas respectivamente. El verificador diagnostica la declaración y la entrega por separado.

<a id="再読込したmidi-20クリップをclap音源に送る"></a>
## Enviar un clip MIDI 2.0 reabierto a un instrumento CLAP

El host de referencia entregó siete UMP de un clip guardado externamente a un puerto de notas CLAP MIDI 2.0. A 48 kHz el bloque único y las particiones de 509 fotogramas produjeron PCM idéntico. El receptor autónomo coincidió byte a byte al aplicar la ganancia. Con CRT de depuración compartida en Windows se calibraron las reservas, liberaciones y lecturas síncronas. Durante 17 llamadas no se observaron operaciones de memoria ni I/O.

<a id="midi-20クリップの外部保存と再読込を照合"></a>
## Verificar el guardado y reapertura de un clip MIDI 2.0 en una implementación externa

Las dos notas se exportaron como archivo Clip MIDI 2.0, otra implementación lo guardó y se volvió a abrir en otro proceso. Coincidieron los siete paquetes y todos los bytes del archivo. El receptor sin conexión produjo PCM idéntico. La biblioteca externa pudo leer un paquete de presión dirigido deliberadamente a la otra nota en curso. El verificador lo rechazó antes de reproducir en el fotograma 3600.

<a id="同じ2音の演奏表現をmidi-20の独立受信機で照合"></a>
## Verificar las mismas dos notas y su expresión con el receptor MIDI 2.0 autónomo

La audición MIDI 2.0 usó el mismo ejemplo Core, la misma línea temporal de 48 kHz y las mismas posiciones de comienzo, presión y final que MPE. El receptor C++ de Windows x64 reprodujo siete paquetes UMP. Los 8000 fotogramas PCM coincidieron con la referencia independiente con un error máximo aproximado de 1,02e-7. Al reabrir el OSTFP coincidieron los bytes de la partitura, de los paquetes y del PCM. Se rechazó la entrada antes de emitir audio si faltaba Per-Note Management. Enviar la presión a la otra nota activa causó una diferencia en el fotograma 3601.

<a id="同音高の2音をmpeで送り保存前後の表現を照合"></a>
## Verificar la expresión de dos notas MPE de la misma altura antes y después de reabrir

Las dos notas usaron canales miembro MPE separados. REAPER entregó siete mensajes en las posiciones previstas, incluida la presión de la primera nota, antes de guardar y después de reabrir en un proceso nuevo. Los 8000 fotogramas PCM estéreo coincidieron con la referencia sin error y entre sí byte a byte. El verificador rechazó una captura con la presión en el segundo canal e incluye el rechazo de CLAP nativo en el mismo informe.

La matriz de adopción puede conservar la captura y recalcular la decisión a partir de los eventos y el PCM originales. La verificación no requiere iniciar el DAW ni el complemento.

<a id="保存ノートclapの宛先再読込後の音声を個別に照合"></a>
## Comprobar por separado las notas guardadas, las direcciones CLAP y el audio tras reabrir

Al solapar dos notas de la misma altura y canal en REAPER, la observación guardada cambió el final de la segunda de 7200 a 4800. El control en dos canales coincidió con las duraciones y el PCM sin expresión. Ambas capturas carecían de ID CLAP distintos y presión direccionada, por lo que se rechazaron en la prueba de expresión. Las observaciones antes y después de reabrir coincidieron.

<a id="2つの独立dawの単体ostfp書き出しを照合"></a>
## Comparar exportaciones OSTFP independientes de dos DAW

REAPER y Transit aplicaron la misma propuesta, guardaron y reabrieron, y verificaron una acción de Deshacer. Los OSTFP exportados coincidieron byte a byte. REAPER registró la parte superior de Deshacer y Rehacer y Transit registró las listas de Deshacer. La matriz reproduce cada captura y compara la edición y la exportación.

<a id="独立dawの保存とostfp書き出しを受入マトリクスで再検証"></a>
## Repetir la verificación del guardado de un DAW independiente y su exportación OSTFP en la matriz de aceptación

La evidencia reúne el guardado, la reapertura y Deshacer en Transit con la exportación independiente de OSTFP. Al mover los archivos se reprodujeron la exportación idéntica y ambos rechazos. Una causa de rechazo alterada siguió fallando aunque se regeneró el inventario de archivos.

<a id="独立dawの保存状態を確認してからostfpを書き出す"></a>
## Comprobar el guardado del DAW independiente antes de exportar el OSTFP

El proyecto editado de Transit se reabrió en otro proceso. Tras cotejar el archivo guardado y las notas, el OSTFP exportado coincidió byte a byte con el candidato. Se rechazaron las notas modificadas por una edición concurrente. Al guardar tras Deshacer, las notas coincidían pero la identidad del archivo nativo cambió y la exportación se rechazó.

<a id="保存したclap収録をプロジェクトの事前検査に接続"></a>
## Usar capturas CLAP conservadas en la comprobación previa del proyecto

La comprobación previa volvió a verificar cuatro capturas para el grafo estéreo fijo con la misma frecuencia. Si falta una prueba obligatoria, el resultado pide una comprobación. Una frecuencia distinta o un resultado alterado producen un diagnóstico. La repetición y la evaluación en tiempo real del host tienen resultados separados.

<a id="実dawの収録を元のバイナリなしで再検証"></a>
## Verificar capturas de DAW sin los binarios originales

Las capturas de posición, salto, bucle y derivación se incorporaron como casos independientes de aceptación del SDK. Las cuatro capturas de Windows reprodujeron su resultado sin iniciar los DAW ni los plug-ins. Cambiar el resultado de derivación y volver a calcular el inventario no superó la validación de la señal.

<a id="実dawのバイパス出力と解除後の履歴を照合"></a>
## Verificar la salida de derivación y el historial recuperado en DAW reales

Un medidor CLAP a ganancia unitaria después de Basic Graph registró el PCM seco durante la derivación y la salida procesada al volver a activarlo. REAPER coincidió con la referencia de reinicio y Transit con la de historial suspendido. Los límites de búsqueda y los fotogramas medidos se registraron por separado.

<a id="ループ折り返しの短いブロックとdsp履歴を実dawで照合"></a>
## Verificar bloques cortos e historial DSP en los límites de bucle de DAW reales

A 48 kHz, REAPER y Transit dividieron los bloques en cada vuelta y conservaron el historial DSP. La señal coincidió con la referencia en tres vueltas. Basic Graph procesa bloques cortos dentro del máximo preparado e indica cuántos quedaron por debajo del mínimo anunciado por el host.

<a id="シーク境界のリセットとdsp履歴を実dawで照合"></a>
## Comparar el reinicio y el historial DSP en DAW reales

El mismo plug-in CLAP se ejecutó en REAPER y Transit en Windows x64 y la reproducción saltó al fotograma 64 800. REAPER reinició en el límite y Transit conservó cuatro fotogramas de historial. Ambos coincidieron exactamente con su referencia. El requisito de reinicio rechazó la traza de Transit e indicó el fotograma del salto.

<a id="portable-dspの出力位置を実dawの再生時刻で照合"></a>
## Verificar la posición de la salida de Portable DSP con el tiempo de reproducción del DAW

REAPER y Transit proporcionaron el tiempo de reproducción mediante CLAP para localizar el fotograma cero del proyecto. El grafo básico coincidió exactamente con los 96 000 fotogramas estéreo de referencia en esa posición. La comprobación de posición rechazó discontinuidades del reloj y capturas que no cubrían todo el archivo de prueba.

El host de referencia de Windows ejecutó con traza 512 llamadas consecutivas de 144 fotogramas a 44,1 y 48 kHz. Las 1038 llamadas, incluidas las de preparación, no mostraron operaciones de heap en el CRT compartido ni incrementos de E/S del proceso.

<a id="portable-dsp基本グラフを独立した2つのdawで検証"></a>
## Verificar el grafo básico de Portable DSP en dos DAW independientes

El mismo módulo CLAP se ejecutó a 48 kHz en REAPER 7.86 y Transit 0.7.6 en Windows x64. La salida de ganancia, filtro y retardo en el punto de inserción coincidió con 96 000 fotogramas estéreo de referencia. Las 1487 llamadas con tres tamaños de bloque terminaron dentro de su periodo. En un host de referencia separado, 14 llamadas a 44,1 y 48 kHz no mostraron asignaciones ni liberaciones en el CRT compartido ni incrementos de E/S. Quedan por verificar las asignaciones y la E/S en los DAW y las pruebas en otros sistemas.

<a id="ostfp受入試験の結果をos間で比較"></a>
## Comparar los resultados de aceptación de OSTFP entre sistemas operativos

Las capturas registran el entorno y la versión de los SDK. La comparación comprueba el contenido del manifiesto y los bytes de los miembros entre sistemas. El control con encabezados ZIP distintos pasó y se rechazó la captura con un OSTFP sustituido. Se verificó en Windows y la configuración de CI incluye también Linux y macOS.

<a id="windows全体試験でtoolsの実行時間を調整"></a>
## Ajustar el tiempo de ejecución de Tools en la prueba de Windows

La nueva prueba de aceptación de OSTFP pasó en la primera ejecución de la matriz de Windows. La prueba existente de Tools superó el límite global y ahora puede ejecutar dos casos aislados a la vez e indicar el progreso. Se mantiene el tiempo límite de cada ejecución del host.

<a id="dawを使わずにostfpの編集と保存を受入試験"></a>
## Probar la edición y el guardado de OSTFP sin un DAW

La nueva prueba genera el OSTFP de entrada y la herramienta de prueba, y comprueba la misma edición en Python y JavaScript. El modo incrustado verifica la reapertura y Deshacer; el modo independiente conserva el origen y cualquier destino existente. La prueba incluye rechazos por un modo, perfil o revisión incompatible.

<a id="ostfpの保存経路をimplementation-profileで照合"></a>
## Comprobar los modos de guardado de OSTFP con Implementation Profile

La edición integrada en el host y la exportación independiente tienen ofertas acotadas distintas. Los SDK de Python y JavaScript devolvieron los mismos diagnósticos. Un modo o límite de bytes incompatible impidió iniciar Tool. Si cambiaba el perfil tras preparar el candidato, se rechazaba la aplicación.

<a id="ostfpのプレビューを適用直前のホスト状態と照合"></a>
## Comprobar una vista previa de OSTFP contra el estado del host al aplicar

La vista previa vincula el ID del proyecto del host, la revisión, las notas seleccionadas y los OSTFP de origen y candidato. Antes de aplicar se vuelven a comprobar las capacidades para el mismo modo de guardado. Se puede rechazar la propuesta obsoleta si cambia la revisión, las notas, el archivo o las capacidades.

<a id="ostfpの保存方法をtool起動前に判定"></a>
## Comprobar el modo de guardado de OSTFP antes de iniciar Tool

El adaptador comprobó por separado las capacidades para deshacer conjuntamente las notas nativas y el OSTFP incrustado y para exportar un OSTFP independiente. Si faltaba una capacidad requerida, se negó a iniciar Tool y mantuvo el modo solicitado. La exportación podía exigir que el modo y la huella del candidato coincidieran con la comprobación previa.

<a id="別のdawでostfpを引き継ぎ追加編集を書き出す"></a>
## Transferir OSTFP a otro DAW y exportar una edición adicional

El adaptador de Transit leyó el OSTFP exportado desde la prueba de REAPER y recuperó la referencia de Tool guardada para obtener una propuesta que bajaba la velocidad de 90 a 80. La prueba comprobó el guardado, la reapertura y Deshacer del proyecto nativo y exportó el OSTFP editado a un archivo nuevo. Transit descartó un campo de proyecto desconocido al guardar, de modo que esta ruta conservó el OSTFP como archivo independiente.

<a id="dawプロジェクトに埋め込んだostfpをノートと一緒にundo"></a>
## Deshacer el OSTFP incrustado junto con las notas en un proyecto de DAW

Un DAW en Windows x64 restauró las notas y el OSTFP incrustado en un solo paso de Deshacer. Procesos separados reabrieron los proyectos editado y restaurado para comprobar las notas y el archivo. Un cambio solo en el OSTFP incrustado provocó el rechazo de la propuesta obsoleta y conservó el archivo más reciente.

<a id="javascriptとpythonで同じostfp編集を照合"></a>
## Comparar la misma edición OSTFP en JavaScript y Python

Ambos SDK procesaron la misma propuesta de velocidad. Coincidieron el contenido del manifiesto y los bytes de la partitura, Production, la referencia de Tool, el WAV y el adjunto. El host de referencia en Python guardó el candidato de JavaScript y lo reabrió en otro proceso. Deshacer restauró el original. Al rechazar un Deshacer obsoleto se conservó la edición más reciente.

<a id="tool参照を保ったostfpを保存再読込undo"></a>
## Guardar, reabrir y deshacer un OSTFP conservando su referencia

Una edición de velocidad preparó un OSTFP nuevo conservando la referencia en borrador y el WAV. El host de referencia guardó el cambio y un proceso nuevo lo reabrió. Deshacer recuperó el archivo original byte por byte. Un guardado posterior se conservó al rechazar la operación de deshacer obsoleta.

<a id="tool参照をostfpで別のdawへ引き継ぐ"></a>
## Transferir una referencia de herramienta a otro DAW mediante OSTFP

Un miembro opcional de metadatos OSTFP transportó una referencia leída de REAPER. El adaptador de Transit comprobó el ID del proyecto y la instancia, descubrió una herramienta compatible y verificó la edición nativa, guardado, reapertura y una operación de deshacer. Sin una versión compatible, rechazó iniciarla y conservó la referencia, el audio y el OSTFP original.

<a id="移動したdawプロジェクトからtool参照を再読込"></a>
## Recargar la referencia de la herramienta desde un proyecto DAW reubicado

Un proyecto de REAPER 7.86 guardó la referencia portable. Otro proceso abrió una copia en otro directorio, descubrió la herramienta en las rutas de destino y verificó la aplicación, reapertura y deshacer. Abrir sin aprobación local preservó la referencia, las notas y el historial y no inició la herramienta.

<a id="発見したostf-toolの提案を独立dawに適用"></a>
## Aplicar la propuesta de una herramienta OSTF instalada en un DAW independiente

Desde una selección nativa en Transit 0.7.6, el adaptador comparó tres descriptores y se conectó por entrada y salida estándar a la herramienta aprobada. La propuesta cambió la velocidad de 100 a 90, persistió al reabrir y se revirtió con una operación de deshacer. Si cambiaban los bytes del paquete, se solicitaba renovar la aprobación antes de iniciarlo, conservando las notas y el historial.

<a id="実vst3から提案を取得してグループ付きクリップを分割"></a>
## Dividir un clip agrupado con una propuesta de un VST3 real

El script de edición de REAPER registró las notas seleccionadas, las referencias de grupo y el contador de cambios y obtuvo la división de Editing Profile de un cargador VST3 en otro proceso. Antes de escribir las notas volvió a comprobar la selección. Guardar y volver a abrir, y una sola operación de deshacer, conservaron las referencias de grupo.

<a id="グループに属するクリップを同じidのまま分割"></a>
## Dividir un clip agrupado conservando su ID

REAPER 7.86 para Windows x64 conservó el audio vinculado, ambos ID y el grupo al dividir notas del clip MIDI. Se verificó el estado al reabrir en otro proceso. Una sola operación de deshacer restauró las notas originales en la sesión de edición. Un cambio solo en el grupo tras la vista previa bloqueó la aplicación aunque las notas coincidieran.

<a id="依存するクリップの置き換えを適用前に拒否"></a>
## Rechazar la sustitución de un clip con dependencias antes de aplicar

Al pegar sobre un clip agrupado en Transit 0.7.6, el nuevo clip quedó fuera del grupo. La comprobación de referencia rechazó tres casos: un grupo conocido, dependencias que no se podían enumerar y un grupo añadido tras la vista previa. Se conservaron los clips y el historial de deshacer existentes justo antes de aplicar.

<a id="2つ目のdawでノート分割を1回のundoで復元"></a>
## Restaurar una división en un segundo DAW con una sola operación de deshacer

Transit 0.7.6 en Windows x64 pegó en una sola acción un clip preparado con la misma propuesta de división OSTF Tools. Las notas divididas se conservaron al reabrir en otro proceso. Deshacer una vez en la sesión de edición restauró el ID y las notas del clip original. Se verificaron la posición y las muestras decodificadas de un WAV separado a 48 kHz.

<a id="実vst3のノート分割提案で音声付きostfpを編集"></a>
## Editar un OSTFP con audio mediante una propuesta de división de un VST3

El cargador de referencia C++ para Windows obtuvo una propuesta de división de un VST3 con Editing Profile. El host de referencia Python confirmó la edición en SQLite, leyó la partitura dividida al reconectar y recuperó el OSTFP original con una sola operación de deshacer. Se conservó el WAV guardado por el proceso competidor. El VST3 y la herramienta de referencia por entrada y salida estándar produjeron la misma división.

<a id="素材を含むostfpでノート分割を検証"></a>
## Verificar la división de notas en un OSTFP con audio

Guardar y reabrir una división OSTFP conservó el WAV, el adjunto y la posición del audio. Deshacer restauró el ZIP original byte por byte. Se rechazó guardar cuando solo cambió el WAV tras la vista previa. La misma propuesta se llevó a REAPER 7.86 en Windows x64. El clip conservó su posición antes y después de aplicar, al reabrir en otro proceso y tras deshacer.

<a id="独立dawでノート分割を保存再読込undo"></a>
## Guardar, reabrir y deshacer una división en un DAW independiente

REAPER 7.86 en Windows x64 guardó dos ataques y un silencio de 480 ticks propuestos por OSTF Tools. Otro proceso reabrió las mismas notas y un Deshacer restauró el original. El rechazo mantuvo la edición competidora. En Transit 0.7.6 los comandos separados dieron el mismo resultado y necesitaron dos pasos de Deshacer. El ejercicio proyecta Core al host nativo.

<a id="ostf-toolsの保存undo発見を受入証拠から再検証"></a>
## Repetir las pruebas de guardado, deshacer y detección de OSTF Tools

La matriz de aceptación verifica de nuevo la edición, la reapertura y Deshacer de dos hosts de referencia, así como conflictos de documentos complementarios y la detección e inicialización de herramientas. Lee las entradas y salidas guardadas y compara el resultado con el resumen registrado. La verificación no inicia ningún host ni herramienta.

<a id="受入証拠からostfp引き継ぎとレンダーを再検証"></a>
## Repetir la transferencia y el render OSTFP con pruebas guardadas

La matriz ahora repite las comprobaciones con el OSTFP, el audio y los presets guardados. Si hay renders retenidos, vuelve a ejecutar el grafo y comprueba la compensación de retardo, los límites de tempo, los desplazamientos y el rechazo de un tick fuera del rango. Se puede indicar un SDK JavaScript instalado. Las matrices anteriores repiten los casos registrados.

<a id="auv3で外部wavとプリセットを照合する試験を追加"></a>
## Añadir la verificación de WAV externo y preset AUv3

El trabajo de macOS usa el rango declarado del WAV externo del OSTFP y vuelve a cargar el preset autorizado en otro proceso. En Windows se verificaron con una sonda simulada los datos válidos, el desfase de un fotograma, un cambio ajeno a la ganancia y la sustitución de audio o sonda. La compilación y medición AUv3 esperan la ejecución en macOS.

<a id="vst3プリセットと外部wavを別のdawで再読込"></a>
## Reabrir el preset VST3 y el WAV externo en un segundo DAW

Transit 0.7.6 para Windows x64 verificó la clase y el estado del preset VST3 y los guardó con el WAV externo. Después de reabrir en otro proceso, ambos valores de ganancia conservaron el estado y las 24500 muestras del canal izquierdo. El derecho quedó en silencio. Se rechazaron diferencias de clase o estado y señal en el canal derecho. El host importó DAWproject y el adaptador suministró el estado del preset al proyecto nativo.

<a id="外部wavとclapプリセットを同じdawプロジェクトで再読込"></a>
## Reabrir el WAV externo y el preset CLAP en el mismo proyecto

REAPER 7.86 para Windows x64 guardó y reabrió la colocación del WAV y los estados de ganancia CLAP 0,5 y 1,0. Coincidieron el estado y el PCM. Omitir el efecto de media ganancia conservó su estado y produjo PCM unitario. Deshacer restauró el PCM original. Se rechazó un preset válido con bytes distintos del estado enlazado. La aplicación recibió un proyecto proyectado.

<a id="照合済み外部wavの配置を独立dawで検証"></a>
## Verificar la colocación del WAV externo autorizado en un DAW independiente

A 48 kHz se colocaron los fotogramas 17 a 12016 del WAV externo en los fotogramas 12000 a 23999 de la canción. Dos renderizados del proyecto guardado en REAPER 7.86 para Windows x64 produjeron el mismo PCM, incluido el silencio anterior y posterior. El control desplazado un fotograma se rechazó en el fotograma 12000. El hash del preset también coincidió. Quedan separados la carga en un complemento y la importación directa de OSTFP.

<a id="ostfpの複数の必須外部素材を一度に照合"></a>
## Verificar varios recursos externos obligatorios de un OSTFP en una operación

El ejemplo acepta juntos un preset y un WAV obligatorios. En Windows x64 se verificaron los archivos correctos, un WAV ausente o reemplazado, un fallo de lectura local, un ID duplicado y una selección obsoleta. Las comprobaciones de Python y JavaScript coincidieron y conservaron el OSTFP y los archivos suministrados. La comparación entre sistemas puede incluir este resultado. Esta captura se ejecutó en Windows.

<a id="実際にロードできる対照dllでabiと能力照会を検証"></a>
## Verificar la ABI y las capacidades con DLL de control cargables

Windows x64 rechazó por separado la ABI 0, la ABI 2, una capacidad sin declarar, una función sin exportar y un ID de capacidad duplicado. La comprobación previa de OSTFP bloqueó únicamente la ruta nativa en tiempo real y conservó los estados de lectura y procesamiento sin conexión y el hash del archivo. Un cliente histórico de ABI 1 produjo la misma salida con las DLL original y actual. Pasaron dos pruebas del ejemplo de C y once de Python. Falta verificar los trabajos de distribución en macOS y Linux.

<a id="auv3のテンポ境界とゲイン変化を照合する収録手順を追加"></a>
## Añadir una captura de ganancia AUv3 en un cambio de tempo

La prueba AUv3 existente guarda el OSTFP y dos capturas de PCM para revisarlas sin cargar el módulo. Los fotogramas 511 y 512 tienen ganancias distintas. Se rechazó el mismo retraso de un fotograma en ambas capturas. Cinco pruebas en Windows con SDK 1.0.0 comprobaron entre otras cosas el aislamiento de las salidas y la reapertura simulada. La nueva captura nativa aún no se ha ejecutado en macOS.

<a id="別の独立dawでvst3のノートid欠落を確認"></a>
## Observar identificadores de nota VST3 ausentes en un segundo DAW independiente

Una misma matriz comprobó por separado los ID nativos de la secuencia fija del adaptador y la ruta por canal y altura. Verificó 81 archivos con ambas entradas. Un control alteró ambas capturas PCM de forma idéntica y fue rechazado al comparar con la forma de onda calculada.

Un adaptador de referencia con el reloj de un DAW independiente entregó dos notas del mismo canal y altura a VST3 con ID 17 y 23. El volumen afectó solo al ID 17 y se liberaron por separado. Un proceso nuevo reabrió el proyecto y reprodujo exactamente los eventos y los 10000 fotogramas de PCM. El resultado corresponde a la secuencia fija del adaptador.

La matriz registra por separado ID nativos, compatibilidad por canal y altura, rechazo de solapamiento y reapertura. La matriz con capturas VST3 reales verificó 74 archivos. Al reproducir las entradas conservadas se rechazó una afirmación alterada aunque se actualizó el inventario de archivos.

El modo opcional identifica eventos sin ID por un canal y una altura únicos. En un DAW independiente, dos notas de la misma altura en canales distintos sonaron y se liberaron de forma independiente, con Poly Pressure solo en la primera. Se rechazó el solapamiento en un canal. Cada captura PCM de 10000 fotogramas coincidió byte a byte al reabrir.

El instrumento VST3 de referencia ofrece un controlador sin parámetros y estado guardado vacío, permitiendo guardar y reabrir en un segundo DAW. Se conservaron las duraciones en canales separados, pero los cinco eventos del límite carecían de ID en ambas ejecuciones. El receptor rechazó la reproducción. Una ventana de traza excluye eventos tras la parada y rechaza discrepancias de reloj dentro del intervalo.

<a id="独立dawの待機インスタンス切り替えを収録から再検証"></a>
## Verificar desde capturas el cambio a una instancia preparada en un DAW independiente

Una etapa MIDI del host precedió al instrumento en un DAW independiente. Al filtrar el Note Off anterior no se recibió ningún evento. El control recibió uno 976 fotogramas después del inicio 8192 del bloque. Ambos canales difirieron desde el fotograma 9168. Cada proyecto se reabrió en un proceso nuevo y reprodujo el Float32 anterior byte a byte.

En la reproducción en directo de un DAW independiente llegó un Note Off de una generación anterior en la conmutación del fotograma 9168. La captura filtrada coincidió con el audio autorizado de OSTFP y el control sin filtro difirió en ambos canales desde el fotograma 9168. Se añadieron el módulo CLAP opcional y las instrucciones de verificación.

El ejemplo de aceptación contrastó tres capturas conservadas de un DAW independiente con audio autorizado de OSTFP, disponibilidad del trabajador y rutas observadas. Coincidieron los tres tramos en los casos de 144 y 1024 fotogramas. Solo el tercero quedó en silencio en el control tardío. Se rechazaron una ruta adelantada, un exceso de plazo registrado y un tramo silencioso incompleto. No se realizaron nuevas capturas.

<a id="再生切り替え後に届いた古いnote-offを除外"></a>
## Rechazar un Note Off demorado tras cambiar la reproducción

En modo de proceso VST3 en tiempo real, el PCM coincidió al pasar a la instancia en espera. El control que dejó pasar el evento anterior alteró la forma de onda. En 131 llamadas en Windows x64 con CRT de depuración no se observaron asignaciones, liberaciones ni incrementos de E/S del proceso. La calibración detectó asignaciones, liberaciones y una lectura síncrona. El host de referencia dirigió las llamadas. Falta comprobar el plazo del dispositivo.

VST3 preparó 4000 fotogramas de estado en una segunda instancia y conmutó la salida en el límite. Al rechazar un Note Off anterior, ambos canales coincidieron con la reproducción continua y se conservaron las liberaciones previstas. Asignarle la generación vigente cambió ambos canales en el primer bloque. La prueba se ejecutó sin conexión en el host de referencia de Windows x64.

VST3 reutilizó la cola común en cuatro saltos. Al filtrar Note Off y expresión obsoletos, el PCM de ambos canales coincidió exactamente con la reproducción continua. Al quitar la generación cambió el primer bloque en cada control. En Windows x64 pasaron las pruebas directa y con el módulo VST3 cargado.

Justo después de activar la instancia CLAP preparada llegó un Note Off anterior para la misma ruta, canal y altura. Al filtrar por generación, el PCM estéreo coincidió exactamente con la reproducción continua y el Note Off vigente liberó la nota según lo previsto. Al quitar la generación cambió la forma de onda en el límite. En Windows x64 pasaron tres pruebas CLAP y la reapertura de OSTFP con el SDK Python 1.0.0 instalado. Falta verificar el callback de un DAW.

<a id="収録準備と再生指示を同期し取得遅延で欠落を再現"></a>
## Sincronizar la captura y reproducir la laguna con un retraso de lectura

Se midieron la disponibilidad y la orden de reproducción con el mismo reloj QPC. Sin retraso inyectado, la captura por sondeo y por eventos coincidió con el máster en los tres ciclos. Un retraso de unos 148 ms por eventos dejó intactos el instrumento y el máster, mientras WASAPI perdió la observación de 5760 fotogramas y difirió en los 64 siguientes. El retraso reprodujo el patrón en la prueba y sigue sin conocerse el desencadenante espontáneo anterior.

<a id="wasapiの取得時刻を記録しイベント通知とポーリングを比較"></a>
## Comparar notificaciones WASAPI y sondeo con marcas de adquisición

Se capturó el mismo bucle a 48 kHz tres veces por modo. No hubo saltos del reloj de paquetes dentro de la ventana de tres ciclos y cada fotograma PCM recibido coincidió con el máster. Una captura por sondeo no observó los primeros 1280 fotogramas. La laguna anterior a mitad del bucle no se repitió, por lo que estas mediciones no establecen la causa. Los registros nuevos conservan la hora de adquisición y los anteriores siguen siendo verificables.
