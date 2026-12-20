<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-030.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 2901–3000

<a id="wavと処理設定をプレビューと照合して書き出す"></a>
## Comprueba el WAV y los ajustes de la vista previa al exportar

La vista previa proporciona hashes SHA-256 del WAV y de los ajustes. En Windows se permitió cambiar el tamaño de bloque y se rechazaron los cambios del WAV o de los ajustes. Una actualización del archivo de entrada durante el procesamiento también detuvo la exportación sin publicar el archivo.

[Ejemplo de Portable DSP](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wavを書き出す前に処理後の最大値を確認"></a>
## Comprueba los picos antes de exportar un WAV

La operación de solo lectura ejecuta la cadena con compensación de anticipación y aplica el mismo redondeo y límite PCM que la exportación para informar del pico de cada canal. En Windows, la vista previa coincidió con las exportaciones PCM16 y PCM24. Se probaron tres bibliotecas con distinto soporte de filtros mediante MCP.

[Ejemplo de Portable DSP](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wav処理チェーンで低域と高域を調整"></a>
## Filtros de graves y agudos en la cadena WAV

Los filtros se aplican entre el paso bajo y el limitador. En Windows, la salida PCM24 coincidió byte por byte con la referencia WAV intercalada para distintos tamaños de bloque. MCP muestra ambos ajustes, solo el de graves o ninguno según la biblioteca cargada.

[Ejemplo de Portable DSP](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="sdk-0140を正式公開"></a>
## SDK 0.14.0 publicado

El mismo commit pasó las pruebas de distribución en Windows, Ubuntu y macOS. Se publicaron el paquete npm, la rueda de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. Las cinco descargas coincidieron byte por byte con los archivos verificados antes de publicar. La especificación es OSTF 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-0.14.0.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.14.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48730977824)

<a id="sdk-0140の公開判定"></a>
## Evaluación del SDK 0.14.0

El SDK 0.14.0 incluye filtros de estantería de graves y agudos y comprobaciones de compatibilidad. Usa OSTF 6.0.0. La publicación requiere pruebas de distribución del commit candidato en Windows, Ubuntu y macOS, además de verificar los hashes. La declaración de API estable del SDK 1.0 y la interoperabilidad con DAW independientes quedan pendientes.

<a id="高域シェルフを追加"></a>
## Filtro de estantería de agudos

El biquad existente permite reforzar o atenuar los agudos. El diseño está disponible en C++, C ABI 1, Python, exportación WAV y MCP local. El renderizador serial existente reproduce los coeficientes guardados en OSTFP.

<a id="低域シェルフをwavとostfpで利用"></a>
## Filtro de estantería de graves para WAV y OSTFP

Portable DSP permite exportar WAV PCM con el filtro y medir su efecto mediante MCP. La exportación puede comprobar el archivo y los parámetros de la vista previa. Se comparó la renderización de los mismos coeficientes guardados en un OSTFP con la biblioteca nativa y ambos SDK.

<a id="低域シェルフの係数設計を追加"></a>
## Diseño de coeficientes para un filtro de estantería de graves

Portable DSP incorpora el diseño de un filtro de estantería de graves para su biquad existente en C++, C ABI 1 y el ejemplo Python. La CI de distribución registra en tres sistemas los símbolos C e identificadores de capacidades junto con la prueba de sustitución usando un cliente histórico.

<a id="安定化候補のapiを操作単位で照合"></a>
## Comprobación de las API candidatas por operación

El informe registra las declaraciones TypeScript y las firmas de Python de los paquetes publicados y candidatos por operación. Comprueba los puntos de entrada raíz y funcionales, y vincula los cambios a la operación afectada. La agregación coteja el alcance y rechaza los registros que omiten operaciones o nombres de API.

<a id="3環境の最低バージョン検証を配布ciへ追加"></a>
## La CI de distribución prueba las versiones mínimas en los tres sistemas

La CI de distribución ejecuta el paquete npm y la wheel en Windows, Ubuntu y macOS con Node.js 22.0.0 y Python 3.11.0. El proceso de agregación verifica los registros de nueve operaciones candidatas, los resultados MusicXML, los entornos y los hashes SHA-256.

<a id="windowsの最低対応バージョン候補で9項目を照合"></a>
## Nueve operaciones verificadas con las versiones mínimas propuestas para Windows

El paquete npm y la wheel publicados del SDK 0.13.2 coincidieron con el registro de publicación. Nueve operaciones propuestas pasaron en Windows x64 con Node.js 22.0.0 y Python 3.11.0. El tempo inicial y las repeticiones de MusicXML coincidieron byte a byte con los artefactos publicados de Ubuntu. macOS, Linux y el candidato 1.0 requieren pruebas propias.

<a id="typescriptの公開関数が参照する型も照合"></a>
## La comprobación sigue los tipos que referencian las exportaciones TypeScript

Los paquetes npm y wheel publicados del SDK 0.13.2 son ahora la base de compatibilidad. La comprobación sigue los tipos referenciados por los parámetros y valores devueltos, e identifica el nombre público y el punto de entrada afectados cuando cambia un tipo referenciado.

<a id="sdk-0132を正式公開"></a>
## SDK 0.13.2 publicado

El mismo commit superó la CI en Windows, Ubuntu y macOS y recibió la etiqueta de lanzamiento. Se publicaron el paquete npm, la wheel de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. Los cinco archivos descargados coincidieron en tamaño y hash SHA-256. La especificación sigue siendo OSTF 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-0.13.2.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.2) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48720276989)

<a id="sdk-0132の公開範囲"></a>
## Alcance del SDK 0.13.2

El SDK 0.13.2 es un candidato de mantenimiento para OSTF 6.0.0. Refuerza las comprobaciones de compatibilidad con 0.13.1 y coteja las transacciones de OSTF Tools con las trazas y los archivos OSTFP guardados. Antes de publicar se verifican los paquetes del commit exacto en Windows, Ubuntu y macOS.

<a id="実vst3の参照ホストが取引ログを採取"></a>
## El anfitrión de referencia VST3 nativo registra las transacciones

El anfitrión de referencia para Windows registró sus transacciones con una propuesta VST3 nativa usando el SDK 0.13.1 publicado. Se guardó en un proceso y se reabrió en otro. La reproducción comprobó ocho eventos, once etapas de Project Sync y siete archivos OSTFP. La importación rechazó un registro con una revisión de almacenamiento alterada tras una propuesta rechazada.

<a id="独立dawのproject-sync取引ログを照合"></a>
## Cotejo de transacciones Project Sync de un DAW independiente

El verificador de Project Sync puede comparar un registro de transacciones del anfitrión con la traza del adaptador y las exportaciones OSTFP. Comprueba ocho eventos con guardado, deshacer, rehacer, reapertura, revisiones en rechazos, resultados de propuestas y hashes guardados. Pasaron quince pruebas de regresión, incluida la importación, reproducción y detección de discrepancias del registro de prueba. Queda pendiente la captura de un DAW independiente.

<a id="公開ソースでportable-dspのwindows-c-abiを照合"></a>
## Comprobación del ABI de C de Portable DSP en Windows desde el código publicado

Se compilaron las DLL de Windows x64 con MSVC y LLVM-MinGW a partir del código publicado del SDK 0.13.1. El ejecutable C enlazado con 0.13.0 produjo la misma salida con ambas sustituciones. Estaban disponibles las 64 funciones del ABI 1 y los 35 identificadores de capacidad. Las pruebas externas de C y C++ y la sonda de memoria Debug también pasaron con MSVC.

<a id="windowsの下限に近いランタイムで安定化候補を実行"></a>
## Reproducción en Windows cerca de las versiones mínimas propuestas

Se cotejaron el paquete npm y la wheel de SDK 0.13.1 y se ejecutaron las pruebas de las nueve operaciones propuestas en Windows con Node.js 22.0.0 y Python 3.11.9. Los resultados de tempo inicial y repeticiones de MusicXML coincidieron byte por byte con los artefactos de la CI publicada.

<a id="sdk-10の安定化候補を操作単位で記録"></a>
## Propuesta de estabilidad de SDK 1.0 por operación

El alcance relaciona nueve operaciones del SDK 0.13.1 con sus nombres públicos, formatos y referencias de verificación. El paquete npm y la wheel instalados pasaron la comprobación de las ocho entradas funcionales con los nombres propuestos. La propuesta abarca la lectura de Core y OSTFP, conversión y validación, operaciones DSP y PCM acotadas y generación de frases sin conexión.

<a id="typescriptの型差分を公開名と入口で特定"></a>
## Localización de cambios de TypeScript por punto de entrada y nombre exportado

Además de comparar los archivos de declaraciones completos, la auditoría relaciona los nombres públicos de cada punto de entrada con sus declaraciones directas. Registra los valores SHA-256 anterior y posterior de las declaraciones modificadas. Al restringir el argumento de generatePhrase en una copia de prueba, se detectó el mismo cambio en la entrada raíz y en Generation.

<a id="pythonの引数省略時の互換性を確認"></a>
## Compatibilidad al omitir argumentos de Python

Se verificó la identidad del marcador de omisión de la selección Comp de audio en vivo en cada módulo de la wheel publicada y de la instalación candidata. La prueba cubrió 138 firmas de métodos y 14 valores predeterminados. Se rechazaron los reemplazos con otro objeto o con None. En la wheel publicada también pasaron las pruebas de selección ponderada para un valor omitido y un None explícito.

<a id="python公開クラスのメソッド互換性を検証"></a>
## Compatibilidad de métodos públicos de Python

Se comparó la wheel publicada del SDK 0.13.1 con una instalación aislada de la misma versión y se comprobaron 138 firmas de métodos del módulo raíz y de los puntos de entrada funcionales. Coincidieron ocho valores predeterminados constantes. El informe enumera seis valores que requieren revisión.

<a id="sdk-0131を互換性検証の基準に更新"></a>
## SDK 0.13.1 como base de compatibilidad

Se volvieron a probar las API públicas con el paquete npm y la wheel publicados en directorios aislados y se cotejaron sus valores SHA-256. Se verificaron 30 conjuntos de exportaciones, 66 archivos de declaraciones, las firmas de los ocho grupos de Python, y la transferencia y recuperación de SQLite. El agregador rechazó siete informes con datos ausentes o incoherentes. El flujo alojado actualizado sigue pendiente.

<a id="sdk-0131を正式公開"></a>
## SDK 0.13.1 publicado

El mismo commit superó la CI en Windows, Ubuntu y macOS y recibió la etiqueta de lanzamiento. Se publicaron el paquete npm, la wheel de Python, el ZIP de fuentes, el informe de verificación y la lista SHA-256. Los cinco archivos descargados coincidieron en tamaño y hash SHA-256. La especificación sigue siendo OSTF 6.0.0.

[Publicado el registro.](../../../releases/receipts/SDK-0.13.1.json) · [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.1) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48710068136)

<a id="sdk-0131の公開範囲"></a>
## Alcance de la versión SDK 0.13.1

SDK 0.13.1 es la versión candidata de mantenimiento para verificar la distribución y la compatibilidad con OSTF 6.0.0. Antes de etiquetar, el commit candidato debe pasar las pruebas de distribución en Windows, Ubuntu y macOS y se deben verificar sus paquetes. La interoperabilidad con DAW independientes y la API estable de SDK 1.0 siguen pendientes.

<a id="累積変更を分離したソースツリーで検証"></a>
## Verificación de cambios acumulados en un árbol de código separado

Se verificó la documentación en cuatro idiomas en un árbol temporal formado con el ZIP fuente y 54 archivos con cambios locales. El borrador no rastreado permaneció en su ubicación original. Pasaron las comprobaciones de 636 páginas, 89.683 enlaces locales y 195 ilustraciones, así como el índice de API pública y la validación estática del flujo de distribución.

<a id="ostf-tools検証スクリプトの改行を環境間で統一"></a>
## Unificación de los finales de línea de los scripts de verificación de OSTF Tools

Se restauraron los finales LF del commit publicado en el verificador y se fijaron en LF los dos scripts del anfitrión de referencia. Con la conversión automática de Windows activa, los tres archivos extraídos coincidieron byte a byte con el commit. Las pruebas de macOS con AUv3 y AUv3/CLAP también pasaron con el verificador del árbol de trabajo.

<a id="公開時のmacos-auv3clap保存記録をwindowsで再照合"></a>
## Comprobación en Windows de los guardados AUv3 y CLAP publicados de macOS

Se descargaron dos artefactos de CI de macOS del commit publicado del SDK 0.13.0 y se cotejaron sus SHA-256 con GitHub. El verificador del ZIP fuente publicado validó ocho exportaciones OSTFP del par AUv3 y ocho de la sesión mixta AUv3 y CLAP, además de un informe de guardado directo de AUv3. La comprobación sin conexión en Windows verificó el PCM, Undo y la conservación del estado observados en macOS.

<a id="公開sdkでvst3とclapの混在保存を照合"></a>
## Verificación del guardado mixto de VST3 y CLAP con el SDK publicado

Con el npm y el wheel del SDK 0.13.0 publicado, el anfitrión de referencia de Windows guardó un dispositivo VST3 y otro CLAP en el mismo OSTFP. Ocho exportaciones verificaron que solo cambió el estado del dispositivo editado, que ambos flujos PCM coincidieron tras reiniciar, que se rechazaron propuestas obsoletas y que funcionó Undo. También se comprobaron sin conexión las exportaciones y las identidades de ambos plug-ins.

<a id="nodejs-22131とpython-3119で実vst3の同期を照合"></a>
## Verificación de la sincronización VST3 nativa con Node.js 22.13.1 y Python 3.11.9

El anfitrión de referencia en Windows superó 11 etapas de Project Sync con SQLite y el SDK 0.13.0 publicado en Node.js 22.13.1 y Python 3.11.9. Los siete archivos OSTFP, los tres archivos de intercambio VST3 y la traza coincidieron byte a byte con la captura en Node.js 24.19.0 y Python 3.12.14.

<a id="更新したproject-sync検査を実vst3で再実行"></a>
## Repetición de la verificación actualizada de Project Sync con un VST3 nativo

Con instalaciones aisladas del SDK 0.13.0 publicado, el anfitrión de referencia en Windows repitió las 11 etapas de Project Sync con el mismo VST3 nativo de prueba. Las siete exportaciones OSTFP de guardado, reapertura, Undo, Redo y rechazos, junto con el descriptor, la solicitud y la propuesta VST3, coincidieron byte a byte con la ejecución anterior. La comprobación sin conexión pasó con el verificador actualizado.

<a id="project-syncの実ホスト検査で取引ログの更新を確認"></a>
## Comprobación de un registro nuevo en la verificación en vivo de Project Sync

Si se indica el ejecutable de la DAW y su registro para Project Sync en vivo, el verificador rechaza registros vacíos o que no cambiaron durante la ejecución. La importación y la comprobación sin conexión validan el registro conservado y su identidad. Las 14 pruebas de regresión simuladas pasaron en Windows. Queda pendiente la medición en una DAW independiente.

<a id="検証済み配布物で草案候補スキーマの工程を実行"></a>
## Pruebas de esquemas de borrador y candidato con los paquetes verificados

Se cotejaron los hashes de npm y wheel con el informe de Windows y se ejecutaron las pruebas adicionales de esquemas en las mismas instalaciones. Se compilaron los 18 esquemas públicos y el catálogo regenerado coincidió con el resultado anterior de Windows. Core y OSTFP superaron las pruebas de edición y reapertura de título y subtítulo y rechazaron cambios fuera de la edición.

<a id="windowsの配布検査を再実行しレポートを照合"></a>
## Finalización de la repetición de distribución en Windows y verificación del informe

Con el mismo límite de 600 segundos por proceso hijo que el CI, se completaron las compilaciones y comprobaciones de npm y wheel, incluida la etapa de CLI que antes excedió su tiempo. Se cotejaron el informe, los archivos, los perfiles, los avisos y las pruebas de MusicXML, Lite y SQLite. Esta ejecución no activó las comprobaciones adicionales de esquemas y el árbol tenía cambios sin confirmar, por lo que el informe es evidencia local.

<a id="python-wheelの生成時刻をソースコミットに揃える"></a>
## Uso de la fecha del commit de origen al construir wheels de Python

Las reconstrucciones de los wheels en Windows tenían el mismo contenido en los 82 archivos y solo diferían en las fechas del ZIP. Dos compilaciones con la fecha del commit de origen coincidieron byte a byte. El CI de distribución usa ahora ese ajuste.

<a id="conversion-apiの配布検査をsdk対応表と連動"></a>
## Comprobación de las API de Conversion instaladas con el alcance del SDK

El alcance del SDK aporta los nombres de las API de informes de Core y OSTFP a Lite para comprobar las entradas funcionales en ambos lenguajes. También aporta el identificador de tempo inicial de MusicXML para cotejarlo con los perfiles instalados. En los paquetes publicados 0.13.0, siete casos de conversión Lite cumplieron el contrato de resultados, candidatos y diagnósticos en ambos lenguajes.

<a id="展開したソースzipから資料と曲サンプルを検証"></a>
## Verificación de manuales y canciones de ejemplo desde el ZIP extraído

Se restauró la referencia 5.4 desde el ZIP extraído y se comprobaron 636 páginas en cuatro idiomas y 89.615 enlaces locales. Pasaron los 13 ejemplos de canciones de la versión fija 5.4 y el par de archivos Core y OSTFP de la versión 6.0. El verificador coteja los enlaces del índice generado con todos los miembros y rechazó enlaces ausentes y destinos incorrectos.

<a id="規格とsdkのソースzipを全ファイル照合"></a>
## Verificación de todos los archivos del ZIP de la especificación y del SDK

El CI de distribución verifica ahora el SHA-256 del ZIP y su recibo, las sumas de todos los archivos, las versiones de la especificación y del SDK y el commit de origen. En Windows se generaron dos archivos idénticos desde el mismo commit de develop y se verificaron los 2.913 miembros de cada copia. Se rechazaron los archivos de prueba con sumas ausentes, contenido modificado o una versión o commit incorrectos.

<a id="配布互換性とc-abiの比較基準を統一"></a>
## Una misma referencia publicada para la compatibilidad de paquetes y la ABI de C

Las comprobaciones de npm y wheel, la repetición de la ABI de C de Portable DSP y la agregación de distribución usan ahora el mismo registro de publicación del SDK 0.13.0. La etiqueta y el registro identifican el mismo commit. De los 179 archivos de Portable DSP comparados entre Git y el ZIP publicado, 95 coincidieron byte a byte y 84 solo diferían en los finales de línea. La comprobación estática del flujo pasó.

<a id="portable-dspのabi再試験結果をci成果物に追加"></a>
## Conservación de los resultados de la repetición ABI de Portable DSP como artefactos de CI

La prueba de sustitución de bibliotecas con el ejecutable C del SDK 0.13.0 guarda en JSON los SHA-256 del ejecutable y de las bibliotecas, además de la salida observada. Cada tarea de Linux, Windows y macOS puede conservar su informe. En Windows se guardó el informe con DLL idénticas byte a byte y la verificación estática del flujo pasó. Las tareas actualizadas de GitHub Actions aún no se han ejecutado.

<a id="portable-dspのdebugrelease導入を検証"></a>
## Verificación de las instalaciones Debug y Release de Portable DSP

Se compiló Portable DSP desde el ZIP de código fuente del SDK 0.13.0 publicado con MSVC en Windows. Los hashes confirmaron que, con un prefijo compartido, ambas configuraciones de CMake apuntaban a las últimas bibliotecas instaladas. Con prefijos separados, cada configuración superó las 23 pruebas de C++ y la prueba de la ABI de C. Se actualizaron las instrucciones en cuatro idiomas.

<a id="npm配布物のtypescript型宣言66件を照合"></a>
## Comparación de 66 archivos de declaraciones TypeScript de los paquetes npm

Los 66 archivos de declaraciones del SDK 0.13.0 publicado y del paquete local de Windows coincidieron tras normalizar los finales de línea. En una copia de prueba que cambió de número a cadena un argumento de generación de frases, las comprobaciones de exportaciones y ejemplos existentes pasaron y el informe identificó el archivo modificado.

<a id="配布ciの集約で互換性試験の結果を確認"></a>
## Comprobación de los resultados de compatibilidad al agregar el CI de distribución

Al importar el informe de compatibilidad, el CI de distribución comprueba la conservación de las API públicas, los resultados de los ejemplos en TypeScript y la transferencia bidireccional de SQLite con recuperación tras interrupciones. Rechaza los informes incompletos aunque coincidan el commit candidato y los hashes de los paquetes.

<a id="jsonの全項目図を4言語で再生成して照合"></a>
## Regeneración y comprobación de los diagramas JSON en cuatro idiomas

Se regeneraron los diagramas a partir de la versión 6.0 vigente, la referencia fija 5.4 y los borradores. Los 584 archivos, con 70 diagramas por idioma, coincidieron con los del repositorio tras normalizar los finales de línea. El índice incluye 19 familias y siete puntos de entrada registrados. [Diagramas de parámetros JSON](../../../images/schema-diagrams/ja/README.md)

<a id="公開版とローカル配布物でフレーズ生成を照合"></a>
## Comparación de la generación de frases con paquetes publicados y locales

Con el SDK 0.13.0 publicado y los paquetes compilados localmente en Windows, JavaScript y Python adoptaron candidatos creados sin conexión en proyectos OSTFP de 4/4 y 3/4 y volvieron a abrirlos. Las cuatro salidas de cada compás coincidieron byte a byte. Se comprobaron las cantidades de notas de melodía principal, bajo y batería, la conservación del enrutamiento y los recursos, y la actualización de los hashes del manifiesto y de Production Session.

<a id="ローカルの配布検査を一通り実行"></a>
## Ejecutar las comprobaciones locales de distribución

Se reconstruyeron el paquete npm y el wheel desde el árbol de trabajo actual en Windows. Tras la instalación aislada, se verificaron la CLI, las API agrupadas, la conformidad de esquemas y los recorridos de ida y vuelta de Core y OSTFP. También pasaron la verificación de los artefactos, incluidos los avisos, y la comparación con el SDK 0.13.0 publicado. La comprobación de candidato limpio rechazó el informe porque el árbol de trabajo tenía cambios sin confirmar. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

Se verificaron los mismos paquetes con Node.js 22.0.0 y Python 3.11.9. Las API agrupadas se cargaron y los resultados de tempo inicial y repeticiones de MusicXML coincidieron byte por byte con el registro de distribución.

<a id="配布物のライセンスと第三者通知を照合"></a>
## Verificar licencias y avisos de terceros de la distribución

Se cotejaron los cinco archivos de licencia y avisos del paquete npm y el wheel publicados del SDK 0.13.0 con sus fuentes. También se verificó la licencia de Portable DSP en el ZIP de fuentes publicado y en la instalación local. Las comprobaciones rechazaron un archivo npm sin el aviso de terceros, un wheel con un aviso de Unicode modificado y una evidencia con un hash de aviso modificado. [Alcance de las licencias](../LICENSE-POLICY.md)

<a id="変換apiの初回収録版と機能宣言を照合"></a>
## Verificar la primera versión y las capacidades declaradas de las API de conversión

Los paquetes publicados confirmaron que las API de importación MusicXML y los informes de conversión Lite se incluyeron por primera vez en el SDK 0.13.0. Ambos perfiles declaran la importación del tempo inicial. La importación de repeticiones está disponible en la API pública de Python y cuenta con pruebas de ejecución. Se registraron estas diferencias en la tabla de alcance y se superó la comprobación de las entradas agrupadas. [SGD alcanza](../../../../sdk/SCOPE.json)

<a id="公開sdkとの互換性比較を配布ciに追加"></a>
## Comparar el SDK candidato con la versión publicada en la CI de distribución

Se añadió un paso de distribución en Ubuntu que verifica los paquetes publicados del SDK 0.13.0 y los compara con las instalaciones del candidato. En Windows, las versiones de Node.js y Python fijadas por la CI verificaron 30 superficies por lenguaje y punto de entrada, además del consumidor TypeScript de grupos. El trabajo de Ubuntu actualizado sigue pendiente. [Comprobaciones de compatibilidad de la API pública](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

El informe de compatibilidad registra el commit candidato y los hashes SHA-256 del paquete npm y el wheel. La agregación de distribución los vuelve a comprobar. Una prueba con un archivo Python instalado modificado se rechazó antes de comparar la API pública.

Se volvió a ejecutar localmente la comprobación de la matriz con las pruebas de los tres entornos de publicación del SDK 0.13.0. El comando original reprodujo byte por byte el informe publicado. La comprobación actualizada incorporó el informe de compatibilidad y rechazó una copia con el SHA-256 del wheel modificado.

<a id="portable-dspの配布ciにsdk-0130のc-abi比較を追加"></a>
## Añadir la comparación de la ABI de C del SDK 0.13.0 a la CI de distribución

En Windows x64, un ejecutable de C enlazado con el SDK 0.13.0 publicado produjo la misma salida al sustituir la DLL por una compilada localmente. La comprobación también registra el resultado y la identidad de los bytes cuando ambas bibliotecas coinciden. Queda pendiente ejecutar los trabajos actualizados de GitHub Actions. [Verificación de Portable DSP](../sdk/portable-dsp/README.md)

<a id="python公開apiの既定値を照合"></a>
## Comparar los valores predeterminados de la API pública de Python

La comparación del wheel publicado del SDK 0.12.0 con la instalación de 0.13.0 confirmó que se conservaron 240 valores predeterminados de la API raíz. La autocomparación de 0.13.0 verificó 261 y registró nueve valores, entre ellos funciones, que requieren otra comprobación. Se rechazó una copia de prueba cuyo valor numérico predeterminado cambió y que conservaba el nombre y el carácter opcional del argumento. [Comprobaciones de compatibilidad de la API pública](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="typescriptの機能別入口を使う利用側コードを検証"></a>
## Verificar un consumidor TypeScript de las entradas agrupadas

Se comprobó y ejecutó un consumidor TypeScript con el SDK 0.13.0 publicado para aplicar el tempo inicial de MusicXML de 108.125 a Core, recibir la actualización mediante Project Sync y validar el OSTFP. La comprobación de tipos rechazó una copia de prueba que conservaba el nombre público de la función de conversión y añadía un argumento obligatorio. [Comprobaciones de compatibilidad de la API pública](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="portable-dspの公開版どうしでc-abiを照合"></a>
## Comparar la ABI de C entre versiones publicadas de Portable DSP

Se compilaron DLL para Windows x64 a partir de las etiquetas de SDK 0.12.0 y 0.13.0. Se conservaron las 48 funciones de C exportadas y las cinco declaraciones de estructuras públicas. Un ejecutable de C enlazado con 0.12.0 produjo el mismo resultado con la DLL 0.13.0. Ambas bibliotecas informaron de la ABI 1 y 0.13.0 ofrece una función para enumerar los identificadores de capacidades. [Prueba de sustitución de biblioteca con ABI de C](../sdk/portable-dsp/README.md)

<a id="sdk-0130の公開配布物でproject-syncを検証"></a>
## Verificar Project Sync con los paquetes publicados del SDK 0.13.0

Se instalaron de forma aislada en Windows el paquete npm y el wheel publicados. El anfitrión de referencia y el módulo de prueba VST3 nativo verificaron once etapas y siete archivos OSTFP, incluidos el guardado, la reapertura, deshacer, rehacer y el rechazo de una solicitud de una conexión anterior a la reapertura. Una prueba con un DAW independiente requiere un adaptador que registre sus propias ediciones y operaciones de guardado. [Procedimiento de verificación de Project Sync](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="sdk-0130の機能別apiを互換性検証に追加"></a>
## Comprobar la compatibilidad de las API agrupadas del SDK 0.13.0

Se comprobaron diez entradas del paquete npm publicado y ocho módulos agrupados del wheel publicado. La comprobación rechazó una copia que había perdido una exportación del grupo Core todavía disponible en la raíz de Python y una copia modificada del paquete npm instalado. También pasó la comparación existente con la versión 0.12.0. [Comprobaciones de compatibilidad de la API pública](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="sdk-0130の正式公開"></a>
## Publicación del SDK 0.13.0

Se compilaron e instalaron de forma aislada el paquete npm y el wheel en Windows, Ubuntu y macOS. Se descargaron los cinco archivos publicados y se verificaron sus tamaños y hashes SHA-256. La edición de la especificación sigue siendo OSTF 6.0.0. [Resultados públicos](../../../releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

<a id="sdk-0130の正式公開に向けた候補を整理"></a>
## Preparar el alcance del SDK 0.13.0

El SDK 0.13.0 se basa en OSTF 6.0 y cubre las API agrupadas, la conversión parcial de MusicXML, Project Sync y Portable DSP. Se publicará tras verificar la compatibilidad y la distribución del mismo commit. [Notas de la versión SDK 0.13.0](releases/SDK-0.13.0.md)

<a id="musicxmlの下限試験を配布アーカイブと照合"></a>
## Verificar las pruebas de MusicXML en las versiones mínimas con los archivos de distribución

Antes de probar MusicXML, coteja los archivos del SDK instalado con el contenido original del paquete npm y el wheel. La prueba también rechaza un archivo sustituido que no altera el resultado de la conversión. [Verificación de la distribución del SDK](RELEASE_POLICY.ja.md)

<a id="不正な通知を拒否してproject-syncの更新を続ける"></a>
## Rechazar avisos mal formados y continuar la actualización de Project Sync

Ambos SDK devuelven el mismo diagnóstico cuando se recibe un aviso mal formado durante una lectura pendiente. La lectura conserva su ID de suscripción y revisión, y una respuesta válida aún puede actualizar la vista. [Ejemplo ejecutable de Project Sync](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="不正な読み取り範囲をostf-toolsの共通診断で拒否"></a>
## Rechazar ámbitos de lectura inválidos con el mismo diagnóstico de OSTF Tools

Python y JavaScript devuelven el mismo diagnóstico cuando una suscripción recibe un objeto o una lista como ámbito de lectura. La prueba usó la suscripción y el permiso de edición existentes para añadir una escala y restaurar el original con Deshacer. [Ejemplo ejecutable de Project Sync](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="ostf-toolsの初期接続を記録して再検証"></a>
## Registrar y reproducir la inicialización de OSTF Tools

Las pruebas de edición de Core independiente y OSTFP guardan la oferta del anfitrión, la identidad de la herramienta, sus operaciones y el esquema de configuración. La reproducción comprueba el resumen criptográfico y el contenido del intercambio. [Verificación de interoperabilidad con DAW](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="javascriptの機能別apiを実行時に照合"></a>
## Comprobar las API agrupadas de JavaScript en tiempo de ejecución

La prueba carga el paquete npm instalado por los mismos puntos de entrada que usa una aplicación y verifica que incluya las API de ejecución que declara el código fuente. Coincidieron los 66 nombres de ocho grupos. Se rechazó una copia en la que se eliminó una exportación de ejecución de Core sin quitar su declaración de tipo. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="pythonの機能別apiをソースとwheelで照合"></a>
## Cotejar las API agrupadas de Python en el código fuente y el wheel

La prueba coteja todos los nombres públicos de las API agrupadas de Python del wheel con el código fuente. Coincidieron los 138 nombres de ocho grupos. Una copia cuya lista pública de Core omitía `package_score` fue rechazada. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

Se añadió la misma comprobación para TypeScript. Coincidieron las 130 declaraciones del paquete npm intacto. Se rechazó una copia a la que le faltaba una exportación de solo tipo de Rendering.

<a id="機能別apiの型宣言を配布検査で照合"></a>
## Comprobar las declaraciones de tipos de las API agrupadas

La prueba comprueba que los puntos de entrada del paquete npm instalado comparten las declaraciones de la raíz, incluidas las exportaciones de solo tipo. Cotejó 130 declaraciones de ocho grupos en el paquete intacto y rechazó una copia que contenía un tipo de Rendering distinto. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="portable-dspのc-abiで先読みより短い入力を検証"></a>
## Verificar entradas más cortas que la anticipación con la ABI de C de Portable DSP

Con tres fotogramas de anticipación y uno de entrada, se descartan los tres primeros fotogramas de las salidas de procesamiento y vaciado para obtener un fotograma limitado. La prueba con la biblioteca instalada en Windows alternó búferes planares y entrelazados. [Limitador mediante la ABI de C](../sdk/portable-dsp/README.md)

<a id="reproducibilityの依存先idの診断を統一"></a>
## Unificar los diagnósticos de ID de dependencias de Reproducibility

Para un OSTFP 5.4, la comprobación de recursos indica la ubicación del array si hay ID de dependencia repetidos y la de cada elemento que no es una cadena. JavaScript y Python devuelven los mismos diagnósticos. [Contrato del validador](../sdk/API_REFERENCE.md)

<a id="60-ostfpのスコア検証にメンバーパスを追加"></a>
## Incluir la ruta del miembro al validar la partitura de un OSTFP 6.0

Si una partitura dentro de un OSTFP 6.0 contiene un problema como una referencia a una voz inexistente, la validación devuelve la ruta del miembro según el manifiesto junto con el JSON Pointer. [Contrato del validador](../sdk/API_REFERENCE.md)

<a id="musicxmlの反復記号と括弧の省略を報告"></a>
## Informar de los detalles omitidos de repeticiones y casillas de MusicXML

Cuando se omiten detalles como el adorno de repetición o el texto de las casillas primera y segunda, se informa de la parte, el compás y la posición en la barra de compás. Tanto Core independiente como OSTFP devuelven una conversión parcial con el orden de reproducción solo si se autorizan las omisiones. [Ejemplo de importación de repeticiones](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="musicxmlのテンポ記号で省略される書式を報告"></a>
## Informar del formato omitido en las indicaciones de tempo de MusicXML

La importación del tempo inicial indica la ubicación de origen cuando omite paréntesis, fuentes u otros detalles similares. De forma predeterminada no devuelve un candidato. Con permiso explícito devuelve una conversión parcial con el valor de tempo y la indicación básica. [Ejemplos de importación de MusicXML](../examples/sdk/musicxml-playback/README.md)

<a id="sqliteの確定直後にプロセスが終了した場合を検証"></a>
## Verificar la recuperación tras la salida de un proceso justo después de confirmar una transacción en SQLite

Con los paquetes npm y wheel instalados, el SDK del otro lenguaje pudo volver a abrir el punto de control después de que el proceso de escritura confirmara un evento en SQLite y terminara antes de responder. Reenviar el mismo evento mantuvo intactos la revisión y los bytes guardados. [Procedimiento de auditoría de la distribución](RELEASE_POLICY.ja.md)

<a id="crustプレビューの試験記録を3環境で照合"></a>
## Comparar los registros de pruebas de C++ y Rust en tres plataformas

La agregación de los lectores nativos vuelve a comprobar la plataforma, el commit, los SHA-256 de los registros y binarios y los recuentos de pruebas de Linux, macOS y Windows. [Verificación de los lectores nativos](RELEASE_POLICY.ja.md#native-reader-matrix)

<a id="windowsのmusicxml下限試験を配布報告と照合"></a>
## Cotejar las pruebas de MusicXML en Windows con el informe de distribución

La agregación de CI coteja las versiones de Node.js y Python registradas en las pruebas de versiones mínimas de Windows, los dos resultados de MusicXML y el SHA-256 del informe original de distribución. [Procedimiento de auditoría de la distribución](RELEASE_POLICY.ja.md)

<a id="配布用cとrustで単体スコアの読み取りを検証"></a>
## Verificar la lectura de una partitura independiente con las distribuciones de C++ y Rust

En Windows, proyectos consumidores de C++ y Rust separados del SDK comprobaron posiciones fraccionarias de muestras en un archivo de partitura independiente y el SHA-256 de la grabación. C++ usó un paquete CMake instalado y Rust un crate recién construido. El flujo de distribución incluye las mismas comprobaciones. [Uso de C++](../sdk/cpp/README.md#use-the-installed-c-reader) · [Uso de Rust](../sdk/rust/README.md)

<a id="sdkの対応下限でmusicxmlとsqliteを検証"></a>
## Verificar MusicXML y SQLite en las versiones mínimas de ejecución

Los SDK instalados con Node.js 22.0.0 y Python 3.11.9 generaron resultados de MusicXML idénticos a los de la prueba de distribución. La misma comparación se añadió al flujo de Windows. Los conflictos de guardado y la reapertura con SQLite se verificaron en Node.js 22.13.1. [Procedimiento de verificación de los paquetes distribuidos](../sdk/README.md#隔離した配布物の検証)

<a id="musicxmlの公開範囲と配布apiを照合"></a>
## Comprobar el alcance de MusicXML frente a la API distribuida

El alcance enumera las operaciones de importación de MusicXML por lenguaje. El grupo Conversion instalado expone las funciones requeridas y se volvió a verificar la compatibilidad con los paquetes publicados del SDK 0.12.0. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md)

<a id="保存したclapサイドチェーンを配布sdkで再現"></a>
## Reproducir los ajustes de sidechain CLAP guardados con el SDK distribuido

Las compilaciones Windows de MSVC y LLVM-MinGW reabrieron las curvas de sidechain guardadas por la otra. LLVM-MinGW también verificó ejemplos guardados en Linux y macOS. El renderizado empieza cuando la sonda confirma la restauración del estado nativo. Un estado dañado bloquea el renderizado. [Procedimiento de guardado y reapertura](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

<a id="インストール済みportable-dspでclapを検証"></a>
## Verificar CLAP con Portable DSP instalado

La compilación de LLVM-MinGW en Windows enlazó los módulos CLAP con el paquete Portable DSP instalado. El anfitrión de referencia y el validador independiente se ejecutaron con PATH limitado a los directorios de sistema de Windows. El instrumento CLAP y la ABI de C produjeron la misma salida estéreo en PCM16 y PCM24. [Instrucciones para compilar CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="windowsの異なるコンパイラ間でportable-dspのc-abiを照合"></a>
## Verificar la ABI de C de Portable DSP entre compiladores de Windows

Una aplicación C existente enlazada con MSVC y otra enlazada con LLVM-MinGW produjeron la misma salida al sustituir su DLL por la compilada con el otro compilador. La verificación usa el nombre de importación original solo en su directorio de prueba y registra ambos nombres. [Procedimiento de verificación de la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="vst3とclapの状態を配布sdkで照合"></a>
## Verificar el estado de VST3 y CLAP con el SDK distribuido

El wheel distribuido editó por turnos las ganancias VST3 y CLAP y comprobó el PCM después de guardar, reiniciar y deshacer. El paquete npm distribuido abrió ocho archivos OSTFP y verificó que el otro complemento conservaba su estado y que deshacer restauraba el estado anterior. [Procedimiento de verificación de puntos de guardado](../examples/sdk/tools-editing/README.md#verify-vst3-clap-checkpoints)

<a id="配布sdkでvst3の保存と再読込を検証"></a>
## Verificar el guardado y la reapertura de VST3 con el SDK distribuido

La comparación de guardado y reapertura de VST3 usa el mismo SDK instalado en el proceso principal y en los procesos de escritura y reapertura. El host de referencia capturó 11 etapas de Project Sync y siete exportaciones OSTFP, que se verificaron sin conexión. [Procedimiento de verificación de VST3](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="sdk配布報告でmusicxmlの反復試験を確認"></a>
## Comprobar las pruebas de repetición de MusicXML en los informes de distribución del SDK

Para comprobar un informe de distribución actual se requieren los resultados de las pruebas de importación del tempo inicial y de las repeticiones de MusicXML. La comprobación estándar sigue admitiendo informes históricos con las pruebas registradas en su momento.

<a id="ostfpの反復取り込みをpython-conversion-apiで公開"></a>
## Exponer la importación de repeticiones en OSTFP mediante la API Conversion de Python

Antes de generar el candidato a guardar, se revisan la correspondencia de compases y los miembros afectados. Si el OSTFP tiene grabaciones, cada visita indica su intervalo en el archivo WAVE de origen. [API de importación de repeticiones en OSTFP](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

<a id="ostfpの反復取り込みをpython-sdkの内部に移設"></a>
## Trasladar la importación de repeticiones OSTFP al SDK de Python

El paquete de Python incluye la validación del archivo, la revisión de los intervalos de grabación y la preparación de candidatos de repetición. Los comandos de referencia de tempo y repetición comparten este código.

<a id="ostfpの反復候補を承認済みの入力から作る"></a>
## Preparar una repetición OSTFP a partir de entradas aprobadas

La implementación de referencia de OSTFP rechaza, antes de abrirlo, un archivo que cambió tras la vista previa y señala los valores que no se pueden representar en JSON. Volver a aplicar un plan existente devuelve los bytes originales del archivo.

<a id="musicxmlの反復をpythonのconversion-apiから取り込む"></a>
## Importación de repeticiones de MusicXML mediante la API Conversion de Python

El wheel incorpora la vista previa y la preparación de un candidato para importar una repetición de MusicXML a un Core independiente existente mediante un mapa explícito. Se conservan las API y los comandos de referencia existentes, y otra aplicación puede usar las funciones de Python. [API de importación de repeticiones](../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

<a id="musicxmlの反復を録音付きostfpでプレビュー"></a>
## Vista previa de una repetición de MusicXML en un OSTFP con grabaciones

Un proyecto con grabaciones PCM WAVE puede previsualizar los fotogramas de origen y el agotamiento de la ventana en cada visita. La preparación del candidato exige la misma vista previa revisada y conserva los bytes del WAV. [Importar repeticiones con grabaciones](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの反復候補をnpmとwheelで照合"></a>
## Verificación de candidatos de repetición de MusicXML con npm y wheel

El SDK de npm abre los candidatos Core y OSTFP producidos con el wheel de Python y comprueba el orden de las notas en ocho visitas y la conservación del WAV. Si cambia el mapa de compases después de la vista previa, Core independiente y OSTFP devuelven el mismo diagnóstico. [Importar una repetición de MusicXML](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの冒頭テンポと同じ位置にある強弱ペダルの省略を報告"></a>
## Aviso de omisión de dinámica y pedal en el tempo inicial de MusicXML

La dinámica de reproducción y las órdenes de pedal del mismo elemento sound que el tempo inicial se registran como omisiones. La conversión estricta no genera un candidato. Si se permiten omisiones, devuelve un candidato de tempo y la ubicación original. [Procedimiento de conversión de MusicXML](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="rustのcargoアーカイブを外部アプリから利用"></a>
## Uso del archivo Cargo de Rust en una aplicación externa

Las pruebas de grupos de API incluyen una partitura pequeña para poder ejecutarse desde el archivo Cargo local. La verificación de distribución también lee el título y el nombre de la pista desde un proyecto Cargo independiente. [Uso del SDK Rust en otra aplicación](../sdk/rust/README.md#use-the-crate-from-a-separate-application)

<a id="インストールしたc-sdkを外部プロジェクトから利用"></a>
## Uso del SDK C++ instalado desde un proyecto externo

En Windows, un proyecto CMake externo usó el SDK C++ desde otra ubicación para leer archivos OSTFP sin compresión y con Deflate. La configuración que solo incluye el lector ZIP también pasó. La verificación de distribución conserva el registro y el ejecutable del ejemplo externo. [Instalación del SDK C++](../sdk/cpp/README.md#use-the-installed-c-reader)

<a id="ostf-toolsの起動編集記録を配布検証の集約ジョブで照合"></a>
## Verificación de arranque y edición de OSTF Tools en el trabajo de agregación de distribución

Los registros de los tres ejecutores incluyen ahora el sistema operativo de captura. El trabajo de agregación verifica la confirmación de cierre, el guardado, la acción de deshacer y el reinicio tras un conflicto. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="外部ホスト検証にostf-toolsの終了応答を追加"></a>
## El cierre de OSTF Tools se añade a la verificación de anfitriones externos

Para Core independiente y OSTFP se verifica la edición y la acción de deshacer tras una confirmación válida, y que el estado se conserva ante un ID incorrecto o un rechazo. La solicitud recibida y la respuesta preparada por la herramienta se conservan para verificarlas de nuevo sin iniciar el anfitrión. [Verificación del arranque y la edición](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="ostf-toolsの接続終了を2つの参考ホストで確認"></a>
## Cierre de OSTF Tools verificado en dos anfitriones de referencia

Cuando la herramienta declara que admite la confirmación de cierre, los anfitriones de referencia de JavaScript y Python esperan su confirmación y salida correcta antes de previsualizar o aplicar la propuesta. Las 14 pruebas de Windows pasaron, incluido el cierre por EOF de las herramientas anteriores. Una confirmación incorrecta o rechazada o un vencimiento del plazo dejaron intactos la partitura, el punto de control SQLite y el estado de deshacer. Queda pendiente la verificación en DAW independientes y otros sistemas operativos. [Comportamiento de los anfitriones de referencia](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="portable-dspのrelease-dllでブロック処理時間を測定"></a>
## Medir el procesamiento de bloques de Portable DSP con la DLL Release

Un programa C independiente en Windows llamó de forma consecutiva a un FIR, un compresor con cadena lateral automatizada y un limitador con anticipación. En tres ejecuciones a 48 kHz con bloques de 256 tramas, la mediana de 20 000 bloques fue de 43,5 a 44,9 µs y el p99 de 138,0 a 148,2 µs. Los recuentos por encima del período de bloque de 5,333 ms fueron 1, 0 y 0. [Medición del montón en la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのdllをまたぐメモリー確保を検証"></a>
## Verificar el uso del montón en la DLL de Portable DSP

Con una compilación Debug de Windows se midieron el retardo, las rampas de ganancia, el FIR, la compresión con cadena lateral y el procesamiento y vaciado del limitador con anticipación mediante la API de C. La prueba observó asignaciones y liberaciones del CRT durante la preparación y destrucción del retardo, y ninguna durante el procesamiento preparado. [Medición del montón en la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのcハンドルを並行処理で検証"></a>
## Verificar manejadores C independientes de Portable DSP en paralelo

Tres hilos procesaron retardos de distinta duración con la ABI de C instalada en Windows. Cada manejador conservó su historial al alternar entre búferes intercalados y planares. Dos programas C anteriores enlazados con la ABI 1 produjeron la misma salida con la DLL de reemplazo. [Usar Portable DSP](../sdk/portable-dsp/README.md)

<a id="musicxml変換結果を配布監査に保存"></a>
## Guardar los resultados de conversión de MusicXML en la auditoría de distribución

La evidencia de distribución conserva los resultados de la conversión del tempo inicial para comprobar que coincidan en Windows, Ubuntu y macOS. Con tres entornos simulados, el verificador detectó resultados ausentes o modificados. [Procedimiento de verificación de la distribución](RELEASE_POLICY.ja.md)

<a id="冒頭テンポ変更後の録音クリップの出力を検証"></a>
## Verificar la reproducción de grabaciones tras cambiar el tempo inicial

Los cinco puntos de guardado OSTFP del host de referencia del SDK aportaron dos WAV cada uno. El motor de otro DAW procesó las diez pistas por separado a 48 kHz y se compararon con las muestras originales. A 100 BPM el inicio de la grabación pasó de la muestra 24 000 a la 28 800, y el de la sobregrabación pasó de la 36 000 a la 43 200. También coincidieron el desplazamiento en la fuente y el silencio final. [Verificación de la reproducción de grabaciones](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="保存済みの再生テンポを使うmusicxml取り込みを検証"></a>
## Verificar la importación de MusicXML con un tempo de reproducción guardado

El caso conserva los 108.125 BPM de un score Core 6.0 válido y añade una marca de negra con puntillo a 90. npm y wheel produjeron bytes idénticos. La entrada y cuatro resultados cumplieron el esquema público de Core. [Verificar el tempo inicial](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

Un DAW de Windows de otro repositorio abrió archivos Core independientes y OSTFP, cambió la velocidad de seis notas y guardó copias. Al reabrirlas, ambas partituras coincidieron y conservaron la línea de tiempo de reproducción y la indicación de tempo.

En el motor de reproducción sin conexión del mismo DAW se usó un instrumento de prueba que emite un pulso breve por cada Note On. A 48 kHz, una negra a 108.125 BPM situó el pulso en la muestra 26 636. Al conservar la indicación escrita y cambiar el tempo de reproducción a 120 BPM, el pulso pasó a la muestra 24 000. El PCM coincidió antes y después de añadir la indicación y antes y después de guardar en el DAW. Queda por verificar la salida física de audio y la reproducción con instrumentos normales.

<a id="conversionからostfpのスコアを取り出す"></a>
## Extraer el score de OSTFP desde Conversion

Los puntos de entrada de TypeScript y Python exponen la extracción del score. Un proyecto con recursos de audio permitió verificar los bytes del OSTFP original y del score extraído, así como la lista de miembros omitidos. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)
