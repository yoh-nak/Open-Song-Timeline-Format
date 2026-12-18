<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-025.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-025.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-025.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-025.md)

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

[Todos los registros](PROGRESS.md) · 2401–2500

<a id="モノラルトラックからステレオbusへの経路をvisit編集で保持する"></a>
## Conservar una pista mono conectada a un bus estéreo al editar una Visit

Se dirigieron una pista mono y otra estéreo al bus detector estéreo. Los hosts JavaScript y Python en Windows cotejaron 110 fotogramas del mismo OSTFP bajo duplicación unitaria y paneo central de potencia constante. Guardar y deshacer preservaron el número de canales y la ruta. Las conexiones directas a puertos de detector siguen requiriendo el mismo número de canales.

<a id="モノラルの検出用busをvisit編集で保持する"></a>
## Conservar un bus detector mono al editar una Visit

Se sumaron dos pistas mono en un bus mono y se aplicó recorte duro después de la suma. Las referencias JavaScript y Python en Windows cotejaron 110 fotogramas y comprobaron ambas tomas y el bypass. Silenciar una pista en la repetición conservó la señal de la otra. Guardar y deshacer preservaron los WAV y la ruta.

<a id="sendのゲインと有効状態をvisit編集で保持する"></a>
## Conservar la ganancia y el estado de activación del envío al editar una Visit

Se verificó un envío guardado como deshabilitado y activado durante la reproducción. En los Source Ticks originales, se activó al saltar y se desactivó al comenzar la repetición. Las referencias JavaScript y Python en Windows cotejaron 110 fotogramas estéreo con ganancia escalonada y lineal. Guardar la selección borrada conservó ambas líneas y deshacer restauró el OSTFP original.

<a id="sendで検出用busへ送る経路をvisit編集で保持する"></a>
## Conservar un envío al bus detector al editar una Visit

La salida principal de la pista siguió conectada al máster y su envío alimentó el bus detector. Las referencias JavaScript y Python en Windows cotejaron 110 fotogramas estéreo. La ganancia del envío se aplicó en ambas tomas. El fader y paneo de la pista solo se aplicaron al envío posterior al fader. Silenciar la pista o deshabilitar el envío quitó su contribución. Guardar y deshacer preservó el envío y la salida principal separada.

<a id="入れ子のbusを通る検出経路をvisit編集で保持する"></a>
## Conservar buses detectores anidados al editar una Visit

Se sumaron dos pistas en un bus interno y se aplicó recorte duro antes de combinar con la tercera en el bus exterior. El fader, paneo y silencio del bus interno solo afectaron a esa rama. Las referencias JavaScript y Python en Windows cotejaron 110 fotogramas estéreo, guardar y deshacer, y conservaron la automatización interna. Se rechazó la realimentación.

<a id="3本以上のトラックが入る検出用busをvisit編集で保持する"></a>
## Conservar un bus detector alimentado por tres o más pistas al editar una Visit

Se conectaron tres pistas directamente a un bus detector. La tercera solo contribuyó al canal derecho y silenciarla restauró la referencia de dos entradas. Los hosts JavaScript y Python en Windows verificaron el silencio explícito en la repetición, guardar y deshacer, y dos compresores con tomas distintas del mismo bus. Se rechazaron las rutas que superan el límite de comprobaciones.

<a id="検出用busで合流後にかけるエフェクトをvisit編集で保持する"></a>
## Conservar los efectos del bus detector después de la suma al editar una Visit

Se aplicó recorte duro al bus detector después de sumar dos pistas. JavaScript y Python en Windows cotejaron 110 fotogramas estéreo y comprobaron que el resultado difiere del recorte por separado. El efecto llegó a ambas tomas. La ganancia y el paneo solo afectaron a la toma posterior al fader. Guardar la selección borrada preservó la ruta y el grafo, y deshacer restauró el OSTFP original.

<a id="bus入力の直列エフェクトをvisit編集で保持する"></a>
## Conservar los efectos en serie de una entrada del bus en las ediciones de Visit

Se colocaron la ganancia y el recorte duro en serie en una pista con salida directa al bus. Invertir el orden cambió la señal del detector. El bypass de la ganancia coincidió con el control que solo usa recorte duro. JavaScript y Python en Windows cotejaron 110 fotogramas estéreo y preservaron el orden y los grafos al guardar la selección de la repetición borrada. Deshacer restauró el OSTFP original.

<a id="bus入力のfirで参照wavとフィルター履歴を保持する"></a>
## Conservar el WAV enlazado y el historial del FIR en una entrada del bus

Se enlazó un WAV de dos coeficientes distintos por canal al FIR de una pista que alimenta el bus. Las referencias JavaScript y Python en Windows cotejaron 110 fotogramas estéreo a través del salto y la repetición. Al silenciar esa pista en la repetición, el FIR utilizó su muestra anterior durante un fotograma más y la otra pista siguió sonando. Guardar y deshacer el borrado de la selección preservan los bytes y el enlace WAV. El editor rechaza un enlace ausente o un presupuesto excedido.

<a id="bus入力のエフェクトとフェーダーの順番をvisit編集で保持する"></a>
## Conservar el orden de efectos y fader en las entradas del bus al editar una Visit

Una pista de audio con salida directa al bus puede usar un efecto Portable DSP compatible. Las referencias JavaScript y Python en Windows cotejan 110 fotogramas estéreo con recorte duro, ganancia y paneo de pista y suma del bus, en ese orden. Borrar la selección de la repetición conserva el grafo y los ajustes del efecto. Deshacer restaura el OSTFP original.

<a id="busへ入力するトラックのゲインとパンをvisit編集で保持する"></a>
## Conservar la ganancia y el paneo de las entradas del bus al editar una Visit

Se aplicó automatización escalonada y lineal de una pista de audio antes de la suma del bus y se comprobó que solo cambia la contribución de esa pista en ambas tomas del detector. Los hosts JavaScript y Python en Windows cotejaron 110 fotogramas estéreo. Al borrar la selección de la repetición, ambos SDK generaron candidatos idénticos. Deshacer restauró el OSTFP original byte a byte.

<a id="busのゲインとパンのオートメーションをvisit編集で保持する"></a>
## Conservar la automatización de ganancia y paneo del bus al editar una Visit

Se cotejó la automatización escalonada y lineal de ganancia y paneo en un bus conectado directamente a la cadena lateral usando los Source Ticks originales. Los hosts JavaScript y Python en Windows cotejaron 110 fotogramas estéreo y confirmaron que los controles solo se aplican después del fader. Borrar la selección de la repetición generó archivos idénticos conservando ambas líneas y los recursos. Deshacer restauró los bytes originales.

<a id="busのフェーダー前の信号とミュートの扱いを検証する"></a>
## Verificar la señal anterior al fader y el silencio del bus

La edición de Visit ya conserva la toma anterior al fader de un bus alimentado directamente por dos pistas. Los hosts de referencia JavaScript y Python en Windows cotejaron 110 fotogramas estéreo y verificaron que la ganancia y el paneo del bus solo afectan a la toma posterior al fader. Silenciar el bus cortó la salida al máster. La señal del detector se conservó o se cortó según la conexión. La selección de la repetición pudo borrarse y guardarse con la conexión que conservaba la señal. Deshacer restauró el OSTFP original.

<a id="bus経由のサイドチェーンを保ったままvisitのテイクを編集する"></a>
## Editar una toma de Visit conservando la cadena lateral del bus

La edición de Visit puede borrar la selección de una toma repetida o establecer silencio explícito cuando dos pistas estéreo salen directamente a un bus. En Windows, los candidatos de JavaScript y Python coinciden byte a byte. Al borrar la selección, el detector y la salida del compresor coinciden con la toma predeterminada guardada. Guardar con control de revisión y deshacer restaura el OSTFP original exacto. Se rechazan los buses anidados.

<a id="2本のオーディオトラックからbus経由でサイドチェーンへ送る"></a>
## Enviar dos pistas de audio a la cadena lateral a través de un bus

Un OSTFP guardado dirige dos pistas a un bus y envía la señal posterior al fader al detector. Cambiar una toma en la repetición modifica la detección. Al silenciarla se conserva la señal de la otra pista. Los hosts JavaScript y Python en Windows cotejaron el detector y la salida en los 110 fotogramas estéreo. En esa prueba, la API de Visit aún rechazaba borrar la selección en esta ruta.[Prueba de reproducción](../../../../tools/check_production_wave_binding.py)

<a id="線形オートメーションの最初と最後の制御点を検証する"></a>
## Verificar el primer y último punto de la automatización lineal

Se aplica el panorama guardado antes del primer punto y se mantiene el último valor del fader después del último punto. En los 110 cuadros, incluidos el salto y la repetición, los anfitriones verificaron que el panorama no cambia antes del primer punto y que el fader no cambia después del último. Guardar, reabrir y deshacer conserva ambas pistas.

<a id="線形フェーダーとパンをvisitのフレームで照合する"></a>
## Verificar el fader y el panorama lineales en cada cuadro de Visit

Los anfitriones relacionaron cada cuadro de salida con su Source Tick original y comprobaron la ganancia y el panorama lineales. Después de un salto, la curva usa el tiempo de destino. La repetición comienza en el tiempo que corresponde a su primer cuadro de salida. Guardar, reabrir y deshacer la eliminación de la selección Comp conservó ambas pistas.

<a id="段階式フェーダーとパンを同じサイドチェーンで使う"></a>
## Usar fader y panorama por pasos en la misma fuente de cadena lateral

Los anfitriones evaluaron el panorama y el fader en el Source Tick original de cada Visit. Donde el fader pasa de media ganancia a ganancia unitaria, la señal posterior al fader duplica la amplitud del control con solo panorama. Las señales anteriores al fader coinciden. Quitar la selección, guardar y deshacer conserva ambas pistas.

<a id="visitの元の時刻でサイドチェーンのパンを評価する"></a>
## Evaluar el panorama de la cadena lateral en el Source Tick original de cada Visit

Se evaluó el panorama por pasos en el Source Tick original de cada pasada. Un salto de reproducción aplica el valor intermedio y la repetición vuelve al valor inicial. El cambio afecta a la toma posterior al fader. Quitar la selección, guardar y deshacer conservó la automatización.

<a id="保存したパンをサイドチェーンの読み取り結果に加える"></a>
## Exponer el panorama guardado al inspeccionar la cadena lateral

La lectura de la cadena lateral devuelve el panorama guardado de origen. Los anfitriones de referencia verificaron que desplazar el panorama hacia la derecha reduce solo el nivel izquierdo posterior al fader, y que el panorama y el fader no afectan a la señal anterior al fader. Quitar y deshacer la selección de Visit conservó el panorama guardado.

<a id="左右別のwav係数でサイドチェーンを処理する"></a>
## Procesar una cadena lateral con coeficientes WAV distintos a izquierda y derecha

Ambos SDK leyeron una ventana WAV estéreo como coeficientes FIR separados y compararon la convolución por canal y la ganancia común del compresor. La prueba cubrió quitar la selección por Visit, el silencio y la conservación del WAV y de la ruta al guardar y deshacer. Se rechazó editar cuando se entregó un WAV mono para coeficientes estéreo separados.

<a id="wavの指定フレームを使うサイドチェーンのfir"></a>
## Usar una ventana de cuadros WAV para el FIR de cadena lateral

Leer como coeficientes FIR dos cuadros interiores de un WAV guardado en el OSTFP reprodujo la salida en línea. Guardar la eliminación de la selección de Visit conservó los bytes del WAV. La edición se rechazó cuando el rango de cuadros, la frecuencia de muestreo o el número de canales no coincidía con la declaración.

<a id="ostfp内の係数ファイルを使うサイドチェーンのfir"></a>
## Usar un archivo de coeficientes de OSTFP para el FIR de cadena lateral

Un archivo de coeficientes referenciado por el Manifest produjo la misma señal del detector y salida del compresor que los coeficientes en línea. Guardar la eliminación de la selección de Visit conservó los bytes del archivo, y Deshacer restauró el OSTFP original. La edición rechazó un enlace ausente, un número de coeficientes incoherente y un coeficiente no finito.

<a id="firを経由するサイドチェーンでvisitの境目を検証する"></a>
## Verificar los límites de Visit con un FIR en la fuente de cadena lateral

Ambos SDK coincidieron en el audio del detector de un FIR de dos coeficientes. La muestra anterior contribuyó en el salto de reproducción y en el límite de repetición. Cuando la segunda Visit se silenció, esa contribución solo quedó en su primer cuadro. Se comprobó guardar, reabrir y deshacer la eliminación de la selección, y rechazar los coeficientes que excedían el límite de verificación.

<a id="送信元のハードクリップとフェーダーの順序を検証する"></a>
## Verificar el orden del recorte duro y el fader de la fuente

La ruta verificada aplica la ganancia fija, el recorte duro y el fader en ese orden antes de enviar la señal al detector del compresor. Invertir los efectos o aplicar primero el fader cambia la señal del detector. Quitar la selección Comp de la segunda Visit conserva el orden de los dispositivos y la ruta guardada.

<a id="固定ゲインを通るサイドチェーンのvisit編集"></a>
## Editar una Visit con una fuente de cadena lateral de ganancia fija

La ganancia fija de la fuente se aplicó en las tomas anterior y posterior al fader. Los anfitriones de referencia comprobaron la ganancia de 4×, el fader ajustado a la mitad y el bypass. También guardaron, reabrieron y deshicieron la eliminación de la selección Comp de la segunda Visit.

<a id="左右で異なる検出信号を使うサイドチェーンのvisit編集を検証する"></a>
## Comprobar la edición por Visit con señales de cadena lateral distintas a izquierda y derecha

El detector estéreo alcanza su mayor pico en el canal izquierdo durante la primera Visit y en el derecho durante la segunda. Ambos SDK coincidieron en los 110 cuadros y aplicaron a ambos canales la misma ganancia, calculada a partir del mayor pico de cada cuadro. La prueba cubrió la eliminación de la selección de la segunda Visit, el silencio, el guardado y la operación Deshacer. Ambos SDK rechazaron la edición cuando una ruta mono estaba conectada al detector estéreo.

<a id="サイドチェーン付きのvisit別comp指定を解除する"></a>
## Eliminar una selección Comp por Visit con cadena lateral guardada

Quitar la selección Comp de la segunda pasada conserva el envío de otro Audio Track al compresor. El guardado y la operación Deshacer mantienen la ruta. La prueba verifica el cambio de la señal del detector y de la salida en la segunda pasada. La edición se rechaza si la conexión obligatoria del detector está desactivada.

<a id="外部の検出信号でportable-dspコンプレッサーを実行する"></a>
## Ejecutar un compresor Portable DSP con una señal de detector externa

El renderizador en serie acepta ahora un ID de puerto y PCM para el detector. Los anfitriones usaron la señal derivada de la Visit y cotejaron los 110 cuadros de salida entre SDK. Ambos rechazaron un puerto incorrecto, una longitud distinta y una entrada obligatoria ausente. Una muestra no finita produjo solo los cuadros completos anteriores al fallo.

<a id="visitごとにサイドチェーンへ送る検出信号を確認する"></a>
## Verificar la señal enviada al detector de cadena lateral en cada Visit

Los anfitriones de referencia siguieron la conexión guardada hasta el puerto detector del compresor Portable DSP en otro Audio Track. Prepararon la entrada a partir del WAV seleccionado para cada Visit y compararon las tomas antes y después del fader, el seguimiento del silencio del canal, una conexión desactivada y el silencio en la segunda Visit. Los 110 cuadros del detector coincidieron entre SDK en todos los casos.

<a id="エフェクトチェーン付きのvisit別comp編集を保存undoする"></a>
## Guardar y deshacer una edición de Comp por Visit con una cadena de efectos

Los anfitriones de referencia previsualizaron y guardaron la eliminación de una selección de Comp en un OSTFP con una cadena de cuatro ranuras. Al deshacer, recuperaron el OSTFP exacto anterior. Ambos reabrieron cada resultado, incluido el caso en que una edición concurrente de silencio tuvo prioridad, y comprobaron el orden de los dispositivos, el bypass, las referencias DSP y los 110 cuadros PCM.

<a id="visit再生でエフェクトの順序とバイパスを保持する"></a>
## Conservar el orden y el bypass de los efectos al reproducir una Visit

Al editar un Comp por Visit en un Audio Track con ganancia, recorte duro y FIR se conservaron el orden y el bypass guardados. Ambos anfitriones procesaron en ese orden y dejaron pasar el audio por la ranura en bypass. Coincidieron los 110 cuadros y la salida cambió al invertir el orden o desactivar el bypass.

<a id="繰り返すvisitの全区間を保存済みのfirに通す"></a>
## Procesar las dos Visit repetidas con el FIR guardado

Los anfitriones de referencia usaron un reloj de salida continuo para las dos Visit y pasaron la toma de ambiente seleccionada por el FIR guardado de dos coeficientes. Comprobaron que la muestra anterior contribuye a la salida del FIR en el corte y en el punto de repetición. Al mezclar la pista estéreo sin procesar, los 110 cuadros PCM coincidieron entre SDK para la toma predeterminada, la alternativa, el silencio y la selección eliminada.

<a id="audio-trackのportable-dspエフェクトを保持してvisitを編集する"></a>
## Editar una Visit conservando el efecto Portable DSP de un Audio Track

Ya es posible asignar un Comp, guardar silencio explícito o quitar la selección de una Visit con un efecto Portable DSP asignado a un Audio Track. Los anfitriones resuelven el dispositivo y el grafo guardados y pasan al FIR un cuadro del WAV seleccionado al inicio de la Visit. Ambos SDK coinciden en las salidas predeterminada, alternativa y silenciosa y rechazan la edición si el ancho del grafo difiere del de la pista.

<a id="fir素材と証跡を保持してvisit別compを保存undoする"></a>
## Guardar y deshacer una edición de Comp por Visit conservando el recurso FIR y la evidencia

Los anfitriones de referencia guardaron y deshicieron una edición revisada de Comp por Visit en un OSTFP con un FIR de WAV fijo. Ambos reabrieron el cambio guardado, el archivo restaurado y la edición concurrente, y comprobaron el Comp, el recurso FIR y la salida. Una referencia obsoleta a Production en el documento DSP impidió reabrir el paquete incluso después de actualizar la evidencia.

<a id="独立したportable-dspグラフを保持してvisitを編集する"></a>
## Editar una Visit y conservar los grafos Portable DSP independientes

Asignar o quitar un Comp por Visit funciona en OSTFP con un grafo de ganancia o FIR con una entrada principal y sin conexión a un dispositivo de Production. Ambos SDK ejecutaron un FIR con un núcleo WAV fijo y comprobaron que la referencia y las muestras de salida se mantienen. El escritor rechaza grafos con entradas de cadena lateral o sin la referencia requerida a Production.

<a id="スコアを対象とするexpressionレーンを保持してvisitを編集する"></a>
## Editar una Visit conservando las pistas Expression del Score

Asignar o quitar un Comp por Visit funciona en OSTFP con pistas Expression que usan Source Ticks y se dirigen a la canción o a pistas Core. Ambos SDK leyeron las pistas antes y después de la edición y verificaron los mismos destinos y valores interpolados. Las pistas que hacen referencia directa a regiones de audio necesitan un contrato de edición que tenga en cuenta su dependencia de la salida activa.

<a id="visit別compの変更を証跡付きで保存undoする"></a>
## Guardar y deshacer una edición de Comp por Visit con evidencia del paquete

En un OSTFP con evidencia del paquete, el SDK conserva en el historial el archivo revisado y vuelve a emitir evidencia para el Manifest creado al asignar o quitar un Comp. Las pruebas comprobaron la referencia a Production en el documento adjunto y recuperaron los bytes exactos del archivo anterior mediante guardar y deshacer en ambos anfitriones de referencia. También comprobaron la ausencia de revisión y los ID de evidencia incompletos.

<a id="付随文書を保持してvisit別compを指定解除する"></a>
## Asignar o quitar un Comp por Visit y conservar los documentos adjuntos

Asignar y quitar un Comp por Visit funciona en OSTFP cuyos documentos Expression y Portable DSP solo declaran recursos. Se actualizan los hashes existentes que fijan Production. Los documentos adjuntos sin esa referencia conservan sus bytes originales. Ambos SDK generaron un OSTFP idéntico y conservaron el recurso compartido, el Score y los WAV.

<a id="visitの無音指定を保存済みプロジェクトで解除undoする"></a>
## Guardar y deshacer la eliminación del silencio explícito en una Visit

Los anfitriones de referencia en JavaScript y Python usaron la API pública para previsualizar la eliminación del silencio explícito y guardaron el candidato en SQLite. La segunda Visit reprodujo la toma de ambiente predeterminada tras guardar. Deshacer restauró el OSTFP original y la selección de silencio. Si ya se había guardado otra toma, los anfitriones rechazaron las solicitudes obsoletas de guardar y deshacer. Cada resultado conservó el Comp de la primera Visit y coincidió en los 110 cuadros PCM estéreo.

<a id="sdkからvisit別のcompを指定解除する"></a>
## Asignar o quitar un Comp por Visit desde el SDK

Las API públicas de TypeScript y Python preparan otro Comp o silencio explícito para una Visit. Quitar la selección vuelve a la opción predeterminada del Take Group. Ambos SDK generaron archivos OSTFP idénticos y conservaron la selección de la otra Visit y los WAV. Quedan pendientes la edición con dispositivos o documentos adjuntos y la verificación en un DAW independiente.

<a id="sdk内部でvisit別のcomp選択を書き込む"></a>
## Escribir una selección de Comp por Visit dentro del SDK

Los escritores internos de TypeScript y Python comprueban el OSTFP revisado y preparan un candidato que guarda otro Comp o silencio explícito para una Visit. Las pruebas cubrieron la primera selección, la incorporación de una para otra Visit y el reemplazo de una selección guardada. Repetir un valor ya explícito devuelve el OSTFP original. El escritor abarca Production Session sin dispositivos ni documentos adjuntos. Quedan pendientes la API pública y la edición con documentos adjuntos.

<a id="visit別のcomp選択をプレビュー保存undoする"></a>
## Previsualizar, guardar y deshacer una selección de Comp por Visit

El anfitrión de referencia en Python preparó un candidato que usa otra toma de ambiente solo en la segunda Visit, a partir de un OSTFP que usa la toma predeterminada en ambas. Las pruebas con SQLite comprobaron que la vista previa conservó el estado guardado, que las solicitudes de guardado y deshacer obsoletas se rechazaron tras una edición concurrente y que deshacer restauró el archivo anterior byte por byte. JavaScript abrió el candidato y su historial, conservó el plan de reproducción de la primera Visit y ambos WAV, y coincidió en los 110 cuadros PCM. El caso de prueba escribe esta edición. Quedan pendientes un escritor general en el SDK y la verificación en un DAW independiente.

<a id="繰り返しの二回目だけ別のルームテイクを使う"></a>
## Usar una toma ambiente distinta solo en la segunda visita

Una selección de Comp guardada por visita reprodujo otra toma ambiente solo en la segunda visita. Ambos SDK conservaron la salida de la primera visita, la compilación predeterminada fuera de la visita y los dos WAV. Los anfitriones de referencia coincidieron en los 110 cuadros PCM estéreo.

<a id="繰り返しの二回目だけルーム音声を無音にする"></a>
## Silenciar el audio ambiente solo en la segunda visita

La selección guardada por visita en el grupo de tomas produjo audio estéreo y ambiente en la primera visita, y solo estéreo en la segunda. Los primeros 55 cuadros coincidieron con la repetición ordinaria y se conservaron los bytes del WAV ambiente.

<a id="繰り返すvisitで出力サンプルの時刻を引き継ぐ"></a>
## Mantener el reloj de muestras al repetir una visita

Se reprodujeron dos veces los mismos intervalos de audio. Ambos SDK devolvieron los mismos rangos y fases de origen para cada visita. Los anfitriones de referencia conservaron un reloj de salida continuo. Coincidieron los 110 cuadros PCM estéreo, incluido el inicio fraccionario de la segunda visita.

<a id="有限visitの途中で飛んでも元のフェードを保持する"></a>
## Conservar el fundido original a través de un corte en una visita finita

Se comprobó el PCM tras reabrir una visita finita que omite un Tick de origen. Ambos anfitriones conservaron las posiciones originales y la fase fraccionaria a través del corte, y produjeron los mismos 55 cuadros sin reiniciar el fundido.

<a id="テンポ変更の途中にあるフェードをサンプル単位で照合する"></a>
## Comparar muestras del fundido durante un cambio de tempo

Los anfitriones de referencia de ambos SDK renderizaron un fundido de entrada estéreo que pasa de 128 a 96 BPM. Coincidieron los 86 cuadros PCM estéreo a 48 kHz. Las muestras alrededor del cambio de tempo, el cambio de pendiente del fundido y el cuadro final coincidieron con lo esperado.

<a id="重なる音声リージョンのフェードをpcmで照合する"></a>
## Comparar en PCM los fundidos de regiones solapadas

Se volvieron a abrir las dos regiones después del movimiento y se sumaron con sus fundidos lineales guardados. JavaScript y Python coincidieron en los 47 cuadros PCM estéreo a 48 kHz. Las muestras cerca del inicio, el cambio de pendiente y el final coincidieron con los valores esperados.

<a id="重なる音声リージョンの移動でフェード設定を保持する"></a>
## Conservar los fundidos al mover regiones de audio solapadas

Ambos SDK conservaron los fundidos y WAV al mover dos regiones ordinarias al mismo intervalo. Un fundido total más largo que la región fue rechazado con un puntero al campo correspondiente. También se rechazó una región gestionada por un grupo de tomas.

<a id="テンポ変更をまたぐリージョン移動を保存してundoする"></a>
## Guardar y deshacer un movimiento de región que cruza un cambio de tempo

Se movió la región a través de un cambio de 128 a 96 BPM. Ambos SDK coincidieron en las posiciones exactas de cuadros y en el PCM recortado. Los anfitriones de referencia comprobaron el guardado por revisión, el rechazo de una confirmación obsoleta y la recuperación mediante deshacer.

<a id="音声リージョンの開始位置を移動する"></a>
## Mover el inicio de una región de audio

Ambos SDK pueden preparar un nuevo inicio en Ticks de origen conservando el recorte WAV y la duración de la región. En la prueba a 48 kHz, la fuente mono pasó del cuadro 11250 al 5625 y la salida estéreo se conservó.

<a id="付随文書の参照更新と証拠の再発行を一度に照合する"></a>
## Comprobar juntas las referencias de los documentos adjuntos y la nueva evidencia

Un solo recorte actualizó la referencia de Expression a Production y conservó byte por byte el documento DSP sin referencia a Production. Ambos SDK verificaron la nueva evidencia frente a las declaraciones actualizadas del Manifest y recuperaron el OSTFP anterior mediante el ID de historial.

<a id="切り出し後にexpressionとdspのproduction参照を更新する"></a>
## Actualizar las referencias a Production de Expression y DSP tras un recorte

Para documentos Expression y Portable DSP con solo declaraciones de recursos, el recorte actualiza las referencias a Production y las huellas del Manifest. Ambos SDK reabrieron el paquete y comprobaron el recurso compartido y los bytes WAV originales. Una pista de expresión escrita requiere una revisión aparte y se rechaza en esta operación.

<a id="切り出しのプレビューと確定を同じ改訂に結び付ける"></a>
## Vincular la vista previa y la confirmación del recorte a la misma revisión

Los anfitriones de referencia de ambos SDK comprobaron que la vista previa conserva los datos guardados. Si se guarda primero otra edición del mismo OSTFP, rechazan la confirmación obsoleta. Al repetir una solicitud confirmada, devuelven el recibo original sin modificar la revisión actual.

<a id="音声リージョンの切り出しを公開sdkから準備する"></a>
## Preparar un recorte de audio con el SDK público

Ambos puntos de entrada del SDK preparan un OSTFP con un nuevo recorte de un WAV enlazado. Se probaron ediciones con evidencia revisada y ediciones ordinarias sin añadir historial. El anfitrión controla la confirmación del candidato y deshacer.

<a id="音声リージョンの切り出しをsdk内部で保存候補にする"></a>
## Preparar el recorte de una región de audio en el SDK

Ambos SDK preparan internamente el recorte de un WAV PCM enlazado en Production sin dispositivos. Actualizan los dos campos en cuadros y sus datos de verificación, y vuelven a abrir el paquete. Rechazan una fuente obsoleta, la falta de revisión y un recorte fuera de rango. Si el recorte coincide con el anterior, devuelven los bytes originales.

<a id="片方の音声リージョンだけを切り詰めて再読込する"></a>
## Acortar el recorte de una región de audio y volver a abrir el proyecto

El anfitrión de referencia redujo el recorte mono de cuatro cuadros a tres. Ambos SDK volvieron a abrir el paquete y verificaron que se conservaban la posición y el PCM estéreo, con los cambios esperados en la muestra inicial y el final de la salida mono. El anfitrión de Python también comprobó el guardado y deshacer por revisión.

<a id="再読込した二つのwavから48-khzのpcmを照合する"></a>
## Comparar PCM de 48 kHz a partir de dos WAV reabiertos

Se reabrió el OSTFP con los dos enlaces y se renderizaron los recortes guardados. La referencia mantiene la muestra anterior al convertir la frecuencia y envía la señal mono a ambos canales. Las dos ejecuciones produjeron PCM estéreo idéntico byte por byte, incluido el silencio entre las fuentes.

<a id="束縛した二つのwavの配置を再読込する"></a>
## Reabrir las ubicaciones de los dos WAV enlazados

Ambos SDK instalados reabrieron el OSTFP y comprobaron en una lectura el canal, el recorte y la ubicación temporal de una fuente estéreo de 44,1 kHz y otra mono de 48 kHz. Antes del segundo enlace, la misma solicitud informó de una fuente sin resolver.

<a id="二つのwavを順に束縛して各段階を復元する"></a>
## Enlazar dos WAV en secuencia y recuperar cada etapa

En Windows, ambos SDK distribuidos enlazaron dos WAV por separado al mismo OSTFP. La evidencia final incluyó ambos enlaces, y cada archivo anterior a la edición se recuperó byte por byte mediante su ID de historial.

<a id="wav束縛の保存とundoでホスト改訂を照合する"></a>
## Comprobar la revisión del anfitrión al guardar y deshacer un enlace WAV

En Windows, ambos SDK distribuidos volvieron a abrir un OSTFP guardado en SQLite y restauraron los bytes anteriores a la edición desde el historial. Un guardado o deshacer tardío conservó la revisión y los datos confirmados primero. Queda verificarlo en un DAW real.

<a id="wav束縛後のostfpを別ファイルに保存して復元する"></a>
## Guardar y recuperar el OSTFP tras enlazar un WAV

Se enlazó un WAV externo y se guardó con otro nombre. El ID de historial seleccionado recuperó el OSTFP original byte por byte. En Windows se rechazaron un destino existente y un ID de historial desconocido. El siguiente paso es verificar el guardado y deshacer del anfitrión con control de revisión.

<a id="元の証拠を履歴に残してwavを束縛する"></a>
## Vincular un WAV y conservar la evidencia original en el historial

Al indicar los ID de historial y evidencia, el candidato conserva el OSTFP anterior y crea evidencia del paquete que referencia el WAV añadido. La reproducibilidad queda como desconocida y la evidencia original puede recuperarse del historial.

<a id="履歴内の証拠を保持してproduction-wavを束縛する"></a>
## Vincular un WAV de Production conservando la evidencia histórica

Ambos SDK restauraron el ZIP histórico exacto con su evidencia original tras vincular un WAV. La operación rechaza la evidencia adjunta al paquete actual porque requiere una revisión independiente.

<a id="expressionとportable-dspを保持してwavを束縛する"></a>
## Vincular un WAV conservando Expression y Portable DSP

Un OSTFP con Musical Expression y Portable DSP puede incorporar el WAV original de Production. El candidato conserva ambos documentos adjuntos, sus anclajes de Production y Score y los vínculos de recursos compartidos.

<a id="プラグインを使わずにproduction-wavの束縛を検証する"></a>
## Verificar el vínculo WAV de Production en un proyecto sin complementos

En un OSTFP con dos recursos sin vincular, se vincula solo el WAV estéreo a 44,1 kHz. El otro recurso permanece sin vincular. Al reabrir el proyecto, la región de audio resuelve la frecuencia de muestreo y el número de tramas guardados. En la prueba anterior de vinculación CLAP, las salidas de Linux y Windows en GitHub coincidieron en las 3000 tramas estéreo reabiertas de cada estado de la ruta.

<a id="元のproduction-wavを両sdkで再束縛する"></a>
## Vincular el WAV original de Production en ambos SDK

El SDK vincula un WAV original facilitado expresamente a un recurso Production sin vincular. La prueba CLAP cotejó los miembros de los candidatos de ambos SDK y reabrió el audio original.

<a id="clapの検出用wavを明示的に再束縛する"></a>
## Volver a vincular explícitamente el WAV del detector CLAP

Se suministra de forma explícita el WAV original. Se comprueban su hash y metadatos antes de añadir el vínculo del manifiesto. La ruta desactivada sigue desactivada y la activa reproduce el audio original de detección. En la prueba anterior de ganancia, Linux y Windows coincidieron tras guardar y deshacer.

<a id="素材がない無効なclap経路のゲインを保存してundoする"></a>
## Guardar y deshacer la ganancia de una ruta CLAP desactivada con origen sin vincular

Se verifica la vista previa, el guardado, la reapertura y la reversión de un cambio de ganancia en la ruta desactivada. El origen sigue sin vincular y el audio coincide tras guardar y deshacer. En la prueba anterior a 44,1 kHz, las reaperturas de GitHub en Linux, macOS y Windows coincidieron byte a byte en las 3000 tramas estéreo.

<a id="素材がない無効なclap検出経路を再オープンする"></a>
## Reabrir un detector CLAP desactivado con un origen sin vincular

El OSTFP conserva los identificadores de región y recurso y omite el WAV del detector y su vínculo en el manifiesto. Con la ruta desactivada, la salida principal coincide con la del caso con WAV. Al habilitarla, se rechaza la reproducción porque el recurso de origen no está vinculado. En la prueba anterior con WAV, las salidas de Linux y Windows en GitHub coincidieron en las 3000 tramas.

<a id="無効にしたclap検出経路を再オープンする"></a>
## Reabrir una ruta de detección CLAP desactivada

Se guarda el proyecto con la ruta de cadena lateral desactivada y el canal de origen sin silenciar. Al reabrirlo se coteja la ruta guardada con el puerto y se pasa una señal de detector silenciosa al compresor. La señal principal estéreo se conserva. En la prueba anterior de política de silencio, los resultados de GitHub de Linux y Windows coincidieron byte a byte en las 3000 tramas estéreo reabiertas de cada política.

<a id="clapの検出経路がミュートに追従する設定を検証する"></a>
## Verificar si el detector CLAP sigue el silencio del origen

Se usan dos proyectos OSTFP con el canal de origen silenciado y se cambia solo followMute en la ruta post-fader. Si la ruta sigue el silencio, el detector queda en silencio. La ruta independiente mantiene la misma salida estéreo que antes de silenciar el origen. En la prueba anterior de GitHub, las 3000 tramas estéreo reabiertas de cada toma coincidieron byte a byte en Linux y Windows.

<a id="clapのプリポストフェーダーを再オープンで照合する"></a>
## Verificar las tomas pre-fader y post-fader de CLAP tras reabrir

Se mezclan las mismas regiones y la ganancia de la ruta reduce la amplitud a la mitad. La toma post-fader también aplica la ganancia del canal de origen y vuelve a reducir la amplitud a la mitad. Los dos anfitriones de referencia y el proceso de reapertura verifican ambas salidas. En la prueba anterior de GitHub a 44,1 kHz, las exportaciones de Linux y Windows coincidieron en la solicitud de reapertura y en las 3000 tramas estéreo, byte a byte.

<a id="保存したリージョンゲインでclapを再生する"></a>
## Reproducir CLAP con la ganancia guardada de región

Se reduce a la mitad la amplitud de la región principal y de la región posterior del detector. La región anterior del detector se mezcla con ganancia unitaria. Al reabrir el proyecto se aplican las ganancias guardadas y se comprueban los hashes de los recortes y el audio resultante.

<a id="441-khzで主入力と検出入力を再生する"></a>
## Reproducir la entrada principal y el detector a 44,1 kHz

Se añadió un OSTFP con WAV a 44,1 kHz. Los dos anfitriones de referencia usan la misma frecuencia para los archivos de origen y el procesamiento CLAP y comparan las posiciones de las regiones y la liberación de 50 ms. También se verifica el audio reabierto en otro proceso. La comparación entre plataformas también comprueba la solicitud de reapertura a 44,1 kHz y el PCM de salida. La verificación anterior de distribución en GitHub se detuvo antes de la comparación CLAP porque el enlace al ejemplo de API apuntaba a una línea antigua. Se regeneraron las referencias de TypeScript y JavaScript.

<a id="別プロセスで開き直したclap出力をos間で照合する"></a>
## Comparar la salida CLAP reabierta en procesos separados entre sistemas

Se añadieron a la comparación de Linux, macOS y Windows los resultados de reabrir la entrada principal y el detector nativos en otro proceso. El verificador reconstruye la solicitud a partir del OSTFP original y comprueba su hash, las disposiciones de entrada y el audio de salida.

<a id="音声のレイアウトを明記して別プロセスで開き直す"></a>
## Reabrir el proyecto en un proceso separado con disposiciones de audio explícitas

Se añadieron la frecuencia de muestreo y el orden de canales a la observación de CLAP. Un adaptador de referencia separado reabre el OSTFP con una solicitud de entrada principal izquierda-derecha y detector mono. La prueba comprueba la observación de entrada y el audio de salida y rechaza el orden estéreo invertido.

<a id="clapのステレオ主入力を保存した位置に配置する"></a>
## Colocar la entrada principal estéreo de CLAP en su posición guardada

La prueba de posiciones fraccionarias lee la entrada principal con la misma API de posición que el detector y genera silencio fuera del intervalo guardado. Registra el recorte y la señal mezclada de cada entrada y verifica ambos sin conexión junto con la salida de audio.

<a id="ネイティブリージョンの配置を一括で取得する"></a>
## Consultar en lote las posiciones nativas de las regiones

Ambos SDK consultan varias posiciones en una llamada. Conservan el orden y los ID repetidos y calculan cada límite una vez por frecuencia de muestreo. Los anfitriones de referencia de CLAP recuperan varias regiones del detector a la vez.

<a id="保存したネイティブリージョンの配置をsdkから読む"></a>
## Leer desde el SDK la posición guardada de una región nativa

Ambos SDK leen ahora las posiciones exactas de inicio y fin, la frecuencia de muestreo y el recorte de origen por ID de región. Los anfitriones de referencia de CLAP usan la consulta en pruebas de tempo constante, cambios de tempo y tramas fraccionarias.

<a id="サンプルの間に始まる検出リージョンを再生する"></a>
## Reproducir regiones del detector que empiezan entre muestras

Se añadió un caso con límites entre muestras. Ambos anfitriones de referencia interpolan en la fase original y evitan leer fuera del intervalo de origen guardado al llegar a su final. La observación incluye los límites exactos y el número de tramas renderizadas.

<a id="テンポ変更をまたぐ検出リージョンを照合する"></a>
## Comparar regiones del detector que cruzan un cambio de tempo

Se añadió un OSTFP que cambia de 128 a 96 BPM. A 48 kHz, la región del detector empieza en la trama 750 y termina en la 2500, frente a la 2250 con tempo constante. Los anfitriones de referencia de ambos SDK y el verificador sin conexión comprobaron que el audio sigue reproduciéndose a la frecuencia de muestreo guardada.

<a id="複数リージョンの検出信号を3つのosで照合する"></a>
## Comparar una señal de detector con varias regiones en tres sistemas

Se añadieron exportaciones de CLAP con regiones superpuestas a la comparación de Linux, macOS y Windows. La tarea verifica cada exportación sin conexión y compara los recortes y sus posiciones, la señal mezclada del detector y la salida estéreo. Registra la diferencia máxima por muestra para cada sistema.

<a id="複数リージョンの実clap出力をオフラインで検証する"></a>
## Verificar sin conexión la salida nativa de CLAP con varias regiones

El OSTFP exportado permite reconstruir los recortes de origen y la señal del detector y comprobar la observación y la salida estéreo sin ejecutar CLAP. En Windows se verificaron 3000 tramas y se rechazaron un recorte en otra posición, un OSTFP reempaquetado con una región reactivada y cambios en la señal mezclada o la salida de audio.

<a id="重なる検出リージョンを2つの参考ホストで照合する"></a>
## Comparar regiones superpuestas del detector en dos anfitriones de referencia

El anfitrión de referencia de JavaScript reabre el mismo OSTFP y resuelve las posiciones de las regiones y los recortes de origen de forma independiente. La prueba compara los hashes de los recortes, la señal mezclada del detector y la salida estéreo de CLAP nativo con la prueba de Python. Exporta el OSTFP, el audio y el JSON de observación para su comparación.

<a id="重なるオーディオリージョンをclapの検出入力に送る"></a>
## Enviar regiones de audio superpuestas al detector de CLAP

El anfitrión de referencia en Python mezcló regiones superpuestas a partir de las posiciones y los recortes guardados en el OSTFP. Excluyó las regiones silenciadas y dejó de reproducir cada región al agotarse su tramo de origen. Se añadió una prueba que compara la salida estéreo del plug-in CLAP nativo.

<a id="デバイスに接続したサイドチェーンを一覧する"></a>
## Listar las cadenas laterales de un dispositivo

Los dos SDK leen las conexiones de cadena lateral por ID de dispositivo y en el orden del documento. La lista incluye las conexiones desactivadas y los anfitriones de referencia de CLAP y AU la usan para seleccionar la entrada. Se restauraron los enlaces de encabezados en japonés, español y chino simplificado que señaló la CI de GitHub.

<a id="保存済みサイドチェーンの設定をsdkから読む"></a>
## Leer los controles de cadena lateral guardados desde el SDK

Ambos SDK incorporaron una API que lee el origen, el destino, la ganancia, el punto de toma y el silencio guardados por ID de conexión. La referencia Windows de CLAP comprobó los casos de toma y silencio. Windows también volvió a comprobar el cambio de ganancia AU de macOS y ambas capturas tras reabrir.

<a id="auのゲイン変更と元の状態をオフラインで照合する"></a>
## Comprobar sin conexión un cambio de ganancia de AU y su original

El nuevo comando comprueba los archivos de ambos SDK, la reapertura tras el cambio de ganancia y la reapertura del OSTFP original sin iniciar AU. En Windows con una sonda simulada, rechazó una edición de TypeScript sustituida y una captura editada presentada como resultado de la reapertura original.

<a id="保存したauの検出ゲインを開き直して比較する"></a>
## Reabrir y comparar la ganancia guardada de un detector AU

Se descargó el recibo de la ejecución separada con AU en macOS y se revisó en Windows. La nueva prueba guarda la misma ganancia de conexión en ambos SDK y vuelve a abrir el OSTFP editado y el original. Con la sonda simulada de Windows, una reducción de unos 6.02 dB dividió por dos la señal del detector y conservó el estado y los WAV. La salida AU editada se comprobará en macOS.

<a id="別プロセスで取得したauの音声と接続を照合する"></a>
## Comprobar el audio y el enrutamiento de AU desde otro proceso anfitrión

Se descargó la evidencia nativa AU generada en macOS y se comprobó otra vez en Windows, incluidos el OSTFP, la observación y cuatro muestras de salida. La nueva CLI invoca un adaptador en otro proceso y puede revisar los mismos archivos y su recibo. En Windows, un adaptador simulado comprobó el rechazo de una entrada modificada, un puerto distinto y un recibo alterado.

<a id="auの入力範囲と出力の検証結果を保存する"></a>
## Guardar la evidencia de las entradas y la salida de AU

En macOS, la unidad AU recibió las muestras del programa y del detector recortadas de los WAV guardados y produjo las cuatro salidas esperadas. El nuevo procedimiento exporta el OSTFP, el PCM y la observación de puerto y recursos para comprobarlos sin conexión. En Windows, la sonda simulada comprobó el rechazo de cambios en el recorte, el puerto, el estado o la salida.

<a id="保存済みwavをauのメイン入力と補助入力に渡す"></a>
## Enviar los WAV guardados a las entradas principal y auxiliar de AU

La CI de macOS verificó la entrada auxiliar real de AU y cuatro muestras de salida. La nueva prueba lee cuatro muestras de cada uno de los dos WAV guardados en OSTFP, con inicios distintos, y las envía a las entradas principal y auxiliar. Una sonda simulada en Windows comprobó los recortes y ambos SDK. La reproducción nativa añadida se verificará en CI de macOS.

<a id="auの補助入力を検証する参照試験を追加する"></a>
## Añadir una prueba de referencia para una entrada auxiliar AU

Se añadió una variante AUv3 de entrada auxiliar con un identificador propio. La CI de macOS incorpora una prueba que restaura el estado guardado y comprueba la conexión en ambos SDK. En Windows se verificó el flujo de Python y JavaScript con una sonda simulada. La compilación y la comparación de audio nativas se comprobarán en macOS.

<a id="vst3の補助入力を保存済みサイドチェーンと照合する"></a>
## Comparar una entrada auxiliar VST3 con una cadena lateral guardada

La referencia de Windows volvió a abrir VST3 y comprobó su entrada auxiliar mono con ambos SDK. Validaron una fuente mono y rechazaron una fuente estéreo y la entrada principal. También coincidieron cuatro muestras con la señal auxiliar aplicada y la prueba de ganancia existente.

<a id="保存済みサイドチェーンを実際の入力ポートと照合する"></a>
## Comparar una cadena lateral guardada con un puerto de entrada activo

Los SDK de TypeScript y Python comparan la identidad del plug-in, el ID del puerto y el número de canales observados por el anfitrión con la conexión guardada. En Windows, la referencia con CLAP verificó coincidencias, diferencias de canales y conexiones desactivadas. Las entradas reales de VST3 y AU siguen pendientes de verificación.

<a id="検出入力のチャンネル数を接続前に確認する"></a>
## Comprobar el número de canales del detector antes de conectar

El nuevo ejemplo intenta conectar una fuente declarada como estéreo a un detector mono de CLAP. En Windows, las referencias de Python y JavaScript lo rechazaron antes de procesar audio y el verificador sin conexión también lo rechazó. Pasaron las comparaciones del guardado y la reproducción válida de 4.500 fotogramas.

<a id="複数のサイドチェーン接続から一つを編集する"></a>
## Editar una de varias conexiones de cadena lateral guardadas

Dos instancias del mismo efecto CLAP tenían conexiones de detector guardadas. La prueba de Windows comparó los resultados de TypeScript y Python y verificó que solo cambió la segunda conexión. La primera, desactivada, conservó sus valores. Al reabrirla, su detector recibió silencio y la salida estéreo coincidió con la entrada sin procesar.

<a id="サイドチェーンの保存済みゲインを検証する"></a>
## Validar la ganancia guardada de cadena lateral

Ambos SDK rechazan editar una conexión guardada con una ganancia no numérica o fuera del intervalo. La prueba de referencia cubre esos dos valores guardados inválidos y una edición válida.
