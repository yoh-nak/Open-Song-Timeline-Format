<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-011.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-011.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-011.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-011.md)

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

[Todos los registros](PROGRESS.md) · 1001–1100

<a id="保存renderの再発行と未知拡張のレビューを区別"></a>
## Distinguir la revisión de Render de almacenamiento y la extensión desconocida

Se añadió a SDK README que sólo se escribe si el plan de transición de reedición fue exitoso, y se mantiene la reserva de la extensión desconocida, se conservará el pasaporte y el original. Cambios de documentos basados en la prueba de Windows Converter existente. CI 46258978642 no se completó en el momento del registro.

<a id="保存renderと未知のproduction拡張が併存する移行を検証"></a>
## Conserva Render y verifica la transición que combina una extensión de producción desconocida

Creó una contraseña que añadió una extensión de host desconocida a las entradas 5.4 re-editar, y después de la declaración de re-editar, ambos convertidores solicitaron una revisión de production.json y aseguraron que mantuvieron el original. El examen de Windows ha pasado. No se ha confirmado la distribución de IC de los casos adicionales.

<a id="保存renderのレビュー抽出を隔離配布で確認"></a>
## Conserva la revisión de Render para verificar el extracto en distribución aislada

Todos los 4 trabajos de CI 46258573400 fueron exitosos. La extración de bites completos de la Producción objeto y el rechazo por escrito se confirmaron en el npm y la rueda aislada, y se distinguió de los resultados de la revisión posterior del rechazo por parte de la prueba de Windows. La política pública y el tablo de respuesta. A continuación, la reserva de transición se ajusta si una extensión desconocida de Production que puede ser leída por el candidato se almacena con Render.

<a id="保存renderレビュー抽出の対象境界を確認"></a>
## Conserva Render Revisión Verificar los límites de objeto de extracción

Después de la extración de los documentos de producción reservados, se especificó el resultado fuera de la revisión del mismo ZIP para asegurar que ambos convertidores devolveron SDK.UNRESOLVED_RESOURCE y no generan salida. El examen de Windows fue exitoso. No se confirma la distribución de los contratos de rechazo añadidos.

<a id="保存renderの抽出条件を適合資料へ反映"></a>
## Conserva las condiciones de extracción de Render en el material adecuado.

El diagnóstico de los casos en que la reedición del Render conservado no se especificó, el extracto original de Production y el rango de confirmación de la negativa de la salida se reflejaron en el proyecto de transición y la tabla de respuesta SDK. CI 46258573400 está en marcha en el momento de la grabación. No se ha añadido el SDK de ejecución sólo por cambios en los documentos.

<a id="保存renderのconverter移行手順を整備"></a>
## Descargar el proceso de conversión de Render.

En SDK README se han registrado los exámenes de CLI y las especificaciones existentes, desde la reserva de transición hasta la extracción de Production, la redistribución clara y la verificación del historial de candidatos. También se ha añadido la forma de identificar el ID de la historia de verificación del Render. No se ha hecho ninguna nueva implementación de la CLI por el cambio de documentos.

<a id="converterで保存renderの移行レビューを照合"></a>
## Converter para guardar el Render.

Cuando el Render de almacenamiento 5.4 está en la reserva de transición, ambos convertidores extraen el original de Production y confirman que los mismos diagnósticos, pasajes y ZIP antiguos y los identificadores de salida. Se rechazó la revisión y se mantuvieron los antiguos ZIP. El examen de Windows ha pasado. No se ha confirmado el caso de la distribución de separación.

<a id="保存renderの移行レビューでproduction原本を抽出"></a>
## Recuerda la transición de Render para extraer el original de Production

En el caso de que los Render de almacenamiento de 5.4 se conservan por la transferencia normal, ambos SDK han confirmado que devuelven el bit completo de los pases, diagnósticos, Producción anterior y ZIP anterior. Si el límite de extracción es menos de un byte que el documento original, se rechaza con SDK.RESOURCE_LIMIT. El examen de Windows ha pasado y no se ha confirmado la distribución aislada.

<a id="stft窓係数の隔離配布結果を反映"></a>
## Los resultados de la distribución de los factores de ventanas de STFT reflejan el resultado de la distribución de la

Los cuatro empleos de Ubuntu y macOS de CI 46258004416 pasaron, confirmando la vinculación de las ventanas y la contradición de los factores. La falta de entrada y la incompatibilidad de hash de Render de almacenamiento se diferenció como una prueba posterior de Windows. A continuación, el plan de transición de 5.4 se acercará a la ruta para devolver el documento original si se necesita una revisión de Render de almacenamiento.

<a id="保存renderのstft窓ハッシュ不一致を検証"></a>
## Verificar la incompatibilidad de la ventana de hash STFT de Render

Manteniendo el mismo activo de ventana y Manifest ligados, y sólo el hash de entrada de Render de almacenamiento se ha rechazado a los candidatos diferentes por ambos SDK en SDK.INVALID_MANIFEST. Se ha realizado el examen de Windows Audio Model. La distribución de la separación no se ha confirmado.

<a id="保存renderのstft窓入力欠落を検証"></a>
## Verificar la falta de entrada de la ventana STFT de Render

Los candidatos de OSTFP mantuvieron el activo de ventana de longitud correcta y la vinculación de producción, y confirmó que ambos SDK rechazaron las entradas eliminadas sólo de las ventanas de DataInputs de Render con SDK.INVALID_MANIFEST. Se ha realizado el examen de Windows Audio Model. La distribución y el procesamiento sonoro no se han confirmado.

<a id="stft素材窓のバイト形式と診断を仕様に追記"></a>
## STFT activo Añadir la forma de trabajo y el diagnóstico de la ventana a los detalles

Formato de factor y longitud, la vinculación explícita a la producción de propiedad, el hash necesario para la entrada de datos de Render de almacenamiento. Modificación de documentos basada en dos tipos de diagnósticos verificados en Windows. La distribución de la separación CI 46258004416 está en funcionamiento en el momento de la grabación. A continuación, el Render de almacenamiento con el activo de la ventana de máscara verifica independientemente la falta de entrada de datos.

<a id="候補stft窓係数の束縛と長さを両sdkで検証"></a>
## Verificar la longitud y la vinculación de los factores de ventanas STFT candidatos en ambos SDK

FFT 2 recibió a los candidatos con dos factores de float64le y la vinculación de las entradas de Render, y el activo de ventana rechazó a los candidatos sin solución y a los candidatos con un factor en una diagnosis separada. El examen de Windows Audio Model ha sido exitoso en ambos SDKs. No se ha confirmado la distribución y el procesamiento de sonido.

<a id="stftマスクの束縛条件を仕様に反映"></a>
## La mascarilla de STFT se refleja en las especificaciones.

En cuanto a la lectura de la máscara STFT del candidato OSTFP, se ha registrado que, si existen activos dentro de ZIP, también se requiere un vínculo explícito de los documentos de producción de propiedad. El cambio de documentos basado en la contradicción de los dos SDK del proyecto anterior. El caso normal anterior, el CI 46257672564 fue un éxito de ambos nativos de la OS, y la distribución aislada se está llevando a cabo en el momento de la grabación. A continuación, se corresponde con el número de bits y la vinculación exhaustiva de los activos del factor de ventana STFT.

<a id="候補stftマスクの明示束縛を検証"></a>
## Verificar el vínculo del candidato de la máscara STFT

Los candidatos que solo eliminaron el vínculo de la máscara de Production manteniendo los activos y el hash dentro de ZIP, ambos SDK rechazaron en SDK.UNRESOLVED_RESOURCE. El examen de Windows Audio Model ha sido aprobado. No se ha confirmado la distribución de los nuevos casos.

<a id="正常な候補audio-modelの原本保持を両sdkで照合"></a>
## El modelo de audio normal se mantiene en ambos SDKs.

Abrió el mismo candidato OSTFP en TypeScript y Python para comprobar la coherencia de los bajos del antiguo ZIP y el activo de máscara STFT claramente vinculado. El examen de Windows fue un éxito. El CI 46257331232 incluido en el anterior control de rechazo ha logrado todos los cuatro puestos de trabajo en ambos sistemas operativos. No se ha confirmado la distribución de la nueva contraseña normal.

<a id="audio-model読込の検証範囲を対応表に反映"></a>
## El modelo de audio muestra el alcance de verificación de la grabación en la tabla de respuesta.

Los casos de rechazo confirmados en ambos SDK del proyecto y candidato y la lectura normal del candidato de TypeScript se registraron en la tabla de respuesta SDK. CI 46257331232 ha logrado el examen de candidato nativo de ambos sistemas operativos, y la distribución aislada, incluida el examen adicional del modelo de audio, está en marcha en el momento de la grabación. A continuación, se verifica el resultado de la distribución y la descarga Python de forma normal del candidato se ajusta a la misma entrada.

<a id="audio-modelの旧入力を移行レビューで扱う条件を明記"></a>
## Explicar las condiciones para tratar las entradas antiguas de Audio Model en la revisión de transición

La contradicción entre las ventanas integradas y el ID de activo, el ID preparado y no resuelto se refleja en los documentos de compatibilidad sobre la política de tratar con el ZIP y los documentos de producción antiguos. El control de distribución de la separación confirmó que el control de distribución selecciona ambos test SDK sujetos. CI 46257331232 está en marcha en el momento de la grabación. Este cambio es sólo un documento.

<a id="候補ostfpのaudio-model読込を草案の診断と照合"></a>
## El modelo de audio de la OSTFP para el diagnóstico del proyecto.

Creó una confrontación que integró las versiones de Score y Production. La fusión de las ventanas integradas y la fusión de los activos ID, la fusión de los objetos preparados y no solucionados fueron rechazados por ambos SDK en el mismo diagnóstico que se propuso. Se ha realizado el examen de Windows Audio Model. La distribución y el procesamiento sonoro no se han confirmado.

<a id="audio-modelのスキーマ対照を両sdkの読込で確認"></a>
## Verificar el contraste de los esquemas de Audio Model con la descarga de ambos SDK

La incorporación de las ventanas STFT integradas y el ID del activo, y la incorporación de los planes de edición preparados y el ID no resolto, se añadió una prueba de regreso que ambos SDK rechazaron con la entrada de OSTFP del mismo proyecto. El examen de Windows Audio Model fue un éxito. La misma entrada, distribución de separación y el motor de procesamiento de la versión candidato de Reader no se ha confirmado esta vez.

<a id="audio-modelのeditplan状態の構造差分を対照"></a>
## Controla las diferencias estructurales en el estado de EditPlan en Audio Model

El esquema 5.4 estándar permitió la inclusión de los IDs preparados y no resueltos, y se añadió el examen de regreso que se rechaza con el ID local y público del candidato. Se ha verificado la forma normal de ready y unresolved con un ID no resolto. El examen de adecuación de los candidatos a Tipecritic de Windows fue exitoso. Python, distribución aislada y Audi Model no están disponibles.

<a id="stft窓参照の54と候補の構造差分を実測"></a>
## 5.4 de la ventana de referencia STFT y la diferencia estructural del candidato.

Se ha confirmado que la anotación de las ventanas integradas y el ID del activo se refiere en el esquema 5.4 fijo, y que el ID local y público de los candidatos 6.0 se rechaza. También ha pasado la ventana integrada del candidato (sin ID de activo) y el contraste normal de la ventana de activo. El examen de adecuación de los candidatos de TypeScript en Windows fue exitoso. Python, distribución y procesamiento real no se realizan esta vez.

<a id="固定54と60候補の構造差分を整理"></a>
## Diferencias estructurales entre los candidatos 5.4 y 6.0

JSON Pointer y el esquema candidato de los registros de transición se unieron y añadieron a los materiales del esquema las diferencias estructurales y el impacto en la transición de los seis sistemas. El examen local de la herencia del candidato y el examen de la adecuación del candidato de la parte de TypeScript han sido exitosos. Python y la distribución aislada no se vuelven a funcionar. A continuación, se verifica la entrada de Audio Model que requiere una revisión debido a los límites del candidato con contraste con la versión fija.

<a id="公開予定スキーマと現行規範資料の一致を再確認"></a>
## Reafirmando la conformidad de los datos y las normas actuales.

Generó el posicionamiento de candidato en 7616c36, confirmando la coherencia de los 16 bandos de archivos, compilación offline de 15 esquemas y el árbol de trabajo del material de regla de embalaje. Se ha añadido un procedimiento de renovación a la política pública. No se ha puesto en marcha ninguna URL pública. A continuación, se adaptará la clasificación de especificaciones y la relación de herencia del esquema público.

<a id="履歴退避と原本復元の隔離配布結果を記録"></a>
## Recuerda los resultados de la separación de la recuperación original y la eliminación de la historia.

Los cuatro trabajos de Ubuntu y macOS de CI 46256197194 han sido exitosos. Se distinguió en la tabla de respuesta entre la recuperación original de los candidatos de complementos arbitrarios y las proyecciones 5.4 del estado actual verificado en Windows. La verificación de los documentos y identificadores normales para la publicación oficial y la verificación de los contratos SDK restantes continúan.

<a id="退避済み補足文書が現在状態の54投影に出ないことを確認"></a>
## Asegúrese de que los documentos adicionales eliminados no están en la proyección 5.4 de su estado actual.

El candidato proyectó el estado actual a 5.4 y se comprometió con ambos SDK que los documentos de evasión y el ZIP original no estaban incluidos en la salida, y que los ID de historia excluidos regresaran al resultado. El examen de compatibilidad del esquema de diseño de Windows se completó con el código final 0. No se ha confirmado la distribución de la proyección adicional.

<a id="候補の履歴復元と現在状態の投影の扱いを明記"></a>
## Recuperar el historial de los candidatos y tratar la proyección de su estado actual.

La evasión explícita de los documentos complementarios arbitrarios permitió la conversión al candidato, la recuperación del ZIP anterior y la proyección 5.4 en el estado actual. Además de las pruebas de ambos SDK de Windows, la distribución aislada de Ubuntu ha superado el CI 46256197194. La distribución de macOS se realiza en el momento de la grabación. A continuación, se verifica directamente con ambos SDK que los miembros evacuados no se mezclan en la proyección de la situación actual.

<a id="任意補足文書の退避でパスの大文字小文字を検証"></a>
## Evitar los documentos complementarios arbitrarios para verificar las letras grandes y pequeñas del paso.

Tras pasar los pases de letras grandes y pequeñas diferentes a Manifest, ambos SDK añadieron un caso de retorno que se rechazaba con SDK.INVALID_ARGUMENT. El examen de conformidad con el esquema de diseño de Windows, incluido la transferencia de candidatos y la recuperación original en la designación totalmente coherente, se completó con el código final 0. La distribución de la IC, incluida la presente, no se ha confirmado.

<a id="任意補足文書の候補移行復元を手順化"></a>
## Recuperación y restauración de los documentos adicionales.

Conforme a los exámenes de conformidad existentes de Converter, se añadió a SDK README la conversión desde el plan de transición al candidato 6.0 hasta la restauración completa del original 5.4. El pasaporte, la salida no utilizada y el identificador de la recuperación. No se realizó ningún nuevo examen de ejecución por el cambio de documentos. El CI 46256197194, que incluye la devolución adicional de API, está en marcha en el momento de la grabación.

<a id="未対応の任意補足文書を候補の履歴から復元"></a>
## Recuperar los documentos adicionales independientes de la historia del candidato.

Los documentos complementarios no respaldados y independientes se eliminaron con especificaciones claras y se convirtieron en candidatos, los documentos no se activaron en los candidatos y los 5.4 ZIP originales coincidieron completamente en la recuperación del historial. El examen de compatibilidad del esquema de diseño de Windows se completó con el código final 0. No se confirmó el caso adicional de la distribución de IC aislada.

<a id="dsp補足文書のハッシュ検証が両osの隔離配布で通過"></a>
## La verificación de hash de los documentos complementarios de DSP pasa por la distribución aislada de ambos sistemas operativos

El CI 46255726775 de Ubuntu MacOS ha logrado todos los cuatro puestos de trabajo en el examen de candidato nativo y el examen de distribución aislada. El rechazo de Hash se confirmó con la adecuación de los candidatos a la distribución de la separación. Actualizamos el calendario y el estado de SDK. A continuación, se cumplen las condiciones necesarias para la elección de los candidatos en caso de que los documentos arbitrarios fuera de la respuesta sean evacuados en el historial y las condiciones necesarias para la elección clara.

<a id="dsp補足文書の隔離配布と製品非依存の検証範囲"></a>
## Distribución aislada de los documentos complementarios DSP y el rango de verificación de la no dependencia del producto

En CI 46255458309, la distribución aislada y los ensayos nativos de Ubuntu y macOS pasaron, confirmando el recorrido de los documentos complementarios en la versión distribuida. El CI 46255726775 que añadió el rechazo de hash pasó los ensayos nativos de ambos sistemas operativos, y la distribución aislada se está llevando a cabo en el momento de la grabación. La tabla de respuesta de SDK se compone con una composición que describe las pruebas obtenidas en el examen independiente.

<a id="補足文書の対応範囲を適合台帳から参照可能にした"></a>
## Se puede consultar el contenido de los documentos adicionales de la lista correspondiente.

Enlace de la clasificación del Manifest a la propuesta de normas de los documentos complementarios arbitrarios y refleja en la tabla de respuesta las pruebas de ambos SDK sobre el mantenimiento de los documentos complementarios DSP y la desacuerda de hash. En el registro de conformidad se comprobaron 19 categorías y 89 archivos fiables. No hay SDK adicional. CI 46255726775 fue un éxito de Ubuntu nativo, y los otros tres puestos de trabajo se están llevando a cabo en el momento de la grabación.

<a id="dsp補足文書の適合条件を規範草案へ反映"></a>
## El documento de conformidad de los documentos complementarios de DSP se refleja en el proyecto de normas

Antes de que el candidato Reader interprete este artículo como JSON, añadió que el trabajo completo que se despliegue coincidía con el SHA-256 de Manifest. En la tabla de proyección inversa se identificaron las familias y las versiones de los documentos complementarios arbitrarios actuales. Con los cambios en los documentos que se basan en la prueba de Windows del proyecto anterior, no se realizó un nuevo examen de ejecución.

<a id="dsp補足文書の完全バイト照合に拒否ケースを追加"></a>
## Añadir un caso de rechazo a la completa fila de bit del documento complementario DSP

Sólo añadió la modificación a JSON de los documentos complementarios y añadió las entradas que mantienen el antiguo SHA-256 del Manifest. La declaración estructuralmente válida también confirmó que ambos SDK devolverán SDK.INVALID_MANIFEST en el examen de adecuación para Windows. Los anteriores test de viaje fueron exitosos en los empleos nativos de Ubuntu y macOS de CI 46255458309 y los empleos distribuidos de Ubuntu, y los empleos distribuidos de macOS se están llevando a cabo en el momento de la grabación. No se confirmó el resultado de la distribución de los casos adicionales de rechazo.

<a id="任意のdsp補足文書の逆投影を両sdkで照合"></a>
## Conexión de los documentos complementarios de cualquier DSP con ambos SDK

Figura 5.4 caso 04, después de la edición del candidato, después de la proyección de 5.4, también confirmó Python que la declaración Manifest del documento adicional coincide con el bit completo. El SHA-256 de ZIP proyectado es compatible con TypeScript. El examen completo de la adecuación para Windows se completó con el código final 0. No se ha confirmado ningún caso adicional en la distribución de ICI.

<a id="候補ostfpから54への投影条件を役割別に記録"></a>
## Los candidatos registraron las condiciones de proyección de OSTFP a 5.4 en función de los papeles.

El protocolo de la implementación de la proyección reversa de TypeScript y Python, los exámenes de adecuación para candidatos y los contratos de transición, y añadió las versiones de salida y excepciones de cada documento en el capítulo de escritura posterior. Render de almacenamiento, Sesión preparada, devolución separada de pruebas y historias no incluidas en la salida anterior. Sólo en el caso de los cambios no se realizó el examen. A continuación, la conservación completa del trabajo de los documentos complementarios arbitrarios será considerada como el punto de verificación del viaje de candidato.

<a id="候補スキーマの識別子と文書版を対応付け"></a>
## Identificar el esquema de candidatos y la versión de documentos.

En este artículo de conformidad y gestión de versiones, se añadió una tabla de respuestas sobre la forma en que se compone el URI candidato y las funciones de core,OSTFP y seis documentos de co-emballado. Generó la configuración pública de las versiones candidatos localmente, identificando los archivos de 16 registros y confirmar la compilación offline de los esquemas 15. No hay diferencia en la implementación de SDK. 5.4 Se puede ver en el texto de la obra.

<a id="配布監査の記録を再照合"></a>
## Revisa el registro de la distribución.

Se conectan los resultados de distribución aislada de Windows con el comité ecbe0fe y se reafirman los hashes de los logos de sesión npm, wheel y CLI. Ubuntu y macOS han logrado la verificación y la descarga de los resultados con CI 46254744555, y han confirmado el SHA-256 de los resultados y ZIP con API público. No se puede obtener ZIP desde la URL de descarga, por lo que no se ha confirmado la conexión de bajas fuera de CI. A continuación, veremos el identificador del esquema de candidatos y la respuesta a este texto de normas.

<a id="有限visit時間比較の仕様判断を記録"></a>
## Los datos de la comparación del tiempo de visado limitados

Los límites de la línea horaria, la línea de visita, la línea de sección y la duración de los resultados del plan se reflejaron en el registro de decisiones de 6.0. Los cambios que describen el comportamiento confirmado en el npm y la rueda aislada de Windows no cambian el tiempo de ejecución de SDK. En el comité de modificación 80073b9 GitHub Actions 46254744555, los exámenes nativos y los trabajos de distribución aislada de Ubuntu y macOS han logrado su éxito. No se realizó la reconversión independiente de los resultados de la subida. Para el lanzamiento oficial, se seguirá verificando la respuesta de los identificadores del esquema candidato y el registro de adecuación.

<a id="配布ciの候補score時間比較を修正"></a>
## Cambiar el tiempo de comparación de los resultados del candidato de la distribución de CI

Repetió el fracaso de la distribución de IC aislada de Ubuntu y macOS en la revisión de Windows con esquema. El proyecto de esquema revisado para aceptar las expectativas de rechazo de 6.0.0 que se quedaron en la revisión y añadió rechazo de 6.1.0 no respaldado. En Windows, la revisión completa del esquema de diseño que utiliza TypeScript y Python se ha completado con el código final 0. A continuación, veremos los resultados de la distribución de Ubuntu y macOS de los comités de modificación.

<a id="有限visit時間比較の隔離配布監査"></a>
## Examinar el tiempo de la distribución de visado limitado

En Windows x64 se construyó ecbe0fe en el paquete npm y Python wheel y se instaló en un nuevo punto de separación. sdk-distribution-kj8I4w se completó con el código final 0 y se confirmó el descuento de duration, la sección inversa, el descuento de Visit previo, el rechazo fuera del alcance de ambos extremos y la comparación de los diez pasos estrictos de la entrada de distribución real. No se ha confirmado la actualización de los cambios en el sistema. A continuación, se cumplen los elementos de verificación necesarios para determinar el lanzamiento de las especificaciones del candidato y las pruebas CI actuales.

<a id="有限visit時間比較の先行visitオフセット"></a>
## Visión limitada Comparar horarios de visita previo

480 Tick se colocó el Visit anterior detrás de la serie y se comprobó que se solucionó el rango de Visit posterior de acuerdo con la orden de reproducción establecida en el ordinario. En la fuente de Windows construida TypeScript y Python, se confirmó la comparación entre 720 y 1440 y el rechazo del inicio y del final. Se ha actualizado el proceso de separación. No se confirmó el resultado de la separación.

<a id="並べ替えた有限visitの区間をまたぐ時間比較"></a>
## Comparar el tiempo en la zona de Visit limitado.

Creó Visit para avanzar de la Sección posterior a la Sección anterior y comprobó el tiempo estricto en un rango parcial que transcurre los límites de los diferentes ritmos. Se ha confirmado que las fuentes de salida y Python construidas en Windows aceptan 0.60 segundos y rechazan 0.59999999999999 segundos. Se añade la misma contradición a la revisión de distribución aislada. Los resultados de la separación no se han confirmado. En el caso de que la longitud del Visit se añade a los anteriores offset.

<a id="有限visitの厳密時間比較でscoreのduration省略に対応"></a>
## La duración de los resultados se compara con la duración de los resultados.

Las API de comparación explícita utilizan el rango de fuentes de Visit limitado en el momento de la ignorancia. Creó TypeScript en Windows y comprobó las declaraciones de 0.96 segundos en ambos SDK, un poco corto límite superior, explícito null y menos de fin Visit. Se añade un caso de descuento a la revisión de la distribución de separación. Los resultados de la distribución no están confirmados. A continuación, se comparan las zonas de fuentes variadas.

<a id="sdkの製品非依存方針を現行資料に反映"></a>
## La política de no dependencia de los productos de SDK se refleja en los documentos actuales

Eliminó de los planes de desarrollo y el registro de estado los objetivos integrados y los elementos de prueba de los productos, y se dirigía a la interoperabilidad de los anfitriones independientes y las herramientas. La adición de la columna sonora, la división de notas y el cambio de velocidad se han dejado como operaciones comunes, y las explicaciones y los nombres de prueba se han agregado a los nombres de operaciones. Buscamos los contratos de implementación y de publicación existentes y confirmamos que los adaptadores API dedicados a los productos eliminados no quedan en la ruta actual. Los registros de progreso pasados y los datos fiables 5.4 se tratan como historias. No hay cambios en el momento de la ejecución. A continuación, comparar el límite horario de Limited Visit para comprobar el tratamiento de los campos arbitrarios de los candidatos.

<a id="候補60の有限visitに厳密十進時間比較を適用"></a>
## Aplicar una comparación dura de diez horas para el candidato 6.0 LimitVisit

Las API de comparación horaria clara, además de las normas tradicionales 5.4 y el proyecto, aceptan el resultado del candidato 6.0.0. Se reconstruyó el TypeScript en Windows y se confirmó que los candidatos 960 Tick y 62.5 BPM sólo aceptaron 0.96 segundos, y los dos SDK rechazaron 0.9599999999999. Añadir la misma contradición a la revisión de distribución de aislamiento. El nombre de las especificaciones, el formato de almacenamiento y las reglas de cable de la oferta existentes no cambian. Unificó la base de decisión de la publicación oficial en la prueba de conformidad de la no dependencia del producto.

<a id="visit再生前提の照会に有効な演奏ロールを追加"></a>
## Añadir roles de juego válidos a la lista de prescripciones de reproducción de Visit

En TypeScript y Python, Visit Part, PlayingRole de Source Tick y Track se resuelven en el orden de los valores estándar y devuelven los valores y orígenes. Utilizando la misma verificación de reemplazo de parte que el mapa de ruta, la puerta de nota fija permanece la misma. 5.4 El cambio de rol en OSTFP, candidato y proyección inversa, el rol del mismo horario de fuente de la otra Visit, y el valor estándar de Track de la mitad de apertura. En Windows, los escríptos correspondientes a candidatos, el edificio de TipoScript y el modelo de audio han logrado la recuperación. Los resultados de la distribución de ICI no se confirman.

<a id="ostfp移行前後でvisitの再生前提を照合"></a>
## El OSTFP cumple con las condiciones de recuperación de Visit antes de la transición

5.4 original, 6.0 candidatos y 5.4 reversa proyectadas, confirmó la premisa de que la nota de la parte fija se pronunció en 320 Tick y se terminó en 480 Tick en el final Visit. La siguiente parte abierta exige la realización externa y no devuelve la puerta de notas fija. En el guión de compatibilidad de Windows, los dos tipos de Python y TypeScript han pasado. La fuente de salida es de antelación y no se realiza el rendering sonido.

<a id="ostfp往復で有限visit共有素材productionのscore-pinを照合"></a>
## OSTFP viaja con el pin de puntuación de los activos compartidos y de la producción.

Los resultados con LimitVisit y la sustitución de roles claros se han verificado en OSTFP con activos compartidos por Production, Expression, Core y Expression. 5.4 Proyecto y candidato de OSTFP a 5.4 y se unió con el hash de puntuación de la ruta, parte de los activos y producción. El 5.4 ZIP original se recuperó de la historia con un bit completo, y el paquete de proyección SHA-256 coincidió con ambos SDKs. El guión de compatibilidad de Windows es un éxito. No se confirmó el caso adicional de la distribución de IC aislada.

<a id="候補core移行で有限visitのpartを完全バイト保持"></a>
## Candidato Core traspaso con el número limitado de Visit para mantener el trabajo completo parte

El resultado de 5.4 se presentó a los candidatos 6.0 y 5.4 proyectados. Describe los Visit en la recta ordenada, incluyendo el cambio de dirección y la línea de vuelo de la misma pista. Se ha confirmado la aceptación de los esquemas candidatos en Windows, la coherencia de los bajos candidatos de TypeScript y Python, la coherencia de las rutas de ambos SDK y la total coherencia de las proyecciones de 5.4 y los bajos anteriores. La ejecución es la ruta SDK de la fuente del guión correspondiente al candidato. Los casos adicionales se realizan también en la distribución CI. A continuación, se cumplen las mismas condiciones en los candidatos OSTFP con activos y Production.

<a id="有限performance-planの隔離validatorを3環境で確認"></a>
## Examinar el Validator en 3 ambientes de izolación del Plan de Performance Limitado

En la limpia 7bb5583 de Windows Audit sdk-distribution-L2cwBh y la distribución de Ubuntu macOS de CI 46252021493, las entradas registradas npm-wheel devuelven los planes de 5.4 unidad de puntuación y OSTFP candidato con el mismo valor, rechazando los planes faltados. Descargar dos resultados CI y revertir el SHA-256 de ZIP distribuido, los comités de ejecución, los archivos de paquete interno y los logos de éxito CLI. El control de Windows no tiene entradas de esquema. A continuación, examinamos el alcance de la realización y referencia del plan en la transición entre las generaciones.

<a id="隔離npmwheelの有限計画validator試験を追加"></a>
## El programa limitado de npm y la rueda de izolación se añade el examen Validator

En la revisión distribuida de CLI, se cumplan las expectativas fixas de un plan limitado para el 5.4 unidad de puntuación y el 6.0 candidato OSTFP, y se examina el diagnóstico JSON y el código final de un plan no existente. Planificar y fijar las entradas y utilizar las entradas de ejecución registradas de la rueda npm. JS y el análisis de diferencias. Los resultados de la evaluación de la distribución de la separación se registrarán la próxima vez.

<a id="有限performance-planのvalidator-cliを追加"></a>
## Añadir el Validator CLI al Plan de Performances Limitado

Añade el CLI --performance-plan PLAN_ID a TypeScript y Python. Reutilizar la identificación de la versión existente y la verificación de los planes de Score-OSTFP, y devolver el diagnóstico JSON en caso de éxito. En Windows, los candidatos únicos y los candidatos OSTFP se examinaron en ambos CLI y todas las fuentes son coherentes, y el plan de ausencia terminó con todas las combinaciones 1 SDK.INVALID_STRUCTURE confirmado. El mismo candidato añadió el caso de éxito de la OSTFP al candidato CI. La ruta normal de Validator permanece existente.

<a id="準備済みセッションの再束縛でvisit-part変更を拒否"></a>
## Reactivar las sesiones y rechazar la modificación de Visit Part.

En TypeScript y Python, añade las zonas para comparar el modo de realización estándar con la declaración de parte de Visit. El candidato que haya cambiado el Open a Silent en un estado de tiempo de juego se rechaza y solo el candidato que haya cambiado el nombre del plan puede ser aceptado. Verificar el caso de rechazo de entrada común con la construcción de TipoScript en Windows, el caso de rechazo y aceptación de Python. El candidato también añadió el cambio del partido. El formato de almacenamiento existente no cambia.

<a id="typescriptpythonの有限経路でtrack-partを検証"></a>
## Convertir el Track Part en la ruta limitada de TypeScript y Python.

Una API de ruta de un solo puntuación y OSTFP verificado, que examina y proyecta la forma en que se realiza el Visit Part, el rol del mismo Track y los puntos de reemplazo que cruzan con las zonas de fuente. Mantener la secuencia de abandono y el aire, y rechazar la reproducción del rol de juego de los rastreos relacionados. Compilado TypeScript en Windows, se confirmó que la salida de parte del mismo candidato coincide con Python y que ambos rechazaron la sustitución fuera de la zona. Se ha añadido la conexión CI común con C++. La renovación es otro proyecto.

<a id="typescriptpythonの検証済みostfpから有限計画を取得"></a>
## Obtener un plan limitado de OSTFP certificado en TypeScript y Python

Se añadió un método de lectura del plan limitado a los resultados de los test OSTFP existentes. Utilice el mismo procesamiento de una sola ruta para obtener el espacio sin editar o crear sesiones de los resultados verificados y títulos. En Windows, la conexión entre el edificio de TypeScript y las sesiones de OSTFP individuales y candidatos de ambos idiomas ha logrado. Añade la misma comparación a los candidatos. La prueba del significado es el siguiente proyecto.

<a id="typescriptpythonで単体scoreの有限経路を取得"></a>
## Con TypeScript y Python se puede obtener una ruta limitada de un solo Score.

Obtuvo el plan de un solo core con ID y añadió una API pública que regresa la forma de realización estándar, la ubicación de inicio de Visit y las zonas enteras. Compartió la verificación de sesiones y el procesamiento interregional, manteniendo las entradas de sesiones existentes y los ancares. Compilar TypeScript en Windows y comprobar la coherencia entre la proyección única y la proyección de sesiones de ambos idiomas para el mismo candidato. El examen de ciclo de vida de Python también ha sido exitoso. La verificación de las partes y la entrada directa de la OSTFP son los siguientes proyectos.

<a id="rustのostfp読み取りから有限計画を直接参照"></a>
## Ver el plan limitado directamente desde la lectura de Rust OSTFP

No copió los bajos de puntuación de la OSTFP verificada y añadió una entrada para obtener el plan, la zona y la parte. Compatible con la versión Score de Manifest y proyectado con el mismo procesamiento que las API de Score únicas. Añade una contradición que solo puede reemplazar el mismo playingRole una vez entre las dos zonas de la recta. En Windows Rust 1.85.1 se han logrado 19 candidaturas habituales y 1 candidato común. El anterior CI 46250741858 de Ubuntu y macOS también ha sido un éxito.

<a id="rustのvisitロール照合で重複と重複区間を拒否"></a>
## Rust rechaza la repetición y la repetición de las zonas en el rol Visit.

Fixa 5.4 COMPLETE_MANUAL de acuerdo con la regla de no reproducción del juego de la misma pista, comenzar el papel de la pista relacionada para verificar en orden de Tick y rechazar la repetición de ID. En lugar de revisar todas las direcciones por visita, reutilizar los índices en la unidad de seguimiento para encontrar el rango que cruza con la zona de fuente. Si la misma dirección se cruza con varias zonas de fuente, los puntos de reemplazo son tratados como uno. En Windows Rust 1.85.1 se han realizado 19 interoperativos habituales y 1 interoperativo candidato.

<a id="共通候補ostfpでrustのvisit-part投影を照合"></a>
## El candidato común de Rust se presenta en OSTFP con una proyección de Visit Part

A los OSTFP comunes generados por TypeScript, se añadió Visit que sustituye el playingRole del mismo Track y Visit con un espacio de reemplazo sin cruzar la frontera de fin y comienzo de la dirección. Rust devolve la forma de realización y el rol y la sustitución en orden ordinario, y las rutas interregionales continúan coincidiendo con la sesión preparada. Windows Rust 1.85.1 tiene 19 usos habituales y 1 interoperable. El nuevo caso de entrada común del lado C++ está esperando por CI.

<a id="rustの単体score経路でvisit-partとロール置換を検査"></a>
## Examinar la parte de visita y el cambio de rol en el recorrido de Rust de un solo resultado.

El modo de realización de la pista, los roles arbitrarios, el abandono de los lugares de reemplazo y la línea de vuelo de vuelta. Verificar la intersección entre el juego de juego válido del mismo track y la zona de fuente semi-abierta, y rechazar los cambios no resueltos de tracción/concurso y los intercambios fuera de la zona. En el caso actual de la distribución fija 5.4 no se encontró un plan limitado, por lo que se creó una entrada de contraste en formato 5.4. Windows Rust 1.85.1 generalmente cuenta con 19 interoperativos y 1 interoperativo candidato. La reproducción y el procesamiento sonora no están sujetos.

<a id="rustで単体scoreの有限performance-planを取得"></a>
## Obtener un plan de rendimiento limitado de un solo puntuación en Rust

Se ha añadido un API de lectura dedicado que especifica el ID del plan para obtener la forma de realización estándar, la orden de visita y la posición de inicio y la longitud entre todas las zonas. Utilice la misma verificación de zona que la sesión preparada para mantener las API existentes. En Windows Rust 1.85.1, 18 usos normales y 1 adicional que coinciden plenamente con el plan y la ruta de sesión de los resultados extraídos de los candidatos OSTFP generados por TypeScript. La configuración y la regeneración están fuera de los objetivos. A continuación, se adhiere a la rango de adecuación de las entradas 5.4.

<a id="githubの候補配布成果物を取得して再検証"></a>
## Obtener los resultados de la distribución de candidatos de GitHub y revisar

Se han obtenido resultados de Ubuntu y macOS de CI 46249954906. De acuerdo con el ZIP SHA-256 de la API de GitHub, las rutas npm, los esquemas candidatos, los documentos estándar, los registros de auditoría y las entradas de prueba de viaje pasaron a la verificación. Ambos auditores comienzan y terminan para cumplir con el árbol de trabajo limpio 20c7de8. Añadió los ejemplos de uso entre todas las zonas de Visit a la referencia API, y luego reconstruyó el TypeScript en Windows, verificó la salida de la misma zona con Python. La primera verificación local falleció utilizando el antiguo dist. Las áreas de emisión oficial y no atendidas permanecerán.

<a id="ci成果物を期待するソースコミットに照合"></a>
## Encuentra los resultados que espera el equipo.

Se añade --source-commit a la prueba de resultados. En CI, el comienzo y el final de la auditoría son claros y se verifica si ambos comités coinciden con los comités de ejecución. En los resultados de la revisión local de Windows, aceptó los comités registrados, rechazó los comités separados y confirmó que las conexiones existentes --scope también pasaron. El anterior CI 46249954906 está en curso en el momento de la confirmación, y no se ha realizado ningún control de descarga de los resultados remotos.

<a id="配布ciの候補証拠を再検証可能な形で保存"></a>
## Conservar las pruebas de candidato de la distribución de CI en una forma revertible

Se añadió 14 días de resultados de ejecución a cada trabajo de distribución de OS exitoso. Los objetos incluyen el examen de izolación npm, la rueda, el catálogo, el proyecto y el esquema de candidatos, el registro de auditoría y las entradas del examen de viaje fijo. La instalación y el cache están fuera de los objetivos. Solo se extrae el mismo conjunto de resultados de auditoría limpias de Windows y se confirma que el certificador con SDK es un éxito. Las conexiones de nuevo después de subir y descargar en GitHub se verán en el CI siguiente.

<a id="クリーンなwindows候補配布の全監査を完了"></a>
## Completa toda la revisión de la distribución de candidatos Windows limpios

En Windows x64 se registró el principio y final de e225cdf con Node 24.19.0, Python 3.13.9, TypeScript 5.9.3 y setuptools 77.0.3 sdk-distribution-wlL0vm se ha identificado con el npm y la rueda, log de adecuación del candidato, esquema público de 15 candidatos, catálogo de reproducción, reentrega y recogida de almacenamiento. El controlador de los resultados se ha vuelto a funcionar con SDK. El anterior CI 46249293989 fue un éxito de cuatro puestos de trabajo en la candidatura y distribución de Ubuntu y macOS. Las áreas de emisión oficial y no verificadas permanecen.

<a id="候補配布の生成元照合を仕様資料に反映"></a>
## El resultado de la presentación de los candidatos se refleja en los datos.

El registro original de la producción del candidato, la revisión de los resultados de la historia y la revisión de los resultados de la publicación se incluyeron en el catálogo de distribución. En la lista de datos, se han registrado 89 registros. El CI 46249293989 está en funcionamiento en el momento de la confirmación. A continuación, en el árbol de trabajo limpio después de la actualización del documento, ejecutar una auditoría de distribución aislada de Windows, incluyendo el esquema candidato.

<a id="配布候補の規範資料を生成元のチェックアウトと照合"></a>
## La distribución de los datos normales de los candidatos con el control de la generación.

Compara los datos normales recogidos en la revisión de distribución del candidato con el archivo de origen generador después de la normalización de la modificación. Los resultados de la experiencia tradicional mantendrán la conformidad con el catálogo de paquetes. Se ha confirmado que si se aceptan las posiciones normales de los candidatos en local y se modifica el material estándar para actualizar el hash del catálogo, el productor se rechaza. Esta diferencia se añade al examen de distribución de candidatos. La identificación real y la identificación oficial son diferentes.

<a id="公開候補の再生成と目録外ファイル拒否をciに組み込み"></a>
## Reproducir el candidato público y incluir el rechazo de archivos fuera de la lista en CI

Creó el posicionamiento público de los candidatos en dos directorios de salida independientes y confirmó la coherencia de 22 bajetas de archivos de catálogo y registro, y la compilación offline de 15 esquemas. Se confirmó el rechazo de los archivos adicionales en cuatro puntos de los candidatos, la herencia, los documentos normales y las rutas y se incorporó la misma controversia en la revisión de distribución. El catálogo v2 utiliza el examen colectivo entero, y el catálogo antiguo mantiene el examen tradicional. Los resultados de la implementación de los casos adicionales en la distribución de CI no se confirmaron.

<a id="公開候補スキーマ配置の未収録ファイルを拒否"></a>
## Se rechaza el registro de archivos no registrados en el esquema público del candidato.

Reproducido en local los candidatos públicos de la lista v2, compilado 15 esquemas en línea, fija 5.4 documentos 89 y 19 series de referencias revisados en el registro. El verificador, además de los materiales normales, se ajusta a la recopilación de archivos reales de las rutas de configuración, esquemas candidatos y esquemas heredados. Se ha confirmado que aceptó la configuración normal y se negó a agregar archivos no registrados a cada lugar de la ruta, candidato y herencia. Se mantendrá la identificación oficial y la entrega.

<a id="隔離配布sdkで分散セッションの再配送と監査ログを確認"></a>
## Redistribución y revisión de las sesiones distribuidas con SDK de distribución aislada.

CI 46248605108 ha superado todas las auditorias de distribución y los trabajos candidatos de Ubuntu y macOS. El procedimiento de auditoría de distribución, incluido el examen de reentrega y la conexión de los registros independientes, se describió en la política pública. Además de la audiencia local de Windows sdk-distribution-IlcXsk, el edificio de TypeScript 5.9.3, la ejecución de npm y la rueda aislada, los logs de redistribución y los identificadores de distribución han logrado. En esta ejecución, no se utilizan las entradas de esquema y no se le atribuyen a un único comité limpio debido a que hay actualizaciones de documentos en el auditoría. No incluye las pruebas de redes reales ni de tiempo sincronizado. A continuación, la reproductividad en el entorno objeto de distribución y las condiciones restantes del esquema público.

<a id="分散セッションの再配送結果を配布監査ログに束縛"></a>
## La redistribución de los resultados de la sesión está vinculada al registro de auditoría de distribución.

La revisión de SDK aislada emitirá los resultados de la reentrega en un log JSON independiente, y el verificador de los resultados confirmará la conformidad con el contenido de la longitud, SHA-256 y el informe de revisión. Los informes antiguos se tratan de los métodos de prueba tradicionales. Se confirmó la aceptación de los logos antiguos y normales con los resultados sintéticos locales, la no conformidad de los informes, la modificación de los logos y la falta de información de identificación. El control total de la distribución aislada se rastreará por CI.

<a id="分散セッションの順序逆転と再配送を照合"></a>
## Reparación de la sesión de distribución y reentrega.

Entregue la parada antes de comenzar con un host de prueba independiente y asegúrese de que Python se niega sin guardar el estado. Después de aceptar el comienzo y la interrupción en orden, TypeScript reinicia el mismo SQLite y concluye que no hay más modificaciones con el ancar del reloj, el original del evento y la reenviada del comienzo retrasado. Node 24.19.0 de Windows, el edificio de TipoScript existente y los escríptos de auditoría con la fuente de Python han logrado. Las redes reales y el reloj de sincronización están fuera del examen. El mismo examen en la distribución de aislamiento está esperando por CI.

<a id="分散セッションの候補適合証拠を台帳に登録"></a>
## El registro de las pruebas para la sesión distribuida.

En los registros existentes de historias fiestas 0.7 y SQLite, se añadió la conexión de cuatro idiomas de la ruta Sección inversa, el rechazo de la reconciliación que cambió el rango posterior, y el punto de verificación del final, repetición y reproducción de Rust. Se ha realizado node tools/check_conformance_inventory.mjs y se han verificado las referencias de 19 series y 89 materiales fiables. Este test no se realiza con SDK. El espacio de nombre público y la unión de versiones siguen siendo candidatos, y hay evidencias de ejecución de la restauración a través de las fronteras de reloj y entrega en los anfitriones independientes.

<a id="後続区間の変更を拒否する再束縛契約を記録"></a>
## Se rechaza el contrato de reincorporación para cambiar las zonas posteriores.

En CI 46247998990 el puesto de candidato de Ubuntu y macOS, TypeScript y Python rechazaron la transferencia de 1 Tick sólo entre las zonas posteriores. Verificar el código y reflejar en la tabla de respuesta que la transición del proyecto al candidato y la conservación y la combinación de los candidatos producidos pasan por la misma comparación. Esta vez no hay cambios en el código. A continuación, se examinarán los requisitos de apertura de candidatos a excepción de los caminos limitados de la sesión.

<a id="逆順section経路を固定期待値で照合"></a>
## El recorrido de la Sección se realiza con una expectativa fija.

CI 46247897903 confirmó el éxito del trabajo candidato de Ubuntu y macOS. Para la misma entrada, todos los intervalos de TypeScript, Python y C++ coincidieron, y Rust también cumplió las expectativas fixas de inicio Tick y longitud. También se añadió la misma expectativa fija en las comparaciones de tres idiomas para detectar los mismos errores en todas las implementaciones. La prueba de reinicio de CI 46247998990 que solo moverá las zonas posteriores está en curso en el momento de la confirmación. Examinó la diferencia y el estado de JSON.

<a id="visitの後続区間だけを移動した候補の再束縛を拒否"></a>
## Se rechaza la reencarnación de los candidatos que se mudaron sólo a las zonas posteriores de la visita.

El CI 46247748415 confirmó la coherencia entre todas las áreas de TipScript, Python y C++ en el puesto de candidatura de Ubuntu y MacOS. Los exámenes adicionales mantendrán el Tick de la fuente anterior, cada Visit comienza Tick, y los jugadores se mueven solo 1 Tick en la posición de la fuente entre las zonas posteriores. TipoScript y Python vuelven SDK.UNSUPPORTED_FORMAT cuando se conecta. Se ha comprobado la diferencia. No se confirmó el resultado final de la CI entre los casos adicionales y Rust.

<a id="rustで準備済みvisitの全区間を取得"></a>
## En Rust está listo para obtener todas las zonas de Visit.

Creó una API adicional para obtener todas las zonas en el camino preparado del candidato OSTFP. Mantener el tipo de ruta existente y las API, la verificación se ha compartido. En la entrada de prueba común de la sección inversa, se combina con el Tick de comienzo y rendimiento de tres zonas. Se ha probado la diferencia, y Rust está esperando.

<a id="有限visitの全区間をセッション検証から取得"></a>
## Obtener todas las zonas de Visit limitado de la sesión de verificación.

A los resultados de verificación de TypeScript y Python se añadió la longitud y el comienzo de Tick entre todas las zonas. El candidato no sólo requiere la posición del primer lugar, sino que también el mismo conjunto de zonas. Mantener el anchor y los formatos Wire existentes. Añade a CI la conexión interregional completa con C++ con la entrada común de la sección inversa. Se ha hecho un examen de la estructura y se espera que la acción se realice. A continuación, la proyección de toda la zona de Rust.

<a id="有限visitのtimeline終端対照がubuntumacosで通過"></a>
## El límite de tiempo de Visit pasa con Ubuntu y MacOS

En el CI 46247527801 de 16971e1, los testes de API publicos de TypeScript y Python coincidieron con 1 Tick y superaron el éxito de los pasos que incluyeron la comparación final de los testes de Rust y el exceso de la duración total del juego. En el momento de la confirmación, se realizan todos los candidatos C++ y las auditorias de distribución. El siguiente proyecto combina las proyecciones interregionales de varias secciones entre lenguas.

<a id="有限visitの候補ciに固定54資料の展開を追加"></a>
## Añade la implantación de los documentos fiables 5.4 a los candidatos de Limited Visit CI

En el puesto de trabajo del candidato de Ubuntu y macOS de CI 46247346906, el proceso de prueba final se ha fracasado. En el log de Ubuntu, la versión fija 5.4 10-generative-portable-project.ostfp que utilizan los ensayos de sesiones públicas no se ha desarrollado y no ha llegado a la base de prueba. Se modificó para que el candidato de CI ejecutara el bootstrap_baseline.py existente y luego se examinara. La diferencia se ha comprobado. Después de la modificación, veremos los resultados de la ejecución de TypeScript, Python y Rust en CI.

<a id="有限visitの境界規則を移行草案に明記"></a>
## El límite limitado de los límites de visitas se establece en el proyecto de transición.

El candidato SDK trató el intervalo medio abierto, la coherencia del final, el abandono del final de la declaración y la línea de referencia Sección se describió en el proyecto de transición. El caso de contraste de Rust añadió una clara null de duration, y la excedente del jugador general declaró que la entrada no es escondida en la excedente del final de Timeline. La diferencia se ha comprobado. El CI 46247346906 está en curso en el momento de la confirmación, y este caso de Rust está esperando para la siguiente CI.

<a id="timeline終端の公開api試験を候補ciで実行する設定を追加"></a>
## Añade la configuración para llevar a cabo el examen API público de final de Timeline con CI candidato

En el puesto de candidatura de Ubuntu y macOS de CI 46247008673 se logró la entrada común de la sección Visit. El test de TypeScript y Python, que añadió la contraseña final, no estaba incluido en el nombre del test elegido por las revisiones de distribución habituales, por lo que se agregó un procedimiento de ejecución al candidato CI. El procedimiento selecciona la prueba correspondiente para las sesiones API públicas de cada lenguaje. Verificar la diferencia y el estado de JSON. Los resultados de la nueva etapa están esperando.

<a id="有限visitのtimeline終端対照を追加"></a>
## Añade la contraseña final de Timeline de Limited Visit

Crear sesión pública de TypeScript y Python API para probar SDK.INVALID_STRUCTURE en caso de recepción y 1 Tick superior si coincide con el terminal 3840. La sesión de Rust también coincide con la ruta Sección existente que coincide con el final 30 y el rango directo de 1 Tick. C++ tiene un caso de CI equivalente existente. Confirmando la diferencia y la diferencia de JS. La implementación está esperando.

<a id="有限visitのソース終端を4言語で統一"></a>
## Unificación de los terminales de fuente de LimitVisit en cuatro idiomas

En CI 46246922749, el trabajo de candidato de Ubuntu y macOS fue exitoso y confirmó la posición de inicio de Visit en tres idiomas. Esta vez, de acuerdo con la prueba existente de C++, se rechaza la solución entre las zonas de fuente que transcurren el terminal de Timeline en TypeScript, Python y Rust. El intervalo medio abierto que coincide con el final es aceptable, y no se espera un final adicional cuando la duración es perdida. La prueba se realiza y la verificación se espera. La siguiente es la coincidencia final y el examen de contraste común de 1 Tick.

<a id="逆順のvisitとsectionを共通適合入力に追加"></a>
## Añadir visitas y secciones de recta a la entrada de conformidad común.

CI 46246788664 confirmó el éxito del puesto de trabajo candidato de Ubuntu y macOS. Incluye la línea de vuelo, el abandono y la modificación del diagnóstico estructural de C++. En la siguiente entrada común, la lista de Visit se dividió en una orden reversal y la anterior se dividió en dos secciones de la serie de tiempo reversal. Mantener el Tick 480 y el siguiente Tick 480 de inicio de juego para detectar las implementaciones que interfieren entre la serie de secuencias y la serie de tiempo de fuentes. Executar el análisis de la diferencia. La actualización de la entrada se espera.

<a id="有限visitの開始位置を3言語でci照合"></a>
## La ubicación inicial de Visit limitada se encuentra en 3 idiomas.

El proyecto y el candidato de la misma ruta de juego OSTFP utilizan la verificación de sesiones de Tipescrit y Python y el resumen del C++ Score para combinar la orden de Visit con cada Source y Performance StartTick. El punto de partida es el punto de partida de la visita. Entre todas las zonas, la misma proyección de Part y Rust es un proyecto diferente. Se ha probado la diferencia y se espera la implementación.

<a id="有限visitのci診断期待値を修正"></a>
## Modificación de las expectativas de diagnóstico de CI de Visit Limit

El CI 46246612599 de Ubuntu y MacOS no ha logrado trabajar. En el log de Ubuntu se ha rechazado correctamente la reemplaza de roles fuera del rango y se ha confirmado que ha devuelto SDK.INVALID_STRUCTURE. Como CI esperaba SDK.UNRESOLVED_RESOURCE, las tres sustituciones que violaban las condiciones del tiempo, la repetición de la sección y el término del tiempo fueron clasificadas como una violación estructural. El desconocido Track espera que la referencia no se resuelva. En la siguiente sección se encuentran los nombres de los candidatos al comité de modificación, CI y la misma entrada en el idioma.

<a id="有限visitの空の置換先をci照合対象に追加"></a>
## Añade el espacio de cambio de Visit limitado a los objetos de CI.

Para el mismo seguimiento, en el primer Visit se especifica un lugar de reemplazo válido y en el siguiente Visit se expresa una línea vacía que no cruza con los roles existentes. En el caso de la fijación, la clave se descuida. C++ README incluye el orden público y el tratamiento de la falta. El CI 46246612599 de 3651609 está en funcionamiento en el momento de la confirmación. La prueba de este tipo está esperando. A continuación, se incluye la misma entrada de los caminos de juego limitados entre las lenguas.

<a id="cで有限visitのpart設定を公開"></a>
## En C++ se publican las configuraciones de la parte de Visit Limitado.

Se puede obtener traces, formas de realización, roles y alternativas en el origen. Mantener las líneas no especificadas y vacías de la reemplazo. Se ha extendido la proyección de CLI. Executar el examen de diferencia. El resultado de la implementación de C++ se espera por CI. A continuación, la línea de juego en el idioma.

<a id="sdkの製品非依存方針を再確認"></a>
## Revertir la política de no dependencia de los productos de SDK

La búsqueda ha confirmado que no hay API de estudio y adaptadores de producto específicos que se han eliminado anteriormente en la implementación, muestras y CI existentes. En la política de estándares y en el plan de desarrollo se explicó la política de eliminar el orden de implementación y las especificaciones internas de los criterios de evaluación de la API pública. Los registros de los exámenes pasados y los datos fiables 5.4 se mantienen. No hay diferencias en la implementación de los exámenes SDK. A continuación, la proyección de la parte de visita del Plan de Performances Limitados.

<a id="有限performance-planの演奏区間をc-score概要へ出力"></a>
## Descarga la zona de juego del Plan de Performances Limitado en C++ Score

Arreglar el Visit en orden ordinario y conectar las zonas especificadas en la sección de acuerdo con la orden indicada para que cada fuente vuelva la longitud de Tick Start. CLI proporciona la salida y las zonas calculadas independientemente de los resultados candidatos. Se mantendrán las proyecciones y reproducciones públicas. Se requiere un cambio en la estructura pública. La diferencia se ha comprobado. Te esperas.

<a id="cで有限visitのソース区間と総演奏長を照合"></a>
## En C++ se combina con la zona de fuente limitada de Visit y el director general.

De conformidad con la versión fija § 6, se rechaza la fuente que transcurre la zona de reproducción de la Sección dentro de Visit y la declaración de terminales. Se recomienda la repetición, pero no se cambia el orden original. Los jugadores del plan también se limitan a la máxima seguridad de Tick. Se añade a la prueba la sección vecina de reversión, repetición y el paso del final de Timeline. Se ha probado la diferencia y se espera.

<a id="cでvisit内の演奏ロール置換を検査"></a>
## Con C++ se puede ver el cambio de rol en Visit.

De acuerdo con la regla de Visit limitada de la versión fija, los reemplazamientos se limitan a los que cruzan las zonas de fuente en el mismo Track PlayingRole. Si los roles de Visit y los roles existentes se encuentran en conflicto, se requiere una sustitución expresa. Transmite el rango de fuentes 1 Tick y añade un examen de contraste que no será aplicable para la substitución. Se ha probado la diferencia y se espera.

<a id="cで有限visitのpart参照と実現方式を検査"></a>
## En C++, el uso de la parte limitada de Visit y la forma en que se realiza.

En el Visit, asegúrese de que la parte indica el seguimiento existente y no reafirma el mismo seguimiento y utiliza Fixed Open Silent. En lugar de track, se ha rechazado la identificación del clip con un ejemplo normal. El tiempo y el lugar de la prueba permanecen. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="cで有限performance-planのvisitを検査"></a>
## Con C++ se puede ver el Plan de Performance Limitado.

Verificar el Plan Finite ordenado de FixedCore y el ID de Visit, la política estándar, la ordinal continua, el rango de referencia exclusivo o la sección de referencia. Se añade a la prueba la aceptación de ordinal inherente y el rechazo de ordinal duplicado. Se mantendrá la prueba del significado de Track Part y la divulgación de los caminos de rendimiento. La diferencia se ha comprobado. Te esperas.

<a id="点区間のvendor-directionを混在させる出力試験"></a>
## Examen de salida que mezcla la dirección vendor entre puntos y zonas

Se colocó el punto de la versión y la zona sin la versión en el mismo seguimiento y se añadió la orden de declaración, la expresión horaria separada y la salida sin la versión. Los nuevos resultados están esperando. En los anteriores CI 46245654255 y 46245732533 la densidad mínima de frases y la salida de la línea de candidatos de vocalFreedom pasaron en ambos sistemas operativos. La diferencia se ha comprobado.

<a id="c-direction概要でvendor宣言の識別情報を取得"></a>
## Con C++ Direction se puede obtener información de identificación de la declaración vendor.

Verificar el espacio de nombre, el nombre y la versión arbitraria en ambos puntos y zonas y devolverlo a la resumen. Se ha añadido un examen de contraste que rechaza la entrega de reservas org.ostf. Los datos no transparentes se mantienen en el original sin interpretar el contenido. Se requiere un cambio en la estructura pública. Se ha probado la diferencia y se espera el resultado.

<a id="c-direction概要の利用例と実測範囲を記録"></a>
## C++ Dirección y los ejemplos de uso y el alcance de pruebas.

README describe la forma de acceso, el punto y el área y la configuración de tipo desde CLI y C++. El audio de roles de juego y la salida de Improvisation pasaron también a Ubuntu y MacOS en CI 46245508808 y 46245577466 . La salida de phrasing es de 46245654255 para Ubuntu. MacOS y VocalFreedom están confirmados.
