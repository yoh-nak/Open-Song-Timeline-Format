#include "ostf/ostfp_read_only.hpp"

#include <fstream>
#include <iostream>

namespace {

bool checkStandaloneReader(const char* path) {
    constexpr std::uint64_t maxBytes = 65536;
    std::ifstream file(path, std::ios::binary | std::ios::ate);
    const std::streamoff length = file.tellg();
    if (length <= 0 || static_cast<std::uint64_t>(length) > maxBytes) return false;
    ostf::ByteSequence::Bytes bytes(static_cast<std::size_t>(length));
    file.seekg(0);
    if (!file.read(reinterpret_cast<char*>(bytes.data()), length)) return false;
    const auto score = ostf::ByteSequence::capture(bytes, maxBytes);
    const auto frames = ostf::ostfElapsedSourceSampleFrames(score, 0, 1, 44100);
    if (frames.numerator != 441 || frames.denominator != 10) return false;

    const auto resource = ostf::ByteSequence::capture({'a', 'b', 'c'}, 3);
    const auto checked = ostf::inspectSuppliedCoreResource(score, "text", resource);
    if (!checked.declaredSha256 || *checked.declaredSha256 != checked.identity.sha256) return false;
    const auto altered = ostf::ByteSequence::capture({'a', 'b', 'd'}, 3);
    try {
        ostf::inspectSuppliedCoreResource(score, "text", altered);
    } catch (const ostf::ByteError& error) {
        return std::string_view(error.code()) == "SDK.STALE_ARTIFACT";
    }
    return false;
}

}

int main(int argc, char** argv) {
    if (argc != 5 && argc != 6) return 2;
    constexpr std::uint64_t limit = 2'000'000;
    std::ifstream file(argv[1], std::ios::binary | std::ios::ate);
    const std::streamoff length = file.tellg();
    if (length <= 0 || static_cast<std::uint64_t>(length) > limit) return 2;
    const auto read = [&](std::uint64_t offset, std::uint8_t* destination, std::size_t size) {
        file.seekg(static_cast<std::streamoff>(offset));
        return bool(file.read(reinterpret_cast<char*>(destination), static_cast<std::streamsize>(size)));
    };
    const ostf::OstfpReadOnlyLimits limits{limit, 100, limit, 65536, limit};
    try {
        bool called = false;
        try {
            ostf::readOstfpReadOnly(limit + 1, [&](auto, auto*, auto) { called = true; return false; }, limits);
            return 1;
        } catch (const ostf::ByteError& error) {
            if (called || std::string_view(error.code()) != "SDK.RESOURCE_LIMIT") return 1;
        }
        try {
            ostf::readOstfpReadOnly(length, [](auto, auto*, auto) { return false; }, limits);
            return 1;
        } catch (const ostf::ByteError& error) {
            if (std::string_view(error.code()) != "SDK.INPUT_READ_FAILED") return 1;
        }
        const auto result = ostf::readOstfpReadOnly(length, read, limits);
        if (result.versions.packageVersion != argv[2] || result.versions.scoreVersion != argv[3]) return 1;
        if (argc == 6 && !checkStandaloneReader(argv[5])) return 1;
        if (!result.overview)
            return std::string_view(argv[4]) == "host-reader" ? 0 : 1;
        return result.overview->title == argv[4] ? 0 : 1;
    } catch (const ostf::ByteError& error) {
        std::cerr << error.code() << '\n';
        return 1;
    }
}
