<a id="efficient-exchange-100の在庫要求を検査する例"></a>
# Inspect an Efficient Exchange 1.0.0 inventory request

[![English](../../../../images/nav/lang-en.svg)](efficient-inventory-request.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/efficient-inventory-request.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/efficient-inventory-request.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/efficient-inventory-request.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/efficient-inventory-request.md)



Sign the following JSON with UTF-8 and send it to inspectEfficientInventoryRequest or inspect_efficient_inventory_request.

```json
{"protocol":"OSTF-Efficient-Exchange","protocolVersion":"1.0.0","messageId":"request.1","operation":"inventoryRequest","payload":{"projectId":"project.1","limits":{"maxInventoryBytes":65536}}}
```

The expected results are the original byte line, message ID, project ID, and announced top limit. This request, ignored by the Digest, requires the recipient to the current frozen stock. SDK’s inspection itself does not obtain or publish the stock. This example is not implemented.

The boundInventory record byte lines can be transferred to inspectBoundInventory or inspect_bound_inventory. For example, if the same JSON content changes the original emptiness that dataBase64 shows, the sha256 must match the original. We do not use the redirect of value. This example is not implemented.

If there is only manifest.json on the local, it will be passed to the BoundInventory test with its accurate path and ByteSequence. If the original length, SHA-256 and JSON values coincide, the Manifest is verified and the not provided score is missing. This example is not implemented.

If the sound resource declaration of the matched Score coincides with the asset properties of the Manifest, the status of the linking concerned will be matched-declaration. Even if the asset does not supply the byte line, the status of the member remains as a separate missing. This example is not implemented.

To check the entire stock response, use inspectEfficientInventoryResponse or inspect_efficient_inventory_response. Common confirmation data only supplies Manifest and Score locally, asset is missing, and resource declaration expects matched-declaration. This example is not implemented.

If you request the end of a 6 byte blob for 2 byts, offset to 4 byte length to 2. InspectEfficientBlobRequest or inspect_efficient_blob_request test the request and send the results and answers to the chank test. In the same blob, different range of responses are rejected. This example is not implemented.

If you receive a six-bit blob in the order of [3,6) and [0,4), if the third offset duplicate byts match, it is assembleEfficientBlob or assemble_efficient_blob. Only if the whole diaghetti is consistent, the result will be returned. This example is not implemented.

If you have a complete blob in the local, send the checked request and its blob to makeEfficientBlobChunk or make_efficient_blob_chunk. Generate answers that only contain the request area from the linked original byte line. The settlement of the boundaries. [Common confirmation data.](../../../../../sdk/fixtures/efficient-blob-cases.json) I have written it. Implementation is not implemented.

If you use the fragmentRequest option to score.ostf documentPath, /song/title and /purpose to context, you can request the song name in a fixed stock for reference. The SDK is currently checking the requirements. This example is not implemented.

If you add the local Score to the tested demand and stock and call resolveEfficientFragment or resolve_efficient_fragment, you can get the value of /song/title in the Score and the document SHA-256 . If you specify /tracks/01 in the sequence, it will not be found. I have both verified in the TypeScript source running test. Python is not running.

If you select /tracks/0 for Score, you can specify the domain core, type track, and real track ID to entity. The test of the response requires one result or neglect for each selection, and the same result is refused. TypeScript source is running.

If the tested fixed score is provided to the recipient, the song name included in the response can be matched with the original. If you change the name of the response, value-mismatch will be the case. For the selection of /resources/0, the asset is listed on a dependent list. This is confirmed by TypeScript Source Execution Test.

When you copy the abcdef offset 1 to 2 bytes in BlobRecipe and link it! as literal, the output candidate becomes bc! Each of the entrance, literal and output SHA-256 is combined. This is confirmed by TypeScript Source Execution Test. Python is not running.

If you test the proposal with inspectEfficientProposal or inspect_efficient_proposal, you will verify that the recipes output ID belongs to the stock if there is a result in stock. If the result is not available, recipeOutputsChecked will remain false. We have verified both cases in the TypeScript source run test.

If the SHA-256 of the asset differs in the standard and result stock, it shall declare both the SHA-256 and the replacement for that path. Without a declaration, the stock difference will be rejected. This is confirmed by TypeScript Source Execution Test.

For suggestions that only replace song names, you can specify /song/title as permission range. If you give both the original and the result score, the difference is matched. If you have protected /song or only changed permission to /timeline, it will be rejected. This is confirmed by TypeScript Source Execution Test.

If you only supply the stock and Manifest, Score, checkEfficientProposalResources returns the asset ID that is missing. If you add the right asset, the local test passes and you will be refused to put another byte line on the same key. TypeScript source is running.

The recipes in the proposal can copy the result Score and deliver the result Manifest in literal. If the copy source is not provided, the SHA-256 and its length are insufficient in the list, and if the correct original is added, the pre-test will continue. This is confirmed by TypeScript Source Execution Test.

In local transaction maintenance, the missing and registered proposals are returned with the same content and the same status number is returned. After the pre-test passes, you will go to awaiting-host and be ready after the host receives. If the same proposal is returned after the destruction, it will return the destroyed state. TypeScript source is running.

Get the statusRequest trading ID and proposal SHA-256 with a preserved status, and use the request message ID inReplyTo to create ProposalStatus. Discard also connects the same ID and informs the status after the host has decided to destroy it. This is confirmed by TypeScript Source Execution Test.

When the sequence 3 discarded is kept, the sequence 2 ready is arrived, and the status will not return. If the sequence 3 is ready, it will refuse because the contents of the same number are contradictory. TypeScript source is running.

When the destroyed transaction is restored from the checkpoint of the same host name space, the return returns the retained destroyed state. After the recovery of the accepted transaction, re-examination and host reception will be required. TypeScript source is running.

If the reference host applies the proposals received, the same commit key returns the retained results. If another transaction has specified the old standard, it will be stale-base and keep the current status. TypeScript source is running.

When checking the committe receipt record, the original requests and proposals are fixed and the result is SHA-256 of the stock. The applied that indicates different results is rejected and the unknown with outcome-unknown diagnosis is kept as uncertain. TypeScript source is running.

When you restore the commit checkpoint in the same name space as the current stock, the record of receipt is returned to the same key re-send. The reboot of the unrecorded key will be unknown. TypeScript source is running.

When you save a joint checkpoint in SQLite, specify the previously read version. If the new version goes on, it will be competing. If you lost only the responses after saving, you can regain the byte lines that have been saved in the new version. Node.js’ source running test included the database reopen.
