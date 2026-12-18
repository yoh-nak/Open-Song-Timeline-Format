<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-034.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-034.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-034.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-034.md)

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

[Todos los registros](PROGRESS.md) · 3301–3400

<a id="2つのdawで同じostf由来のtuning設定を再検証"></a>
## Reverificar el mismo Tuning derivado de OSTF en dos DAW

REAPER y Transit guardaron y reabrieron el estado generado a partir de la misma partitura OSTF. El estado y el PCM de cada host coincidieron antes y después de reabrir, y el error entre hosts quedó dentro de la tolerancia. REAPER rechazó un estado mal formado y conservó el estado y el PCM anteriores. La matriz de aceptación conserva ambas capturas. [Procedimiento de aceptación](SDK_ADOPTION.md#save-a-score-derived-tuning-schedule)

<a id="ostfのpitch-bendからvst3-tuningを生成しdawで再読込"></a>
## Convertir Pitch Bend de OSTF a VST3 Tuning y reabrir en un DAW

Se generó un estado de referencia desde una partitura OSTF con un cambio de tempo, para enviar Tuning solo a una de dos notas superpuestas. En Transit se guardó el proyecto y se volvió a abrir en un proceso nuevo. Se comprobaron los bytes de estado, la posición de los eventos, los ID de nota y 10000 cuadros PCM. [Procedimiento de aceptación](SDK_ADOPTION.md#save-a-score-derived-tuning-schedule)

<a id="2つのdawでvst3-tuning参照経路を保存再読込"></a>
## Guardado y reapertura de la ruta VST3 Tuning de referencia en dos DAW

En Windows x64, REAPER y Transit usaron el mismo adaptador de referencia para enviar Tuning solo a la nota elegida de dos notas del mismo tono. Al reabrir cada proyecto en un proceso nuevo, sus 10000 cuadros PCM coincidieron byte a byte. La diferencia entre hosts quedó dentro de la tolerancia. El guardado y la reapertura del Tuning editado en el DAW se comprueban aparte. [Procedimiento de aceptación](SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices)

<a id="vst3参照インストラメントでノートごとの音程変化に対応"></a>
## Cambios de afinación por nota en el instrumento VST3 de referencia

Se superpusieron dos notas del mismo tono. Solo una subió una octava, bajó una octava y volvió a la afinación inicial. A 44.1 y 48 kHz, se comparó el PCM con dos voces independientes, incluida la nota intacta y ambas colas. También se probó el descubrimiento de Tuning por el host y el rechazo de una frecuencia igual o superior a Nyquist. [Procedimiento de aceptación](SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices)

<a id="公開sdk-100でproject-syncの採取と再検証を確認"></a>
## Captura y reproducción de Project Sync con el SDK 1.0.0 publicado

Se instalaron en carpetas aisladas el wheel y el paquete npm cuyos hashes coinciden con los de la publicación. El host de referencia de Windows y VST3 nativo capturaron y verificaron 11 etapas, siete OSTFP y ocho transacciones del host. La CI de distribución quedó configurada para capturar en Windows y reproducir los datos sin conexión en Linux. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-audited-project-sync-captures)

<a id="project-syncの採取記録を受入マトリクスで再検証"></a>
## Volver a verificar las capturas de Project Sync en la matriz de adopción

La matriz conserva los mensajes de la propuesta del Tool, el registro de transacciones del host y siete OSTFP. Permite verificar en otro entorno la edición, la observación, Undo y la reapertura. Para la prueba de control se usaron el host de referencia en Windows y VST3. Aún se necesita una captura en vivo en un DAW independiente. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-audited-project-sync-captures)

<a id="ostf-toolsで範囲を限定したキー変更を検証"></a>
## Verificar un cambio de tonalidad nativo acotado mediante OSTF Tools

Se verificó una propuesta edit-scale de OSTF Tools como cambio de tonalidad nativo en Transit. A 120 BPM, 960 PPQ y 48 kHz, el intervalo [480, 960) de la partitura corresponde a las tramas [12 000, 24 000). Se añadió La menor entre un Do mayor existente y el Sol mayor final, y se conservó una nota MIDI ajena a la edición. Se verificaron el guardado, un solo Deshacer nativo, Rehacer y la reapertura en otro proceso. El Core candidato se guardó por separado. El verificador rechazó un estado guardado obsoleto, una tonalidad final ausente, un modo no admitido y límites de tonalidad duplicados. El ZIP de 22 archivos se verificó en un directorio independiente con el SDK 1.0.0.

La misma propuesta de escala de OSTF Tools se proyectó en la pista de tonalidad del proyecto de Transit 0.7.6 y en una toma MIDI dedicada de REAPER 7.86. En Windows x64 se comprobó la igualdad de los candidatos Core, la conservación de do mayor, de sol mayor al final y del MIDI no relacionado, además de deshacer, rehacer y reabrir en procesos nuevos. La proyección común usa el mapa declarado por cada anfitrión. Pasaron seis pruebas con SDK 1.0.0. La reproducción aislada del ZIP de 55 archivos coincidió y rechazó una armadura alterada. El siguiente paso es comprobar la revisión y la pista de tonalidad antes de abrir la transacción de deshacer del anfitrión.

La referencia de REAPER 7.86 para Windows x64 comprueba el proyecto, la revisión, el ID de la toma y el MIDI justo antes de abrir la transacción de deshacer. Un cambio a re mayor tras la vista previa de la menor elevó la revisión de 2 a 3 y provocó el rechazo. Deshacer restauró el MIDI y elevó la revisión a 4, por lo que la propuesta original siguió siendo rechazada. Se aplicó una nueva vista previa, se guardó, se deshizo, se rehízo y se reabrió en otro proceso. Con SDK 1.0.0 coincidió la captura anterior, se reprodujo aisladamente el ZIP de 80 archivos y se rechazaron alteraciones de la revisión y del historial de deshacer. El siguiente paso es comprobar si Transit puede comparar su revisión nativa al confirmar.

Se añadió una ruta común protegida para confirmar ediciones de escala. Devuelve un diagnóstico legible por máquinas y no envía la edición si el anfitrión carece de una transacción que compruebe la revisión. Los anfitriones compatibles reciben el ID del proyecto, la revisión y el resumen de la instantánea junto con la edición. En Transit 0.7.6 para Windows x64, el rechazo conservó re mayor y el historial de deshacer. En un control aislado, suministrar la revisión esperada al comando ordinario permitió que la menor sobrescribiera re mayor. Con el SDK 1.0.0 publicado pasaron nueve pruebas de regresión y la reproducción aislada del ZIP de 15 archivos.

Se conectó la función común de confirmación de Python con el anfitrión de referencia REAPER 7.86. En Windows x64 se rechazó la vista previa de la revisión 2 al llegar a la revisión 4, conservando la tonalidad y el historial de deshacer. Una nueva solicitud en la revisión 4 se aplicó en una sola transacción y devolvió la revisión 5. Coincidieron el MIDI nativo, deshacer, rehacer y reabrir en un proceso nuevo. Con SDK 1.0.0 se reprodujo aisladamente el ZIP de 96 archivos y se rechazaron solicitudes y recibos alterados. El alcance se limita a una edición de armadura en una toma MIDI dedicada.

Se añadió una comprobación opcional a la matriz de aceptación del SDK. Reproduce cambios de tonalidad en dos anfitriones independientes y la confirmación desde Python. Pasaron las siete comprobaciones aplicables con el SDK 1.0.0 publicado en Windows x64. Se trasladó la matriz con 135 archivos a otro directorio y se volvieron a comprobar las solicitudes y recibos. Una solicitud alterada se rechazó aunque su SHA-256 del inventario se hubiera actualizado. La suite completa de OSTF Tools se dejó para su ejecución separada.

Se añadió la generación desde OSTFP de un plan de restauración nativa que identifica la entrada principal, la pista detectora, el estado del plug-in y la entrada auxiliar. En Transit 0.7.6 para Windows x64 se usó el plan para activar la ruta CLAP, desconectarla, deshacer y reabrir en otro proceso. En todas las fases, los 3.000 fotogramas estéreo a 48 kHz coincidieron con la referencia sin error. Los WAV y el estado coincidieron con los de la captura conservada de REAPER. La verificación rechazó un plan que activaba la salida principal del detector y un WAV del detector alterado. Pasaron trece pruebas de regresión.

Se añadió la recepción de un WAV conservado y aprobado cuando no está disponible el dispositivo o puerto auxiliar del sidechain seleccionado. La revisión vincula el OSTFP original, el plan de restauración, las entradas principal y detectora, el estado, el intervalo y el resumen del WAV. Transit 0.7.6 aislado en Windows x64 confirmó que faltaba el dispositivo CLAP e importó solo el WAV conservado. Los 3.000 fotogramas a 48 kHz coincidieron sin error al guardar y reabrir en otro proceso. El OSTFP y el estado se conservaron byte por byte. Pasaron 24 pruebas y la verificación aislada del ZIP de 11 archivos, que rechazó un estado alterado.

Se verificó el retorno del WAV conservado a la ruta nativa en REAPER 7.86 para Windows x64. La comprobación vinculó el OSTFP y la revisión con el puerto auxiliar, el estado leído y el proyecto escuchado. Un audio distinto mantuvo seleccionado el WAV conservado. Solo una escucha coincidente autorizó el cambio, que pudo deshacerse y rehacerse en un paso. El audio conservado, la escucha nativa aislada y la reapertura en otro proceso coincidieron byte por byte en 3.000 fotogramas a 48 kHz. Pasaron 14 pruebas de regresión.

Se midió el cambio durante la reproducción del audio conservado al sidechain nativo en REAPER 7.86 para Windows x64. Ambas rutas estéreo preparadas siguieron activas. A 48 kHz se seleccionó la ruta nativa en el fotograma 49.333, con bloques observados de 144 y 1.024 fotogramas. Una generación antigua y la disponibilidad tardía conservaron el audio en los 3.000 fotogramas. El error absoluto máximo fue de aproximadamente 1,5×10^-16. Se comprobó por separado la fuente elegida en cada fotograma y el PCM principal. Pasaron catorce pruebas de regresión.

En REAPER 7.86 para Windows x64 se hizo un salto hacia atrás durante la reproducción desde aproximadamente el fotograma 36.863 y se observó el 13.023. Se invalidó la disponibilidad de la generación 9 y se mantuvo el audio conservado en los 3.000 fotogramas. Al renovar en la generación 10, la fuente nativa se seleccionó en el fotograma 49.333 durante los últimos 1.667. A 48 kHz y con bloques observados de 1.024 fotogramas, el error máximo fue de unos 1,5×10^-16. Se reprodujo la captura trasladada y se rechazaron cambios en la generación y la selección.

Se añadió la conmutación por fotograma entre el sidechain nativo preparado y el audio conservado en la referencia C++ de Portable DSP. La prueba independiente con MSVC en Windows x64 a 48 kHz no registró asignaciones ni liberaciones de C++ en 672 devoluciones de llamada con bloques de 144 fotogramas ni en 96 con bloques de 1.024. La conmutación y todas las muestras de los 3.000 fotogramas coincidieron con la referencia. Una generación antigua, datos no preparados o tardíos y una ruta incorrecta mantuvieron el audio conservado. Pasaron las 14 pruebas de Portable DSP. Los plazos en una DAW y las asignaciones directas de C se verifican por separado.

La inspección, congelación, nuevo renderizado, descongelación individual y masiva y la CLI receptora verifican recursos externos autorizados por ID. El SDK fija los bytes antes de usarlos para validar la salida. Python y TypeScript produjeron candidatos idénticos y rechazaron recursos ausentes, alterados y no declarados. El ZIP comprobado no incluía los bytes del preset externo.

La inspección OSTFP recupera por ID del manifiesto los bytes autorizados y verificados con SHA-256. Los cambios posteriores al búfer original del usuario no alteran esa copia. El ejemplo de recepción informa del hash y la longitud en bytes. En Windows, la compilación de TypeScript y la prueba compartida de Python y JavaScript comprobaron el aislamiento de estos datos y que quedan fuera de los miembros ZIP.

El anfitrión CLAP de referencia independiente en Windows x64 entregó el preajuste externo verificado al instrumento. Leyó el estado tras el procesamiento y lo entregó a un nuevo proceso, que informó del mismo resultado de audio y una ganancia de 0,5. Queda por verificar el guardado y la reapertura en un DAW porque su puerto de control no se abrió.

En una configuración aislada de REAPER 7.86, el anfitrión cargó en el instrumento CLAP el preajuste externo devuelto por la inspección de OSTFP. Los bytes de estado coincidieron con el preajuste verificado antes de guardar y después de reabrir en otro proceso. La otra pista usó el WAV conservado. Las dos exportaciones coincidieron con la mezcla revisada en los 10.240 fotogramas estéreo PCM24 a 48 kHz. Sigue pendiente verificar el guardado y la reapertura de este caso en Transit.

El ejemplo de recepción de pistas congeladas comprueba un preajuste externo contra el canal elegido. Verifica el propósito declarado, el renderizador revisado y el estado guardado antes de escribir. Las pruebas de CLI compararon la llamada existente y la verificación explícita y rechazaron activos con hash válido destinados a otro estado, propósito, renderizador o canal con audio conservado. Pasaron tres pruebas de regresión con un OSTFP mínimo independiente.

La evaluación de una versión intermedia toma como base el SDK 1.0.0 y la especificación OSTF 6.0.0. El candidato puede incluir lo verificado para recursos externos y recepción de pistas congeladas. El árbol de develop contiene cambios posteriores al registro de publicación y todavía falta fijar el commit de distribución. Antes de publicar, compruebe la compatibilidad con 1.0 en instalaciones aisladas, verifique los paquetes de Windows, Ubuntu y macOS del mismo commit y coteje tamaños y SHA-256. Mantenga los DAW independientes y las funciones nativas pendientes dentro del alcance de vista previa. A continuación fije los cambios de distribución y revise la documentación de APIs estables y vistas previas.

La preparación de la versión intermedia añade la regresión de recepción de pistas congeladas al CI de distribución. Se generó un wheel desde el código en desarrollo con setuptools fijado y se instaló con pip en un directorio aislado de Windows para ejecutar las tres pruebas nuevas. TypeScript conserva la lectura de recursos externos como opcional en el tipo estructural existente y la expone en el resultado del lector de edición. Pasaron la verificación del índice público y la prueba de tipos para llamadas sin el miembro nuevo.

Los archivos npm y wheel publicados del SDK 1.0.0 coincidieron con los hashes del recibo. En Windows se compararon con la compilación actual de TypeScript y un wheel Python instalado en aislamiento. Se conservaron los 10 puntos de entrada npm y los 330 nombres raíz de JavaScript, 512 de TypeScript y 603 de Python. Pasaron seis intercambios SQLite entre la edición publicada y la de desarrollo y cuatro intercambios interrumpidos. La comparación usó fuentes locales. Sigue pendiente verificar la distribución del mismo commit candidato en los tres sistemas operativos.

En Windows x64 se generaron e instalaron en aislamiento npm y wheel a partir del código en desarrollo. Se verificaron los hashes de los archivos y la identidad de los archivos instalados. Pasaron las comparaciones de API pública y de intercambio SQLite con el SDK 1.0.0 usando los paquetes instalados. Las tres pruebas de preajustes externos pasaron en Python 3.11.0. Node.js 22.0.0 recibió una denegación de acceso al directorio de usuario de Windows antes de cargar el SDK. El CI conserva la comparación con SDK 1.0.0 junto con las verificaciones existentes frente a 0.15.0.

Con acceso de lectura, Node.js 22.0.0 abrió el paquete npm aislado y pasó los 24 casos Core de ventanas de notas. Sigue pendiente la suite completa de distribución con el entorno mínimo. La auditoría de las tres plataformas ahora coteja el informe de compatibilidad con el SDK 1.0.0 con el recibo publicado, el commit candidato y los hashes de npm y wheel. Los controles locales rechazaron otro commit, un npm distinto, un wheel distinto y otra versión publicada.

Los mismos paquetes aislados reprodujeron diez casos de tempo inicial y tres casos de repetición de MusicXML con Node.js 22.0.0 y Python 3.11.0. Los datos coincidieron byte por byte con los del entorno habitual. Se comprobaron los candidatos de Core y OSTFP, las ventanas de grabación, las visitas de interpretación y el rechazo de una instrucción de repetición no admitida. Como el proceso hijo no resolvió el paquete Python al iniciarlos juntos en Windows, se ejecutaron los emisores y comprobadores por separado con las mismas entradas y salidas.

Los mismos paquetes aislados en Node.js 22.0.0 y Python 3.11.0 coincidieron en cuatro flujos de capacidades, tres rechazos de versión u operación y dos grafos DSP sin conexión. La auditoría del entorno mínimo en las tres plataformas comprueba los códigos y rutas de diagnóstico, el perfil común y los hashes DSP. Los controles locales rechazaron un informe ausente y rutas de diagnóstico alteradas. La repetición de las CLI de npm y wheel terminó con éxito y su registro está vinculado a los hashes originales. Faltan la verificación con esquemas y el CI en tres plataformas para el commit candidato.

Las muestras DSP compartidas pasaron cuatro casos de grafos básicos y dos de sidechain a 44,1 y 48 kHz con una compilación existente de Portable DSP C ABI 1 en Windows x64. Los valores Float32 coincidieron y cuatro muestras silenciosas difirieron en el signo de cero. El SDK TypeScript aislado comprobó visitas, bypass con compensación de latencia, saltos, reinicios y cola a 48 y 96 kHz. La prueba nativa usa el identificador de plataforma de Python cuando Python 3.11.0 no informa el nombre de la arquitectura. La prueba cubrió procesamiento sin conexión.

Para las capturas a 48 kHz de REAPER y Transit se cotejaron los tamaños y SHA-256 de ambos ejecutables, el módulo CLAP común y ambos proyectos. El PCM en el punto de inserción coincidió en los 96.000 fotogramas estéreo. Se rechazó un proyecto modificado en un byte sin cambiar el tamaño. La verificación reprodujo los archivos que ya estaban grabados y no volvió a iniciar los DAW. Las diez pruebas existentes cubren además la identidad de los archivos, la reubicación y el orden de entrada.

La reproducción del paquete ahora comprueba el hash del ZIP registrado de forma independiente y sus 24 archivos después de moverlo. Las dos comparaciones a 44,1 kHz y la de 48 kHz reprodujeron la alineación registrada de 96.000 fotogramas estéreo cada una. Se rechazaron un hash erróneo y una modificación del mismo tamaño tras extraer el ZIP. Pasaron once pruebas de regresión, incluida la verificación del formato de distribución anterior.

La prueba de distribución con esquemas se detuvo al preparar la entrada de una prueba de reproducibilidad porque Python devolvió un nombre de arquitectura vacío en Windows. La prueba y el ejemplo usan ahora el identificador de plataforma como alternativa. El SDK sigue rechazando una arquitectura vacía. Las 39 pruebas pasaron al repetirse con el mismo wheel aislado, y el ejemplo registró AMD64. Las comprobaciones de esquemas de borrador y candidato continúan con los mismos paquetes instalados.

Los mismos paquetes npm y wheel de Windows superaron las pruebas de conformidad de borrador y candidato. Los 18 esquemas candidatos se compilaron con identificadores locales y públicos propuestos. Las pruebas de versión de Production verifican en ambos SDK el JSON Pointer, el ID del documento y el código de diagnóstico exactos para el manifiesto, el documento adjunto y la referencia de Score. Se comprobaron de nuevo las instalaciones aisladas y sus hashes. Estas fueron repeticiones de etapas. Sigue pendiente la verificación integral del commit de publicación.

El receptor puede extraer los WAV aprobados de las pistas congeladas seleccionadas explícitamente sin escanear. Una copia opcional del OSTFP original mantiene el estado y las referencias byte por byte en el ZIP. En un DAW real, las dos pistas reprodujeron 10240 fotogramas PCM tras guardar y reabrir. Omitir una selección produjo un rechazo con el canal y el renderizador y conservó la salida existente.

El paquete de aceptación DAWproject se conectó a la consulta de capacidades. Se pueden consultar por separado los eventos CLAP, el PCM, los identificadores en el segundo host, la precisión de inicio VST3 y su modo fuera de línea. Una cita del perfil requiere coincidencia del identificador de operación y del hash.

Se añadió una ruta de empaquetado que incluye la coincidencia CLAP y el rechazo VST3 de DAWproject, junto con el wheel de Python, el paquete npm y las pruebas del SDK 1.0.0. Se pueden comprobar los proyectos guardados de dos DAW, el PCM a 48 kHz y las diferencias de un fotograma y modo de VST3 sin iniciar los DAW.

Se capturaron eventos VST3 sin procesar a partir de una importación directa DAWproject. Antes y después de reabrir, los finales y las velocidades coincidieron a 48 kHz. El primer inicio llegó al fotograma 1 en vez de 0. Todos los pulsos renderizados coincidieron con la traza. El host indicó modo VST3 0 durante la exportación. El requisito de modo 2 fuera de línea produjo un diagnóstico independiente.

El mismo DAWproject se importó en otro DAW mediante un puente de prueba. Se verificaron tres pistas y las 17 notas antes y después de reabrir. Dos pares de inicio y final y sus velocidades coincidieron a 48 kHz con el mismo binario CLAP. Un host correlacionó las notas con instancias dedicadas sin identificadores nativos. Con las demás pistas silenciadas, la mezcla fuera de línea y la suma de callbacks coincidieron en 30000 fotogramas. El control con un instrumento adicional produjo un error máximo de 0,223738.

El segundo host Windows x64 abrió el DAWproject con solapamientos separados y exportó audio estéreo a 44,1 kHz mediante los dos instrumentos VST3 de pulsos. Coincidieron los nueve inicios y 196000 fotogramas PCM tras reabrir. Se rechazó un WAV con el C4 aislado un fotograma tarde. Quedan por verificar las trazas de finales y velocidades en este host y comparar PCM entre hosts en las mismas condiciones.

Se añadió un verificador de eventos de instrumento de un DAWproject con notas superpuestas separadas. La captura CLAP en Windows x64 coincidió en inicio, final y velocidad a 48 kHz antes y después de reabrir. Se rechazó un final un fotograma antes. Las trazas sintéticas comprobaron VST3 y sus diagnósticos. Quedan por verificar los eventos reales y el audio en el segundo DAW independiente.

Dos hosts independientes de Windows x64 guardaron y reabrieron el mismo DAWproject con las alturas solapadas separadas. El SDK de Python 1.0.0 verificó el reloj y las 17 notas de las tres pistas tras normalizar resoluciones de 480 y 960 PPQ. Coincidieron los finales de las dos notas C4 en pistas distintas. Se rechazó un cambio de un tick. Queda pendiente comparar el audio entre los hosts.

El verificador de guardado y reapertura puede comprobar una exportación separada contra la partitura revisada. Reúne las pistas y compara altura, velocidad e inicio y fin. Pasaron siete pruebas con el SDK Python 1.0.0 publicado. También se repitió el ejemplo anterior de Transit y Fender Studio Pro. Se eliminaron 25 copias idénticas y 52 resultados regenerables del disco C.

La exportación DAWproject puede separar en pistas las notas solapadas de igual altura. En Transit 0.7.6 para Windows x64, la primera nota terminó antes de tiempo en el fotograma 6667 en una sola pista. Con instancias CLAP separadas, los apagados llegaron en los fotogramas 26667 y 20000. Al reabrir se reprodujeron los eventos y los WAV de 30000 fotogramas a 48 kHz. Pasaron seis pruebas con el SDK 1.0.0.

El exportador de notas editables a DAWproject identifica con el ID y el puntero JSON los eventos MIDI y campos de nota no admitidos, incluidos CC e inflexión de tono. Informa de solapamientos de igual altura por posición de ejecución y conserva ambas duraciones. Las seis pruebas pasaron con el código actual y el SDK Python 1.0.0 publicado.

El flujo de distribución exige dos comprobaciones de superposición en los informes C de Windows, Linux y macOS. El nuevo consumidor Windows x64 pasó ambas. El archivo antiguo se reprodujo en modo ordinario pero el ejecutable antiguo falló en modo estricto. La agregación rechazó datos sintéticos sin un resultado. El flujo alojado actualizado aún no se ha ejecutado.

La ABI C de OSTFP ahora rechaza antes del procesamiento las salidas JSON o de tamaño que se superponen. Se compilaron la biblioteca y el ejemplo C independiente con MSVC en Windows x64. Las pruebas con cero y dos recursos conservaron los bytes originales. La reproducción JavaScript de recursos externos también pasó.

La matriz incluye la exportación WAV con dos recursos OSTFP opcionales. Se instalaron el wheel y el archivo npm conservados en un entorno aislado y se repitieron tres comprobaciones tras mover la captura. JavaScript verificó el PCM de Python, las identidades, la posición del error y la conservación del WAV. Se rechazó un puntero modificado.

El exportador independiente de WAV de respaldo para OSTFP acepta varios archivos de audio y ajustes por ID, con la misma lectura acotada que el receptor. Suministrar los dos archivos opcionales produjo los mismos bytes para el intervalo revisado. Se diagnosticaron archivos incorrectos o ausentes y se conservaron el resultado anterior y el OSTFP original. Pasaron cuatro pruebas.

El adaptador de referencia OSTF Tools puede verificar la instancia y la revisión durante la confirmación. En REAPER 7.86 para Windows x64 se cambió de proyecto tras la comprobación inicial sin cambiar el número de revisión 2. El DAW rechazó las tres solicitudes de edición, deshacer y rehacer, y conservó las notas, el OSTFP y el historial. Tras reconectar, las operaciones, el guardado y la reapertura pasaron. Las nueve pruebas también pasaron con el SDK Python 1.0.0 publicado.

El adaptador independiente vincula los permisos a la instancia conectada. En REAPER 7.86, al cambiar a otro proyecto con la misma revisión nativa 2, se rechazaron Aplicar, Deshacer y Rehacer antes de enviar cambios. También se rechazó una propuesta sin cambios. Tras conectar y editar de nuevo, Deshacer restauró la velocidad 100 y Rehacer, guardar y reabrir en otro proceso conservaron 90.

El anfitrión SQLite independiente vincula el token de edición, Deshacer y Rehacer con la identidad del proyecto y la ubicación de la base de datos. Una copia con el mismo OSTFP rechaza propuestas pendientes del original. Una propuesta sin cambios de velocidad mantiene la revisión y ambos historiales. Los puntos antiguos siguen siendo legibles y reciben un identificador al guardar. Las seis pruebas pasaron con el código actual y el paquete Python SDK 1.0.0 publicado.

Las consultas de capacidades de TypeScript, JavaScript y Python ahora indican el ID y el puntero JSON de la dependencia original si no está disponible o se desconoce su disponibilidad. Se mantienen los códigos y las rutas existentes. Ambos SDK verificaron que el puntero refleja la posición tras reordenar la lista.

Las llamadas CLAP de referencia pueden correlacionarse por hilo con intervalos de espera medidos por separado. La verificación distingue ausencia de espera y ausencia de medición. Rechaza calibración ausente, eventos perdidos, otro proceso o cobertura insuficiente. La entrada sintética separó las esperas de las llamadas y las de fondo. La captura de Transit se verificó con las esperas sin medir. La política del sistema Windows impidió iniciar WPR.

Se verificó el módulo CLAP corregido en Transit 0.7.6 para Windows x64. En la prueba de cancelación, la solicitud entró en espera en el fotograma 22 560 y se canceló en el 36 960 dentro de la misma generación. El audio de respaldo siguió tras el fotograma 49 333. Sin cancelación, la ruta nativa se seleccionó en el fotograma 49 333 durante 1667 fotogramas. Ambas capturas estéreo de 3000 fotogramas a 48 kHz coincidieron exactamente con el PCM de referencia. La comprobación rechazó un registro de cancelación alterado.

El adaptador CLAP de referencia permite cancelar una conmutación pendiente al ajustar a cero el fotograma de activación durante la reproducción. Si ya se produjo, la reproducción nativa continúa durante esa generación. Ambos módulos selectores se recompilaron en Windows x64. La prueba independiente confirmó la cancelación, la reactivación y la cancelación posterior a la conmutación. Las capturas en dos anfitriones usaron el binario anterior.

Se probó el mismo binario CLAP con Transit 0.7.6 en un equipo Windows x64. Su llamada de 480 fotogramas conmutó en el fotograma 49 333, igual que la de 1024 en REAPER. Sin solicitud de activación, continuó el audio de respaldo. Los 3000 fotogramas estéreo a 48 kHz coincidieron byte por byte. En Transit, retroceder al fotograma 12 000 invalidó la solicitud anterior y solo una nueva solicitud conmutó el audio. Quedan pendientes las esperas bloqueantes en equipos reales y las pruebas en otros sistemas.

Se conectó el selector C++ a un adaptador CLAP de referencia independiente. REAPER 7.86 en Windows x64 WASAPI seleccionó la fuente nativa en el fotograma de proyecto 49.333, dentro de un bloque de 1.024 a 48 kHz. Sin solicitud se mantuvo el audio conservado. Ambas capturas de 3.000 fotogramas coincidieron exactamente con la referencia. En 223 llamadas al adaptador, el CRT de depuración registró cero asignaciones y liberaciones. El intervalo QPC más largo fue de 111,2 microsegundos. Los contadores del proceso indicaron cero lecturas y escrituras y una operación de otro tipo. La reproducción trasladada coincidió y rechazó un punto de cambio modificado.

<a id="2つの独立dawでノート分割とostfpのundo再読込を照合"></a>
## División de notas, Undo y reapertura de OSTFP en dos DAW independientes

En Windows x64, Transit 0.7.6 reprodujo la propuesta del Tool usada en REAPER 7.86. Un solo Undo nativo restauró la división de notas y el OSTFP incrustado. Se comprobó Redo y su eliminación al editar de nuevo después de Undo. Cuatro procesos nuevos reabrieron los estados guardados y se compararon las notas y los bytes del OSTFP entre ambos DAW. El siguiente paso es verificar la conexión en vivo y los avisos de revisión en un host independiente. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="macos-auの2レート実測を再検証する手順を追加"></a>
## Verificación de las mediciones de AU en macOS a dos frecuencias

Las comprobaciones de AU a 44,1 y 48 kHz comparan las listas de propiedades restauradas, los buses, las particiones de 512 y 257 fotogramas y el OSTFP original con una versión que solo cambia la ganancia del detector. El paquete de referencia anterior superó la reproducción ordinaria y fue rechazado por el modo que exige nueve capturas nativas nuevas. La integración continua está configurada para capturar en macOS y verificar la evidencia en Windows.

<a id="toolsを含めたwindowsの受入試験を実行"></a>
## Pruebas de aceptación en Windows con OSTF Tools

Las 14 comprobaciones habilitadas de la matriz de Windows pasaron, incluidas la edición, el guardado y el descubrimiento de Tools, el procesamiento sin conexión y la conversión de frecuencia. El informe de comparación entre sistemas vuelve a verificar las rutas bajo la matriz que guardó sus capturas y las muestra por separado de las comprobaciones coincidentes entre sistemas.

<a id="レート変換の比較を受入マトリクスから再検証"></a>
## Reproducción de la verificación de conversión en la matriz de adopción

Las capturas de Transit y del host WASAPI independiente pueden conservarse con su propio audio de control y sus registros de procesamiento y de paquetes del dispositivo. La matriz de adopción comprueba las identidades del SDK, la ABI y la biblioteca de referencia y vuelve a verificar la salida de cada ruta. [Procedimiento de aceptación](SDK_ADOPTION.md#retain-rate-conversion-routes-in-the-adoption-matrix)

<a id="独立wasapiホストで441-khzのdsp処理と48-khz出力を照合"></a>
## Verificación del DSP a 44,1 kHz y la salida a 48 kHz en un host WASAPI independiente

El host de referencia independiente cargó el mismo CLAP y coincidió, al igual que Transit, con los 88.200 fotogramas del PCM de referencia a 44,1 kHz. La salida a 48 kHz coincidió en el tramo de 40 fotogramas activos con el PCM de control reproducido por la misma ruta, con una diferencia absoluta máxima de 9,32 × 10⁻¹⁰. La ruta de Transit produjo 95 fotogramas activos y los resultados se registraron por ruta. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzのプロジェクトを48-khz共有出力で検証"></a>
## Verificación de un proyecto a 44,1 kHz con salida compartida a 48 kHz

El procesamiento de Transit a 44,1 kHz coincidió con la referencia en los 88.200 fotogramas. Al reproducir el PCM de referencia como WAV en otro proceso y por la misma ruta de salida, ambas capturas a 48 kHz cubrieron 95 fotogramas activos continuos, con un error absoluto máximo de 4,66 × 10⁻¹⁰. Un intervalo fijo de captura separó la verificación del cierre del DAW. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="2つのdawで48-khzのエンドポイント波形を照合"></a>
## Comparación de las formas de onda a 48 kHz en dos DAW

Los 29 fotogramas activos de REAPER y Transit coincidieron byte por byte. La predicción a partir del volumen maestro y el volumen de aplicación de Windows, leídos durante la reproducción, dio un error absoluto máximo de aproximadamente 4 × 10⁻¹⁰ en ambos DAW. El volumen del entorno se mantuvo. Se registraron por separado la coincidencia exacta con el PCM original de referencia DSP y el error tras aplicar los niveles de reproducción. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="音声セッション照会を採取スレッドから分離"></a>
## Separación de las consultas de sesión y la captura

Las posiciones de los fotogramas del dispositivo fueron continuas durante el tramo activo de las tres pruebas de control. Las pruebas de REAPER con bloques de 144 y 1.024 fotogramas también capturaron los 29 fotogramas activos. Tanto el control como REAPER presentaron aproximadamente el 7,15 % de la amplitud de referencia. La sonda detectó otras reproducciones antes y durante la captura y en ambas pruebas terminó sin guardar el PCM. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="reaperの48-khzエンドポイント採取を単独検証"></a>
## Verificación independiente de la captura de REAPER a 48 kHz

Las llamadas de procesamiento con bloques de 144 y 1.024 fotogramas coincidieron con el PCM de referencia. Todas las muestras de ambas capturas del dispositivo fueron cero. En el mismo DAW, al retirar el efecto y reproducir un tono de control más largo, la captura fue parcial. Hubo intervalos sin paquetes con 144 fotogramas y solapamientos con 1.024. El siguiente paso es comprobar la continuidad de la captura con el tono de control. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

Las tres capturas de control instrumentadas sin DAW fallaron en la verificación. La consulta de sesiones de audio más larga en cada prueba duró entre 46 y 141 ms. La sonda registra ese tiempo y rechaza los formatos que no son estéreo antes de capturar.

<a id="reaperとtransitで48-khzのプロセス出力を照合"></a>
## Comparar la salida del proceso a 48 kHz en REAPER y Transit

Con el mismo binario CLAP y la misma automatización de ganancia guardada, los callbacks de REAPER coincidieron con la referencia con bloques de 144 y 1 024 fotogramas. Ambas capturas del proceso coincidieron byte por byte con los 29 fotogramas activos de Transit. Se comprobó la continuidad de las marcas de tiempo de los paquetes y se pudieron volver a verificar los resultados de ambos DAW desde otro directorio. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインのプロセス採取を48-khzで照合"></a>
## Comparar la captura del proceso con la ganancia guardada a 48 kHz

Al usar 48 kHz en el proyecto, la mezcla compartida y la captura de Transit, los 29 fotogramas activos del proceso coincidieron en ambas pruebas. Con un proyecto a 44,1 kHz el PCM difirió incluso al capturar a 44,1 kHz. La captura a 48 kHz informó de la diferencia de frecuencias. Los callbacks CLAP coincidieron y los tiempos de los paquetes fueron continuos en los intervalos activos. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="同じwavでwasapiの単独採取と同時採取を比較"></a>
## Comparar las capturas WASAPI individuales y simultáneas con el mismo WAV

El mismo WAV de control a 48 kHz se reprodujo un segundo después de que el observador estuviera listo. Se hicieron tres pruebas por modo de captura. Las tres capturas independientes del proceso coincidieron con el PCM de origen y los tiempos de los paquetes. Las tres capturas independientes del punto de conexión difirieron del PCM de origen. Las tres capturas simultáneas también presentaron diferencias de PCM y huecos en el tiempo de los paquetes del proceso. El verificador ya permite comprobar las capturas independientes por separado. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="同じ48-khzのwavで既定エンドポイント採取を対照検証"></a>
## Comprobar la captura del punto de conexión predeterminado con un WAV a 48 kHz

La reproducción de un WAV estéreo conocido a 48 kHz produjo señal tanto en la captura del proceso como en la del punto de conexión predeterminado. Ninguna reprodujo el PCM completo de origen. Las marcas de tiempo de los paquetes del proceso mostraron un hueco en la señal pese a registrar cero marcas de discontinuidad. El verificador ya permite repetir la comparación con el WAV de control. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzのコールバックと48-khzの出力経路を照合"></a>
## Comparar el callback a 44,1 kHz con la ruta de salida a 48 kHz

El callback de Transit coincidió con los 88 200 fotogramas a 44,1 kHz. Una señal de 95 fotogramas de la captura WASAPI del proceso a 48 kHz correspondió a silencio en la captura del punto de conexión predeterminado. La repetición permite distinguir una falta de cobertura de una diferencia en PCM. Queda por identificar la causa del silencio. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzの書き出しをreaperとtransitで照合"></a>
## Comparar la exportación a 44,1 kHz en REAPER y Transit

Se exportaron sin conexión los datos de prueba comunes de ganancia, filtro y retardo guardados en Transit 0.7.6 para Windows x64. Con el mismo binario CLAP que REAPER, los callbacks y el audio PCM24 coincidieron con los 88 200 fotogramas estéreo de referencia en ambos anfitriones. También se comprobaron los bloques cortos de los límites. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

La prueba de Transit en tiempo real también reprodujo los mismos 88 200 fotogramas en el callback CLAP a 44,1 kHz. Los 253 callbacks de 441 fotogramas completaron su procesamiento dentro de 10 ms. La pista tenía la salida desconectada durante la medición. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzの保存済みゲインをc-abiとdawで照合"></a>
## Verificar la ganancia guardada a 44,1 kHz mediante la ABI de C y un DAW

Se añadieron 44,1 kHz a los datos de prueba comunes de ganancia, filtro y retardo con cambio de tempo. La ABI de C cotejó los 30 fotogramas con cuatro tamaños de bloque. En REAPER 7.86 para Windows x64, el callback y la exportación coincidieron con la referencia durante los 88 200 fotogramas, con bloques de 144 y 1 024. La exportación desplazada un fotograma se rechazó en el fotograma 143. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="埋め込みostfpの履歴を2ホストで比較する受入手順"></a>
## Comparar el historial del OSTFP incrustado en dos anfitriones

Se añadió un procedimiento para volver a comprobar la aplicación, el guardado, la reapertura y las acciones de deshacer y rehacer de una misma edición de notas en cada anfitrión. Se cotejan las notas y el contenido del OSTFP candidato. Coincidieron los datos de prueba con diferentes métodos de compresión ZIP. Se rechazaron los registros del mismo ejecutable y las propuestas distintas. Una captura de otro DAW puede compararse con el mismo comando. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="pythonとnodejsで同じノート分割候補を照合"></a>
## Comparar la misma división de nota en Python y Node.js

Node.js generó un candidato a partir de la selección y propuesta capturadas en la prueba nativa con OSTFP incrustado. Al asignar los mismos ID a las nuevas notas, coincidieron el manifiesto y los bytes de cada miembro con el candidato de Python. Las huellas ZIP difieren, por lo que al aplicar se verifica la del candidato preparado para ese anfitrión. Para medir la operación en otro DAW, este debe almacenar el OSTFP en su proyecto y compartir el historial de deshacer. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="ノート分割と埋め込みostfpを同じundoで復元"></a>
## Restaurar una división de nota y el OSTFP incrustado al deshacer

En REAPER 7.86 para Windows x64, una propuesta de OSTF Tools dividió una nota en dos con un hueco y guardó la edición y el OSTFP incrustado en la misma entrada de deshacer. Se verificó deshacer, rehacer, descartar la opción de rehacer con otra edición y reabrir en un proceso nuevo. La prueba de referencia confirmó que la escritura rechaza la división si la herramienta no la declara y conserva el audio y los ajustes tras la división. El siguiente paso es capturar el mismo historial incrustado con otro DAW. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="埋め込みostfpとノートのundoredoを照合"></a>
## Verificar Deshacer y Rehacer del OSTFP integrado y sus notas

Se confirmó una edición de OSTF Tools en REAPER 7.86. Deshacer restauró el archivo original y la velocidad 90; Rehacer restauró el candidato y la velocidad 80. Renombrar otra pista tras deshacer eliminó Rehacer. Un proceso nuevo volvió a abrir el OSTFP y las notas originales. El verificador de adopción puede revalidar el historial. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="単独音源の出力ゲインでプレッシャーを再現"></a>
## Reproducir la presión con ganancia en una instancia dedicada

Se añadió la verificación de reproducción de un anfitrión y de un par. Tras detener Transit, descargar el instrumento y esperar a que se guardara la traza, se detectó el cambio de ganancia en el fotograma 3600 con callbacks de 480 fotogramas. En REAPER y Transit, las dos salidas de instrumento coincidieron byte a byte en 12.000 fotogramas antes y después de reabrir. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

En Windows x64, REAPER 7.86 y Transit 0.7.6 enviaron un cambio de ganancia de salida al mismo instrumento CLAP. Ambos conservaron el preset y el cambio del fotograma 3600 al guardar y reabrir. Las cuatro exportaciones offline coincidieron byte a byte en 24.000 fotogramas estéreo y el solo intacto coincidió entre anfitriones. La comparación admite dos capturas independientes. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

Se añadió un comando para que otros anfitriones generen el mismo OSTFP y preset de la prueba previa, un plan por fotogramas y WAV esperados calculados analíticamente. Puede validar la captura de un solo anfitrión. Las salidas de Windows al guardar y reabrir difirieron de la señal esperada como máximo en 7,45 × 10⁻⁹. Las capturas de otro sistema operativo pueden compararse con el mismo plan. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

En REAPER 7.86, la suma de los dos instrumentos coincidió con el máster con un error máximo de 3,73 × 10⁻⁹. Al iniciar la nota de inmediato apareció un fundido lineal en el primer bloque de la captura del proceso WASAPI. Con 12.000 fotogramas de silencio inicial, los 24.000 fotogramas coincidieron byte a byte con el máster en bloques de 144 y 1.024 fotogramas, al guardar y al reabrir. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

El anfitrión de referencia Debug de Windows x64 midió el instrumento durante los cambios de ganancia. Los controles detectaron asignaciones, liberaciones y una lectura síncrona, y no se registró ninguna de estas operaciones en los callbacks medidos. La prueba comparó el resultado de ganancia con la señal sin procesar escalada y con la presión nativa, y comprobó el otro instrumento y el PCM entre distintos tamaños de bloque. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

Se registraron dos salidas de instrumentos CLAP durante la reproducción en REAPER 7.86. A 48 kHz se observaron callbacks de 144 y 1.024 fotogramas y el cambio de ganancia se produjo en el fotograma 3.600. Los 12.000 fotogramas de cada instrumento coincidieron byte a byte al guardar, reabrir y cambiar el tamaño de bloque. La diferencia máxima frente a la mezcla offline fue de 3,73 × 10⁻⁹. Cada callback medido se completó dentro de la duración de su bloque de audio. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

Se añadió un comando de comparación entre sistemas operativos. Revalida ambas capturas y compara la asignación del instrumento y las condiciones de rechazo con el mismo OSTFP, preset y versión del SDK. Informa por separado de la igualdad de bytes PCM y del error máximo de muestra. Se rechazó un duplicado de la captura de Windows. Falta obtener una captura nativa en otro sistema operativo.

En REAPER 7.86 para Windows x64, la instancia CLAP dedicada a la nota objetivo recibió una ganancia de 0,12598425 en el fotograma 3600. La mezcla fue idéntica byte a byte al reabrir y el solo intacto coincidió con su referencia. La diferencia respecto a la presión nativa de Transit 0.7.6 fue de un máximo de 3,73 × 10⁻⁹. La prueba rechaza una instancia compartida e incluye la ruta acotada en la consulta de aceptación. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="重なった2音の片方だけにプレッシャーを適用"></a>
## Aplicar presión a una de dos notas superpuestas

Se probaron dos instancias con el mismo preset aplicando un valor de presión de 32 a la primera nota en el fotograma 3 600. Transit 0.7.6 entregó CLAP Pressure solo al destino y su mezcla difirió de la referencia atenuada como máximo en 3,73 × 10⁻⁹. La ruta probada de REAPER 7.86 no entregó presión al instrumento y su mezcla coincidió con la versión sin presión. Ambos hosts conservaron el segundo solo y reprodujeron sus resultados al reabrir. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="2つの音源インスタンスで同音高の発音を維持"></a>
## Conservar notas superpuestas del mismo tono con dos instancias

Se enviaron dos notas del mismo tono a instancias separadas del mismo instrumento con el mismo preset autorizado. Transit 0.7.6 y REAPER 7.86 conservaron los intervalos 0–4 800 y 2 400–7 200. Los 24 000 fotogramas estéreo Float32 coincidieron al reabrir el proyecto y entre los dos hosts. El error máximo respecto a la suma de las pistas aisladas fue de 3,73 × 10⁻⁹. Se rechazaron los controles con cambios en el estado, el final de nota o el PCM de solo. [Procedimiento de aceptación](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="同音高の重なりをclapコールバックで照合"></a>
## Comparar notas superpuestas del mismo tono en el callback CLAP

Se capturaron la entrada de notas CLAP y el audio en dos DAW antes y después de reabrir. En el mismo canal MIDI, un host conservó los inicios y finales previstos y el otro terminó la primera nota al empezar la segunda. Con canales separados, un host conservó ambas posiciones y canales. En el otro, el instrumento recibió ambas notas en el mismo canal con finales distintos de los previstos. La consulta de capacidades muestra por separado la recuperación del estado y la entrega de notas. [Pasos para reproducir](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="必須音源プリセットを2つのdawで再読込"></a>
## Reabrir un preset de instrumento obligatorio en dos DAW

Transit 0.7.6 y REAPER 7.86 en Windows x64 guardaron los 12 bytes de estado CLAP autorizados por el OSTFP y reabrieron sus proyectos en procesos separados. En cada host coincidieron los 24 000 fotogramas estéreo Float32. Entre hosts, la primera diferencia apareció en el fotograma 2 400, al comienzo de la segunda nota del mismo tono. El conjunto portátil de aceptación y la consulta de capacidades muestran por separado la recuperación del estado y las diferencias de forma de onda. [Pasos para reproducir](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="96-khzの受入試験を別のフォルダーで再実行"></a>
## Repetir la aceptación a 96 kHz en otro directorio

El OSTFP original, el proyecto DAW guardado, las exportaciones, los callbacks y la captura digital reprodujeron el mismo resultado tras copiarlos. El callback coincidió con los 60 000 fotogramas esperados. La captura cubrió el intervalo sin huecos en el reloj de paquetes y fue rechazada por las diferencias del PCM. También se rechazaron los controles con cambios en la forma de onda del callback, las marcas de tiempo y la observación de conversión. [Procedimiento de aceptación](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="96-khzのdaw内再生とデジタル収録を照合"></a>
## Comparar la reproducción dentro del DAW con la captura digital a 96 kHz

En Transit 0.7.6 a 96 kHz, 60 000 fotogramas reproducidos coincidieron con la forma de onda esperada. Las 125 llamadas del intervalo examinado tenían 448 o 512 fotogramas. La grabación WASAPI no presentó huecos en el reloj de paquetes y su forma de onda difirió. Una medición separada confirmó que el punto de salida compartido de 48 kHz activó la conversión para un flujo de 96 kHz. El procedimiento reproduce la forma de onda esperada y comprueba los callbacks por separado. [Pasos para reproducir](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="96-khzの直線ゲインを保存再読込"></a>
## Guardar y volver a abrir la ganancia lineal a 96 kHz

La frecuencia del audio del OSTFP determinó la conversión de Ticks a fotogramas. El caso de 96 kHz coincidió con un WAV retenido de 60 000 fotogramas y un plan nativo de 60 000 valores de ganancia. Tras reabrir en otro proceso, Transit 0.7.6 exportó audio idéntico en 84 128 fotogramas, sin diferencias frente a la referencia. Se rechazó el control de 44,1 kHz que terminaba en un fotograma fraccionario, conservando el OSTFP original y la salida existente. El siguiente paso es comparar las llamadas en directo y la salida digital a 96 kHz. [Pasos para reproducir](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="2つ目のdawでフレームごとのゲインを保存再生"></a>
## Guardar y reproducir la ganancia fotograma a fotograma en un segundo DAW

Transit 0.7.6 en Windows x64 guardó 30 000 valores de ganancia y los volvió a abrir en un proceso nuevo. Ambas exportaciones estéreo coincidieron en 42 128 fotogramas y la grabación WASAPI coincidió con la referencia en los 30 000 fotogramas examinados. El control con solo cuatro puntos de frontera difirió hasta 0,007804 tras reabrir y el verificador lo rechazó. El siguiente paso es comprobar que las mismas posiciones en Ticks se asignan a los fotogramas correctos a otra frecuencia de muestreo. [Pasos para reproducir](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="独立dawで直線ゲインの連続再生を照合"></a>
## Verificar la reproducción continua de ganancia lineal en un DAW independiente

Se midieron las llamadas CLAP durante la reproducción WASAPI en REAPER 7.86 con bloques de 256 y 480 fotogramas. En ambas pruebas, los 30 000 fotogramas estéreo coincidieron con la referencia fuera de línea y la grabación digital, sin huecos en el reloj de paquetes de la ventana examinada. El nuevo procedimiento coteja la posición durante la reproducción, la forma de onda y los relojes de paquetes. El siguiente paso es volver a abrir la misma ganancia guardada en otro DAW y compararla con la misma referencia. [Procedimiento de comparación](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="フレームごとのclapゲイン通知を計測"></a>
## Medir un evento de ganancia CLAP por fotograma

El host de referencia Windows x64 envió un valor de ganancia por fotograma durante 30 000 fotogramas. Ambos canales Float32 coincidieron con los resultados esperados a 48 y 96 kHz, con bloques de 256 y 480 fotogramas. En 362 llamadas, el CRT de depuración compartido no detectó asignaciones ni liberaciones y los contadores de E/S del proceso no aumentaron. Pasaron cinco pruebas, incluida la prueba previa del host CLAP. El siguiente paso es reproducir continuamente la misma densidad de eventos en un DAW independiente y comparar la salida digital con el tiempo de las llamadas. [Pasos para reproducir](SDK_ADOPTION.md#observe-dense-gain-in-the-clap-reference-callback)

<a id="オフラインのブロック分割を変えて直線ゲインを照合"></a>
## Verificar la ganancia lineal con distintas particiones de bloques sin conexión

Los callbacks CLAP de REAPER procesaron bloques de 256 y 480 fotogramas. La misma ganancia lineal a través de un cambio de tempo produjo Float32 idéntico dentro del clip y renders PCM24 idénticos. El verificador comprueba el inicio de los callbacks, la longitud de los bloques y el silencio antes y después del clip. [Procedimiento de conformidad](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="テンポ変更をまたぐ直線ゲインをネイティブdawで復元"></a>
## Restaurar una ganancia lineal a través de un cambio de tempo en un DAW

El receptor entrega la ganancia lineal en segmentos de fotogramas divididos en los cambios de tempo. La envolvente lineal ordinaria de REAPER presentó una diferencia de hasta 65 312 códigos PCM24 tras reabrir. Mantener un valor por fotograma redujo la diferencia a un código como máximo. El receptor rechaza una solicitud antes de escribir si supera el límite de eventos declarado por el adaptador. [Procedimiento de aceptación](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="保存済みのステップゲインをネイティブdawで復元"></a>
## Restaurar la ganancia escalonada guardada en un DAW nativo

El adaptador de referencia verifica el destino, la unidad y el intervalo de la automatización y entrega al anfitrión los fotogramas y ganancias calculados a partir de los ticks originales. REAPER restauró los cambios en los fotogramas 24 000 y 30 000 en un proceso nuevo. Los 42 128 fotogramas PCM24 coincidieron con la referencia. La verificación sin conexión rechazó el desplazamiento de un punto por un fotograma. [Transferencia de automatización de ganancia](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="同じclapエフェクトの状態を2つのdawで復元"></a>
## Restaurar el mismo estado de efecto CLAP en dos DAW

REAPER y Transit guardaron el mismo estado de doce bytes del OSTFP y lo restauraron en procesos nuevos. El PCM24 de REAPER y el Float32 de Transit coincidieron exactamente con la referencia de ganancia 0,75 en 30 000 fotogramas estéreo. La matriz de adopción puede verificar de nuevo el audio de origen, el escaneo, el estado y las exportaciones. [Procedimiento de aceptación del estado nativo](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="代替wav付きostfpからネイティブエフェクトの状態を復元"></a>
## Restaurar el estado de un efecto nativo desde un OSTFP con audio alternativo

El receptor de referencia puede extraer el estado guardado si el escaneo del anfitrión incluye el ID del efecto. Transit duplicó el origen mono en ambas entradas del efecto CLAP y lo guardó con ganancia de 0,75. Los doce bytes de estado y los 30 000 fotogramas de salida coincidieron tras reabrir en otro proceso. El receptor rechazó la preparación nativa del caso con automatización lineal porque requiere asignación en el anfitrión. [Transferencia del estado nativo](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="dawprojectの書き出し前に省略と代替を確認"></a>
## Revisar omisiones y sustituciones antes de exportar DAWproject

La vista previa identifica la posición del clip y el WAV, enumera la información conservada en el OSTFP y señala la automatización incorporada al audio. Exportar con el hash de la revisión hace que se rechacen cambios. La revisión guardada se puede volver a verificar sin iniciar un DAW. [Revisión previa a la exportación](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="同じ代替音声を2つのdawで照合"></a>
## Comparar el mismo audio conservado en dos DAW

Transit abrió el DAWproject antiguo aceptado por Studio Pro, pero omitió un clip. Al mover la referencia de pista a la disposición actual, Transit colocó el mismo WAV, permitió mover el clip y deshacer el cambio, guardó la sesión y volvió a abrirla. La repetición compara el OSTFP, el WAV y el arreglo normalizado de ambas capturas, y conserva el hash del archivo que abrió cada anfitrión. [Procedimiento de recepción de DAWproject](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="異なるdawの出力構成で保存記録を再検証"></a>
## Volver a verificar registros con distintas configuraciones de salida de DAW

Un mismo verificador admite exportaciones mono y estéreo. Se comprobaron el audio y la posición de la captura mono Float32 anterior de Studio Pro y de la captura estéreo Float32 de Transit. La repetición de un DAWproject antiguo normaliza únicamente la referencia de pista. No se completó una nueva importación directa de la prueba de ganancia lineal en Studio Pro. [Instrucciones de verificación](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="直線ゲイン付きの代替wavをdawprojectで引き継ぐ"></a>
## Transferir el WAV alternativo con ganancia lineal mediante DAWproject

El verificador regenera el DAWproject a partir del OSTFP y el preset y comprueba las observaciones guardadas sin iniciar un DAW. Rechaza la sustitución del preset, el registro de deshacer, el ID del carril incorporado al audio o el medio guardado.

Se exportó el WAV alternativo verificado con preset obligatorio y ganancia lineal como un clip desde el fotograma 12 000 hasta el 42 000 a 48 kHz. Transit 0.7.6 lo importó directamente, deshizo su desplazamiento, guardó y reabrió el proyecto en otro proceso. El medio copiado coincidió exactamente con el PCM original. Ambos canales Float32 coincidieron con la referencia con ganancia de ruta de −3 dB, un error máximo de 1,09 × 10⁻⁸ y silencio fuera del clip. El OSTFP conserva la automatización editable y la referencia al preset. [Procedimiento de recepción de DAWproject](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="必須プリセット付きの代替wavを検証"></a>
## Verificación del WAV alternativo con preset obligatorio

Se añadió el caso de ganancia lineal con preset obligatorio a la matriz de conformidad. Se conservan los informes de ausencia y de discrepancia del hash. La repetición verifica los diagnósticos y las identidades del archivo original y del comprobante, y confirma que los rechazos no generaron un WAV. Las matrices anteriores se pueden volver a verificar con su alcance original.

Se comprobó la obtención del preset obligatorio y el WAV alternativo con ganancia lineal en una recepción sin el efecto nativo. Python y JavaScript rechazaron la ausencia y la discrepancia con códigos distintos y verificaron 30 000 fotogramas a 48 kHz con el preset correcto. El recurso externo verificado también se utiliza en el paquete en memoria para volver a renderizar. Esta prueba de referencia se ejecutó en Windows x64. Quedan pendientes otros sistemas y la apertura directa de OSTFP por DAW independientes. El siguiente paso es reutilizar estos datos y diagnósticos en las pruebas de aceptación nativas. [Pasos para reproducir](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="テンポ変更をまたぐ直線ゲインの代替wavを検証"></a>
## Verificar un WAV de respaldo con ganancia lineal y cambio de tempo

La ganancia lineal de los ticks de origen se asignó a los fotogramas de audio. Al duplicarse el tempo, la ganancia se mantuvo continua y su pendiente por muestra se duplicó. Los 30 000 fotogramas de Python y JavaScript coincidieron con el WAV de referencia calculado con enteros. Al editar solo el valor final, ambos detectaron la primera diferencia del WAV anterior en el fotograma 18 010. [Verificar el WAV de respaldo](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="ゲイン変化を含む代替wavをjavascriptと適合試験で再検証"></a>
## Revalidar en JavaScript y en conformidad el WAV con cambios de ganancia

JavaScript recalculó los cambios de ganancia a partir de la pista guardada y coincidió con las salidas Float64 y PCM16 verificadas por Python. Ambas implementaciones detectaron la primera diferencia en el fotograma 18 005 con el WAV anterior. La matriz de conformidad conserva en un grupo específico los resultados de guardado y reapertura de ambos DAW. [Verificar el WAV de respaldo](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="保存したゲイン変化まで含めて代替wavを照合"></a>
## Comprobar un WAV de respaldo con cambios de ganancia guardados

Si el escaneo no encuentra el efecto nativo, el receptor aplica la ganancia de entrada guardada antes del filtro y el retardo y compara 30 000 fotogramas del WAV de respaldo. Si se cambia únicamente el segundo valor de ganancia y se actualizan los hashes, rechaza el WAV anterior e identifica el primer fotograma diferente. [Verificar el WAV de respaldo](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="オートメーション付きostfpの静的代替レンダーを検出"></a>
## Detectar renderizados de respaldo estáticos en OSTFP con automatización

El receptor de respaldo con DSP estático detecta ahora la automatización guardada. La prueba añadió una pista de cambios escalonados de ganancia y actualizó los hashes del documento y del recibo. El receptor devolvió el ID y la ubicación de la pista sin exportar el WAV estático. La prueba conservó un WAV existente y se verificaron las capturas estáticas previas de dos DAW. [Verificar el WAV de respaldo](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="発音対象を失ったmidi-20書き出しも証跡に保持"></a>
## Conservar exportaciones MIDI 2.0 con direcciones de notas ausentes

Las exportaciones pueden coincidir antes de guardar y tras reabrir aunque se haya perdido la presión por nota. Si no se puede realizar el control de cambio de objetivo, se pueden conservar el clip original, las dos exportaciones y el proyecto nativo, y la consulta de capacidades indica el motivo. [Verificación de la exportación y reapertura](SDK_ADOPTION.md#exchange-the-audition-as-a-midi-20-clip-file)

<a id="独立clapホストのmidi-20対応宣言を確認"></a>
## Verificar la declaración MIDI 2.0 de un anfitrión CLAP independiente

El anfitrión de prueba se detuvo en la extensión de puertos de notas durante la activación. Una corrección local del registro del enlace externo permitió que el mismo complemento recibiera la declaración MIDI 2.0 del anfitrión. Ambas particiones, de 509 y 257 fotogramas, coincidieron con la referencia en el orden y el tiempo de siete paquetes UMP y en 8000 fotogramas estéreo. [Procedimiento de verificación de solo llamadas](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="独立clapホストライブラリのumpとpcmを照合"></a>
## Comparar UMP y PCM de una biblioteca anfitriona CLAP independiente

Una biblioteca anfitriona CLAP independiente entregó siete paquetes UMP en Windows x64. Los 8000 fotogramas estéreo coincidieron byte por byte con el anfitrión de referencia usando bloques de hasta 509 y 257 fotogramas. El manejador estándar carecía de declaración de capacidades y la verificación conservó ese diagnóstico. [Procedimiento de verificación de solo llamadas](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="ソング位置を提供しないclapホストのump試験を追加"></a>
## Añadir una prueba UMP para anfitriones CLAP sin transporte de canción

Se añadió la exportación UMP con posiciones de fotograma y la verificación de solo llamadas para bibliotecas anfitrionas. El anfitrión de referencia Windows x64 no proporcionó posiciones de canción. Coincidieron siete paquetes y 8000 fotogramas estéreo a lo largo de 16 llamadas. El guardado y la reapertura de proyectos DAW siguen cubiertos por la prueba independiente con posición de canción. [Procedimiento de verificación de solo llamadas](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="独立dawでmidi-10の発音と範囲外入力の無音を確認"></a>
## Verificar el sonido MIDI 1.0 y el silencio fuera de la ruta en un DAW independiente

Un DAW independiente en Windows x64 envió los mismos cinco mensajes MIDI 1.0 al instrumento simple y al instrumento MPE/MIDI 2.0 de alcance delimitado. Todas las llamadas se completaron y 6000 fotogramas estéreo de cada instrumento coincidieron byte por byte antes de guardar y tras reabrir. El instrumento simple sonó y el instrumento delimitado permaneció en silencio porque la entrada quedaba fuera de su ruta. [Procedimiento de captura y comparación](SDK_ADOPTION.md#use-one-instrument-with-configured-midi-20-and-mpe-routes)

<a id="独立dawのmidi-10配送を適合試験と能力照会に追加"></a>
## Añadir la entrega MIDI 1.0 de un DAW independiente a la aceptación y consulta de capacidades

Los registros MIDI 1.0 antes de guardar y tras reabrir se conservan con identificadores que permiten cotejarlos con el proyecto guardado. La consulta de capacidades informa por separado de la observación MIDI 1.0 en un DAW independiente, la ausencia de UMP en otro DAW, la entrega de UMP en el host de referencia y la reexportación de archivos. [Procedimiento de verificación de la entrega](SDK_ADOPTION.md#check-the-host-declaration-and-delivered-ump-independently)

<a id="midi-20の配送判定をコールバック境界まで照合"></a>
## Verificar la entrega MIDI 2.0 en los límites de bloque

El verificador CLAP coteja los desplazamientos con los límites reales de bloque. Dos ejecuciones del host de referencia coincidieron en los siete UMP y el PCM. En un DAW Windows x64 independiente, un proyecto nativo de control MIDI 1.0 entregó tres mensajes MIDI 1.0 antes y después de reabrir, y se rechazó como entrega MIDI 2.0. [Procedimiento de verificación de la entrega](SDK_ADOPTION.md#check-the-host-declaration-and-delivered-ump-independently)

<a id="midi-20の再書き出しで失われた情報を特定"></a>
## Identificar pérdidas en la reexportación de MIDI 2.0

Las exportaciones del DAW independiente antes de guardar y tras reabrir presentaron dos atributos Pitch 7.9 omitidos, dos mensajes Per-Note Management modificados y ocho paquetes de canal añadidos en cada caso. La nueva matriz registra los diagnósticos y también se verificó la evidencia anterior. [Comparar exportaciones MIDI 2.0](SDK_ADOPTION.md#exchange-the-audition-as-a-midi-20-clip-file)

<a id="auの直接試聴を441-khzと複数のブロック分割に拡張"></a>
## Ampliar la escucha directa de AU a 44,1 kHz y una segunda partición

Se verificaron los cuatro fotogramas de la captura anterior de macOS y el estado guardado. En Windows se calculó el PCM de referencia de las versiones original y con ganancia del detector editada a 44,1 y 48 kHz. El trabajo de macOS compara el PCM de cada OSTFP procesado en bloques de 512 y 257 fotogramas. [Verificación de la escucha directa de AU](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="windowsのコールバック証跡をsdk適合試験マトリクスに統合"></a>
## Integrar la evidencia de llamadas de Windows en la matriz de adopción

La matriz de adopción local conservó cuatro observaciones de CLAP y VST3 y las verificó tras trasladarla. La comparación de distribución comprueba el commit y la arquitectura de Windows y registra la evidencia aceptada con los resultados de ese sistema. [Incluir la evidencia en la matriz de adopción](SDK_ADOPTION.md#verify-the-windows-callback-evidence-bundle)

<a id="clapとvst3のコールバック証跡を配布検証に追加"></a>
## Añadir la evidencia de llamadas CLAP y VST3 a la verificación de distribución

El flujo de distribución Windows Debug agrupa los dos verificadores y complementos, cuatro registros de prueba y un comprobante con huellas SHA-256. Una compilación local nueva generó la evidencia y la verificó después de trasladarla. [Verificación de la evidencia de distribución](SDK_ADOPTION.md#verify-the-windows-callback-evidence-bundle)

<a id="vst3のサイドチェイン処理でコールバック内の資源使用を検証"></a>
## Verificar el uso de recursos de la cadena lateral VST3

El host de referencia Windows x64 midió 512 llamadas tanto a 44,1 kHz con 64 fotogramas como a 48 kHz con 256 fotogramas. El PCM coincidió con la referencia, incluido el último bloque corto. Durante el procesamiento no se observaron asignaciones ni liberaciones del CRT compartido ni aumentos en los contadores de E/S del proceso. [Verificación de las llamadas VST3](SDK_ADOPTION.md#observe-vst3-sidechain-callback-resources)

<a id="clapのサイドチェイン処理でコールバック内の資源使用を検証"></a>
## Verificar el uso de recursos de la cadena lateral CLAP

El host de referencia Windows x64 midió 512 devoluciones de llamada tanto a 44,1 kHz con 64 fotogramas como a 48 kHz con 256 fotogramas. El PCM coincidió con la referencia en ambos casos, sin asignaciones ni liberaciones observadas en el CRT compartido y sin aumentos en los contadores de E/S. Los plazos del dispositivo se comprueban en una prueba separada. [Verificación de recursos de la devolución de llamada](SDK_ADOPTION.md#observe-clap-sidechain-callback-resources)

<a id="441-khzでもvst3サイドチェインのマスターpcmを検証"></a>
## Verificar el PCM del máster de la cadena lateral VST3 a 44,1 kHz

Un DAW Windows x64 restauró VST3 desde una fuente mono a 44,1 kHz. Los 720 fotogramas de cada fase coincidieron con la referencia dentro de la tolerancia al conectar, desconectar, deshacer y reabrir en otro proceso. La prueba usó Dummy Audio y registró el alcance de la captura y la frecuencia medida. [Verificación a una segunda frecuencia de muestreo](SDK_ADOPTION.md#verify-a-master-capture-at-a-second-sample-rate)

<a id="2つ目のdawでvst3のモノ入力とプリセット復元を検証"></a>
## Verificar la entrada VST3 mono y la restauración del preset en un segundo DAW

Se usó un OSTFP mono con el mismo estado de componente VST3 para verificar restauración del preset, lectura, guardado, deshacer y reapertura. La importación y la desconexión fueron operaciones de deshacer distintas. La prueba comparó el panorama guardado y el PCM. [Pasos de verificación de la entrada mono y del preset](SDK_ADOPTION.md#prepare-a-reference-preset-and-verify-a-mono-vst3-host)

<a id="外部dawのvst3サイドチェインを保存して再検証"></a>
## Guardar y comprobar una cadena lateral VST3 en un DAW externo

La prueba restauró el estado del componente VST3 a partir del OSTFP original. El estado coincidió con la ruta activa, desconectada, deshecha y reabierta. Cada renderizado sin conexión y captura de proceso de 720 fotogramas quedó dentro de la tolerancia. [Restaurar y verificar VST3](SDK_ADOPTION.md#reopen-a-native-vst3-sidechain)

<a id="実測1441024フレームのブロックでpcmを比較"></a>
## Comparar el PCM con bloques observados de 144 y 1.024 fotogramas

El ajuste de 128 fotogramas produjo bloques observados de 144 y el ajuste de 1.024 produjo bloques de 1.024. En ambas particiones, las capturas del máster y del proceso en las fases activa, desconectada, de deshacer y de reapertura coincidieron en los 3.000 fotogramas. [Registros de bloques y comprobación](SDK_ADOPTION.md#compare-two-observed-master-block-partitions)

<a id="2つ目のdawで同じostfpのサイドチェインを復元"></a>
## Restaurar la misma cadena lateral OSTFP en un segundo DAW

La prueba restauró el estado CLAP desde el mismo OSTFP y comparó las capturas del máster y del proceso en las fases activa, desconectada, de deshacer y de reapertura. Los 3.000 fotogramas de cada fase coincidieron. [Pasos de comprobación con la posición en la línea de tiempo](SDK_ADOPTION.md#replay-a-second-host-with-a-timeline-aligned-master-capture)

<a id="プロセス収録と音声出力先の収録を個別に検証"></a>
## Verificar por separado la captura del proceso y la de la salida

Los 3.000 fotogramas de cada una de las tres capturas exclusivas del proceso coincidieron con la referencia. Las tres capturas exclusivas de la salida registraron entre 61 y 78 discontinuidades. El PCM máster coincidió en las seis pruebas. [Pasos de captura independiente](SDK_ADOPTION.md#run-the-two-observers-independently)

<a id="windowsの音声出力先を同時に観測"></a>
## Observar la salida de Windows en la misma prueba

Se añadió la captura simultánea de la toma máster, el proceso objetivo y la salida predeterminada. El máster coincidió en las seis pruebas guiadas por eventos. Las seis capturas de la salida indicaron discontinuidades. Hay que probar las dos capturas por bucle por separado. [Pasos para observar la salida](SDK_ADOPTION.md#observe-the-shared-endpoint-in-the-same-run)

<a id="マスター出力とプロセス収録を同じ再生で照合"></a>
## Comparar la salida máster y la captura del proceso durante la misma reproducción

La salida máster coincidió con la referencia OSTFP en seis procesos nuevos. Solo la captura del proceso quedó en silencio en las tres pruebas iniciadas tras la señal de disponibilidad. Ambas coincidieron en las tres iniciadas un segundo después. Esto sitúa la divergencia observada después de la toma del máster. [Comparación de capturas simultáneas](SDK_ADOPTION.md#compare-the-master-tap-and-the-process-capture)

<a id="再読込後のpcm不一致をパケット時刻と照合"></a>
## Comparar las discrepancias del PCM tras reabrir con el reloj de paquetes

En la discrepancia anterior, 75 fotogramas del 1824 al 1898 quedaron en silencio. En procesos nuevos, las tres reproducciones iniciadas justo tras la señal de captura lista difirieron. Las tres iniciadas un segundo después coincidieron. Los seis recibos indicaron cero discontinuidades y errores de marca de tiempo. [Verificación del reloj de paquetes](SDK_ADOPTION.md#compare-real-time-process-output-with-the-same-ostfp)

<a id="外部dawのリアルタイム出力をostfp参照値と照合"></a>
## Comparar la salida en tiempo real de un DAW externo con la referencia OSTFP

Un DAW externo para Windows x64 produjo capturas del proceso para las fases activa, desconectada, de deshacer y de reapertura en un proceso nuevo. La prueba comparó 3.000 fotogramas de cada captura con la referencia del OSTFP original. [Registros de captura y pasos de comprobación](SDK_ADOPTION.md#compare-real-time-process-output-with-the-same-ostfp)

<a id="外部dawのネイティブ取り込みを受入マトリクスで再検証"></a>
## Reverificar la importación nativa de un DAW externo en la matriz de adopción

La comprobación regenera las entradas y el PCM de referencia a partir del OSTFP original. Compara los WAV de las fases activa, desconectada, de deshacer y de reapertura, y vincula cada observación de enrutamiento a los hashes del proyecto DAW y del WAV. [Formato y pasos para volver a verificar la evidencia](SDK_ADOPTION.md#replay-the-native-host-saves)

<a id="sdkで開いたostfpから外部dawにサイドチェインを構成"></a>
## Reconstruir una cadena lateral en un DAW externo desde un OSTFP abierto con el SDK

El SDK comprobó el material y el estado del plug-in, y creó la sesión mediante las API de importación de audio, restauración y enrutamiento. El PCM con la ruta activa, desconectada, tras deshacer y tras reabrir en un proceso nuevo coincidió con la referencia calculada a partir del OSTFP original. [Instrucciones de preparación e importación](SDK_ADOPTION.md#reconstruct-the-selected-sidechain-through-native-host-apis)

<a id="dawproject受信後のサイドチェインを保存記録から再検証"></a>
## Reverificar la cadena lateral tras importar DAWproject

La matriz de adopción conserva la observación de enrutamiento del receptor y el proyecto guardado y el WAV de las cinco fases. La verificación recalcula el PCM a partir del OSTFP original y coteja cada archivo guardado con los hashes de la observación. [Formato de la evidencia y pasos de verificación](SDK_ADOPTION.md#replay-the-saved-dawproject-sidechain-route)

<a id="ostfpのサイドチェイン入力をdawproject経由で引き継ぎ"></a>
## Transferir las entradas de cadena lateral de OSTFP mediante DAWproject

La transferencia escribe la entrada del detector silenciada y registra la ruta original y el estado del complemento en la vista previa. Un DAW externo de Windows abrió el DAWproject, configuró el detector, guardó el proyecto y comprobó Deshacer y la reapertura. Las cinco exportaciones coincidieron con la referencia PCM derivada del OSTFP. [Pasos de conversión y aceptación](SDK_ADOPTION.md#hand-the-selected-sidechain-inputs-to-a-dawproject-receiver)

<a id="3形式のostfp直接試聴を保存して再検証"></a>
## Guardar y volver a verificar la escucha directa de OSTFP en tres formatos

La matriz distingue el PCM medido de CLAP y VST3 del PCM de referencia de AU. Reconstruye los recursos, el reloj y el estado a partir del OSTFP original y verifica las pruebas sin ejecutables. [Guardar y volver a verificar las pruebas](SDK_ADOPTION.md#replay-retained-direct-auditions)

<a id="ostfpの直接試聴をau参照ホストへ接続"></a>
## Conectar la escucha directa de OSTFP al host AU de referencia

El receptor comprueba las entradas y la salida mono a 48 kHz y el puerto detector. Vuelve a leer la lista de propiedades antes de enviar el PCM. Cuatro muestras de la grabación anterior de macOS coincidieron con la referencia calculada. La ruta nueva de AU sigue pendiente de una ejecución nativa. [Procedimiento de aceptación de AU](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="ostfpの直接試聴をvst3参照ホストへ接続"></a>
## Conectar la escucha directa de OSTFP al host VST3 de referencia

En Windows se leyó de nuevo el estado guardado y se escucharon mono a 48 kHz y estéreo a 44,1 kHz con un detector mono. También se escuchó la edición de ganancia del detector y se comprobó que conservaba la entrada de programa y el estado del complemento. [Procedimiento de aceptación de VST3](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="ostfpを直接開いてサイドチェインの試聴を準備"></a>
## Abrir OSTFP directamente para preparar una escucha de cadena lateral

El SDK resolvió los recursos, el estado guardado, los puertos y la posición en la partitura, y alimentó al host CLAP de referencia desde memoria. Tres casos a 44,1 y 48 kHz coincidieron byte por byte con el PCM previo. Se rechazaron los puertos incompatibles y los recursos ausentes en rutas activas antes de reproducir. [Pasos de escucha con el host de referencia](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="共有ostfp由来のdaw計測を受入マトリクスに収録"></a>
## Guardar las mediciones de DAW del OSTFP compartido en la matriz de aceptación

Se guardaron las entradas del detector, el PCM del procesador y de la grabación, y los tiempos de las llamadas de dos DAW. Las pruebas quedan vinculadas al OSTFP original de los tres formatos y pueden volver a verificarse tras mover la carpeta sin iniciar complementos. [Guardar y verificar los registros de medición](SDK_ADOPTION.md#retain-the-projected-daw-captures-in-the-acceptance-matrix)

<a id="共有ostfp由来のサイドチェイン入力を2つのdawで計測"></a>
## Medir las entradas de cadena lateral del OSTFP compartido en dos DAW

Se expandieron las entradas CLAP guardadas a WAV de 3.000 fotogramas. Dos DAW independientes capturaron las llamadas, el detector y el PCM de salida. En ambos casos, la salida del procesador y la grabación independiente del DAW coincidieron byte por byte. [Preparar WAV y medir](SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws)

<a id="共有ostfpを別の参照ホストで再計測して照合"></a>
## Cotejar el OSTFP compartido en un segundo host de referencia

Los cuatro casos originales ya se pueden reabrir y volver a capturar byte por byte. La comparación de aceptación comprueba el estado guardado y los materiales de origen, y compara el PCM de los formatos ejecutados en ambos receptores. Se añadió un paso de CI para comprobar la cobertura nativa de Windows y macOS. La verificación local utilizó dos capturas en Windows. [Pasos para la comparación entre hosts](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="3形式の共有サイドチェイン試験を受入マトリクスに収録"></a>
## Añadir a la matriz de aceptación la prueba de cadena lateral de tres formatos

La matriz conserva las rutas, los cambios de ganancia y el PCM del OSTFP compartido. Se puede volver a verificar tras mover la carpeta sin cargar complementos. Distingue las nuevas capturas de CLAP y VST3 de los valores de referencia de AU comprobados contra una captura anterior. [Volver a verificar la matriz de aceptación](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="clapvst3auで1つのサイドチェイン検出素材を共有"></a>
## Un detector de cadena lateral compartido por CLAP, VST3 y AU

Comprobamos los puertos de los tres formatos en un mismo OSTFP. Python y JavaScript confirmaron que al cambiar solo la ganancia del detector VST3 o AU se conservan las demás rutas y los estados guardados, y que se puede restaurar el OSTFP original byte por byte. Volvimos a capturar CLAP y VST3 en Windows. Los valores AU se cotejaron con la captura de macOS existente. Falta probar una nueva ejecución con el OSTFP compartido. [Proyecto compartido y pasos de verificación](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="clapvst3auのサイドチェイン記録を形式別に再検証"></a>
## Verificar las capturas de sidechain de CLAP, VST3 y AU por formato

Los anfitriones de referencia CLAP y VST3 en Windows volvieron a procesar el OSTFP compartido y comprobaron la edición de ganancia VST3 y la reapertura del original. Se verificó la ruta y PCM de una captura AU separada. La matriz conserva los puertos y rechazos de cada formato. [Formato de captura y pasos de verificación](SDK_ADOPTION.md#retain-sidechain-evidence-by-plug-in-format)

<a id="サイドチェイン計測アダプターをソースから再現"></a>
## Reproducir el adaptador de sidechain desde el código fuente

Se compilaron desde la misma fuente las variantes Portable DSP y escalar independiente y se probaron otra vez en dos DAW. Los valores del detector y el PCM coincidieron con la referencia. La salida posterior del anfitrión coincidió byte por byte con la del plug-in. [Compilar y probar el adaptador de referencia](SDK_ADOPTION.md#build-the-detector-adapter-from-source)

<a id="オートメーションの処理境界で検出入力を直接計測"></a>
## Medir directamente el detector en un límite de automatización

Dos DAW registraron 3 000 fotogramas cada uno del detector antes y después de la ganancia y coincidieron con la referencia OSTFP. El punto en el fotograma 5120 quedó al inicio de una llamada en un DAW y de un subbloque DSP en el otro. [Instrucciones de captura y revisión](SDK_ADOPTION.md#observe-the-detector-at-an-automation-boundary)

<a id="サイドチェインのdaw記録を受入マトリクスに追加"></a>
## Agregar capturas de sidechain de DAW a la matriz de adopción

El sidechain medido en dos DAW se puede revisar con el detector reconstruido desde el OSTFP y los tramos de procesamiento observados. Se registra el fotograma de origen, la muestra esperada del detector y la ganancia al inicio de cada tramo. [Formato de captura y pasos de verificación](SDK_ADOPTION.md#retain-sidechain-playback-in-the-adoption-matrix)

<a id="保存済みゲインのdaw記録を受入マトリクスで再検証"></a>
## Revisar las capturas de ganancia guardada en la matriz de adopción

Se guardaron tres bucles a 48 kHz y una exportación a 96 kHz con las versiones de SDK y ABI C. Tras trasladar la carpeta se verificaron 102 archivos sin iniciar un DAW. Se rechazaron cambios en el WAV, PCM, tiempos y ABI incluso tras recalcular los resúmenes del inventario. [Formato de captura y pasos de verificación](SDK_ADOPTION.md#retain-independent-daw-captures-in-the-adoption-matrix)

<a id="ブロック途中のclap位置通知でゲインとdsp状態を復元"></a>
## Restaurar la ganancia y el estado DSP con un cambio CLAP dentro del bloque

El anfitrión de referencia envió saltos dentro de llamadas de ocho fotogramas a 48 y 96 kHz. El PCM coincidió. Un evento fuera del bloque se rechazó antes de cambiar audio o estado. Se midieron 520 llamadas por frecuencia sin aumento de los contadores de memoria del CRT compartido ni de E/S. También pasaron dos DAW con bloques divididos. [Reproducir la prueba de conformidad](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="ブロック長で割り切れないループのclap通知を検証"></a>
## Verificar la señalización CLAP con un bucle que no es múltiplo del bloque

Con un bucle de 24 144 fotogramas a 48 kHz, los dos DAW dividieron las llamadas y reprodujeron el PCM previsto. Uno también comunicó los límites en segundos. El verificador distingue inicios de bloque, eventos internos, límites en segundos y datos ausentes. [Reproducir la prueba de conformidad](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="ループ境界で保存済みゲインとdspの履歴を検証"></a>
## Verificar la ganancia guardada y el historial DSP en los límites del bucle

Dos DAW reprodujeron un bucle a 48 kHz con dos vueltas por tamaño de bloque de 144, 480 y 1024 fotogramas. El PCM coincidió con la salida esperada al restaurar la ganancia y borrar el historial en cada salto. Los anfitriones no invocaron el reinicio CLAP en las vueltas. [Reproducir la prueba de conformidad](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="実dawの96-khz書き出しで保存済みゲインを照合"></a>
## Verificar la ganancia guardada en una exportación de DAW a 96 kHz

Un DAW de Windows aplicó los cambios del OSTFP con bloques de 144 y 1024 fotogramas. Los 192 000 fotogramas coincidieron en la captura Float32 y en el WAV PCM24. El tiempo de exportación se registró por separado. Queda pendiente la reproducción por hardware a 96 kHz. [Reproducir la prueba de conformidad](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインの音声処理でメモリー確保とioを計測"></a>
## Medir asignaciones y E/S durante el procesamiento de ganancia guardada

Se midieron 516 llamadas por frecuencia a 48 y 96 kHz en el anfitrión de referencia de Windows. El PCM coincidió durante saltos y reinicios. Los contadores de asignación, liberación y E/S no aumentaron. La calibración detectó una lectura síncrona y las operaciones de memoria. [Reproducir la prueba de conformidad](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインを再生中のシークで復元"></a>
## Restaurar la ganancia guardada al saltar durante la reproducción

Dos DAW saltaron al fotograma 64 800 a 48 kHz. El audio capturado coincidió con la salida esperada al restaurar la ganancia y limpiar el historial del filtro y del retardo. Uno emitió un reinicio CLAP y el otro sólo cambió la posición. [Reproducir la prueba de conformidad](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインを2つのdawのclapコールバックで検証"></a>
## Verificación de la ganancia guardada en dos DAW con CLAP

En dos DAW a 48 kHz, los 96 000 fotogramas estéreo tras el filtro y el retardo coincidieron con lo esperado para bloques de 144, 480 y 1024. Un cambio cayó en el inicio del segundo bloque de 144 fotogramas. [Preparar la entrada y repetir la verificación](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)
