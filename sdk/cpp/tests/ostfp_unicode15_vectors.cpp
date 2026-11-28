#include "ostf/ostfp_unicode15.hpp"
#include "ostf/byte_sequence.hpp"

#include <fstream>
#include <iostream>

namespace {
std::string fromHex(const std::string& hex) {
    std::string result;
    for (std::size_t at = 0; at < hex.size(); at += 2)
        result.push_back(static_cast<char>(std::stoul(hex.substr(at, 2), nullptr, 16)));
    return result;
}
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    std::ifstream vectors(argv[1]);
    if (!vectors) return 2;
    std::size_t count = 0;
    for (std::string input, expected; vectors >> input >> expected;) {
        ++count;
        bool matched = false;
        try {
            const auto actual = ostf::ostfpUnicode15PathKey(fromHex(input));
            matched = expected != "-" && actual == fromHex(expected);
        } catch (const ostf::ByteError& error) {
            matched = expected == "-" && std::string_view(error.code()) == "SDK.INVALID_PACKAGE_HEADER";
        }
        if (!matched) {
            std::cerr << "Mismatched Unicode path case " << count << " (" << input << ")\n";
            return 1;
        }
    }
    if (!vectors.eof() || count == 0) return 2;
    std::cout << count << " Unicode path cases passed\n";
}
