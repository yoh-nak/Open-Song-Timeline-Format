#include "ostf/ostfp_read_only.hpp"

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
        const auto result = ostf::inspectOstfpReadOnly(bytes, {limit, 100, limit, 65536, limit});
        if (result.versions.packageVersion != argv[2] || result.versions.scoreVersion != argv[3]) return 1;
        if (!result.overview)
            return std::string_view(argv[4]) == "host-reader" ? 0 : 1;
        return result.overview->title == argv[4] ? 0 : 1;
    } catch (const ostf::ByteError& error) {
        std::cerr << error.code() << '\n';
        return 1;
    }
}
