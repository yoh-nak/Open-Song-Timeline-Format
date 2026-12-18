<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-012.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-012.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-012.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-012.md)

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

[Todos los registros](PROGRESS.md) · 1101–1200

<a id="midiテイクの参照切れを移行前に報告"></a>
## MIDI toma informado antes de la transición.

En el candidato que mantiene la opción de comp sin sonido, el Converter permitió la transición, aunque se especificó un comp no existente. Antes de la transición a Fixed Core 5.4.0 y OSTFP 1.4.0, ambos SDK heredaron Take Group y Clip Choice revisados para examinar. En solitario `/takeGroups/0/activeCompId`En el paquete devuelve su ubicación y el pasaporte de los resultados de Manifest. Los resultados normales de los candidatos fueron restaurados de acuerdo con el trabajo a través de la versión fija y el proyecto. Creación de TypeScript 5.9.3 en Windows,`bytes.test.mjs` 38 de Python. `test_bytes.py` Se han pasado 34 casos. A continuación, ambos distribuidos coinciden con el resultado de transición de CLI y la retención de la salida existente.

Utilizó la misma versión fija de ZIP para llevar a cabo los dos CLI desde el TypeScript construido y Python fuente. La elección normal se ha vuelto a leer desde el Score después de la transición. El código final de referencia se convirtió en el código 1 de planificación y ejecución, la entrada fue compatible con el trabajo, sin nuevas fuentes de salida, y la fuente de salida existente y el trabajo. El siguiente proyecto incluye la confirmación en el material de distribución limpio, incluida esta modificación, y el seguimiento de la tabla de respuesta de la serie heredada para la versión oficial.

<a id="候補validatorの隔離配布を3環境で確認"></a>
## Verificar la distribución de la separación del candidato Validator en 3 entornos

Es limpio. `4a9790f` En Windows se reconstruye y se establece el npm y el wheel. El examen de los casos normales y de la falta de referencia de los únicos resultados y OSTFP pasó, y en un escrípto de verificación independiente se combinó el hash de la distribución con el compromiso del comienzo y el final. El registro local. `artifacts/sdk-distribution-JkOM1e/verification.json`y Ubuntu 24.04 y macOS 15 también han logrado cuatro puestos de trabajo de distribución aislada y nativa.[C. El registro de la realización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46276850873)

<a id="候補scoreのmidi-take-group検査を両sdkvalidatorに接続"></a>
## Conexión de las pruebas MIDI Take Group a los dos SDK y Validator.

Física 5.4.0 `midiTakeGroup51` La elección heredada, la referencia y el examen de Clip Choice se conectaron a la API pública de la versión candidata. Devolver el mismo código de diagnóstico y JSON Pointer a los resultados en un solo y OSTFP. Los documentos y los muestras. `examples/sdk/midi-take-selection.candidate.ostf` Compartir con ellos. Creación de TypeScript en Windows.`bytes.test.mjs` 37 de Python. `test_bytes.py` Se han pasado 33 casos. Seleccionados sin voz Comp, se ha confirmado la negativa de referencia, el mantenimiento original, el límite superior de la cantidad de prueba y la versión de entrada. A continuación, reconstruir el npm y la rueda de un comité limpio y verificar el CLI de los individuos y paquetes.

<a id="固定版と候補版の配布cliで分数フレームの診断を照合"></a>
## La versión fija y la distribución de la versión candidata con CLI para diagnosticar el marco de puntuación

Take/Comp § 8 de la herencia `fit` Se utilizó la ceremonia y se añadió una entrada atribuida a 3 Tick con 100 cajas. Al almacenar el centro 1 Tick en una zona de número completo [33, 67) ambos CLI reportaron la zona ideal original [100/3, 200/3) y se refería a la Región de salida. El código de fin es compatible, el código de fin es 1 y el ZIP después del examen es compatible con el byte. Windows 19bf89b, con el uso de npm y wheel.`tools/check_installed_sdk_clis.mjs` Se ha terminado. Los certificados están sujetos a OSTFP 1.4.0 y candidato 2.0.0. En el caso de los candidatos, la diagnosis MIDI Take Group se compone con un solo Score y un paquete.

<a id="audio-take-group-cliを隔離配布で検証"></a>
## Audio Take Group CLI se verifica en distribución aislada

En Windows se construyeron en línea 19bf89b a partir de npm y wheel para introducir la separación. Se han superado los exámenes de TypeScript 14 y Python 12, que incluyen diagnóstico fijo y candidato y el éxito del candidato, código final y retención de entrada. Los resultados locales están en artifacts/audio-take-cli-ad89dd05. La versión y el diagnóstico de la SDK se han añadido a los niveles de respuesta verificados. A continuación, verifique la coherencia de los dos idiomas de diagnóstico de crop, incluyendo el marco de puntuación en la salida JSON de Validator.

<a id="候補ostfpのaudio-take-group-cli自動判別を検証"></a>
## Auditoría de identificación automática de Audio Take Group CLI de OSTFP

En la versión fija y candidata, ambos CLI detectaron la automatización de la Región controlada y se unieron a la diagnosis con SDK. Los candidatos normales tienen el código final 0, los candidatos que no están de acuerdo son 1 y el ZIP de entrada también se mantiene. El test de Windows 14 y el test de Python 12 se han realizado. A continuación, la revisión de la distribución aislada incluida en este caso.

<a id="audio-take-group診断をvalidator-cliから取得"></a>
## Obtener el diagnóstico de Audio Take Group de Validator CLI

A los dos idiomas se añade --audio-take-groups --auto. En la entrada de prueba fija 5.4, el diagnóstico y la posición del objeto de la opción de almacenamiento coinciden con la salida SDK y se convierte en el código final 1. Se realizó el test de TipScript 14 y Python 12 en Windows. A continuación, se verifica la determinación automática en el candidato OSTFP y la distribución de CLI nuevo.

<a id="comp選択render退役を隔離配布で検証"></a>
## Comp Seleccion/Render Descarga de la distribución por separado

En la limpia ed3e261, reconstruyó y implementó los paquetes y ruedas de npm offline, y realizó el test de TypeScript 14 y Python 12, incluyendo la prueba previa de selección comp, almacenamiento y renovación. La audiencia existente de la distribución de CLI, Audio Model, transición y sesiones también ha sido exitosa. Los registros se encuentran en el local artifacts/sdk-distribution-ByLh8l/verification.json. Normalmente en la ejecución no se pueden obtener metadatos de los setuptools existentes y se reexaminó en la ejecución aprobada.

<a id="固定54向けのcomp選択事前検査"></a>
## 5.4 Pre-examen de comp opciones fija

Desde las API públicas de ambos SDK se permitió obtener los Render de almacenamiento y el ID ZIP de entrada que afectan antes de escribir una versión fija. La ubicación de referencia en la inscripción y los resultados del examen previo coincidieron y se negó a cambiar el identificador a un ZIP diferente. En Windows se han realizado 14 pruebas y 12 pruebas de Python. A continuación, introducir el paquete de distribución en un entorno aislado y verificar la dirección de la nueva API.

<a id="固定54の保存render付きcomp選択を検証"></a>
## Verificar las opciones de Comp con Render de 5.4 fija de almacenamiento

En la OSTFP fija, se rechazó en caso de que la salida de Render de almacenamiento cambie por desactivación. En el contraste que el mismo Render se refiere a una salida mutada independiente, se desactivó la opción y se confirmó el antiguo byte de Audio Model y Render audio después de la re-codificación. El test de Windows 14 y el test de Python 12 se han realizado. A continuación, se publicará la versión fija de la prueba previa al almacenamiento y se agregará una diagnosis escrita.

<a id="固定54のaudio-modelを検証してcomp選択を保存"></a>
## Verificar el modelo de audio de 5.4 fija y guardar la opción Comp

Executar la versión fija de Validator antes y después de la redimensionada. Se confirmó que ambos SDK sólo mantenían el modelo audio de los activos y se rechazaron los activos incompatibles SHA-256 con un puntero JSON exacto. En Windows se han realizado 14 pruebas y 12 pruebas de Python. A continuación, se preparan las entradas de contraste, incluyendo la versión fija de Render de almacenamiento.

<a id="固定54のcomp選択を同じ版で保存"></a>
## Salva las opciones de Comp de 5.4 fija en la misma versión

De la API pública de TypeScript y Python se puede salvar la opción Comp existente de OSTFP 1.4.0/Core 5.4.0. Compartir la presentación de las candidaturas y el examen previo. Después de desactivar la selección, se mantienen las especificaciones Score, Audio Asset y Visit, y cuando se reelecciona el Comp original, el ZIP para el examen coincidió completamente. En Windows se han realizado 14 pruebas y 12 pruebas de Python. A continuación, vamos a considerar las condiciones de almacenamiento con la versión fija de Audio Model.

<a id="固定54の管理対象region診断を検証"></a>
## 5.4 Control de la Diagnóstico Regional.

OSTFP 1.4.0/Core 5.4.0 en la entrada de ensayo se confirmó que Take y la salida Comp establecieron una línea automática separada y se informó de ambas posiciones. Los trabajos originales de ZIP y Production se mantienen y no se diagnosticaron contratos sin la línea. El test de Windows 14 y el test de Python 12 se han realizado. A continuación, verifique el rango de compartir con los candidatos para que se pueda salvar las opciones de comp existentes de 5.4 fija.

<a id="管理対象regionの自動化を保存前に検出"></a>
## Detectar antes de guardar la automatización de la Región controlada

Añadió la diagnosis automática de la Región controlada al Validator de Audio Take Group, así como la prueba previa de la almacenamiento de comp para que el Pointer JSON de la línea controlada se devuelve. Las entradas se pueden leer y mantener. En Windows, se han realizado 50 pruebas de Edición y herramientas de byte y 12 pruebas de herramientas de Python. A continuación, se verifica el mismo diagnóstico también en el caso fijo 5.4.

<a id="複数render退役後のvisitと素材束縛を検証"></a>
## Verificar la vinculación de visitas y activos después de renunciar a varios Render

Si los dos Render cubren la totalidad de la salida de un Comp, los dos se desactivan al mismo tiempo y se selecciona el Comp de Visit, el bit completo del antiguo activo y el activo Render, y la historia del ZIP. Se rechazó la solicitud por falta de identificación. La automatización de la Región administrada utilizada en los ensayos existentes se ha modificado a la automatización de los canales válidos, ya que se ha rechazado el examen de reproducción de Visit. El test de Windows 14 y el test de Python 12 se han realizado. A continuación, el examen previo a la inscripción también diagnostica la incoherencia automática de la Región objeto de gestión.

<a id="複数出力の退役条件と自動化の保持を検証"></a>
## Verificar las condiciones de retirada de múltiples fuentes y mantener la automatización.

La comisión de múltiples fuentes, que sólo se retiró una parte, confirmó en ambos los SDK que el ZIP objeto se negaba a almacenarse con razón. En el momento de la renuncia, la automatización de los canales independientes coincidió también después de la reincorporación. En Windows, los exámenes de TypeScript 14 y Python 12 han pasado, así como las referencias de las 19 categorías y 89 fichas fixas en el registro correspondiente. A continuación, se confirma la vinculación de Visit y activos independientes en el caso de que todos los ingresos múltiples se desactivaron.

<a id="comp管理下の保存renderを退役"></a>
## Descargar el Render de almacenamiento bajo control de Comp

Si después de la transición no hay ruta de selección y se puede dirigir a la salida total del mismo Comp, el Comp y la Región de salida serán eliminados del documento actual. Ambos los SDK confirmaron el rechazo de reelección después de la renuncia y la conservación completa del ZIP anterior. En Windows se han realizado 14 pruebas y 12 pruebas de Python. A continuación, si sólo una parte de la salida múltiple se desplaza y se verifica el mantenimiento de la automatización independiente.

<a id="保存renderを素材と元zipを保持して退役"></a>
## Salva Render y mantenga el antiguo ZIP.

Eliminar el Render que se ha explicado en el momento de la conversión de Comp de la colección actual y almacenar el ZIP del candidato original en el formato histórico existente. Sólo se aplica a las fuentes de salida fuera del control de comp. En ambos SDK, el ZIP original y el activo de voz se han comprometido a rechazar el bito completo y la salida administrada. Se han realizado 14 pruebas y 12 pruebas de Python para Windows. A continuación, se diseña la salida alternativa o desactivación si se refiere a la potencia de com actual.

<a id="comp選択の影響を保存前に取得"></a>
## Obtener el impacto de la elección de Comp antes de guardar

Se añadió un API de ensayo dedicado a la lectura en ambos SDK. Devolver el identificador ZIP objeto y la ubicación de referencia Render/Región relacionada con los cambios. El proceso de conservación utiliza la misma sentencia. En Windows se han realizado 14 pruebas y 12 pruebas de Python. A continuación, desactivar de manera explícita el Render afectado y establecer un contrato de edición para mantener el activo.

<a id="comp選択の変更が影響するrender参照を特定"></a>
## Identificar las referencias de rendimiento que afectan a los cambios en la elección de Comp

La salida de Render de almacenamiento se ha fijado y se ha añadido un contraste que solo cambia el mute de la Región de entrada. Se rechaza el almacenamiento de TypeScript y Python, y devolve los elementos de los objetos cubiertos AudioRegionIds en JSON Pointer. En el caso de que solo la salida cambie, se muestran los outputAudioRegionIds. En Windows se han realizado 14 pruebas y 12 pruebas de Python. A continuación, vamos a considerar el contrato de editar que ha mantenido el Render almacenado y el activo.

<a id="pythonでcomp選択と保存renderの依存を検証"></a>
## Seleccionando y guardando en Python la dependencia de Render.

Con el cambio de activación del Comp existente, se rechazó la inscripción en caso de cambios en el mute de la Región de salida de Render de almacenamiento. En el contraste que indica la Región de salida independiente, el Audi Model y el Render sonido después de la recopilación coincidieron con el antiguo byte. Se han realizado 12 pruebas de herramientas de Python en Windows. A continuación, verifique si solo hay cambios en la parte de entrada del Render de almacenamiento.

<a id="audio-comp選択と保存renderの依存を照合"></a>
## Audio Comp selecciona y conservar la dependencia de Render

En ambos SDK, la Región que cambia el mute se niega a escribir si se utiliza para la entrada o la salida del Render de almacenamiento. En TypeScript se ha confirmado el rechazo de Render relacionado y la conservación de Render independiente. En Windows se han realizado 14 pruebas y 12 pruebas de Python. En Python, los ensayos de confrontación y la reproducción de Render asociados que utilizan un Render no vacío continúan.

<a id="素材のみを記述するaudio-modelでcomp選択を保存"></a>
## Salva la opción Comp en Audio Model para describir sólo el activo

El candidato examinó y mantuvo la declaración de activos del Audi Model en el OSTFP, cambiando entre dos compes y re-leadando. Sólo el Visit que heredó el estándar cambió, y el ZIP de salida coincidió completamente con las expectativas. En Windows se han realizado 14 pruebas y 12 pruebas de Python. Los cambios en el modelo de audio con Render siguen siendo revisados. A continuación, examinar el alcance de aplicación del Render de almacenamiento y la determinación del Render antiguo por cambios de elección.

<a id="複数audio-comp間の切替と有限visitを検証"></a>
## Intercambio entre varios Audio Comp y verificación de Visit limitado

Cambió la elección entre los dos Comps almacenados que se refieren al activo del mismo candidato OSTFP. Después de la re-codificación, solo el Visit que heredó el estándar se cambió a una nueva opción y se mantuvieron las especificaciones no sonoras y las especificaciones expresas del Comp original. Se cumplió completamente con el ZIP de las expectativas, incluidas la mitad de salida y el Manifest recualificado. En Windows se utilizan 14 tipes y 12 Python. A continuación, verifique la dependencia de Render y el tratamiento de frescura si cambió la opción de almacenamiento en un paquete que incluye Audio Model.

<a id="候補ostfpの保存済みaudio-comp選択を更新"></a>
## Actualiza la opción de audio comp almacenada de los candidatos OSTFP

Añadió API de selección y desinstalación de comp almacenado en TypeScript y Python. Verificar el identificador de ZIP original, actualizar la selección de Production y el mute de salida simultáneamente para recuchar el hash de Manifest. Se han realizado 12 pruebas de tipografía y foco en Windows y 12 pruebas de herramientas de Python. A continuación, verifique la combinación de intercambios entre varios Comp y los especificados limitados independientes Visit. La generación de Render para la recuperación y el recuento de los documentos dependientes no se han realizado.

<a id="製品非依存の公開契約と対応台帳"></a>
## Contrato público de productos no dependientes y registro de respuesta.

Buscamos los SDK, especificaciones, pruebas y muestras actuales para comprobar que la definición de API específica del producto no está disponible en el código actual. Eliminó las descripciones de prueba de las unidades de producto de STATUS.json y unificó el nombre de operación de tablas y muestras de SDK. Los avances pasados, el historial de cambios y los documentos fiables 5.4 se mantienen como historial. No se realizó el examen de ejecución de SDK y se verificó la descarga y la diferencia de JSON. Siguiente es el API común para salvar la opción Audio Comp del candidato OSTFP.

<a id="audio-compの保存選択とミュートの不一致を特定"></a>
## Identificar las opciones de almacenamiento de Audio Comp y la incompatibilidad entre los mutios

El candidato que desactivó la elección de Audio Comp, permitió que el mute de la Región fuera indicado si solo los mute de la Región de salida no estaban conformes. En Windows, TypeScript y Python detectaron una incompatibilidad y aceptaron la contradición que estableció simultáneamente ActiveCompId y mute. También se realizó el examen de fronteras de marco en el test compartido. La API SDK que escribe la opción de comp audio sigue.

<a id="候補audio-comp出力の1フレーム超過を検出"></a>
## Detectar más de un marco de la salida del candidato Audio Comp

Después de la división de notas de los candidatos, sólo aumentó el código FrameCount en la Región de salida de Audio Comp salvado y actualizó el hash Manifest de Production. Los SDK de ambos sistemas de Windows reportaron el activo regional-frame-window-outside que se refiere al sourceFrameCount y logró obtener el activo original y el activo Render en total bite. Se han realizado 12 pruebas de foco de TypeScript y los pruebas de herramientas de Python. La reproducción y la reproducción de la versión sonora no están sujetos a este tema.

<a id="候補ostfpのaudio-takescomps検査api"></a>
## Candidato OSTFP Audio Takes/Comps Tester API

El diagnóstico de la misma selección y crop que el 5.4 está disponible para los candidatos Reader. Se han realizado 12 pruebas de foco de tipografía de Windows y 12 pruebas de herramientas Python. Después de la división de notas, se mantiene el trabajo completo de la diagnóstico de Audio Takes/Comps y el antiguo Render de activo y almacenamiento. La prueba de la edición y la exactitud del cadro de audio Take sigue.

<a id="audio-modelの適合性台帳から配布試験とサンプルを参照"></a>
## Véase el examen de distribución y los muestras del libro de la compatibilidad de Audio Model.

En el registro de Audio Model se añadieron los exámenes de fuente, las auditorias de distribución aislada, la verificación independiente de las pruebas y las referencias de los casos de uso. El control de Windows ha logrado. Los trabajos nativos de CI 46268141732 han logrado éxito en ambos sistemas operativos, y los trabajos distribuidos se están llevando a cabo en el momento de la confirmación. La siguiente verificación sonora incluye el límite de marco después de la edición de Takes/Comps, la frescura de Render almacenado y la conservación del activo original.

<a id="候補audio-modelの診断サンプルを追加"></a>
## Añadir una muestra de diagnóstico del candidato Audio Model

Añadió ejemplos de la lectura de la ubicación de diagnóstico y Render de reserva de los documentos de producción en las API de CLI y TypeScript y Python. En Windows, el código de escritura de ambos idiomas se ejecutó contra un candidato normal. El orden de diagnóstico de la máscara y la ventana desaparecidas se confirmó en un examen de sistema anormal existente.

<a id="audio-modelの配布cli検証を成果物に保存"></a>
## Conserva la verificación CLI de Audio Model en los resultados.

Los registros que han confirmado la conservación y el mantenimiento original de los diagnósticos STFT y dependencia Render de ambos CLI en la distribución aislada, incluir en los resultados informativos y CI con SHA-256 y BIT. Confirmó la salida de log en el examen de fuente de Windows. La verificación independiente aceptó los informes de prueba correctos y rechazó la falta de registro de éxito y el cambio en el contenido del log. No se ha confirmado la nueva distribución de ICI.

<a id="stftのマスク窓素材を独立に診断"></a>
## Diagnóstico independiente de las mascaras y ventanas de STFT

Si la estructura de la expresión es activa, el API de diagnóstico examinará cada una de las máscaras y ventanas de la misma expresión. Con un candidato que tiene un bit de activo y no tiene ninguna vinculación, Windows TypeScript y Python CLI devolvió dos diagnósticos por orden y conservó la dependencia Render por el motivo del primer diagnóstico. El código final 1 y la entrada se han mantenido completamente.

<a id="不正なstft素材idにも参照位置を付ける"></a>
## También se puede utilizar el STFT asset ID.

Verificar la identidad de activos de la máscara y la ventana con las reglas de identificación existentes y, en caso de fracaso, conectar la ubicación al campo correspondiente. En Windows, ambos SDK han devuelto el mismo diagnóstico a un ID de ventana falso. La prueba de distribución aislada de la identificación de formato CLI y los activos de ventanas cortas recientemente se realizó con éxito en CI 46267371324 y Ubuntu macOS.

<a id="stft窓idの宣言欠落と素材未束縛の診断を区別"></a>
## Diferencia entre la falta de identificación de ventana STFT y el diagnóstico del activo no vinculado

Si la ventana es un aset, WindowsAssetId es obligatorio y si se incluye una ventana, el contrato existente será descuidado. En Windows, el esquema candidato y ambos SDK rechazaron la falta de ID y SDK devolvió SDK.INVALID_MANIFEST a stft/windowAssetId. Si no hay un ID y no hay un vínculo de activo, se mantiene el contraste para devolver SDK.UNRESOLVED_RESOURCE. No se ha confirmado la separación de los datos.

<a id="配布audio-model-validatorの形式判別を検査"></a>
## Examinar la identificación de formato de Audio Model Validator

En el examen de CLI de npm y rueda de izolación, los candidatos devuelven su escope cada 5.4 y el proyecto Manifest se evalúa por rechazar con la detección de formato. En el CLI de la fuente de Windows, los tres casos coincidieron con JSON y el código final de ambos idiomas. No se ha confirmado el proceso de distribución.

<a id="validator-cliでaudio-modelの診断と保留renderを取得"></a>
## Con Validator CLI se obtiene el diagnóstico y la reserva de Render de Audio Model

Añadió el TypeScript y el CLI de Python --audio-model --auto. En Windows se ha comprobado un candidato fijo 5.4 y el caso normal de los candidatos, y la longitud de los activos de ventana es falso. En casos irregulares, el código de diagnóstico, retención y rendimiento 1 coincidió y se mantuvo el ZIP de entrada. Se agregó a los ensayos de foco utilizados en el CI de distribución de aislamiento.

<a id="候補audio-modelの診断apiとstft素材の位置"></a>
## La ubicación de la API y el activo STFT para el diagnóstico del candidato Audio Model

Añadió a TypeScript y Python un API de prueba de audio modelo para el OSTFP candidato. La longitud, la limitación y el fracaso de los activos STFT se han relacionado con la posición del campo de referencia. En Windows, ambos SDK diferenciaron el asetId de la máscara y el stft/windowAssetId de la ventana y devolvió la misma posición en el documento de producción en comparación con los valores de falta, longitud y no limitado. No se confirmó el resultado de la distribución.

<a id="候補stftの窓係数とマスク係数の範囲を区別"></a>
## Diferencia entre el factor de ventanas y el factor de máscara.

Se añadió un contraste de activo de acuerdo con el Render pin. TipoScript y Python de Windows aceptaron un factor de ventana limitado con un número negativo y más de uno, y rechazaron el número ininterrumpido de NaN y positivo con SDK.INVALID_MANIFEST. TypeScript incluye la totalidad de los activos de la ventana. En la lista de candidatos se explican las diferencias entre la limitación de los factores de ventanas y el alcance de la máscara. No se ha confirmado la separación de los datos.

<a id="audio-modelの同梱先production版を生成スキーマで明示"></a>
## La versión original de Audio Model se muestra en el esquema de producción.

Se actualizó la mención a Production 0.5.0 en la descripción generada de Audio Model: el inventario indica 0.8.0-draft.1 para el borrador y 0.8.0 para el candidato. Audio Model conserva su versión 1.0.0 y sus restricciones estructurales. El inventario de herencia registra el cambio y la comprobación del directorio público verifica la versión candidata. En Windows pasaron las pruebas del inventario de borrador, de conformidad TypeScript y de compilación de 15 esquemas candidatos.

<a id="候補の共通識別定義をソースと照合"></a>
## Identificar a los candidatos con la fuente.

Si bien se actualiza correctamente el catálogo de los plazos públicos, el esquema que ha cambiado la definición de SHA-256 en 32 dígitos se niega a la vez con el check-out. En Windows se ha comprobado este contraste y el examen de adecuación de la candidata para TipScript. Además, con la distribución aislada de Ubuntu y macOS de CI 46266033302, los registros de evidencia de ambos SDK de la ruta preparada CLI pasaron.

<a id="候補の識別情報スキーマから草案証拠のルートを除外"></a>
## Excepción de las rutas de la evidencia del proyecto del esquema de información de identificación del candidato

El candidato evidence.schema.json mantiene una definición común de la identificación del identificador y el empleo y no acepta los documentos de prueba del proyecto en la ruta. La base es que las referencias actuales de los candidatos están limitadas a piezas y los documentos de prueba de los candidatos deben seguir el package-evidence.schema.json. Se conservan los fragmentos de la propuesta y las versiones documentales de SDK. En Windows, se han realizado 15 plazos de programación y el examen de candidaturas para ambos SDK. Los informes de distribución antiguos también han sido verificados independientemente.

<a id="候補の公開スキーマ対応表を配布目録と照合"></a>
## La lista de los candidatos se distribuye con el listado.

Los 10 esquemas de los candidatos que se publicaron han incluido el Audi Model, el historial de transición y la definición adicional de la información de identificación. Explicar las diferencias entre la definición auxiliar y el papel de los documentos de Manifest, y verificar que los archivos publicados en la tabla correspondiente coinciden plenamente con el catálogo en el control de la complejidad. Se ha logrado compilar 15 esquemas que se incluyen en las pruebas de registros y la planificación pública en Windows.

<a id="配布報告で準備済み経路cliの個別証拠を照合"></a>
## El informe de distribución está preparado para la prueba individual del CLI.

El npm y la rueda de aislamiento han añadido marcadores de éxito a cada prueba CLI. Se verifican dos casos, tanto en la generación de informes como en la verificación independiente. Se confirmó la revisión de los informes antiguos en Windows y la aceptación de ambos informes de prueba, y el rechazo de los informes de prueba sin Python. La nueva distribución de separación está esperando.

<a id="配布validatorの不正な準備済みセッション拒否を試験"></a>
## Distribución de Validator para la prueba de rechazo de sesión preparada ilegalmente

Sólo cambió el jefe de puntuación dentro de los snapshots y añadió a los candidatos que actualizaron el documento SHA-256 del Manifest al examen CLI de distribución aislada. Con el CLI de la fuente de Windows, se confirmó la conservación completa del mismo SDK.STALE_ARTIFACT, código final 1, ZIP de entrada. Los resultados de la distribución de la separación están esperando.

<a id="validator-cliから準備済み経路を取得"></a>
## Obtenga el camino preparado de Validator CLI

Añadió el Auto en el Validator de TypeScript y Python -prepared-session-route. En Windows, el código de final y JSON, con una candidatura normal, sin sesión y una snapshots ilegales, coincidieron en ambos CLI. Se añadió el caso de recepción al examen CLI de npm.

<a id="3環境の準備済み経路の配布証拠をsdk対応表へ反映"></a>
## 3 Proyectos de distribución de los caminos preparados del medio ambiente en la tabla de respuesta SDK

En el CI 46264950631 de 8981e2c, Ubuntu y macOS pasaron la distribución aislada y el trabajo candidato nativo. La ruta preparada es coherente, fija 0.7 proyección y C++ comienzo incluye Visit y la salida de toda la ruta. Los resultados de las pruebas públicas de ambos sistemas operativos son 15311483340 y 15311334403. El informe de distribución aislada de Windows y los trabajos de ambos sistemas operativos se reflejan en SCOPE.json.

<a id="windowsの隔離npmwheelで準備済み経路を確認"></a>
## Verificar la ruta preparada con el npm y la rueda de izolación de Windows

Instalar aisladamente la rueda npm creada en Windows de 8981e2c limpio y la audiencia de distribución sdk-distribution-hJZsOw pasó. La ruta preparada es coherente, no hay ruta de candidato después de la proyección 0.7 fija, confirmó la regeneración de la CLI y el viaje de candidato y la colocación pública. En la verificación independiente, los informes actuales y los comités de fuentes y los identificadores de los resultados coincidieron. CI 46264950631 también pasa el trabajo nativo de Ubuntu y macOS.

<a id="準備済み経路apiを配布適合試験に追加"></a>
## Añade API de ruta preparada para la distribución del examen adecuado

La verificación del esquema de candidatos que utilizan las auditorias de distribución se añadió a la verificación de la conformidad de los caminos preparados de TypeScript y Python y la verificación de que no hay caminos candidatos después de la proyección clara en 0.7. En Windows, la fórmula de verificación del candidato que utilizó la fuente de SDK y AJV 8.17.1 pasó y compiló 15 esquemas. El nuevo examen en el npm y la rueda de izolación está esperando por CI.

<a id="typescriptpythonの準備済み経路全体をsdk間で照合"></a>
## Conexión de la ruta completa de TypeScript y Python entre SDK.

Además del inicio de los candidatos comparados Visit y la anexión, todos los intervalos Visit y las configuraciones parciales también se compararon en JSON y se confirmó la coherencia en Windows. A pesar de que el valor de retorno de Python se editó en el lado de la llamada, el siguiente resultado de la obtención permaneció en el camino original. También se añadió la misma comparación.

<a id="typescriptpythonの準備済み経路api"></a>
## Tipo de ruta para Python.

Mantenga la etiqueta de inicio del plan ID, visitor ID de los snapshots verificados al momento de la descarga y devuelve el recorrido de puntuación existente al momento de la llamada. Construyó TypeScript en Windows y confirmó el valor de regreso sin sesión con ambos SDK comienzos, unidad de ruta y un anexo 1. No se ha confirmado el CI.

<a id="分散セッションがない候補でもscore経路を保持"></a>
## No hay sesión distribuida, aunque los candidatos mantengan el recorrido de puntuación.

Añadió candidatos sin sesión con el mismo puntuación al examen compartido. El C++ de Windows regresó sin recorrido preparado y el resumen de puntuación coincidió con la sesión en su totalidad. TypeScript y Python también confirmaron la coherencia de los caminos limitados que se obtienen de Score. Rust y OS no están confirmados.

<a id="cの準備済みセッション経路で全visit区間とパート設定を照合"></a>
## En C++, el itinerario de sesión está preparado para conectar todas las zonas Visit y las configuraciones parciales.

La salida de ruta de CLI incluye la configuración parcial y total del Plan de Performances Limitado. En Windows, todos los candidatos sin compreso, depósito de deflación y listas sin clasificación coinciden con el resumen de los resultados, y la ruta JSON antes de la restauración también coincide completamente. En el mismo caso, se realiza la misma comparación.

<a id="cで検証済み分散セッションのvisit経路を取得"></a>
## Obtener el itinerario Visit de sesiones distribuidas verificadas en C++

De la sesión verificada de los candidatos de OSTFP, se añadió un API que devuelve la anexión del Plan de Desarrollo Limitado y el inicio de Visit. La zona es común con el resumen de puntuaciones existente. No obstante, en Windows no se ha registrado ninguna lista, y se ha confirmado que el Visit, que se encuentra en la orden inversa, se convertirá en orden ordinario y se convertirá en la adición inicial 1. El CLI también revisará las versiones de almacenamiento de la ruta preparada.

<a id="準備済みセッションの空の名簿と権限担当者の欠落を拒否"></a>
## Rejeita la lista vacía de las sesiones preparadas y la ausencia de autorizados.

Se admitió la ignorancia de la lista y, si se descría, se describió en el proyecto de transición los contratos de candidatos existentes, incluidos los competentes no vacíos. En Windows se ha confirmado el rechazo de ambos contrastes en TypeScript, Python y C++. Rust y OS no están confirmados.

<a id="参加者名簿を省略した準備済みセッションも受理"></a>
## Se han perdido las listas de participantes y se han preparado para la sesión.

Se añadió a los exámenes compartidos candidatos, excepto los participantes individuales. En Windows se aceptan TipScript, Python y C++, y en Rust se verifica que la ruta Visit es la misma que el candidato con una lista expresa. El CI 46263894337 que añadió una contraseña de rechazo en forma cerrada logró un éxito en el trabajo nativo de Ubuntu y macOS.

<a id="pythonで共有の準備済み分散セッションを検証"></a>
## Verificar las sesiones distribuidas preparadas para compartir en Python

En Windows se confirmó la descarga de los candidatos normales y el rechazo de 5 casos. Los objetos incluyen los campos adicionales a la dirección de puntuación, Visit, Responsable Track, snapshots y información de identificación de puntuación. La misma prueba de Ubuntu y MacOS se añadió a CI. La modificación inmediata de CI 46263894337 está en marcha en el momento de la confirmación.

<a id="crustの準備済みセッション検証を候補スキーマの閉じた形に合わせた"></a>
## C++ y Rust se han preparado para la verificación de sesiones en forma cerrada del esquema de candidatos.

Se añadió un examen que no permitió los campos adicionales a la sesión-snapshot y la identidad de puntuación del candidato. En Windows, C++ y TypeScript aceptaron candidatos normales y rechazaron la contradición que añadió campos desconocidos a cada uno de los niveles. Rust y OS no están confirmados.

<a id="cで分散セッションの参加者と担当trackを検査"></a>
## En C++, los participantes de la sesión distribuida y los responsables de su seguimiento son examinados.

Verificar la identidad y el tipo de participante de los candidatos preparados, la pertenencia de los responsables, la presencia y la repetición del responsable Track. En Windows, C++ y TypeScript aceptaron los candidatos normales y rechazaron la asignación a Track no existente. Los exámenes adicionales de Rust y OS CI no se confirmaron. El evento está fuera de este objeto.

<a id="cで準備済みセッションのvisit参照を照合"></a>
## En C++ se prepara para la sesión de visita.

Utilice el Plan de Performances Limitado para comprobar la pertenencia de Visit que se especificó en la sesión. Se aceptó un candidato normal en Windows y rechazó el candidato que se sustituyó por un Visit desconocido, manteniendo la integración de Score y Manifest. TipScript también rechazó el mismo candidato. Los exámenes adicionales de Rust y OS CI no se confirmaron. A continuación, los participantes y los responsables de la pista.

<a id="cで準備済み分散セッションのscore参照を照合"></a>
## En C++ se prepara para la sesión distribuida.

La SHA-256 de Prepared Distributed Session 0.1.0 es compatible con la longitud de la versión, estado y documento y el código de identificación modificado. A pesar de aceptar los candidatos normales en Windows y redimensionar el hash de documentos de Manifest, el jefe de Score rechazó los candidatos diferentes. TipScript también rechazó la misma controversia. Rust y OS no están confirmados. El C++ y el C++ son los trabajos que se realizan posteriormente.

<a id="sdkの素材解決契約をapiリファレンスに反映"></a>
## El acuerdo de solución de activos de SDK se refleja en la referencia API

El factor DSP, por ejemplo, se añadió a la referencia de API una referencia de documentos por los tres elementos de la obtención de miembros de ZIP y Manifest. La contraseña compartida sin vinculación explícita pasó a través de los empleos nativos de Ubuntu y macOS de CI 46263123489. El CI 46263297835 está en funcionamiento al momento de la confirmación.

<a id="dsp素材が別素材に誤って束縛された候補を拒否"></a>
## DSP se niega a un candidato que se vincula erróneamente a otro activo

Añadió un activo con otro SHA-256 de la misma longitud y el tipo de medios, y solo cambió el vínculo. TipoScript y Python de Windows fueron las descargas candidatas, y C++ devolvió SDK.INVALID_MANIFEST con la obtención de los activos después de pasar por el referente Score. Rust y OS no están confirmados.

<a id="素材の直接取得と文書参照の違いを規格草案に反映"></a>
## La diferencia entre la adquisición directa de los activos y la referencia de los documentos se refleja en el proyecto de normas.

En la sección de vinculación de los activos del proyecto de transición, se describió el factor de DSP Portable y el contrato de resolución de referencia en caso de no vinculación. No hay cambios en los esquemas o en el comportamiento SDK. El trabajo nativo de Ubuntu y macOS de CI 46263010073 ha sido exitoso, y ha confirmado que Python ha obtenido un factor, una discrepancia de longitud y una versión de C++ Deflate. Los exámenes de OS sin vinculación explícita se confirman en CI 46263123489.

<a id="zip内に存在する素材の暗黙解決を検査"></a>
## Examinar la solución secreta de los activos que existen dentro de ZIP

Mantenió el activo, la declaración y el hash del factor DSP y añadió una contraseña compartida, excepto las limitaciones expresas de Manifest. En Windows, TypeScript y Python abrieron el paquete y leyeron directamente el activo, pero rechazaron la solución de las referencias a los documentos. La adquisición de los activos declarados en C++ ha sido devuelta a SDK.ASSET_NOT_FOUND. Rust y otros exámenes adicionales de OS están esperando CI.

<a id="pythonでも共有候補のdsp素材を照合"></a>
## En Python, los activos de DSP pueden ser compartidos.

En Windows, Python SDK obtuvo un factor de 8 bits de la vinculación del candidato compartido y rechazó a los candidatos con diferentes longitudes del lado del documento en SDK.INVALID_MANIFEST. La misma prueba se añadió a la CI de Ubuntu y MacOS. En el caso de la descarga C++ de Windows, la versión de almacenamiento de deflación también coincidió con el factor SHA-256 .

<a id="portable-dsp素材のos別検証とdeflate版の照合"></a>
## La verificación por separado del sistema operativo de los activos Portable DSP y la versión Deflate.

En CI 46262537957, todos los trabajos de candidatura y distribución de Ubuntu y macOS fueron exitosos. En CI 46262741994 los trabajos nativos de ambos sistemas operativos coincidieron con el digesto de activos de C++ y el bito completo de activos de Rust. Además, se aplicó el mismo examen C++ a la versión de almacenamiento deflaté existente. No se ha confirmado el resultado de la versión de Deflate.

<a id="dsp素材宣言の長さ不一致を照合"></a>
## DSP activo Declaración de longitud de desacuerdo.

Sólo cambió la longitud del activo de factor en el documento DSP y recuentó el documento SHA-256 de Manifest. En Windows, el candidato de TypeScript Reader rechazó. El documento de referencia de C++ fue rechazado por SDK.INVALID_MANIFEST en el momento de la adquisición del activo declarado. Rust y otros operativos se verifican en CI.

<a id="候補portable-dspの宣言素材をsdk間で照合"></a>
## Candidato DSP portátil declaración de activos entre SDK

Se añadió un activo de 8 bytes y una vinculación clara a los candidatos compartidos. En Windows TypeScript, los bajos de activos antes de la transición coincidieron y SHA-256 que se obtuvo verificando la declaración de activos y la vinculación del lado del documento en el ejemplo de C++ coincidió con las expectativas. En el examen de Rust se añadió un balance de trabajo completo. El anterior CI 46262537957 está en marcha en el momento de la confirmación. La interpretación y la ejecución de los gráficos DSP están fuera del objeto de esta verificación.

<a id="候補ostfpのportable-dsp本文版を照合"></a>
## La versión portátil del DSP de la OSTFP.

Se ha añadido un documento DSP portátil con referencia Production a los candidatos compartidos. En contrapartida, sólo la versión de este artículo fue devuelta a la versión anterior y el documento de Manifest SHA-256 fue recualificado. En Windows, TypeScript y C++ aceptaron los candidatos normales y la versión de este texto rechazó los candidatos que no coincidieron con SDK.INVALID_MANIFEST. Rust y OS no están confirmados. A continuación, verás el alcance de respuesta de la descarga, incluido el gráfico DSP y el activo del candidato.

<a id="候補ostfpのproduction依存の対照試験"></a>
## Examen de Contratación de Dependencia de Producción de la OSTFP

Sólo cambió Production SHA-256 de Expression y añadió un contraste re-calculado de los hashes de Expression de Manifest. A excepción de los documentos Package Evidence, los Evidence derivados se separaron por inconsistentes. En Windows, los candidatos de Tipecritic Reader y C++ en el pacto de documentos rechazaron tanto la antigua modificación de puntuación como la desacuerda de la dependencia de producción en SDK.INVALID_MANIFEST. Rust y otros operativos se verifican en CI. A continuación, se añade una contraseña de DSP portátil.

<a id="候補ostfpのc同梱文書照合"></a>
## C++ de la OSTFP con el documento de presentación.

La API de verificación expresa de C++ combina las versiones de la Sesión de Producción, la Expresión Musical y el DSP Portable de los candidatos de OSTFP y las referencias de puntuación, así como la dependencia de Producción declarada. A pesar de aceptar el caso normal de la generación de TypeScript en Windows y actualizar el hash de Manifest, la modificación de referencia de Expresión rechazó el caso antiguo. No se ha confirmado la diferencia entre el CI y el DSP portátil de Ubuntu y MacOS. A continuación, se añade la contradicción de la dependencia de producción y la contradicción de DSP portátil al examen compartido.

<a id="製品非依存の方針を開始手順と適合試験に反映"></a>
## La política de no dependencia del producto se refleja en el procedimiento de inicio y la prueba de adecuación

Se ha confirmado que el SDK, estándares y muestras de CI actuales no tienen una puerta pública o un recorrido de integración exclusivo de Studio. El proceso de inicio y el plan de desarrollo se unieron a las políticas comunes de API para ampliar los nombres de prueba de los datos extendidos no transparentes. A continuación, se procederá a la verificación de referencia de los documentos C++ de la OSTFP.

<a id="cとrustの候補読込の検査境界を明確化"></a>
## Explicar los límites de prueba para la lectura de candidatos en C++ y Rust

Verificó la implementación de la lectura de C++ y distinguía entre los miembros del Manifest y los miembros del Score y los referencias de la modificación del Score de Expression y los referencias de la dependencia de Production. Rust README añadió los procedimientos para generar y colocar el ZIP compartido con los antiguos referencias de modificación. Sólo los cambios en los documentos, no se realizan exámenes adicionales.

<a id="sdk間の候補ostfp試験に古いexpression改訂参照を追加"></a>
## Añade un antiguo expresión de referencia de modificación al examen OSTFP entre SDK

En el ZIP de la generación de TypeScript, sólo cambió las referencias de modificación de puntuación de la expresión y actualizó el documento SHA-256 de Manifest. Tipo de escritorio se ha rechazado en SDK.INVALID_MANIFEST. En Rust, después de pasar a la unión de miembros del mismo ZIP, se añadió un examen que se rechazó con la API de unión de compañeros. La generación de Windows, el lanzamiento de TypeScript y la prueba Rust han sido exitosos. Rust está esperando.

<a id="別sdk生成の候補にproductionとexpressionの依存を追加"></a>
## Añade la dependencia de Production y Expression a los candidatos de SDK generados

Se añadió Production y Expression a los OSTFP de la lista de candidatos común creados con TypeScript, y se vinculó con el ID de documento de Score y el ID de modificación de Production SHA-256 de Expression. En Windows se ha logrado crear proyectos y candidaturas y la re-lead de TypeScript. Rust añadió al examen de interoperabilidad los dos roles y el examen del candidato pin. Rust se verifica en CI.

<a id="rust候補expressionのscore識別子を対照"></a>
## Rust se enfrenta al identificador de puntuación de la expresión

Se utilizó un candidato que coincidió con el hash de puntuación y la dependencia de producción, y se añadió un ejemplo de consonancia del documentId y el revisionId explicados, los cuales cambiaron cada uno. El Rust 1.85.1 de Windows ha superado el tipo de prueba y la prueba de alerta. La verificación de los contratos adicionales se realiza en el OS.

<a id="rust候補expressionの版照合がubuntuで通過"></a>
## La versión de Rust Express pasa por Ubuntu.

En CI 46261271965 el trabajo nativo de Ubuntu pasó el examen de Rust y la grabación de los candidatos de generación de TypeScript. Candidato incluye la versión de texto de Expresión, la versión de pin de puntuación, y el caso de un bits completo de la dependencia de Production. Los trabajos nativos de macOS están esperando en el momento de la grabación.

<a id="rust候補文書の版とハッシュ検査を台帳に接続"></a>
## Conecta la versión del documento de candidatura Rust y el examen de hash a la cartera

La versión de este texto de la candidata Expression, el puntezo de puntezo y la verificación de los bites completos de Production se explicaron en Rust README y se añadieron referencias a los exámenes individuales sujetos desde el registro de conformidad. Se han verificado los archivos de las 19 categorías y 89 ficheros fiables. El CI 46261271965 de c12829b está en espera al momento de la confirmación.

<a id="rustの候補expressionに対するscore版の対照を追加"></a>
## Añade una contraseña de la versión de puntuación para el candidato de Rust Expression

Además de las versiones de este artículo de la expresión candidato, el hash de puntuación es correcto, pero sólo la versión de pin de puntuación agregó una entrada de 5.4.0. El test de tipo y alerta en el conjunto de las pruebas con rustc 1.85.1 en Windows fue exitoso. El enlace y la ejecución se verifican en CI.

<a id="rust候補readerの文書版不一致の対照を追加"></a>
## Rust candidato Reader añade una contradición de discrepancias en la versión documental

A la declaración Manifest del candidato Expression 1.1.0 se añadió el caso de retorno de los exámenes internos, que solo hizo 1.0.0 la versión de este artículo, manteniendo el hash de los resultados y la producción. El examen de Rust para Windows no se realizó en esta sesión. En Ubuntu y MacOS se puede comprobar el test Cargo.

<a id="crustの候補読込を現行ci証拠へ更新"></a>
## C++ y Rust actualizan la lectura de los candidatos a la prueba CI actual

El CI nativo de Ubuntu y MacOS confirmó que se realizaron las candidaturas ZIP, SHA-256 para C++17 y Rust 1.85.1 para el ensayo único y la grabación de candidaturas de SDK separado. Actualizó las referencias de ambos idiomas de SDK/SCOPE.json a la misma b30cd83 y OS de trabajo separado. No se ha añadido el alcance de la entrega y entrega.

<a id="sdkの機械可読対応表を新しい隔離配布へ更新"></a>
## Actualizar la tabla de respuestas de lectura mecánica de SDK a una nueva distribución aislada

La prueba de distribución de Windows de SDK/SCOPE.json se ha actualizado a un formato de informe de b30cd83 limpio 1. Además de las operaciones existentes, refleja el rango de verificación de STFT, EditPlan, Render Transition Reservations y DSP Supplements. El formato actual es obligatorio y -scope, combinado con la distribución real, la fuente, el tiempo de lanzamiento y la ubicación de candidatos. La versión oficial de la declaración no se aplicó.

<a id="現行の配布ciで報告形式版を必須化"></a>
## La versión actual de la versión informativa es obligatoria.

Se ha añadido un informe de verificación independiente -require-current-report. Se ha confirmado que los resultados de almacenamiento de la versión 1 en Windows se han aceptado con el compromiso y que los informes antiguos sin campos de versión se han aceptado en verificación habitual y que los informes actuales se han rechazado en forma obligatoria. Los resultados de la modificación no se confirman.

<a id="形式版1の配布報告の拒否条件を照合"></a>
## No aceptar las condiciones de distribución de la versión 1.

En la copia de los resultados de la distribución aislada de Windows, se confirmó que las versiones de formato de informe no compatibles, la falta de log de conformidad, la declaración no ejecutada y la contradicción de las pruebas de candidato se rechazaron por diagnóstico diferente. El contrato null de los informes que no realizan el examen de candidato también se añadió a la política pública. No hay cambios en el paquete real y los resultados originales.

<a id="報告形式1のubuntumacos配布ciを確認"></a>
## Confirmar la distribución de Ubuntu y MacOS de la versión 1.

b30cd83 en CI 46260206599 ambos sistemas operativos de distribución aislada y el examen del candidato nativo pasaron. Verificó la verificación y la descarga de los resultados y escribió el ID de los resultados en el registro de estado. No se realizó la transferencia de descargas fuera de CI. Actualizado el enlace de verificación de la política pública.

<a id="形式版1の隔離配布監査と独立再照合が通過"></a>
## La versión 1 de la versión de distribución de la división y la revisión independiente pasan.

Creó npm y wheel de b30cd83 limpio en Windows, y realizó la distribución de separación, el proyecto y la reproducción de los exámenes de conformidad, los exámenes de viaje y la configuración de candidatos. El informe de la versión 1 de la sdk-distribution-DeQL93 se verificó con el comando de comisión por orden separado y se reincorporó el identificador de los catálogos, registros y archivos distribuidos. El comité CI de Ubuntu y MacOS no ha confirmado el resultado.

<a id="配布監査の候補証拠の必須項目を機械検査"></a>
## El examen de las máquinas es necesario para la audiencia de los candidatos.

En el nuevo informe de distribución se incluyó la versión formativa 1 y se solicitó una lista de esquemas, logos, catálogos públicos y catálogos de reproducción y exámenes de regreso en el momento del éxito del examen de candidato. La controversia que añadió una versión formativa a la copia de los resultados existentes de Ubuntu CI pasó y se negó a cortar los registros de los catálogos de reproducción. No se ha confirmado la distribución de separación en los nuevos generadores.

<a id="公開候補配置の再生成と版付き識別子の運用"></a>
## Reproducción de los candidatos públicos y el funcionamiento de los identificadores con edición.

El catálogo generado dos veces a partir de la fuente de f145522 para las fuentes de salida separadas fue totalmente coherente. Los 15 esquemas y los materiales normales de ambos se unieron con el mismo catálogo y árbol de trabajo. La publicación oficial de los catálogos y la conservación de los identificadores publicados se reflejaron en la política pública. No se ha realizado ninguna divulgación externa.

<a id="候補audio-modelのcommon参照を固定54に照合"></a>
## La referencia común para el modelo de audio del candidato está fijada en 5.4.

A la verificación de la colocación pública se añadió el ID de activo de la ventana STFT, la extensión STFT y el ID de objeto no resolto de EditPlan. Convertido la referencia del ID de activo de la ventana en el mismo Common Extensions, el hash de la catálogo también se negó a actualizar la contradición. El examen de adecuación para Windows ha pasado. No hay cambios en la implementación de SDK, y no se ha confirmado la distribución aislada.

<a id="候補coreの継承参照先を公開配置で照合"></a>
## El Cuerpo de la Patria se encuentra en el centro de la ciudad.

Se añadió un test que corresponde a los referencias de Musical Model, Notation, Interchange y Special Tracks de Core para un ID compatible fija 5.4. Notation se dirigió a la Interchange existente, y el hash de catálogo también confirmó que rechazó las contradiciones actualizadas en el examen de adecuación de los candidatos de Windows. No se ha confirmado la distribución.

<a id="継承スキーマの完全バイト固定を検証"></a>
## Verificar la fijación completa de los esquemas heredados

Substituyó la modificación a un vacío para el esquema común de 5.4 fija y agregó una contraseña que integró los valores JSON, el ancho del archivo y el hash de catálogo después de la actualización. La verificación de la ubicación pública de los candidatos se negó por la desacuerdo de hash con el 5.4 registro fijo. El examen de adecuación para Windows ha pasado. La separación de los datos no se ha confirmado.

<a id="候補スキーマ識別子と配置の対照を追加"></a>
## Añadir identificadores de esquema candidato y contraste de la configuración

Añadió el contraste para cambiar sólo el ID de catálogo de los esquemas Manifest y el contraste para cambiar el ID de catálogo y el hash de bit de esquemas dentro del esquema para un ajuste diferente. Reproducir la configuración pública de los candidatos en Windows y pasar el examen de conformidad del esquema de los candidatos. No se ha confirmado la separación de los datos.

<a id="候補スキーマ識別子の割当根拠を決定記録に追記"></a>
## El registro de los datos de los candidatos a la identificación del esquema.

La versión del candidato URI y el esquema heredario 5.4 que no modifica el contenido han explicado el trato de la identidad original y el mantenimiento de un bit completo. Reproducir la configuración de los candidatos en Windows y comprobar la compilación offline de 16 archivos y 15 esquemas. No se ha aprobado la publicación y el reconocimiento oficial.

<a id="移行書き出し拒否の隔離配布証拠を公開方針に反映"></a>
## La transferencia y el rechazo de la distribución de evidencias de separación reflejan la política pública

CI 46259222972 logró los cuatro puestos de trabajo de los candidatos nativos de la distribución aislada de ambos sistemas operativos. Se ha registrado como comprobado el rechazo de la publicación por la expansión de Producción desconocida y el mantenimiento de las fuentes de salida no creadas. El contraste posterior de la protección de salida existente se distingue como una prueba de Windows. En la lista de condiciones de la versión oficial se han referido mutuamente los esquemas públicos candidatos y la respuesta de la versión documental.

<a id="移行保留時の出力保護を対応表へ反映"></a>
## Protección de la salida en el momento de la transferencia.

Los resultados de ambos convertidores de Windows se reflejan en la tabla de respuesta y el cuadro de estado. Diferenciar la protección de I/O durante la transición y las pruebas de la grabación de Audio Model, y registrar la reconfiguracin sonora como no confirmada. El CI 46259222972, que incluye el rechazo de escritura previo, está en proceso de distribución aislada en el momento del registro.

<a id="移行保留時に既存の出力先も保持することを確認"></a>
## Asegúrese de mantener la salida existente en el momento de la transferencia.

En la transición de Render de almacenamiento que queda con una extensión desconocida, además de que el punto de salida no se crea, si se especifica el archivo existente, se aseguró que ambos convertidores mantendrán la columna de bajos y el ZIP de entrada. El examen de Windows fue exitoso. El anterior CI 46259222972 fue un éxito de ambos nativos de OS y la distribución se está llevando a cabo en el momento de la grabación.

<a id="状態台帳の残作業を製品非依存の条件に整理"></a>
## El trabajo de los registros de estado está organizado en condiciones no dependientes del producto.

Se ha eliminado la descripción de la incorporación a un producto específico del registro de estado actual. Manteniendo los registros de pruebas pasados y describiendo la interoperabilidad de los anfitriones independientes, la verificación del significado de los puntuaciones y la verificación de la reproducción como un trabajo residual. Examinar las diferencias entre JSON y JSON. El CI 46259222972, que incluye el rechazo por escrito en el momento de la reserva de transición, está en vigor en el momento del registro.

<a id="移行保留時のconverter出力契約を記録"></a>
## Converter en el momento de la reserva de transferencia.

El plan que se reservará con una extensión desconocida después de la designación de reedición pasó por cuatro puestos de trabajo en el CI 46258978642 de Ubuntu y macOS. Los resultados de la prueba de Windows posteriores confirmados en el Migrate-Draft y la salida estándar de JSON se reflejaron en el manual y la tabla de respuesta. No se ha confirmado la distribución de los casos adicionales de rechazo por escrito.

<a id="未知拡張が残るconverter書き出しの拒否を照合"></a>
## No se sabe cuáles son los datos de la conversión.

Si se especifica la redistribución del Render de almacenamiento y se mantiene una extensión desconocida, se confirmó que los migrantes de ambos convertidores devuelven en JSON el mismo motivo de bloqueo como el plan-migración y mantuvieron el ZIP original sin crear salida. El examen de Windows Audio Model fue exitoso. No se ha confirmado la distribución de contratos adicionales.
