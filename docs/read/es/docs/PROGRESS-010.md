<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-010.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-010.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-010.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-010.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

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
