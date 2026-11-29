#include "ostf/ostfp_read_only.hpp"

#include <fstream>
#include <iostream>

int main(int argc, char** argv) {
    if (argc != 5) return 2;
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
        if (!result.overview)
            return std::string_view(argv[4]) == "host-reader" ? 0 : 1;
        return result.overview->title == argv[4] ? 0 : 1;
    } catch (const ostf::ByteError& error) {
        std::cerr << error.code() << '\n';
        return 1;
    }
}
