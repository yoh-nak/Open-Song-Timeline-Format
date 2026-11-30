<a id="候補ostfpでノートを分割する"></a>
# Dividir notas en un OSTFP candidato

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-note-split.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-note-split.md) [![Español](../../../../images/nav/lang-es.svg)](candidate-note-split.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-note-split.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/candidate-note-split.md)



Almacenar el ID de los rastreos, clips y notas seleccionados por el anfitrión y el identificador total de la OSTFP en su elección. Proyecto de división `startTick` y `endTick` Es el Tick de todo el Score. A las notas añadidas se asigna un ID no utilizado en el Score.

```ts
const base = await ByteSequence.capture(openedBytes, limits.maxArchiveBytes).identify();
const proposal = new TextEncoder().encode(JSON.stringify([{
  noteId: "n2",
  strokes: [
    { startTick: 800, endTick: 900, velocity: 70 },
    { startTick: 920, endTick: 1040, velocity: 80 },
  ],
}]));
const edited = await writeOstfpNoteSplits(
  currentBytes, base, limits, trackId, clipId,
  ["n2"], proposal, ["n2.split"], { candidate: true },
);
const reopened = await inspectNativeOstfpCandidate(edited.copyBytes(), limits);
```

En Python, la misma UDF-8 JSON. `proposal` Lo entrego a ellos.

```python
base = ByteSequence.capture(opened_bytes, limits.max_archive_bytes).identify()
edited = write_ostfp_note_splits(
    current_bytes, base, limits, track_id, clip_id,
    ["n2"], proposal, ["n2.split"], candidate=True,
)
reopened = inspect_native_ostfp_candidate(edited.copy_bytes(), limits)
```

El ID de nota original permanece en la primera división. La escala de Harmony, que se refiere a la nota original, sigue su referencia y también se refiere a los fragmentos adicionales. El Plan de Desarrollo Limitado dentro de la gama de compatibilidad mantendrá la secuencia de desplazamiento de Visit, el cambio de dirección de seguimiento, la selección de Comp guardada y el sonido explícito de Visit. Se rechaza la modificación de direcciones que no se resuelven. El anfitrión verifica la modificación inmediatamente antes de que se confirme en su propia transacción y mantiene el ZIP original para Undo.

[SDK API Referencia](../../sdk/API_REFERENCE.md)
