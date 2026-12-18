<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-020.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-020.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-020.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-020.md)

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

[Todos los registros](PROGRESS.md) · 1901–2000

<a id="windowsとmacosの保存記録をlinuxで再検証する"></a>
## Revalidar las capturas de Windows y macOS

Windows publicó una captura VST3/CLAP y esta pasó la validación offline estricta. La descarga de ambas capturas en Linux quedó pendiente. `5c466cd5`. **Comandos e identificadores** `windows-tools-checkpoint`, `--expect-fixture`, `tools-checkpoint-evidence`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7884dc3a3d22f76e7d06d55ac753968a9bf56887/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7884dc3a3d22f76e7d06d55ac753968a9bf56887/docs/PROGRESS.md#windows%E3%81%A8macos%E3%81%AE%E4%BF%9D%E5%AD%98%E8%A8%98%E9%8C%B2%E3%82%92linux%E3%81%A7%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [Windows Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/job/145883959592) · [Windows Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/artifacts/15960598863)

<a id="windows-ciでvst3clapの保存とundoを照合する"></a>
## Comprobar guardado y Undo con VST3 y CLAP en Windows CI

La reproducción nativa con Visual Studio pasó localmente. Se incorporó a la distribución de Windows. `d56489a9`. **Comandos e identificadores** `actionlint`, `windows-tools-checkpoint`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c466cd5563fe6b08077de58efbef3ec70d9f3f0/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c466cd5563fe6b08077de58efbef3ec70d9f3f0/docs/PROGRESS.md#windows-ci%E3%81%A7vst3clap%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

<a id="保存の証跡を必須にして実vst3clapを照合する"></a>
## Exigir evidencia de guardado para VST3 y CLAP

El perfil estricto pasó en Windows con audio nativo y proyectos OSTFP guardados. `f9a39675`. **Comandos e identificadores** `--require-saved-ostfp`, `tools-au-reference`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d56489a9147174b1539da89d41eca50c706ab3e4/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d56489a9147174b1539da89d41eca50c706ab3e4/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E5%BF%85%E9%A0%88%E3%81%AB%E3%81%97%E3%81%A6%E5%AE%9Fvst3clap%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

<a id="外部ホストの一覧から再起動後のプラグインを照合する"></a>
## Identificar los plug-ins tras reiniciar el host

Se cotejaron los identificadores de instancia y de producto de cada sesión tras reiniciar el host JavaScript. `dabc4bac`. **Comandos e identificadores** `list-instances`, `tools-au-reference`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9a39675ca1f4f96e3920a88c572ffde56a8a04d/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9a39675ca1f4f96e3920a88c572ffde56a8a04d/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AE%E4%B8%80%E8%A6%A7%E3%81%8B%E3%82%89%E5%86%8D%E8%B5%B7%E5%8B%95%E5%BE%8C%E3%81%AE%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585316510/job/145878877954) · [Referencia](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="外部ホスト独自のインスタンスidで保存とundoを照合する"></a>
## Usar identificadores propios del host al guardar y deshacer

Pasaron los identificadores predeterminados y los suministrados por el cliente. Se rechazaron los intercambiados o duplicados. `ba23b10a`. **Comandos e identificadores** `--instance-ids`, `check_parameter_checkpoint.py --instance-ids`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dabc4bac592da146c565b2bc77ef31acbdba04d2/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dabc4bac592da146c565b2bc77ef31acbdba04d2/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E7%8B%AC%E8%87%AA%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%82%BF%E3%83%B3%E3%82%B9id%E3%81%A7%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="スコアの表示小節番号で試聴区間を選ぶ"></a>
## Seleccionar la audición mediante el número de compás mostrado

CLI y MCP compararon el compás mostrado cero y un origen desplazado con los compases de origen ordinales. `f6551427`. **Comandos e identificadores** `--display-bar`, `timeline.barOrigin`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ba23b10ae448a07eff7678a744be84b667f3d4fa/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ba23b10ae448a07eff7678a744be84b667f3d4fa/docs/PROGRESS.md#%E3%82%B9%E3%82%B3%E3%82%A2%E3%81%AE%E8%A1%A8%E7%A4%BA%E5%B0%8F%E7%AF%80%E7%95%AA%E5%8F%B7%E3%81%A7%E8%A9%A6%E8%81%B4%E5%8C%BA%E9%96%93%E3%82%92%E9%81%B8%E3%81%B6) · [Referencia](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [Ubuntu Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47584219815/job/145875377731)

<a id="選んだ小節をローカルmcpでレンダーする"></a>
## Renderizar un compás seleccionado mediante MCP local

El cliente MCP generó el WAV del compás elegido y lo cotejó con el render directo. `9b695f21`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f6551427727d4a609f8869d3430333059876bdbd/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f6551427727d4a609f8869d3430333059876bdbd/docs/PROGRESS.md#%E9%81%B8%E3%82%93%E3%81%A0%E5%B0%8F%E7%AF%80%E3%82%92%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%ABmcp%E3%81%A7%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [Referencia](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583775152/job/145873974365)

<a id="作曲済みcoreから選んだ小節だけを試聴する"></a>
## Escuchar un compás de un Core ya compuesto

El ejemplo proyecta el compás de origen a muestras, conserva los límites de las notas y permite reproducir solo ese tramo. `d506e582`. **Comandos e identificadores** `--start-bar`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b695f21234f528366c586309effe6d2432b4b51/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b695f21234f528366c586309effe6d2432b4b51/docs/PROGRESS.md#%E4%BD%9C%E6%9B%B2%E6%B8%88%E3%81%BFcore%E3%81%8B%E3%82%89%E9%81%B8%E3%82%93%E3%81%A0%E5%B0%8F%E7%AF%80%E3%81%A0%E3%81%91%E3%82%92%E8%A9%A6%E8%81%B4%E3%81%99%E3%82%8B) · [Referencia](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583355349/job/145872644453)

<a id="保存再起動の証跡をホストなしで再検証する"></a>
## Verificar las capturas sin abrir el host

El verificador offline vuelve a comprobar audio, guardado y reinicio a partir de la captura. `2fd23d7c`. **Comandos e identificadores** `--verify-evidence`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d506e582280ed02187f448f467e47f7a0df1bd7d/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d506e582280ed02187f448f467e47f7a0df1bd7d/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E5%86%8D%E8%B5%B7%E5%8B%95%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AA%E3%81%97%E3%81%A7%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

<a id="外部ホストのpcmと保存の証跡を出力する"></a>
## Exportar PCM y evidencia de guardado de un host externo

La referencia VST3/CLAP exportó los dos flujos PCM y los datos necesarios para reproducir la verificación. `60acb564`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fd23d7ca3e42f6351f9c8311ad678b2e839cb31/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fd23d7ca3e42f6351f9c8311ad678b2e839cb31/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AEpcm%E3%81%A8%E4%BF%9D%E5%AD%98%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E5%87%BA%E5%8A%9B%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582525454/job/145870043648)

<a id="vst3とclapの保存再起動後のpcmを照合する"></a>
## Cotejar el PCM de VST3 y CLAP tras guardar y reiniciar

La reproducción nativa externa en Windows verificó el PCM y la restauración del proyecto tras reiniciar. `2467b16c`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/60acb564b3cdb1bb2a994d95599d0b45135f4346/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/60acb564b3cdb1bb2a994d95599d0b45135f4346/docs/PROGRESS.md#vst3%E3%81%A8clap%E3%81%AE%E4%BF%9D%E5%AD%98%E5%86%8D%E8%B5%B7%E5%8B%95%E5%BE%8C%E3%81%AEpcm%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581993082/job/145868310582)

<a id="auv3のostfp保存を外部チェッカーに接続する"></a>
## Conectar el guardado AUv3 al verificador externo

El adaptador de Windows verificó SQLite, reintentos y Undo exacto. La prueba con el AUv3 nativo quedó pendiente en macOS. `b8b815de`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/70280710a0657051d0f1f16d79d6d46f8e79d98a/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/70280710a0657051d0f1f16d79d6d46f8e79d98a/docs/PROGRESS.md#auv3%E3%81%AEostfp%E4%BF%9D%E5%AD%98%E3%82%92%E5%A4%96%E9%83%A8%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC%E3%81%AB%E6%8E%A5%E7%B6%9A%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

<a id="外部アダプターの保存と再起動を共通手順で照合する"></a>
## Cotejar guardado y reinicio con un adaptador alternativo

Un segundo adaptador de Windows ejecutó el mismo protocolo de verificación de guardado. `aa5e1ec8`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b8b815de7d7e49d11e2a985698a2003c1568b5e6/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b8b815de7d7e49d11e2a985698a2003c1568b5e6/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8%E5%86%8D%E8%B5%B7%E5%8B%95%E3%82%92%E5%85%B1%E9%80%9A%E6%89%8B%E9%A0%86%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%82%92%E5%86%8D%E7%8F%BE%E3%81%99%E3%82%8B)

<a id="javascript試験ホストを再起動して保存値と音声を照合する"></a>
## Reiniciar el host JavaScript y cotejar valores y audio

La implementación JavaScript guardó y restauró los valores y se comprobó el PCM tras reabrir. `b083499c`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/aa5e1ec8ee8f5e2fab830d0a66c93746775ecb9c/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/aa5e1ec8ee8f5e2fab830d0a66c93746775ecb9c/docs/PROGRESS.md#javascript%E8%A9%A6%E9%A8%93%E3%83%9B%E3%82%B9%E3%83%88%E3%82%92%E5%86%8D%E8%B5%B7%E5%8B%95%E3%81%97%E3%81%A6%E4%BF%9D%E5%AD%98%E5%80%A4%E3%81%A8%E9%9F%B3%E5%A3%B0%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

<a id="javascriptの別実装へ共通ゲイン要求を送る"></a>
## Enviar la petición común de ganancia a un host JavaScript alternativo

La referencia JavaScript independiente aceptó el mismo contrato de ganancia. `2f40ceae`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b083499c8ca1ffae35adab572459a99703f9899e/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b083499c8ca1ffae35adab572459a99703f9899e/docs/PROGRESS.md#javascript%E3%81%AE%E5%88%A5%E5%AE%9F%E8%A3%85%E3%81%B8%E5%85%B1%E9%80%9A%E3%82%B2%E3%82%A4%E3%83%B3%E8%A6%81%E6%B1%82%E3%82%92%E9%80%81%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/parameter-pipe-host.mjs) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580262620/job/145862861923)

<a id="外部ホストを指定して共通ゲイン操作を検証する"></a>
## Indicar un host externo para comprobar cambios de ganancia

El comprobador pudo iniciar el host indicado y verificó el cambio de ganancia en la referencia nativa Windows. `2e598308`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2f40ceae7a28cd3558dbafe0de47923713f9681a/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2f40ceae7a28cd3558dbafe0de47923713f9681a/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%97%E3%81%A6%E5%85%B1%E9%80%9A%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="jsonパイプとmcpでundoの再送を照合する"></a>
## Cotejar el reintento de Undo por canal JSON y MCP

Ambos transportes devolvieron el resultado anterior sin pedir otra confirmación ni escribir de nuevo. `45875da0`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2e5983080c8a77ce156f5394b09335185973bab5/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2e5983080c8a77ce156f5394b09335185973bab5/docs/PROGRESS.md#json%E3%83%91%E3%82%A4%E3%83%97%E3%81%A8mcp%E3%81%A7undo%E3%81%AE%E5%86%8D%E9%80%81%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

<a id="別プロセスからauv3を操作し2台の音声を照合する"></a>
## Controlar dos AUv3 desde otro proceso

Se conectó el cliente por canal local al banco AUv3. En ese punto, faltaba verificar las dos salidas de audio nativas en CI. `a72b713d`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/45875da0c1f3c5dc9b96282693a912d8baf2fd55/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/45875da0c1f3c5dc9b96282693a912d8baf2fd55/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89auv3%E3%82%92%E6%93%8D%E4%BD%9C%E3%81%972%E5%8F%B0%E3%81%AE%E9%9F%B3%E5%A3%B0%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_au_parameter_tree.py) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

<a id="共通のゲイン操作を別プロセスから実行する"></a>
## Ejecutar el cambio común de ganancia en otro proceso

El cliente externo y la sesión nativa de Windows usaron el mismo contrato por canal local. `56681fec`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a72b713d0fcb371002332c7e41ba5b28ec60c348/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a72b713d0fcb371002332c7e41ba5b28ec60c348/docs/PROGRESS.md#%E5%85%B1%E9%80%9A%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_parameter_pipe.py) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%82%92%E5%86%8D%E7%8F%BE%E3%81%99%E3%82%8B)

<a id="3形式の即時ゲイン操作を共通の手順で照合する"></a>
## Cotejar la ganancia inmediata en tres formatos

La referencia Windows pasó con VST3 y CLAP. También se registró el resultado AUv3 en macOS. `023f09a6`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/56681fecedef238d25f78bd0b69de1e73ecea772/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/56681fecedef238d25f78bd0b69de1e73ecea772/docs/PROGRESS.md#3%E5%BD%A2%E5%BC%8F%E3%81%AE%E5%8D%B3%E6%99%82%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E5%85%B1%E9%80%9A%E3%81%AE%E6%89%8B%E9%A0%86%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578678462/job/145857856669)

<a id="ホストが用意したステレオ信号でランプを試聴する"></a>
## Escuchar una rampa con la señal estéreo del host

Windows comprobó el render con una entrada estéreo variable proporcionada por el host. `a24be929`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/023f09a668af6565ea7d9f8cdb19f47024b8b613/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/023f09a668af6565ea7d9f8cdb19f47024b8b613/docs/PROGRESS.md#%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%94%A8%E6%84%8F%E3%81%97%E3%81%9F%E3%82%B9%E3%83%86%E3%83%AC%E3%82%AA%E4%BF%A1%E5%8F%B7%E3%81%A7%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E8%A9%A6%E8%81%B4%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578128849/job/145856131692)

<a id="pythonでチャンネル別のバッファーを借用する"></a>
## Prestar búferes por canal en Python

El procesamiento planar de Python y las pruebas de MCP pasaron en Windows. `d84983fb`. **Comandos e identificadores** `supports_planar`, `process_planar`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a24be929f63d127d9343508b19bd68d1a57c85d5/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a24be929f63d127d9343508b19bd68d1a57c85d5/docs/PROGRESS.md#python%E3%81%A7%E3%83%81%E3%83%A3%E3%83%B3%E3%83%8D%E3%83%AB%E5%88%A5%E3%81%AE%E3%83%90%E3%83%83%E3%83%95%E3%82%A1%E3%83%BC%E3%82%92%E5%80%9F%E7%94%A8%E3%81%99%E3%82%8B) · [Referencia](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577866860)

<a id="c-abiでチャンネル別の音声にランプを引き継ぐ"></a>
## Conservar la rampa entre búferes por canal en la ABI de C

El cliente C instalado verificó el procesamiento planar con estado entre bloques. `5c27793a`. **Comandos e identificadores** `portable_dsp_c_gain_smoother_process_planar`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d84983fb1327e7c27ec1d24e7df0e96f7b609365/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d84983fb1327e7c27ec1d24e7df0e96f7b609365/docs/PROGRESS.md#c-abi%E3%81%A7%E3%83%81%E3%83%A3%E3%83%B3%E3%83%8D%E3%83%AB%E5%88%A5%E3%81%AE%E9%9F%B3%E5%A3%B0%E3%81%AB%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%90) · [Referencia](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577157751/job/145853017107)

<a id="pythonでportable-dspのランプを実行しmcpで回復する"></a>
## Procesar la rampa desde Python y recuperarla por MCP

Windows comprobó el suavizador de ganancia desde Python y la recuperación nativa por MCP. `3d610367`. **Comandos e identificadores** `GainSmoother`, `GainEvent`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c27793a1f0e6845d20b2f4b7f9afd3533358f8e/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c27793a1f0e6845d20b2f4b7f9afd3533358f8e/docs/PROGRESS.md#python%E3%81%A7portable-dsp%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%AE%9F%E8%A1%8C%E3%81%97mcp%E3%81%A7%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [Referencia](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576908058/job/145852210317)

<a id="portable-dspのc-abiでランプをブロック間に引き継ぐ"></a>
## Continuar una rampa entre bloques con la ABI de C

La vista previa de ABI 1 conserva el estado de la rampa entre llamadas y pasó las pruebas de Windows. `10d798f4`. **Comandos e identificadores** `portable_dsp_c_gain_smoother`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3d610367847dfb83f1dac90d9099b6b55ef5300b/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3d610367847dfb83f1dac90d9099b6b55ef5300b/docs/PROGRESS.md#portable-dsp%E3%81%AEc-abi%E3%81%A7%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E9%96%93%E3%81%AB%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%90) · [Referencia](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576440187/job/145850704100)

<a id="portable-dspの処理ブロック幅を変えてもランプのpcmが一致する"></a>
## Comprobar el PCM de rampa con distintos tamaños de bloque

En Windows coincidieron los resultados de Portable DSP al particionar el mismo render de distintas formas. `bffb582b`. **Comandos e identificadores** `sdk/portable-dsp/include/portable_dsp/c_api.h`, `sdk/portable-dsp/src/c_api.cpp`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b044367028db5de17f005fdb8965c2b1b6217c20/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b044367028db5de17f005fdb8965c2b1b6217c20/docs/PROGRESS.md#portable-dsp%E3%81%AE%E5%87%A6%E7%90%86%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E5%B9%85%E3%82%92%E5%A4%89%E3%81%88%E3%81%A6%E3%82%82%E3%83%A9%E3%83%B3%E3%83%97%E3%81%AEpcm%E3%81%8C%E4%B8%80%E8%87%B4%E3%81%99%E3%82%8B) · [Referencia](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

<a id="portable-dspで線形ランプを処理しmcpで音声を回復する"></a>
## Procesar una rampa lineal y recuperar el audio por MCP

Pasó la prueba de Windows que procesa la rampa en Portable DSP independiente y lee el resultado por MCP. `5a01c8e2`. **Comandos e identificadores** `GainTimeline`, `GainSmoother`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bffb582b0426505769b7ce56885fa35459fecfeb/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bffb582b0426505769b7ce56885fa35459fecfeb/docs/PROGRESS.md#portable-dsp%E3%81%A7%E7%B7%9A%E5%BD%A2%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%87%A6%E7%90%86%E3%81%97mcp%E3%81%A7%E9%9F%B3%E5%A3%B0%E3%82%92%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [Referencia](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575336138/job/145847247582)

<a id="独立したportable-dspの試聴音声をmcpで回復する"></a>
## Recuperar el audio de Portable DSP por MCP

La audición con tiempo definido pasó en Windows usando la ABI de C de Portable DSP. `6ebafd1c`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5a01c8e211c46bbc69a81eaf19948d827426adad/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5a01c8e211c46bbc69a81eaf19948d827426adad/docs/PROGRESS.md#%E7%8B%AC%E7%AB%8B%E3%81%97%E3%81%9Fportable-dsp%E3%81%AE%E8%A9%A6%E8%81%B4%E9%9F%B3%E5%A3%B0%E3%82%92mcp%E3%81%A7%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

<a id="長い試聴結果をauv3の連続ブロックで生成する"></a>
## Generar una audición larga en bloques AUv3 consecutivos

Se preparó la verificación de bloques consecutivos; quedaba la ejecución nativa en macOS. `d093e39d`. **Comandos e identificadores** `examples/sdk/tools-editing/check_timed_audio_mcp.py`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3b5b4d0b2345bca85797bae8a07c767ef76ca170/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3b5b4d0b2345bca85797bae8a07c767ef76ca170/docs/PROGRESS.md#%E9%95%B7%E3%81%84%E8%A9%A6%E8%81%B4%E7%B5%90%E6%9E%9C%E3%82%92auv3%E3%81%AE%E9%80%A3%E7%B6%9A%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

<a id="レンダー完了後に失われた音声idを照会し直す"></a>
## Recuperar el identificador de audio tras perder la respuesta

El cliente Windows recuperó el descriptor del render terminado después de cancelar su respuesta MCP. `d8ff842b`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d093e39dc04945459b2b7c372e8982000e683810/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d093e39dc04945459b2b7c372e8982000e683810/docs/PROGRESS.md#%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E5%AE%8C%E4%BA%86%E5%BE%8C%E3%81%AB%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E9%9F%B3%E5%A3%B0id%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%97%E7%9B%B4%E3%81%99) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574012118/job/145843094818)

<a id="1件の応答に収まらない試聴pcmを分割取得する"></a>
## Leer PCM de audición en fragmentos

Windows verificó la lectura por fragmentos limitada a la conexión; faltaba la prueba nativa en macOS. `51bef891`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d8ff842bcf2fbdd45ff77234ac8db15be1f9044d/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d8ff842bcf2fbdd45ff77234ac8db15be1f9044d/docs/PROGRESS.md#1%E4%BB%B6%E3%81%AE%E5%BF%9C%E7%AD%94%E3%81%AB%E5%8F%8E%E3%81%BE%E3%82%89%E3%81%AA%E3%81%84%E8%A9%A6%E8%81%B4pcm%E3%82%92%E5%88%86%E5%89%B2%E5%8F%96%E5%BE%97%E3%81%99%E3%82%8B) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47573698804/job/145842095672)

<a id="外部クライアントが時間指定操作の応答を検証できるようにする"></a>
## Validar el esquema de respuesta de operaciones con tiempo

Los clientes externos comprobaron respuestas de los adaptadores nativos de Windows contra los esquemas publicados. `ee11b3df`. **Comandos e identificadores** `describe`, `tools/list`, `examples/sdk/tools-editing/parameter_pipe.py`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d46102480f33168b3a626cf9dbc6e472d60f51a/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d46102480f33168b3a626cf9dbc6e472d60f51a/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%99%82%E9%96%93%E6%8C%87%E5%AE%9A%E6%93%8D%E4%BD%9C%E3%81%AE%E5%BF%9C%E7%AD%94%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572949960/job/145839732615)

<a id="mcpのレンダー応答からpcmの並び順を読めるようにする"></a>
## Leer el orden del PCM en la respuesta MCP

Windows verificó los metadatos explícitos de audio; el caso nativo AUv3 seguía pendiente en ese punto. `f9b00639`. **Comandos e identificadores** `audioFormat`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ee11b3dfd2994f4f62e72992b1daa1bd069665a2/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ee11b3dfd2994f4f62e72992b1daa1bd069665a2/docs/PROGRESS.md#mcp%E3%81%AE%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E5%BF%9C%E7%AD%94%E3%81%8B%E3%82%89pcm%E3%81%AE%E4%B8%A6%E3%81%B3%E9%A0%86%E3%82%92%E8%AA%AD%E3%82%81%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

<a id="vst3clapのステップを別プロセスのmcpからレンダーする"></a>
## Renderizar pasos VST3 y CLAP desde MCP en otro proceso

Los adaptadores nativos VST3 y CLAP pasaron la prueba de cambios por paso con el cliente MCP. `0f2adc94`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9b006394efbd273a61f726985226dec6a100cd1/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9b006394efbd273a61f726985226dec6a100cd1/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%B9%E3%83%86%E3%83%83%E3%83%97%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%AEmcp%E3%81%8B%E3%82%89%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E6%99%82%E5%88%BB%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B%E6%93%8D%E4%BD%9C%E3%81%AE%E5%85%AC%E9%96%8B)

<a id="vst3clapのステップを同じ時間指定契約で再生する"></a>
## Reproducir pasos VST3 y CLAP con el mismo contrato temporal

Windows verificó la renderización con el contrato compartido y permisos limitados a la conexión. `29a28c8c`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0f2adc945a59022900c44309f5be16a928d19165/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0f2adc945a59022900c44309f5be16a928d19165/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%B9%E3%83%86%E3%83%83%E3%83%97%E3%82%92%E5%90%8C%E3%81%98%E6%99%82%E9%96%93%E6%8C%87%E5%AE%9A%E5%A5%91%E7%B4%84%E3%81%A7%E5%86%8D%E7%94%9F%E3%81%99%E3%82%8B) · [Referencia](../../../../examples/sdk/tools-editing/check_native_automation.py)

<a id="照会したブロックを別プロセスから一度だけレンダーする"></a>
## Renderizar una vez el bloque consultado desde otro proceso

Se implementó el render de uso único por canal local y MCP. Faltaba comprobar macOS. `a8738030`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/29a28c8cd7b197cfc83e26c94c1375d966d3d13a/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/29a28c8cd7b197cfc83e26c94c1375d966d3d13a/docs/PROGRESS.md#%E7%85%A7%E4%BC%9A%E3%81%97%E3%81%9F%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E4%B8%80%E5%BA%A6%E3%81%A0%E3%81%91%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385)

<a id="外部のローカルクライアントが時刻指定の許可を照会する"></a>
## Consultar permisos de tiempo desde un cliente local externo

Los clientes de canal y MCP verificaron el descubrimiento acotado. La prueba temporal nativa en macOS seguía pendiente. `09c11d4e`. **Comandos e identificadores** `read-timed-offer`, `ostf_read_timed_offer`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a8738030535e2481fe13ceb6f0fb867f94924e77/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a8738030535e2481fe13ceb6f0fb867f94924e77/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%81%AE%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%81%AE%E8%A8%B1%E5%8F%AF%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263)

<a id="前のブロックから続くランプの途中に新しい操作を予約しない"></a>
## Evitar reservas dentro de una rampa que continúa del bloque previo

La prueba de reserva entre bloques quedó preparada para el AUv3 de macOS. `f5d00d3e`. **Comandos e identificadores** `describe`, `examples/sdk/tools-editing/parameter_pipe.py`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/069c7cd724ffad69e7d4fce9fe84c8602a854c69/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/069c7cd724ffad69e7d4fce9fe84c8602a854c69/docs/PROGRESS.md#%E5%89%8D%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%8B%E3%82%89%E7%B6%9A%E3%81%8F%E3%83%A9%E3%83%B3%E3%83%97%E3%81%AE%E9%80%94%E4%B8%AD%E3%81%AB%E6%96%B0%E3%81%97%E3%81%84%E6%93%8D%E4%BD%9C%E3%82%92%E4%BA%88%E7%B4%84%E3%81%97%E3%81%AA%E3%81%84) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

<a id="確認中に取り消したランプ権限でレンダーを開始しない"></a>
## Impedir el render si el permiso se revoca al confirmar

La simulación verificó la revocación durante la confirmación antes del envío al procesador. `5ab84e84`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f5d00d3e5c6f3de474e392e05305618c25c13190/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f5d00d3e5c6f3de474e392e05305618c25c13190/docs/PROGRESS.md#%E7%A2%BA%E8%AA%8D%E4%B8%AD%E3%81%AB%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%9F%E3%83%A9%E3%83%B3%E3%83%97%E6%A8%A9%E9%99%90%E3%81%A7%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%82%92%E9%96%8B%E5%A7%8B%E3%81%97%E3%81%AA%E3%81%84) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465)

<a id="共通提案でオフラインの線形ランプを許可する"></a>
## Admitir rampas lineales fuera de línea en la propuesta común

Se implementó la operación de borrador compartida; quedaba la confirmación nativa en macOS. `767afabb`. **Comandos e identificadores** `ramp-typed-plugin-parameter`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5ab84e8488670517127005d266cbb3c11c1d6a74/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5ab84e8488670517127005d266cbb3c11c1d6a74/docs/PROGRESS.md#%E5%85%B1%E9%80%9A%E6%8F%90%E6%A1%88%E3%81%A7%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E3%81%AE%E7%B7%9A%E5%BD%A2%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E8%A8%B1%E5%8F%AF%E3%81%99%E3%82%8B) · [Referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450)

<a id="同じauv3ブロックにテンポ変更前後のランプを予約する"></a>
## Programar rampas antes y después del tempo en un bloque AUv3

La prueba local verificó la división en el punto de cambio de tempo dentro del bloque. `e9e397a3`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/94bd43433c96904582c36d6ae288f8a3af90d9b7/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/94bd43433c96904582c36d6ae288f8a3af90d9b7/docs/PROGRESS.md#%E5%90%8C%E3%81%98auv3%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%AB%E3%83%86%E3%83%B3%E3%83%9D%E5%A4%89%E6%9B%B4%E5%89%8D%E5%BE%8C%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E4%BA%88%E7%B4%84%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

<a id="テンポ変更をまたぐ線形ゲインをauv3で再生する"></a>
## Reproducir ganancia lineal AUv3 a través de un cambio de tempo

La prueba local verificó la rampa nativa al separar sus tramos conforme al tempo. `3a06a1ed`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1948ee4065ae0af6dbb6989abfb90cb99f6e039/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1948ee4065ae0af6dbb6989abfb90cb99f6e039/docs/PROGRESS.md#%E3%83%86%E3%83%B3%E3%83%9D%E5%A4%89%E6%9B%B4%E3%82%92%E3%81%BE%E3%81%9F%E3%81%90%E7%B7%9A%E5%BD%A2%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92auv3%E3%81%A7%E5%86%8D%E7%94%9F%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873)

<a id="ostfpの線形ゲイン区間をauv3のランプへ渡す"></a>
## Pasar un tramo de ganancia lineal OSTFP a AUv3

El ejemplo reprodujo localmente la automatización lineal guardada como una rampa del AUv3. `615a9aa1`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1e190696226003beef3aa263b4e6856a2a69904/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1e190696226003beef3aa263b4e6856a2a69904/docs/PROGRESS.md#ostfp%E3%81%AE%E7%B7%9A%E5%BD%A2%E3%82%B2%E3%82%A4%E3%83%B3%E5%8C%BA%E9%96%93%E3%82%92auv3%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%81%B8%E6%B8%A1%E3%81%99) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567939033/job/145823880694)

<a id="auv3のゲインランプを2つのブロックで試す"></a>
## Probar una rampa AUv3 en dos bloques

Se implementó el ensayo de la frontera entre los dos bloques con una rampa nativa. `e9ea49fc`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fd7fb705974b069f33d6aa8b21675498bdc7434e/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fd7fb705974b069f33d6aa8b21675498bdc7434e/docs/PROGRESS.md#auv3%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E3%83%A9%E3%83%B3%E3%83%97%E3%82%922%E3%81%A4%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E8%A9%A6%E3%81%99) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727) · [Referencia](https://developer.apple.com/documentation/audiotoolbox/auscheduleparameterblock)

<a id="auv3のブロック境界と丸め後の衝突を検証する"></a>
## Comprobar fronteras AUv3 y colisiones de redondeo

La prueba local verificó la frontera y el rechazo si dos puntos terminan en la misma posición tras redondear. `153c25a8`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/50f037d71bc5a3f35d35fad7f0cb942c172436b0/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/50f037d71bc5a3f35d35fad7f0cb942c172436b0/docs/PROGRESS.md#auv3%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E5%A2%83%E7%95%8C%E3%81%A8%E4%B8%B8%E3%82%81%E5%BE%8C%E3%81%AE%E8%A1%9D%E7%AA%81%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

<a id="auv3の時刻指定を連続する2ブロックで検証する"></a>
## Comprobar tiempo y lectura en dos bloques AUv3

Pasó la prueba local de bloques consecutivos con lectura del valor del parámetro. `909ca56a`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/de969d413eacce20d7f045943f9a3f975c441fff/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/de969d413eacce20d7f045943f9a3f975c441fff/docs/PROGRESS.md#auv3%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E9%80%A3%E7%B6%9A%E3%81%99%E3%82%8B2%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317)

<a id="auv3の1ブロックに時刻指定の2点を渡す"></a>
## Enviar dos puntos con tiempo a un bloque AUv3

Pasó la verificación local de dos cambios programados en el mismo bloque. `aee09379`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d782465a6fbe8c69c0f01ff1f9ed90484e73de5/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d782465a6fbe8c69c0f01ff1f9ed90484e73de5/docs/PROGRESS.md#auv3%E3%81%AE1%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%AB%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%81%AE2%E7%82%B9%E3%82%92%E6%B8%A1%E3%81%99) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105)

<a id="typescript-sdkの時刻指定提案をauv3に渡す"></a>
## Enviar una propuesta temporal TypeScript a AUv3

El caso local verificó la propuesta del SDK TypeScript en el flujo AUv3. `b850def1`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/46f5e0878bf7a6fce0709a472f3527217529d780/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/46f5e0878bf7a6fce0709a472f3527217529d780/docs/PROGRESS.md#typescript-sdk%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E6%8F%90%E6%A1%88%E3%82%92auv3%E3%81%AB%E6%B8%A1%E3%81%99) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565253237/job/145815430212)

<a id="auv3の時刻指定をホストが発行したブロックへ限定する"></a>
## Limitar el tiempo AUv3 al bloque autorizado por el host

La simulación local comprobó que el paso fuera de línea usa únicamente el bloque negociado. `f212378e`. **Comandos e identificadores** `automate-typed-plugin-parameter`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9dc791c73f760073afb8d791d8824e740a0d272/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9dc791c73f760073afb8d791d8824e740a0d272/docs/PROGRESS.md#auv3%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%99%BA%E8%A1%8C%E3%81%97%E3%81%9F%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%B8%E9%99%90%E5%AE%9A%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564884233/job/145814269214)

<a id="auv3試験用ユニットでサンプル位置を指定する"></a>
## Indicar una posición de muestra en el AUv3 de prueba

Se verificó la posición calculada desde el paquete. Quedaba ejecutar la reproducción nativa. `1256bdd3`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f4173496d18600ce95295c1ea4306f11a8b98ecf/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f4173496d18600ce95295c1ea4306f11a8b98ecf/docs/PROGRESS.md#auv3%E8%A9%A6%E9%A8%93%E7%94%A8%E3%83%A6%E3%83%8B%E3%83%83%E3%83%88%E3%81%A7%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E4%BD%8D%E7%BD%AE%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564420518/job/145812821276) · [Referencia](https://developer.apple.com/documentation/audiotoolbox/aueventsampletime)

<a id="auv3のmcp確定結果を接続権限で制限する"></a>
## Limitar los recibos AUv3 al permiso MCP vigente

Se comprobaron la revocación de acceso y la reapertura de un proyecto con un nuevo ámbito de conexión. `db4f38a1`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/8efaecc0558fb4a14bc4c9bb4194eba956a964fd/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/8efaecc0558fb4a14bc4c9bb4194eba956a964fd/docs/PROGRESS.md#auv3%E3%81%AEmcp%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E6%8E%A5%E7%B6%9A%E6%A8%A9%E9%99%90%E3%81%A7%E5%88%B6%E9%99%90%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

<a id="外部mcpクライアントからauv3の確定結果を読み直す"></a>
## Recuperar el resultado de guardado AUv3 desde otro cliente MCP

La simulación local recuperó el resultado confirmado tras cancelar una respuesta en el recorrido de guardado. `f5e05efd`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c490654c9e9c979a550299c5cc80443a3470c94f/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c490654c9e9c979a550299c5cc80443a3470c94f/docs/PROGRESS.md#%E5%A4%96%E9%83%A8mcp%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8B%E3%82%89auv3%E3%81%AE%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E8%AA%AD%E3%81%BF%E7%9B%B4%E3%81%99) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563661073/job/145810443670)

<a id="auv3のsqlite確定後に応答が失われた場合を検証する"></a>
## Recuperar AUv3 cuando se pierde la respuesta tras confirmar SQLite

La prueba local recuperó el recibo después de la confirmación durable, sin repetir los efectos de la edición. `b73f7702`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9207961e0146b677e2ccc8433607d499f7f6bdae/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9207961e0146b677e2ccc8433607d499f7f6bdae/docs/PROGRESS.md#auv3%E3%81%AEsqlite%E7%A2%BA%E5%AE%9A%E5%BE%8C%E3%81%AB%E5%BF%9C%E7%AD%94%E3%81%8C%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E5%A0%B4%E5%90%88%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

<a id="auv3のapplyとundoを確定前に中断する"></a>
## Interrumpir Apply y Undo de AUv3 antes de confirmar

Se verificaron la cancelación previa al guardado y un reintento posterior de la operación. `74f65d06`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6e82dcd133a8a849391935512cb4b24271d34e63/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6e82dcd133a8a849391935512cb4b24271d34e63/docs/PROGRESS.md#auv3%E3%81%AEapply%E3%81%A8undo%E3%82%92%E7%A2%BA%E5%AE%9A%E5%89%8D%E3%81%AB%E4%B8%AD%E6%96%AD%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563000763/job/145808336589)

<a id="auv3の保存とundoをsqliteで照合する"></a>
## Verificar guardado y Undo de AUv3 con SQLite

La validación comparó guardado, recuperación y bytes del archivo después de Undo con los modos DELETE y WAL. `dc6a996c`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/59d9d56bf2ed31082886e3cb3e7afaf62952d249/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/59d9d56bf2ed31082886e3cb3e7afaf62952d249/docs/PROGRESS.md#auv3%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92sqlite%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562598306/job/145807082618)

<a id="ostfpのau状態素材を両sdkで差し替える"></a>
## Sustituir el estado AU de un OSTFP con ambos SDK

Los dos SDK produjeron el mismo resultado al reemplazar el estado de un único dispositivo AU. `0fe73d14`. **Comandos e identificadores** `au`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3963e4380ec27f2c13602d2cab60cb0ba76b6cec/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3963e4380ec27f2c13602d2cab60cb0ba76b6cec/docs/PROGRESS.md#ostfp%E3%81%AEau%E7%8A%B6%E6%85%8B%E7%B4%A0%E6%9D%90%E3%82%92%E4%B8%A1sdk%E3%81%A7%E5%B7%AE%E3%81%97%E6%9B%BF%E3%81%88%E3%82%8B) · [Referencia](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

<a id="auv3固有のドキュメント状態を別プロセスで復元する"></a>
## Restaurar el estado AUv3 del documento en otro proceso

Quedó preparada la repetición del estado nativo del documento en un proceso nuevo de macOS. `c2cc4224`. **Comandos e identificadores** `fullStateForDocument`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/050ad8708081db49bf14677988faf08cef564197/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/050ad8708081db49bf14677988faf08cef564197/docs/PROGRESS.md#auv3%E5%9B%BA%E6%9C%89%E3%81%AE%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%8A%B6%E6%85%8B%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%A7%E5%BE%A9%E5%85%83%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211) · [Referencia](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/fullstatefordocument)

<a id="auv3の開始ゲインをostfpに保存して読み戻す"></a>
## Guardar y leer la ganancia inicial AUv3 en OSTFP

Se comprobó el paquete con la ganancia inicial. En ese momento quedaba la reproducción nativa. `737635fe`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a265bd62816cde1330f313f85c67d29143d1a51d/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a265bd62816cde1330f313f85c67d29143d1a51d/docs/PROGRESS.md#auv3%E3%81%AE%E9%96%8B%E5%A7%8B%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E3%81%A6%E8%AA%AD%E3%81%BF%E6%88%BB%E3%81%99) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

<a id="auv3の編集とundoをオフライン音声で照合する"></a>
## Cotejar edición y Undo de AUv3 en audio offline

Se preparó la repetición de audio fuera de línea para cotejar la edición y su restauración en macOS. `d7f958c1`. **Comandos e identificadores** `[0.375, -0.1875, 0.09375, -0.375]`, `[0.125, -0.0625, 0.03125, -0.125]`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7b513f0f66ee342f217b15b36ae64e21a1de10ff/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7b513f0f66ee342f217b15b36ae64e21a1de10ff/docs/PROGRESS.md#auv3%E3%81%AE%E7%B7%A8%E9%9B%86%E3%81%A8undo%E3%82%92%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E9%9F%B3%E5%A3%B0%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374) · [Referencia](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/renderblock)

<a id="同一のauv3を2個開いたときの編集先を検証する"></a>
## Verificar el destino de una edición con dos instancias AUv3 iguales

La prueba local comprobó que la edición se aplica solo a la instancia identificada. `b69c36c5`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21b28f9088217a9255f0f488463f79231873d0b1/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21b28f9088217a9255f0f488463f79231873d0b1/docs/PROGRESS.md#%E5%90%8C%E4%B8%80%E3%81%AEauv3%E3%82%922%E5%80%8B%E9%96%8B%E3%81%84%E3%81%9F%E3%81%A8%E3%81%8D%E3%81%AE%E7%B7%A8%E9%9B%86%E5%85%88%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560670324/job/145800942206)

<a id="typescript-sdkの編集提案をauv3へ渡す"></a>
## Enviar a AUv3 una propuesta del SDK TypeScript

La propuesta TypeScript se verificó localmente antes de comprobarla con el AUv3 nativo. `2e946df1`. **Comandos e identificadores** `9007199254740993`, `1`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/82b2813ad1305159eb63df6e0e00f2414719177b/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/82b2813ad1305159eb63df6e0e00f2414719177b/docs/PROGRESS.md#typescript-sdk%E3%81%AE%E7%B7%A8%E9%9B%86%E6%8F%90%E6%A1%88%E3%82%92auv3%E3%81%B8%E6%B8%A1%E3%81%99) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

<a id="auv3のパラメーターツリーを共通カタログに接続する"></a>
## Conectar el árbol de parámetros AUv3 al catálogo común

Se preparó una prueba del árbol de parámetros en proceso y quedaba probarlo en macOS. `8aa3f99e`. **Comandos e identificadores** `9007199254740993`, `1`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4dc4a61defc2f242f1310d968db94df337d58581/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4dc4a61defc2f242f1310d968db94df337d58581/docs/PROGRESS.md#auv3%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E3%83%84%E3%83%AA%E3%83%BC%E3%82%92%E5%85%B1%E9%80%9A%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0%E3%81%AB%E6%8E%A5%E7%B6%9A%E3%81%99%E3%82%8B) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560092243/job/145799127402)

<a id="auゲインの即時変更と時刻指定を区別する"></a>
## Distinguir la ganancia AU inmediata de la programada

La evaluación local aceptó la edición inmediata y denegó el caso programado que la capacidad publicada no ofrecía. `41e16d4b`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fa321eed6b0291dc4ce29c3dee0038a74ecb17be/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fa321eed6b0291dc4ce29c3dee0038a74ecb17be/docs/PROGRESS.md#au%E3%82%B2%E3%82%A4%E3%83%B3%E3%81%AE%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%81%A8%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E5%8C%BA%E5%88%A5%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559643775/job/145797702785)

<a id="audio-unitのゲインが落ち着く位置を測る"></a>
## Medir en qué punto se estabiliza la ganancia AU

Se amplió la medición de asentamiento de la ganancia. La ejecución y sus resultados nativos quedaban pendientes. `542bfb15`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/558a2b5194dfc53e504d23c8429d3689f1b4b5b6/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/558a2b5194dfc53e504d23c8429d3689f1b4b5b6/docs/PROGRESS.md#audio-unit%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E3%81%8C%E8%90%BD%E3%81%A1%E7%9D%80%E3%81%8F%E4%BD%8D%E7%BD%AE%E3%82%92%E6%B8%AC%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

<a id="ostfpの曲中ゲインをaudio-unitのサンプル位置へ渡す"></a>
## Pasar la ganancia de OSTFP a una posición de muestra AU

Se verificó la conversión de la posición guardada a muestras. Quedaba cotejar el audio nativo. `a4d4214e`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/15cd75bd3704a06df1953842ee99ac28544932d1/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/15cd75bd3704a06df1953842ee99ac28544932d1/docs/PROGRESS.md#ostfp%E3%81%AE%E6%9B%B2%E4%B8%AD%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92audio-unit%E3%81%AE%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E4%BD%8D%E7%BD%AE%E3%81%B8%E6%B8%A1%E3%81%99) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

<a id="auの開始ゲインをostfpで保持する"></a>
## Conservar en OSTFP la ganancia inicial de AU

Se verificaron guardado y reapertura del paquete. Restaba el ensayo de reproducción nativa. `f459f625`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dfef1c298db2efc201d229dedad0e922f04b97a6/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dfef1c298db2efc201d229dedad0e922f04b97a6/docs/PROGRESS.md#au%E3%81%AE%E9%96%8B%E5%A7%8B%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92ostfp%E3%81%A7%E4%BF%9D%E6%8C%81%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

<a id="macosのaudio-unitでオフライン出力を照合する"></a>
## Cotejar la salida offline de Audio Unit en macOS

Se preparó el ensayo de audio fuera de línea para la ejecución en el CI de macOS. `e7ed6fe5`. **Comandos e identificadores** `[0.5, -0.25, 0.125, -0.5]`, `[0.125, -0.0625, 0.03125, -0.125]`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3aedb1e6a816e7b1187f4b4547523c23d489be03/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3aedb1e6a816e7b1187f4b4547523c23d489be03/docs/PROGRESS.md#macos%E3%81%AEaudio-unit%E3%81%A7%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E5%87%BA%E5%8A%9B%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

<a id="macosのaudio-unitを共通操作で検証する"></a>
## Comprobar Audio Unit de macOS con las operaciones comunes

El host de referencia AudioToolbox quedó preparado para la prueba nativa en CI. `4e6c63e2`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/55c5407e3550c676955c1ca426307004388775a9/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/55c5407e3550c676955c1ca426307004388775a9/docs/PROGRESS.md#macos%E3%81%AEaudio-unit%E3%82%92%E5%85%B1%E9%80%9A%E6%93%8D%E4%BD%9C%E3%81%A7%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557529637/job/145791075705)

<a id="返信を失ったundoの確定結果を照会する"></a>
## Recuperar el resultado de Undo si se pierde su respuesta

La consulta recuperó el Undo confirmado tras SQLite. Un Undo cancelado antes del guardado no dejó recibo. `bded839d`. **Comandos e identificadores** `requestId`, `projectRevision`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4e6c63e2a5ae0c0f64625a778d227f83d2ffc768/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4e6c63e2a5ae0c0f64625a778d227f83d2ffc768/docs/PROGRESS.md#%E8%BF%94%E4%BF%A1%E3%82%92%E5%A4%B1%E3%81%A3%E3%81%9Fundo%E3%81%AE%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpからostfpに保存し取り消しとundoを照合する"></a>
## Guardar OSTFP por MCP y comprobar cancelación y Undo

Se comprobó el efecto de cancelar antes y después del límite de confirmación SQLite. `a1f44a88`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bded839d8d04e7c106540db9801461f8a89ccad8/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bded839d8d04e7c106540db9801461f8a89ccad8/docs/PROGRESS.md#mcp%E3%81%8B%E3%82%89ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpの操作をホスト指定の制御スレッドで実行する"></a>
## Ejecutar operaciones MCP en el hilo de control del host

La prueba del ciclo de vida verificó que el host conserva el control del hilo de ejecución. `c2948f47`. **Comandos e identificadores** `run_on_host(operation, is_cancelled)`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a1f44a888843ec72a17481daff8355a146cfc0bf/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a1f44a888843ec72a17481daff8355a146cfc0bf/docs/PROGRESS.md#mcp%E3%81%AE%E6%93%8D%E4%BD%9C%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E6%8C%87%E5%AE%9A%E3%81%AE%E5%88%B6%E5%BE%A1%E3%82%B9%E3%83%AC%E3%83%83%E3%83%89%E3%81%A7%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpの取り消しと重複要求を照合する"></a>
## Cotejar cancelaciones y solicitudes repetidas de MCP

Se verificó la continuidad de recibos y la cancelación de una escritura nativa por MCP stdio. `0e8a8899`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c2948f47c4428375cf34a7aab8c835763ec646a3/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c2948f47c4428375cf34a7aab8c835763ec646a3/docs/PROGRESS.md#mcp%E3%81%AE%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%A8%E9%87%8D%E8%A4%87%E8%A6%81%E6%B1%82%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpからvst3clapの共通操作を試す"></a>
## Probar operaciones comunes VST3 y CLAP por MCP

El servidor opcional MCP stdio se probó con VST3 y CLAP nativos en Windows. `4a80eb5a`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0e8a88992b47638a9aae54937dc07ac12eff18da/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0e8a88992b47638a9aae54937dc07ac12eff18da/docs/PROGRESS.md#mcp%E3%81%8B%E3%82%89vst3clap%E3%81%AE%E5%85%B1%E9%80%9A%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="別プロセスのクライアントが操作と入力を発見する"></a>
## Descubrir operaciones y entradas desde otro proceso

Los clientes Python y Node.js descubrieron los métodos legibles por máquina antes de invocarlos. `04671dc7`. **Comandos e identificadores** `describe`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4a80eb5a4712b57b17a2c55e238cc2359d3f97b1/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4a80eb5a4712b57b17a2c55e238cc2359d3f97b1/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%AE%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%93%8D%E4%BD%9C%E3%81%A8%E5%85%A5%E5%8A%9B%E3%82%92%E7%99%BA%E8%A6%8B%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="nodejsから同じvst3clapセッションを操作する"></a>
## Controlar la misma sesión VST3 y CLAP desde Node.js

Node.js y Python probaron la misma sesión nativa de Windows. `af5faf0b`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/04671dc76ac7c812b6ee199ebc27c5adaceb0a73/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/04671dc76ac7c812b6ee199ebc27c5adaceb0a73/docs/PROGRESS.md#nodejs%E3%81%8B%E3%82%89%E5%90%8C%E3%81%98vst3clap%E3%82%BB%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%92%E6%93%8D%E4%BD%9C%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="別プロセスから共通のプラグイン操作を試す"></a>
## Probar el control de plug-ins desde un proceso separado

Un proceso Python local separado controló VST3 y CLAP en el host nativo de Windows. `9b409bc2`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/af5faf0b296e77fdc5ee184ae0783dd0f9d682c4/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/af5faf0b296e77fdc5ee184ae0783dd0f9d682c4/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="応答が失われたパラメーター変更を照会する"></a>
## Recuperar un cambio de parámetro cuya respuesta se perdió

La consulta de solo lectura recuperó el recibo de Apply sin repetir una escritura. `852643d8`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b409bc2bc2c45858bfb8320acbe86e7846ecc10/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b409bc2bc2c45858bfb8320acbe86e7846ecc10/docs/PROGRESS.md#%E5%BF%9C%E7%AD%94%E3%81%8C%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E5%A4%89%E6%9B%B4%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="ホストが確認する共通のパラメーター操作を試す"></a>
## Probar un cambio común con confirmación del host

Un cliente local pasó el recorrido de confirmación con los dos formatos nativos de Windows. `e6f28d6f`. **Comandos e identificadores** `ReferenceParameterClient`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/852643d82eba0bf016e9e0f19ec6560cdfe958ea/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/852643d82eba0bf016e9e0f19ec6560cdfe958ea/docs/PROGRESS.md#%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="vst3clapのオートメーションと保存レーンを照合する"></a>
## Cotejar carriles guardados de automatización en VST3 y CLAP

Se verificaron las operaciones nativas Windows y la correspondencia en las cuatro ediciones de la guía. `d360e7aa`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e6f28d6f1a3ed419851d0ed34652de6a38876024/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e6f28d6f1a3ed419851d0ed34652de6a38876024/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%AA%E3%83%BC%E3%83%88%E3%83%A1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A8%E4%BF%9D%E5%AD%98%E3%83%AC%E3%83%BC%E3%83%B3%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="vst3clapの真偽値と選択肢を照合する"></a>
## Cotejar parámetros booleanos y opciones en VST3 y CLAP

Se volvieron a comprobar el control booleano y las opciones con las guías de los dos formatos en Windows. `fda20353`. **Comandos e identificadores** `examples/sdk/tools-editing/check_native_switch.py`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d360e7aa53833b1ca2488879307f8c5dc4978126/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d360e7aa53833b1ca2488879307f8c5dc4978126/docs/PROGRESS.md#vst3clap%E3%81%AE%E7%9C%9F%E5%81%BD%E5%80%A4%E3%81%A8%E9%81%B8%E6%8A%9E%E8%82%A2%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="ostfpに保存した実プラグイン状態の復元を照合する"></a>
## Verificar la restauración de estados de plug-in desde OSTFP

Se verificaron reapertura, reemplazo y rechazo ante una escritura competidora del estado nativo. `69cc2739`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fda20353796fd69438276493ce2401cac53c96a5/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fda20353796fd69438276493ce2401cac53c96a5/docs/PROGRESS.md#ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E3%81%9F%E5%AE%9F%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E7%8A%B6%E6%85%8B%E3%81%AE%E5%BE%A9%E5%85%83%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

<a id="clapとvst3の値メタデータ通知を照合する"></a>
## Cotejar avisos de valor y metadatos de CLAP y VST3

Se verificaron los avisos nativos y la consulta independiente del catálogo de cada dispositivo. `66c7650e`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/69cc27390f9bc69addf650bf3ba34209502f48bb/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/69cc27390f9bc69addf650bf3ba34209502f48bb/docs/PROGRESS.md#clap%E3%81%A8vst3%E3%81%AE%E5%80%A4%E3%83%A1%E3%82%BF%E3%83%87%E3%83%BC%E3%82%BF%E9%80%9A%E7%9F%A5%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#clap-value-rescan)

<a id="最初のパラメーター編集とvst3clapの共通クライアントを照合する"></a>
## Cotejar la primera edición con el cliente VST3 y CLAP común

Se verificaron la primera edición y el recorrido del cliente compartido con ambos formatos. `2fcf7e69`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/66c7650ec53f9ad4dd2956e8e9a2db2a443365a3/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/66c7650ec53f9ad4dd2956e8e9a2db2a443365a3/docs/PROGRESS.md#%E6%9C%80%E5%88%9D%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E7%B7%A8%E9%9B%86%E3%81%A8vst3clap%E3%81%AE%E5%85%B1%E9%80%9A%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit) · [Referencia](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="型付きカタログと提案の事前照合を再検証する"></a>
## Volver a comprobar el catálogo tipado y la validación previa

Se repitieron las pruebas del catálogo y de la validación antes de aplicar cambios nativos. `0c7e8a39`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fcf7e691dd661d3614fc4a0d36fef4da3244b8b/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fcf7e691dd661d3614fc4a0d36fef4da3244b8b/docs/PROGRESS.md#%E5%9E%8B%E4%BB%98%E3%81%8D%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0%E3%81%A8%E6%8F%90%E6%A1%88%E3%81%AE%E4%BA%8B%E5%89%8D%E7%85%A7%E5%90%88%E3%82%92%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="第三者daw用の検証コマンドを参照ホストで試す"></a>
## Probar con el host de referencia el comprobador para otras DAW

Se verificaron la invocación del adaptador de referencia y la evidencia que devuelve. `a52fbec8`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0c7e8a398c114a4b871eb7a72e2c1d3d0800bfe7/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0c7e8a398c114a4b871eb7a72e2c1d3d0800bfe7/docs/PROGRESS.md#%E7%AC%AC%E4%B8%89%E8%80%85daw%E7%94%A8%E3%81%AE%E6%A4%9C%E8%A8%BC%E3%82%B3%E3%83%9E%E3%83%B3%E3%83%89%E3%82%92%E5%8F%82%E7%85%A7%E3%83%9B%E3%82%B9%E3%83%88%E3%81%A7%E8%A9%A6%E3%81%99) · [Referencia](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

<a id="walの保存再試行と同じ操作idの競合を確認する"></a>
## Comprobar el reintento WAL y los ID de operación en conflicto

Se verificaron el reintento nativo, Undo exacto y el rechazo de operaciones incompatibles con el mismo identificador. `cd8d579a`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a52fbec80b46eed538646f9ff2540a1fd3d0ea1b/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a52fbec80b46eed538646f9ff2540a1fd3d0ea1b/docs/PROGRESS.md#wal%E3%81%AE%E4%BF%9D%E5%AD%98%E5%86%8D%E8%A9%A6%E8%A1%8C%E3%81%A8%E5%90%8C%E3%81%98%E6%93%8D%E4%BD%9Cid%E3%81%AE%E7%AB%B6%E5%90%88%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#recover-a-wal-save-after-rollback-and-retry)

<a id="walの通知順序とproject-syncの権限切り替えを説明する"></a>
## Explicar los avisos WAL y los permisos de Project Sync

Se actualizaron las ediciones con el orden de avisos y los cambios del ámbito concedido. `b0302caa`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/cd8d579a8fa9ea775b657c9273175eaec0ed068e/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/cd8d579a8fa9ea775b657c9273175eaec0ed068e/docs/PROGRESS.md#wal%E3%81%AE%E9%80%9A%E7%9F%A5%E9%A0%86%E5%BA%8F%E3%81%A8project-sync%E3%81%AE%E6%A8%A9%E9%99%90%E5%88%87%E3%82%8A%E6%9B%BF%E3%81%88%E3%82%92%E8%AA%AC%E6%98%8E%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [Referencia](../examples/sdk/tools-editing/README.md#apply-an-edit-after-changing-project-sync-grants)

<a id="保存応答の回収とsqliteの読み取りを照合する"></a>
## Comprobar recuperación del recibo y lecturas SQLite

Se verificó la recuperación del guardado y la visibilidad de revisiones desde otra conexión SQLite. `1cebf608`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b0302caa60897640ab58bdbccf49f24d57fbb867/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b0302caa60897640ab58bdbccf49f24d57fbb867/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E5%BF%9C%E7%AD%94%E3%81%AE%E5%9B%9E%E5%8F%8E%E3%81%A8sqlite%E3%81%AE%E8%AA%AD%E3%81%BF%E5%8F%96%E3%82%8A%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [Referencia](../examples/sdk/tools-editing/README.md#verify-sqlite-save-and-read-isolation)

<a id="vst3のundo後の通知と別プロセスからの再読込を確認する"></a>
## Verificar avisos tras Undo y reapertura VST3 desde otro proceso

Se comprobaron los avisos retrasados tras Undo y Redo, y la reapertura en otro proceso. `758197d4`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1cebf6084f833bc025885f310e0f987caad9e683/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1cebf6084f833bc025885f310e0f987caad9e683/docs/PROGRESS.md#vst3%E3%81%AEundo%E5%BE%8C%E3%81%AE%E9%80%9A%E7%9F%A5%E3%81%A8%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E3%81%AE%E5%86%8D%E8%AA%AD%E8%BE%BC%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo) · [Referencia](../examples/sdk/tools-editing/README.md#open-the-saved-velocity-edit-in-a-new-process)

<a id="実vst3で保存再読込購読権限を照合する"></a>
## Cotejar guardado, reapertura y suscripción con VST3 nativo

Se verificó la reproducción de proyectos guardados con Score y audio, además de los vínculos en las guías. `e54a18f9`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/758197d46a3a9912130b8761f2511b7e1891607f/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/758197d46a3a9912130b8761f2511b7e1891607f/docs/PROGRESS.md#%E5%AE%9Fvst3%E3%81%A7%E4%BF%9D%E5%AD%98%E5%86%8D%E8%AA%AD%E8%BE%BC%E8%B3%BC%E8%AA%AD%E6%A8%A9%E9%99%90%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="スコア編集の両sdk比較と背景和声の同期を確認する"></a>
## Comparar la edición del Score y la sincronización armónica

Se verificaron la edición portable y la nativa, y la actualización de armonía en segundo plano. `f1e96e3b`. **Comandos e identificadores** `lite.note.2.1`, `sync.scale`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e54a18f935ba7c8103808ff42bf10c778353f953/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e54a18f935ba7c8103808ff42bf10c778353f953/docs/PROGRESS.md#%E3%82%B9%E3%82%B3%E3%82%A2%E7%B7%A8%E9%9B%86%E3%81%AE%E4%B8%A1sdk%E6%AF%94%E8%BC%83%E3%81%A8%E8%83%8C%E6%99%AF%E5%92%8C%E5%A3%B0%E3%81%AE%E5%90%8C%E6%9C%9F%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="vst3の保存編集提案とproject-syncを一度に検証する"></a>
## Verificar en conjunto la edición VST3 guardada y Project Sync

La prueba conjunta combina una propuesta de edición nativa guardada con la comprobación de Project Sync. `710ca34b`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f1e96e3bee33228e870e24dd41cf23e07162a202/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f1e96e3bee33228e870e24dd41cf23e07162a202/docs/PROGRESS.md#vst3%E3%81%AE%E4%BF%9D%E5%AD%98%E7%B7%A8%E9%9B%86%E6%8F%90%E6%A1%88%E3%81%A8project-sync%E3%82%92%E4%B8%80%E5%BA%A6%E3%81%AB%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="保存済みオートメーション点の変更挿入削除を4言語で照合する"></a>
## Cotejar cambios, inserción y eliminación de automatización guardada

Se alinearon las guías en cuatro idiomas y se repitió la prueba nativa de los tres cambios. `eb04c623`. **Comandos e identificadores** `OSTF_VST3_AUTOMATION_FIXTURE`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/710ca34b68e73b36754b827d364f54844a9f7737/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/710ca34b68e73b36754b827d364f54844a9f7737/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E6%B8%88%E3%81%BF%E3%82%AA%E3%83%BC%E3%83%88%E3%83%A1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%82%B9%E3%81%AE%E5%A4%89%E6%9B%B4%E6%8C%BF%E5%85%A5%E5%89%8A%E9%99%A4%E3%82%924%E8%A8%80%E8%AA%9E%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="型付きパラメーターの保存undoと再読込の手順を再生成する"></a>
## Actualizar el procedimiento de guardado tipado, Undo y reapertura

Se regeneraron las secciones sobre el guardado, el punto de control compartido y la reapertura externa. `99aa1b89`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/eb04c623ffc8093384b161434d3bb1169a7fbd9a/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/eb04c623ffc8093384b161434d3bb1169a7fbd9a/docs/PROGRESS.md#%E5%9E%8B%E4%BB%98%E3%81%8D%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E3%81%AE%E4%BF%9D%E5%AD%98undo%E3%81%A8%E5%86%8D%E8%AA%AD%E8%BE%BC%E3%81%AE%E6%89%8B%E9%A0%86%E3%82%92%E5%86%8D%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="外部dawの同期記録の書き方を翻訳データに登録する"></a>
## Registrar las traducciones de la captura de sincronización externa

Se cotejó la regeneración en cuatro idiomas de las instrucciones de captura para una DAW externa. `b1999626`. **Comandos e identificadores** `tools/reader_text.json`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/99aa1b8959eb554b3ce7c0566270de1bb7783be5/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/99aa1b8959eb554b3ce7c0566270de1bb7783be5/docs/PROGRESS.md#%E5%A4%96%E9%83%A8daw%E3%81%AE%E5%90%8C%E6%9C%9F%E8%A8%98%E9%8C%B2%E3%81%AE%E6%9B%B8%E3%81%8D%E6%96%B9%E3%82%92%E7%BF%BB%E8%A8%B3%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AB%E7%99%BB%E9%8C%B2%E3%81%99%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="ostf-toolsの保存と外部dawの同期手順を4言語でそろえる"></a>
## Alinear las guías de guardado OSTF Tools y sincronización externa

Se alinearon las cuatro guías y se volvió a ejecutar la edición nativa guardada. `1a774631`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b19996265d32008477d8b9356399ae4c1b6eb30c/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b19996265d32008477d8b9356399ae4c1b6eb30c/docs/PROGRESS.md#ostf-tools%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8%E5%A4%96%E9%83%A8daw%E3%81%AE%E5%90%8C%E6%9C%9F%E6%89%8B%E9%A0%86%E3%82%924%E8%A8%80%E8%AA%9E%E3%81%A7%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B) · [Referencia](../examples/sdk/tools-editing/README.md#saved-typed-parameter) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544920129)

<a id="配布sdkの68拍子試験とportable-dspガイドをそろえる"></a>
## Alinear la prueba de 6/8 y la guía Portable DSP

Se corrigió la preparación del archivo de prueba en 6/8 y se cotejó el código de la guía Portable DSP. `64b2d1b4`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1a77463156fbd6f612abd4615ce06f74f0c9893a/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1a77463156fbd6f612abd4615ce06f74f0c9893a/docs/PROGRESS.md#%E9%85%8D%E5%B8%83sdk%E3%81%AE68%E6%8B%8D%E5%AD%90%E8%A9%A6%E9%A8%93%E3%81%A8portable-dsp%E3%82%AC%E3%82%A4%E3%83%89%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B) · [Ubuntu Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544105724/job/145748722760) · [Referencia](../sdk/portable-dsp/README.md#streaming-dc-block)

<a id="ubuntuで24ビットwavの取り込みを照合し配布検証の停止箇所を修正する"></a>
## Revisar la importación WAV de 24 bits en Ubuntu

Pasó la verificación WAV en Ubuntu y se corrigieron localmente los errores de las comprobaciones de distribución. `3ea4320c`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/64b2d1b45f10e271e2bc2672aa146bb295f0aa4b/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/64b2d1b45f10e271e2bc2672aa146bb295f0aa4b/docs/PROGRESS.md#ubuntu%E3%81%A724%E3%83%93%E3%83%83%E3%83%88wav%E3%81%AE%E5%8F%96%E3%82%8A%E8%BE%BC%E3%81%BF%E3%82%92%E7%85%A7%E5%90%88%E3%81%97%E9%85%8D%E5%B8%83%E6%A4%9C%E8%A8%BC%E3%81%AE%E5%81%9C%E6%AD%A2%E7%AE%87%E6%89%80%E3%82%92%E4%BF%AE%E6%AD%A3%E3%81%99%E3%82%8B) · [Ubuntu Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

<a id="32ビット幅に格納された24ビットpcmを取り込む"></a>
## Importar PCM de 24 bits en un contenedor de 32

Windows comparó la inspección y la extracción con PCM24 empaquetado, incluidas muestras con signo y relleno. `c9e6b453`. **Comandos e identificadores** `sourceContainerBits`, `sampleBits`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3ea4320c2e84d4c47e7ab2f26243e6473773ec26/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3ea4320c2e84d4c47e7ab2f26243e6473773ec26/docs/PROGRESS.md#32%E3%83%93%E3%83%83%E3%83%88%E5%B9%85%E3%81%AB%E6%A0%BC%E7%B4%8D%E3%81%95%E3%82%8C%E3%81%9F24%E3%83%93%E3%83%83%E3%83%88pcm%E3%82%92%E5%8F%96%E3%82%8A%E8%BE%BC%E3%82%80) · [Referencia](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

<a id="wave_format_extensibleのpcmを読み取る"></a>
## Leer PCM WAVE_FORMAT_EXTENSIBLE

La CLI de Windows cotejó las variantes clásica y extensible, y MCP verificó el PCM24 mono extensible. `cab41422`. [Verificación detallada en inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c9e6b45376e52fecd9a7b5d5e3fc4473c9562223/STATUS.json#L2) · [Registro original en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c9e6b45376e52fecd9a7b5d5e3fc4473c9562223/docs/PROGRESS.md#wave_format_extensible%E3%81%AEpcm%E3%82%92%E8%AA%AD%E3%81%BF%E5%8F%96%E3%82%8B) · [Referencia](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)
