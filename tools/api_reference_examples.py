"""Small usage examples at the top of each binding index."""
INTRO = {
    "typescript": """## 原本の一部を読む / Read a byte range

~~~typescript
import { ByteSequence, type ArtifactIdentity } from "ostf-sdk-development";
const source = new Uint8Array([60, 64, 67]);
const snapshot = ByteSequence.capture(source, 3);
const identity: Readonly<ArtifactIdentity> = await snapshot.identify();
console.log(identity.byteLength, [...snapshot.copyRange(1, 2, 2)]); // 3 [64, 67]
~~~

`capture` の上限は原本全体、`copyRange` の上限はコピー先に適用されます。[ByteSequence](bytes.md#bytesequence) · [ファイルを開く](archive.md#openproject)
""",
    "javascript": """## 譜面の選択範囲を読む / Read a score selection

~~~js
import { readFile } from "node:fs/promises";
import { readCoreNoteWindow } from "ostf-sdk-development";
const score = await readFile("examples/sdk/core-note-window/selection.ostf");
const notes = readCoreNoteWindow(score, 360, 600, 65536, 2000);
console.log(notes.map(n => n.id)); // ["second-out-note", "pickup", "hit"]
~~~

リポジトリのルートから実行します。SDKが返す開始・終了は元のノートの位置です。[区間検索](score.md#readcorenotewindow) · [入力譜面](../../../examples/sdk/core-note-window/selection.ostf)
""",
    "python": """## トラックを選んで読む / Select a track

~~~python
from pathlib import Path
from ostf_sdk import read_core_note_window

score = Path("examples/sdk/core-note-window/selection.ostf").read_bytes()
notes = read_core_note_window(score, 360, 600, 65536, 2000, track_id="rhythm")
print([(n.id, n.sound_slot_id) for n in notes])  # [('pickup', None), ('hit', 'brush')]
~~~

音高付きノートは `pitch`、打楽器のスロットは `sound_slot_id` を読みます。[区間検索](score.md#read_core_note_window) · [入力譜面](../../../examples/sdk/core-note-window/selection.ostf)
""",
    "cpp": """## 読み取り専用のスナップショットを作る / Capture original bytes

~~~cpp
#include <ostf/byte_sequence.hpp>
#include <cassert>

int main() {
    const auto original = ostf::ByteSequence::capture({60, 64, 67}, 3);
    const auto notes = original.copyRange(1, 2, 2);
    assert((notes == ostf::ByteSequence::Bytes{64, 67}));
}
~~~

`sdk/cpp/include` をインクルードパスに加えてください。各関数のヘッダーは宣言リンクで確認できます。[ByteSequence](bytes.md#bytesequence)
""",
    "rust": """## CoreとValidationから呼び出す

| インポート先 | 操作 |
| --- | --- |
| `ostf_sdk_development::core` | 原本バイトの保持、CoreとOSTFPの読取、時間計算 |
| `ostf_sdk_development::validation` | Manifestの束縛とZIPメンバーの照合、指定された素材の照合 |

各関数・型はクレートルートからも引き続きインポートできる。次の例では、スコアと録音の原本をCoreで保持し、Validationで指定した資源IDと照合する。 [素材照合の引数と診断](score.md#inspect_supplied_core_resource)

~~~rust
use ostf_sdk_development::{
    core::ByteSequence,
    validation::{inspect_supplied_core_resource, ByteError, SuppliedCoreResource},
};

fn check_take(score: &[u8], wav: &[u8], max_bytes: u64) -> Result<SuppliedCoreResource, ByteError> {
    let score = ByteSequence::capture(score, max_bytes)?;
    let recording = ByteSequence::capture(wav, max_bytes)?;
    inspect_supplied_core_resource(&score, "daybreak.preview", &recording)
}
~~~

## 原本の範囲をコピーする / Copy a bounded range

~~~rust
use ostf_sdk_development::{ByteError, ByteSequence};

fn main() -> Result<(), ByteError> {
    let source = ByteSequence::capture(&[60, 64, 67], 3)?;
    assert_eq!(source.copy_range(1, 2, 2)?, vec![64, 67]);
    Ok(())
}
~~~

ソース版の `sdk/rust` をCargoのpath依存に指定します。`?` は上限や範囲のエラーを呼び出し元に返します。[ByteSequence](bytes.md#bytesequence)
""",
}
