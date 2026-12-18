<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-017.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-017.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-017.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-017.md)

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

[Todos los registros](PROGRESS.md) · 1601–1700

<a id="独立cアプリでサイン波の単音音源を使う"></a>
## Usar una voz sinusoidal monofónica en una aplicación C++ independiente

Desde develop cf3010cb, Portable DSP incluye una voz monofónica `SineVoice` activada por eventos de nota. Con Clang 23.1.6 en Windows pasaron 11 CTest de biblioteca y cinco de una aplicación independiente con la biblioteca instalada. Coincidieron ocho muestras de ambos canales: 0, 0,5, 0, −1, 0, 0,5, 0, 0. Se comprobaron procesamiento dividido, variación de frecuencia durante la nota, ignorar el fin de una nota anterior, reinicio y conservar estado ante eventos inválidos. [API del instrumento y ejemplo en cuatro idiomas](../sdk/portable-dsp/README.md#standalone-sine-voice)

Esta etapa usó salida C++ entrelazada. Después se escribiría directamente en búferes por canal y se verificarían los eventos de nota de entrada de un instrumento CLAP. El lanzamiento formal seguía en pausa.

<a id="melodybassrhythmを一つのフレーズに反映する"></a>
## Aplicar Melody, Bass y Rhythm como una sola Phrase

Desde develop 37097efa, la API Phrase genera y coteja tres candidatos vinculados a un Core y compás. El ejemplo añadió cuatro notas principales, tres de bajo y 12 golpes a clips distintos. Las salidas idénticas de 2891 bytes no dieron diagnósticos de Core Validator. Si el llamador modifica su entrada durante la ejecución de un Provider externo, se conserva la fuente capturada. Una entrada obsoleta, partes alteradas, pistas o ID duplicados, distintos compases o el exceso de capacidad rechazan toda la aplicación. En Windows pasaron 110 pruebas SDK de JavaScript y 97 de Python. [API Phrase y ejemplo en cuatro idiomas](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Phrase opera sobre tres clips en Core independiente. Después se implementaría un componente de instrumento monofónico en Portable DSP independiente que iniciara y apagara notas en cuadros especificados. El lanzamiento formal seguía en pausa.

<a id="同じ小節に3パートを配置できることを確認する"></a>
## Verificar tres partes dentro de un mismo compás

Desde develop 6d3a4271, el diseño de Phrase en cuatro idiomas vincula Melody, Bass y Rhythm a un Core de origen y un compás de 4/4. Ambos SDK leyeron cuatro notas principales, tres de bajo y 12 golpes desde Source Tick 1920 en la muestra combinada. Core Validator leyó la entrada y los 2891 bytes de salida sin diagnósticos. Los primeros Ticks relativos a los clips fueron 240, 480 y 480 con la misma posición en la canción. [Posiciones y entrada de las tres partes](../../../MUSIC_GENERATION_ENGINE.es.md#first-phrase-generator)

Después se implementaría una API Phrase que revalidara cada parte contra los mismos bytes de origen y devolviera Core solo cuando todas fueran válidas. Portable DSP independiente continuaría por separado. El lanzamiento formal seguía en pausa.

<a id="選んだドラムキットでオフラインのビートを生成する"></a>
## Generar un ritmo sin conexión con el kit de batería seleccionado

Desde develop f84687cb, ambos SDK generan y aplican un compás con los Sound Slot del kit elegido. El ejemplo tiene 12 eventos de bombo, caja y charles. Los resultados de 1919 bytes coincidieron sin diagnósticos de Core Validator. Se comprobaron el orden del Provider, golpes duplicados del mismo slot, sonidos ajenos al kit, ID de kit duplicados, rejillas incompatibles con Ticks enteros, zonas protegidas, candidatos alterados y partituras obsoletas. En Windows pasaron las 108 pruebas SDK de JavaScript y 95 de Python. [API y ejemplos en cuatro idiomas](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

La operación cubre 4/4 fijo en Core independiente y tres Sound Slot explícitos. Después se comprobaría cómo cotejar Melody, Bass y Rhythm en un mismo compás y aplicarlos como una Phrase. El lanzamiento formal seguía en pausa.

<a id="rhythm-generator用のキットとノートの形を確認する"></a>
## Comprobar el kit y las notas de Rhythm Generator

Desde develop b5e3a2bc, el diseño de 4/4 en cuatro idiomas usa un kit explícito y tres Sound Slot. Ambos SDK leyeron las mismas posiciones e ID en el ejemplo manual PPQ 480 con dos golpes de bombo, dos de caja y ocho de charles. Se conservaron golpes simultáneos. Core Validator leyó la entrada vacía y el ejemplo sin diagnósticos. [Diagrama de notas y partitura de entrada](../../../MUSIC_GENERATION_ENGINE.es.md#first-rhythm-generator)

Después se implementaría en ambos SDK un Provider sin conexión y una API de aplicación para comprobar slots ajenos al kit, golpes duplicados y el intervalo seleccionado. El lanzamiento formal seguía en pausa.

<a id="独立clapリミッターからホストへ先読み遅延を返す"></a>
## Notificar al host la latencia del limitador CLAP independiente

Desde develop c41d789e, la compilación CLAP opcional incorpora un limitador estéreo que usa solo Portable DSP instalado. Clang 23.1.6 en Windows con CLAP 1.2.7 pasó cuatro CTest. Notificaciones, consultas y salida coincidieron en 48 cuadros a 48 kHz y 45 a 44,1 kHz. Se comprobaron reactivación con la misma latencia, reintento de un cuadro fallido, reinicio y procesamiento en el mismo búfer. clap-validator 0.4.1 registró 18 aprobadas, 26 omitidas y cero fallos o avisos. [Notificación e implementación de latencia en cuatro idiomas](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

Quedaban sin verificar la compensación de latencia y el rendimiento en tiempo real en DAW de producción. Después se verificaría un Rhythm Generator mínimo con un kit de batería explícito de Core y un clip vacío. El lanzamiento formal seguía en pausa.

<a id="選んだクリップにオフラインでベースを生成する"></a>
## Generar bajo sin conexión en un clip seleccionado

Desde develop 5349dd4a, TypeScript/JavaScript y Python pueden proponer y aplicar bajo a un clip seleccionado. El ejemplo PPQ 480 genera una blanca y dos negras. Las salidas de 1332 bytes coincidieron sin diagnósticos de Core Validator. Se comprobaron Providers propios, quintas disminuidas, solapamiento con música existente o zonas protegidas, partituras obsoletas y candidatos alterados. En Windows pasaron las 106 pruebas SDK de JavaScript y 93 de Python. [API y ejemplos en cuatro idiomas](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

La generación cubre un compás fijo de 4/4 en Core independiente. Después se diseñaría y probaría la notificación al host de cuadros de anticipación desde un adaptador CLAP independiente. El lanzamiento formal seguía en pausa.

<a id="オフラインベース生成の最初のスコア構造を確認する"></a>
## Comprobar la estructura inicial de la partitura para bajo sin conexión

Desde develop aa771dd2, el diseño en cuatro idiomas coloca fundamental, quinta y fundamental en un clip de bajo existente. Ambos SDK volvieron a leer el ejemplo manual de PPQ 480: alturas 36, 43 y 36 e intervalos Source Tick 1920–2880, 2880–3360 y 3360–3840. Las posiciones guardadas en el clip son 240, 1200 y 1680. Se conservó la pista principal y Core Validator leyó entrada y salida sin diagnósticos. [Diseño y partitura de entrada](../../../MUSIC_GENERATION_ENGINE.es.md#first-bass-generator)

Después se generaría y aplicaría el patrón mediante un Provider en ambos SDK, reutilizando selección y validación de clips. La notificación de latencia por un complemento de Portable DSP se verificaría por separado. El lanzamiento formal seguía en pausa.

<a id="ローカルmcpから先読みしたwavを出力する"></a>
## Exportar un WAV procesado con anticipación desde MCP local

Desde develop c9d7c7f8, el servidor local PCM16 ofrece anticipación. En Windows se comprobó el descubrimiento con la DLL actual y dos anteriores. Con dos cuadros de anticipación, MCP y la CLI directa devolvieron el mismo JSON y WAV idénticos con distintos tamaños de bloque. Se rechazaron capacidad insuficiente, anticipación inválida y sobrescritura. [Argumentos y respuestas de MCP en cuatro idiomas](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

Quedaban sin verificar la notificación de latencia al host de complementos y el rendimiento en tiempo real. Las cuatro guías cubrían la función, con entradas de catálogo pendientes para regenerarlas. Después se verificaría un compás de 4/4 en una pista de bajo independiente en Core existente. El lanzamiento formal seguía en pausa.

<a id="pcm16-wavの先読み遅延を補正する"></a>
## Compensar la latencia de anticipación en WAV PCM16

Desde develop cb1903e8, el comando WAV independiente admite anticipación. Quita el silencio inicial y coloca al final el audio drenado. En Windows pasaron siete pruebas específicas y 20 de E/S compartida. Los WAV estéreo coincidieron con bloques de 1, 2, 3 o 5 cuadros. Se mantuvo la longitud de entradas vacías o más cortas que la latencia y se rechazaron WAV truncados, capacidad insuficiente y destinos existentes. [Comando WAV y ejemplos de salida en cuatro idiomas](../sdk/portable-dsp/README.md#limit-wav-lookahead)

Después se añadiría una operación de anticipación al MCP local opcional y se comprobarían la paridad con la CLI y la detección con bibliotecas antiguas. El lanzamiento formal seguía en pausa.

<a id="既存ostfpにメロディーを反映する"></a>
## Aplicar una melodía a un OSTFP existente

Desde develop 66a97869, TypeScript/JavaScript y Python pueden aplicar el candidato melódico de un clip a un OSTFP con rutas de mezcla y adjuntos. Ambos SDK dieron salidas idénticas de 3931 bytes y Validator en modo OSTFP 2.0 no emitió diagnósticos. Se conservó la parte de la partitura ajena al clip, se actualizaron referencias de Production y Manifest y se mantuvieron el adjunto de texto y las rutas. Se verificó el rechazo de OSTFP y partituras fuente obsoletos y de proyectos con Audio Model. En Windows pasaron las 104 pruebas SDK de JavaScript y 91 de Python. [API, ejemplos y muestra OSTFP](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

La implementación admite Production con solo rutas de mezcla. Quedaron sin verificar la reevaluación de Expression, DSP, audio de producción y estado de complementos y la conexión con IA externa. Después se añadiría la salida WAV PCM16 con compensación de latencia al Portable DSP independiente. El lanzamiento formal seguía en pausa.

<a id="独立したpythonアプリから先読みリミッターを使う"></a>
## Usar un limitador con anticipación desde una aplicación Python independiente

Desde develop 310b18e6, un ejemplo con anticipación llama a la biblioteca C instalada mediante ctypes de Python. Pasaron siete pruebas en Windows. El ejemplo coincidió con C++ con dos cuadros de latencia y dos de drenaje. Las DLL antiguas mantienen la anticipación cero e informan de símbolos de anticipación ausentes. Pasaron cuatro pruebas del compresor. La prueba opcional con una DLL anterior al compresor quedó pendiente. [Instrucciones y ejemplos de Python en cuatro idiomas](../sdk/portable-dsp/README.md#python-limiter-lookahead)

La anticipación en WAV PCM16 requiere eliminar la latencia inicial y drenar al final. Después, Music Generation revisaría las referencias y documentos auxiliares para aplicar una melodía a un OSTFP existente. El lanzamiento formal seguía en pausa.

<a id="独立したcアプリから先読みリミッターを使う"></a>
## Usar un limitador con anticipación desde una aplicación C independiente

Desde develop e1a5fd5e, la ABI C 1 permite crear con anticipación, consultar la latencia y drenar. Clang 23.1.6 en Windows pasó diez CTest de biblioteca y uno de un consumidor C que solo usa archivos instalados. Se comprobaron dos cuadros de anticipación, drenaje dividido, conservación del búfer ante errores y procesamiento tras reiniciar. La DLL conservó 26 símbolos y añadió tres. [Guía de la API C en cuatro idiomas](../sdk/portable-dsp/README.md#c-abi-limiter-lookahead)

Los ejemplos de Python y WAV admitían anticipación cero. La notificación de latencia al host y el rendimiento en tiempo real quedaban sin verificar. Después se aplicaría el mismo contrato a Python independiente y se revisarían las actualizaciones de referencias al aplicar una melodía a un OSTFP existente. El lanzamiento formal seguía en pausa.

<a id="独立portable-dspで先読みリミッターを使う"></a>
## Usar un limitador con anticipación en Portable DSP independiente

Desde develop 7a5bb6ce, el limitador C++ incorpora latencia explícita, un límite de memoria del historial al prepararlo y una API para drenar el audio restante. Clang 23.1.6 en Windows pasó diez CTest de biblioteca y cuatro del consumidor de la biblioteca instalada. El ejemplo estéreo coincidió con dos cuadros de latencia y dos de drenaje. Se comprobaron procesamiento dividido, entrada corta, reintento tras entrada inválida y la anticipación cero existente. [Instrucciones y ejemplos en cuatro idiomas](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

Quedaban sin verificar la notificación de latencia al host y el rendimiento en tiempo real. Después se añadirían a la ABI C la creación con anticipación, la consulta de latencia y el drenaje, con un consumidor en C que solo usara los archivos instalados. El lanzamiento formal seguía en pausa.

<a id="既存クリップに1小節のメロディーを作る"></a>
## Generar un compás de melodía en un clip existente

Desde develop 171369ba, TypeScript/JavaScript y Python incorporan una API para generar y comprobar un compás melódico. El ejemplo escribe MIDI 60, 64, 67 y 64 de un acorde en posiciones relativas al clip. Ambos SDK produjeron archivos Core idénticos de 1401 bytes y Validator no emitió diagnósticos. Se probaron otro Provider, regiones protegidas, un original obsoleto, alturas alteradas, notas superpuestas en otros clips, pistas y clips posteriores y la omisión de velocidad no especificada. En Windows pasaron 103 pruebas de JavaScript y 90 de Python y, tras la corrección final, ocho específicas por lenguaje. [API y ejemplos en cuatro idiomas](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

Esta etapa se verificó con Core independiente. Después se comprobarían la latencia de anticipación y el drenaje al terminar la entrada para el uso de Portable DSP independiente en complementos y otras aplicaciones. El lanzamiento formal seguía en pausa.

<a id="既存クリップにメロディーを生成する設計を検証する"></a>
## Validar el diseño para generar una melodía en un clip existente

Desde develop 300f434a se documentó en cuatro idiomas el diseño para añadir un compás de notas a un clip melódico existente. Ambos SDK leyeron la salida manual: los desplazamientos 480, 1440, 2400 y 3360 desde el inicio 3360 del clip dieron Source Tick 3840, 4800, 5760 y 6720. Validator leyó el original y la salida sin diagnósticos. Se conservó la pista de acompañamiento. La API de generación quedaba para el paso siguiente. El lanzamiento formal seguía en pausa. [Archivos y propuesta de generación](../../../MUSIC_GENERATION_ENGINE.es.md#first-melody-generator) · [Core de entrada](../../../../examples/sdk/melody-clip.ostf)

<a id="ローカルmcpでwavの上限を指定する"></a>
## Fijar el techo de un WAV mediante MCP local

Desde develop cae7ab00, el servidor MCP opcional puede ejecutar el limitador WAV independiente. En Windows, MCP con bloques de un cuadro y la CLI con tres escribieron WAV idénticos byte a byte. Se comprobaron el techo de −1 dBFS, el rechazo de ajustes inválidos y de sobrescritura y la ausencia de la herramienta con dos bibliotecas antiguas. Pasaron las comprobaciones de compresión y medición. Después se revisarían los contratos de clips melódicos y notas de Core con un ejemplo mínimo sin conexión. El lanzamiento formal seguía en pausa. [Argumentos y resultados de MCP](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

<a id="pcm16-wavに書き出してもピーク上限を守る"></a>
## Respetar el techo de pico al exportar WAV PCM16

Desde develop 54c5d2fc, un comando WAV PCM16 usa el limitador independiente. La amplitud entera a −1 dBFS llega a 29 204 y el redondeo respeta el techo. En Windows pasaron cuatro pruebas del limitador y 20 de E/S WAV compartida. Se comprobó PCM idéntico con bloques de 1, 2, 3 y 5 cuadros, ambos extremos a 0 dBFS, silencio a −120 dBFS, WAV vacío, entrada truncada y rechazo de sobrescritura. Después se añadiría a MCP local y se compararía con la CLI. El lanzamiento formal seguía en pausa. [Comando y ajustes de WAV](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

<a id="pythonから独立リミッターを呼び出す"></a>
## Llamar al limitador independiente desde Python

Desde develop 25f56fd8, un ejemplo de la biblioteca estándar de Python llama al limitador instalado mediante la ABI C. Pasaron cuatro pruebas en Windows. Dividir bloques mantuvo la salida y un infinito en la segunda parte de un bloque conservó búfer y ganancia. También se verificaron el reinicio, los identificadores cerrados y los símbolos ausentes de ABI 1 anterior. Pasaron cinco pruebas del compresor y el código Python de la guía en cuatro idiomas. Después se aplicaría a WAV PCM16 para verificar el techo tras cuantizar. El lanzamiento formal seguía en pausa. [Código Python y errores](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

<a id="独立リミッターをc-abiから使う"></a>
## Usar el limitador independiente mediante la ABI C

Desde develop ec5a2286, la ABI C opcional versión 1 incorpora cuatro funciones del limitador. En Windows pasaron diez pruebas nativas y de C y una prueba de un proyecto C con la DLL instalada. Se añadieron cuatro funciones a las 22 existentes. Los ajustes inválidos conservan el puntero de salida y los errores numéricos, el audio y el estado de atenuación. El ejemplo C de la guía en cuatro idiomas devolvió 0,5 y −1. [Ejemplo de la ABI C](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

Para 02620d66 pasaron el DSP independiente de Ubuntu y la distribución en Windows y macOS. La distribución en Ubuntu se detuvo en la comprobación de traducciones existente. Después se probaría la ABI C instalada con ctypes de Python para verificar la detección de bibliotecas antiguas, la división en bloques y la conservación de búferes ante errores. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47459621676)

<a id="独立cでサンプルピークを制限する"></a>
## Limitar picos de muestra en C++ independiente

Desde develop 02620d66, la biblioteca C++ independiente incluye un limitador de picos de muestra sin anticipación. La ganancia compartida se mantiene en el cuadro siguiente y la salida coincide entre la disposición entrelazada y por canal. El procesamiento evita asignaciones y conserva el audio y la ganancia cuando se rechaza un bloque por datos numéricos inválidos o por solapamiento de búferes de salida. Clang en Windows superó diez pruebas nativas y de C y tres pruebas de C++ independientes con la biblioteca instalada. Después se expondría el limitador a otros lenguajes mediante la ABI C. El lanzamiento formal seguía en pausa. [Ajustes y ejemplo estéreo](../sdk/portable-dsp/README.md#sample-peak-limiter)

<a id="自然短音階でオフライン和声を生成する"></a>
## Generar armonía sin conexión en menor natural

Desde develop c6e65aa1, TypeScript/JavaScript y Python pueden generar cuatro compases de armonía en menor natural. En la menor, terminar en el quinto grado da Am, F, Bdim, Em. Se comprobaron y conservaron Key y Harmony Scale con intervalo, y se rechazaron los candidatos en conflicto con una Scale menor armónica. El modo se pasa al Provider. Se mantuvo la opción mayor predeterminada. En Windows se verificaron ambos ejemplos que abren un OSTFP existente, las 101 pruebas de JavaScript, las 88 de Python y el índice de API en cuatro idiomas. [Selección de modo y ejemplo ejecutable](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Para c6e65aa1 pasaron el DSP independiente de Ubuntu y la distribución en Windows y macOS. La distribución en Ubuntu se detuvo en la comprobación de traducciones existente. Después se añadiría un limitador de picos de muestra sin anticipación al entorno independiente de Portable DSP en C++. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47458677510)

<a id="別のmcp接続で圧縮前後を測る"></a>
## Medir antes y después de comprimir mediante conexiones MCP separadas

Desde develop 00d69f13, un cliente externo comprime un WAV en una conexión MCP local y mide el mismo intervalo de entrada y salida en otra. En Windows se recalcularon desde el PCM el pico y RMS de cada canal y se verificaron un tramo final corto y un WAV vacío. En los dos primeros cuadros del canal izquierdo, el pico pasó de 1 a 0,5 y el RMS de aproximadamente 0,790569 a 0,401764. Colocar los dos archivos de ejecución LLVM-MinGW existentes junto al binario de pruebas de Windows resolvió el problema anterior de arranque del inspector. Después se comprobaría la generación de cuatro compases con una tonalidad menor existente en Core. El lanzamiento formal seguía en pausa. [Ejemplo de medición y gráfico](../sdk/portable-dsp/README.md#measure-wav-compression)

<a id="オフライン和声の最後のコードを指定する"></a>
## Elegir el acorde final de la armonía sin conexión

Desde develop 33e3e8f0, la generación armónica de cuatro compases de TypeScript/JavaScript y Python admite `ending`. En do mayor, el cierre en la tónica da C, F, G, C y el enlace sobre la dominante da C, Am, Dm, G. La opción explícita llega al Provider y se comprueba el grado final de sus candidatos externos. La reaplicación también comprueba la opción. Los ejemplos que abren un OSTFP existente verificaron el resultado en la dominante en ambos lenguajes. Se actualizaron la guía de uso y el índice de API en cuatro idiomas. [Ejemplo de armonía y API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Los trabajos de distribución de 33e3e8f0 en Windows y macOS verificaron las pruebas corregidas de OSTFP existentes en distribuciones aisladas. El DSP independiente de Ubuntu pasó, incluidas dos conexiones MCP, y la distribución de Ubuntu se detuvo en la comprobación de traducciones existente. Después se enlazaría la compresión local con la medición de WAV para comparar picos y RMS en el mismo intervalo. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47457154798)

<a id="ローカルmcpからpcm16-wavを圧縮する"></a>
## Comprimir WAV PCM16 mediante MCP local

Desde develop 764124df, el servidor MCP local para PCM16 ofrece el compresor independiente. En Windows se verificaron el descubrimiento con una biblioteca compatible, la ausencia de la herramienta con una biblioteca anterior de ABI 1, los esquemas de entrada y salida y la conservación de los archivos existentes y del original. MCP procesó un cuadro por bloque y la CLI directa tres, con WAV idénticos byte a byte. El proceso separado que inspecciona WAV agotó el tiempo al finalizar en Windows local y la prueba combinada quedó pendiente. [Ejemplo de MCP local](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

En la distribución de Windows de 764124df, la prueba comparaba el Core original del ZIP con una copia extraída por Git que tenía finales de línea distintos. Las pruebas de JavaScript y Python se corrigieron para usar los bytes reales del miembro del ZIP. Para a6285558 pasaron las comprobaciones de distribución en Windows y macOS y la independiente en Ubuntu. La distribución en Ubuntu se detuvo en la comprobación de traducciones existente para ambos commits. Después se añadirían los destinos de cadencia y la validación de candidatos del Provider a la armonía sin conexión. El lanzamiento formal seguía en pausa. [CI de 764124df](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47456105219) · [CI de a6285558](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47454528539)

<a id="既存ostfpに和声候補を適用する"></a>
## Aplicar candidatos armónicos a un OSTFP existente

Desde develop a6285558, TypeScript/JavaScript y Python permiten aplicar candidatos armónicos a un OSTFP 2.0 existente. Se cotejan el ZIP y su Core por separado y se actualizan la referencia de Production Session y el hash del Manifest. El ejemplo conservó los bytes adjuntos, los ajustes de producción y los vínculos de recursos. Se rechazaron por obsoletos otro ZIP con el mismo Core y un candidato generado con otro Core. Un proyecto legible con Audio Model requería revisión separada y se rechazó para la aplicación. [Diagramas y ejemplo en cuatro idiomas](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

En Windows pasaron las 99 pruebas de JavaScript, las 86 de Python y ambos ejemplos. Ambos ZIP de salida tenían 3138 bytes y SHA-256 `a54de399bc5eb1603ea936c4c527345e3a9dac0d5c73c28793e36d564f5dcf7f`. Validator detectó automáticamente las dos entradas y la salida sin diagnósticos. El guardado y Undo del host y la comunicación con un servicio de IA real quedaron fuera de esta prueba. Después se compararía el PCM de la invocación del compresor WAV independiente mediante una herramienta local con el de la CLI directa. El lanzamiento formal seguía en pausa.

<a id="独立コンプレッサーでpcm16-wavを書き出す"></a>
## Escribir WAV PCM16 con el compresor independiente

Desde develop f667f708, el cliente Python independiente procesa WAV PCM16 mono o estéreo y escribe un WAV nuevo. Conserva la frecuencia de muestreo y el número de cuadros y añade cero cuadros de cola. La ganancia y recuperación estéreo compartidas dieron el mismo PCM con bloques de 1, 2, 4 y 10 cuadros. En Windows pasaron cinco pruebas del compresor WAV, cinco del compresor Python y cinco FIR WAV existentes. Se evitó la salida parcial con entradas truncadas y la sobrescritura de destinos existentes. Se añadieron guías en cuatro idiomas y un descriptor de ajustes legible por máquinas. [Diagramas y comandos de WAV](../sdk/portable-dsp/README.md#compress-pcm16-wav)

Después se verificaría una transacción acotada que aplicara un candidato armónico a un OSTFP existente. Se comprobarían las actualizaciones de referencias fijadas de Score y Production, la conservación exacta de los miembros no afectados y el rechazo de documentos complementarios pendientes de revisión. DSP independiente continuaría exponiendo el compresor WAV a herramientas externas. El lanzamiento formal seguía en pausa.

<a id="4小節の和声をオフラインで生成する"></a>
## Generar cuatro compases de armonía sin conexión

Desde develop ecc97555, TypeScript/JavaScript y Python incorporan API para generar y cotejar candidatos de acordes de cuatro compases en un intervalo de OSTF Core 6.0.0. El motor incorporado devolvió C, F, G, C en do mayor. Un Provider alternativo devolvió D♭, B♭m, Cdim, A♭ con otro PPQ. Ambos SDK conservaron los bytes originales, escribieron en Core solo harmony.chords y lo volvieron a leer desde un OSTFP nuevo. Se verificaron intervalos protegidos, solapamientos con acordes existentes, candidatos alterados, bytes fuente obsoletos, colisiones de ID y condiciones incompatibles. En Windows pasaron las 98 pruebas de JavaScript, 85 de Python y ambos ejemplos. Se actualizaron el índice de API y la vista general en cuatro idiomas. [Guía ilustrada y ejemplos](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

El Core generado coincidió byte a byte en ambos SDK, con SHA-256 `3dfb958ce664c7832a447626b9031731dcd5ea5f24fa4c00164f366700786b68`. Validator lo abrió sin diagnósticos. Para ecc97555 pasaron la distribución en Windows y macOS y la ejecución independiente en Ubuntu. La distribución en Ubuntu se detuvo en la comprobación de traducciones existente. Después se procesaría WAV PCM16 mediante un cliente Python independiente de Portable DSP para verificar entrada, salida y conservación ante errores, y se probaría la aplicación de armonía con las referencias a documentos complementarios de un OSTFP existente. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47451248208)

<a id="pythonから使う独立コンプレッサー"></a>
## Compresor independiente desde Python

Desde develop aa68a121, un ejemplo de Python llama a la biblioteca C instalada de Portable DSP mediante ctypes de la biblioteca estándar. Cinco casos en Windows comprobaron la ganancia y recuperación estéreo compartidas, los ajustes y búferes inválidos, la conservación del estado ante errores numéricos, la liberación de recursos y una DLL anterior de ABI 1 sin compresor. Se comprobaron el ejemplo ejecutable y las cuatro versiones de la guía. [Guía de Python](../sdk/portable-dsp/README.md#python-compressor)

Una vez aprobada la orientación de Music Generation Engine, se empezó por verificar candidatos armónicos de cuatro compases y su guardado acotado en Core. La siguiente tarea de Portable DSP era procesar WAV PCM16 desde un cliente Python. El lanzamiento formal seguía en pausa.

<a id="c-abiから使う独立コンプレッサー"></a>
## Compresor independiente mediante la ABI C

Desde develop fd77dc54, la ABI versión 1 incorpora cuatro funciones de compresión Float32 para aplicaciones externas. Clang en Windows superó nueve pruebas nativas y de C desde el código independiente y una de un proyecto C separado que usó la DLL instalada. Se comprobaron la copia de la configuración, la conservación del puntero de salida, los búferes y el estado interno ante fallos, el reinicio y los bloques vacíos. El código C de la guía en cuatro idiomas compiló y devolvió 2 y −1. La DLL conservó 18 símbolos y expuso cuatro nuevos. [Guía de la ABI C](../sdk/portable-dsp/README.md#c-abi-compressor)

Para la versión C++ independiente 59016cf1 pasaron la distribución en Windows y macOS y la ejecución independiente en Ubuntu. La distribución en Ubuntu se detuvo en la comprobación de traducciones existente. Después se llamaría a la ABI C con la biblioteca estándar de Python para verificar ajustes, búferes y liberación del identificador. El diseño de Music Generation Engine se había incorporado y la implementación esperaba aprobación. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47449460316)

<a id="オフライン生成と外部aiを共通化する設計提案"></a>
## Unificar en un diseño la generación sin conexión y la IA externa

A partir de develop 59016cf1 se estudió el alcance de la armonía de Core, Generative Music 1.2, Generation Exchange 1.1, la conexión con IA, Analysis, Validator y Converter. Se añadió el diseño en cuatro idiomas con acceso desde la vista general. Una propuesta de acordes Core 6.0 preparada a mano obtuvo cero diagnósticos en ambos validadores. Seguían pendientes el generador, los cambios de armonía, la adopción en OSTFP y el intercambio externo para 6.0. Tras la aprobación, el plan era verificar el intervalo de los candidatos armónicos e iniciar un generador mínimo sin conexión. Para Portable DSP, el siguiente trabajo era la ABI C del compresor independiente. El lanzamiento formal seguía en pausa. [Diseño de Music Generation Engine](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="独立c版のステレオコンプレッサー"></a>
## Compresor estéreo en la biblioteca independiente de C++

Desde develop d7de317f, la biblioteca independiente Portable DSP C++17 incorpora un compresor Float32. Clang en Windows compiló una copia aislada y pasaron nueve pruebas nativas y de la ABI C existente, además de tres pruebas de otro proyecto que usó la biblioteca instalada. Se comprobaron la división en bloques, el procesamiento entrelazado y por canal, el codo suave, la reinicialización y la conservación de búferes y envolventes ante fallos. El ejemplo devolvió (2, −1) y aproximadamente (0,3535534, −1,414214). Se generaron las guías independientes en cuatro idiomas y se comprobaron sus enlaces a figuras y ejemplos. [Guía de uso independiente](../sdk/portable-dsp/README.md#stereo-compression)

Para d7de317f pasaron los trabajos de distribución de Windows y macOS y el trabajo independiente de Ubuntu. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. Después se añadiría una ABI C pública para el compresor. Por separado se prepararía el diseño de Music Generation Engine teniendo en cuenta Generative Music y Generation Exchange. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47448285523)

<a id="左右共通のコンプレッサー"></a>
## Compresor estéreo enlazado

Desde develop 921693aa, los dos grafos en serie incluyen un compresor con detector interno. El canal de mayor amplitud determina la ganancia para ambos canales. Los ejemplos aplicaron una ganancia de 0,5 a la entrada (4, −2). El codo duro y suave, el ataque y la recuperación independientes, la ganancia de compensación y los cuadros completados ante un error numérico se compararon con referencias decimales independientes. El renderizador en serie indica que el detector externo no está disponible. El límite para la declaración de capacidades en las pruebas aumentó de 16 a 32 KiB. [Diagramas y OSTFP en cuatro idiomas](../../../guides/es/audio.md#linked-compressor)

En Windows pasaron la compilación de TypeScript, las 72 pruebas de JavaScript y 65 de Python, ambos ejemplos y la comprobación del índice de API. Para 921693aa pasaron los trabajos de distribución de Windows y macOS y el trabajo independiente de Ubuntu. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. Después se implementaría el mismo detector en el entorno independiente C++17 y se verificarían los búferes Float32, las fronteras de bloque, el reinicio y la conservación de búferes y estado ante fallos. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47447309608)

<a id="ステレオリミッターの先読みと出力位置"></a>
## Anticipación y posición de salida del limitador estéreo

Desde develop 27fa8401, ambos SDK implementan el retardo y la detección de picos enlazada del limitador con anticipación. Con dos cuadros de anticipación, un pico posterior del canal derecho reduce a la cuarta parte ambos canales del cuadro de entrada 0, que sale en el cuadro 2 de la salida bruta. Se probaron el silencio inicial, la entrada de ceros al final y la salida retardada restante, la compensación declarada, la actualización de la ventana de picos y el límite de memoria. En Windows pasaron la compilación de TypeScript, las 71 pruebas de JavaScript, las 64 de Python y ambos ejemplos. Las pruebas de recuperación añadidas también pasaron en ambos lenguajes. [Guía ilustrada y ejemplo](../../../guides/es/audio.md#sample-peak-limiter)

Después se implementaría en ambos SDK un compresor con detector interno y se comprobarían el codo duro y suave, el ataque y la recuperación, la ganancia estéreo enlazada y la ganancia de compensación. El lanzamiento formal seguía en pausa.

Para 27fa8401 pasaron los trabajos de distribución de Windows y macOS y el trabajo independiente de Ubuntu. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47446461668)

<a id="先読みゼロのステレオリミッター"></a>
## Limitador estéreo sin anticipación

Desde develop f4001d60, ambos grafos en serie incluyen un limitador enlazado de picos de muestra estéreo. Los ejemplos coincidieron cuando el canal izquierdo superó primero el techo, la ganancia común se recuperó y el pico derecho volvió a activar la atenuación. Las pruebas de Portable DSP 1.0.0 y 1.1.0 cubrieron la combinación con ganancia y retardo, la devolución de solo los cuadros completados ante un error numérico y el rechazo de la anticipación positiva. En Windows pasaron la compilación de TypeScript, las 71 pruebas de JavaScript, las 64 de Python y la comprobación del índice de API. Para f4001d60 pasaron los trabajos de distribución de Windows y macOS y el trabajo independiente de Ubuntu. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. [Guía en cuatro idiomas](../../../guides/es/audio.md#sample-peak-limiter)

Después se añadiría anticipación positiva a ambos renderizadores DSP y se comprobarían el búfer de retardo, el intervalo de anticipación compartido, el relleno con ceros al final, la compensación de latencia del grafo y el límite de memoria. El lanzamiento formal seguía en pausa.

<a id="符号なしpcm8のwav区間をfir係数として読む"></a>
## Leer intervalos WAV PCM8 sin signo como coeficientes FIR

Desde develop 55af494c, FIR en ambos SDK lee PCM8 sin signo y convierte 128 en amplitud cero. En Windows pasaron la compilación de TypeScript, 12 pruebas pertinentes de JavaScript, 11 pruebas en serie de Python, ambos ejemplos y la generación del índice de API. Se comprobaron las conversiones de 0, 128 y 255, los coeficientes mono compartidos entre ambos canales, la lectura correcta de datos RIFF de longitud impar y el rechazo del relleno ausente. [Guía en cuatro idiomas](../../../guides/es/audio.md#pcm8-fir)

Para 575cf0e1 pasaron el trabajo independiente de Ubuntu y los de distribución en Windows y macOS. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. El siguiente paso era implementar un limitador de picos de muestra sin anticipación en ambos renderizadores en serie, con pruebas de la atenuación y recuperación estéreo enlazadas y de fallos en mitad de la cadena de procesamiento. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47443242481)

<a id="ieee-float32のwav区間をfir係数として読む"></a>
## Leer intervalos WAV IEEE Float32 como coeficientes FIR

Desde develop 575cf0e1, FIR en ambos SDK admite IEEE Float32 estándar y el subtipo de coma flotante de WAV extensible. En Windows pasaron la compilación de TypeScript, las 69 pruebas de JavaScript y 62 de Python, ambos ejemplos y la generación del índice de API. Se comprobaron amplitudes superiores a uno y el rechazo de NaN e infinitos dentro del intervalo seleccionado. El validador de PCM entero siguió rechazando los WAV de coma flotante. [Guía en cuatro idiomas](../../../guides/es/audio.md#float32-fir)

Para 9448d3d4 pasaron el trabajo independiente de Ubuntu y los de distribución en Windows y macOS. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. El siguiente paso era leer coeficientes FIR de WAV PCM8 sin signo y probar las amplitudes de 0, 128 y 255 y la respuesta mono compartida entre canales estéreo. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47442411649)

<a id="整数pcm32のwav区間をfir係数として読む"></a>
## Leer intervalos WAV PCM32 entero como coeficientes FIR

Desde develop 9448d3d4, ambos SDK leen como coeficientes FIR un intervalo de WAV PCM32 con signo y todos los bits válidos. En Windows pasaron la compilación de TypeScript, diez pruebas pertinentes de JavaScript, las 61 pruebas de Python, ambos ejemplos y la generación del índice de API. PCM16, PCM24 y PCM32 dieron la misma respuesta FIR con amplitudes iguales. Se verificaron los extremos con signo y los coeficientes de un paso. [Ejemplo comparativo en cuatro idiomas](../../../guides/es/audio.md#wav32-fir) · [OSTFP de prueba](../../../../examples/sdk/serial-wav32-fir.ostfp)

Para c7ce7bb2 pasaron el trabajo independiente de Ubuntu y los de distribución en Windows y macOS. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. El siguiente paso era admitir WAV IEEE Float32 como un formato independiente y probar magnitudes finitas superiores a uno y valores no finitos dentro de la selección. La comparación de PCM entero conservaría su cobertura de pruebas. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47441451347)

<a id="pcm24のwav区間をfir係数として読む"></a>
## Leer intervalos WAV PCM24 como coeficientes FIR

Desde develop c7ce7bb2, la comparación de PCM y FIR comparten la decodificación de PCM16 y PCM24 con signo, incluido PCM24 extensible con todos los bits válidos. En Windows pasaron la compilación de TypeScript, 67 pruebas de JavaScript, 60 de Python, ambos ejemplos y la generación del índice de API. Se compararon respuestas PCM16 y PCM24 con amplitudes iguales, los extremos de ambos signos y los coeficientes de un paso. [Ejemplo comparativo en cuatro idiomas](../../../guides/es/audio.md#wav24-fir) · [OSTFP de prueba](../../../../examples/sdk/serial-wav24-fir.ostfp)

El siguiente paso era incorporar intervalos de WAV PCM32 con signo en ambos SDK y verificar los extremos con signo y la igualdad de amplitud con datos de 16 y 24 bits. El lanzamiento formal seguía en pausa.

<a id="wavの指定区間をfir係数として使う"></a>
## Usar un intervalo de WAV como coeficientes FIR

Desde develop f107ffba, ambos SDK leen como coeficientes FIR un intervalo de WAV PCM16 declarado en Production Session. En Windows pasaron la compilación de TypeScript, siete pruebas por lenguaje, ambos ejemplos y la generación del índice de API. Se verificó una respuesta mono compartida y el uso de respuestas distintas para izquierda y derecha. Se rechazaron las discrepancias de frecuencia de muestreo, intervalo o canales y la ausencia de vínculos o referencias de hash. En esta etapa PCM24 se declaró no compatible. [Guía ilustrada en cuatro idiomas](../../../guides/es/audio.md#wav-fir) · [OSTFP de prueba](../../../../examples/sdk/serial-wav-fir.ostfp)

Para f107ffba pasaron el trabajo independiente de Ubuntu y los de distribución en Windows y macOS. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. El siguiente paso era incorporar coeficientes PCM24 en ambas implementaciones de `dsp-render` y verificar los extremos con signo y la igualdad de amplitud con PCM16. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47440050698)

<a id="ostfpの係数リソースをfirの入力にする"></a>
## Usar recursos de coeficientes de OSTFP como entrada de FIR

Desde develop 9738631e, los grafos en serie de Portable DSP 1.0.0 y 1.1.0 de ambos SDK leen coeficientes binary64 vinculados por el Manifest. En Windows pasaron la compilación de TypeScript, seis pruebas por lenguaje, ambos ejemplos de impulso y la generación del índice de API. Se comprobaron el tipo de recurso, el número de coeficientes, la longitud en bytes, los valores no finitos, los vínculos ausentes y los límites de procesamiento e historial. [Guía ilustrada en cuatro idiomas](../../../guides/es/audio.md#resource-fir) · [OSTFP de prueba](../../../../examples/sdk/serial-resource-fir.ostfp)

Para 7de4bfc6 pasaron el trabajo independiente de Ubuntu y los de distribución en Windows y macOS. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. El siguiente paso era reutilizar el analizador PCM en ambas implementaciones de `dsp-render` para usar en FIR intervalos de WAV vinculados a Production Session. Se verificarían las respuestas mono compartidas y por canal, la frecuencia de muestreo y los intervalos. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47437607015)

<a id="mcpでfirの出力を受け取りピークrmsとテールを測る"></a>
## Medir la salida FIR, el pico, el RMS y la cola entre sesiones MCP

Desde develop d9fbfa43, un ejemplo pasa el nombre del WAV devuelto por FIR al inspector de otra sesión MCP. En Windows con MCP 1.30.0 se verificaron el pico y RMS del intervalo que coincide con la entrada, la medición separada de la cola, el PCM exacto y un WAV vacío. También pasaron las conexiones de retardo y paso bajo existentes. [Ejemplo de medición en cuatro idiomas](../sdk/portable-dsp/README.md#fir-mcp-analysis)

El siguiente paso en `sdk/typescript/src/dsp-render.ts` y `sdk/python/src/ostf_sdk/_dsp_render.py` era cargar en FIR recursos de coeficientes binary64 vinculados al Manifest. Los datos compartidos verificarían en ambos lenguajes el número de coeficientes y la longitud en bytes, valores no finitos, recursos ausentes y límites de procesamiento. El lanzamiento formal seguía en pausa.

<a id="mcpクライアントからwav用firを発見して実行する"></a>
## Descubrir y ejecutar FIR para WAV desde un cliente MCP

Desde develop 7de4bfc6, el adaptador MCP local para PCM16 ofrece FIR. En Windows con MCP 1.30.0 se verificaron el descubrimiento, la salida estéreo y la cola, los nombres de archivo en japonés, los coeficientes o rutas inválidos y la ausencia de salida publicada tras un error numérico. La herramienta no se anunció con dos bibliotecas antiguas sin FIR. También pasaron la inspección de retardo y paso bajo y la generación de las guías en cuatro idiomas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#fir-wav)

Los trabajos independiente de Ubuntu y de distribución de Windows y macOS pasaron para 0856d2c2. La distribución de Ubuntu se detuvo en la comprobación de traducciones existente. El siguiente paso era ejecutar FIR en `sdk/portable-dsp/examples/c-api/portable_dsp_delay_inspect_mcp.py` y pasar el nombre de salida al inspector para medir el pico y RMS del intervalo original y de la cola añadida. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47437088149)

<a id="pcm16-wavにfirを適用し操作をjsonで発見できるようにする"></a>
## Aplicar FIR a un WAV PCM16 y publicar la operación en JSON

Desde develop 0856d2c2, la CLI Python independiente aplica FIR de coeficientes fijos a WAV PCM16. El arreglo de coeficientes, la opción de cola y los campos de resultado se consultan como JSON antes de abrir archivos o bibliotecas. En Windows pasaron cinco pruebas FIR, diez pruebas existentes de retardo y paso bajo y las comprobaciones de generación de las cuatro guías. Se verificaron la cola, la división en bloques, el WAV vacío, los coeficientes inválidos y la eliminación de la salida provisional en caso de error. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#fir-wav)

Para 9e2803e8 pasaron la ejecución independiente en Ubuntu y la distribución de Windows y macOS. Ubuntu se detuvo en la comprobación de localización existente. El siguiente paso era añadir FIR a `sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py` y verificar desde un cliente independiente el descubrimiento, el procesamiento y los errores con una biblioteca compatible y las operaciones anunciadas por una biblioteca antigua. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47436686019)

<a id="共有ライブラリのfirを独立したpythonコードから使う"></a>
## Usar el FIR de la biblioteca compartida desde Python independiente

Desde develop 9e2803e8, un ejemplo Python llama al FIR de Portable DSP instalado. En Windows pasaron 31 pruebas con bibliotecas actuales y anteriores. Se comprobaron el historial estéreo, el reinicio, los errores de tamaño y numéricos diferenciados y el diagnóstico al cargar una DLL de la ABI 1 sin funciones FIR. Los ejemplos publicados y ejecutables mostraron la misma respuesta de tres coeficientes. [Guía Python en cuatro idiomas](../sdk/portable-dsp/README.md#python-fir)

Para 560643bc pasaron el trabajo independiente de Ubuntu y la distribución de Windows y macOS. La distribución de Ubuntu se detuvo en una comprobación de localización existente. El siguiente paso era usar `sdk/portable-dsp/examples/c-api/pcm16_wav.py` para FIR en WAV PCM16 y verificar la descripción legible por máquina, la cola, la división en bloques y la salida en caso de error. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47436195960)

<a id="オプションのc-abiから固定係数firを使う"></a>
## Usar FIR de coeficientes fijos mediante la ABI de C opcional

Desde develop 560643bc, la ABI 1 permite preparar, procesar, reiniciar y liberar FIR. En Windows pasaron ocho pruebas del núcleo y C, la prueba C independiente con la biblioteca compartida instalada y los ejemplos C en cuatro idiomas. Se verificaron la copia de coeficientes, los errores diferenciados de tamaño y numéricos, las muestras y el historial tras fallar y el reinicio. [Guía de la ABI de C en cuatro idiomas](../sdk/portable-dsp/README.md#c-abi-fir)

El siguiente paso era añadir en `sdk/portable-dsp/examples/c-api` un ejemplo Python que llame directamente a la biblioteca compartida, reutilice el ciclo de vida del flujo y verifique el diagnóstico al abrir una biblioteca antigua sin funciones FIR. El lanzamiento formal seguía en pausa.

<a id="ostfファイルなしで固定係数firを使う"></a>
## Usar FIR de coeficientes fijos sin un archivo OSTF

Desde develop aa0a930c, C++ independiente incorpora `portable_dsp::Fir`. Copia los coeficientes al preparar y procesa Float32 entrelazado o por canal. En Windows pasaron ocho pruebas del núcleo y de la ABI de C, dos pruebas independientes con la biblioteca instalada y los ejemplos compartidos en cuatro idiomas. Se cubrieron el orden de coeficientes, el historial estéreo, los cambios de disposición y la conservación de muestras e historial tras errores numéricos. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#standalone-fir)

El siguiente paso era exponer FIR independiente mediante `sdk/portable-dsp/include/portable_dsp/c_api.h` y `sdk/portable-dsp/src/c_api.cpp`, y comprobar la copia de coeficientes, la distinción entre errores de tamaño y errores numéricos y el reinicio en una compilación C independiente. El lanzamiento formal seguía en pausa.

<a id="直列グラフでインラインfirを処理する"></a>
## Procesar FIR en línea en el grafo en serie

Desde develop 7168ea47, los grafos en serie de Portable DSP 1.0.0 y 1.1.0 pueden aplicar FIR con coeficientes en línea. En Windows pasaron la compilación TypeScript, 64 pruebas JavaScript, 57 pruebas Python, ambos ejemplos y la verificación del índice de API. Se comprobaron impulsos, historial estéreo, orden de coeficientes, subnormales, colas, errores numéricos y límites de procesamiento e historial. Un OSTFP existente con recursos devolvió diagnósticos de incompatibilidad para núcleos indicados como recursos externos o recursos de audio. Las pruebas de instalación de la distribución quedaron para CI. [Guía ilustrada en cuatro idiomas](../../../guides/es/audio.md#inline-fir) · [Datos de prueba compartidos](../../../../sdk/fixtures/serial-inline-fir.json)

La distribución de Windows y macOS para 2cbbca00 pasó las pruebas bicuadráticas del SDK instalado. La distribución de Ubuntu seguía pendiente de la comprobación existente de traducciones. El siguiente paso era añadir FIR de coeficientes fijos a `sdk/portable-dsp` para usarlo fuera de proyectos OSTF y verificar la salida C++ Float32 con entradas de impulso y estéreo compartidas. El lanzamiento formal seguía en pausa. [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432957286)

<a id="独立版portable-dspでも安定限界付近の係数を扱う"></a>
## Usar coeficientes cercanos al límite de estabilidad en Portable DSP independiente

Desde develop 2cbbca00, C++ independiente y el procesamiento del grafo en TypeScript/Python usan la misma comprobación del denominador para evitar errores de redondeo cerca del círculo unitario. En Windows pasaron siete pruebas C++ y de la ABI de C, una prueba C independiente con la biblioteca instalada y cuatro pruebas Python con ctypes. Se rechazaron los polos sobre el límite y se obtuvo la respuesta al impulso con coeficientes justo por dentro. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

La distribución de Windows y macOS y el trabajo independiente de Ubuntu pasaron para 74e7b600. La distribución de Ubuntu se detuvo en la comprobación del catálogo de traducciones existente. El siguiente paso era añadir FIR con coeficientes en línea a `sdk/typescript/src/dsp-render.ts` y `sdk/python/src/ostf_sdk/_dsp_render.py` y usar entradas compartidas para verificar la acumulación en orden ascendente, el historial de cada canal y los límites de procesamiento e historial. El lanzamiento formal seguía en pausa. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432354551)

<a id="ゲイン2次フィルターディレイを同じグラフで検証する"></a>
## Verificar ganancia, filtro bicuadrático y retardo en el mismo grafo

Desde develop 74e7b600, los casos compartidos cubren un orden distinto de nodos y conexiones, la cola del retardo, los límites de procesamiento y el fotograma donde se interrumpe por un error numérico. Se corrigieron ambos SDK tras añadir un caso en que el redondeo rechazaba coeficientes estables cerca del círculo unitario. En Windows pasaron la compilación TypeScript y cuatro pruebas relacionadas por lenguaje. La CI de distribución ejecuta las mismas pruebas tras instalar los paquetes. [Guía ilustrada en cuatro idiomas](../../../guides/es/audio.md#biquad) · [Datos de prueba compartidos](../../../../sdk/fixtures/serial-biquad.json)

El siguiente paso era verificar el criterio de estabilidad en `sdk/portable-dsp/src/biquad.cpp` con la misma condición límite y añadir pruebas C++ y de la ABI de C antes de implementar FIR en línea en el grafo en serie. El lanzamiento formal seguía en pausa.

<a id="ostf-sdkの直列グラフで2次フィルターを処理する"></a>
## Procesar un filtro bicuadrático en el grafo en serie de OSTF SDK

Desde develop 03ad05c2, TypeScript/JavaScript y Python procesan filtros bicuadráticos de coeficientes fijos en documentos de Portable DSP. En Windows pasaron la compilación TypeScript, 63 pruebas JavaScript y 56 pruebas Python. Los ejemplos de ambos lenguajes abrieron el OSTFP compartido y produjeron la misma respuesta al impulso. En grafos 1.0.0 y 1.1.0 se verificaron el historial por canal, los subnormales, la cola y la devolución de los fotogramas completos anteriores a un error numérico. [Guía ilustrada en cuatro idiomas](../../../guides/es/audio.md#biquad) · [Datos de prueba compartidos](../../../../sdk/fixtures/serial-biquad.json)

En develop 03ad05c2 pasó el ejemplo Python independiente en Ubuntu. En la misma ejecución, el trabajo de distribución de Ubuntu se detuvo al revisar la localización global por 7.534 traducciones sin registrar en la documentación existente. Pasaron los trabajos de distribución de macOS y Windows. [Trabajo independiente](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47430290536/job/145381467687) · [Verificación de localización](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47430290536/job/145381467571)

El siguiente paso era ampliar `sdk/fixtures/serial-biquad.json` y las pruebas del contrato de bytes en ambos lenguajes para comprobar el orden, la cola, los límites de fotogramas y la repetición de la ejecución con ganancia, filtro bicuadrático y retardo en el mismo grafo en serie. El lanzamiento formal seguía en pausa.

<a id="pythonから2次フィルターを使い数値エラーを区別する"></a>
## Distinguir errores numéricos al usar un filtro bicuadrático desde Python

Desde develop ff99e058, un ejemplo Python independiente acepta cinco coeficientes normalizados. Comparte la gestión del identificador y la validación de búferes con otros ejemplos y usa excepciones distintas para tamaños de bloque inválidos y errores numéricos. En Windows pasaron 16 pruebas con la DLL instalada y los ejemplos en cuatro idiomas. Se verificaron las muestras y el historial tras entradas no finitas y desbordamientos. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

El siguiente paso era verificar el ejemplo independiente de Python en Ubuntu y añadir el filtro estático de OSTF a `sdk/typescript/src/dsp-render.ts` y `sdk/python/src/ostf_sdk/_dsp_render.py`. Con muestras compartidas se comprobaría el manejo de subnormales tras cada operación `float64-ordered` y que los fallos solo devuelven fotogramas completos. El lanzamiento formal seguía en pausa.

<a id="c-abiで2次フィルターの数値エラーを区別する"></a>
## Distinguir los errores numéricos del filtro bicuadrático en la ABI de C

Desde develop 754edf60, la ABI de C opcional permite preparar, procesar, reiniciar y liberar un filtro bicuadrático normalizado. Un tamaño de bloque inválido devuelve el estado 1. Una entrada no finita o resultados fuera de Float32 devuelven el estado 4. En Windows pasaron siete pruebas del núcleo y C, una prueba C independiente con la biblioteca instalada y los ejemplos C en cuatro idiomas. Se conservaron las muestras y el historial de un bloque fallido. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

En develop ff99e058 pasó en Ubuntu la prueba C independiente con la biblioteca instalada. En Windows ctypes cargó `artifacts/portable-low-pass-1796418227/install-c-biquad/bin/libportable_dsp_c.dll` y verificó los dos estados y la respuesta al impulso posterior al error con la referencia. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47429765603/job/145379655649)

<a id="独立cランタイムに正規化係数の2次フィルターを追加する"></a>
## Añadir un filtro bicuadrático normalizado al entorno C++ independiente

Desde develop b8eb1757, Portable DSP independiente incluye `Biquad`. Actualiza el historial binary64 con el mismo orden de coeficientes que Portable DSP §9.1 de 5.4 y devuelve los bloques validados como Float32. Pasaron siete pruebas del núcleo y C en Windows, con un impulso calculado de forma independiente, bloques divididos, búferes por canal, rechazo de coeficientes inestables y conservación de muestras e historial ante entradas no finitas o desbordamientos. Los ejemplos en cuatro idiomas se compilaron y ejecutaron con la biblioteca instalada. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

En develop 754edf60 pasaron en Ubuntu las pruebas independientes con el filtro bicuadrático. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47429143476/job/145377538546)

<a id="ローパスの出力をmcpの区間比較に渡す"></a>
## Enviar la salida del paso bajo a una comparación por ventanas en MCP

Desde develop de4da719, un ejemplo une el paso bajo con la comparación de picos y RMS en el cliente MCP existente de dos conexiones. La prueba independiente en Windows y los ejemplos en cuatro idiomas compararon tres fotogramas en ventanas de dos y verificaron que los picos izquierdos pasaron de `[32767,32768]/32768` a `[23987,22266]/32768`, junto con el RMS de cada ventana. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

En develop b8eb1757 pasó en Ubuntu la comparación de paso bajo con dos conexiones. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47428590768/job/145375537461)

<a id="wavのローパス処理をローカルmcpで公開する"></a>
## Ofrecer el filtro WAV de paso bajo mediante MCP local

Desde develop 4c2222d8, la descripción del paso bajo PCM16 ofrece el filtro mediante el servidor MCP local existente cuando la biblioteca instalada dispone de las funciones C correspondientes. En Windows se ejecutaron diez pruebas WAV, la prueba MCP independiente y los ejemplos en cuatro idiomas. Se comprobó el descubrimiento, el PCM de salida, el rechazo en Nyquist y el arranque y procesamiento con una DLL antigua que solo ofrece retardo. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

En develop de4da719 pasó en Ubuntu la prueba MCP local. [Resultado MCP en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47427886918/job/145373086330)

<a id="pcm16-wavを小さなブロックでローパス処理する"></a>
## Aplicar un paso bajo a un WAV PCM16 en bloques pequeños

Desde develop d9ca1ebd, un ejemplo de Python usa la biblioteca C instalada para filtrar un WAV PCM16 y escribir un WAV nuevo. Comparte la entrada y salida WAV con el retardo. En Windows pasaron cuatro pruebas WAV de paso bajo, cinco de retardo, la integración MCP y los ejemplos en cuatro idiomas. El PCM de salida coincidió con bloques de uno, dos y tres fotogramas, y se verificó el redondeo de mitades. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

En develop 4c2222d8 pasó en Ubuntu la prueba de paso bajo PCM16 con la biblioteca instalada. [Resultado WAV en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47427110476/job/145370403418)

<a id="pythonから1次ローパスを呼び出す"></a>
## Llamar al paso bajo de un polo desde Python

Desde develop 6ef6c181, un ejemplo independiente de Python usa la ABI de C para el paso bajo de un polo. Comparte la gestión del identificador y las comprobaciones del búfer Float32 con el retardo, y permite procesar bloques, reiniciar el historial y liberar el filtro al salir. Windows pasó 18 pruebas con la DLL instalada y los ejemplos en cuatro idiomas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

En develop d9ca1ebd pasó en Ubuntu la prueba de paso bajo en Python con la biblioteca instalada. En Windows, a 48 kHz y con un corte de 12 kHz, se dividió la entrada `[32767,0,0,0,-32768,0]` en bloques de uno, dos y tres fotogramas y se verificó el PCM16 esperado `[23987,0,6427,0,-22266,0]`. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47426384973/job/145367884503)

<a id="c-abiから1次ローパスを呼び出す"></a>
## Llamar al paso bajo de un polo mediante la ABI de C

Desde develop 9d9653c5, la ABI de C opcional permite crear un paso bajo de un polo, procesar audio entrelazado, reiniciar y liberar el filtro. Comparte la validación de argumentos con el retardo fijo. En Windows pasaron seis pruebas del núcleo y C, una prueba C independiente de la biblioteca instalada, nueve pruebas existentes de ganancia y retardo en Python y los ejemplos C en cuatro idiomas. Se verificaron diez símbolos exportados y una respuesta al impulso en dos bloques. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

En develop 6ef6c181 pasó en Ubuntu la prueba C independiente con la biblioteca instalada. En Windows, ctypes cargó `artifacts/portable-low-pass-1796418227/install-c-low-pass/bin/libportable_dsp_c.dll` y la respuesta al impulso dividida coincidió con la referencia C++. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47425797456/job/145365843668)

<a id="独立cランタイムに1次ローパスを追加する"></a>
## Añadir un paso bajo de un polo al entorno C++ independiente

Desde develop 58d2e56b, la biblioteca C++ independiente incluye `OnePoleLowPass`. Procesa búferes Float32 entrelazados y por canal y conserva el historial de cada canal entre bloques. Seis pruebas del núcleo y C en Windows comprobaron una amplitud aproximada de 0.7071 en el corte de 6 kHz con muestreo a 48 y 96 kHz, la respuesta al impulso y el rechazo de búferes solapados o configuraciones inválidas. Los ejemplos C++ en cuatro idiomas se compilaron y ejecutaron con la biblioteca instalada. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

En develop 9d9653c5 pasaron en Ubuntu las pruebas independientes que incluyen el paso bajo de un polo. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47425244984/job/145363911573)

<a id="wavディレイの生成物を別のmcpツールで検査する"></a>
## Inspeccionar la salida del retardo WAV con otra herramienta MCP

Desde develop 680f9228, un cliente de ejemplo encadena el retardo WAV y la inspección de picos en dos sesiones MCP. Pasa el nombre del archivo y el número de fotogramas de salida a la segunda herramienta. La prueba independiente de Windows y los comandos en cuatro idiomas verificaron que el pico de ambos canales pasa del fotograma 0 al 2, que el PCM coincide y que, con una entrada vacía, ambas posiciones y la diferencia son null. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

En develop 58d2e56b pasó en Ubuntu la prueba del cliente MCP con dos conexiones. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47424575881/job/145361604223)

<a id="wavディレイをローカルmcpツールとして公開する"></a>
## Ofrecer el retardo WAV como herramienta MCP local

Desde develop b5c1ac84, un adaptador opcional MCP por stdio usa el retardo de C instalado y reutiliza la descripción de capacidades y el renderizador WAV. Un cliente independiente de Windows y los ejemplos en cuatro idiomas verificaron el descubrimiento, el PCM con cola, los nombres de salida Unicode, el rechazo de nombres fuera de la carpeta y la conservación de salidas existentes. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

En develop 680f9228 pasó en Ubuntu la prueba MCP independiente. Seguían sin verificar los clientes de IA externos y las conexiones de red. [Resultado MCP en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47423916530/job/145359339304)

<a id="wavディレイの引数と結果を機械可読にする"></a>
## Describir los argumentos y resultados del retardo WAV en un formato legible por máquina

Desde develop 823dbbfb, el retardo WAV independiente de Python ofrece `--describe`. Un programa externo puede consultar la ABI requerida, el formato de audio, los argumentos y el esquema JSON de los recuentos de fotogramas antes de abrir una biblioteca C o un WAV. Pasaron cinco pruebas WAV independientes en Windows y los comandos en cuatro idiomas. Se verificó que los valores predeterminados y los campos descritos coincidían con la salida. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

En develop b5c1ac84 pasó en Ubuntu la prueba WAV independiente que incluye el descubrimiento de capacidades. [Resultado de la consulta en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47423354228/job/145357368766)

<a id="pythonからpcm16-wavに固定ディレイをかける"></a>
## Aplicar un retardo fijo a un WAV PCM16 desde Python

Desde develop 1c005aed, un ejemplo independiente de Python divide el WAV PCM16 en bloques pequeños y los procesa con el retardo de C instalado. La salida puede conservar la longitud original o incluir la cola. Cuatro pruebas de Windows y los ejemplos en cuatro idiomas comprobaron los extremos de PCM16, las entradas mono cortas y vacías, la integridad de la entrada y la conservación de un destino creado por otro usuario durante el proceso. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

En develop 823dbbfb pasó en Ubuntu la prueba WAV de Python con la biblioteca instalada. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47422891036/job/145355770289)

<a id="インストール済みの固定ディレイをpythonから使う"></a>
## Usar desde Python el retardo fijo instalado

Desde develop 032a7108, un ejemplo independiente gestiona el retardo fijo de C desde Python, procesa bloques, reinicia el historial y libera el identificador al salir del contexto. En Windows pasaron cinco pruebas de retardo, cuatro de ganancia con la DLL instalada y los ejemplos en cuatro idiomas. Se comprobó el historial entre bloques, la conservación de la entrada y el historial con tamaños inválidos, la liberación al producirse excepciones y el rechazo de un identificador cerrado. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

En develop 1c005aed pasó en Ubuntu la prueba Python de retardo con la biblioteca instalada. En Windows, un retardo de dos fotogramas sobre la entrada con extremos `[(-32768,32767),(16384,-1200),(1,-1)]` produjo dos fotogramas en silencio seguidos por los tres originales exactos en PCM16. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47422478479/job/145354326271)

<a id="c-abiで音声ブロックをまたいで固定ディレイをかける"></a>
## Aplicar un retardo fijo entre bloques de audio mediante la ABI de C

Desde develop 2c13bc39, un identificador opaco de C mantiene un retardo fijo preparado para procesar Float32 en el lugar, reiniciar el historial y liberar el objeto. En Windows se superaron cinco pruebas del núcleo y C, una prueba C desde otro directorio de instalación y cuatro pruebas existentes de ganancia en Python. También se compilaron y ejecutaron los ejemplos C en cuatro idiomas. La vinculación estática eliminó en Windows la dependencia de una DLL adicional del compilador introducida por el retardo. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

En develop 032a7108 pasaron en Ubuntu las pruebas C y las existentes de ganancia en Python con la biblioteca instalada. En Windows, ctypes usó la DLL instalada para crear un retardo de dos fotogramas, procesarlo entre bloques, reiniciarlo y liberarlo. Quedaron sin probar los fallos de asignación forzados y la compilación de macOS. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47421618087/job/145351335790)

<a id="インストール済みのc-abiをpythonから使う"></a>
## Usar desde Python la ABI de C instalada

Desde develop 8b1a1dc4, un ejemplo independiente usa ctypes de la biblioteca estándar para cargar la biblioteca compartida de Portable DSP. Comprueba la versión de la ABI y procesa en el lugar un búfer Float32 alineado, escribible y contiguo. Pasaron cuatro pruebas que cargan la DLL instalada desde otro directorio en Windows y los cuatro ejemplos de las guías. Se comprobó la ABI incompatible, los búferes de solo lectura, no contiguos y no alineados, la ganancia inválida y la entrada vacía. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

En develop 2c13bc39 pasó la prueba Python de Ubuntu con la biblioteca instalada. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47420651102/job/145347969289)

<a id="独立アプリ向けのc-abiで固定ゲインを処理する"></a>
## Procesar una ganancia fija mediante la ABI de C en una aplicación independiente

Desde develop 744588ef, la biblioteca compartida opcional de Portable DSP permite consultar la versión de la ABI y aplicar ganancia fija Float32. El encabezado público es `sdk/portable-dsp/include/portable_dsp/c_api.h`. LLVM-MinGW en Windows superó cinco pruebas de núcleo y ejemplo C, una prueba C independiente de la biblioteca instalada y la compilación e instalación predeterminadas solo con C++. La DLL exportó los dos símbolos declarados y la salida C coincidió con `[0.25,-0.25,0.5,-0.125]`. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

En develop 8b1a1dc4, la prueba C independiente con la biblioteca instalada pasó en Ubuntu. En Windows, Python cargó `artifacts/portable-c-abi-1796416351/install/bin/libportable_dsp_c.dll` y verificó la ABI 1, la misma salida y el búfer intacto con una ganancia infinita. Seguían sin verificar la compilación macOS, la conexión a clientes IA externos y la compatibilidad binaria a largo plazo. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47420107985/job/145346084670)

<a id="対応する区間でmidsideのピークとrmsを同時に比較する"></a>
## Comparar juntos los picos y el RMS Mid/Side en ventanas alineadas

Desde develop 1d322488, el JSON comparativo independiente, el JSON local y MCP por stdio también devuelven la amplitud absoluta máxima Mid/Side y su diferencia. Se pueden pedir los picos y el RMS en una sola solicitud. Las pruebas WAV y MCP independiente en Windows y los cuatro ejemplos confirmaron un pico de 0.25 y un RMS de aproximadamente 0.176777 para ambos componentes de la segunda ventana procesada. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

En develop 744588ef pasaron la compilación independiente y la prueba MCP por stdio de Ubuntu con la comparación de picos. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47419357902/job/145343491618)

<a id="対応する区間ごとにmidside-rmsを比較する"></a>
## Comparar el RMS Mid/Side en ventanas alineadas

Desde develop d0c4ad99, el JSON comparativo independiente, el JSON local y MCP por stdio incluyen RMS Mid/Side antes y después por ventana y diferencias con signo. Las pruebas WAV y MCP independiente en Windows y los cuatro ejemplos verificaron la polaridad, el estéreo silencioso, null en mono, un fotograma final y valores de medio paso de muestra. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

En develop 1d322488 pasaron la compilación independiente y la prueba MCP por stdio de Ubuntu. Las comprobaciones de Windows coincidieron con los picos de los mismos WAV, `[(0.25,0),(0.125,0.125),(0,0)]` antes y `[(0,0.25),(0.25,0.25),(1/65536,65535/65536)]` después. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47418787059/job/145341487639)

<a id="極性補正から区間別の比較とモノラル化をつなぐ"></a>
## Conectar la corrección de polaridad con la comparación por ventanas y la mezcla a mono

Desde develop d8c72584, el ejemplo pasa el archivo devuelto por la inversión de polaridad de MCP directamente a la comparación por ventanas y la mezcla a mono. La prueba MCP independiente en Windows y los ejemplos en cuatro idiomas verificaron que la similitud de los primeros dos fotogramas pasó de −1 a 1 y que el tramo silencioso siguió siendo null. También comprobaron la salida mono `[0,0,0]` antes y `[8192,-4096,0]` después, con ambos WAV estéreo intactos. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

En develop d0c4ad99 pasaron la compilación independiente y la prueba MCP por stdio de Ubuntu con la corrección. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47418100275/job/145339088265)

Los WAV Mid/Side comienzan con dos fotogramas silenciosos, seguidos por `[(8192,8192),(-8192,-8192),(8192,0),(0,8192),(0,0)]` antes del proceso y `[(8192,-8192),(-8192,8192),(16384,0),(0,0),(32767,-32768)]` después. Con inicio 2, longitud 5 y ventana de ancho 2, los RMS fueron `[(0.25,0),(0.125,0.125),(0,0)]` antes y `[(0,0.25),(0.25/√2,0.25/√2),(1/65536,65535/65536)]` después.

<a id="対応する区間ごとに左右チャンネルの類似度を比較する"></a>
## Comparar la similitud de los canales izquierdo y derecho en ventanas alineadas

Desde develop 66fec18d, el JSON comparativo de la aplicación independiente, el JSON local y MCP por stdio indican la similitud entre canales y las diferencias con signo antes y después del procesamiento. En Windows, las pruebas WAV y MCP independiente y los ejemplos en cuatro idiomas cubrieron el cambio de 1 a −1, producto escalar cero, un canal en silencio, mono y un tramo final de un fotograma. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

En develop 647cd368 pasaron la compilación independiente y la prueba MCP por stdio de Ubuntu con la comparación. [Resultado en Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47416994981/job/145335243640)

El siguiente paso era conectar la comparación por ventanas con la corrección de polaridad y la conversión a mono en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` y las cuatro ediciones. En el JSON local de Windows, invertir solo el canal derecho de `opposed-pair.wav` cambió los primeros dos fotogramas de −1 a 1 y dejó el tramo silencioso en null en ambas versiones. El PCM coincidió con `[0,0,0]` antes de corregir y `[8192,-4096,0]` después. La conexión con clientes externos de IA seguía por verificar y el lanzamiento formal seguía en pausa.

<a id="加工前後のピークを中心に音声を切り出す"></a>
## Extraer fragmentos centrados en ambos picos

Desde `628e22a2`, MCP compara picos antes y después y extrae tres fotogramas estéreo centrados en cada pico izquierdo. Windows MCP y las cuatro guías empezaron en 2 y 3. En ambos, el segundo fotograma es el pico. Coincidieron las doce muestras PCM y se conservaron las dos entradas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

Ubuntu independiente y MCP stdio pasaron para `c99c680b`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47414693134/job/145327171623)

Quedaba comparar similitud por ventana en `sdk/portable-dsp/examples/standalone/wav_preview.py`. Tras dos fotogramas silenciosos, Windows usó antes `[(4096,4096),(4096,4096),(4096,0),(0,4096),(4096,0)]` y después `[(4096,-4096),(4096,-4096),(4096,4096),(4096,4096),(4096,4096)]`. Cinco desde 2 en ventanas de dos dieron `[1,0,null]` y `[-1,1,1]`. Faltaba IA externa. La publicación seguía en pausa.

<a id="対応する区間ごとに加工前後のピーク位置を比較する"></a>
## Comparar posiciones de pico en ventanas alineadas

Desde `a22d0623`, JSON independiente, JSON local y MCP devuelven posiciones absolutas antes y después y diferencia con signo por canal. Un lado silencioso y su diferencia son null. Windows WAV y MCP comprobaron empates, ambos signos, ventana final de un fotograma y conservación de los archivos. Se ejecutaron las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

Ubuntu independiente y MCP stdio pasaron para `d2064829`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47413360443/job/145322493499)

Quedaba comprobar fragmentos de tres fotogramas alrededor de picos izquierdos 3 y 4 en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. JSON Windows devolvió inicios 2 y 3 y PCM `[(0,0),(500,-500),(-500,100)]` y `[(0,500),(500,-500),(0,700)]`. Faltaba IA externa. La publicación seguía en pausa.

<a id="ゲイン処理のクリップ数と保存wavの上下限サンプルを照合する"></a>
## Comparar recortes de ganancia con extremos del WAV guardado

Desde `43a263d5`, MCP pasa la salida de ganancia directamente a la comparación. Windows y las cuatro guías verificaron dos recortes, tres extremos y un extremo superior adicional en cada ventana. La prueba independiente cotejó seis valores PCM y conservó ambos archivos. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

Ubuntu independiente y MCP stdio pasaron para `12e953db`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47412330146/job/145318866480)

Quedaba comparar posiciones de pico por canal en `sdk/portable-dsp/examples/standalone/wav_preview.py`. Windows usó inicio 3, ancho 2 y longitud 5. PCM anterior `[(500,-500),(-500,100),(0,0),(0,0),(100,100)]`; posterior `[(0,500),(500,-500),(0,700),(0,0),(100,0)]`. Tres fotogramas iniciales eran silenciosos. Las posiciones coincidieron con `[[3,3],[null,null],[7,7]]` y `[[4,3],[null,5],[7,null]]`. Faltaba IA externa. La publicación seguía en pausa.

<a id="対応する区間ごとにpcm16の上下限の件数を比較する"></a>
## Comparar recuentos de límites PCM16 en ventanas alineadas

Desde `fb4c97e3`, la comparación devuelve por ventana recuentos por canal de −32768 y 32767 y diferencias con signo por JSON independiente, JSON local o MCP. Windows verificó inicio desplazado, última ventana de un fotograma, exclusión de valores vecinos y conservación de ambos WAV. Pasaron MCP y las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

Ubuntu independiente y MCP stdio pasaron para `5e5455cb`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47410403617/job/145312063096)

Para preparar la secuencia, JSON Windows procesó seis fotogramas mono. Hubo dos recortes y tres muestras de salida en extremos. Cada ventana ganó un extremo superior. Coincidieron seis valores PCM y se conservó el original. Quedaba ampliar `check_gain_window_limits` en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. Faltaba IA externa. La publicación seguía en pausa.

<a id="全体のdcを除去した後に残る区間の偏りを確認する"></a>
## Comprobar sesgo local tras retirar el desplazamiento DC global

Desde `390e8896`, MCP encadena corrección DC global y comparación alineada. En Windows las medias quedaron en cero, las dos primeras ventanas conservaron sesgos opuestos y el último fotograma quedó en cero. MCP cotejó PCM y conservó ambos archivos. Se ejecutaron las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

Pasaron Ubuntu independiente y MCP stdio para `c20382e8`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47408974929/job/145307066251)

Quedaba comparar extremos PCM16 por canal y ventana en `sdk/portable-dsp/examples/standalone/wav_preview.py`. Windows usó `--inspect --include-window-pcm16-limits` en dos WAV y cotejó recuentos con signo y diferencias manuales desde 3, 5 y 7; la última ventana tenía un fotograma. Referencia: `artifacts/wav-gain-1796352668/window-endpoint-compare-reference.json`. Faltaba IA externa. La publicación seguía en pausa.

<a id="対応する区間ごとのdcオフセットを比較する"></a>
## Comparar desplazamiento DC entre ventanas alineadas

Desde `5ea180ed`, JSON independiente, JSON local y MCP devuelven DC y diferencia con signo por ventana y canal. Windows cotejó el inicio desplazado, la última ventana corta y `±65535/32768` entre extremos PCM16. Pasaron dos CTest, MCP y las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

Ubuntu CI de `5c87188b` pasó. Quedaba comparar el sesgo residual tras la corrección global en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. JSON Windows confirmó media global cero, sesgos opuestos en las dos primeras ventanas, PCM exacto y origen intacto. Referencia: `artifacts/wav-gain-1796352668/wav-dc-removal-residual-reference-diudle81/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de comparación DC](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47408038223/job/145303735247)

<a id="ゲイン処理後に指定範囲を比較する"></a>
## Comparar un rango tras aplicar ganancia

Desde `41489e59`, MCP aplica media ganancia y compara el mismo rango de origen. MCP Windows y las cuatro guías cotejaron ventanas de 2, 2 y 1 desde 5, 7 y 9. La última dio −0,015625 en ambos canales. Se verificaron cero recortes, coincidencia PCM y conservación de ambos archivos. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

Ubuntu CI de `70de8890` pasó. Quedaban desplazamiento DC y diferencias por ventana en `sdk/portable-dsp/examples/standalone/wav_preview.py`. Windows cotejó tres ventanas desplazadas con `artifacts/wav-dc-window-comparison-reference-4w226qpi/reference.json`; la primera dio `65535/32768` y `-65535/32768` entre extremos PCM16. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de la secuencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47407052827/job/145300306813)

<a id="加工前後のrmsを区間ごとに比較する"></a>
## Comparar RMS antes y después por ventanas consecutivas

Desde `099c6e24`, el JSON independiente, JSON local y MCP pueden devolver el RMS anterior, posterior y la diferencia con signo. Pasaron dos CTest Windows, MCP, CLI y las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

Ubuntu CI de `d1458f48` pasó. La siguiente prueba en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` empieza dentro del archivo y termina con una ventana corta. JSON Windows cotejó ventanas de 2, 2 y 1 desde 5, 7 y 9. Referencia: `artifacts/wav-gain-rms-window-reference-0dp2ub70/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de comparación RMS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47313388140/job/144974168517)

<a id="片チャンネルのピーク前後を書き出す"></a>
## Exportar el audio alrededor del pico de un canal

Desde `65752670`, MCP encuentra el pico derecho, extrae su entorno en estéreo y exporta solo ese canal como mono. Windows extrajo tres fotogramas centrados en el fotograma 7 y confirmó PCM `[0, -16384, 0]`. MCP conservó las dos entradas y pasaron las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

Quedaban comprobar Ubuntu y añadir RMS y diferencias por ventana a la comparación en `sdk/portable-dsp/examples/standalone/wav_preview.py`. La publicación seguía en pausa.

<a id="区間ごとに各チャンネルのピーク位置を調べる"></a>
## Encontrar el primer pico de cada canal en una ventana

Desde `f197724c`, `--include-window-peak-frames` e `includeWindowPeakFrames` devuelven el primer pico por canal contado desde el inicio del archivo. Un canal silencioso da `null`. Pasaron la referencia Windows, dos CTest, MCP y los cuatro ejemplos. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

Ubuntu CI de `6fff8d3c` pasó. Quedaba extraer alrededor de un pico y exportar solo ese canal en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. JSON Windows halló el pico derecho en el fotograma 7 y produjo `[0, -16384, 0]`. Referencia: `artifacts/wav-gain-1796352668/wav-right-peak-excerpt-8jbskv8s/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de posiciones](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47310971895/job/144965926534)

<a id="ゲイン処理前後のpcm16端点を区間ごとに比較する"></a>
## Comparar extremos PCM16 por ventana tras aplicar ganancia

Desde `bde77908`, MCP analiza por ventana, aplica ganancia y vuelve a analizar un WAV mono. Windows halló tres extremos y dos recortes efectivos. Una muestra de la primera ventana alcanza 32767 exactamente; las otras dos están en la siguiente. MCP cotejó PCM y el original, y se ejecutaron las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

Quedaban Ubuntu y las posiciones de primer pico por canal y ventana desde el inicio del archivo en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Referencia: `artifacts/wav-channel-window-peak-frames-4gqfjf3i/reference.json`. La publicación seguía en pausa.

<a id="区間ごとのpcm16端点のサンプルを数える"></a>
## Contar muestras en extremos PCM16 por ventanas

Desde `07740bd8`, `--include-window-pcm16-limits` e `includeWindowPcm16Limits` devuelven por ventana y canal los recuentos de −32.768 y 32.767. Windows cotejó inicio desplazado, valores vecinos, final corto y vacío. Pasaron dos CTest, MCP y los cuatro ejemplos. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

El CI Ubuntu de `4d24ec0e` pasó. Quedaba comparar los extremos antes y después de aplicar ganancia en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. JSON Windows confirmó tres extremos de salida y dos recortes efectivos. Referencia: `artifacts/wav-gain-1796352668/wav-gain-window-limits-4vnpu309/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de extremos](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47309658765/job/144961446339)

<a id="rmsが最も高い区間を切り出す"></a>
## Extraer la ventana con mayor RMS de canal

Desde `63074e0b`, MCP compara RMS por canal y extrae su máximo. La prueba Windows y las cuatro guías situaron el mayor pico izquierdo en la ventana desde el fotograma 0 y el mayor RMS izquierdo desde el 3. Se copiaron y cotejaron sus tres fotogramas estéreo. El original quedó intacto. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

Quedaban Ubuntu y contar extremos PCM16 por ventana en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Referencia: `artifacts/wav-window-pcm16-limits-reference-egm9l_nr/reference.json`. La publicación seguía en pausa.

<a id="区間ごとのチャンネル別rmsを測る"></a>
## Medir RMS por canal en ventanas sucesivas

Desde `9842588c`, `--include-window-rms` e `includeWindowRms` devuelven RMS en el orden de los canales para mono y estéreo. Windows coincidió con inicio desplazado, ventana final corta y rango vacío. Pasaron dos CTest, MCP y las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

Ubuntu CI de `5b6f0fdf` pasó. El siguiente ejemplo en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` distingue un transitorio de pico alto y un sonido sostenido de RMS alto. JSON Windows halló el pico máximo en la ventana desde 0 y el RMS desde 3 y extrajo esta última. Referencia: `artifacts/wav-gain-1796352668/wav-channel-rms-excerpt-haky86vt/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de RMS por ventana](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47308340826/job/144956977599)

<a id="偏りのある区間だけを補正する"></a>
## Corregir solo la ventana con desplazamiento

Desde `3f130be5`, MCP localiza una ventana sesgada con media global cero, la extrae, la corrige y la vuelve a medir. Windows obtuvo DC cero en ambos canales y PCM `(1024, 1024), (-1024, -1024)` sin recortes. Conservó original y fragmento sin corregir. Pasaron MCP y las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

Quedaban Ubuntu y añadir RMS por canal y ventana para mono y estéreo en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Referencia: `artifacts/wav-channel-window-rms-reference-_dwt15zp/reference.json`. La publicación seguía en pausa.

<a id="区間ごとのdcオフセットを測る"></a>
## Medir el desplazamiento DC por ventanas

Desde `84693eba`, `--include-window-dc-offset` e `includeWindowDcOffset` devuelven amplitud lineal media por canal y ventana. La última ventana corta usa su longitud real y el rango vacío queda sin ventanas. Pasaron la referencia en Windows, dos CTest, MCP y las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

Ubuntu CI de `dcaa29cb` pasó. Quedaba extraer y corregir solo una ventana sesgada en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. JSON en Windows cotejó el PCM corregido y conservó el original. Referencia: `artifacts/wav-window-dc-correction-reference-6d3lxtya/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de DC por ventana](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47305753749/job/144948192374)

<a id="逆極性の区間をモノラル試聴用に切り出す"></a>
## Extraer una ventana de polaridad opuesta para escucharla en mono

Desde `428738cd`, MCP busca una ventana de similitud negativa, la extrae y mezcla a mono. La referencia tiene similitud global cero y ventanas `1, -1, null`. La prueba MCP en Windows dio dos fotogramas mono a cero y conservó ambos archivos de entrada. Se ejecutaron las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

Quedaba comprobar Ubuntu y medir desplazamiento DC por ventana en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Los valores esperados están en `artifacts/wav-window-dc-reference-h49va1zr/reference.json`. Faltaba IA externa. La publicación seguía en pausa.

<a id="区間ごとにステレオの相似度を調べる"></a>
## Comparar similitud estéreo por ventanas consecutivas

Desde `1d787c8e`, `--include-stereo-window-similarity` e `includeStereoWindowSimilarity` devuelven producto escalar normalizado por ventana. Devuelven `null` en mono o si un lado está en silencio. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

Windows cotejó señales iguales, opuestas, ortogonales, un lado silencioso y el rango vacío. Pasaron dos CTest, MCP, las cuatro guías y Ubuntu CI para `18e0951f`. [CI Ubuntu de similitud por ventana](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47304441094/job/144943759919)

JSON local Windows extrajo dos fotogramas de polaridad opuesta de un WAV con similitud global cero. Ambos fotogramas mono fueron cero. Referencia: `artifacts/wav-gain-1796352668/wav-negative-window-preview-euhg935t/reference.json`. Quedaba añadirlo a `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. Faltaba IA externa. La publicación seguía en pausa.

<a id="区間ごとのmidside-rmsを測る"></a>
## Medir RMS Mid/Side por ventanas

Desde `6d00c7d7`, `--include-mid-side-window-rms` e `includeMidSideWindowRms` devuelven RMS previo al redondeo. La ventana final corta usa sus fotogramas reales. Mono da `null` y el rango vacío no genera ventanas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

Windows cotejó inicio desplazado, final corto y vacío con un WAV independiente. Pasaron dos CTest y MCP. En las guías, dos ventanas con igual pico Side dieron RMS `0.25` y `0.25 / sqrt(2)`. El CI Ubuntu de `cd249aba` pasó. [CI Ubuntu de RMS por ventana](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47303538033/job/144940743851)

Quedaba calcular similitud estéreo por ventana en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. `artifacts/wav-window-similarity-reference-b1hyj7lj/reference.json` contiene señales idénticas, opuestas, producto escalar cero y un lado silencioso. Las llamadas en Windows coincidieron. Faltaba IA externa. La publicación seguía en pausa.

<a id="sideピークが最も強い区間を切り出す"></a>
## Extraer la ventana con el pico Side más alto

Desde `f582b613`, MCP compara ventanas, localiza el pico exacto de la más fuerte y extrae el PCM circundante. En Windows eligió la última ventana corta y extrajo el fotograma 9 y el anterior. Pasaron MCP independiente y las cuatro guías. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

El CI Ubuntu de `22f9dd62` pasó. Quedaba añadir RMS Mid/Side por ventana en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Las referencias con inicio desplazado y ventana final corta están en `artifacts/wav-gain-1796352668/mid-side-window-rms-reference.json`. Las llamadas individuales en Windows coincidieron. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de la secuencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47301951533/job/144935412460)

<a id="区間ごとのmidsideピークを測る"></a>
## Medir picos Mid/Side en ventanas consecutivas

Desde `0e85cb1d`, `--include-mid-side-window-peaks` e `includeMidSideWindowPeaks` devuelven picos previos al redondeo en ventanas de longitud positiva. Las ventanas mono dan `null` y un rango vacío no produce ventanas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

Windows cotejó inicio desplazado, última ventana corta y rango vacío. Pasaron dos CTest, MCP y las cuatro guías. Quedaban Ubuntu y usar MCP para localizar y extraer la ventana de mayor pico Side. La publicación seguía en pausa.

<a id="ピーク位置の前後を切り出す"></a>
## Extraer los fotogramas alrededor de un pico

Desde `5b7c688e`, el ejemplo MCP localiza el pico Mid/Side y pide un fotograma adyacente a cada lado. En seis fotogramas se limitaron los rangos a `[0, 2)` y `[4, 6)` para el primer Mid y último Side. MCP Windows y las guías cotejaron PCM y conservaron el original. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

El CI Ubuntu de `3dd5f321` superó la secuencia. Quedaba informar picos Mid/Side de varias ventanas en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. La referencia `artifacts/wav-mid-side-windows-reference-_qs0vnax/reference.json` incluye inicio distinto de cero, ventana final corta y rango vacío. En Windows coincidió al medir cada ventana. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de la secuencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47300753147/job/144931388228)

<a id="midとsideのピーク位置を調べる"></a>
## Encontrar el primer fotograma de cada pico Mid y Side

Desde `85343676`, `--include-mid-side-peak-frames` e `includeMidSidePeakFrames` devuelven el primer máximo absoluto de cada componente desde el inicio. Una componente cero tiene posición `null` y mono devuelve `null` para todo el resultado. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

Pasaron dos CTest Windows, MCP, ejemplos y generación. Cambiar el inicio de 480 a 481 desplazó el pico Mid de igual amplitud a 481, mientras Side quedó en 482. El CI Ubuntu de `8d39a3f7` también pasó. [CI Ubuntu de posiciones](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47299902537/job/144928548549)

Quedaba añadir una extracción acotada en `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. JSON local Windows cotejó fragmentos de picos al comienzo y final con `artifacts/wav-peak-excerpt-reference-b59y0xfd/reference.json`. Faltaba IA externa. La publicación seguía en pausa.

<a id="wavのmidsideピークを測る"></a>
## Medir picos Mid/Side de un WAV

Desde `92d522fb`, `--include-mid-side-peak` e `includeMidSidePeak` devuelven amplitudes máximas absolutas de Mid y Side antes del redondeo PCM16. Estéreo silencioso o vacío devuelve cero en ambos; mono devuelve `null`. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

Windows coincidió en seis casos con picos aislados, medios pasos y extremos PCM16. Pasaron dos CTest, MCP y los ejemplos. Quedaban Ubuntu y devolver el primer fotograma de cada pico desde el inicio del archivo en `wav_gain.cpp`. La publicación seguía en pausa.

<a id="丸め前のmidと書き出したモノラルwavを比較する"></a>
## Comparar Mid sin redondear con el WAV mono escrito

Desde `82bf154f`, MCP analiza, mezcla a mono y reanaliza tres fotogramas cuya media cae entre valores PCM16 contiguos. Windows obtuvo RMS Mid `1/65536`, PCM mono `[1, -1, -1]` y RMS mono `1/32768`. Pasaron MCP independiente y las cuatro guías. [Comparar antes y después](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

El CI Ubuntu de `99c97b87` superó la secuencia. Quedaba añadir picos Mid/Side por rango en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Las referencias de pico junto al límite de bloque, extremos PCM, medio paso, silencio y vacío están en `artifacts/wav-mid-side-peak-reference-3z06wpqy/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [CI Ubuntu de la secuencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47296539291/job/144917372220)

<a id="wavのmidside-rmsを測る"></a>
## Medir RMS Mid/Side en un WAV

Desde `ee2eecc3`, `--include-mid-side-rms` e `includeMidSideRms` devuelven RMS lineal de la mitad de la suma y de la diferencia antes del redondeo PCM16. Estéreo silencioso o vacío devuelve dos ceros y mono `null`. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

En Windows coincidieron seis casos, incluidos medios pasos y 4.103 fotogramas casi al máximo con polaridad opuesta, donde Mid conserva `1/65536`. Pasaron dos CTest, MCP y las guías. Quedaban Ubuntu y comparar RMS antes y después de mezclar a mono en `test_wav_gain_mcp.py`. Faltaba IA externa. La publicación seguía en pausa.

<a id="極性を補正してモノラル化の結果を比較する"></a>
## Corregir la polaridad y comparar la mezcla mono

Desde `f74d509e`, el ejemplo MCP compara canales, invierte explícitamente el derecho, vuelve a analizar y mezcla a mono. Windows reprodujo similitud de −1 a 1 y PCM de `[0, 0, 0]` a `[8192, -4096, 0]`. Coincidieron los cuatro ejemplos. [Ejemplo de corrección de polaridad](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

Ubuntu CI de `d845b78a` superó la secuencia. Quedaba calcular el RMS de la mitad de la suma y de la diferencia en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. La referencia sin redondear incluye amplitud inferior a un paso, 4.103 fotogramas al máximo y con polaridad opuesta, silencio y rango vacío en `artifacts/wav-mid-side-rms-reference-tcfqiyg5/reference.json`. Faltaba probar IA externa. La publicación seguía en pausa. [CI Ubuntu de polaridad](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47295196022/job/144912913192)

<a id="wavの左右チャンネルを比較する"></a>
## Comparar los canales izquierdo y derecho de un WAV

Desde `6803721b`, `--include-stereo-similarity` y `includeStereoSimilarity` en JSON/MCP devuelven un `stereoSimilarity` para el rango. Es el producto escalar normalizado de las muestras simultáneas, incluido el desplazamiento DC. Mono, un canal silencioso o un rango vacío devuelven `null`. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

Windows coincidió con `1, -1, 0, null, null` y conservó los archivos. Pasaron dos CTest, MCP y las guías. Quedaban Ubuntu y encadenar comparación, inversión explícita, reinspección y mezcla mono en `test_wav_gain_mcp.py`. Faltaba verificar IA externa. La publicación seguía en pausa.
