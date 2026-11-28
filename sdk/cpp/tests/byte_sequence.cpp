#include "ostf/byte_sequence.hpp"

#include <cassert>
#include <limits>
#include <string_view>

namespace {
template<class Operation>
void expectCode(std::string_view expected, Operation operation) {
    try {
        operation();
    } catch (const ostf::ByteError& error) {
        assert(error.code() == expected);
        return;
    }
    assert(false && "Expected a byte diagnostic");
}
}

int main() {
    using ostf::ByteSequence;
    ByteSequence::Bytes input{0, 255, 43};
    const auto snapshot = ByteSequence::capture(input, 3);
    input[1] = 0;
    assert(snapshot.byteLength() == 3);
    assert((snapshot.copyBytes() == ByteSequence::Bytes{0, 255, 43}));
    auto copied = snapshot.copyRange(1, 2, 2);
    assert((copied == ByteSequence::Bytes{255, 43}));
    copied[0] = 0;
    assert(snapshot.copyRange(1, 1, 1).front() == 255);
    assert(snapshot.copyRange(3, 0, 0).empty());
    assert(ByteSequence::capture({}, 0).copyRange(0, 0, 0).empty());
    expectCode("SDK.RESOURCE_LIMIT", [&] { ByteSequence::capture(input, 2); });
    expectCode("SDK.RESOURCE_LIMIT", [&] { snapshot.copyRange(4, 1, 0); });
    expectCode("SDK.OUT_OF_BOUNDS", [&] { snapshot.copyRange(4, 0, 0); });
    expectCode("SDK.INVALID_ARGUMENT", [&] { snapshot.copyRange(std::numeric_limits<std::uint64_t>::max(), 1, 0); });
}
