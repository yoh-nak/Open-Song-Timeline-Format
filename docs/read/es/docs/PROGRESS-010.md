<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-010.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-010.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-010.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-010.md)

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

[Todos los registros](PROGRESS.md) · 901–1000

<a id="c-direction概要でvocalfreedomの設定と候補を取得"></a>
## Con C++ Direction se puede obtener la configuración y el candidato de VocalFreedom.

La voz, la letra y la melodía, la política de conformidad, el tipo de voz arbitraria y la línea de candidatos alternativos de la frase. Mantener el orden de los candidatos y las frases, y alinear la salida de CLI con el resultado del candidato. Con la modificación de la estructura pública, los usuarios se reconstruirán. Se ha probado la diferencia y se espera el resultado.

<a id="c-direction概要でphrasingの設定を取得"></a>
## Con C++ Direction se puede configurar el frases.

La política de cumplimiento, la longitud y la densidad de un set, el desarrollo, el círculo, la energía y los motivos de referencia se vuelven en formato. Actualizar la comparación de los candidatos, incluyendo el ejemplo CLI y la densidad de puntuación. Se requiere un cambio de estructura pública. Se ha probado la diferencia y se espera más.

<a id="c-direction概要からimprovisationのピッチ指定を取得"></a>
## Con C++ Direction se puede seleccionar el Improvisation

Regresar la política de conformidad, el tipo de fuente de piezas, la orden de la etiqueta de harmony Scale ID, y la etiqueta principal, pitch y arbitraria de la escalera. Se han añadido cuatro parámetros de la comparación de los casos de CLI. Para el cambio de estructura pública, la parte de uso necesita reestructuración. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="c-direction概要から演奏ロールと音域を取得"></a>
## Con C++ Direction se puede ver el rol y el sonido.

Añade los valores de reproducción de playingRole y pitchRange a la revisión pública y coincide con el resultado original en el caso de CLI. Otros parámetros permanecerán publicados. En caso de cambios en la estructura pública, los usuarios se reconstruirán. La diferencia se ha comprobado. Adicionalmente, esperamos a la La prueba anterior de las cifras de frases se llevó a cabo en CI 46245289218 y también en Ubuntu y macOS.

<a id="c-score概要でtrack-directionの時刻と種類を取得"></a>
## Con el C++ Score, el tiempo y el tipo de Track Direction.

Track devolve el ID, tipo, hora y etiqueta de la dirección en orden de declaración y diferencia entre puntos y zonas sin longitud. Actualizado el ejemplo de CLI y la comparación de los resultados candidatos. Las proyecciones públicas de los parámetros permanecen. En caso de cambios en la estructura pública, los usuarios se reconstruirán. Se ha probado la diferencia y el CI espera el resultado.

<a id="phrasingとvocalfreedomの対照試験を両osで確認"></a>
## Examinar el contraste de phrasing y vocalFreedom en ambos sistemas operativos

En los ensayos nativos de Ubuntu y macOS, se confirmó la negativa a la reversión de las frases (46245115825), la voz no declarada (46245173810) y la frase alternativa a otros documentos (46245224766). También se aceptó el caso normal. El nuevo CI 46245289218 de los valores listados está en marcha. Actualizamos el STATUS.json y la tabla de SDK.

<a id="cでphrasingの列挙値を検査"></a>
## Comprobar el valor de las frases en C++.

El desarrollo, el contorno y la energía de la base se combinan entre sí en un conjunto independiente de valores. El caso de rechazo en el caso de que un ascendente válido en el contour se introdujo en EnergyShape, se comparó con el caso de recepción de rising. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="vocalfreedomの候補phrase文書所属を対照試験に追加"></a>
## El candidato de vocalFreedom añade el documento de frase a la prueba de contraste

Se añadió el caso de la recepción que se refiere a dos candidatos del documento lyrics de Voice y el caso de la rechazo que trasladó una frase a otro documento existente. Diferenciar entre la confirmación de la existencia de Phrase ID y la pertenencia a los documentos de Voice. Se ha probado la diferencia y se espera el resultado.

<a id="cでvocalfreedomのvoiceと歌詞候補を照合"></a>
## En C++, el vocalFreedom y el vocal lyrics se unen.

Resuelve la voz de la misma pista y examine la política de melodía, adherencia y vocalizationKind. Solicita los candidatos en alternativas y alinear cada frase con el documento lyrics de Voice. Añade el examen de contraste de la voz correcta y la voz no declarada. Se ha probado la diferencia y se espera el resultado.

<a id="cでphrasing-directionの長さ密度motif参照を検査"></a>
## Con C++, la longitud, la densidad y el motivo de la dirección del frases.

De acuerdo con los parámetros de dirección de frases de fixCore, verifica la adherencia, la presencia de propiedades musicales, el rango de números de longitud y densidad, y la referencia a la muestra de frases de MotifRef. El límite superior de longitud se añadió a los casos de aceptación iguales y los casos de rechazo reversos. Los datos de la lista y el vocal freedom permanecen. Se ha probado la diferencia y se espera.

<a id="cでpitchrangeとplayingroleのパラメーターを検査"></a>
## Comprobar los parámetros de pitchRange y playingRole en C++

Los límites superiores del área de sonido 0-127 y los rangos superiores, estrictos/preferidos, y el playingRole rechaza las letras vacías. Se añadió el caso de aceptación que especificó la misma pieza en la parte superior inferior y el caso de rechazo que sólo bajó la parte superior. La diferencia se ha comprobado. Los exámenes adicionales están esperando.

<a id="vendor-directionの点と区間を混在させる入力を検査"></a>
## Comprobar el punto y la zona de la dirección del vendor.

Se añadió el caso de recepción, que incluía datos ininterrumpidos, y el caso de rechazo, que incluía el inicio y la duración de la misma declaración. El examen también asegura que no se interprete el contenido de los datos no transparentes. Se ha probado la diferencia y se espera. El examen interregional anterior de la aplicación clave fue aprobado por ambos sistemas operativos en CI 46244803566.

<a id="cでtrack-directionの点と区間の時刻を検査"></a>
## En C++, se puede ver el punto y el tiempo de la dirección de seguimiento.

Distingue las especificaciones de punto y de rango de vendor, mientras que otras direcciones limitan el comienzo y el final a la gama de Tick segura. El final del playRole añadió a los candidatos de la línea superior y más de 1 Tick al examen de confrontación. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="cでtrack-directionの宣言idを共通集合へ登録"></a>
## En C++, el ID de la declaración de Track Direction se registra en la colección común.

El Director ID se unió a las declaraciones de Track, Clip y Notas, y se añadió a los candidatos que reutilizaron el Director ID como ejemplo de rechazo. La diferencia se ha comprobado. Los exámenes adicionales están esperando. En los anteriores CI 46244669035, 46244741717, la gama de escala de harmony y la escala total de la canción y la escalera de exhibición fueron testados con Ubuntu y macOS. Los exámenes interregionales de Key se están llevando a cabo en CI 46244803566.

<a id="cでimprovisationの全区間にわたり実効keyを検査"></a>
## En C++, la clave de improvisación se examina en todas las zonas.

Conocer el comienzo y la modificación de la dirección. Se aceptó y se adicionó un examen de contraste que se rechaza si se retrasó la misma dirección 1 Tick y se incluyó una desacuerda. La diferencia se ha comprobado. Los resultados no se confirman.

<a id="cでimprovisationの曲全体scaleと明示scaleを検査"></a>
## En C++, la canción de Improvisation es escalera y escalera.

El core 5.4 heredará la dirección para verificar el inicio, la duración y la adherencia, y cuando se selecciona el songScale, se requiere todo el nivel de la canción existente. Examinamos el sonido principal y el pitch. La canción completa es escalera y no se ha añadido el examen de escalera. La solución efectiva en toda la zona de KeyScale será objeto del futuro. Se ha probado la diferencia y se espera el resultado.

<a id="和声scale参照の欠落とdirection範囲外の重複を試験"></a>
## Harmony Scale es una prueba de la falta de referencia y la repetición fuera del alcance de la dirección.

Se añade el caso de rechazo, excepto uno de los escalones que se refiere a la dirección, y el caso de recepción que se encuentra fuera del intervalo medio abierto de la misma repetición. Los exámenes adicionales están esperando. En CI 46244442985, los modos 7 de la clave funcionan a través de ambos Ubuntu y macOS. La diferencia se ha comprobado.

<a id="cでimprovisation-directionの和声scale重複を検査"></a>
## Comprobar la escala de armonía en Improvisation Direction en C++

De conformidad con el artículo 103 del Manual Complete, resolver las referencias de HarmonyScales y examinar el intervalo medio abierto que se cruza dentro de la dirección. El orden de referencia, al contrario, aceptó entre las zonas vecinas, y la repetición añadió el examen que se negó. Se ha probado la diferencia y se espera el resultado. Los exámenes de 7 modos anteriores pasaron en Ubuntu con CI 46244442985, y el macOS no se ha completado.

<a id="実効keyの境界競合試験と和声の順序を両osで確認"></a>
## Verificar las fronteras de la clave de efecto, el examen de competencia y el orden de la armonía en ambos sistemas operativos.

En el CI 46244373067, después de la modificación, se confirmó que los objetos de harmony han perdido la secuencia de orden y velocidad de votación, así como la transición de la clave efectiva, el modo desconocido, la competencia y la recuperación. La prueba nativa de Ubuntu y MacOS ha pasado. El CI 46244442985, que ha aumentado todos los modos 7, está en funcionamiento en el momento de la confirmación. Actualizamos la tabla de respuesta con STATUS.json.

<a id="実効key-scaleで規定7モードを試験"></a>
## Examinar los 7 modos de Key Scale.

Añade minor, frygian, lydian, mixolydian y locrian a los major existentes y dorian para unir el conjunto completo de pitch de Tick especificado. También se mantiene el caso de recuperación de la competición simultánea y modos desconocidos. La diferencia se ha comprobado. Los resultados de los exámenes previos CI 46244373067 y de los exámenes adicionales están a la espera de la confirmación.

<a id="実効keyのciを止めていた和声試験データを修正"></a>
## Correción de los datos del examen de harmony que detuvo el CI de la clave.

El CI 46244243771 falleció en la lectura de los ejemplos normales de la orden de harmony en ambos sistemas operativos. Debido a que las dos declaraciones derivadas de la misma Chord tenían el mismo ID, se asignó un ID único al lado de la secuencia de velocidad. La diferencia se ha comprobado. La verificación de la orden y la eficacia de Harmony Key después de la modificación se espera por CI.

<a id="c実効key-scaleの未知モード競合回復を試験"></a>
## C++ es una prueba de recuperación de la escala clave, en modo desconocido.

Se añadió al examen CLI de OSTFP candidato que el modo desconocido y simultáneamente varias modificaciones de Tick continúan sin resolver y se reanuda la solución con las modificaciones individuales posteriores. La diferencia se ha comprobado. Los resultados no se confirman.

<a id="実効key-scaleをcli例と候補試験に接続"></a>
## Conexión de Key Scale para el examen de CLI y el candidato.

En el caso de las lecturas, se llama API desde el argumento KEY_TICK. El candidato de la OSTFP se enfrenta a C major inmediatamente antes de la modificación, D.D.Dorian en el momento de la modificación, y no resuelto en el momento del inicio de la modificación. La fuerza de la salida de un argumento existente permanece. La diferencia se ha comprobado. Los resultados del examen están esperando.

<a id="cで有効なkeyから規定のscaleを導出"></a>
## En C++, la clave es válida.

De acuerdo con el manual completo del material 5.4 fijo § 101, se extrae siete tipos de modos estándar de la clave inicial o la modificación inmediata del Tick especificado. En la competición sin ajuste, no especificada, modos desconocidos y simultáneamente, se devuelve el no resuelto. Scale y harmony scale son API independiente. La diferencia se ha comprobado. No se realizó el examen de ejecución de API.

<a id="曲全体のscaleのc出力を両osで確認"></a>
## Verificar la salida C++ de toda la canción en ambas operaciones

En la prueba nativa de Ubuntu y macOS de CI 46243959419, el sondeo se clasificó con el candidato. La gama de fuentes verificada para las zonas de armonía, los objetos, los pitch y el boicot también se agregó en la tabla de respuesta SDK. El CI 46244027813, que combina la orden de varios objetos y el descuento de la secuencia de velocidad, está en funcionamiento en el momento de la confirmación. La escalera de la escalera permanece.

<a id="和声概要で複数対象の順序と速度配列の省略を検査"></a>
## Harmony Comentario para comprobar la ordenación de varios objetos y el descuento de la secuencia de velocidad

Añadió a la misma candidata Scale y Chord Boysing sin secuencias de velocidad que describieron las ordes de Note, Chord Track. En el caso de los resultados de la CLI y del Score, se confunde la orden y el descuento. El nuevo CI no está confirmado. En el anterior CI 46243873243, la salida de duplicidad y velocidad zero pasó con Ubuntu y macOS. La diferencia se ha comprobado.

<a id="c和声概要で曲全体のscaleを取得"></a>
## C++ Harmony, para obtener la escala de toda la canción.

Añade un songScale a OstfScoreOverview y devuelve la etiqueta ID, el sonido principal y el pitch en la canción. El CLI también salió y añadió el número de candidatos. Se requiere un cambio en la estructura pública. La diferencia se ha comprobado. Los exámenes adicionales están esperando. En los anteriores CI 46243741183, 46243805162, los objetos y pitch de la salida también pasaron por Ubuntu y MacOS.

<a id="c和声概要でボイシングを取得可能にする"></a>
## C++ Harmony permite el vocing.

Obtenga un pico de la orden descrita y una secuencia de velocidad a cualquier punto de Chord. Reproducción de piezas, sin secuencias de velocidad, mantener los null individuales y combinar el caso de contraste existente con la salida CLI. Se necesita una reconstrucción pública para cambiar la estructura. Se ha probado la diferencia y se espera el resultado.

<a id="cの和声概要から和声の主音根音音程を取得"></a>
## C++ Harmony Resumé: Se obtiene el sonido principal, la raíz y el pitch de Harmony.

El sonido principal de Scale y el pitch, el corto y el pitch de Chord basado en la prueba, se refleja en un resumen público y un ejemplo de CLI. Mantener la orden del pitch. Actualizó el examen que corresponde a los candidatos y la salida. Por el cambio de estructura pública, la parte de uso se reconstruirá. La diferencia se ha comprobado. Los resultados no se confirman.

<a id="cの和声概要でscale対象を取得可能にする"></a>
## C++ Harmony Resumé permite alcanzar los objetos de escala

Añadió los objetos de escalera en la zona harmony en grupos de especies y IDs. Se mantiene la orden de declaración y se extiende el caso del CLI. A continuación, se añaden los objetivos de los candidatos. Para el cambio de estructura pública, la parte de uso necesita reestructuración. La proyección de Pitch se mantiene. Se ha probado la diferencia y se espera.

<a id="cのscore概要からchordscaleの区間を取得可能にする"></a>
## Con el C++, se puede obtener el escalón de la escala.

A la final de OstfScoreOverview, añade una lista de zonas de armonía y devolve el ID, comienzo, longitud y etiqueta arbitraria de la orden de declaración por tipo. El caso de CLI también extrae la misma información y coincide con el resultado del candidato en CI. A causa de la ampliación de la estructura pública, el uso se reconstruirá. Las proyecciones públicas de pitch y objetos, la escalera efectiva permanece. La diferencia se ha comprobado. Y el resultado está esperando. La prueba de votación anterior se realizó con el CI 46243546410 de Ubuntu MacOS.

<a id="cの和声参照と曲全体のscaleを両osで確認"></a>
## Harmonía en C++ y la escala de la canción en ambos sistemas operativos.

Las pruebas nativas de CI 46243278644, 46243354963, 46243414264 y 46243474208 se pasaron en Ubuntu MacOS. Se rechazó la repetición de los objetos de escala diferente, la falta de pitch 0 y el impacto de la identidad de escala en toda la canción. La última prueba de voz de Chord está en curso en CI 46243546410. Se ha registrado en STATUS.json y SDK.

<a id="cで構造化chordとボイシングを検査"></a>
## Con C++, el test de la estructuración y el vocing.

Ver el Chord de Core 5.4 para comprobar la respuesta de los grupos de rutas y pitch, la escritura de base, el pitch de vocal y la velocidad arbitraria. Se ha añadido un examen que ha aceptado la velocidad recurrente y zero, y se ha rechazado la discrepancia de longitud con la secuencia de velocidad. Se ha probado la diferencia y se espera.

<a id="曲全体のscaleにもcの音程id検査を適用"></a>
## También se aplica el examen de C++ para la escala de la canción.

En Core 5.4 también se aplican las pruebas de la colección de escritura y pitch que son similares a Harmony Scale para registrar su ID en la colección de declaraciones comunes. Se añadió un examen de rechazo, incluido el caso normal, el colapso de identidad con Track y el pitch repetido. La diferencia se ha comprobado. Y el resultado está esperando.

<a id="cで和声scaleの主音と音程集合を検査"></a>
## Comprobar el sonido y el pitch de la escala harmony en C++

Siga los intervalos de la clase Pitch y la escala del núcleo para examinar el texto del sonido principal y el conjunto de pitch de 0 a 11 sin reproducción, incluyendo 0. Se añadió un número de candidatos, excepto 0 para compararse con el ejemplo normal existente. Se ha probado la diferencia y el CI espera el resultado. La escalera de la escalera no es efectiva.

<a id="cで和声scaleの対象参照を種別とidで解決"></a>
## En C++, la escala de harmony es una referencia de tipo y ID.

El CORE 5.4 es un objeto de escala que se refiere a la Sección, Track, Clip y Chord Notes y se niega a las deficiencias, diferencias de género y repeticiones. Añade un ejemplo de aceptación que se refiere al mismo ID de Chord como Chord y un ejemplo de rechazo que se refiere como Nota. La diferencia se ha comprobado. Y el resultado está esperando. Las opciones de escalera y el examen de pitch permanecen efectivas.

<a id="c概要のid時刻照合に和声chordsとscalesを追加"></a>
## Añade los horarios y los horarios de harmonía en el C++.

Registrar los eventos de armonía hereditarios de Core 5.4 en el ID de declaración común y comprobar la duración en un rango de Tick seguro. Se ha aceptado el ID de Chord y se ha añadido un examen de contraste que rechaza el mismo ID de Track. Se queda el detalle de Harmony. La diferencia se ha comprobado. Los resultados de la implementación están esperando. Los exámenes anteriores de los kites vacíos y no declarados Slots y MPE de la parte inferior fueron pasados por ambos sistemas operativos en CI 46243087225 y 46243013890.

<a id="ドラムキットを指定できる推論trackをcで検査"></a>
## Se puede seleccionar el kit de dramas para comprobar el rastro en C++

De acuerdo con la descripción de DrumKitId en el Core 5.4, se rechaza la designación de kit si solo hay una nota de piezo en el Track que ha perdido la especie. Se mantiene el trato de Track, incluido Track y Slot. Se añadió el caso de rechazo a la CI. La diferencia se ha comprobado. Los resultados de la ejecución no se confirman.

<a id="ドラムキットのnote所属を対照試験に追加"></a>
## Añadir la nota de los kites de dramas a la prueba de contraste

Notas de sonido declarado dentro del mismo puntuación se refiere y se añade un examen que solo devolve el resumen si usted es miembro del kit especificado. Sólo cambia la lista de kites para distinguir entre la presencia de los Slots y la pertenencia de los kites. Se ha comprobado la diferencia y los resultados no se han confirmado.

<a id="cでドラムキットのsound-slot参照とtrack所属を検査"></a>
## En C++, el kit de dramas son lo que se refiere a los sonidos y la trayectoria.

Lea el ID y la lista de los slotes sonoras de drumKit heredados de Core 5.4 y detecta las notas que utilizan los slotes no anunciados, los kites no anunciados y los slotes fuera del kit. Añade el examen de contraste que acepta los kites vacíos y rechaza los Slots desconocidos. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="mpe下側ゾーンのメンバー対照試験を追加"></a>
## Añadir el examen de contraste de miembros de la zona inferior de MPE

La recepción y rechazo de los miembros de la zona superior se han ido a través de CI 46242855732 y Ubuntu MacOS. Si se declaró uno de los miembros en la zona inferior, se aceptó el canal 2 y se añadió un examen que rechazó a los 3 fuera de los miembros, incluso dentro del rango MIDI general. La diferencia se ha comprobado. El nuevo examen está esperando.

<a id="cのmidi-note参照と明示チャンネルを両osで確認"></a>
## Verificar las referencias y los canales de exhibición de MIDI Note en C++ en ambos sistemas operativos

El CI 46242707208 examinó las referencias de Notas del evento MIDI y rechazó el ID de seguimiento. En 46242779192 se aceptó el canal de notas 16 y se negó a 17. Los dos exámenes nacionales han pasado. Los miembros de MPE CI 46242855732 están en marcha en el momento de la confirmación. Se ha registrado el alcance de verificación en STATUS.json y SDK.

<a id="cでmpe-noteの明示チャンネルをゾーンと照合"></a>
## En C++, el canal de MPE Note se conecta con la zona.

Corea 5.4 Complete Manual, de acuerdo con los artículos 93 a 94, calcula el alcance de los canales miembros. Se aceptó el canal 15 de la zona superior y se añadió un examen de contraste que rechazó el Maestro 16 como un canal de nota. El tratamiento de los canales no ha cambiado. La diferencia se ha comprobado. El nuevo examen está esperando. El anterior CI 46242525094 logró éxito en ambos sistemas operativos nativos y distribuidos, y el test de la hora MIDI y los valores de Pitch Bend también logró éxito en los sistemas operativos 46242582254 y 46242641234.

<a id="cでnoteに明示されたmidiチャンネルを検査"></a>
## Examinar los canales MIDI explicados en la nota en C++

De acuerdo con los requisitos de 1 a 16, Core 5.4 añadió un examen de contraste que aceptó el canal 16 y rechazó el 17. La herencia de Track y la solución significativa de los miembros del MPE no se han implementado. La diferencia se ha comprobado. Los exámenes adicionales están esperando.

<a id="cでmidiイベントのnote参照を解決"></a>
## Resolver las referencias de notas de eventos MIDI en C++

Conexió el targetNoteId del evento MIDI de Core 5.4 a la nota en el Score y rechazó otros tipos de ID válidos. También verá los cambios de programa y el modo de canal que no tienen referencia. Pitch Bend ha preparado el examen de validez y el examen de rechazo que indica el ID de seguimiento del mismo evento. El Canal Pitch sigue siendo un canal de comunicación. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="cでmidiイベント型ごとの値を検査"></a>
## Con C++ se evalúa el valor de cada evento MIDI.

Se examina el número total necesario en el tipo de acontecimiento de 6 core. Se diferencia entre Control Change y Channel Mode, mientras que Pitch Bend es de 14 bits. Se añadieron los exámenes de contraste de 16383 y 16384. La integración de significados con la salida física, la solución de canales y la nota de referencia permanece. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="cでmidiイベントのid絶対tick明示チャンネルを検査"></a>
## En C++, el ID de los eventos MIDI se verifica con el canal de identificación.

El Clip relativo de Core 5.4 se verifica en el alcance que puede ser convertido en una posición superior a la Escora, y el comienzo relativo negativo se admite si la posición absoluta no es negativa. El ID de evento MIDI se alinea con una declaración desleada y los canales explicados son de 1 a 16. Se aceptó con 0 Tick de la puntuación y se añadió un examen de contraste que se rechazó con 1 Tick. Se queda un nuevo tipo de prueba de rutas. Se ha probado la diferencia y se espera el resultado.

<a id="cでtrackのmidiモードとmpeゾーンを検査"></a>
## En C++, comprobar el modo MIDI y la zona MPE de Track.

De acuerdo con las condiciones de la herencia de Core 5.4 trackMidi y mpeSettings, verifique los canales de 1 a 16, las configuraciones exclusivas por modo, MPE de arriba/al menos y el número de miembros de 1 a 15. Se han añadido los exámenes de contraste de los miembros del MPE 15 y 16. Se ha probado la diferencia y se espera el resultado. El control MIDI de la unidad de eventos permanece.

<a id="c-score概要で論理midiバス参照を検査"></a>
## C++ Score Resumen de la Lógica MIDI Bus Referencia

Lea los midi.buses heredados de Core 5.4 y resolver cualquier busId de Track dentro del mismo Score. El BUSID está de acuerdo con la declaración principal. Se ha añadido un examen de contraste de aceptación y rechazo que solo ha cambiado la declaración de autobús. El modo MIDI, la verificación del significado de los acontecimientos y la distribución de portos físicos no están sujetos. La diferencia se ha comprobado. Los resultados de la implementación están esperando. El predecesor de la prueba de control de identidad, CI 46242292311, confirmó su paso en el nativo de Ubuntu.

<a id="c歌唱カーブの制御点検査を読みやすく整理"></a>
## Es fácil leer el control de la canción C++.

El resultado de la evaluación del punto de control es la solución de referencia de Vocal Performance. La curva de pico transmite la zona de la nota objeto y no transmite la zona a la curva de expresión. Las condiciones de diagnóstico y análisis se mantienen. Se han comprobado las diferencias y no se han confirmado los resultados de la modificación. En el anterior CI 46242212100, la modificación y el rechazo de conflicto de la identidad de activo pasaron en Ubuntu.

<a id="調変更と素材宣言の固有idを受理する対照試験"></a>
## Modificación y la declaración de activos para aceptar la identificación inherente del examen de contraste

A los casos de rechazo repetidos de Track se añadió un cambio de nombre separado de ID y un ejemplo normal de declaración de activos. La diferencia se ha comprobado. Los resultados de la implementación están esperando. El anterior CI 46241991617 confirmó la recepción en el terminal de seguridad máximo del clip y el rechazo en un Tick superior.

<a id="調変更の衝突例を正しいキー構造に修正"></a>
## Modificar el caso de conflicto en la estructura clave correcta.

Los objetos de conformidad del examen previo eran incompletos y el examen estructural antes de la identificación podría haber fallado. Se estableció el estado y el tonic en la dirección del candidato, y se añadió al examen también el conflicto de identidad de la declaración de track y activo. La diferencia se ha comprobado. La modificación de los exámenes se espera. El anterior CI 46241991617 pasó a la recepción en el límite superior y la rechaza de los extremos de clip en Ubuntu.

<a id="c-score概要のid照合に調変更と素材宣言を追加"></a>
## C++ Score es un conjunto de datos que se modifica y se añade una declaración de activos.

Al igual que el resumen de Rust, la modificación y la identificación de los recursos de Core se ajustan a las declaraciones principales. Se ha añadido un examen de rechazo de los candidatos OSTFP que reutilizan el ID de seguimiento con la modificación. El proceso de verificación del hash o la dependencia de un activo es diferente. Se ha hecho un examen y se esperan pruebas adicionales.

<a id="cの歌詞なし候補とclip終端超過の検証状況を更新"></a>
## C++ Lyrics No hay candidatos y Clip Terminal Añadir el estado de verificación

Lyrics No se ha declarado voces sin bloqueo se ha confirmado la negativa de referencia en CI 46241791277 con Ubuntu macOS. El rechazo a la salida del final de clip se confirmó en Ubuntu en CI 46241924973 y el macOS está en funcionamiento. El examen de contraste final se lleva a cabo en CI 46241991617. Actualizamos el STATUS.json y la tabla de SDK.

<a id="最大安全tickちょうどで終わるclipの対照試験"></a>
## El máximo seguro Tick acaba el examen de contraste de clips

Comenzar 1 Tick temprano y añadir el caso normal de la final con un máximo de seguridad Tick a los exámenes existentes que rechazan el paso del final. La diferencia se ha comprobado. Los resultados de la implementación están esperando. En la anterior CI 46241702278 se ha comprobado el límite del punto de control de pico y la intensidad respiratoria del lado macOS.

<a id="cで安全なtick範囲を越えるclip終端を拒否"></a>
## En C++ se rechaza el final de clip que supera el rango de Tick seguro

Clip empieza y el grupo de longitud se une, y ambos se niegan si el final se extiende al máximo seguro Tick dentro de la gama individual. Se añadió un examen de regreso con 1 clipe vacío de longitud al máximo Tick. La diferencia se ha comprobado. Los exámenes adicionales están esperando. El candidato que se refirió a la voz sin bloqueo confirmó su rechazo en Ubuntu de CI 46241791277. La verificación de macOS está reservada.

<a id="ピッチ制御点の対照試験をubuntuで確認"></a>
## Confirmar el control de Pitch en Ubuntu.

En la prueba nativa de Ubuntu de CI 46241702278, los sujetos tomaron el punto de control de la nota inicial Tick y rechazaron el punto de control de la punta final Tick y la intensidad respiratoria fuera del alcance. MacOS está esperando. No se ha completado la prueba de referencia CI 46241791277 en el momento de la confirmación. En C++ README se describe el rango de referencia y diagnóstico en la lectura.

<a id="歌詞ブロックなしのscoreでも歌唱参照を検査"></a>
## Lyrics Score sin bloques también canciones referencias.

Los resultados sin bloqueos son también los que evalúan el Vocal Performance. No se ha dado ninguna declaración de voz para que la canción se refiera al examen de regreso. La diferencia se ha comprobado. Los exámenes adicionales están esperando. El anterior CI 46241647343 pasó a la negación fuera del alcance de la intensidad respiratoria en Ubuntu.

<a id="ピッチ制御点の開始tickと終了tickを対照試験で確認"></a>
## Comienzo y final de los puntos de control de Pitch Tick en el examen de contraste.

A la negativa de los puntos de control que se colocaron en el Tick de fin de Notas objeto, se añadió un ejemplo normal de que el mismo candidato solo comenzó los puntos de control a Tick. Comparar los dos extremos del intervalo medio abierto. El fin de la rechazo de Tick fue CI 46241574737 y Ubuntu pasó, y el macOS esperaba cu. Los exámenes de contraste y intensidad no se confirman. La diferencia se ha comprobado.

<a id="cで歌唱イベントの強度を検査し先行ciを確認"></a>
## Con C++, comprobar la intensidad de los eventos de la canción y verificar el CI anterior.

La intensidad arbitraria de Technique Breath Event se limita a los números 0-1 Se añadió un examen de rechazo de intensidad respiratoria 1.5 y se llevó a cabo un examen de diferencia. El nuevo examen está esperando. 46241157184 ha pasado la audiencia nativa y distribuida de ambos sistemas operativos. 46241230316 y 46241314997 pasaron los ensayos nativos de ambos sistemas operativos y rechazaron las notas claramente contradictorias que pertenecen a la nota y la notas desconocidas de phoneme. El punto de control de la canción de carbón de CI 46241574737 no se ha completado en el momento de la confirmación.

<a id="cで歌唱カーブの制御点と値を検査"></a>
## Con C++, se evalúa el punto de control y los valores de la canción.

Verificar el modo de subida, las unidades de puntuación y los parámetros de la expresión, el punto de control de la subida no vacío, el rango de tiempo de clips y el valor de la expresión 0-1 . Los puntos de control de pico se limitaron al intervalo medio abierto de la nota y se añadieron los puntos de final al examen de rechazo. La diferencia se ha comprobado. El nativo está esperando el resultado.

<a id="cで同時刻の音素順序を照合"></a>
## En C++, el phoneme es un orden simultáneo.

Se rechaza la repetición de las órdenes claras dentro del grupo simultáneo de la misma voz, y la mezcla de las órdenes claras y negadas, como Rust. Se añadió el candidato OSTFP con un phoneme de la misma hora y orden con diferentes IDs al examen de regreso. Se ha probado la diferencia y se espera el resultado. El punto de control de carbón y el valor de la prueba permanecen.

<a id="cで音素技法呼吸イベントの時刻を検査"></a>
## En C++, se evalúa el horario de los eventos de phoneme y respiración.

Asegúrese de que el inicio del evento no va más allá del 0 Tick de la puntuación, tiene una longitud positiva y no excede el final del clip. Se añade un ejemplo de rechazo de eventos respiratorios que comienzan con el final del clip. Se mantendrá la orden de phoneme simultánea y el control de puntos y valores de carbón. Se ha hecho un examen y se esperan pruebas adicionales.

<a id="cで歌唱カーブ技法の対象noteを照合"></a>
## En C++, la canción de la técnica del carbón.

El objeto de la curva de Pitch es una nota de pitch que pertenece a Vocal Performance y se niega a repetir la curva de Pitch en la misma nota. Expression Curve y Technique confirman su pertenencia cuando el objeto sea explicado. También se incluyen los eventos de Breath Event. Se añade un examen de regreso para los objetos desconocidos de Pitch Curve. Se ha hecho un examen y se esperan pruebas adicionales. El tiempo, el punto de control y el valor de la prueba permanecen.

<a id="cで音素イベントの歌詞unitとnote所属を検査"></a>
## En C++, examina la unidad de lyrics y la nota de los eventos de phoneme

Unidad de un evento phoneme se asocia con el documento lyrics de Voice. Si no hay una lista de notas claras, utilice el alineamiento con voces y la acumulación de notas en el clip para combinar cualquier referencia de notas en phoneme. Se añade el examen de rechazo de la nota desconocida. El horario, el valor y otros eventos de la canción son objeto del futuro. La diferencia se ha comprobado. Los exámenes adicionales están esperando. Después de la modificación del examen de contraste, el trabajo nativo de Ubuntu de CI 46241157184 pasó.

<a id="歌詞アラインメントとvocal-performanceの明示note所属を照合"></a>
## Lyrics Alineación y Vocal Performance explican Notas de la inclusión

Si el alineamiento que especifica la voz se refiere a la nota del mismo clip, verifique si la nota está incluida en la lista de notas de actuación vocal. Se añadió al examen de rechazo a los candidatos que sólo designaron otra nota real. El control de los acontecimientos que se utilizaron en silencio no se realizó. La diferencia se ha comprobado. CI espera la confirmación.

<a id="special-tracksなしのci対照試験をcli出力に合わせる"></a>
## Examinar el control de CI sin Tracks especiales con la salida CLI

En Ubuntu CI 46241010030, la lectura de C++ Building y el OSTFP candidato fue exitosa, pero la comparación JSON en el caso de contraste no fue exitosa. El CLI de la lista especial de tracciones se ha adaptado a los valores esperados con el contrato de salida real, ya que las listas de tracciones especiales se han descuidado de las claves en caso de vacío. Recordar el nombre de caso y los valores de observación en el siguiente fallo. La diferencia se ha comprobado. No se confirmó la modificación.

<a id="c-score概要に歌詞アラインメント参照検査を追加"></a>
## Añade un examen de referencia al C++ Score lyrics

Unidad Notas Resolve cualquier referencia vocal. Para mostrar el voces, se incluyen los documentos de la unidad y el track de la nota. Se añade el examen de rechazo de la nota desconocida. La nota secreta de Vocal Performance no está disponible. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="c-score概要で歌詞phraseunitの親参照を確認"></a>
## C++ Score es una referencia para los padres de Phrase.

Resolver las referencias de los documentos lyrics de Phrase, Unit a Phrase, y el ID de ambas declaraciones también se inscribe en la colección común. El candidato que designó a los padres desconocidos se añadió al examen de rechazo de CI. El alineado no se responde. Se ha probado la diferencia y se espera el resultado. En el anterior CI 46240807751, se negó a reproducir voces en el clip en ambos sistemas operativos.

<a id="special-tracksなしの歌唱付きscoreを受理する対照試験"></a>
## Exámenes de contraste para aceptar el resultado de la canción sin Special Tracks

Añadió los candidatos de referencia correcta OSTFP, que sólo se escapó de Special Tracks. En comparación con los ensayos existentes que rechazan la nota desaparecida de la misma configuración y, si hay una referencia canción normal, comprobar que la lista de Tracks especial puede leer un resumen vacío. La diferencia se ha comprobado. Los exámenes adicionales están esperando. En la anterior CI 46240737614, el rechazo de notas desaparecido de los candidatos con Special Tracks pasó en Ubuntu y macOS.

<a id="歌詞を含むscoreでspecial-tracksがなくても歌唱参照を照合"></a>
## En el caso de las canciones que no tienen especialidades, se pueden ver las canciones.

En el Score con un bloque de lyrics, sin importar la presencia de Special Tracks, se aplican los test de lectura de los documentos de lyrics, Voice y Vocal Performance. Se añadió el caso de los exámenes de notas desconocidas existentes, excepto solo los rasgos especiales. Lyrics Caminos sin bloques, lyrics Arreglos y detalles de eventos están sujetos a los próximos. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="同一clipで同じvoiceを使うvocal-performanceの拒否試験を追加"></a>
## Añade el examen de rechazo de la Performance Vocal con el mismo vocal en el mismo clip

Se asignó el mismo vocal a la Performance Vocal de un ID diferente y se añadió el caso de rechazo a repetir el vocal en el clip. La diferencia se ha comprobado. Los resultados de la implementación están esperando. En el anterior CI 46240620609, el Voice y el Track rechazaron el conflicto de identidad de declaración en tanto Ubuntu como macOS.

<a id="c-special-tracks読取でvocal-performanceの所属を検査"></a>
## C++ Special Tracks para evaluar el rendimiento vocal.

Verificar si el voces pertenece a la misma pista, si el voces no se repite en el clip y si las referencias de nota se encuentran en el mismo clip. El ID de Vocal Performance también coincide con la declaración no lida. Se añadió un examen de rechazo para configurar una nota desconocida en el candidato OSTFP. Las rutas sin alineaciones, los horarios de eventos y las pruebas de parámetros, y las trayecciones especiales no se cumplen. Se ha probado la diferencia y se espera el resultado.

<a id="sectionのid衝突拒否を両osで確認"></a>
## Confirmar el rechazo de conflicto de identidad de la sección en ambos OS

En el test nativo de Ubuntu y macOS de CI 46240480301 se confirmó que se negó el colapso de identidad de Track y Sección. El caso de rechazo adicional de los documentos se ha pasado a través de Ubuntu en CI 46240549941, y el macOS está en funcionamiento en el momento de la confirmación. El caso de rechazo vocal de CI 46240620609 no está completo. A continuación, a diferencia de la identificación de C++, se determina el rango de prueba de si el vocal y la nota de la Performance Vocal pertenecen al track clip correcto.

<a id="cのspecial-tracks読取でvoiceと他の宣言とのid重複を拒否"></a>
## C++ se niega a repetir la identificación con Voice y otras declaraciones en la lectura de Tracks Especiales

Añadió el voces que leía al resolver Special Tracks a la lista de identidad común. Se ha dejado la referencia vocal existente y se ha añadido a CI un ejemplo de rechazo para agregar el vocal con el mismo ID que Track. La diferencia se ha comprobado. El nuevo examen está esperando. En el anterior CI 46240419559, el rechazo de la colisión entre Track y Clip pasó en Ubuntu y MacOS.

<a id="cの共通宣言id照合をsectionと歌詞文書へ拡張"></a>
## Extender la identificación de la declaración común en C++ a Sección y Lyrics

Incluso los documentos Sección y lyrics que ya se leen en el resumen en la etiqueta de ID de declaración principal. Añadió a la prueba CI una entrada para repetir el ID de los documentos Track y lyrics, manteniendo las referencias de la sección y las lyrics existentes. La conexión de lyrics se aplica a los caminos de lectura que resuelven las principales lyrics o Special Tracks. La diferencia se ha comprobado. Los resultados de los exámenes se esperan.

<a id="c-score概要の主要な宣言で種類をまたぐid重複を拒否"></a>
## C++ rechaza la repetición de la identidad de tipo en la declaración principal del resumen del C++ Score

Al igual que Rust, Sound Slot Track Clip Notes se unen con la misma colección de ID de declaración. Las soluciones de referencia se seguirán identificando por cada tipo de declaración. Se añadió el examen de rechazo de los candidatos OSTFP que colocaron el mismo ID en Track y Clip. La diferencia se ha comprobado. Los resultados de la implementación están esperando.

<a id="c-score概要でtrackをまたぐclip-id重複を拒否"></a>
## C++ Score recopila el Clip ID y rechaza su seguimiento.

El Clip ID se ha extendido a todo el Score. Colocó el mismo Clip ID en diferentes tracks y añadió al examen de regreso un candidato OSTFP que liberó las notas adicionales. La diferencia se ha comprobado. Se ha superado el test de CI 46240352954 de Ubuntu y macOS.

<a id="c-score概要でclipをまたぐnote-id重複を拒否"></a>
## C++ se rechaza la repetición de Note ID con un resumen de C++.

La nota de la nota en Score se refiere y el clip rechaza el mismo ID con SDK.INVALID_STRUCTURE. Se añadió un examen de regreso de OSTFP candidato con la misma nota en otro Clip ID. La diferencia se ha comprobado. Paseado en el examen nativo de Ubuntu-macOS de CI 46240211757. El anterior CI 46239773895 pasó a los cuatro puestos de trabajo de la distribución npm y native de Ubuntu macOS.

<a id="cでspecial-tracksと追加のcore宣言を照合"></a>
## En C++ se incluyen las Tracks y las Declaraciones Core adicionales.

En comparación con el resumen de Rust, añadió los registros de Provenance, el papel de presentación, la biblioteca de frases, el proceso de generación y el grupo Clip Choice. Clip Choice añadió la entrada reutilizada del ID del candidato a los casos de rechazo de C++ CI, y sólo el ID en la misma estructura se comparó con diferentes ejemplos de éxito de lectura. Esta entrada es para el examen de identificación de resumen y no es un ejemplo de esquema completo. Los dos casos pasaron en el trabajo nativo de Ubuntu y macOS de CI 46240003804.

<a id="製品非依存の配布監査をubuntumacosで確認"></a>
## Revisa la distribución no dependiente de los productos en Ubuntu y macOS

0c7b444 CI 46239525070 en el npm y la rueda aislada de trabajo de distribución, los trabajos candidatos nativos pasaron en ambos sistemas operativos. La actualización de los resultados de la evaluación de SDK se ha actualizado. Otro CI 46239773895, que incluye el examen de retorno C++ de metadatos desconocidos, está en marcha al momento de la confirmación. La adecuación total de la versión oficial sigue sin confirmarse.

<a id="c概要で未知データと宣言idを区別する回帰試験"></a>
## El examen de regreso de C++ para distinguir datos desconocidos y ID de declaración

Si se ha puesto el mismo ID en una declaración de nombre alternativo conocido, se rechaza y si se ha puesto en metadatos desconocidos, se verifica por CI que el resumen del candidato OSTFP coincide. Se trata de actividades de lectura limitadas de SDK y no determina la compatibilidad del esquema o el almacenamiento de campos desconocidos. En el trabajo nativo de Ubuntu y macOS de CI 46239773895, se aprobó un acuerdo de resumen entre los candidatos, incluyendo campos desconocidos, y el rechazo de conflicto con la Declaración Conocida.

<a id="cのspecial-tracks-id衝突検査を相互運用ciで確認"></a>
## Verificar el C++ Special Tracks ID Conflict Test con CI interoperable

El perfil de Special Tracks y el ID de cada declaración del candidato se combinan con el nombre de la canción, los lyrics, los track, las notas, etc. En CI 46239525070 ambos trabajos de Ubuntu y macOS, se confirmó el rechazo de la lectura de los candidatos de generación de TypeScript y la repetición del ID de perfil en el nombre de la canción alternativa para re-calcular Manifest. El análisis de la declaración de todo el Corea es el trabajo que se hará. El trabajo de distribución de npm y wheel de la CI se lleva a cabo en este momento del registro.

<a id="共通編集操作の名称とabiの位置付けを明確化"></a>
## Nombre de operaciones de edición común y ubicación del ABI

El proyecto de OSTF Tools y el guía SDK se unieron a los nombres de operación, y los IID individuales de la adición de escala y la división de notas fueron descritos como un camino de compatibilidad con el proyecto anterior. La transferencia de propuestas comunes se convirtió en la entrada de nuevas operaciones, manteniendo los identificadores existentes y las señales públicas. Se realizó un examen de diferencia.

<a id="sdkと適合検証を製品非依存に統一"></a>
## SDK y la verificación de la conformidad se unen a la dependencia no del producto

Después de los cambios anteriores, el proceso de recepción de los adaptadores dedicados de Studio eliminó la diferencia de lectura de las declaraciones de producto de los verificadores de distribución y de los informes dedicados de productos antiguos. Para revertir el informe antiguo, utilice un verificador del momento de su generación. Para los exámenes y la extensión de los muestras, se utilizó el espacio de nombre de ejemplo para mantener el trato de cualquier extensión de host en los archivos existentes con signos públicos de SDK, esquemas de OSTF. Los planes de desarrollo y las condiciones de lanzamiento se basan en los contratos estándar y la interoperabilidad por parte de hostes independientes. Se ha revisado la diferencia entre el texto y el Git de dos variantes de JavaScript modificadas. A continuación, veremos los resultados de la revisión de distribución.

<a id="c-score概要にspecial-tracksの読取と参照解決を追加"></a>
## Añade la lectura y la solución de referencia de Special Tracks a la reseña de C++ Score

Obtenga las declaraciones vocales de la corona en orden, y combina los documentos de la corona con la respuesta de la voz, la pista de la voz y la declaración vocal de la corona. En la entrada común de los candidatos de generación de TypeScript, el CI 46239154777 de Ubuntu y MacOS pasaron a la lectura sin compresión, deflate y la rechazo de referencia de coro no resolto. Los impactos de identidad y los eventos de la canción en el conjunto de los resultados están fuera del alcance de verificación de este resumen C++.

<a id="cで主旋律トラックと主要歌詞文書を解決"></a>
## En C++, la principal melodía track y los principales lyrics se resuelven.

Añade primaryMelodyTrackId y primaryLyricDocumentId al resumen de los resultados del candidato, y coincide con el ID declarado. En caso de que no haya referencia, la entrada actualizada de Manifest Hash devolverá SDK.UNRESOLVED_RESOURCE. Correjo la falta de importación de hashlib del examen y restauré los archivos CI que se quedaron temporalmente vacíos en el momento de la edición de su contenido inmediato. El test original de Ubuntu y macOS fue aprobado en CI 46238810857. La versión C++ de Special Tracks se encuentra en el futuro.

<a id="macosでもネイティブsdkの候補ostfp読取を検証"></a>
## MacOS también verifica la lectura de OSTFP del SDK nativo.

Desempeñó el mismo trabajo de candidato nativo en tanto Ubuntu como macOS y logró con éxito en CI 46238151086. MacOS utilizó OpenSSL 3 para construir C++ Reader en CMake y analizó el resumen de los candidatos de OSTFP almacenados y deflatos y la desacuerda del hash Manifest. Rust realizó la interoperabilidad de los exámenes habituales y los candidatos de generación de TypeScript. En ambos idiomas se añade un registro de macOS.

<a id="c-readerがzipとして正常なscoreのハッシュ不一致を拒否"></a>
## C++ Reader rechaza la incompatibilidad de hash de los resultados normales como ZIP

Añadió un vacío a los resultados candidatos para mantener el contenido JSON y creó las entradas actualizadas de Deflate y ZIP CRC. El SHA-256 de Manifest no se actualizó y el C++ Reader de Linux no regresó a SDK.INVALID_MANIFEST para extraer resumen. El examen nativo de GitHub Actions 46237998121 pasó.

<a id="linuxでcパッケージreader全体をビルド実行"></a>
## En Linux, el paquete C++ Reader es un paquete completo.

En el CI 46237822887 de Ubuntu, los jonsons construyeron ejemplos y lectores de CMake usando el comité fijo 1.5.0, el sistema Zlib y OpenSSL 3. El candidato de la generación de TypeScript, OSTFP, y la versión recomprimida de Deflate, que mantiene el byte de sus miembros, descargaron las versiones, los nombres de canciones, PPQ, la lista de track y el número de clips con el original Score. La redacción y el examen de todo significado están fuera del alcance de esta evidencia.

<a id="cの素材識別をopenssl-3でlinuxに接続"></a>
## Identificar los activos en C++ con OpenSSL 3 para conectarse a Linux

En la configuración del paquete de C++, el lector selecciona CNG de Windows y OpenSSL Crypto de otros ambientes. En el CI 46237621338 de Ubuntu, el vuelo y binario 16 MiB superando SHA-256 y los miembros de la OSTFP de los candidatos a la generación de TypeScript coincidieron, confirmó el rechazo de los hashes de longitud equivocada. El conjunto de la construcción Linux del paquete CMake Reader, incluyendo jsoncons y zlib, no se ha realizado.

<a id="linuxでc17とtypescript候補ostfpのzip読取を照合"></a>
## En Linux, C++17 y TypeScript se pueden leer ZIP de OSTFP.

En Ubuntu CI 46237391416 se llevó a cabo el test de C++17 ByteSequence y almacenado ZIP, y los candidatos de la generación de TypeScript han superado el test de mantenimiento de bytes originales, directorios locales y centrales, anomalías de CRC y límites de entrada. La gama verificada en Linux es la capa ZIP portátil, y la verificación Manifest que utiliza la dependencia de Windows CNG y JSON externo está fuera de la tarea. Se registró la prueba en el tablo de respuesta.

<a id="linuxでrustプレビューとtypescriptの候補ostfpを照合"></a>
## Preview Rust en Linux y OSTFP para el candidato de TypeScript.

En Rust 1.85.1, 18 pruebas normales y 1 prueba de interoperabilidad individual que leía el OSTFP de los candidatos para la generación de TypeScript fueron exitosos. Los candidatos han mantenido ZIP, el resumen de los resultados, la ruta de visita de la sesión preparada y la prueba del paquete. El RustJob 141265607202 de GitHub Actions se ha registrado en la tabla correspondiente. El comité anterior 9ce59b3 también pasó la revisión de distribución aislada en Ubuntu y macOS, confirmando el rechazo de los extractos de puntuación para la revisión y los pases no registrados.

<a id="レビュー抽出後の修正と候補移行を通しで確認"></a>
## Revisión después de la extracción de los cambios y la transferencia de candidatos.

Se extrajo el resultado de la reserva de transición, se explicó y se modificó la voz intencionada en el ensayo y se creó un nuevo OSTFP que actualizó el SHA-256 con la vinculación del resultado. En ambos SDK, el replanificación se aprobó, la transición a los proyectos y candidatos, la revisión de las referencias de la canción y la restauración completa de la versión modificada de ZIP. También se ha mantenido el trabajo del ZIP original. En Windows, los dos test se han realizado con el SDK.

<a id="移行診断からレビュー用scoreを取得する手順を整備"></a>
## El diagnóstico de la transición para obtener el puntuación de la revisión.

A la guía de desarrolladores se añadió el plan-migración de la ubicación de diagnóstico, el procedimiento de extracción original y la revisión después de la edición. El diagnóstico al especificar los pases no listados se modificó a una declaración común de Score y se confirmó que no se puede crear salida en ambos CLI de Windows. Este caso se añadió a la revisión de distribución aislada.

<a id="移行保留時にレビュー用score原本を抽出"></a>
## En el momento de la transferencia, extraer el original de los resultados para la revisión.

Desde 5.4.0 OSTFP, que reservó la transición en la referencia de la canción, se le permitió obtener un bito completo de los resultados con el contrato de revisión existente y el CLI. En ambos exámenes se confirmó la coherencia original y el límite de extracción. Ambos Converter CLI reportaron el mismo identificador de entrada de puntuación y confirmó la negativa de la escritura de las fuentes de salida existentes en TypeScript CLI. A la audiencia de distribución aislada se añadió la extración y la negativa de CLI.

<a id="歌唱参照の移行診断に実フィールドのjson-pointerを追加"></a>
## Añadir JSON Pointer en el campo real a la diagnóstico de transición de referencia de canción

En la referencia de voz no resuelta de Arinamento y VocalPerformance, la prediagnóstico de transición de ambos SDK indica el campo objeto. En Windows, los testes específicos de TypeScript Building y ambos SDK han pasado y se ha comprobado que ambos Converter CLI devuelven /tracks/0/clips/0/vocalPerformances/0/voiceId. Este valor se ha añadido también a la evaluación de la distribución aislada.

<a id="隔離converterで歌唱参照の移行拒否を検証"></a>
## Converter aislado para comprobar la negativa de transición de la referencia de la canción

5.4.0 OSTFP no resolvido voces, los planes-migración de ambos convertidores y Migrate-draft devuelven el mismo código de identificación de activo, Score paso de diagnóstico, y agregaron a la audiencia de distribución los casos que mantendrán las entradas sin crear salida. La verificación CLI de Windows y el CI 46236144103 de Ubuntu y MacOS que utilizan SDK aislado han pasado.

<a id="未解決の歌唱参照を54移行前に診断"></a>
## 5.4 Diagnóstico antes de la transición de la referencia de canción no resuelta

5.4.0 Core y OSTFP sin Special Tracks se determinan antes de la transición con el mismo test de referencia que Validator. Las referencias no resueltas se reportan como vocal-references-unverified, y en OSTFP se mantiene el paso de puntuación y la diagnosis. Se han realizado 49 pruebas de tipo TypeScript y Python. Asegúrese de que ambos SDK se conservan en el paquete de conversión.

<a id="隔離validatorの歌唱参照回帰を両osで確認"></a>
## Confirmar la vuelta de referencia de la canción de Validator en ambos sistemas operativos

Añadimos casos independientes y OSTFP para 5.4.0 y el candidato 6.0.0 con una Voice sin resolver y sin Special Tracks. Los validadores de npm y wheel aislados coincidieron en código de salida, etapa y código de diagnóstico. Las auditorías completas de Ubuntu y macOS pasaron en la ejecución 46235513567 de GitHub Actions. La tabla de cobertura recoge esos resultados.
