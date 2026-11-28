#include "ostf/ostfp_deflate_zlib.hpp"
#include "ostf/ostfp_manifest_json.hpp"
#include "ostf/ostfp_unicode15.hpp"

#include <jsoncons/json.hpp>
#include <fstream>
#include <iostream>

namespace {
constexpr std::uint64_t archiveLimit = 64 * 1024 * 1024;
constexpr std::uint64_t expandedLimit = 128 * 1024 * 1024;
constexpr std::uint64_t manifestLimit = 1024 * 1024;
constexpr std::uint64_t memberLimit = 64 * 1024 * 1024;

ostf::ByteSequence::Bytes readArchive(const char* path) {
    std::ifstream file(path, std::ios::binary | std::ios::ate);
    const std::streamoff length = file.tellg();
    if (length < 0) throw ostf::ByteError("SDK.INPUT_READ_FAILED");
    if (static_cast<std::uint64_t>(length) > archiveLimit) throw ostf::ByteError("SDK.RESOURCE_LIMIT");
    ostf::ByteSequence::Bytes bytes(static_cast<std::size_t>(length));
    file.seekg(0);
    if (length && !file.read(reinterpret_cast<char*>(bytes.data()), length))
        throw ostf::ByteError("SDK.INPUT_READ_FAILED");
    return bytes;
}

jsoncons::json inspect(const char* path) {
    using Json = jsoncons::json;
    const auto archive = ostf::inspectOstfpZip(readArchive(path), archiveLimit, 1024, expandedLimit,
        ostf::inflateOstfpWithZlib, ostf::ostfpUnicode15PathKey);
    const auto versions = ostf::identifyOstfpDeclaredVersions(archive, manifestLimit);
    Json result(jsoncons::json_object_arg);
    result["packageVersion"] = versions.packageVersion;
    result["scoreVersion"] = versions.scoreVersion;
    if (ostf::classifyOstfpVersions(versions.packageVersion, versions.scoreVersion) == ostf::OstfpVersionFamily::unsupported) {
        result["status"] = "requires-host-reader";
        return result;
    }
    const auto verified = ostf::prepareOstfpReadOnlyScore(archive, manifestLimit, memberLimit);
    const auto overview = ostf::inspectOstfScoreOverview(verified.score);
    result["status"] = "read-only-overview";
    result["title"] = overview.title;
    result["ppq"] = overview.ppq;
    Json tracks(jsoncons::json_array_arg);
    for (const auto& track : overview.tracks) {
        Json row(jsoncons::json_object_arg);
        row["id"] = track.id;
        row["name"] = track.name;
        row["clipCount"] = track.clipCount;
        tracks.push_back(std::move(row));
    }
    result["tracks"] = std::move(tracks);
    return result;
}
}

int main(int argc, char** argv) {
    if (argc != 2) {
        std::cerr << "Usage: inspect_ostfp_read_only PROJECT.ostfp\n";
        return 2;
    }
    try {
        std::cout << inspect(argv[1]) << '\n';
    } catch (const ostf::ByteError& error) {
        std::cerr << error.code() << '\n';
        return 1;
    }
}
