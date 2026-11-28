#include "ostf/byte_sequence.hpp"

#include <cassert>

int main() {
    using ostf::ByteSequence;
    const auto empty = ByteSequence::capture({}, 0).identify();
    assert(empty.byteLength == 0);
    assert(empty.sha256 == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");

    auto source = ByteSequence::Bytes{0, 255, 43};
    const auto snapshot = ByteSequence::capture(source, 3);
    source[0] = 9;
    const auto identity = snapshot.identify();
    assert(identity.byteLength == 3);
    assert(identity.sha256 == "6fc77abb7812b0a5aa93d9f38558580f56c38e5a9546f5ab7e36139be3283b32");

    const ByteSequence::Bytes multiChunk(16 * 1024 * 1024 + 1, 0xab);
    const auto large = ByteSequence::capture(multiChunk, multiChunk.size()).identify();
    assert(large.byteLength == multiChunk.size());
    assert(large.sha256 == "18d931b7662bfb00dfbee00018356e38534436eb782d47cfed341a5462f6140a");
}
