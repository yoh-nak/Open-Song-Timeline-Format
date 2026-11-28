#include "ostf/ostfp_stored_zip.hpp"

#include <cassert>
#include <fstream>
#include <iterator>

namespace {
template<class Operation>
void expectCode(std::string_view expected, Operation operation) {
    try {
        operation();
    } catch (const ostf::ByteError& error) {
        assert(error.code() == expected);
        return;
    }
    assert(false && "Expected a member diagnostic");
}
}

int main(int argc, char** argv) {
    if (argc != 5) return 2;
    std::ifstream file(argv[1], std::ios::binary);
    assert(file);
    const ostf::ByteSequence::Bytes archive(std::istreambuf_iterator<char>{file}, {});
    const auto opened = ostf::inspectOstfpStoredZip(archive, 2'000'000, 1000, 2'000'000);
    const std::string_view path = argv[2];
    const ostf::ArtifactIdentity identity{std::stoull(argv[3]), argv[4]};
    const auto member = opened.readVerifiedMember(path, identity, identity.byteLength);
    assert(member.byteLength() == identity.byteLength);
    assert(member.identify().sha256 == identity.sha256);
    expectCode("SDK.RESOURCE_LIMIT", [&] { opened.readMember(path, identity.byteLength - 1); });
    expectCode("SDK.UNRESOLVED_RESOURCE", [&] { opened.readMember("absent.ostf", identity.byteLength); });
    expectCode("SDK.STALE_ARTIFACT", [&] {
        opened.readVerifiedMember(path, {identity.byteLength + 1, identity.sha256}, identity.byteLength);
    });
    expectCode("SDK.STALE_ARTIFACT", [&] {
        opened.readVerifiedMember(path, {identity.byteLength, std::string(64, '0')}, identity.byteLength);
    });
    expectCode("SDK.INVALID_ARGUMENT", [&] {
        opened.readVerifiedMember(path, {identity.byteLength, "not-a-hash"}, identity.byteLength);
    });
}
