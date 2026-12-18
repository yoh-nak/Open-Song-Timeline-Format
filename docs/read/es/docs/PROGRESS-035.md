<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-035.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-035.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-035.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-035.md)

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

[Todos los registros](PROGRESS.md) · 3401–3500

<a id="受け渡し資料を開く前に審査済みostfpを照合"></a>
## Comprobar el OSTFP revisado antes de abrir los archivos de entrega

El anfitrión JavaScript ahora rechaza un OSTFP modificado en la misma ubicación que el receptor Python, antes de abrir datos preparados o un preset ausente. Tres pruebas en Windows cubrieron la conservación de una salida existente, la entrega revisada con el npm instalado, la entrega de estado con el comando anterior y el punto de control del anfitrión con deshacer.

<a id="ostfpの読込拒否時にサイドチェーン収録の検証を中止"></a>
## Detener la revalidación de la captura de sidechain cuando no se puede abrir la edición

Los ejemplos de recepción de Python y JavaScript se detienen antes de abrir la evidencia de reproducción de una edición bloqueada. Si se exige esta comprobación, el diagnóstico identifica el grafo seleccionado. En Windows, 11 pruebas pasaron con el paquete npm candidato instalado. Una ejecución de CLI conservó el archivo original y el resumen de la partitura verificado por separado. El cambio se mantiene aparte de SDK 1.1.18 hasta verificar la publicación.

Ambos ejemplos reprodujeron la misma captura de 96 000 fotogramas de dos anfitriones independientes. La política de reproducción aceptó el PCM y los tiempos registrados. La política de actividad cero siguió bloqueando la ejecución en tiempo real porque uno de los anfitriones registró actividad en la devolución de llamada. Se conservaron el archivo original y la partitura verificada.

<a id="sdk-1118の公開候補を準備"></a>
## Preparar la versión candidata del SDK 1.1.18

Se publicó SDK 1.1.18. Los ocho archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.18) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49874943241) · [Registro de publicación](../../../releases/receipts/SDK-1.1.18.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.18/OSTFP-external-asset-acceptance.json)

Se preparó el SDK 1.1.18 con diagnósticos de autorización, ID y SHA-256 de recursos externos y una recuperación mixta. El alcance conserva OSTF 6.0.0. El flujo de distribución compara la compatibilidad con SDK 1.0.0 y con el SDK 1.1.17 publicado. La publicación espera los resultados del commit candidato.

<a id="開封時に外部素材のsha-256欄の誤りを特定"></a>
## Localización de declaraciones SHA-256 externas mal formadas durante la apertura

En Windows, los lectores C ABI 1, Python y JavaScript coincidieron en el ID del recurso y la ubicación en el manifiesto para valores SHA-256 cortos, en mayúsculas y numéricos. Conservaron el archivo original y el resumen verificado de la partitura. El cliente C sin cambios rechazó los tres casos por la interfaz anterior. La misma prueba cubrió los cuatro estados del preset opcional y la recuperación con varios diagnósticos. Sigue la comparación en Windows, Ubuntu y macOS.

## OSTF Source Separation

Vista previa de HPSS en codex/stem-hpss desde 35ebe86f6. CTest con Clang 23.1.6 Release y la lectura y escritura WAV con Python pasaron en Windows x64. Ejecute ctest --test-dir build -V tras compilar en sdk/source-separation. Falta medir filtraciones con pistas independientes.

<a id="インストラメントの実機再生とpressure未伝達の対照を保存"></a>
## Conservar la reproducción y el control de presión no entregada

Los ejemplos de Project Sync en Python y JavaScript cambiaron el permiso del editor a solo lectura sin avanzar la revisión. Ambos rechazaron escrituras de la suscripción retirada y de la nueva, y conservaron el archivo de trabajo, los avisos y la opción de rehacer.

El adaptador de validación para REAPER en Windows x64 revocó el permiso de edición mientras se podía rehacer. Las notas y la revisión guardada del DAW coincidieron antes y después de ambos rechazos, y el OSTFP tras rehacer y reabrir coincidió byte a byte. La captura y la verificación sin conexión abarcaron 11 etapas y siete archivos. Queda pendiente verificar la aplicación y la acción de deshacer en otro DAW.

Transit usó la misma propuesta como segundo DAW. Sus archivos OSTFP coincidieron byte a byte con REAPER tras aplicar, deshacer, rehacer y reabrir. Los dos rechazos de la revisión 3 conservaron las notas, los datos guardados y el historial. Transit procesó en serie la propuesta guardada. Quedan por comprobar la negociación con una Tool activa y la confirmación atómica durante ediciones simultáneas.

El ZIP de aceptación puede incluir las capturas Project Sync de los dos DAW y su comparador. La verificación utiliza el SDK incluido para contrastar rechazos, historial y puntos de guardado sin abrir un DAW. El empaquetado rechazó un control que sustituyó el OSTFP reabierto por el de la fase de deshacer.

El adaptador externo de Transit negoció con una Tool ejecutada como proceso separado y obtuvo propuestas para las revisiones 1 y 3. Cuando la Tool retiró la operación al iniciarse, el adaptador la rechazó antes de pedir una propuesta y conservó las notas y el historial. Los dos rechazos por permisos y el OSTFP tras aplicar, deshacer, rehacer y reabrir coincidieron con la captura de REAPER.

Después de comprobar la vista previa en Transit, otro proceso cambió la velocidad de 90 a 103. Sin una nueva comprobación, el comando antiguo la sobrescribió con 80; deshacer restauró 103. La nueva comprobación rechazó la selección modificada y detectó que el historial había avanzado aunque la velocidad volviera a 90. Ambos rechazos conservaron las notas, el historial y los datos guardados. Sigue sin estar disponible la ruta que exige una comprobación atómica de la revisión en el DAW.

El ZIP de aceptación reproduce los controles de edición intercalada de Transit y la comprobación de revisión nativa de REAPER. Contrasta la sobrescritura obsoleta, los rechazos al volver a comprobar y el rechazo nativo, deshacer y rehacer. El empaquetado rechazó una propuesta y un registro del DAW modificados.

El adaptador de validación para REAPER en Windows x64 revocó el permiso de edición mientras se podía rehacer. Las notas y la revisión guardada del DAW coincidieron antes y después de ambos rechazos, y el OSTFP tras rehacer y reabrir coincidió byte a byte. La captura y la verificación sin conexión abarcaron 11 etapas y siete archivos. Queda pendiente verificar la aplicación y la acción de deshacer en otro DAW.

La referencia SQLite coteja la copia de trabajo OSTFP antes de iniciar la herramienta. Durante la inicialización y la vista previa se comprueba la revisión, incluso si otro proceso guardó los mismos bytes. Las revisiones obsoletas se rechazan.

El control de presión MIDI 2.0 solo cambia el Note Index si ambas notas suenan en el mismo Group y canal. La verificación informa de las pérdidas estables del archivo, los siete paquetes entregados al callback y el control independiente sin entrega.

El ZIP de aceptación incluye los ID de notas VST3 en una sola instancia y la salida digital tras reabrir el proyecto. La independencia de los anfitriones y proyectos guardados se comprueba por SHA-256. Se rechaza el control que cambia solo el tamaño declarado de un mismo resumen.

El ZIP de aceptación incluye mediciones del instrumento con notas solapadas de la misma altura. La verificación coteja el preset autorizado, las duraciones, la presión de la primera nota y la segunda voz sin tratamiento. La presión nativa y la ganancia de instancia aislada coinciden dentro de la tolerancia. El control sin presión reproduce un audio distinto.

La ABI de Package C y el receptor de Python comprobaron medios externos del mismo OSTFP. Al omitir un WAV opcional, el render conservado siguió disponible y su región quedó sin resolver. El WAV revisado resolvió la región. El WAV alterado se rechazó en el campo de resumen del Manifest. El reempaquetado mantuvo válidos los medios e invalidó la revisión anterior del archivo.

El ZIP de aceptación ahora incluye el proyecto nativo de la aplicación independiente, los medios relativos, tres renders y el rechazo de posición. La verificación coteja los medios con la referencia derivada del OSTFP y vuelve a calcular la igualdad del PCM tras reabrir y mover el proyecto y la diferencia en la posición esperada.

En Windows x64, LMMS guardó dos recursos de audio del OSTFP en un proyecto nativo. Con rutas relativas, la comprobación abarcó 96.000 fotogramas PCM estéreo y los intervalos de silencio a partir del proyecto original, del paquete reabierto y del paquete trasladado. La parte interior de ambos clips quedó un fotograma tarde y la comprobación de posición exacta rechazó los renders.

La comprobación previa ahora coteja el ejecutable local del DAW con el registro de verificación. Los ejecutables de Transit y REAPER para Windows x64 coincidieron con sus respectivos registros. Se rechazó Transit antes del arranque al seleccionarlo para el registro de REAPER. La exportación de REAPER por línea de comandos no produjo un WAV en 35 segundos.

El ZIP de aceptación permite revisar la evaluación previa al arranque del host y los renders conservados. Acepta el OSTFP aprobado y rechaza un OSTFP reempaquetado con audio equivalente mediante `SDK.STALE_ARTIFACT` . La verificación coteja los proyectos guardados y reabiertos, sus recursos, los 54.128 fotogramas de audio y los intervalos de silencio. El paquete extraído se puede verificar sin DAW ni dispositivo de audio.

Se añadió una comprobación previa al inicio de un anfitrión nativo. En Windows x64, procesos independientes de Transit abrieron los proyectos guardado y reabierto y compararon con la referencia los 54.128 cuadros estéreo Float32. Antes de un tercer inicio se rechazó otro OSTFP que generaba el mismo audio, y se conservó el hash del WAV existente.

La reproducción de capturas nativas de DAW puede fijar el informe verificado mediante hash. Si cambia el OSTFP o el recibo de transferencia, se rechaza antes de leer archivos del DAW. Se reprodujeron las capturas guardadas de Transit y REAPER y se verificaron 188 archivos de la matriz de aceptación.

El ejemplo receptor compara un DAWproject exportado previamente con el OSTFP actual. Chromium en Windows x64 abrió dos veces el archivo verificado y coincidieron 54.128 cuadros PCM en ambas ejecuciones. Un WAV externo alterado fue rechazado antes de iniciar el navegador y se conservó el ZIP original.

Se añadió a la CI de Windows, Linux y macOS un cliente C independiente que prueba la ABI Package C tras mover la instalación. La ejecución local de Windows coincidió en cinco casos y dos controles. Están pendientes los resultados de Linux y macOS.

La vista previa de la ABI en C para Windows x64 se puede incluir en el ZIP de aceptación con el ejemplo en C, la cabecera, la biblioteca de importación, los archivos de prueba y las licencias. Se comprobó todo el ZIP desde otro directorio de extracción. Se rechazó un diagnóstico esperado alterado incluso después de recalcular su hash.

Se añadió una entrada en C para la comprobación previa de recursos externos OSTFP. Un ejemplo independiente en C cargó la biblioteca instalada en Windows x64 y comprobó los cinco casos y la identidad del archivo original. Los búferes insuficientes y los errores de entrada conservaron la salida del cliente.

Se añadió la comprobación previa de recursos externos OSTFP a la vista previa de Rust. En Windows x64 los mismos archivos de prueba de C++, Python y JavaScript verificaron cinco conjuntos de diagnósticos, la identidad del archivo original, los recursos opcionales ausentes y los ID de entrada duplicados.

Se añadió la comprobación previa de recursos externos a la vista previa de C++. En Windows x64 se compararon cinco casos de referencia con Python y JavaScript. Coincidieron los diagnósticos y el hash del archivo original. También se comprobaron la falta de recursos opcionales y los ID de entrada duplicados. El lector actualizado y el anterior devolvieron resultados idénticos con dos partituras.

La comprobación previa de OSTFP informa en una sola llamada de los problemas de recursos externos que puede comprobar. Python y TypeScript coincidieron en dos archivos requeridos ausentes, dos hashes que no coincidían y un ID sin declarar. La lectura y la validación existentes devuelven el primer rechazo. Con los recursos correctos se conservaron los bytes originales y el audio alternativo. La preescucha identificó la ubicación de otra región de audio superpuesta.

Las dos capturas CLAP a 44,1 kHz se pueden reproducir desde la matriz y el ZIP de aceptación. Se conservan el programa estéreo, el detector mono, el grafo OSTFP y las capturas y modos de salida de cada host. La reproducción ejecuta el grafo guardado con los SDK incluidos de Python y TypeScript.

Las posiciones de dispositivo de los paquetes WASAPI permiten comprobar por separado la continuidad durante la señal. La captura del dispositivo de salida a 48 kHz abarcó 8982 fotogramas consecutivos en la prueba con efecto y los dos controles. Las posiciones del proceso no avanzaron y no pudo verificarse su continuidad por posición. El solapamiento temporal sigue impidiendo la alineación estricta.

Se preparó el enrutamiento en un proyecto nuevo de otro DAW independiente de Windows. Sus llamadas con salida por software a 44,1 kHz reprodujeron los mismos 8191 fotogramas que el primer DAW con dispositivo de audio. Los tamaños de bloque fueron 441 y 1024 fotogramas.

Se reprodujo dos veces el WAV esperado a 44,1 kHz con el mismo DAW y dispositivo, sin efectos. El solapamiento de marcas de tiempo en la comparación a 48 kHz entre el proceso y el dispositivo de salida se reprodujo en ambos controles. Al alinear el inicio de la señal por separado en cada ruta, las diferencias máximas en 8982 fotogramas fueron de 1.79 × 10⁻⁷ para el proceso y 2.24 × 10⁻⁸ para el dispositivo. Se volvió a confirmar la coincidencia byte a byte de la salida CLAP a 44,1 kHz.

En una misma reproducción de Windows se capturaron la salida CLAP a 44,1 kHz y las grabaciones del proceso y del dispositivo de salida a 48 kHz. Los 8191 fotogramas de las llamadas coincidieron byte a byte con el PCM esperado. Las dos grabaciones digitales compartían el proceso y el reloj de inicio de la captura, pero la superposición de marcas de tiempo de paquetes impidió una alineación estricta. También quedaron diferencias de PCM al alinear únicamente el inicio de las señales.

Se añadió una prueba de aceptación a 44,1 kHz con señales de programa distintas para izquierda y derecha y un detector mono con tramos de silencio. Ambos SDK, la ABI de C y el host CLAP de referencia coincidieron byte a byte en Float32 para los 8191 fotogramas. Los cambios de partición conservaron la salida. El verificador rechazó canales intercambiados, mezcla a mono, canales duplicados, ausencia de detección y desplazamientos de un fotograma.

La reproducción en un dispositivo de audio desde un DAW de Windows a 44,1 kHz coincidió byte a byte con el PCM esperado en 8191 fotogramas y 19 llamadas. La llamada más larga al procesador duró 124,3 µs. El segundo DAW usó 48 kHz en modo WASAPI compartido y su salida por software a 44,1 kHz no proporcionó la posición de reproducción.

Se comparó la salida CLAP de cadena lateral registrada en dos DAW independientes de Windows con un grafo Portable DSP guardado que usaba la misma entrada y configuración. Los 131 069 fotogramas a 48 kHz coincidieron byte a byte en las salidas de Python y TypeScript redondeadas a Float32, en la ABI de C con los límites de bloque de cada host y en las llamadas CLAP. La prueba reutilizó las observaciones guardadas.

En Windows x64, la misma señal estéreo y el mismo detector mono pasaron por los grafos guardados de Python y TypeScript, la ABI de C y el host CLAP de referencia. A 44,1 y 48 kHz, el error máximo de las rutas Float32 frente al cálculo independiente fue de 1.416 × 10⁻⁸. Se restauró la configuración CLAP en un proceso nuevo y se verificó que el PCM coincidía en un bloque de cuatro fotogramas y en bloques de 1, 2 y 1. Con un detector silencioso se obtuvo la señal original. El flujo de distribución incorpora la prueba en Windows, Linux y macOS. La repetición local del ZIP de aceptación verificó 810 hashes de archivos y reprodujo el PCM a ambas frecuencias tras instalar de forma aislada los SDK 1.0.0 incluidos.

Los diagnósticos de la cadena lateral y las conexiones DSP estáticas identifican ahora las entradas y conexiones guardadas. Diecinueve casos compartidos cubren la salida directa y con la matriz unitaria, el silencio cuando se omite una entrada opcional y el rechazo de entradas obligatorias ausentes o rutas incorrectas. Los dos SDK coinciden en trece ubicaciones nuevas y conservan los códigos, mensajes y PCM anteriores. La ABI C produjo la misma salida en uno y en tres bloques con la misma señal mono de detección.

Los renderizadores estáticos de Python y TypeScript ya indican dónde se producen errores de ganancia, retardo y biquad. Una prueba compartida selecciona el segundo grafo guardado y verifica diez JSON Pointers iguales para campos o nodos. Los dieciséis casos conservan los códigos y mensajes del SDK anterior y el PCM de las operaciones que se completan.

El catálogo legible por máquina recoge los campos guardados, las unidades, los intervalos y las conversiones de controles normalizados de los nodos estáticos de ganancia, retardo y biquad de Portable DSP. Python y TypeScript coincidieron en 16 casos, con seis salidas, nueve rechazos de campos inválidos o ausentes y uno por el límite de memoria. Cuatro casos de biquad también coincidieron con la ABI C, incluida la salida Float32 del caso aceptado y los rechazos en el límite de estabilidad.

La repetición del ZIP de aceptación queda vinculada a los paquetes npm y Python candidatos y a la verificación de las fuentes de la edición. El comando rechaza paquetes de la misma versión con bytes distintos y archivos extraídos que no coinciden con su ZIP original. En Linux, la verificación de la edición comprueba que el ZIP fuente incluya los scripts de repetición y sus archivos de entrada.

Los resultados de las pruebas de saltos de transporte y cancelación del procesador en espera pueden incluirse en el ZIP de aceptación del SDK. Tras extraerlo en otra carpeta, los SDK incluidos se instalan temporalmente y los scripts vuelven a comprobar las notas, la forma de onda del instrumento, la salida maestra de la DAW y las capturas WASAPI.

Cuando un salto sustituye a otro, el hilo de trabajo puede interrumpir la preparación anterior. En la prueba real de 256 fotogramas, interrumpió la primera preparación tras 12 288 fotogramas y reinició el instrumento en espera para preparar la nueva posición. El último destino se adoptó en el límite previsto dentro de 64 ms, equivalentes a 12 bloques. Se compararon las trazas de notas con los intervalos realmente preparados y se verificó que la salida del instrumento coincidía con el canal maestro de la DAW.

Se capturaron simultáneamente el canal maestro del DAW, WASAPI y la salida del instrumento con 256, 512 y 1024 fotogramas. En las tres configuraciones, la salida maestra coincidió con la del instrumento. Las diferencias de proceso y salida digital aparecieron en los mismos tramos, con totales respectivos de 4826, 734 y 1245 fotogramas. Con 256 fotogramas, la ventana inicial fue insuficiente y continuó la reproducción sin aplicar el último salto. Se añadió un tiempo mínimo de preparación configurable en milisegundos. Al repetir con 240 ms, la referencia adoptó el destino más reciente.

Durante la reproducción en dos DAW de Windows, los hosts enviaron saltos consecutivos de transporte. Se descartó la primera preparación y el instrumento cambió únicamente en el límite del bloque del último salto. A 48 kHz, la salida de cada instrumento coincidió con la forma de onda calculada de manera independiente con un error máximo de 1,115e-8. Las capturas de proceso y de la salida digital WASAPI coincidieron en un host y mostraron diferencias en el otro. El siguiente paso es alinear las diferencias con los tiempos de los paquetes para localizar su origen en la ruta de salida de la DAW.

Dos DAW de Windows mantuvieron la reproducción mientras el adaptador de prueba conmutaba entre instancias VST3 preparadas en ambas direcciones. Se registraron los períodos de espera y los puntos de conmutación. La salida del instrumento, la captura del proceso y el extremo digital se cotejaron con una forma de onda calculada por separado. Tras el salto hacia atrás, la salida del instrumento en el mismo intervalo de origen coincidió byte por byte en ambos DAW.

Una prueba de referencia prepara destinos VST3 en otro hilo mientras el instrumento original sigue sonando. El hilo de control reutiliza ranuras tras recibir la respuesta del hilo de audio. A 44,1 y 48 kHz, las conmutaciones hacia delante y hacia atrás coincidieron byte por byte con la reproducción continua.

La referencia VST3 de dos instancias conserva la reproducción actual si el destino no está disponible o no corresponde a la solicitud. A 44,1 y 48 kHz continuaron 512 fotogramas antes de conmutar. La salida estéreo después del salto coincidió byte por byte con la reproducción continua, y una liberación de la generación anterior fue rechazada.

El estado del instrumento se preparó antes de iniciar la reproducción en una posición donde coincidían dos notas y una ya había recibido Volume. En ambos DAW, la salida coincidió byte por byte con la reproducción continua durante 5 513 fotogramas a 44,1 kHz y 6 000 a 48 kHz.

La parada y reanudación del instrumento VST3 también se verificaron a 44,1 kHz. Dos DAW usaron bloques de 256 y 441 fotogramas y los 9 188 fotogramas posteriores a la reanudación coincidieron byte por byte. La captura a 44,1 kHz proviene de la salida del instrumento. La evidencia de salida digital WASAPI corresponde a 48 kHz.

Dos DAW de Windows detuvieron la reproducción con notas sonando y volvieron a reproducir desde el comienzo con el mismo instrumento VST3 cargado. Un anfitrión se detuvo con dos notas activas, y el otro con una. Al reanudar se reprodujeron los mismos identificadores y el mismo cambio de Volume. Los 10 000 fotogramas de las capturas de proceso coincidieron byte por byte entre los dos DAW, y lo mismo ocurrió con las capturas digitales.

Se midieron 82 llamadas al procesador VST3 durante la primera reproducción y la reapertura en dos DAW de Windows. Se cotejaron con las capturas digitales. La llamada más larga duró 107,9 microsegundos. Los contadores observados de asignación y liberación del CRT y de E/S del proceso no aumentaron. Antes de la reproducción, el control detectó la creación y liberación de un componente y una lectura síncrona del módulo.

Una prueba de aceptación verifica la primera reproducción y la reapertura de un instrumento VST3 en dos DAW. Comprueba las duraciones de dos notas del mismo tono y su volumen individual. Las cuatro capturas de proceso de 10 000 fotogramas coinciden entre sí byte por byte, y lo mismo ocurre con las cuatro capturas de salida digital. El resultado se reprodujo tras mover la evidencia.

La prueba del adaptador en Windows verificó dos notas solapadas del mismo tono en un solo instrumento VST3 hasta la salida digital. Un inicio de 12 000 fotogramas de silencio evitó la rampa de arranque. Volume se dirigió al ID 17, ambas notas se apagaron por separado y un proceso nuevo reprodujo el resultado tras abrir el proyecto guardado.

La matriz conserva dos rutas de reproducción coincidentes, una mediante presión de nota y otra mediante la ganancia de un instrumento aislado. Un DAW guardó el evento de presión sin enviarlo al instrumento y su salida digital coincidió con la referencia limpia. La verificación comprueba ambas rutas expresivas y la prueba de control. [Pasos para reproducir](SDK_ADOPTION.md#verify-two-overlapping-instrument-voices-through-device-playback)

<a id="同音高の2声部と片方だけの表現を実機再生で照合"></a>
## Voces del mismo tono y expresión dirigida verificadas en un dispositivo

Dos instancias reprodujeron notas solapadas del mismo tono y solo se ajustó la primera voz. Dos DAW entregaron respectivamente presión de nota nativa y un cambio de ganancia en una instancia aislada. La segunda voz coincidió con su solo de referencia. Cada captura de proceso de 12 000 fotogramas coincidió byte por byte con la referencia sin conexión, y el extremo digital coincidió dentro de la tolerancia al nivel medido. [Pasos para reproducir](SDK_ADOPTION.md#verify-two-overlapping-instrument-voices-through-device-playback)

<a id="clapの処理計測を受入マトリクスに保存"></a>
## Mediciones del procesador CLAP conservadas en la matriz de adopción

La matriz guarda el PCM del procesador CLAP, las marcas temporales y duraciones de los callbacks, la calibración del CRT de depuración y de E/S, y las grabaciones digitales de dos DAW. Desde otro directorio se pueden comprobar la ventana de referencia del procesador, la calibración y ambas salidas. [Pasos para reproducir](SDK_ADOPTION.md#measure-clap-sidechain-processing-on-a-device)

<a id="2つのdawでclapサイドチェインの処理時間と資源使用を測定"></a>
## Medición del procesamiento y los recursos de la cadena lateral CLAP en dos DAW

A 48 kHz, ambos DAW coincidieron byte por byte con los 131 069 fotogramas PCM de referencia en el procesador CLAP. Las duraciones máximas fueron 354,2 µs con bloques de 480 fotogramas y 184,9 µs con bloques de 512. El CRT de depuración medido registró cero asignaciones y liberaciones en ambos casos. El proceso registró 17 operaciones de otro tipo y cero, respectivamente. Aún se desconoce su origen y si hubo bloqueo. [Pasos para reproducir](SDK_ADOPTION.md#measure-clap-sidechain-processing-on-a-device)

<a id="clapの実機収録を受入マトリクスで再検証"></a>
## Reproducción de las capturas CLAP en la matriz de adopción

La matriz conserva el material, módulo, proyectos originales y capturas de proceso y dispositivo de dos DAW. Tras moverla, se vuelve a comprobar la igualdad exacta del PCM del proceso y la tolerancia de las capturas del dispositivo. [Pasos para reproducir](SDK_ADOPTION.md#compare-marked-clap-sidechain-playback)

<a id="2つのdawでclapサイドチェインの実機出力を照合"></a>
## Coincidencia de la salida CLAP de cadena lateral en dos DAW

Dos DAW Windows x64 reprodujeron a 48 kHz el material CLAP de cadena lateral con marcadores. Los 131 069 fotogramas de las capturas de proceso coincidieron byte por byte. La salida digital del dispositivo coincidió dentro de la tolerancia al nivel observado. Los 274 marcadores de cada captura mantuvieron su posición. [Pasos para reproducir](SDK_ADOPTION.md#compare-marked-clap-sidechain-playback)

<a id="2つのdawの実機再生と開始フェードを受入マトリクスに保存"></a>
## Ensayos de reproducción y fundido inicial de dos DAW conservados en la matriz

La matriz guarda las pruebas coincidentes de dos DAW y una prueba independiente con fundido de inicio de uno de ellos en una sola entrada. Tras moverla, vuelve a comprobar los medios de prueba, los proyectos, las trazas, el PCM de retorno y las identidades registradas. [Pasos para reproducir](SDK_ADOPTION.md#compare-the-same-device-fixture-in-two-daws)

<a id="2つのdawのデバイス再生と開始フェードを照合"></a>
## Reproducción en dispositivo y fundido de inicio en dos DAW

Dos DAW de Windows x64 usaron el mismo módulo VST3 instrumentado y el mismo material. En el segundo DAW, al empezar el material con la reproducción, se aplicó un fundido lineal de 512 fotogramas a la salida. Al añadir 4 096 fotogramas de silencio inicial, ambos coincidieron byte por byte en los 131 069 fotogramas del procesador y del retorno del proceso. La captura del dispositivo también coincidió dentro de la tolerancia al nivel observado. [Pasos para reproducir](SDK_ADOPTION.md#compare-the-same-device-fixture-in-two-daws)

<a id="wasapiの位置ずれをパケット時刻と照合"></a>
## Desplazamientos de WASAPI comparados con las marcas temporales de paquetes

En el ensayo con desplazamiento, la marca temporal de un paquete del proceso saltó el equivalente a 960 fotogramas sin indicador de discontinuidad. En el dispositivo se informó de una discontinuidad y de un salto de posición de 864 fotogramas. Las llamadas VST3 continuaron aproximadamente cada 10 ms en ese intervalo y el PCM del procesador coincidió con la referencia. La matriz de adopción permite volver a verificar tanto el ensayo íntegro como el que presentó desplazamientos. [Pasos para reproducir](SDK_ADOPTION.md#distinguish-endpoint-level-from-missing-frames)

<a id="wasapi出力のレベル差とフレーム位置を分離"></a>
## Nivel de salida y posición de los fotogramas de WASAPI medidos por separado

Se hicieron dos pruebas de reproducción en Windows x64 con material de cadena lateral marcado por posición. En la prueba satisfactoria, el procesador VST3 y la captura del proceso coincidieron byte por byte. Al aplicar el nivel medido de −21,6058 dB, los 131 069 fotogramas de la salida digital del dispositivo coincidieron dentro de la tolerancia. Al repetir, coincidió el procesador, pero se observaron desplazamientos de −960 y −864 fotogramas en las capturas del proceso y del dispositivo. La causa aún se desconoce. [Pasos para reproducir](SDK_ADOPTION.md#distinguish-endpoint-level-from-missing-frames)

<a id="vst3のデバイス再生をwasapiで照合"></a>
## Reproducción VST3 en un dispositivo medida con WASAPI

En un DAW independiente a 48 kHz, el procesador VST3 y el retorno del proceso coincidieron con los 131 069 fotogramas PCM de referencia. En el primer ensayo coincidió el procesador, pero en la captura del proceso faltaron los últimos 8 544 fotogramas. La captura digital del dispositivo durante el segundo ensayo mostró una discontinuidad de paquetes y diferencias de PCM dentro de la ventana. [Pasos para reproducir](SDK_ADOPTION.md#compare-device-playback-with-wasapi-loopback)

<a id="vst3の再生記録を受入マトリクスに追加"></a>
## Registros de reproducción VST3 en la matriz de adopción

La matriz de adopción conserva los proyectos, los WAV de entrada, el módulo VST3, el PCM y las trazas de llamadas a 44,1 y 48 kHz. La verificación coteja las entradas y el PCM exacto con la referencia y calcula la duración de cada llamada. Las entradas existentes siguen cubriendo la exportación y la opción Deshacer. [Pasos para reproducir](SDK_ADOPTION.md#trace-the-vst3-processor-during-daw-playback)

<a id="独立dawのソフトウェア再生でvst3処理時間を記録"></a>
## Tiempos de procesamiento VST3 durante la reproducción por software en un DAW independiente

Un DAW Windows x64 reprodujo la cadena lateral VST3. El PCM coincidió byte por byte con la referencia en 32 765 fotogramas a 44,1 kHz y 131 069 a 48 kHz. Hubo 70 y 256 llamadas, con máximos de 25,0 y 27,6 µs. Las posiciones del proyecto fueron continuas y todas las llamadas medidas terminaron dentro de la duración de su bloque. Se midió el cuerpo del procesador durante la reproducción por software.

<a id="2つのdawのvst3書き出しとundoを受入マトリクスで再検証"></a>
## Volver a verificar las exportaciones VST3 y deshacer de dos DAW en la matriz de aceptación

La matriz conserva los proyectos, observaciones de ruta y WAV de ambos DAW junto con la evidencia de deshacer. La repetición coteja las exportaciones y el audio restaurado con la referencia sin volver a grabar. Rechaza una identidad de host duplicada, un ID de proceso reutilizado y una ruta o un proyecto que difieran de los datos registrados.

<a id="2つの独立dawでvst3サイドチェインの再読込結果を照合"></a>
## Cotejar el resultado de reapertura VST3 en dos DAW independientes

Dos DAW en Windows x64 utilizaron el mismo binario VST3 y la misma señal de detección. A 44.1 y 48 kHz el PCM exportado coincidió byte a byte antes y después de reabrir en cada DAW y entre ambos. A 48 kHz el segundo host guardó la ruta de detección desconectada y deshizo la edición. La ruta restaurada coincidió con la ruta activa reabierta.

<a id="独立dawのオフライン出力をvst3参照pcmと照合"></a>
## Cotejar la salida sin conexión de un DAW independiente con el PCM VST3 de referencia

Se exportaron como WAV el programa izquierdo y el detector mono de referencia y se enviaron a la ruta VST3 de un DAW independiente. La salida izquierda coincidió exactamente en 32,765 cuadros a 44.1 kHz y 131,069 a 48 kHz, y la derecha quedó en silencio. El PCM de las exportaciones de proyectos abiertos por separado coincidió byte a byte.

<a id="vst3サイドチェインの分割試験を保存済みpcmから再検証"></a>
## Repetir la prueba de particiones VST3 desde el PCM conservado

La verificación de distribución conserva las dos formas de onda y las mediciones de callbacks a 44.1 y 48 kHz. La repetición compara cada captura con los bytes Float32 esperados. Rechaza los cambios en ambas formas de onda o en el número de callbacks aunque se recalculen los hashes.

<a id="同じレートでvst3サイドチェインのブロック分割を比較"></a>
## Comparar particiones de cadena lateral VST3 a la misma frecuencia

El host de referencia de depuración en Windows x64 volvió a preparar el mismo componente y solo cambió el tamaño de bloque, manteniendo la entrada y la frecuencia. El PCM coincidió byte a byte durante 32,765 cuadros a 44.1 kHz y 131,069 a 48 kHz. No se observaron operaciones de memoria en el CRT de depuración compartido ni incrementos de E/S del proceso. La CI de distribución ejecuta las mismas pruebas y guarda el registro de CTest.

<a id="ソースzipの受入結果を配布記録に結び付ける"></a>
## Vincular los resultados de aceptación del ZIP de fuentes al registro de distribución

La captura y la repetición comparan primero los archivos extraídos con el ZIP. La CI agregada vuelve a verificar el ZIP de fuentes y el registro de distribución y comprueba que los resultados hacen referencia a ese ZIP, ese archivo npm y esa wheel de Python. Rechaza resultados de otro ZIP o paquete aunque la versión del SDK sea la misma.

<a id="ソースzipにsdk受入試験の再現素材が揃うことを検証"></a>
## Verificar que el ZIP de fuentes incluye los casos de adopción del SDK

Antes de abrir el ZIP de fuentes, la CI de distribución comprueba los casos de capacidades y DSP, el PCM y el diagnóstico esperados y los archivos de los hosts independientes de Tools. El índice del ZIP enlaza las instrucciones de repetición. El índice y el manifiesto de sumas se generan aunque falten en el árbol de fuentes.

<a id="ostf-toolsの発見インストール草案を4言語で読む"></a>
## Leer el borrador de descubrimiento e instalación de OSTF Tools en cuatro idiomas

Se añadieron ediciones en japonés, inglés, español y chino simplificado. Los tres diagramas explican las ubicaciones de búsqueda, la negociación de capacidades en ejecución y las invitaciones a un DAW seleccionado por el usuario. Los ejemplos de comunicación y persistencia coinciden con el original. El borrador y las instrucciones del host de referencia se enlazan entre sí.

<a id="導入済みsdkで独立toolホストの編集を検証"></a>
## Verificar la edición en hosts independientes de Tools con el SDK instalado

Se añadieron a la CI de distribución de Linux, macOS y Windows las pruebas de edición, guardado, deshacer, reapertura y negociación inicial de los hosts independientes de JavaScript y Python. La captura de cada sistema se vincula con su archivo npm y su wheel, y la CI agregada exige que pasen las seis pruebas de Tools. La repetición desde el ZIP de código fuente de la especificación y del SDK utiliza el mismo registro de distribución.

<a id="sdk受入結果を配布アーカイブに結び付ける"></a>
## Vincular los resultados de aceptación del SDK con los archivos de distribución

Antes de las pruebas de aceptación, verifica los archivos de JavaScript y Python instalados con el archivo npm y la wheel. La repetición requiere el mismo registro de distribución. La tarea de CI agregada coteja cada captura con las pruebas de distribución de su sistema. En Windows, la captura y la repetición locales pasaron y se rechazaron un registro alterado y un hash npm incorrecto. Quedan pendientes las ejecuciones de GitHub Actions.

<a id="portable-dspのc-abi受入zipを配布ciで検証"></a>
## Verificar el ZIP de aceptación de la ABI de C de Portable DSP en la CI de distribución

El flujo de distribución compara los ZIP de aceptación extraídos y verificados en tres sistemas operativos con la misma revisión. Compara hashes de prueba, símbolos C públicos, identificadores de capacidad, revisiones ABI, PCM sin conexión y rechazos de entradas no admitidas. En Windows x64 pasó la reproducción real y pasaron cuatro pruebas con recibos sintéticos. Los resultados de Linux y macOS se obtendrán en el flujo de distribución alojado.

La CI de distribución del SDK para Linux, macOS y Windows ahora crea y reubica el ZIP de la ABI de C instalada, compara la ABI y el PCM, ejecuta las pruebas del consumidor CMake y guarda los registros. En Windows x64 se verificaron localmente la ABI 1, 66 símbolos públicos, 37 identificadores de capacidades, seis casos PCM y dos pruebas del consumidor CMake. Quedan pendientes las ejecuciones de GitHub Actions en las tres plataformas. El siguiente paso es asociar los paquetes de CI con las pruebas de aceptación del SDK.

<a id="移動したportable-dspのc-abiを独立したプロジェクトから検証"></a>
## Verifica la ABI C de Portable DSP reubicada desde un proyecto independiente

La instalación Release de Windows x64 se empaquetó y, tras extraerla, se usó para compilar por separado un proyecto en C. Las pruebas verificaron 66 símbolos de la ABI 1 y 37 capacidades, cuatro casos de grafos básicos y dos de cadena lateral a 44,1 y 48 kHz, y que los rechazos conservaran los búferes. El consumidor CMake rechazó de forma independiente cinco bibliotecas incompatibles.

<a id="リポジトリから独立した受入試験セットを作成"></a>
## Prepara un paquete de aceptación independiente del repositorio

El ZIP reúne los paquetes SDK verificados y sus dependencias sin conexión, las pruebas de capacidades y DSP, las implementaciones de referencia de Tools y las comparaciones guardadas de anfitriones. La ejecución verifica los hashes e instala los SDK en un directorio temporal. Ejecutar ambos anfitriones de referencia es opcional.

<a id="現行sdkのインストール済みパッケージで受入記録を再検証"></a>
## Reproduce la evidencia de aceptación con los paquetes SDK instalados

Se compilaron sin conexión el tarball de TypeScript y la rueda de Python a partir del árbol de trabajo. Se utilizaron en un directorio de verificación sin el código fuente del SDK. Los informes de capacidades y DSP sin conexión coincidieron en ambos SDK y se verificaron 231 archivos retenidos. En los tres casos de recursos ausentes coincidieron la preservación del archivo, el rechazo de la vista previa y los códigos de error. Los paquetes actuales también coincidieron en las rutas, los punteros JSON y los identificadores de recursos.

<a id="独立プレーヤーでwindows共有端点の差を切り分け"></a>
## Aísla las diferencias del punto de conexión compartido de Windows con un reproductor independiente

Un reproductor independiente envió el mismo máster Float32. Su mezcla de proceso coincidió exactamente con el PCM original. Las muestras activas del punto de conexión del DAW y del reproductor fueron idénticas, y la diferencia de nivel concordó con el volumen medido. Las posiciones del dispositivo fueron continuas, con solapamientos en la asignación de los paquetes QPC.

<a id="連続再生中のwindowsプロセスミックスを照合"></a>
## Compara la mezcla del proceso de Windows durante la reproducción continua

Se reabrió el proyecto de Transit y se capturó su salida de proceso por WASAPI por separado con sondeo y notificación por eventos. A 48 kHz, ambos modos coincidieron con el PCM esperado durante 216 000 fotogramas. Las marcas de tiempo cubrieron los clips y el silencio de la ventana. La salida de inserción se verificó por separado. La salida física y las esperas bloqueantes siguen pendientes.

<a id="2つのdawで復元したclapゲインの出力を照合"></a>
## Compara la salida de ganancia CLAP restaurada en dos DAW

Transit registró 137 llamadas tras guardar y 124 tras reabrir en un proceso nuevo, con bloques de 480 muestras por canal a 48 kHz. Ambas salidas de inserción coincidieron con REAPER usando el mismo binario y estado CLAP. La exportación máster de Transit, realizada por separado, situó el clip procesado y el WAV externo correctamente. Tras reabrir se observaron dos incrementos de otras operaciones de E/S en el proceso anfitrión, de origen desconocido.

<a id="復元したclapゲインの再生時刻をwindows共通クロックで記録"></a>
## Registra la reproducción de ganancia CLAP restaurada en el reloj QPC de Windows

Durante la reproducción en REAPER se registraron las marcas QPC y los identificadores de hilo de 211 llamadas de 256 fotogramas y 53 llamadas de 1024. Se reutilizó la verificación de cadena lateral, que exige los controles de lectura síncrona y espera. La política de perfilado de Windows volvió a rechazar WPR, por lo que sigue pendiente la correlación de eventos de espera observados.

<a id="復元したclapゲインのコールバックで資源使用を観測"></a>
## Mide los recursos durante las llamadas de audio de ganancia CLAP restaurada

En Windows x64, REAPER 7.86 realizó 211 llamadas de reproducción con bloques de 256 muestras por canal y 53 con bloques de 1024 mediante un dispositivo simulado a 48 kHz. La calibración detectó una asignación, una liberación y una lectura síncrona. No se registraron eventos de memoria de la CRT de depuración en el hilo de audio ni incrementos de E/S del proceso anfitrión. Queda por verificar la espera bloqueante y el procesamiento continuo en un dispositivo físico.

<a id="復元したclapゲインのコールバック記録を再検証"></a>
## Verificar las trazas de callback tras restaurar la ganancia CLAP

El proyecto reabierto y el estado CLAP identifican las capturas de reproducción de 256 y 1024 cuadros. La verificación comprueba la posición, el PCM de salida del efecto y el período de cada callback, y registra estos resultados por separado de las observaciones de asignación de memoria y E/S.

<a id="インストール済みclapの復元結果を受入試験へ追加"></a>
## Añadir la restauración del estado CLAP instalado a la comprobación de aceptación

El verificador lee el ID, el estado de activación y los bytes de estado del efecto en los proyectos guardado y reabierto de REAPER. Ambas exportaciones coincidieron con la ganancia nativa recalculada a partir del WAV seco, el WAV externo y el silencio entre clips. El resultado nativo se registra por separado del render alternativo.

<a id="2クリップの受信プロジェクトをネイティブdawで再読込"></a>
## Reabrir el proyecto receptor de dos clips en DAW nativos

Transit importó el DAWproject directamente y se comprobó el movimiento y el deshacer del WAV externo. REAPER recibió los WAV y sus posiciones del mismo paquete. Ambos anfitriones guardaron y reabrieron proyectos nativos que conservaron la posición original y el silencio entre clips.

<a id="代替レンダーと外部wavを一つの受信プロジェクトに配置"></a>
## Colocar el render alternativo y el WAV externo en un proyecto receptor

El ejemplo coloca el WAV alternativo y el recorte del WAV externo en pistas DAWproject separadas. Si el render del receptor difiere dentro de un clip o durante el silencio entre ambos, el verificador indica la primera muestra distinta. El OSTFP original conserva los ajustes y los datos editables.

<a id="ostfp受信例で複数の許可済み外部素材を照合"></a>
## Comprobar varios recursos externos autorizados al recibir un OSTFP

El receptor acepta archivos WAV y presets externos por sus ID en el manifiesto. El informe distingue los recursos con huella comprobada de los que aún requieren vinculación en Production. Si un archivo suministrado no coincide con su huella declarada, se rechaza antes de exportar el WAV alternativo.

<a id="代替レンダーの対象範囲外にある外部wavを区別"></a>
## Distinguir los WAV externos fuera del intervalo del render alternativo

Puede faltar un WAV opcional en otra pista fuera del intervalo cubierto. El receptor indica su ubicación y comprueba el WAV alternativo. La evaluación de referencia se bloquea si falta un WAV externo obligatorio o si otra región de audio comienza dentro del intervalo.

<a id="ostfpの代替レンダーをファイル出力前に検査"></a>
## Comprobar el render alternativo de OSTFP antes de exportar

El ejemplo de recepción comprueba el intervalo de muestras y la huella del WAV alternativo mientras conserva el OSTFP original y los ajustes del plug-in. Cuando falta un preset externo opcional, el informe señala su ubicación en el manifiesto y mantiene disponible el WAV verificado. El receptor rechaza la ausencia de un preset obligatorio y los presets suministrados con una huella incorrecta.

<a id="javascriptのostfp受信例で連続サイドチェインの記録を照合"></a>
## Verificar el registro continuo de la cadena lateral al recibir un OSTFP en JavaScript

El ejemplo de recepción en JavaScript abre el OSTFP y comprueba el registro continuo de la cadena lateral con el verificador compartido de Python. Node.js aplica la política de recepción y comprueba la identidad del archivo de origen.

<a id="ostfpを開くときに連続サイドチェインの記録を照合"></a>
## Comprobación de la evidencia de cadena lateral continua al abrir OSTFP

El ejemplo receptor comprueba el OSTFP original y las capturas continuas de cadena lateral. Permite exigir que se repitan las comprobaciones de PCM y periodos de llamada, o también exigir cero actividad registrada. El registro de Transit superó la primera política y bloqueó el procesamiento en tiempo real con la segunda. Las evaluaciones de lectura y procesamiento sin conexión se conservaron.

<a id="連続サイドチェイン試験をsdk受入マトリクスに追加"></a>
## Prueba continua de cadena lateral añadida a la matriz de adopción del SDK

La prueba de PCM y periodos de 96.000 fotogramas incorpora una comprobación independiente de cero incrementos de recursos. El rechazo de Transit por incrementos observados en otras operaciones de E/S se guarda y se puede volver a comprobar aunque el PCM y los tiempos sean correctos.

<a id="サイドチェインを96000フレーム連続で検証"></a>
## Verificación de una cadena lateral continua de 96.000 fotogramas

REAPER y Transit procesaron 32 copias consecutivas de la misma muestra a 48 kHz y conservaron el estado del compresor. Las 869 llamadas respetaron sus periodos y ambas salidas PCM coincidieron con sus referencias. Transit registró cuatro incrementos de otras operaciones de E/S en las ventanas y la comprobación de cero incrementos rechazó esa captura. El contador no identifica el hilo de origen ni determina si hubo bloqueo.

<a id="サイドチェインのqpc区間を外部イベントと照合"></a>
## Correlación de intervalos QPC de cadena lateral y eventos externos

Se añadió una comprobación que relaciona las esperas y la E/S de archivo con intervalos de llamadas del mismo proceso e hilo. Rechaza la cobertura insuficiente, los eventos perdidos y la ausencia de controles positivos. Los eventos sintéticos añadidos a llamadas reales de dos DAW verifican los cambios de hilo. La captura de una traza externa todavía necesita permisos de análisis.

<a id="サイドチェインのコールバックにqpc時刻とスレッドidを記録"></a>
## Registro de intervalos QPC e identificadores de hilo de la cadena lateral

La captura de cadena lateral de Windows incorpora los tiempos QPC de inicio y fin, el identificador del proceso y el del hilo de cada llamada. Cada intervalo se comprueba contra el fotograma y el tamaño de bloque de su llamada. Windows Performance Recorder no pudo iniciar la captura con los permisos actuales, por lo que falta verificar las esperas con una traza externa.

<a id="サイドチェインのリソース観測をプラグイン処理全体に拡大"></a>
## Observación de recursos de cadena lateral en toda la ventana del complemento

REAPER y Transit volvieron a ejecutar el mismo módulo CLAP de depuración. Los contadores abarcaron el cálculo de ganancia de cadena lateral y los puntos de captura. Las 29 llamadas a 48 kHz respetaron sus periodos. Ambos PCM coincidieron con sus referencias. Los contadores no registraron asignaciones, liberaciones ni incrementos de E/S del proceso durante las ventanas observadas. Las esperas bloqueantes requieren una medición adicional.

<a id="2つのdawでサイドチェインのコールバック全体を計測"></a>
## Medición de la devolución de llamada de cadena lateral en dos DAW

REAPER y Transit ejecutaron el mismo módulo CLAP. La medición incluyó la ganancia de cadena lateral, el DSP y las capturas en memoria. Las 22 llamadas de 144 fotogramas y las siete de 480 respetaron sus periodos, y el PCM de 3.000 fotogramas coincidió con la referencia de cada host. Los contadores calibrados no detectaron asignaciones o liberaciones de CRT ni incrementos de E/S del proceso durante los tramos DSP.

<a id="dspのホスト間比較とレート間比較を受入マトリクスへ追加"></a>
## Comparaciones DSP entre hosts y frecuencias en la matriz de adopción

La matriz puede comprobar por separado dos hosts con la misma frecuencia y dos capturas con frecuencias distintas. Conserva los WAV de entrada, las trazas de callbacks, el PCM y los informes de cada par. Tras moverlos, puede repetir las comparaciones sin abrir los hosts ni los complementos.

<a id="2つのdawで441-khzの挿入点pcmを照合"></a>
## Comparación del PCM en el punto de inserción de dos DAW a 44,1 kHz

El grafo básico se ejecutó a 44,1 kHz en REAPER con Dummy Audio. Los bloques de 256 y 1.024 fotogramas coincidieron byte por byte con 96.000 fotogramas estéreo de Transit en bloques de 441. Todas las llamadas de las tres capturas respetaron sus periodos. El nuevo comando rechaza dos registros del mismo host o con frecuencias distintas. El paquete incluye registros a 44,1 y 48 kHz.

<a id="共通dspグラフの441-khzと48-khzの実測を照合"></a>
## Comparación del grafo DSP básico a 44,1 y 48 kHz

Transit 0.7.6 ejecutó el grafo básico a 44,1 kHz con las mismas muestras de entrada que la captura a 48 kHz. Los 96.000 fotogramas estéreo alineados coincidieron byte por byte. Las 320 llamadas de 441 fotogramas y las 274 de 480 fotogramas respetaron sus periodos. Se añadió un comando de comparación y pruebas que rechazan cambios de muestras o módulo. La medición abarca el punto de inserción de un solo host.

<a id="改訂照合の参照試験をsdk受入マトリクスへ追加"></a>
## Prueba de referencia de Apply añadida a la matriz de adopción del SDK

La matriz de adopción incluye la prueba de referencia de Apply con verificación de revisión. El paquete ZIP reúne la rueda publicada del SDK de Python 1.0.0, un OSTFP de dos notas, el host de referencia, el Tool y la prueba. Se ejecutó sin conexión fuera del repositorio. Las tres pruebas pasaron y la matriz trasladada verificó 47 archivos, incluido el registro. Falta comprobar la ruta de edición nativa en un segundo DAW.

<a id="参照ホストで競合する確定を検証"></a>
## Prueba de solicitudes Apply en conflicto en el host de referencia

El host de referencia SQLite hace competir a dos conexiones tras leer la misma revisión y preparar sus candidatos. Solo se aplica una solicitud y se añade una entrada de Deshacer. La otra se rechaza como obsoleta. Se verificaron la negociación con un Tool separado, el rechazo de un candidato incorrecto, Deshacer, Rehacer y la reapertura. El host usó el SDK de Python 1.0.0 publicado. Falta verificar la edición nativa en un segundo DAW.

<a id="改訂照合付きostfp編集の受入記録を再検証"></a>
## Reproducción de la prueba de edición OSTFP con verificación de revisión

El SDK de Python 1.0.0 reprodujo la vista previa protegida y los rechazos al retirar la capacidad o al intentar abrir la herramienta sin ella. Las sumas vinculan los OSTFP original y candidato, la selección, la revisión y el intercambio con el Tool. La prueba pasó sin conexión desde el ZIP aislado. La matriz trasladada verificó 63 archivos, se rechazaron cinco entradas alteradas y pasaron 52 pruebas. La prueba abarca la vista previa y la comprobación previa a Apply. Queda por verificar la confirmación protegida y Deshacer en un segundo host nativo.

<a id="ネイティブ改訂を照合できるdawに確定を限定"></a>
## Exigir la comparación de la revisión para confirmar cambios nativos

La vista previa del borrador de edición de OSTFP incrustado permite exigir la comparación de la revisión dentro de la aplicación nativa. Si el anfitrión carece de esa capacidad, el adaptador identifica la herramienta y la función faltante antes de iniciarla. Apply vuelve a comprobar el requisito conservado en la vista previa. REAPER ejercitó la confirmación condicionada, y la ruta de comandos públicos de Transit rechazó la operación sin cambiar el proyecto. [Procedimiento de aceptación](SDK_ADOPTION.md#require-a-revision-check-inside-native-apply)

<a id="2編集者の記録を受入マトリクスに追加"></a>
## Incluir la captura de dos editores en la matriz de adopción

La matriz de adopción conserva la captura de dos herramientas que propusieron cambios desde la misma revisión y el hash del ejecutable original del DAW. La evidencia trasladada permitió verificar las solicitudes rechazadas, las entradas superiores de Deshacer y Rehacer y el proyecto reabierto en otro proceso. La matriz registra el DAW de captura y el entorno de verificación por separado. [Procedimiento de aceptación](SDK_ADOPTION.md#verify-two-editors-working-from-the-same-revision)

<a id="2つのtoolの同一改訂からの編集と権限を検証"></a>
## Verificar los permisos y dos ediciones desde la misma revisión

En REAPER, una herramienta VST3 y otra JavaScript en un proceso separado leyeron la misma revisión y propusieron valores de velocidad distintos. Primero se confirmó el 75 de JavaScript y se rechazó el 90 de VST3 por obsoleto. La nueva propuesta cambió el 75 leído a 65. Deshacer restauró 75, y Rehacer y la reapertura restauraron 65. El adaptador rechazó editar desde un canal de solo lectura, usar el ID de otra suscripción y cambiar una nota fuera del permiso. [Procedimiento de aceptación](SDK_ADOPTION.md#verify-two-editors-working-from-the-same-revision)

<a id="実dawでプレビュー後の編集競合と監視通知を検証"></a>
## Verificar el conflicto de edición y los avisos tras la vista previa en un DAW

Después de que una herramienta propusiera cambiar la velocidad de 100 a 90, REAPER guardó otra edición a 75. La transacción nativa rechazó la revisión anterior y conservó el OSTFP guardado y las entradas superiores de Deshacer y Rehacer. La nueva propuesta cambió 75 a 65. Deshacer volvió a 75, y Rehacer y la reapertura en otro proceso restauraron 65. Un cliente JavaScript independiente recibió solo la altura y rechazó la respuesta antigua y el aviso para la suscripción retirada al reabrir. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-a-native-edit-made-after-a-tool-preview)

<a id="実dawのundoと保存をostf-toolsの変更通知に接続"></a>
## Publicar avisos de OSTF Tools desde el guardado y el historial nativos

En Windows x64, REAPER 7.86 aplicó una propuesta de velocidad de una herramienta VST3 a una nota MIDI y al OSTFP incrustado en el proyecto. Un solo Deshacer restauró ambos y Rehacer recuperó la edición. El observador limitado a la altura recibió avisos. La prueba rechazó las respuestas del ámbito anterior y las ediciones de una suscripción retirada al reabrir el proyecto. El SDK 1.0.0 verificó once etapas y siete exportaciones OSTFP. [Procedimiento de aceptación](SDK_ADOPTION.md#publish-project-sync-from-native-daw-transactions)

<a id="2つ目のdawでvst3音源切替と保存後の復元を検証"></a>
## Verificar el cambio VST3 y la restauración en un segundo DAW

REAPER 7.86 en Windows x64 detectó el mismo VST3. Con bloques medidos de 144 y 1 024 fotogramas a 48 kHz, cambió de fuente durante la reproducción y restauró la reproducción en un proceso nuevo. Las cuatro capturas maestras coincidieron con las referencias con un error máximo de un código PCM24. La verificación del ZIP rechaza la combinación de entradas estéreo y el estado dañado del controlador VST3. [Procedimiento de aceptación](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="実dawでvst3音源切替とプロジェクトの再読込を検証"></a>
## Verificar el cambio de fuente VST3 y la reapertura del proyecto en un DAW

En Windows x64, Transit 0.7.6 cargó el selector a partir de los resultados del escáner VST3. Con el dispositivo silencioso a 48 kHz, cambió de fuente durante la reproducción cuando coincidió el estado y mantuvo el WAV conservado si no coincidía. Un proceso nuevo abrió el proyecto guardado y reprodujo el instrumento desde el primer bloque audible sin solicitar otro cambio. Las cuatro capturas maestras coincidieron con las referencias independientes con un error máximo de un código PCM24. Con una MiniFuse 4, el cambio también se produjo en un límite de bloque de 480 fotogramas. Los 55 232 fotogramas del bucle del proceso WASAPI coincidieron exactamente con la salida maestra. [Procedimiento de aceptación](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="vst3参照ホストでclapと同じ音源切替規則を検証"></a>
## Verificar la regla de selección de CLAP en un host VST3 independiente

Compartimos el código de selección y probamos las entradas estéreo principal y auxiliar de VST3. El host de referencia independiente verificó los cambios diferidos a mitad de bloque y la restauración del estado a 44,1 y 48 kHz con bloques de 13 y 257 fotogramas. La prueba física de VST3 en REAPER queda pendiente porque no terminó el escaneo de módulos. [Procedimiento de aceptación](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="reaperの2つのブロックサイズの受入記録をzipで配布可能に"></a>
## Incluir ambos tamaños de bloque de REAPER en el ZIP de aceptación

El ZIP de aceptación añade los registros de cambio de REAPER junto con las capturas de Transit. Un entorno nuevo fuera del repositorio usó el SDK 1.0.0 incluido para verificar 140 archivos y los resultados de ambos hosts. Al abrir los cuatro proyectos REAPER extraídos se comprobaron los 75 elementos de audio de cada guardado y el valor del selector antes y después del cambio. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-a-second-daw-at-two-callback-sizes)

<a id="reaperでも実測144と1024フレームで音源切替を確認"></a>
## Verificar el cambio en REAPER a 144 y 1.024 fotogramas

Verificamos el mismo selector CLAP mediante WASAPI en REAPER 7.86 con dos tamaños de bloque medidos. Tras el salto se leyó el estado aprobado antes de cambiar desde el WAV retenido audible. El máster quedó dentro de un código PCM24 de la referencia en ambos casos. Los permisos de perfilado de Windows impidieron iniciar la traza del núcleo. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-a-second-daw-at-two-callback-sizes)

<a id="音源切替のコールバックでメモリー確保とioを計測"></a>
## Medir memoria y E/S durante el cambio de fuente

El selector CLAP y el host de referencia usaron el mismo CRT Debug de MSVC. En 1152 llamadas a frecuencias de 44,1, 48 y 96 kHz, las operaciones de asignación, liberación y E/S observadas fueron cero. La comparación de muestras también confirmó que un cambio a mitad de bloque se aplica al siguiente. Se registraron por separado seis despertares de renderizado con relleno cero. [Procedimiento de aceptación](SDK_ADOPTION.md#audit-source-selection-inside-the-reference-callback)

<a id="実機の切替をパケット時刻と出力音量で検証"></a>
## Verificar el cambio físico con el reloj de paquetes y el nivel de salida

Con la MiniFuse 4, WASAPI controlado por eventos y una ventana fija capturaron 55 232 fotogramas, incluido el cambio. El bucle de proceso coincidió con el máster en ambas ejecuciones. Al nivel medido, el PCM del dispositivo compartido coincidió con un error absoluto de hasta 2,4 × 10⁻¹⁰. El salto de 384 fotogramas del reloj del dispositivo precedió la ventana comparada. El hardware entregó bloques de 480 fotogramas. Queda probar la continuidad con otro tamaño de bloque de hardware. [Procedimiento de aceptación](SDK_ADOPTION.md#check-the-switch-on-a-windows-audio-device)

<a id="transitの切替記録を受入zipから再検証"></a>
## Repetir los cambios de fuente de Transit desde el ZIP de aceptación

El ZIP incluye un cambio durante una nota activa, otro tras reabrir y un caso de estado discrepante, junto con los proyectos guardados, el audio y los scripts de verificación. En un entorno virtual nuevo, fuera del repositorio, instalamos el SDK 1.0.0 incluido y verificamos 117 hashes y los resultados de los casos. Dos compilaciones del ZIP coincidieron byte a byte. [Procedimiento de aceptación](SDK_ADOPTION.md#switch-audible-sources-at-a-callback-boundary)

<a id="transitで発音中に音声ブロック単位で再生元を切替"></a>
## Cambio entre fuentes activas en un límite de bloque en Transit

Un único selector estéreo cambió entre el WAV retenido y el instrumento precargado. Tras el salto, la coincidencia exacta al releer permitió cambiar en el límite de un bloque mientras ambas entradas estaban activas, en la primera reproducción y tras reabrir. Una discrepancia mantuvo el WAV. Las tres capturas del máster coincidieron con sus referencias con una diferencia máxima de un código PCM24. [Procedimiento de aceptación](SDK_ADOPTION.md#switch-audible-sources-at-a-callback-boundary)

<a id="transitでシーク後に音源を照合して再生元を切替"></a>
## Verificar la fuente tras un salto en Transit

Guardamos y releímos el estado del instrumento mientras continuaba la reproducción tras el salto. Cambiamos al instrumento antes de la siguiente entrada cuando el estado coincidió con el aprobado. Cuando no coincidió, mantuvimos el WAV retenido. Las dos señales máster coincidieron con la mezcla esperada con una diferencia máxima de un código PCM24. Otra prueba mostró que la respuesta al cargar un preajuste difería de la relectura. Queda comprobar la aplicación de estado durante la reproducción y el cambio en un límite de bloque de audio. [Procedimiento de aceptación](SDK_ADOPTION.md#select-a-preloaded-instrument-after-a-seek)

<a id="transitで保持音声を流したままシーク"></a>
## Salto durante la reproducción de audio retenido en Transit

Medimos la salida máster a través del bus y de los envíos pre y posfader en Transit 0.7.6 para Windows x64. Tanto en la primera reproducción como tras reabrir, saltó del fotograma 20480 al 61440 y todos los bloques estéreo reproducidos quedaron a un código PCM24 del resultado esperado como máximo. También repetimos la verificación en otra carpeta y comprobamos el rechazo de una sesión guardada con un punto de toma de envío modificado. El siguiente paso es comprobar que el host pueda volver a validar el instrumento y cambiar la fuente de reproducción tras el salto. [Procedimiento de aceptación](SDK_ADOPTION.md#replay-a-retained-mix-across-a-seek-in-transit)

<a id="javascriptとpythonで同じ復元通知を照合"></a>
## JavaScript y Python cotejan los mismos comprobantes de restauración

Se añadió una implementación de referencia JavaScript independiente. Las dos implementaciones coincidieron en las fuentes y los diagnósticos de los casos medidos de salto y rechazo de tickets. El ZIP incluye la comprobación JavaScript. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="シークの実測を持ち運べる受入試験に同梱"></a>
## El paquete portátil de aceptación incluye los saltos medidos

Las copias de los proyectos REAPER usan referencias de medios relativas y omiten los destinos locales de exportación. El paquete registra ambos conjuntos de hashes y permite comprobar las posiciones de salto y el máster usando solo el ZIP. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="実際のシークで復元通知を無効化"></a>
## Un salto real invalida el aviso de restauración anterior

Un salto hacia adelante durante la reproducción en REAPER produjo la misma discontinuidad en el máster y el selector de la pista principal. El aviso anterior al salto mantuvo el audio retenido. Una lectura nueva del estado permitió seleccionar el instrumento en el siguiente límite. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="古い再生世代と別の再生経路の通知を拒否"></a>
## Rechazo de avisos de una generación anterior o de otra ruta

Se incorporó un vínculo común entre la disponibilidad de la restauración y el proyecto, las fuentes y el límite de reproducción. En REAPER, el audio retenido siguió sonando con un ticket de una generación anterior y con otro de una ruta distinta. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="再生中の音源復元を受けて切替を確定"></a>
## Confirmar el cambio tras restaurar el instrumento durante la reproducción

REAPER restauró el estado del instrumento sin detener la reproducción. El cambio se realizó en el siguiente límite cuando el estado leído coincidió. En el control tardío se mantuvieron el audio retenido y la otra pista. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="daw自身のミキサーでフリーズ音声の切替を実測"></a>
## Cambio de audio congelado medido en el mezclador del DAW

REAPER colocó el audio retenido y el instrumento principal restaurado en pistas distintas. Se comprobó la secuencia programada en el máster, después del bus y los envíos originales, en la primera ejecución, al reabrir y en un control sin el instrumento. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="フリーズ復元の受入試験を単独で再実行可能に"></a>
## La aceptación de la restauración de pistas congeladas se puede repetir de forma independiente

El ZIP contiene las capturas de guardado y reapertura sin conexión, las del cambio en tiempo real, un caso de fallo y el wheel publicado del SDK. Los resultados guardados se pueden comprobar en un entorno Python independiente del repositorio. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="リード音源の切替中ももう一方のトラックを再生"></a>
## La otra pista sigue sonando al cambiar el instrumento principal

Se prepararon dos pistas de audio aprobadas y el estado guardado del mismo OSTFP congelado. Durante el procesamiento en tiempo real se rechazó el estado obsoleto del instrumento principal y la otra pista siguió sonando. Se cotejó en dos DAW la salida del módulo CLAP de prueba, incluido el instrumento restaurado. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="別のdawでも切替後のバスとセンドを再現"></a>
## Otro DAW reproduce el bus y los envíos tras el cambio a audio retenido

Transit mostró una discrepancia al leer el estado y seleccionó los WAV aprobados del mismo OSTFP. Se comprobaron las rutas de ambos DAW tras guardar y reabrir, y se compararon los renderizados con el bus y los envíos. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="保持音声への切替後もバスとセンドを再現"></a>
## El bus y los envíos se conservan al cambiar al audio retenido

Tras rechazar el instrumento la restauración del estado, se asignaron los dos WAV revisados a sus canales originales. REAPER guardó y volvió a abrir los envíos pre y posfader. La comprobación comparó las rutas guardadas y el audio exportado. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="別のdawでネイティブ設定の復元拒否と切替を確認"></a>
## Verificar el rechazo del estado nativo y la alternativa en un segundo DAW

Se midió que REAPER rechazó el estado guardado incompatible y aceptó el control compatible. El proyecto con los WAV revisados se guardó, se reabrió en un proceso nuevo y se comparó con la captura anterior de Transit. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="凍結トラックの4つの切替経路を移動先で再検証"></a>
## La selección explícita, el rechazo de restauración, la diferencia de estado leído y la diferencia de escucha se verifican en un mismo formato. El verificador vuelve a elegir las pistas a partir del OSTFP original y coteja los medios importados y el PCM antes y después de la reapertura.

Verificar las cuatro rutas de pistas congeladas tras mover su carpeta [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="設定が一致しても音が異なる場合の切替を検証"></a>
## Verificar la alternativa cuando el estado coincide y el audio difiere

Los bytes del estado guardado coincidieron, por lo que se verificó por separado el PCM de la escucha. El plan indica el primer fotograma y canal que superan la tolerancia y selecciona el WAV revisado conservando el estado original. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="dawの設定復元を応答と実際の出力で照合"></a>
## Comparar la confirmación de restauración del DAW con su salida real

Se envió el mismo estado guardado a versiones del instrumento con distinta compatibilidad y se capturaron por separado la respuesta del DAW, el estado guardado y el audio. Si el estado leído difiere, el receptor puede conservar ambos hashes y seleccionar el WAV revisado. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="音源が設定を復元できないときに保持レンダーへ切替"></a>
## Seleccionar el render conservado cuando el instrumento rechaza restaurar el estado

El receptor vincula el rechazo de restauración con el OSTFP, la revisión, el escaneo, el canal y el hash del estado original. Un rechazo que coincide selecciona el WAV aprobado y conserva el estado original en el OSTFP. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="検出済みの音源でも保持レンダーを選択可能に"></a>
## Seleccionar un render conservado cuando se detecta el instrumento

Al recibir pistas congeladas de un OSTFP, se puede seleccionar de forma explícita el WAV comprobado para un canal. Se conserva el OSTFP original y se registran el resultado de detección, el ID y el hash del estado guardado. [Procedimiento de aceptación](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="sdk配布物と反復tuningの受入試験をまとめる"></a>
## Empaquetar la distribución del SDK con la prueba de Tuning en repeticiones

Las capturas de guardado y reapertura de dos anfitriones, la captura CLAP directa, los scripts de verificación y la wheel publicada se pueden reunir en un único ZIP. Antes de escribirlo, se coteja el hash de publicación de la wheel y se reproduce la evidencia sin conexión. [Instrucciones](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="反復のtuningを2つのdawで保存再読込"></a>
## Guardar y reabrir Tuning de la repetición en dos DAW

La interpretación repetida se guardó en dos DAW como estado del adaptador de referencia. Se verificaron el estado reabierto, los eventos VST3, el destino de Tuning de la segunda Visita y la diferencia de PCM con la entrega directa a CLAP. [Pasos para reproducir](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="反復位置に基づくclapのtuningを検証"></a>
## Verificar CLAP Tuning en posiciones repetidas de la interpretación

Se reprodujo dos veces una frase de dos notas con cambio de tempo y se asignaron ID distintos a las apariciones de cada Visita. La traza CLAP verificó las posiciones de reproducción y los destinos de Tuning. Se rechazó una modificación de la segunda Visita que apuntaba al ID de la primera. [Pasos para reproducir](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="インストラメントの照会で保存と音程配信を個別に確認"></a>
## Consultar por separado la inflexión guardada y la entrega al instrumento

La consulta de instrumentos incluye la inflexión de canal tras reabrir el proyecto, la lectura de eventos guardados y la entrega dirigida a notas. Si el archivo conserva los datos pero cambia la posición de Note Off y falta Tuning, el resultado incluye los fotogramas comparados. [Instrucciones para la consulta](SDK_ADOPTION.md#query-instrument-evidence-by-operation)

<a id="clapのtuningをホストの再生位置で照合"></a>
## Verificar CLAP Tuning con la posición de reproducción del anfitrión

Se añadió un verificador que compara la traza CLAP con las notas y cambios de afinación derivados de la partitura. Vincula los ID del anfitrión en Note On y verifica posiciones, destinos, semitonos, fin de nota y PCM. [Procedimiento de aceptación](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="保存と配信の差を受入マトリクスで再検証"></a>
## Reproducir el contraste entre conservación y entrega en la matriz de aceptación

El MIDI original, los proyectos guardados, las trazas y el audio se pueden volver a verificar desde otra carpeta. El registro distingue los datos que se conservaron al guardar de las capacidades que se perdieron durante la reproducción. [Procedimiento de aceptación](SDK_ADOPTION.md#check-for-pitch-expression-loss-between-saving-and-playback)

<a id="独立dawで保存とclap配信の差を確認"></a>
## Comparar la conservación y la entrega CLAP en un DAW independiente

Transit guardó el MIDI y lo volvió a abrir en un proceso nuevo. El proyecto conservó los dos canales y las tres inflexiones. En la entrada del complemento se reunieron los canales y cambiaron los puntos de Note Off. La ruta CLAP nativa entregó ID de nota emparejados sin Tuning. [Procedimiento de aceptación](SDK_ADOPTION.md#check-for-pitch-expression-loss-between-saving-and-playback)

<a id="dawのpitch-bend採取記録を受入マトリクスに統合"></a>
## Incorporar la captura de Pitch Bend del DAW a la matriz de aceptación

El proyecto guardado, las posiciones MIDI antes y después de reabrir, las trazas CLAP y el audio se conservan para verificar desde otra carpeta sin iniciar el DAW. [Procedimiento de aceptación](SDK_ADOPTION.md#reopen-a-host-authored-midi-clip-and-check-clap-channel-bend)

<a id="dawで編集したpitch-bendを保存しclapで再生"></a>
## Guardar Pitch Bend editado en el DAW y reproducirlo mediante CLAP

En REAPER se colocaron dos notas del mismo tono en canales MIDI separados y se aplicó Pitch Bend a una sola. Al reabrir el proyecto en un proceso nuevo, los eventos recibidos por CLAP coincidieron con sus posiciones guardadas. Los 10000 fotogramas de audio coincidieron byte por byte. Queda pendiente medir Tuning nativo de CLAP editado en el DAW. [Procedimiento de aceptación](SDK_ADOPTION.md#reopen-a-host-authored-midi-clip-and-check-clap-channel-bend)

<a id="同じostfからclapとvst3のノート表現を照合"></a>
## Se procesó la misma interpretación OSTF como expresión nativa de notas CLAP. Dos particiones produjeron PCM idéntico byte a byte y se verificó NOTE_END para cada una de las dos notas. La salida quedó dentro de la tolerancia frente a las dos capturas VST3, y coincidió byte a byte con una de ellas. La matriz de aceptación permite repetir la verificación.

Comparar la expresión por nota de CLAP y VST3 desde la misma partitura OSTF [Procedimiento de aceptación](SDK_ADOPTION.md#compare-direct-clap-tuning-with-the-saved-vst3-captures)
