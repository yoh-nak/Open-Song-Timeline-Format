#include "ostf/ostfp_manifest_json.hpp"

#include <jsoncons/json.hpp>
#include <charconv>
#include <fstream>
#include <iostream>

namespace {
std::uint64_t limit(std::string_view input) {
    std::uint64_t value = 0;
    const auto end = input.data() + input.size();
    const auto parsed = std::from_chars(input.data(), end, value);
    if (parsed.ec != std::errc{} || parsed.ptr != end || value > 9'007'199'254'740'991ULL)
        throw ostf::ByteError("SDK.INVALID_ARGUMENT");
    return value;
}

ostf::ByteSequence snapshot(const char* path, std::uint64_t maxBytes) {
    std::ifstream file(path, std::ios::binary | std::ios::ate);
    const std::streamoff size = file.tellg();
    if (size < 0) throw ostf::ByteError("SDK.INPUT_READ_FAILED");
    if (static_cast<std::uint64_t>(size) > maxBytes) throw ostf::ByteError("SDK.RESOURCE_LIMIT");
    ostf::ByteSequence::Bytes bytes(static_cast<std::size_t>(size));
    file.seekg(0);
    if (!file.read(reinterpret_cast<char*>(bytes.data()), size) || file.peek() != std::ifstream::traits_type::eof())
        throw ostf::ByteError("SDK.INPUT_READ_FAILED");
    return ostf::ByteSequence::capture(bytes, maxBytes);
}
}

int main(int argc, char** argv) {
    if (argc != 4 && argc != 6) {
        std::cerr << "Usage: check_recording SCORE RESOURCE_ID SELECTED_FILE [MAX_SCORE_BYTES MAX_FILE_BYTES]\n";
        return 2;
    }
    try {
        const auto score = snapshot(argv[1], argc == 6 ? limit(argv[4]) : 8 * 1024 * 1024);
        const auto selected = snapshot(argv[3], argc == 6 ? limit(argv[5]) : 64 * 1024 * 1024);
        const auto result = ostf::inspectSuppliedCoreResource(score, argv[2], selected);
        std::cout << "Resource: " << jsoncons::json(result.resourceId) << " (" << result.kind << ")\n";
        std::cout << "Saved URI: " << jsoncons::json(result.uri) << '\n';
        if (result.declaredSha256) std::cout << "Matched saved SHA-256: " << *result.declaredSha256 << '\n';
        else std::cout << "No saved SHA-256\n";
        std::cout << "Selected file: " << result.identity.byteLength << " bytes, " << result.identity.sha256 << '\n';
        std::cout << "Score: " << result.scoreIdentity.byteLength << " bytes, " << result.scoreIdentity.sha256 << '\n';
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
