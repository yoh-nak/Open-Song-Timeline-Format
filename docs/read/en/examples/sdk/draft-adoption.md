<a id="ostf試作版の候補採用サンプル"></a>
# Adopt a candidate in the draft format

[![English](../../../../images/nav/lang-en.svg)](draft-adoption.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/draft-adoption.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/draft-adoption.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/draft-adoption.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/draft-adoption.md)



Build the SDK and then run on the repository root. Node.js sample generates a new directory test OSTFP pair, context, requirements, result documents and SQLite database.

```text
node examples/sdk/draft-adoption.mjs draft-adoption-output
python examples/sdk/draft_adoption_replay.py draft-adoption-output
```

The Node.js example adopts a candidate that changes the example Score’s note pitch from 60 to 62. It validates the context, request and result documents, then stores the candidate ZIP and adoption record together in SQLite. On the second adoption call, `replayed: true` I will check it.

Python opens the same DB and returns the same recruitment ID using the original output file. Recruitment records are reused, with a complete ZIP within the DB. `candidate.ostfp` Make sure you agree with it.`request.json`、`outcome.json`If you change the context JSON emptiness, the full byte ID will be changed.

This sample uses the ZIP writer in the repository to create a trial package. The public API of the SDK is used for recruitment operations. The change in the note of the example is a handmade input.
