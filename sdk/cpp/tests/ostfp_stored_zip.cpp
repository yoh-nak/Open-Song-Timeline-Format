#include "ostf/ostfp_stored_zip.hpp"

#include <cassert>
#include <fstream>
#include <iterator>

namespace {
void expectCode(const ostf::ByteSequence::Bytes& bytes, std::string_view code,
                std::uint64_t members = 1000, std::uint64_t expanded = 2'000'000) {
    try {
        ostf::inspectOstfpStoredZip(bytes, 2'000'000, members, expanded);
    } catch (const ostf::ByteError& error) {
        assert(error.code() == code);
        return;
    }
    assert(false && "Expected a stored ZIP diagnostic");
}
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    std::ifstream file(argv[1], std::ios::binary);
    assert(file);
    const ostf::ByteSequence::Bytes archive(std::istreambuf_iterator<char>{file}, {});
    const auto result = ostf::inspectOstfpStoredZip(archive, 2'000'000, 1000, 2'000'000);
    assert(result.original.copyBytes() == archive);
    assert(result.members.size() >= 3 && result.members[0].path == "mimetype");
    assert(result.members[1].path == "manifest.json");
    assert(archive[result.members[1].dataOffset] == '{');

    auto changed = archive;
    changed[result.members[1].dataOffset] ^= 1;
    expectCode(changed, "SDK.INVALID_PACKAGE_HEADER");
    changed = archive;
    changed[14] ^= 1;
    expectCode(changed, "SDK.INVALID_PACKAGE_HEADER");
    changed = archive;
    changed.pop_back();
    expectCode(changed, "SDK.INVALID_PACKAGE_HEADER");
    expectCode(archive, "SDK.RESOURCE_LIMIT", 1);
    expectCode(archive, "SDK.RESOURCE_LIMIT", 1000, 1);
}
