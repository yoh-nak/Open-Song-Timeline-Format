#include "ostf/ostfp_deflate_zlib.hpp"
#include "ostf/ostfp_manifest_json.hpp"
#include "ostf/ostfp_unicode15.hpp"

#include <fstream>
#include <iostream>

int main(int argc, char** argv) {
    if (argc != 5) return 2;
    constexpr std::uint64_t limit = 2'000'000;
    std::ifstream file(argv[1], std::ios::binary | std::ios::ate);
    const std::streamoff length = file.tellg();
    if (length <= 0 || static_cast<std::uint64_t>(length) > limit) return 2;
    ostf::ByteSequence::Bytes bytes(static_cast<std::size_t>(length));
    file.seekg(0);
    if (!file.read(reinterpret_cast<char*>(bytes.data()), length)) return 2;
    try {
        const auto archive = ostf::inspectOstfpZip(bytes, limit, 100, limit,
            ostf::inflateOstfpWithZlib, ostf::ostfpUnicode15PathKey);
        const auto versions = ostf::identifyOstfpDeclaredVersions(archive, 65536);
        if (versions.packageVersion != argv[2] || versions.scoreVersion != argv[3]) return 1;
        const auto family = ostf::classifyOstfpVersions(versions.packageVersion, versions.scoreVersion);
        if (family == ostf::OstfpVersionFamily::unsupported)
            return std::string_view(argv[4]) == "host-reader" ? 0 : 1;
        const auto verified = ostf::prepareOstfpReadOnlyScore(archive, 65536, limit);
        const auto overview = ostf::inspectOstfScoreOverview(verified.score);
        return overview.title == argv[4] ? 0 : 1;
    } catch (const ostf::ByteError& error) {
        std::cerr << error.code() << '\n';
        return 1;
    }
}
