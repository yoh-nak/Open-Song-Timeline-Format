#include "ostf/ostfp_manifest_members.hpp"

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
    assert(false && "Expected a Manifest diagnostic");
}
}

int main(int argc, char** argv) {
    if (argc != 3) return 2;
    std::ifstream zip(argv[1], std::ios::binary);
    std::ifstream declarations(argv[2]);
    assert(zip && declarations);
    const ostf::ByteSequence::Bytes bytes(std::istreambuf_iterator<char>{zip}, {});
    const auto archive = ostf::inspectOstfpStoredZip(bytes, 2'000'000, 100, 2'000'000);
    ostf::OstfpManifestProjection manifest;
    declarations >> manifest.packageFormat >> manifest.packageVersion >> manifest.scoreFormat >> manifest.scoreVersion;
    std::string role;
    ostf::OstfpMemberDeclaration row;
    std::uint64_t length = 0;
    while (declarations >> role >> row.path >> row.sha256 >> length) {
        row.byteLength = length;
        if (role == "score") manifest.score = row;
        else if (role == "document") manifest.documents.push_back(row);
        else if (role == "asset") manifest.assets.push_back(row);
        else if (role == "history") manifest.history.push_back(row);
        else return 2;
    }
    assert(!manifest.assets.empty());
    const auto decode = [&](const ostf::ByteSequence& member) {
        assert(member.copyBytes() == archive.readMember("manifest.json", 65536).copyBytes());
        return manifest;
    };
    const auto verify = [&](std::uint64_t maxManifest = 65536) {
        return ostf::verifyOstfpManifestMembers(archive, decode, maxManifest, 2'000'000);
    };
    assert(verify().identify().sha256 == manifest.score.sha256);
    expectCode("SDK.RESOURCE_LIMIT", [&] { verify(0); });
    auto original = manifest;
    manifest.packageVersion = "2.0.0-draft.1";
    expectCode("SDK.UNSUPPORTED_FORMAT", [&] { verify(); });
    manifest = original;
    manifest.assets.front().sha256 = std::string(64, '0');
    expectCode("SDK.INVALID_MANIFEST", [&] { verify(); });
    manifest = original;
    manifest.assets.front().byteLength.reset();
    expectCode("SDK.INVALID_MANIFEST", [&] { verify(); });
    manifest = original;
    manifest.assets.pop_back();
    expectCode("SDK.INVALID_MANIFEST", [&] { verify(); });
    manifest = original;
    manifest.documents.push_back(manifest.score);
    expectCode("SDK.INVALID_MANIFEST", [&] { verify(); });
}
