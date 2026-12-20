<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 1301–1400

<a id="和声の読み取り元が遅れても曲名側を更新"></a>
## Actualizar el título mientras se retrasa el lector de armonía

Desde develop 3397509d, solo el lector de armonía queda en revisión 10. Tras el aviso 11, el título leyó una vez. Armonía no devolvió vista antigua y mantuvo la solicitud 11 pese al aviso tardío 10. Cuando alcanzó la revisión leyó una vez sin otro aviso. Se reprodujeron registros JavaScript y Python. Pasaron sonda VST3 Windows, Core y OSTFP de audio con Python. No se verificaron DAW de terceros. Seguía revocar la suscripción de armonía en espera. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込と直後の編集の通知を逆順で再生"></a>
## Reproducir en orden inverso los avisos de recarga y edición posterior

Desde develop f8cb5abb, `sdk/cpp/tests/tools_project_sync_vst3.cpp` reproduce avisos JavaScript y Python fuera de orden. La escala confirmada en revisión 11 llega antes que la recarga 10 y luego llega un duplicado 11. Los Tools de título y armonía leyeron una vez la 11; recibir después la 10 no añadió lecturas. Pasaron la recompilación de Windows y OSTFP con audio y Python. No se verificaron DAW de terceros. Seguía dejar una fuente en revisión 10. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="javascriptとpythonの通知を同じwindows-vst3で照合"></a>
## Comparar avisos de JavaScript y Python en el mismo VST3 Windows

Desde develop c5d2c852, el host Python registra diez etapas de avisos y vistas en un SQLite independiente. Revisión, presencia de aviso y valores JSON coincidieron con JavaScript en todas. Al reproducir por separado ambos registros en dos VST3 Windows, un conflicto o un guardado no añadieron lecturas, y rehacer, recargar, aplicar escala y deshacer añadieron una cada uno. Pasaron OSTFP de audio en JavaScript solo y con Python. No se verificaron DAW de terceros. Seguía reproducir avisos tardíos de recarga y aplicación. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の競合と復旧をwindows-vst3の取得回数で照合"></a>
## Medir lecturas VST3 Windows durante el conflicto tras rehacer y su recuperación

Desde develop 34604bd0, `examples/sdk/tools-editing/project-sync-saved.mjs` registra avisos y vistas del host JavaScript. Al reproducirlos en dos VST3 Windows, cada uno leyó una vez al conectar, rehacer, recargar con confirmación, aplicar y deshacer. Guardado fallido, reintento, recarga rechazada y guardado exitoso no añadieron lecturas. Se recompiló la sonda C++ y pasó OSTFP con audio y Python. No se verificaron DAW de terceros ni reproducción nativa de avisos Python. Seguía reproducir registros independientes Python. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の保存競合から外部の保存版を読み込み直す"></a>
## Recargar el guardado externo tras un conflicto posterior a rehacer

Desde develop ff4bf29e, ambos SDK rechazaron recarga normal y confirmación de descarte obsoleta. Confirmar el descarte de revisión 9 cargó el OSTFP previo como revisión 10, conservó suscripciones y cerró el historial de deshacer y rehacer. La propuesta VST3 en revisión 11 conservó título y WAV externos. Coincidieron todos los miembros entre JavaScript y Python y guardar tras deshacer restauró el ZIP externo byte a byte. Pasaron VST3 Windows con Core y OSTFP de audio y Python. No se verificaron DAW de terceros. Seguía cotejar lecturas nativas. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo直後の保存競合を独立プロセスで検証"></a>
## Verificar un guardado externo justo tras rehacer en otro proceso

Desde develop 62bbecfa, `examples/sdk/tools-editing/project-sync-saved.mjs` y `project_sync_reload.py` permiten que otro proceso guarde primero. Ambos SDK rechazaron guardar y reintentar, conservando revisión guardada 8, revisión de trabajo 9 tras rehacer y vistas de título y armonía. No hubo avisos adicionales. Coincidieron todos los miembros del primer OSTFP, incluido WAV. Pasó VST3 Windows con audio. No se verificaron DAW de terceros. Seguía guardar otra propuesta tras descartar y recargar. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案が失効したままであることを確認"></a>
## Mantener caducadas las propuestas antiguas aunque deshacer restaure los bytes

Desde develop 9934a88f, el ejemplo VST3 Windows guarda dos pasos de deshacer y recupera exactamente el ZIP original. Ambos SDK siguen rechazando una propuesta nunca aceptada de la revisión antigua sin escritura ni aviso. Dos pasos de rehacer restauran primero título y luego título y escala. Las vistas de revisiones 6 y 7 y ZIP guardados coinciden con sus puntos. Pasaron ambas pruebas con SQLite. No se verificaron DAW de terceros. Seguía un guardado externo competidor tras rehacer. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="提案の取得後に入ったホスト編集を保護する"></a>
## Proteger una edición del host posterior a la propuesta

Desde develop d9dbaf5a, `examples/sdk/tools-editing/project-sync-saved.mjs` y `project_sync_reload.py` cubren un cambio de título y guardado mientras se espera aprobación. Ambos SDK rechazan la revisión antigua aunque la vista armónica y el ID sean iguales, sin cambiar almacén ni avisos. Pedir otra vez en la revisión nueva devuelve iguales bytes y guarda la escala conservando el título. Coinciden todos los miembros incluido WAV. Guardar dos pasos sucesivos de deshacer restaura exactamente los ZIP de solo título y original. Se usaron VST3 Windows y SQLite separados. No se verificaron DAW de terceros. Seguían propuestas caducadas tras deshacer a contenido idéntico y rehacer. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="読み取り専用で再接続したvst3-toolの提案を拒否する"></a>
## Rechazar propuestas de un Tool VST3 reconectado en solo lectura

Desde develop 51c11187, un mismo Tool VST3 Windows produjo propuestas de escala idénticas desde conexiones antigua, de solo lectura y editable. Ambos hosts rechazaron las suscripciones de solo lectura y sustituidas. Solo la editable aplicó y guardó. Coincidieron todos los miembros y los ZIP tras deshacer. Se recompiló la sonda y pasaron C++, Core y VST3 Windows con OSTFP de audio. No se verificaron DAW de terceros. Seguía intercalar una edición del host antes de aprobar. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後のvst3提案をjavascriptとpythonで照合"></a>
## Cotejar propuestas VST3 tras reconectar en JavaScript y Python

Desde develop aecd3eec, `examples/sdk/tools-editing/project_sync_reload.py` procesa la misma propuesta VST3 en Python. Con SQLite separados se rechazaron suscripciones antiguas y propuestas aceptadas sin nuevas escrituras ni avisos. Coincidieron todos los miembros OSTFP, incluidos WAV, y ambos ZIP coincidieron con la entrada tras deshacer y guardar. Pasó VST3 Windows con OSTFP de audio y Python. No se verificaron DAW de terceros. Seguía rechazar propuestas de solo lectura y aplicar la primera tras restaurar permiso de edición. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後に採用したvst3提案の再送とundoを検証"></a>
## Verificar reintento y deshacer de una propuesta VST3 aceptada tras reconectar

Desde develop f3ad3206, `examples/sdk/tools-editing/project-sync-saved.mjs` reenvía un ID nativo ya aceptado con la revisión vigente. Antes y después de deshacer, el SDK rechazó volver a aplicar sin otra escritura ni aviso. Deshacer notificó otra revisión y el guardado condicional restauró exactamente el OSTFP anterior, conservando el punto de control separado. Pasaron C++, VST3 Windows y Core y OSTFP con Python. Se probó la propuesta reconectada en JavaScript; Python y DAW de terceros seguían sin verificar. Seguía comparar con el host Python. La publicación formal seguía en espera. [Diagramas y prueba de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="同じ改訂番号の旧接続と新しい接続の提案を区別する"></a>
## Distinguir propuestas con la misma revisión en conexiones anteriores y nuevas

Desde develop be285dd1, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` reconectan un Tool VST3 y solicitan una escala. Ambas conexiones tenían revisión 1 y bytes de propuesta iguales. La suscripción revocada se rechazó sin escrituras ni avisos. Se aplicó y guardó la nueva propuesta, se cotejaron escala y WAV del OSTFP y se conservó el punto de control original. Pasaron unitarias C++, VST3 Windows y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía rechazar la aplicación repetida y verificar que deshacer restaure el original. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後の最初の編集をvst3-toolで読む"></a>
## Leer la primera edición tras reconectar en un Tool VST3

Desde develop 6b356443, la sonda VST3 Windows recibió el título recién editado. Pese a un aviso de revisión 4 de la conexión anterior, el Tool nuevo leyó una vez la revisión 2. Los duplicados no originaron lecturas ni se actualizaron Tools de la sesión original o de otro proyecto. Tras recompilar con LLVM-MinGW pasaron unitarias C++ y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía enviar al host la propuesta reconectada y distinguirla de la anterior. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り待機中に接続を失効させる"></a>
## Revocar una conexión VST3 durante la espera de lectura

Desde develop f3b86388, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` desconectan un Tool que espera revisión 4 y lo reconectan a un OSTFP guardado. Se descartaron avisos previos antes y después de reconectar y se rechazó el enlace anterior incluso tras actualizarse su fuente. La suscripción nueva leyó el título en revisión 1 y JavaScript rechazó la vista tardía. Los demás Tools no cambiaron sus lecturas. Tras recompilar con LLVM-MinGW pasaron unitarias C++ y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía verificar la lectura nativa de revisión 2 tras editar la sesión nueva. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り元が遅れても要求改訂を保持する"></a>
## Mantener la revisión solicitada mientras se retrasa el lector VST3

Desde develop e936e23b, el lector de secciones de Windows VST3 queda en revisión 2 al llegar un aviso de revisión 3. La primera lectura no devolvió vista y el otro proyecto siguió normal. Un aviso tardío de revisión 2 no redujo la solicitud. Al ponerse al día la fuente, el Tool leyó una vez sin otro aviso 3. Tras recompilar con LLVM-MinGW pasaron unitarias C++ y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía cambiar la conexión durante la espera para confirmar que la solicitud anterior no se transfiere. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="順不同のvst3通知でも各ostfpの最新改訂を取得する"></a>
## Leer la última revisión de cada OSTFP con avisos VST3 desordenados

Desde develop a5f3bd5f, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` crean revisiones 2 y 3 en sesiones distintas y mezclan avisos invertidos, repetidos, de otro proyecto y revocados. Cada Tool solo leyó una vez la revisión 3 e ignoró la 2 tardía. JavaScript rechazó vistas intermedias y las del mismo número de otro proyecto. Tras recompilar, pasaron unitarias C++ y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía reintentar con una fuente atrasada. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="別プロジェクトのvst3-toolに通知が混ざらないことを確認"></a>
## Verificar aislamiento de avisos VST3 entre proyectos

Desde develop 5f415dd0, la prueba Windows con OSTFP de audio añade un tercer Tool VST3 en otro proyecto. Se rechazaron avisos cruzados de ambos proyectos y JavaScript rechazó vistas de otra suscripción. El tercer Tool solo se actualizó por ediciones de su proyecto y los otros dos no releyeron. Tras recompilar con LLVM-MinGW pasaron unitarias C++, VST3 Windows y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía impedir que los avisos desordenados hicieran retroceder la revisión solicitada. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="c参照ホストでtoolごとの通知振り分けを共通化"></a>
## Compartir el reparto de avisos por Tool en el host C++

Desde develop 13d575e4, `sdk/cpp/tests/tools_project_sync_reference_host.hpp` liga los avisos pendientes a la conexión de cada Tool. Descarta avisos para otro Tool, una conexión anterior o un Tool desconectado, y preserva la conexión original si falla el cambio. En VST3 Windows, cambiar el ámbito de uno conservó la entrega de avisos válidos al otro. Tras recompilar con LLVM-MinGW pasaron unitarias C++, VST3 Windows y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía añadir un tercer Tool nativo en otro proyecto para comprobar el aislamiento. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="保存済みostfpへの再接続で旧セッションの通知を破棄する"></a>
## Descartar avisos de la sesión anterior al reconectar un OSTFP guardado

Desde develop 83f3453d, el Tool VST3 de secciones se desconecta tras guardar y se conecta a una sesión nueva que abre el mismo OSTFP de SQLite. Se descartó el aviso anterior de revisión 9 y la suscripción nueva leyó secciones de revisión 1. La fuente revocada rechazó lecturas y el Tool de título no hizo consultas adicionales. Se recompiló con LLVM-MinGW. Pasaron unitarias C++, VST3 Windows y Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía reutilizar el reparto de avisos de `sdk/cpp/tests/tools_project_sync_vst3.cpp` en un host de referencia y confirmar conexiones independientes. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="ostfp再読込後にvst3-toolの閲覧範囲を差し替える"></a>
## Cambiar el ámbito de lectura de un Tool VST3 tras recargar OSTFP

Desde develop fddcf961, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` cambian un Tool de notas seleccionadas a secciones al recargar. El host Windows descartó avisos de la conexión anterior en la misma revisión; el lector revocado rechazó consultas y JavaScript rechazó respuestas antiguas. La suscripción de secciones no pudo editar el título y el otro Tool mantuvo su suscripción. La edición siguiente actualizó cada Tool una vez y guardar no añadió lecturas. Tras recompilar con LLVM-MinGW, pasaron unitarias C++, VST3 Windows y Core y OSTFP de audio con Python. No se verificaron DAW de terceros. Seguía conectar otro proyecto y probar los avisos pendientes del anterior. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="再読込後の編集と保存でvst3-toolの取得回数を照合"></a>
## Contar las lecturas VST3 de edición y guardado tras recargar

Desde develop 671005b0, la prueba VST3 de Windows edita el título tras recargar un OSTFP con audio y guarda de forma condicional. Cada Tool leyó una vez la revisión editada; guardar no produjo avisos ni lecturas adicionales. El título y las notas seleccionadas recargados desde otra conexión SQLite coincidieron con las vistas. Se recompiló el ejecutable nativo. Pasaron las unitarias C++ y las pruebas de Core y OSTFP con Python. No se verificaron DAW de terceros. Seguía cambiar un ámbito y rechazar respuestas antiguas para la nueva suscripción. La publicación formal seguía en espera. [Diagramas y procedimiento de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="破棄再読込後の音声付きostfpを2つのvst3-toolで確認"></a>
## Comprobar OSTFP con audio tras descartar y recargar en dos Tools VST3

Desde develop c2b3444e, `examples/sdk/tools-editing/project-sync-saved.mjs` y `sdk/cpp/tests/tools_project_sync_vst3.cpp` pasan vistas JavaScript antes y después de recargar a dos instancias Windows VST3 con sus permisos. Cambió el título y se conservó la selección de notas; ambos Tools rechazaron respuestas antiguas. Leer otra vez la revisión no consultó la fuente. Se recompilaron ejecutable, cargador y módulo con LLVM-MinGW. Pasaron unitarias C++ y Core y OSTFP con audio con Python. No se verificaron DAW de terceros. Seguía distinguir avisos de edición y guardado tras recargar. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpへの複数の保存操作の記録を分ける"></a>
## Separar los registros de varios guardados del mismo OSTFP

Desde develop f673bb48, dos operaciones registran por separado el intento de guardar bytes ZIP idénticos desde la misma revisión SQLite. En cualquier orden solo la confirmada recibe un recibo y la otra entra en conflicto. Reintentar la confirmada no altera revisión ni WAV. Pasaron las pruebas solo Node.js y con Python, que cubrieron tanto confirmar primero como perder la carrera. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. Seguía comprobar vistas de varios Tools VST3 Windows tras descarte y recarga explícitos. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpの保存再試行を両sdkで照合する"></a>
## Comparar el reintento con el OSTFP conservado en ambos SDK

Desde develop 7c456b15, Python lee el registro previo y el ZIP conservado por JavaScript y reintenta la operación original. Coincidieron resultados e identidades ZIP y WAV en cinco casos: confirmar, consultar recibo, conflicto, ZIP válido distinto y ZIP ausente. Sin ZIP o con identidad distinta no se escribió y el registro se conservó. Pasaron los procedimientos solo Node.js y con Python. Seguía verificar registros y recibos separados para varios guardados sin confirmar del mismo OSTFP. No se verificaron DAW de terceros ni archivos ordinarios. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpで停止した保存を再試行する"></a>
## Reintentar un guardado interrumpido con el OSTFP conservado

Desde develop de264403, `examples/sdk/daw-extensions/shared-session-processes.mjs` conserva el ZIP candidato aparte del registro previo para reintentar explícitamente. Otro proceso JavaScript verifica la identidad y usa ID y revisión originales. Sin cambios en el destino se confirma una vez; si ya se confirmó devuelve el recibo original; otro guardado genera conflicto. Repetir no avanzó la revisión y los WAV coincidieron con el original. Pasaron ambos procedimientos. No se verificaron reintentos Python, DAW de terceros ni archivos ordinarios. Seguía reintentar en Python y rechazar candidatos con identidad distinta. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="pythonが停止した音声付きostfpの保存をjavascriptで判定する"></a>
## Determinar desde JavaScript si se confirmó un guardado OSTFP interrumpido en Python

Desde develop 904e84c6, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` permite que Python escriba un registro previo y termine justo antes o después de confirmar SQLite. Ocho casos variaron el coordinador original y el guardado posterior. Ambos SDK coincidieron en el resultado, la revisión original y ZIP y WAV actuales. Pasaron las pruebas solo Node.js y con Python. No se verificaron DAW de terceros ni archivos ordinarios. Seguía comprobar que reintentar con un candidato conservado no duplique ni sobrescriba. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="停止後のostfp復旧結果をjavascriptとpythonで照合"></a>
## Comparar la recuperación OSTFP tras detenerse en JavaScript y Python

Desde develop 2575951e, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` consulta registros escritos por JavaScript. Cuatro casos cubrieron paradas antes o después de confirmar y antes o después del guardado de otro coordinador. Ambos SDK coincidieron en estado y revisión originales, título y revisión SQLite actuales, SHA-256 y tamaños ZIP y WAV. La consulta dejó intactos el registro y el guardado actual. Pasaron Node.js solo y el ensayo con Python. No se verificaron DAW de terceros ni archivos ordinarios. Seguía la dirección inversa, con escritura y parada en Python y recuperación en JavaScript. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="管理プロセスが停止した後に音声付きostfpを復旧する"></a>
## Recuperar OSTFP con audio tras detenerse el coordinador

Desde develop dd428a29, `examples/sdk/daw-extensions/shared-session-processes.mjs` detiene el coordinador justo antes y después de confirmar un OSTFP con audio. Otro proceso lee el registro previo SQLite para determinar si se confirmó. Otro guardado con contenido idéntico no confirma una operación pendiente y otro guardado distinto no elimina un recibo confirmado. Recarga y consulta no cambiaron el almacén; WAV coincidió con el original. Se ejecutaron pruebas entre procesos Core y OSTFP y pasó la recuperación con Python. No se verificaron DAW de terceros ni archivos ordinarios. Seguía leer el mismo registro en Python. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="別言語の管理役が先に保存した場合の競合復旧"></a>
## Recuperar cuando otro coordinador guarda primero

Desde develop caf87a51, un coordinador JavaScript guarda un título mientras Python edita un OSTFP con audio. Se rechazó el guardado anterior de Python y se conservaron su edición y el primer OSTFP. Tras descarte y recarga explícitos, Python guardó con la revisión nueva. Otro proceso JavaScript cotejó tres recibos confirmados, ausencia de recibo del rechazo, título, posiciones e identidades ZIP y WAV. Pasaron ambos procedimientos entre procesos. No se verificaron DAW de terceros ni archivos ordinarios. Seguía detener el coordinador antes de la respuesta y comprobar recibos y WAV al reiniciar. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="pythonで編集保存したostfpをjavascriptに戻す"></a>
## Devolver a JavaScript un OSTFP editado y guardado en Python

Desde develop 8286fe58, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` cambia y guarda el título con la revisión SQLite heredada como condición. Un coordinador JavaScript nuevo cotejó identidad ZIP, título, posiciones originales, SHA-256 y tamaño WAV y ambos recibos. Se rechazó el ID anterior en la sesión nueva. Pasaron Node.js solo y la prueba con Python. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. Seguía probar un guardado JavaScript competidor tras asumir Python el mismo punto de control. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="javascriptからpythonへ保存済みostfpを引き継ぐ"></a>
## Transferir un OSTFP guardado de JavaScript a Python

Desde develop b4498772, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` abre SQLite tras la recuperación JavaScript en un coordinador Python separado. Coteja SHA-256 y tamaños de ZIP y WAV, revisión y recibo del ID de operación. Una suscripción nueva leyó título y posiciones de sección; se rechazó el ID anterior. La revisión no cambió. Pasaron los procedimientos solo Node.js y con Python. Seguía guardar una edición con la revisión heredada y reabrirla desde JavaScript. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. La publicación formal seguía en espera. [Diagramas y ejemplo](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="独立プロセスで音声付きostfpの競合復旧と再起動を検証"></a>
## Verificar recuperación de conflictos y reinicio de OSTFP con audio entre procesos

Desde develop 84cc65e3, `examples/sdk/daw-extensions/shared-session-processes.mjs` incorpora recuperación de conflictos OSTFP con audio. Editor y efecto corren en procesos Node.js separados. Tras confirmar la revisión local, descartar y recargar, el coordinador conserva ambas suscripciones y rechaza respuestas antiguas. Se rechaza el descarte solicitado por el cliente. El siguiente guardado preserva WAV y otro coordinador reabre el mismo ZIP y emite suscripciones nuevas. Pasaron la prueba entre procesos y la comparación de SDK con VST3 Windows. Quedaban sin probar DAW de terceros, recuperación con archivos ordinarios y relevo mediante Python con la misma base. Seguía cotejar ZIP, revisión, vistas y WAV desde Python. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="競合後に手元の編集を明示的に破棄して再読込する"></a>
## Descartar explícitamente las ediciones locales y recargar tras un conflicto

Pasaron la compilación TypeScript, 83 pruebas JavaScript, 72 Python y la regeneración y comprobación del índice de API.

Desde develop f0bef2ea, las sesiones externas TypeScript/JavaScript y Python permiten descartar y recargar explícitamente. Una confirmación obsoleta o un fallo de vista conservaron edición e historial. El éxito avisó a suscripciones y usó la revisión SQLite recargada en el siguiente guardado. Pasaron Core y la comparación OSTFP de audio en VST3 Windows, con todos los archivos coincidentes en cinco OSTFP. No se verificaron DAW de terceros ni recuperación de archivos comunes. Seguía probar con clientes separados en `examples/sdk/daw-extensions/shared-session-processes.mjs`. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpを保存した別の操作と元の保存を区別する"></a>
## Distinguir el guardado original de otro que escribe el mismo OSTFP

Desde develop 6f20122f, JavaScript y Python cubren un guardado que no llegó a SQLite, seguido de otra operación con los mismos bytes ZIP. Se halló el recibo de la otra operación. La consulta y el reintento con el ID original dejaron el guardado original sin confirmar. Se conservaron datos guardados y ediciones locales sin aviso. Deshacer recuperó los bytes originales y emitió otra revisión, por lo que la recarga explícita siguió bloqueada. Pasaron Core y la comparación OSTFP con audio en VST3 Windows. No se verificaron DAW de terceros ni archivos ordinarios. Seguía definir e implementar descarte y recarga explícitos en ambos SDK. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込に失敗した場合の再試行"></a>
## Reintentar una recarga fallida de OSTFP con audio

Desde develop 285ceb77, ambos ejemplos simulan un fallo al generar vistas. Se conservaron revisión local, vistas y condiciones de guardado, y el archivo externo no cambió. La condición nueva solo se aplicó tras un reintento exitoso. Pasaron Core independiente y la comparación OSTFP con audio en VST3 Windows. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. Seguía probar en `examples/sdk/tools-editing/project-sync-saved.mjs` que otra operación con bytes idénticos no confirme un guardado pendiente. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="新しい保存のあとでも元の保存結果を確認する"></a>
## Confirmar el guardado original aunque haya otro posterior

Desde develop 5508eff6, los ejemplos JavaScript y Python pierden una respuesta y guardan enseguida otro título mediante otra conexión. La consulta devuelve la revisión de la operación original y SQLite conserva el archivo nuevo. El título nuevo aparece tras recargar explícitamente. Todos los miembros de cuatro instantáneas OSTFP coincidieron byte a byte entre lenguajes. Pasaron Core y OSTFP con audio en VST3 Windows. No se verificaron DAW de terceros ni recuperación de archivos normales. Seguía probar en `examples/sdk/tools-editing/project-sync-saved.mjs` un fallo de vista al recargar y reintentar con la revisión SQLite conservada. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="再読込後に失われた保存応答をsqliteで確認する"></a>
## Confirmar en SQLite un guardado cuya respuesta se perdió tras recargar

Desde develop 441674cd, el ejemplo JavaScript con OSTFP de audio descarta la primera respuesta de guardado tras recargar. Otra conexión SQLite consulta con ID de operación, revisión previa y bytes escritos y confirma revisión y contenido sin reescribir ni publicar otro aviso. Pasaron Core y OSTFP en VST3 Windows con comparación Python. Quedaban sin verificar la pérdida de respuesta en Python, la consulta tras otra confirmación competidora, DAW de terceros y recuperación de archivos comunes. Seguía añadir pérdida de respuesta a `examples/sdk/tools-editing/project_sync_reload.py`. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込と保存競合を両sdkで照合"></a>
## Comparar recarga y conflictos de OSTFP con audio en ambos SDK

Desde develop a55eefa2 se añadió `examples/sdk/tools-editing/project_sync_reload.py`. JavaScript y Python recargaron y guardaron por separado un cambio externo de título, conservaron una revisión nueva con bytes iguales y preservaron la edición local y el primer archivo en un conflicto posterior. Coincidieron nombre y contenido de todos los miembros ZIP, incluidos WAV, en tres OSTFP: guardado, sin guardar y competidor. Pasaron Core y OSTFP con audio en VST3 Windows. No se verificaron DAW de terceros ni recuperación de archivos ordinarios. Seguía descartar una respuesta tras recarga en `examples/sdk/tools-editing/project-sync-saved.mjs` y consultar SQLite. La publicación formal seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="ostfpの再読込でsqliteの改訂を保存条件に引き継ぐ"></a>
## Conservar la revisión SQLite al recargar OSTFP

Desde develop ccdd9bc2, el ejemplo OSTFP con audio recarga un título guardado por otra conexión y usa esa revisión SQLite para el siguiente guardado. Si los bytes son iguales pero la revisión avanza, cambia la condición de guardado sin aviso. Si otra conexión guarda primero otra vez, se preservan la edición local y la versión externa con audio. Pasaron Core independiente y OSTFP con comparación Python. Seguía cotejar la misma recarga y conflicto en Python. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="未保存編集を保護し外部の保存内容を明示的に再読込"></a>
## Proteger ediciones sin guardar al recargar de forma explícita

Desde develop b268f869, las sesiones JavaScript y Python tienen API de recarga. Rechazan ediciones sin guardar y revisiones antiguas, y conservan avisos e historial si los bytes son idénticos. Una nueva versión avisa a las suscripciones existentes y cierra el historial de deshacer anterior. El ejemplo SQLite conservó el estado si fallaba la vista y guardó sobre la base recargada. Pasaron TypeScript, 83 pruebas JavaScript y 72 Python, el ejemplo multiproceso, el conflicto OSTFP con audio en Windows y las referencias en cuatro idiomas. Seguía transferir el token de revisión al recargar OSTFP con audio. No se verificaron DAW reales ni archivos generales. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="ostfpの保存競合を検出し同期の余分な通知を防ぐ"></a>
## Detectar conflictos de guardado OSTFP y evitar avisos de sincronización de más

Desde develop 020b36eb, otra conexión SQLite guarda primero en el ejemplo OSTFP con audio. Se rechazaron el guardado del coordinador antiguo, su reintento y el guardado tras deshacer, preservando el primer paquete byte a byte. Solo rehacer y deshacer efectivos generaron avisos; los guardados fallidos no avanzaron revisión ni avisos. Pasaron los ejemplos Core y OSTFP con comparación en Python. Seguía verificar una recarga externa explícita que proteja las ediciones sin guardar. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpの保存とundoを両sdkで照合"></a>
## Comparar guardado y deshacer de OSTFP con audio en ambos SDK

Desde develop 8baa818d, los hosts JavaScript y Python solicitaron por separado la edición de escala al mismo VST3 Windows y guardaron en SQLite distintos. Coincidieron la solicitud, los bytes de propuesta y todos los miembros del ZIP guardado. Ambos restauraron el original tras deshacer. La sincronización VST3 usó la recarga JavaScript. Pasaron los ejemplos Core y OSTFP con audio y los 60 resultados de 30 casos nativos del Editing Profile. Seguían los conflictos de guardado y avisos con OSTFP de audio. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpでvst3の編集同期undoを検証"></a>
## Verificar edición, sincronización y deshacer de VST3 en OSTFP con audio

Desde develop c2d79b19, la prueba Windows usó `examples/sdk/mixer-sends/two-sends.ostfp`. Guardó la escala propuesta, recargó mediante otra conexión y cotejó hashes del manifiesto y Production Session. Conservó los bytes WAV, vínculos de IDs, regiones y configuración de mezcla. Deshacer restauró exactamente el ZIP original. Pasó la sincronización nativa con Core independiente y OSTFP. Seguía guardar el proyecto con el host Python y comparar ambos lenguajes. No se verificaron DAW reales. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="実vst3の提案をcore保存undo同期につなぐ"></a>
## Conectar propuestas VST3 nativas al guardado, deshacer y sincronización de Core

Desde develop 2f631639, la interfaz común pide añadir una escala al VST3 de prueba y usa su propuesta para guardar, deshacer y Project Sync. Se rechazó aplicar de nuevo con una revisión antigua. Se comprobó la escala guardada y Core coincidió con el original tras deshacer. Dos instancias de sincronización se iniciaron aparte de la solicitud. Con cargador y VST3 recompilados pasaron 60 resultados de 30 casos del Editing Profile en dos hosts. Seguía extender la prueba a OSTFP con audio y cotejar el manifiesto y los miembros intactos. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="保存したcoreの編集とundoを実vst3のビューで照合"></a>
## Cotejar ediciones Core guardadas y deshacer en vistas VST3 nativas

Desde develop 3c7765aa, se añadió una escala a Core, se guardó en SQLite y se releyó por otra conexión. Dos instancias VST3 recibieron vistas de la partitura guardada. La suscripción reducida solo recibió notas seleccionadas y la otra recibió cambios armónicos. Tras deshacer, guardar y recargar, Core coincidió con sus bytes originales. Se recompilaron ejecutable y VST3 con LLVM-MinGW y se ejecutaron las pruebas de sincronización y partitura guardada. Seguía recibir una edición de escala por la interfaz común VST3. No se verificaron DAW reales. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="別プロセスの参加者を接続したまま購読を差し替え"></a>
## Reemplazar una suscripción con otro proceso aún conectado

Desde develop 2388fb69, el ejemplo JavaScript con SQLite cambió a un editor activo a solo lectura de secciones sin desconectarlo. El mismo canal rechazó lecturas, avisos y ediciones con la suscripción anterior y otro participante no pudo usar el ID nuevo. Tras deshacer descartó el título tardío y solo consultó secciones autorizadas. La revisión de guardado SQLite no avanzó. Pasó la prueba JavaScript entre procesos. Seguía conectar la prueba VST3 Windows a vistas de la partitura guardada. No se verificaron DAW de terceros. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="sdkで読み取り範囲と編集権限を同時に切り替え"></a>
## Reemplazar juntos alcance de lectura y permiso de edición en el SDK

Desde develop e56fcf78, hosts Project Sync y coordinadores JavaScript y Python incorporaron una API de reemplazo de suscripción. Tras recargar un título de SQLite, se cambió de edición a solo lectura de secciones. La suscripción antigua no pudo leer, recibir avisos ni editar. Tras deshacer se descartó el título tardío y solo se consultaron secciones. Un alcance inválido conservó la suscripción anterior. Pasaron la compilación TypeScript, 83 pruebas JavaScript y 72 Python, ambos ejemplos y la revisión de API en cuatro idiomas. No se verificaron DAW de terceros. Seguía reemplazar con otro proceso conectado. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

<a id="実vst3の購読を切り替えたときに旧通知を破棄"></a>
## Descartar un aviso antiguo al cambiar una suscripción VST3 nativa

Desde develop 3f421ebf, una prueba de VST3 en Windows cambia el permiso al nuevo proyecto mientras espera un aviso de revisión 4 del anterior. El host descartó el aviso y la fuente revocada rechazó la lectura. Tool leyó secciones nuevas en revisión 1 y las actualizó tras el aviso de revisión 2. Pasaron el VST3 recompilado con LLVM-MinGW y las pruebas unitarias C++. Los DAW de terceros seguían sin verificar. Faltaba interoperabilidad con control, guardado y deshacer del host real. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

<a id="管理役が停止しても保存前の記録から結果を照会"></a>
## Consultar el resultado del guardado tras detenerse el coordinador

Desde develop 51072729, JavaScript y Python consultan guardados con SHA-256 y longitud en bytes. Se registró la operación en SQLite antes de guardar y se detuvo el coordinador JavaScript justo antes o después de confirmar para verificar la recuperación desde otro proceso. Con confirmación se obtuvo la revisión original. Sin registro siguió sin confirmarse incluso si otro coordinador guardó después bytes idénticos. Se ejecutaron la compilación TypeScript, pruebas específicas, ejemplos de consulta cruzada y el ejemplo JavaScript entre procesos. No se verificaron DAW reales ni recuperación de archivos generales. Seguía cambiar el alcance autorizado en la prueba nativa `sdk/cpp/tests/tools_project_sync_vst3.cpp`. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

<a id="javascriptとpythonで同じsqliteの保存記録を照合"></a>
## Cotejar los mismos recibos de guardado SQLite en JavaScript y Python

Desde develop cc5d0a7d, procesos JavaScript y Python abren por turno el mismo archivo SQLite. Guardan la misma partitura con IDs de operación distintos y verifican la revisión guardada por el otro. Repetir la misma operación mantiene la revisión 2. No se verificaron DAW reales ni recuperación de guardados en archivos generales. Seguía persistir la identidad antes de guardar en `examples/sdk/daw-extensions/shared-session-processes.mjs` y comprobar que el recibo pueda consultarse si el coordinador se detiene antes de responder. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

<a id="保存応答を失ってもsqliteの操作記録から確定を確認"></a>
## Confirmar un guardado desde el registro SQLite tras perder la respuesta

Desde develop 1dc96a70, los adaptadores SQLite de JavaScript y Python confirman juntos el punto de control y el recibo de guardado. El ejemplo JavaScript perdió la respuesta y confirmó el guardado original en una consulta sin reenviar. Recuperó la revisión de esa operación incluso tras un guardado posterior de otro coordinador. Ambos lenguajes verificaron IDs de operación distintos y reversión atómica si falla el recibo. Pasaron TypeScript, 83 pruebas JavaScript, 72 Python y la revisión de referencias en cuatro idiomas. No se verificaron DAW reales ni archivos generales. Seguía leer los mismos recibos SQLite desde JavaScript y Python. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

<a id="管理役が同じ保存先を使うときの上書き競合を検証"></a>
## Verificar conflictos al sobrescribir cuando varios coordinadores comparten destino

Desde develop 5f856bc8, una prueba rechaza la sobrescritura del coordinador antiguo si otro guarda primero en SQLite. Detectó el conflicto aun cuando el otro proceso restauró los bytes originales, pues la revisión había avanzado. Conservó la revisión 3 de edición y el contenido y revisión más recientes del almacén. Se ejecutaron el ejemplo JavaScript de procesos separados y los ejemplos compartidos en ambos lenguajes. No se verificaron DAW reales ni guardado condicional de archivos generales. Seguía perder la respuesta justo tras confirmar y consultar el guardado antes de reintentar. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

<a id="管理役の再起動後に保存済みスコアから復帰"></a>
## Recuperar una partitura guardada tras reiniciar el coordinador

Desde develop 452f9f8e, el ejemplo JavaScript se ejecutó en procesos coordinadores separados. Restauró byte a byte la partitura de revisión 2 de SQLite y la edición no guardada de revisión 3 no reapareció. Se rechazó la suscripción anterior y una nueva comenzó en revisión 1. La revisión SQLite no cambió al recuperar. Pasaron el ejemplo entre procesos y los ejemplos compartidos en ambos lenguajes. No se verificaron DAW reales. Seguía comprobar el conflicto cuando otro coordinador guarda primero en el mismo SQLite. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

<a id="daw拡張機能の共有セッションを独立プロセスで検証"></a>
## Verificar una sesión compartida de extensiones DAW en procesos separados

Desde develop 0a728950, el ejemplo JavaScript separa el editor y el efecto. Tras editar el título, el efecto releyó solo los tiempos de sección en la última revisión. Se rechazaron el ID de suscripción de otro proceso, ediciones sin permiso y una vista antigua demorada. Reabrir la sesión en memoria exigió otra suscripción. Se ejecutaron la prueba entre procesos en JavaScript y los ejemplos existentes en ambos lenguajes. Seguía reiniciar el coordinador en otro proceso y recuperar la partitura SQLite guardada. Los DAW reales y la publicación formal seguían pendientes. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="取消応答を失っても状態照会で受付を復元"></a>
## Recuperar por consulta la aceptación de una cancelación tras perder la respuesta

Desde develop eb613209, los SDK TypeScript/JavaScript y Python devuelven la aceptación de cancelación registrada por el proveedor. HTTP local autenticado en JavaScript y un adaptador local Python reprodujeron la pérdida de respuesta justo tras guardar en SQLite. Consultar tras reconectar mostró la aceptación sin reenviar la generación o cancelación ni cambiar la revisión del almacén. Se ejecutaron la compilación TypeScript, 9 pruebas JavaScript y 5 Python de Generation Exchange y tres ejemplos de conexión por lenguaje. Servicios y DAW reales y almacenamiento distribuido seguían sin verificar. Seguía separar en procesos a los participantes de `examples/sdk/daw-extensions/shared-session.mjs`. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="復帰した生成ジョブの状態照会と取消を認証付きhttpで検証"></a>
## Verificar el estado y la cancelación de un trabajo recuperado por HTTP autenticado

Desde develop 6a906c54, el proveedor de referencia JavaScript admite consulta y cancelación. Rechazó peticiones sin permiso, fuera de alcance o de otro usuario. Revocar justo antes de escribir en SQLite conservó la revisión. Una cancelación válida registró la aceptación y la consulta devolvió `cancelled` solo después de confirmarse el procesamiento. Se ejecutaron los ejemplos de reinicio y las pruebas de Generation Exchange en ambos lenguajes. Servicios y DAW reales y almacenamiento distribuido seguían sin verificar. Seguía recuperar la aceptación por consulta tras perder la respuesta después de guardar en SQLite y volver a autorizar. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

<a id="認証付きhttpで再起動後の生成ジョブに復帰"></a>
## Recuperar un trabajo de generación tras reiniciar mediante HTTP autenticado

Desde develop 31a2f7cf, los SDK de proveedor TypeScript/JavaScript y Python incorporaron una función para comprobar la autorización de recuperación. Pasaron la compilación TypeScript, 9 pruebas JavaScript y 5 Python de Generation Exchange y ambos ejemplos de reinicio. HTTP local en JavaScript recuperó el mismo trabajo con una nueva autorización y rechazó caducidad, revocación durante la consulta, otro proveedor, ámbito de canción o usuario y bytes distintos. La recuperación no reenvió la solicitud ni cambió la revisión SQLite. Seguían sin comprobar la autenticación real y los DAW reales. Seguía añadir consulta y cancelación autenticadas a `examples/sdk/daw-extensions/generation-ai-restart.mjs` y verificar que tras revocar no se guarda la cancelación. La publicación formal del SDK seguía en espera. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

<a id="クライアント再起動後も生成依頼を再送せずに復帰"></a>
## Recuperar solicitudes de generación tras reiniciar el cliente sin reenviar

Desde develop 55969c55, el SDK guarda la identidad de la solicitud antes de enviarla y consulta el trabajo existente con una autorización nueva y los bytes originales. Los ejemplos TypeScript/JavaScript y Python arrancaron clientes separados y recuperaron el mismo trabajo tras perder la respuesta de aceptación, sin reenviar ni actualizar el destino. Se rechazaron la recuperación con otro sujeto autenticado o bytes distintos y el envío duplicado de una solicitud guardada. Seguía verificar revocación y reautorización con transporte autenticado. La publicación formal del SDK seguía en espera. [Diagrama e instrucciones](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

<a id="apiリファレンスの一覧を表に統一"></a>
## Unificar los listados de referencia de API en tablas

Desde develop 32f69639, las páginas por categoría, A–Z y área de TypeScript, JavaScript, Python, C++ y Rust usan tablas con el nombre de API, cuándo usarla y qué ofrece. Los miembros públicos y los índices de declaraciones también usan tablas. Se regeneraron las cuatro ediciones y se verificó la coincidencia de descripciones en GFM entre categorías y A–Z. La categoría Lite japonesa se renderizó a ancho de escritorio y móvil. El cambio abarcó documentación y generación. El trabajo del SDK continuó con la recuperación de la conexión de IA tras reinicio. [Referencia de API](../../../../sdk/reference/README.es.md)

<a id="受理応答を失った生成依頼を再送せずに復帰"></a>
## Recuperar una solicitud de generación sin reenviarla tras perder la respuesta de aceptación

Desde develop 7dd51505, TypeScript/JavaScript y Python pueden consultar un Submission guardado en solo lectura. El proveedor de referencia SQLite perdió la respuesta tras aceptar la solicitud y el cliente reconectó al mismo trabajo. Se rechazaron contenidos Submit distintos, otro solicitante o respuestas de otro mensaje. La recuperación no emitió otro Submit ni actualizó el destino. Seguía restaurar el vínculo entre autorización y solicitud tras reiniciar el cliente. Servicios y DAW reales seguían sin verificar. La publicación formal del SDK seguía en espera. [Diagrama y procedimiento de recuperación](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="sdkのai接続管理をgeneration-exchange-11へ接続"></a>
## Conectar la gestión de IA del SDK con Generation Exchange 1.1

Desde develop c30c1448, TypeScript/JavaScript y Python incorporaron un adaptador de Submit fijo. Con mensajes reales, un proveedor de referencia SQLite verificó discrepancias con bytes aprobados, rechazo de otros IDs de respuesta o solicitantes, prevención de reenvíos tras reconectar y estados de cancelación rechazada, aceptada y confirmada. Autenticación real, red, DAW reales y reinicio del coordinador seguían sin verificar. Seguía recuperar el mismo trabajo tras perder la respuesta de aceptación. La publicación formal del SDK seguía en espera. [Flujo de mensajes y reproducción](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="overviewのai接続図とsdkの共通接続管理"></a>
## Enlazar diagramas de IA desde la visión general y compartir la gestión de conexión en el SDK

Desde develop 6788d9a5, la visión general enlaza a diagramas en cuatro idiomas y TypeScript/JavaScript y Python incorporaron un gestor para el mismo proceso. Un proveedor simulado comprobó envíos fuera de alcance, otros llamantes, respuestas tras desconectar, envíos duplicados, consulta del mismo trabajo tras reconectar y cancelación pendiente frente a confirmada. Seguía conectar el adaptador con mensajes de Generation Exchange. Autenticación del proveedor, conexión a DAW reales y recuperación tras reiniciar seguían sin verificar. La publicación formal del SDK seguía en espera. [Diagrama](../../../OVERVIEW.es.md#generation) · [Ejemplo de referencia](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

<a id="ai接続切断を共通仕様として草案化"></a>
## Redactar un contrato común de conexión y desconexión de IA

Desde develop 3d466939, el borrador ilustrado cubre conexión de IA para DAW y extensiones, permiso de envío, adopción de candidatos, desconexión, cancelación y reconexión a un trabajo existente. Se cotejaron los diagramas y la navegación en cuatro idiomas. Los cambios del SDK y las conexiones reales quedaron fuera de esta etapa. El siguiente paso era reproducir revocación, descarte de respuestas tardías, confirmación de cancelación y reconexión al mismo trabajo con un proveedor simulado. [Borrador de conexión y desconexión de IA](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

<a id="overviewの全体図にostf非対応dawでの利用経路を追加"></a>
## Añadir a la visión general la ruta para DAW sin soporte OSTF

Desde develop 95535fa3, la visión general y sus diagramas en cuatro idiomas muestran cómo Core u OSTFP externo pasa por un plugin compatible y entrega audio al DAW. Describen el coordinador cuando hay varios participantes y el host compatible que confirma cambios de OSTF Tools. Se renderizaron cinco diagramas para comprobar el encaje del texto y la navegación. Fue un cambio de documentación. La prueba de referencia entre productos seguía en curso. [Visión general de OSTF](../../../OVERVIEW.es.md#daw-extensions)

<a id="ostf非対応dawで使うプラグインの動作を図解"></a>
## Ilustrar el uso de plugins en DAW sin soporte OSTF

Desde develop 145ac026, los diagramas muestran cómo sintetizar voces desde OSTF externo, avisar de revisiones y deshacer en sesiones compartidas y resolver conflictos de destino. Se renderizaron doce diagramas en japonés, inglés, español y chino simplificado y se comprobaron desbordamientos y solapamientos. El borrador, la visión general y la guía Tools enlazan a las ilustraciones. Fue un cambio de documentación. La comunicación entre productos y la sobrescritura condicional de archivos generales seguían pendientes. [Guía ilustrada](../../../guides/es/external-ostf.md)

<a id="ostf非対応daw向けの共有セッションをsdkに実装"></a>
## Implementar sesiones compartidas en el SDK para DAW sin soporte OSTF

Desde develop b6f74bd2, TypeScript/JavaScript y Python incorporaron un coordinador de sesiones compartidas. Con una partitura Core, se verificaron lecturas según permisos, rechazo de propuestas antiguas y duplicadas, confirmación, deshacer y rehacer, conflicto de guardado entre conexiones SQLite y exportar un .ostf con otro nombre. Se actualizaron diagramas, índice público de API, referencia y ejemplo. DAW reales, comunicación entre productos y sobrescritura condicional de archivos generales seguían sin verificar. El siguiente paso era separar procesos y vincular suscripciones a conexiones para comprobar revocación y reconexión. La publicación formal del SDK seguía en espera. [Diagramas y reproducción](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

Pasaron la compilación de TypeScript, 14 pruebas existentes de Tools, 12 de Tools en Python, el ejemplo de lectura y sincronización, la regeneración y comparación del índice público de API y las comprobaciones de enlaces de la especificación y los ejemplos.

<a id="ostf非対応dawでのファイル保存とプラグイン間共有を策定"></a>
## Definir guardado y uso compartido entre plugins en DAW sin soporte OSTF

Desde develop 7009b07f, el borrador describe importación independiente, intercambio de archivos y sesiones compartidas, participación explícita con un coordinador, edición y deshacer, conflictos de guardado y conservación de recursos referenciados. Se comprobaron la navegación en cuatro idiomas y el JSON de progreso. SDK, transporte y guardado externo seguían sin verificar. El siguiente paso era reproducir un conflicto con dos clientes de referencia y el coordinador siguiendo las pruebas del borrador. [Borrador de sesión compartida](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

<a id="daw拡張機能の読み取り同期プロファイルを具体化"></a>
## Precisar el perfil de lectura y sincronización de extensiones DAW

Desde `develop` en `02997877`, el borrador definió las operaciones de solicitar, conceder, leer y cerrar de la revisión 1, los intervalos en Source Tick, las vistas parciales y la revocación. Se compiló TypeScript SDK 0.12.0-dev.0. `node examples/sdk/daw-extensions/read-sync.mjs` verificó importación separada, lectura independiente de letra y secciones, confirmación y deshacer, descarte de respuestas antiguas, revocación, reconexión y una vista vacía válida. También pasó el ejemplo de sincronización de Tools.

La síntesis vocal y el procesamiento de audio reales, el transporte VST3 y M4L y la escritura en el host seguían sin comprobar. El siguiente paso era revisar el contrato de lectura en `sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp` y reproducir alcance, respuestas antiguas y revocación en un cliente nativo de referencia independiente. [Diagramas e instrucciones](../../../../examples/sdk/daw-extensions/README.md)

<a id="daw拡張機能のostf相互運用を草案化"></a>
## Redactar la interoperabilidad OSTF de extensiones DAW

Desde `develop` en `a5d84237`, el borrador definió importación, lectura del host, sincronización y propuestas de edición. Abarca instrumentos vocales, efectos y M4L, con permiso de lectura, cambios de estado en reproducción, confirmación y deshacer por el host. Se comprobaron la navegación en cuatro idiomas, los enlaces relativos entre borrador y guía y la sintaxis de STATUS.json. Los cambios del SDK y la ejecución de nuevas conexiones quedaron fuera de esta etapa. El siguiente paso era verificar lectura y sincronización de instrumento y efecto en el mismo proyecto según la matriz de conformidad.

[Borrador de interoperabilidad de extensiones DAW](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

<a id="ostf-toolsの仕組みを5枚の図で解説"></a>
## Explicar OSTF Tools en cinco diagramas

Se ilustraron en cuatro idiomas el descubrimiento y la negociación, la confirmación, la sincronización, el transporte VST3 y el almacenamiento.

[Cómo funciona OSTF Tools](../../../OVERVIEW.es.md#tools)

<a id="ostf-toolsの同期クライアントをsdkに実装"></a>
## Implementar el cliente de sincronización de OSTF Tools en SDK

A la parte de TypeScript y la herramienta de Python se añadió la revisión basada en las últimas modificaciones, la destrucción de las respuestas antiguas y la desactivación de la vista durante el corte. En ambos idiomas se ha realizado la misma edición de harmony con Undo y se ha asegurado de que las respuestas antiguas o otras respuestas de suscripción no entran en la vista de visualización. En realidad, VST3 también confirmó el rechazo de las respuestas antiguas, notificaciones repetidas y la reconectividad que cambió los permisos de lectura. La liberación oficial está reservada.

[Procedimiento de sincronización de la parte Tool.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

<a id="ostf-toolsの同期ホストをsdkに実装"></a>
## Implementación de hostes de sincronización de OSTF Tools en SDK

Añadió en TypeScript y Python un abono, notificaciones de modificación y snapshots con el alcance de lectura. A pesar de editar la harmonía, la harmonía interna se actualizó mientras mantenió la elección del lado de la nota, y Undo confirmó que llegará como una nueva modificación en ambos idiomas. La liberación oficial está reservada. Abriendo el mismo VST3 en Windows en dos instantes, se confirmó que las vistas se actualizan tanto en Editar como en Undo. Se mantendrá la confirmación en una DAW independiente.

[Proyecto de tiempo simultáneo.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="開いているostf-toolsのプロジェクト同期を策定"></a>
## Sincronización del proyecto de OSTF Tools abierto

Añadió especificaciones para notificar los cambios en el mismo proyecto a todas las herramientas que están abonadas, sin importar la gama de pantalla. Cada herramienta actualiza automáticamente los datos de fondo autorizados y no puede confirmar las sugerencias antiguas. El procesamiento de suscripción de SDK y la conexión con VST3 no se han implementado.

[Proyecto de tiempo simultáneo.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="第三者daw向けの受け入れ手順を公開"></a>
## Publicado el procedimiento de aceptación para la tercera parte DAW

Conectó a los huéspedes externos al examen común de VST3 real, para que pudiera conectar el almacenamiento, la redimensionamiento y la Undo de DAW. Se conectó al anfitrión de referencia a la entrada exterior para comprobar el testador. Los resultados de conformidad de la DAW de terceros se obtendrán realizando el mismo examen en el adaptador de la DAW.

[Procedimiento de prueba de terceros DAW](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

<a id="実vst3の共通提案とsqliteのundoを検証"></a>
## Recomendaciones comunes de VST3 real y verificación de Undo de SQLite

Anónimo Windows VST3 recibió tres propuestas de operaciones en el IID común, comparado con un solo Core y OSTFP. En Python, el anfitrión de referencia reconectó SQLite y confirmó la negativa a la modificación antigua, la consistencia original después de Undo y el mantenimiento de un proyecto distinto. En la DAW de terceros, se mantiene un trabajo para ver la misma entrada de prueba en la edición real y conectarse a Undo.

[Reproducción de los exámenes VST3](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

<a id="共通のostf-toolで2つの参照ホストを照合"></a>
## Con una herramienta de OSTF común, conectar a dos anfitriones de referencia

Se conectó la misma herramienta de prueba a los anfitriones de referencia de JavaScript y Python para comparar el resultado individual con la edición, la re-lead y la Undo en OSTFP. A continuación, se verifica la transferencia de plugins reales de la propuesta común y la conexión de almacenamiento de DAW independiente a Undo.

[2 Procedimiento de restauración del anfitrión.](../examples/sdk/tools-editing/README.md)

<a id="ostf-tools編集プロファイルを策定"></a>
## OSTF Tools para crear perfiles de edición.

Dos DAW definieron un contrato común para la operación de notas de la misma herramienta y para la confirmación, el almacenamiento y la reincorporación de los adicionamientos de audio. A continuación, conectar la ruta común al anfitrión de referencia y comparar los resultados de 2 anfitriones utilizando la misma herramienta y la entrada.

[Editar el perfil](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

<a id="フリーズと解除の保存仕様"></a>
## Conservación de frío y descarga.

Definición del estado de congelación de la Sesión de Producción, referencia a los renderes y cambio para mantener el track original, desactivar y tratar en caso de fracaso. El examen se realiza en piezas de esquema JSON. La implementación de SDK y el examen de movimiento de voz real son los siguientes proyectos.

[Freezer especificaciones](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="json構造図を4言語化し形式一覧と照合"></a>
## Localizar los diagramas JSON en cuatro idiomas y revisar la cobertura de formatos

Se generaron diagramas completos en inglés, japonés, español y chino simplificado. El índice abarca 19 familias y siete puntos de entrada JSON fijos. A los 57 esquemas se añadieron 13 borradores de desarrollo y un diagrama de los mensajes de ejecución de OSTF Tools.

Se confirmaron los mismos números de fila y destinos de referencia en los cuatro idiomas. El cambio documental no incluyó pruebas de ejecución del SDK. Las futuras modificaciones de esquemas deben actualizar también las traducciones y los diagramas.

[Abrir los diagramas JSON completos](../../../OVERVIEW.es.md#schema-trees)

<a id="全jsonパラメーターを仕様書の画像として図示"></a>
## Diagramar todos los parámetros JSON en imágenes

Las imágenes estáticas incluyen la jerarquía completa, las explicaciones y las referencias numeradas. El índice enlaza cada formato y el mapa de referencias.

[Diagramas JSON estáticos](../../../images/schema-diagrams/README.md)

<a id="全jsonパラメーターの参照ツリーを生成"></a>
## Generar árboles JSON enlazados desde los esquemas

El generador produce árboles navegables para la edición actual. El paquete opcional agrega todos los esquemas fijados en la base 5.4.

[Árboles de parámetros JSON](../../../OVERVIEW.es.md#schema-trees)

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## Diagramas de MIDI, notación y plugins

Seis diagramas cubren MIDI 2.0, expresión, DAWproject, MusicXML, signos y estado de plugins. La propuesta conserva los signos y documenta las decisiones de reproducción.

[Diseño de conversión y reproducción](../../../guides/es/score.md#format-exchange)

<a id="歌唱データと歌唱ソフトへの受け渡しを図解"></a>
## Ilustrar datos vocales e intercambio con editores

Tres figuras muestran la línea vocal, los controles y el intercambio con Synthesizer V y VOCALOID. La conversión nativa y la prueba de ida y vuelta quedan por verificar.

[DAW](../../../guides/es/score.md#vocal-arrangement)

<a id="曲とdawの保存項目を図示"></a>
## Mostrar el JSON de la canción y el proyecto

El diagrama usa un ejemplo real para mostrar ticks, notas relativas al clip, frames de audio y vínculos ZIP. También incluye transporte, repeticiones, tomas y automatización.

[DAW](../../../OVERVIEW.es.md#song-storage)

<a id="トラックからミキサーへの接続を図示"></a>
## Seguir los datos hasta el mezclador

El diagrama en cuatro idiomas relaciona pista, MIDI, voz, dispositivos, entrada grabada, controles y buses. El ejemplo incluye una salida directa y un envío del mismo canal.

[DAW](../../../OVERVIEW.es.md#track-connections)

<a id="2つのチャンネルから同じバスへ送る"></a>
## Enviar dos canales al mismo bus

La melodía y la grabación tienen un envío al mismo bus paralelo. Usa un ID único en todo el mezclador, también para envíos desactivados. El informe indica la entrada repetida con duplicate-send-id.

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="歌唱レーンとサーバーでの呼び出しを図示"></a>
## Mostrar carriles vocales y peticiones al servidor nativo

El panorama muestra melodía, coros, letra visible y pronunciación junto a sus campos. C++ abre un paquete OSTFP y Rust abre un archivo Core. Ambos devuelven el título y las pistas al navegador.

[Pistas del DAW](../../../OVERVIEW.es.md#daw-tracks) · [Ruta de la petición](../../../OVERVIEW.es.md#choose-sdk)

<a id="dawのトラックとマスターの保存先"></a>
## Dónde se guardan las pistas del DAW y el máster

La guía ilustrada relaciona cinco carriles del DAW con Lite, Core y Production Session. En el proyecto con producción, la melodía y la grabación van al mismo máster. El paquete con solo Core no lleva documento de producción. En Windows, ambos ejemplos nativos, C++ y Rust, leyeron el mismo título y la misma pista sin interfaz gráfica. La aplicación ofrece la interfaz web.

Los dos diagramas se renderizaron en cuatro idiomas y se comprobó que el texto cabe en sus paneles. La lectura del tempo original de Core superó los cinco trabajos de CI en Windows, Linux y macOS.

[DAW](../../../OVERVIEW.es.md#daw-tracks) · [SDK](../../../OVERVIEW.es.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## Situar un límite de audio con el tempo guardado

En Windows, los ejemplos de C++ y Rust superaron cada uno 65 pruebas, incluida la comparación con fracciones calculadas a partir de los decimales originales y el rechazo de entradas no válidas. El ejemplo C++ de identificación de grabaciones también superó sus 54 pruebas tras compartir el lector de archivos.

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

<a id="オーディオの選択境界で端数フレームを保持する"></a>
## Conservar las fracciones de trama al seleccionar audio

Rust leyó los tempos decimales originales y midió 441/10 tramas para un tick y 63504/1 para dos pulsos a 44100 Hz. En Windows pasaron 22 pruebas de biblioteca y se omitieron diez que requieren archivos externos. El ejecutable coincidió con 112 vectores de referencia de C++ y 72 duraciones calculadas independientemente con fracciones.

Los cinco trabajos de CI de la enmienda de extensiones Lite pasaron en Windows, Linux y macOS. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

El resumen de C++ guarda el tempo como double y calcula la fracción exacta para ese valor. A 480 PPQ y 44100 Hz, un tick a 120.1 BPM da 64651283713228800/1408547695956241 con el resumen de C++ y 55125/1201 al leer los bytes originales en Rust. A 120 BPM ambos dan 735/16.

<a id="liteの曲を-ostfl-で保存する"></a>
## Guardar una canción Lite como .ostfl

En la rama develop de 6.0 las canciones Lite nuevas se guardan con `.ostfl`. Los ejemplos de 5.4 con `.ostfl.json` se siguen abriendo. Solo cambia el nombre del archivo.

Ambos SDK expandieron los cinco ejemplos renombrados y el de 5.4 con el mismo contenido musical. En los seis casos, la CLI de Python conservó ese contenido en la ida y vuelta. Los cinco archivos renombrados conservaron su SHA-256.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## Medir una selección con la versión preliminar de Rust

La versión preliminar de Rust midió 1,44 segundos para dos pulsos a 62,5 y 125 BPM. En Windows pasaron 20 pruebas de biblioteca y se omitieron diez que requieren archivos de prueba externos.

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## Probar dos compases en 3/4

Ambos SDK instalados expandieron los dos compases ilustrados en 3/4 y recuperaron los mismos datos musicales. El informe de la CLI de Python coincidió con los bytes de entrada y salida. Nueve casos por implementación cubrieron claves duplicadas, redondeo, ID modificados, notas que sobrepasan la sección y las diferencias entre el idioma de la canción y el de la letra.

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

<a id="曲を切り替えても変換元を特定する"></a>
## Conservar el URI de origen al cambiar de canción

Se probaron las cinco conversiones públicas de JavaScript y un rechazo de proyecto. Los URI se leyeron mediante getters heredados. Tras seleccionar otro archivo, cada informe conservó la selección inicial y la ruta del score dentro del proyecto.

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [De Core a Lite](../../../guides/es/score.md#lite-projection)

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## Elegir la exportación según el archivo abierto

Los dos SDK declaran ofertas limitadas distintas para un score independiente y para un proyecto que solo contiene el score. Las dos pruebas de declaración y selección pasaron en cada lenguaje. Las pruebas de CLI que habían agotado el tiempo pasaron con los mismos paquetes instalados. Una comprobación de JavaScript mostró que cambiar de archivo durante la exportación podía asociar el URI nuevo con la huella del score anterior. El siguiente cambio conservará los URI del momento de la llamada.

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## Exportar cuatro acordes desde un proyecto que solo contiene el score

JavaScript y Python exportaron los cuatro acordes del score en music/rehearsal.ostf y registraron cada omisión autorizada. Las pruebas rechazaron omitir idiomas sin permiso, un ID de proyecto distinto y un documento adicional. Cada implementación calcula la huella sobre sus propios bytes de salida. Los tipos de TypeScript permiten consultar las omisiones del informe en modo estricto.

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

<a id="liteに書き出せないときに元の曲を残す"></a>
## Conservar la canción original si se rechaza la exportación Lite

Con permiso para omitir solo el subtítulo, ambos SDK anteriores devolvían la ruta de idiomas sin un informe de rechazo. Los SDK en desarrollo conservan en el informe la identidad del original, la política solicitada y el motivo restante. Pasaron tres pruebas específicas en JavaScript y tres en Python. Los cuatro manuales reutilizan la figura de esta progresión. El siguiente paso aplicará la proyección explícita a proyectos que contienen solo el score, conservando la identidad del paquete y la ruta exacta del miembro.

En Windows el paquete npm y el wheel instalados devolvieron el mismo informe de rechazo. El score y el informe de ejemplo pasaron sus respectivos esquemas. En un proyecto con solo el score, ambos lectores estrictos identificaron el archivo y localizaron el subtítulo y los idiomas en el miembro anidado.

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [De Core a Lite](../../../guides/es/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## Usar el validador instalado durante toda la verificación

El ejemplo PCM mixto y el intercambio de auditorías pasaron los cinco trabajos en d15fae7c. En 9b6edad0 la nueva prueba aislada intentó ejecutar el validador del árbol fuente, sin compilar en Linux. La prueba corregida usa el validador de la instalación npm para comprobar tanto el grafo como la auditoría.

Con la prueba corregida pasó la verificación local de los paquetes en Windows. El titular ha limitado esta ejecución al desarrollo en develop. La publicación queda aplazada.

Para el siguiente hito de Lite se reprodujo la falta del informe de rechazo: se pidió omitir solo el subtítulo de una canción que también tenía idiomas. Se obtuvo la ruta de idiomas, pero ningún informe identificó la entrada. La siguiente prueba comprobará la identidad de entrada, la política solicitada, la causa del rechazo y la ausencia de salida Lite.

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Conservar diferencias pequeñas en el RMS y preparar el candidato

En d15fae7c, 33 diferencias máximas seguidas de 34 diferencias de un paso dieron un RMS de 1.4036199695327995. Invertir los pares cambiaba el veredicto con una tolerancia de 1.4036199695328. Tras la corrección, ambos SDK dieron 1.4036199695328022 en los dos órdenes, igual que el cálculo independiente con enteros y Decimal. La prueba completa de observaciones también se ejecuta con los paquetes instalados.

Verifica el candidato SDK 0.11.0 desde el commit limpio. Coteja las identidades, capacidades, ambos ejemplos PCM y la auditoría bidireccional en los tres sistemas de CI. Inspecciona el ZIP fuente y sus sumas. Una vez fijado el candidato, continúa con una operación pendiente del plan.

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## Intercambiar una auditoría de canales incompatibles

En Windows, cada SDK instalado emitió una auditoría de un proyecto de prueba con una toma estéreo de 24 bits y una referencia mono de 16 bits. Cada validador comprobó el registro del otro SDK, incluidas las identidades del proyecto y de las dos grabaciones, y rechazó seis entradas inválidas. No se calculó un pico ni un RMS. Las guías en cuatro idiomas ilustran por qué el recuento de canales impide comparar los dos cuadros.

La CI de dedc7a76 detectó tres páginas de API generadas que aún enlazaban con la prueba anterior en vez del nuevo ejemplo ejecutable. Se regeneraron las páginas y sus traducciones. Sigue comprobar la distribución desde el código limpio y fijar el candidato con el alcance actual.

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/es/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
