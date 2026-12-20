# Score recognition · experimental JSON interface 0.1

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/score-recognition/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/score-recognition/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/score-recognition/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/score-recognition/README.md)


[Two PDF readers and verification](../../examples/sdk/score-recognition/README.md)

A host can review one monophonic page with any local or external recognizer and stage a new Core 6.0.0 score. This source-tree Python CLI has no PDF parser dependency. No installed SDK declarations or format versions change. The host selects the engine and passes original PDF bytes plus the request object separately. No engine code is loaded by the bridge. Keep the source bytes, raw result, corrections and approval together outside Core.

## Wire contract

Run Python on [bridge.py](../../../../../sdk/score-recognition/bridge.py) with the following positional arguments. Each file after BARS is UTF-8 JSON without duplicate keys, at most 256 KiB. All object fields below are required and closed. Success writes one response to stdout. Reject nonzero exit status and discard stdout on error. Diagnostics on stderr identify the failing field or beat. Capture bytes directly for stage.

* `request PDF BARS` emits the exact request below. PDF must start with %PDF- and fit 16 MiB. BARS is the host-confirmed number of complete measures on page 1, integer 1–16. Only page 1 is in scope. The bridge checks identity and the header. The engine must check PDF validity, page availability and supported musical layout and refuse incompatible input. Never round subdivisions into beats.
* `validate PDF BARS RESULT` checks the echoed request, provenance and all cells. Returns unresolved IDs in written order. Structural success can include unread beats.
* `preview PDF BARS RESULT FIXES` recomputes pitch and timing after corrections. Returns a review object with original cells, effective events, correction flags, engine, request, result and candidate SHA-256, tempo default and omissions. Any remaining ambiguity stops preview. Show this report to the reviewer.
* `stage PDF BARS RESULT FIXES APPROVAL` requires the exact reviewed preview object. Pass it only after explicit confirmation. The bridge recomputes it before returning candidate bytes. Approval is a freshness check, not authentication. The caller controls review and adoption. Never redirect into an existing project.

Example request for study.pdf

~~~json
{"profile":"ostf.score-recognition/0.1","sha256":"641e79130e4f36b87b089dad0a812810b87df83b9c2b251a77ef6e353acab8c7","page":1,"bars":2}
~~~

RESULT contains request (exact echo), engine and version (each 1–96 ASCII letters, digits or . _ : -), and cells (array). One cell per quarter in 4/4, sorted m1b1 through m1b4, m2b1 and so on. A missing, repeated, reordered or extra beat is invalid. Each ID fixes both onset and duration. One example cell follows.

~~~json
{"id":"m1b1","page":1,"box":[0.159375,0.15,0.21875,0.75],"confidence":1,"choices":[{"kind":"note","step":"F","octave":4,"accidental":"sharp"}]}
~~~

* box gives left, top, right, bottom in [0,1] relative to the visible rotated page, origin top left, positive width and height. Use the expected region even for unread beats. Confidence is a finite engine-local number in [0,1], never automatic approval.
* choices holds 0–8 distinct hypotheses. Empty means unread. Multiple means unresolved. One is a proposal. A rest is exactly {"kind":"rest"}. A note uses uppercase A–G, integer octave 0–8 (C4 = MIDI 60), accidental none, sharp, flat or natural. No key signature or transposition. An explicit sign replaces the alteration for that step and octave until the next bar or another sign. None inherits. A rest does not clear the state.
* FIXES maps existing IDs to complete events of the same shape. Use {} if unneeded. A reviewer may supply a new interpretation. Example for a missed F and a disputed sharp follows.

~~~json
{"m1b4":{"kind":"note","step":"F","octave":4,"accidental":"none"},"m1b1":{"kind":"note","step":"F","octave":4,"accidental":"sharp"}}
~~~

Output uses PPQ 480 and a default 120 BPM. Core note IDs equal cell IDs. Reviewed rests consume time without attacks. The report retains spelling and explicit rests. The Core file omits print layout, recognition evidence and Notation. No existing score is edited. No automatic conversion of other rhythms, pickup bars, polyphony, repeat signs or additional pages. Use a different negotiated profile for those cases.
