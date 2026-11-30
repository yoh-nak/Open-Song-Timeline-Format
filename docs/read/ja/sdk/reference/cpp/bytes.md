<a id="c--preview--retain-bytes-and-inspect-diagnostics"></a>
# C++（プレビュー） · 原本のバイト・版・診断を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/bytes.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/cpp/bytes.md)



原本のバイト・版・診断を扱う

[この言語の索引](README.md)

## ArtifactIdentity

[EN](../../../../en/sdk/reference/cpp/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/cpp/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#artifactidentity)

**使う場面**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

~~~cpp
struct ArtifactIdentity final
~~~

**公開メンバー**

- `std::uint64_t byteLength`
- `std::string sha256`

[宣言](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L19) · [操作の契約](../../API_REFERENCE.md#identity-value)

## ByteError

[EN](../../../../en/sdk/reference/cpp/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/cpp/bytes.md#byteerror) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#byteerror)

**使う場面**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

~~~cpp
class ByteError final : public std::runtime_error
~~~

**公開メンバー**

- `explicit ByteError(const char* code)`
- `const char* code() const noexcept` — 処理に失敗した理由を、アプリから判別できるエラーコードで取得する。

[宣言](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13)

## ByteSequence

[EN](../../../../en/sdk/reference/cpp/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/cpp/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#bytesequence)

**使う場面**　編集で入力バッファーが変わっても、読込時の原本を再利用したい。

**得られるもの**　上限内で元バイトを保持し、必要な範囲を後から読み出せる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

コントロールトレードの読者や編集者向けのオリジナルビートスナップショット。

~~~cpp
class ByteSequence final
~~~

**公開メンバー**

- `using Bytes = std::vector<std::uint8_t>`
- `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)` — 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。
- `std::uint64_t byteLength() const noexcept` — 素材や原本のバイト数を調べて、読み出す範囲を決める。
- `Bytes copyBytes() const` — 保持した内容をシリアライズや比較に使うバイト列として参照する。所有権は宣言に従う。
- `ArtifactIdentity identify() const` — 同一の原本かを後で照合できるように、長さとハッシュを取得する。 完全なアイデンティティをリンクされたホストプラットフォームの実装を使用して計算します。
- `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 結末に空っぽの範囲を含む粘着なしで半開いた間隔をコピーします。
- `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。

**この型を使う操作** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[宣言](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [操作の契約](../../API_REFERENCE.md#byte-and-identity-apis)
