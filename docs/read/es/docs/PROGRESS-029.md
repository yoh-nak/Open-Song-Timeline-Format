<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-029.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-029.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-029.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-029.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 2801–2900

<a id="aaxを操作対象から外し保存済みデータを保持することを検証"></a>
## Verificar la conservación de datos AAX guardados fuera del alcance de operaciones nativas

El paquete npm y el wheel candidatos conservaron la declaración y el estado de un dispositivo AAX existente, así como los recursos empaquetados, al actualizar el estado VST3 en el mismo paquete. Ambos rechazaron la edición directa del estado AAX. [API de estado de complementos](../sdk/API_REFERENCE.md#replace-saved-plug-in-state)

<a id="候補npmとwheelで実vst3のproject-syncとundoを確認"></a>
## Verificar Project Sync y deshacer con VST3 nativo en los paquetes npm y wheel candidatos

Los SDK candidatos instalados verificaron 11 etapas desde una propuesta de VST3 nativo hasta la edición, el guardado, deshacer, rehacer y la reapertura, así como siete exportaciones OSTFP. Otro proceso volvió a abrir el proyecto guardado y las propuestas y suscripciones obsoletas no tuvieron efecto. [Procedimiento de verificación de Project Sync](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="別リポジトリのdawで実vst3から編集済みコピーを保存"></a>
## Guardar copias editadas a partir de propuestas VST3 reales en un DAW de otro repositorio

Una compilación existente del DAW para Windows probó la división de notas, las propuestas de escalas y la edición de velocidad en un intervalo. En 16 casos con archivos Core independientes y OSTFP de Core 5.4 y 6.0, se volvió a abrir la copia guardada y se verificaron el archivo original y los miembros del paquete que no se editaron.

<a id="dawの実行ファイルと操作ログを検証報告に記録"></a>
## Registrar el ejecutable del DAW y su registro de transacciones en el informe de verificación

La prueba de arranque de OSTF Tools guarda las huellas SHA-256 del ejecutable del DAW y del registro de transacciones para poder comprobarlas después. [Procedimiento de verificación de Tools externos](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="sqlite保存の応答前に終了した場合の復旧を検証"></a>
## Verificar la recuperación si el proceso de SQLite termina antes de responder

En cuatro combinaciones de paquetes npm y wheel publicados y candidatos, el proceso de escritura terminó tras confirmarse el guardado. El otro SDK volvió a abrir el OSTFP guardado y encontró el comprobante mediante la identidad conservada. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="npmとwheelの間でostfpとsqliteの保存記録を引き継ぐ"></a>
## Intercambiar OSTFP y comprobantes de guardado de SQLite entre npm y wheel

Cuatro combinaciones de paquetes publicados y candidatos volvieron a abrir un OSTFP editado, verificaron su comprobante de guardado y restauraron los bytes originales. Cada etapa de Python se ejecutó en un proceso separado. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版の間でsqliteの保存を引き継ぐ"></a>
## Compartir guardados de SQLite entre las versiones publicada y candidata

Se verificaron el OSTFP editado y su comprobante al reconectar en ambos sentidos. Se rechazaron las escrituras sobre una revisión obsoleta y se restauró el OSTFP original como una nueva revisión. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版でostfpの編集と再読込を検証"></a>
## Verificar la edición y reapertura de OSTFP en las versiones publicada y candidata

El mismo código TypeScript cambió de 80 a 96 la velocidad de una nota en OSTFP y confirmó el cambio al volver a abrirlo. Ambos SDK conservaron el archivo original y rechazaron otra edición con la identidad o la velocidad anterior. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版で既存のtypescriptコードを検証"></a>
## Verificar código TypeScript existente con la versión publicada y la candidata

El mismo código que usa la entrada raíz pública de npm pasó la comprobación de tipos y la ejecución con SDK 0.12.0 y el candidato para Windows. Las lecturas de Core y OSTFP devolvieron la altura MIDI 69, y el archivo empaquetado conservó los bytes originales. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版でpython-apiの引数を照合する"></a>
## Comparar los parámetros de la API de Python con la versión publicada

Además de los nombres públicos, se comprobaron el orden posicional, los nombres de palabra clave, el tipo de parámetro y si puede omitirse. Se verificaron 557 firmas de SDK 0.12.0 frente al wheel candidato para Windows. Se rechazó una copia de prueba con una palabra clave renombrada y un nuevo argumento obligatorio. [Comparar con los paquetes publicados](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="windowsの配布検査を通しで実行し成果物を照合"></a>
## Completar las pruebas de distribución en Windows y verificar los artefactos

Se verificaron las API funcionales, la CLI, OSTF Tools y los ciclos de ida y vuelta de Core y OSTFP candidatos con instalaciones aisladas de npm y wheel. Se regeneraron los 18 esquemas públicos y los textos normativos empaquetados, y se verificaron el informe de distribución, los paquetes y los registros. Las pruebas se ejecutaron en un árbol de trabajo local con cambios. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="windowsでrustとportable-dspの公開入口を検証"></a>
## Verificar las entradas públicas de Rust y Portable DSP en Windows

Se verificaron 34 casos de Rust entre pruebas unitarias, grupos funcionales de la API y lectura de OSTFP candidato. Se compiló Portable DSP con su ABI de C y se ejecutaron ejemplos independientes de C++ y C con el paquete instalado. También se comprobaron 64 símbolos exportados de C y 35 identificadores de capacidades. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md)

<a id="録音付きスコアの移行をconversion-apiから呼ぶ"></a>
## Migrar un archivo de canción y sus grabaciones con la API de Conversion

Las API de Conversion de TypeScript y Python permiten migrar un archivo Core 5.4 independiente y sus grabaciones a Core 6.0. Reutilizan la función de la raíz y conservan la ruta relativa y los bytes de cada grabación. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)

<a id="ostf-toolsの起動記録に使用したsdkを残す"></a>
## Registrar el SDK usado en las pruebas de arranque de OSTF Tools

El informe registra cómo cargan el SDK los hosts de referencia y, si usan paquetes instalados, sus nombres, versiones y huellas SHA-256. En Windows se registraron y verificaron de nuevo 26 casos con instalaciones de npm y wheel. [Procedimiento de verificación de Tools externos](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="配布sdkでostf-toolsの発見と外部起動を検証する"></a>
## Verificar el descubrimiento y arranque externo de OSTF Tools con los SDK instalados

Los hosts de referencia pueden usar instalaciones aisladas de npm y wheel. Si falta una ruta de instalación, el inicio falla. [Procedimiento de verificación de Tools externos](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="保存の読み直しで改訂番号と照合したバイト列を結び付ける"></a>
## Mantener juntos los bytes verificados y la revisión al conciliar el guardado

La recuperación de puntos de guardado en TypeScript y JavaScript conserva la revisión y los bytes de la misma lectura posterior al guardado. Reutilizar el objeto de respuesta durante la verificación ya no hace que se indique como guardada una revisión diferente. [Conciliación del guardado](../sdk/API_REFERENCE.md#sqlite-save-receipts)

<a id="sqliteの保存と保存記録を同時に確定する"></a>
## Confirmar juntos el punto de guardado de SQLite y su recibo

Ambos adaptadores SQLite revierten los cambios del punto de guardado cuando falta el recibo. La revisión guardada y los bytes originales siguen disponibles. [Recibos de guardado en SQLite](../sdk/API_REFERENCE.md#sqlite-save-receipts)

<a id="project-syncの照合で曖昧な観測値を拒否する"></a>
## Rechazar observaciones ambiguas de Project Sync

El verificador de guardado y reapertura rechaza claves duplicadas en trazas e informes, números alterados por el redondeo y posiciones de notas booleanas. Se volvió a verificar la evidencia VST3 guardada del host de referencia. [Procedimiento de verificación de Project Sync](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="windowsでnpmとwheelの配布検査を完了する"></a>
## Completar la verificación de los paquetes npm y wheel en Windows

Las instalaciones aisladas de ambos SDK superaron las pruebas de CLI, OSTF Tools, conversión, ida y vuelta y esquemas candidatos. Se regeneraron los 18 esquemas de la estructura pública y se verificaron la coincidencia de la estructura y el informe de distribución. Este registro corresponde al árbol de desarrollo local. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="ノート分割とスケール追加で呼び出し時の変更案を保持する"></a>
## Conservar la propuesta inicial al dividir notas y añadir escalas

Las aplicaciones de TypeScript y JavaScript pueden reutilizar los búferes después de iniciar un guardado de Core u OSTFP. Se conservan la selección y los nuevos ID de división, los límites ZIP de OSTFP y los datos para verificar la identidad de Core. [API de edición](../sdk/API_REFERENCE.md)

<a id="ベロシティの一括編集とcomp出力編集で呼び出し時の入力を保持する"></a>
## Conservar las entradas de las ediciones de velocidad por lotes y de salidas Comp

Las ediciones por lotes de Core y OSTFP y las ediciones de salidas Comp conservan las entradas de la llamada. Los cambios posteriores en la selección o la propuesta no alteran la edición guardada. Se rechaza una identidad de Core que ya estaba obsoleta al iniciar la llamada. [Ediciones por lotes y de salidas Comp](../sdk/API_REFERENCE.md)

<a id="ostfpのベロシティ編集は呼び出し時の変更案を保存する"></a>
## La edición de velocidad de OSTFP guarda la propuesta recibida en la llamada

La edición de un clip en TypeScript y JavaScript captura el objetivo, la selección, los valores de velocidad y los límites ZIP al iniciar el procesamiento asíncrono. El llamante puede preparar otra edición durante el procesamiento y el resultado original se mantiene. [API de guardado](../sdk/API_REFERENCE.md)

<a id="正式公開されたsdkの公開名を照合する"></a>
## Comprobar los nombres públicos del SDK publicado

Se compararon los paquetes publicados del SDK 0.12.0 con la compilación de desarrollo en Windows. Se conservan las entradas raíz y SQLite, 311 nombres públicos de JavaScript, 467 declaraciones de TypeScript y 568 nombres públicos de Python. La declaración de SQLite se comprobó por separado. [Procedimiento de comparación](../sdk/API_ARCHITECTURE.ja.md#正式配布の公開名を照合する)

<a id="sdkの機能別入口と互換性を照合する"></a>
## Comprobar las entradas funcionales del SDK y su compatibilidad

El diseño funcional documenta las condiciones de migración de la conversión, la salida y el análisis de Studio, y propone contratos para resultados de conversión y trabajos largos. Las comprobaciones de npm y wheel verifican un nombre público principal en cada uno de los ocho grupos y su identidad con la exportación raíz. [Arquitectura funcional de la API](../sdk/API_ARCHITECTURE.ja.md)

<a id="portable-dspのwavを宣言どおりの長さで確定する"></a>
## Guardar los WAV de Portable DSP con la longitud declarada

La escritura WAV en Python comprueba los bytes PCM reales frente al número de fotogramas declarado. Descarta escrituras cortas o largas en el archivo temporal y conserva un destino creado durante la operación. [Ejemplo de escritura WAV](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="pythonから読み取り専用のチャンネル別音声を処理する"></a>
## Procesar planos de audio de solo lectura desde Python

Los ejemplos Python de Portable DSP aceptan entradas Float32 de solo lectura con salidas escribibles. El adaptador comprueba el límite de fotogramas antes de copiar la entrada de solo lectura y toma prestados los búferes escribibles. [Búferes por canal](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

<a id="musicxmlの冒頭テンポ取り込みを機能照会に追加する"></a>
## Anunciar la importación del tempo inicial de MusicXML en la consulta de capacidades

Los Implementation Profiles de JavaScript y Python declaran la misma oferta. Las aplicaciones pueden consultar las versiones de MusicXML y Core, el límite de Core y el alcance de tempo inicial. [API de tempo inicial](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="typescriptのconversion-apiでmusicxmlの冒頭テンポを取り込む"></a>
## Importar el tempo inicial de MusicXML con la API Conversion de TypeScript

La vista previa y la preparación están disponibles desde la raíz y el grupo Conversion. Las comprobaciones de tipos en el paquete npm instalado distinguen el rechazo de un resultado con candidato. [API de tempo inicial](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="typescriptもmusicxmlの冒頭テンポをcore候補に反映する"></a>
## Preparar un candidato Core con el tempo inicial de MusicXML en TypeScript

Compara las vistas previas, los resultados de conversión y los bytes del candidato de TypeScript y Python para el mismo XML y Core. Una pequeña diferencia decimal exacta en el BPM o la marca de tempo guardados se detecta como conflicto. [Pasos para verificar el candidato de tempo](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="typescriptがmusicxmlのバイト列から冒頭テンポを読む"></a>
## Leer el tempo inicial de MusicXML desde bytes en TypeScript

Node.js lee el XML original y compara el tempo y las omisiones con Python. Rechaza UTF-8 no válido, DTD, XML mal formado y entradas demasiado grandes. [Pasos para verificar el tempo inicial](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="typescriptでmusicxmlの冒頭テンポ情報を抽出する"></a>
## Extraer el tempo inicial de MusicXML en TypeScript

El extractor lee el tempo de reproducción, la marca impresa y las omisiones del XML ya analizado. Calcula las duraciones con puntillo y los decimales largos como razones de enteros y compara el resultado con la vista previa de Python. [Pasos para verificar el tempo inicial](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="pythonのconversion-apiでmusicxmlの冒頭テンポを取り込む"></a>
## Importar el tempo inicial de MusicXML con la API Python

Comprueba el XML original y el Core de base con los dos hashes. La aplicación recibe el candidato y las ubicaciones de las omisiones antes de decidir si lo guarda. [API de tempo inicial](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="musicxmlの冒頭テンポ処理をpython-sdk内で共有する"></a>
## Compartir el procesamiento del tempo inicial dentro del SDK de Python

El paquete Python incluye el análisis de MusicXML, la vista previa de importación y la preparación del candidato Core. Los comandos de referencia usan la misma implementación y conservan sus entradas, salidas y diagnósticos. [Ejemplo de candidato de tempo](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlのテンポ候補を別のsdkで開く"></a>
## Abrir los candidatos de tempo de MusicXML en otro SDK

La prueba de distribución verifica en JavaScript cuatro resultados de conversión del ejemplo de Python. Comprueba los bytes del candidato, las identidades de los archivos originales, las ubicaciones de las omisiones y la conservación de los decimales largos. [Abrir un candidato de tempo](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlのテンポ候補と省略の報告を照合する"></a>
## Vincular el candidato de tempo de MusicXML con sus omisiones

El resultado de referencia identifica el MusicXML de entrada, el Core de base y el candidato de salida. El modo predeterminado rechaza el candidato si hay omisiones. Con permiso explícito se obtiene un candidato con las ubicaciones de las omisiones. [Ejemplo de candidato de tempo](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlの冒頭テンポを取り込むときの診断"></a>
## Diagnósticos al importar el tempo inicial de MusicXML

La vista previa localiza el texto y las dinámicas que comparten la indicación de tempo inicial. Al preparar el candidato Core se verifica el SHA-256 del MusicXML original. [Ejemplo de referencia para importar el tempo](../examples/sdk/musicxml-playback/README.md#preview-an-import-into-an-existing-score)

<a id="機能別apiの入口を配布物から照合する"></a>
## Verificar los grupos de API en los paquetes instalados

La prueba de distribución instala los paquetes npm y wheel de forma aislada y verifica que los ocho grupos existentes exponen los mismos valores y funciones que la raíz. Audio Processing usa las pruebas de distribución independientes de Portable DSP. [Arquitectura de la API pública por función](../sdk/API_ARCHITECTURE.ja.md)

<a id="portable-dspの移設先からcとcをビルドする"></a>
## Compilar aplicaciones C y C++ tras trasladar Portable DSP

La prueba de distribución de CMake comprueba que las cabeceras, las bibliotecas estáticas, las DLL y las bibliotecas de importación se resuelven dentro de la instalación indicada. En Windows se compilaron los ejemplos de C y C++ después de trasladar una instalación personalizada con espacios. [Compilar Portable DSP](../sdk/portable-dsp/README.md#build-and-run)

<a id="portable-dspのチャンネル別バッファーの重複を検出する"></a>
## Detectar búferes de canal solapados de Portable DSP

Gain Smoother y Delay en C++ rechazan los búferes de canal duplicados o solapados antes de cambiar el audio, el estado de la rampa o el historial del retardo. El cliente enlazado con la ABI de C anterior también se ejecutó con la DLL nueva. [Búferes por canal](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

<a id="ostfpの一覧取得と外部素材の照合をメタデータから独立させる"></a>
## Permitir el inventario de OSTFP y la comprobación de recursos externos con metadatos ajenos

En OSTFP de las familias 5.4 y 6.0 se pueden listar los documentos y recursos guardados aunque los metadatos del manifiesto ajenos al inventario contengan valores de alta precisión. La comprobación de recursos externos coteja los bytes facilitados por quien llama con la declaración y conserva el OSTFP original. [API para hosts](../sdk/API_REFERENCE.md#ostfp-host-inventory)

<a id="オーディオ範囲とvisitのcompを編集してもmanifestの精度を保つ"></a>
## Conservar la precisión del manifiesto al editar regiones de audio y Comps de Visit

Al recortar o mover Audio Regions y al establecer o borrar un Comp de Visit, se actualiza el SHA-256 de Production y se conservan las representaciones decimales originales de los metadatos ajenos a la edición. La comprobación compara los OSTFP candidatos generados por TypeScript y Python. [API de edición de audio](../sdk/API_REFERENCE.md#stage-a-native-audio-region-crop)

<a id="ostfpの曲名と副題を編集してもmanifestの精度を保つ"></a>
## Conservar la precisión del manifiesto al editar títulos y subtítulos de OSTFP

TypeScript y Python actualizan los SHA-256 afectados al editar el título o el subtítulo de un OSTFP candidato y conservan la representación original de los decimales ajenos a la edición en el manifiesto. Los cambios de título y la adición y eliminación de subtítulos también se verifican en instalaciones aisladas del SDK. [API de edición](../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

<a id="musicxmlの保存検証でjsonの値と型を照合する"></a>
## Comprobar los valores y tipos JSON en los archivos guardados de reproducción de MusicXML

Las comparaciones de Manifest, Core y Production guardados conservan la precisión numérica y rechazan la sustitución de booleanos por números. Se siguen aceptando representaciones numéricas equivalentes. [Instrucciones de verificación](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="musicxmlの再生報告にdawのビルドと操作ログを記録する"></a>
## Registrar la compilación del DAW y el registro de transacciones en los informes de reproducción de MusicXML

Un informe de reproducción de MusicXML puede registrar los SHA-256 del ejecutable del DAW y del registro de transacciones, así como el commit indicado. Al repetir la verificación se cotejan esos datos antes de revisar el OSTFP, el WAV y la aprobación guardados. [Instrucciones de verificación](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="フリーズの受入報告にdawのビルドと操作ログを記録する"></a>
## Registrar la compilación del DAW y el registro de transacciones para comprobar la congelación

El informe de captura puede registrar los SHA-256 del ejecutable del DAW y del registro de transacciones y el commit de origen indicado. La verificación comprueba los mismos archivos y verificador, junto con el OSTFP y el audio capturados. [Verificar las exportaciones del DAW](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="cとrustのネイティブ読取記録を再照合する"></a>
## Volver a verificar las pruebas de lectura nativa en C++ y Rust

Los registros y seis ejecutables se guardan juntos para comprobar en otro entorno los recuentos de pruebas, los SHA-256 y el commit registrado. La verificación de las pruebas existentes de Windows fue correcta. Se rechazaron los cambios en un registro, un recuento o un ejecutable, así como la atribución a un candidato de un informe creado con cambios sin commit. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="配布候補のcli記録で移行と検証の結果を照合する"></a>
## Comprobar los resultados de migración y validación en los registros CLI de la versión candidata

El verificador de artefactos de Windows, macOS y Linux comprueba que npm y wheel registren los resultados de migración y los diagnósticos del validador. Si falta un resultado, la verificación falla aunque se vuelva a calcular el hash del registro. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

Se repitió en Windows la comprobación completa de la distribución, incluidas las instalaciones aisladas, los esquemas candidatos y las conversiones de ida y vuelta de Score y OSTFP. Se volvieron a cotejar los hashes, los metadatos de los paquetes y los diagnósticos de la misma distribución. [Registro de ejecución](../../../../STATUS.json)

<a id="配布sdkでlite変換とostfp検証の境界を確かめる"></a>
## Comprobar los límites de la conversión a Lite y la validación de OSTFP con el SDK distribuido

Se crean un OSTFP 5.4 con solo la partitura y un OSTFP 6.0, se revisan con su validador y se cotejan sus bytes originales. La conversión a Lite conserva las posiciones y alturas de las notas del ejemplo 5.4 y devuelve errores del SDK para una entrada 6.0 o tempos cuyo valor exacto no puede preservar. Estos casos forman parte de las comprobaciones de las distribuciones npm y wheel. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md)

<a id="rustプレビューにcoreとvalidationの入口を追加する"></a>
## Puntos de entrada de Core y Validation en la vista previa de Rust

Las declaraciones existentes también se pueden importar desde los módulos funcionales. Una compilación de un crate externo en Windows comprobó que los cálculos de tiempo, la verificación de recursos y los errores funcionan con los tipos públicos existentes. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md) · [API de Rust y ejemplo](../sdk/reference/rust/README.md)

<a id="フリーズ解除の保存検証で微小なセンドゲイン変更を検出する"></a>
## La verificación de congelación detecta cambios pequeños en la ganancia de envío tras descongelar

Comparar los números de Production Session y del manifiesto sin redondear. Se aceptan representaciones numéricas equivalentes. La comparación PCM conserva su tolerancia. En Windows pasaron 30 pruebas de captura y 13 de Project Sync. [Verificar las salidas del DAW](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="project-syncの保存検証で微小なテンポ変更を検出する"></a>
## Detectar pequeños cambios de tempo al verificar el guardado de Project Sync

Para comprobar ediciones ajenas al cambio de velocidad, el verificador compara como decimales exactos los números del Score, la sesión de producción y el Manifest. Acepta representaciones equivalentes y detecta cambios de tempo que antes quedaban ocultos por el redondeo binario. [Procedimiento de verificación para DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="musicxml再生の採取結果を保存済み報告と照合する"></a>
## Comparar la captura de reproducción de MusicXML con el informe guardado

Un informe de verificación del DAW guardado permite volver a comprobar el OSTFP, los WAV, el historial de guardado, el MusicXML y las aprobaciones de temporización. El diagnóstico JSON identifica el archivo cuyos bytes cambiaron, incluso si el estado guardado o el audio son equivalentes. [Procedimiento para volver a verificar MusicXML](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="トラックフリーズの採取ファイルを保存済み報告と照合する"></a>
## Comparar las capturas de congelación con el informe guardado

El informe guardado permite volver a verificar los archivos OSTFP y WAV de la captura de congelación. SHA-256 detecta cambios en los bytes del WAV aunque las muestras de audio sean idénticas. [Volver a verificar los archivos exportados por el DAW](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="project-syncの報告にdawの実行ファイルとログを記録する"></a>
## Registrar el ejecutable y el registro del DAW en el informe de Project Sync

El informe puede registrar las huellas SHA-256 del ejecutable y del registro de transacciones junto con los archivos exportados por el DAW. Un host de referencia del SDK en Windows y un VST3 en ejecución produjeron 11 etapas y siete archivos OSTFP. Se verificaron la importación y la comprobación sin conexión. [Procedimiento de verificación para DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="公開済みvalidatorの拒否結果を保つ"></a>
## Conservar el resultado de rechazo del validador publicado

Si una dependencia de recursos de Reproducibility es cíclica o no se resuelve en un paquete OSTFP 6.0, el validador conserva los códigos de error y de salida del SDK 0.12.0 e indica el archivo interno y la ubicación de la referencia. El inventario se obtiene después de abrir el paquete. [Diagnóstico ejemplo](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

<a id="公開済みのostfp検査インターフェースを保つ"></a>
## Conservar la interfaz de inspección OSTFP publicada

La comparación con los paquetes npm y wheel publicados del SDK 0.12.0 mostró que el tipo de inspección OSTFP y su constructor habían adquirido elementos obligatorios. TypeScript ofrece los fotogramas de audio y las cadenas laterales en el resultado de lectura. Python suministra las operaciones al abrir el proyecto. El tipo y los argumentos posicionales existentes siguen disponibles. [Arquitectura de la API pública](../sdk/API_ARCHITECTURE.ja.md)

<a id="60-ostfpのgeneration-contextで拒否の位置を返す"></a>
## Ubicar los errores de Generation Context en OSTFP 6.0

Los validadores de TypeScript y Python informan el nombre del archivo interno y su JSON Pointer cuando el identificador activo, la referencia al Score o el identificador del recurso de la instantánea detienen la validación. Los vínculos ausentes, los ZIP dañados y los estados musicales diferentes generan diagnósticos en la referencia a la instantánea. [Diagnóstico ejemplo](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

<a id="60-ostfpの依存関係の診断位置を返す"></a>
## Ubicar diagnósticos de dependencias en OSTFP 6.0

Las API y CLI de validación de TypeScript y Python informan los ciclos de Reproducibility con el nombre del archivo interno y su JSON Pointer. En Windows, una entrada con 33 ciclos devolvió 32 hallazgos y un aviso de límite. El lector estricto rechazó la entrada y la CLI localizó el campo que detuvo la validación. [Diagnóstico ejemplo](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

<a id="crustのネイティブ試験結果を個別に記録"></a>
## Registro separado de las pruebas nativas de C++ y Rust

La CI nativa registra el número de casos compartidos, los totales de pruebas de Rust y los hashes de los ejecutables y registros. La distribución de paquetes y la verificación del DAW independiente se siguen en sus propios registros.

<a id="cとrustで同じostf入力を検証"></a>
## Verificación de las mismas entradas OSTF en C++ y Rust

Se compilaron C++ y Rust en Windows. Cada implementación verificó 54 casos de recursos y 74 casos de posición de tramas de audio. La CI de Rust incorpora diez pruebas con casos de ZIP32, ZIP64, vínculos de recursos del Manifest y ejemplos 5.4 comprimidos con Deflate.

<a id="機能別apiの隔離インストールを照合"></a>
## Importaciones por función verificadas en instalaciones aisladas

Las instalaciones nuevas de npm y wheel en Windows ofrecieron ocho puntos de entrada por función que resolvieron los mismos objetos que la raíz pública. Las pruebas de generación también pasaron con las versiones de Node.js y Python fijadas por CI.

<a id="dawが出力したproject-syncの記録を直接検証"></a>
## Verificación directa de los datos de Project Sync exportados por el DAW

El comprobador valida la traza, los OSTFP y las solicitudes y respuestas VST3 de una prueba del DAW sin iniciar un adaptador. El informe de importación registra los hashes para volver a verificar esos archivos. [Procedimiento de reproducción para DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="ostf-toolsのネイティブ提案を保存結果と照合"></a>
## Propuesta nativa de OSTF Tools cotejada con la edición guardada

El anfitrión de referencia conserva el descriptor, la solicitud de edición y la propuesta originales de VST3 para cotejarlos con la edición confirmada de la nota. La prueba de referencia en Windows con un VST3 con estado verificó el guardado, la reapertura, Deshacer y el punto de control tras un rechazo. [Procedimiento de reproducción para DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="clapの再生記録と実行バイナリを照合"></a>
## Verificación de la reproducción CLAP frente a los binarios nativos

La prueba de referencia de cadena lateral CLAP conserva el ejecutable del host y el complemento y coteja sus tamaños y hashes SHA-256 con el registro de guardado y reapertura. El informe registra por separado la comprobación de los binarios, las solicitudes de reapertura y las diferencias PCM.

<a id="サイドチェーン計測に実行時のバイナリを保存"></a>
## Binarios utilizados en las mediciones de cadena lateral

La evidencia de cadena lateral incorpora la biblioteca compartida y el inspector WAV que se usaron en la medición. La verificación comprueba sus tamaños y hashes SHA-256. El nuevo renderizado con otra biblioteca se registra por separado.

<a id="portable-dspの旧cクライアントで状態付き処理を検証"></a>
## Procesamiento con estado verificado con un cliente C histórico de Portable DSP

Se reconstruyó el cliente C anterior a las curvas de cadena lateral y se ejecutó el mismo binario con la DLL original y la actual. En Windows superó las comprobaciones de retardo, filtros, cadena lateral y limitación con anticipación, entre otras operaciones. [Procedimiento de sustitución de la biblioteca](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="audio-analysisの機能別入口"></a>
## Puntos de entrada de Audio Analysis

Los puntos de entrada de Audio Analysis para TypeScript y Python reúnen las API de comparación WAVE y auditoría PCM. Ambas instalaciones aisladas compararon dos tramas PCM16 y PCM24 y detectaron una diferencia de amplitud de un paso de cuantización PCM24. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

<a id="generationの機能別入口"></a>
## Puntos de entrada de Generation

Los puntos de entrada de Generation para TypeScript y Python reúnen las API existentes de armonía, melodía, bajo, ritmo y frases. Ambas instalaciones aisladas generaron una frase en compás ternario y coincidieron en el número de notas tras aplicarla. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

<a id="renderingの機能別入口"></a>
## Puntos de entrada de Rendering

El renderizador de grafos DSP en serie se puede importar desde Rendering en TypeScript y Python. El ejemplo FIR produjo las mismas tres tramas de salida en ambas instalaciones aisladas. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

<a id="toolsとpluginの機能別入口"></a>
## Puntos de entrada de Tools y Plugin

Tools reúne la negociación de operaciones, la vista previa de ediciones y la sincronización. Plugin lee los parámetros facilitados por el anfitrión y comprueba las propuestas según sus tipos, permisos y revisiones. Las pruebas de referencia se ejecutaron con instalaciones aisladas de npm y wheel. [Puntos de entrada y ejemplos ejecutables](../sdk/API_ARCHITECTURE.ja.md#tools-plugin-entry-points)

<a id="windowsのsdk配布とtools参照ホストを再検証"></a>
## Volver a verificar la distribución del SDK en Windows y los anfitriones de referencia de Tools

Los paquetes locales npm y wheel superaron las comprobaciones de distribución y las pruebas de ida y vuelta de Core y OSTFP. Se compilaron los 18 esquemas de la estructura pública y se cotejaron el catálogo regenerado y las identidades de los artefactos de distribución. Otra ejecución probó 26 casos de Tools, desde el descubrimiento hasta Undo, con anfitriones de referencia de Python y JavaScript, y volvió a verificar la evidencia conservada.

<a id="windowsで旧c-abiの実行ファイルを再検証"></a>
## Volver a comprobar un ejecutable histórico de C ABI en Windows

Se instaló Portable DSP y se ejecutaron el ejemplo independiente en C y 25 pruebas en C++. El mismo ejecutable enlazado con la ABI 1 histórica produjo una salida idéntica con la DLL histórica y la actual. [Procedimiento de sustitución de la biblioteca ABI](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="coreの機能別入口"></a>
## Puntos de entrada de Core

Las importaciones de Core permiten abrir Scores independientes y OSTFP, leer los bytes originales de los documentos y consultar intervalos del Score. La guía explica el alcance en 5.4 y 6.0 y muestra cómo leer la primera nota de un proyecto 6.0. [Alcance de Core](../sdk/API_ARCHITECTURE.ja.md#core-entry-points)

<a id="60-ostfpの検査をsdkから呼ぶ"></a>
## Validar un OSTFP 6.0 desde el SDK

La API de Validation comparte con la CLI las comprobaciones de paquetes 6.0. Las revisiones de referencias de tomas, Generation Context y Reproducibility indican nombres de miembros y JSON Pointer cuando están disponibles. [Un ejemplo de diagnóstico](../examples/sdk/validator-diagnostics.ja.md)

<a id="windowsでcパッケージ読取を照合"></a>
## Verificar el lector C++ de paquetes en Windows

El trabajo candidato de Windows ya incluye la prueba compartida del lector C++. Una compilación local con MSVC verificó los archivos Stored y Deflate, rechazó referencias y sumas incorrectas y superó 54 casos de recursos y 74 de posiciones de fotogramas de audio. GitHub Actions está configurado para compilar desde el código fuente la versión fijada de zlib. Su ejecución está pendiente. [zlib 1.3.2](https://github.com/madler/zlib/releases/tag/v1.3.2)

<a id="coreとostfpのvalidation入口"></a>
## Importaciones de Validation para Core y OSTFP

Las importaciones de Validation de TypeScript y Python exponen ocho comprobaciones existentes. La revisión de tomas de Core señala referencias rotas de 6.0 con un JSON Pointer. La validación por etapas de OSTFP cubre 5.4 y la CLI existente cubre OSTFP 6.0. [Versiones compatibles y alcance](../sdk/API_ARCHITECTURE.ja.md#validation-entry-points)

<a id="lite変換の機能別入口"></a>
## Importaciones por función para la conversión Lite

[Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)ahora describe las importaciones y los resultados de conversión Lite. Las instalaciones aisladas de Windows confirmaron que ambas importaciones apuntan a las mismas funciones y verificaron siete casos de Core y OSTFP a Lite. El paso siguiente es comparar el alcance y las ubicaciones de diagnóstico de las operaciones candidatas de Validation.

<a id="4言語で同じcoreの音声フレーム計算を照合"></a>
## Comparar el cálculo de fotogramas del mismo Core en cuatro lenguajes

Los casos compartidos de Core 5.4 y 6.0 se ejecutan en TypeScript, Python, C++ y Rust. Comprueban fracciones al cruzar un cambio de tempo, redondeo de medio fotograma, límites de numerador y denominador de 64 bits y posiciones redondeadas seguras de acuerdo con cada contrato.

<a id="sdk-10候補の検証範囲を整理"></a>
## Conciliar las pruebas de los candidatos al SDK 1.0

La arquitectura de API enumera las pruebas y comprobaciones pendientes de nueve grupos. La distribución selecciona la prueba de Source Tick a fotogramas. En Windows, los paquetes npm y wheel instalados comprobaron posiciones distintas de cero en 5.4 y fracciones exactas y redondeo al cruzar un cambio de tempo en 6.0.

<a id="sdk候補の3環境の配布記録を一括で照合"></a>
## Comparar las pruebas del candidato SDK en los tres entornos

Se añadió un trabajo agregado que vuelve a verificar los candidatos de Ubuntu, macOS y Windows y compara el commit, las versiones del SDK y del runtime, las capacidades y las identidades de los esquemas públicos. Se usaron registros sintéticos de plataforma para comprobar en local el rechazo de pruebas ausentes o incoherentes.

<a id="lite変換の実行記録を配布成果物に含める"></a>
## Conservar los resultados de conversión Lite con los artefactos

El informe de distribución vincula siete casos de conversión Lite ejecutados en instalaciones aisladas de npm y wheel. El verificador coteja los resultados de ambos lenguajes con las entradas del repositorio y comprueba el contenido e identidad del candidato y la ubicación de los diagnósticos de rechazo.

<a id="ostfpからliteへの変換を共通の結果で扱う"></a>
## Gestionar OSTFP a Lite mediante el resultado compartido

La conversión de OSTFP a Lite usa el mismo tipo para resultados completos, parciales y rechazados. La comprobación distingue las rutas de Manifest y Score y comprueba que la identidad del archivo de origen coincide con la usada en la conversión satisfactoria.

<a id="coreからliteへの変換を共通の結果で扱う"></a>
## Gestionar Core a Lite mediante un resultado compartido

TypeScript y Python devuelven resultados completos, parciales o rechazados con el informe existente. El llamador autoriza cada campo Song que se omite. La representación numérica puede variar, de modo que se comparan los datos y diagnósticos y se verifica cada resumen con los bytes de su SDK. El siguiente paso evalúa el contrato para OSTFP a Lite.

<a id="sdk-10に向けた機能別api設計"></a>
## Diseño funcional de API para el SDK 1.0

Se revisaron las API públicas y el código de conversión de Studio. El diseño describe responsabilidades, informes de pérdida y una migración que conserva los nombres públicos. La referencia ilustrada del SDK enlaza al diseño. El siguiente paso compara informes entre los dos lenguajes usando la conversión Lite existente. Los cambios son locales.

<a id="musicxmlの繰り返し候補をostfpに追加"></a>
## Añadir una repetición candidata de MusicXML a OSTFP

El candidato de repetición ya admite OSTFP. La referencia actualiza los resúmenes de Score y Production de solo enrutamiento y conserva los bytes WAV vinculados. Rechaza guardados intermedios, listas aprobadas alteradas y miembros no declarados. Las 102 pruebas MusicXML pasaron en Windows. Los cambios son locales.

<a id="musicxmlの繰り返しを既存coreに追加する候補を作成"></a>
## Preparar una repetición MusicXML en una partitura de Core existente

En Core independiente, la referencia asocia los compases MusicXML por ID de compás de Notation y de sección de Core y propone visitas si coinciden los rangos. Verifica la vista previa aprobada y las tres entradas antes de generar un resultado que conserva el contenido existente. En Windows se probó la inserción tras una introducción, la reutilización, el orden y los ticks de reproducción, y el rechazo de entradas modificadas o rangos incompatibles. Los cambios son locales.

<a id="musicxmlの小節をcore-visitのtick範囲に変換"></a>
## Convertir compases MusicXML a rangos de ticks para visitas de Core

La herramienta de referencia MusicXML ahora acepta un PPQ y genera un plan candidato de visitas de Core con los ticks de inicio y las duraciones de los compases. Las pruebas cubren acordes, notas de adorno, varias voces y cambios de divisions entre compases. Se devuelve un diagnóstico cuando las partes tienen duraciones distintas o los compases no se pueden expresar en ticks enteros. El SDK comprobó que un compás repetido conserva su tick de origen mientras avanza la posición de reproducción de la nota. Los cambios son locales.

<a id="musicxmlの繰り返しから小節の再生順を取得"></a>
## Leer el orden de reproducción de compases a partir de repeticiones de MusicXML

Se añadió un lector de referencia de MusicXML 4.0 que extrae un orden finito de compases a partir de una repetición explícita y dos voltas. Se probaron voltas de varios compases, los compases adyacentes y el rechazo de partes incompatibles y saltos sin soporte. El ejemplo publicado se conservó. La prueba quitó el atributo de repeticiones de una volta en una copia en memoria, creó visitas de Core con el orden calculado y verificó las posiciones de reproducción de las notas. Los cambios son locales.

<a id="jsonパイプの切断後に残った編集要求を止める"></a>
## Detener las ediciones pendientes al desconectar la tubería JSON

Se corrigió un problema de la tubería JSON de OSTF Tools que permitía cambiar parámetros mediante solicitudes en búfer o en confirmación después de detectar una desconexión. El adaptador comprueba la conexión antes de procesar la solicitud y justo antes de escribir. Las ediciones confirmadas antes de desconectar siguen visibles. La conexión nueva no puede usar el recibo ni la entrada de Deshacer de la anterior. Las pruebas en Windows incluyeron parámetros simulados y componentes VST3 y CLAP nativos de referencia. Los cambios son locales.

<a id="異常終了したostf-toolの提案を保存前に止める"></a>
## Detener las propuestas de OSTF Tools que terminan con error antes de guardar

En Windows, cuando una herramienta entregaba una propuesta completa y terminaba con un error, los anfitriones de referencia aplicaban y deshacían la edición antes de informar del fallo de conexión. Los anfitriones de JavaScript y Python ahora esperan a que la herramienta termine correctamente antes de pasar la propuesta a la vista previa. Las pruebas verificaron que un fallo antes de responder, durante la respuesta o justo después de una respuesta completa conserva la partitura independiente, la revisión OSTFP guardada y el historial de deshacer. Los cambios son locales.

<a id="project-syncで拒否後の保存改訂を照合"></a>
## Verificar las revisiones almacenadas tras rechazos de Project Sync

En el anfitrión de referencia VST3 de Windows, el guardado inicial y los guardados tras Deshacer y Rehacer produjeron revisiones distintas. Al rechazar propuestas obsoletas, no autorizadas y de una sesión anterior, se conservaron la revisión de almacenamiento y el OSTFP. La captura en vivo y la verificación sin conexión abarcaron 11 etapas y siete exportaciones OSTFP. El verificador trata la revisión del adaptador como una cadena, lo que permite usar otros adaptadores además de SQLite. Queda pendiente la prueba en una DAW independiente. Los cambios son locales.

<a id="project-syncで再読込前の編集接続を拒否"></a>
## Project Sync rechaza la suscripción de edición anterior al volver a abrir

El anfitrión de referencia VST3 de Windows volvió a abrir el proyecto en otro proceso. Una suscripción con permiso de edición de la sesión cerrada envió una propuesta a la nueva revisión 1. No se llamó al controlador de edición ni se produjeron notificaciones, lecturas o cambios en el OSTFP guardado. La captura en vivo y la verificación sin conexión comprobaron 11 etapas y siete exportaciones OSTFP. Queda pendiente la prueba en una DAW independiente. Los cambios son locales.

<a id="windowsでrustとcの読取プレビューを検証"></a>
## Verificar las vistas previas de los lectores de Rust y C++ en Windows

En Windows x64 pasaron 22 pruebas unitarias de Rust y una prueba de interoperabilidad con un OSTFP generado por TypeScript. Rust y C++ superaron 65 casos de tiempo de selección y 54 de recursos referenciados por partituras independientes. El lector de C++ comprobó el hash de un recurso DSP en OSTFP y rechazó una referencia obsoleta de Expression. Se añadió la prueba de Rust en Windows a la CI de distribución. Los cambios son locales.

<a id="配布報告のosとcpuアーキテクチャを照合"></a>
## Verificar el sistema operativo y la arquitectura de CPU en los informes de distribución

Los informes de distribución registran el entorno de ejecución de Node.js y Python. Una medición local de Windows x64 superó la nueva comprobación con artefactos conservados. El verificador rechazó sistemas operativos o arquitecturas incompatibles, Python de 32 bits y registros sin datos. Para Linux y macOS se usaron registros de ejemplo. Las pruebas de distribución nativas siguen pendientes. Los cambios son locales.

<a id="配布アーカイブの名前と版を隔離インストールの記録と照合"></a>
## Cotejar el nombre y la versión de los paquetes con los registros de instalación aislada

En Windows se instalaron de forma aislada los paquetes npm y wheel del SDK 0.12.0 y se comprobaron sus nombres, versiones y perfiles de implementación. Se rechazaron los archivos con una versión declarada distinta aun después de actualizar los hashes del informe. También se rechazó una rueda con varios registros de metadatos. Los cambios son locales.

Pasaron la prueba completa de distribución en Windows y la verificación independiente de artefactos. Se comprobaron las herramientas de línea de comandos instaladas, OSTF Tools, la generación sin conexión, la regeneración de 18 esquemas públicos candidatos y las conversiones de ida y vuelta de Core y OSTFP. El resultado corresponde al SDK 0.12.0 en el árbol de trabajo sin confirmar.

<a id="配布ciで候補スキーマの検証記録を必須にする"></a>
## Exigir pruebas de los esquemas candidatos en la CI de distribución

El verificador independiente ahora puede exigir la conformidad de los esquemas candidatos, la regeneración de la estructura de esquemas públicos y una prueba de ida y vuelta con esos esquemas. Aceptó el informe del SDK 0.12.0 guardado en Windows y rechazó tres informes a los que faltaba una prueba distinta. La CI de GitHub aún no se ha ejecutado con este cambio. Los cambios son locales.

<a id="旧版cアプリでportable-dspの共有ライブラリを入れ替える"></a>
## Sustitución de la biblioteca compartida de Portable DSP en una aplicación C anterior

Se verificó en Windows x64 un ejecutable C enlazado con las cabeceras y la biblioteca ABI 1 anteriores. No arrancó sin la DLL y superó las pruebas de procesamiento con resultados idénticos con ambas DLL. La CI de distribución incluye pruebas en Linux y macOS que sustituyen la biblioteca compartida situada junto al ejecutable. Falta ejecutarlas en Linux y macOS. Los cambios son locales.

<a id="project-syncで古い改訂の提案を拒否"></a>
## Rechazar una propuesta de una revisión anterior en Project Sync

Tras Undo en la revisión 3, un cliente con permiso de edición envió la propuesta original de la revisión 1 con un ID nuevo. El host de referencia VST3 de Windows la rechazó antes de invocar la edición. No hubo avisos, lecturas ni cambios de guardado. Se verificaron diez etapas y seis OSTFP en vivo y sin conexión, y también se volvió a verificar el informe de versión 2. Queda pendiente la prueba en un DAW independiente. Los cambios son locales.

<a id="project-syncでundoとredoの保存結果を照合"></a>
## Verificar el guardado de Undo y Redo en Project Sync

El verificador para DAW independientes ahora puede comparar los archivos OSTFP tras Undo, el rechazo de una edición sin permiso y Redo. La referencia de Windows con VST3 nativo verificó nueve etapas y cinco archivos OSTFP, también sin conexión. El archivo fue idéntico antes y después del rechazo y otro proceso abrió el guardado de Redo. Queda pendiente la prueba en un DAW independiente. Los cambios son locales.

<a id="sdk-10に向けたwindowsの互換性確認"></a>
## Comprobaciones de compatibilidad en Windows para SDK 1.0

El SDK 0.12.0 instalado leyó notas de Core y calculó la identidad de los bytes originales en Node 22.0.0 y Python 3.11.9. Procesos separados de Node 22.13.1 y Python 3.11.9 intercambiaron resultados de guardado en SQLite y comprobaron que los reintentos no avanzaban la revisión. Pasaron 84 pruebas de MusicXML, 15 de Portable DSP y una de una aplicación C independiente. Se regeneraron los enlaces al código Python de la referencia pública y se comprobaron en cuatro idiomas. Los cambios son locales.

También pasó la prueba aislada en Windows de los paquetes npm y wheel. Verificó las herramientas de línea de comandos instaladas, la generación sin conexión, OSTF Tools, los esquemas candidatos y los recorridos de ida y vuelta de Core independiente y OSTFP. Un verificador separado cotejó los hashes de los artefactos y el informe. Es un registro de referencia del árbol de trabajo local sin commit. Quedan pendientes las pruebas de distribución del candidato para SDK 1.0.
