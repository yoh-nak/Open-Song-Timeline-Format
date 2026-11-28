#include "ostf/ostfp_prefix.hpp"

#include <cassert>
#include <fstream>
#include <iterator>

namespace {
void expectCode(const ostf::ByteSequence::Bytes& bytes, std::uint64_t limit, std::string_view code) {
    try {
        ostf::inspectOstfpPrefix(bytes, limit);
    } catch (const ostf::ByteError& error) {
        assert(error.code() == code);
        return;
    }
    assert(false && "Expected a prefix diagnostic");
}
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    std::ifstream file(argv[1], std::ios::binary);
    assert(file);
    const ostf::ByteSequence::Bytes archive(std::istreambuf_iterator<char>{file}, {});
    const auto result = ostf::inspectOstfpPrefix(archive, archive.size());
    assert(result.scope == "local-header-prefix");
    assert(result.original.copyBytes() == archive);
    expectCode(archive, archive.size() - 1, "SDK.RESOURCE_LIMIT");

    auto flagged = archive;
    flagged[6] |= 8;
    expectCode(flagged, flagged.size(), "SDK.UNSUPPORTED_FORMAT");
    auto invalidName = archive;
    invalidName[30] = 'x';
    expectCode(invalidName, invalidName.size(), "SDK.INVALID_PACKAGE_HEADER");
    auto truncated = archive;
    truncated.resize(38);
    expectCode(truncated, truncated.size(), "SDK.INVALID_PACKAGE_HEADER");
}
