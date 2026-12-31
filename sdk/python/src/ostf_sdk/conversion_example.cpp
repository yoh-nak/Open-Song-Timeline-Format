// SPDX-License-Identifier: MIT
// C++20 client for a dedicated ostf_sdk.conversion_worker pipe pair.
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#ifdef _WIN32
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#include <fcntl.h>
#include <io.h>
#endif

namespace exchange {
using Bytes = std::vector<char>;
struct Reply {
    std::uint32_t status;
    std::string json;
    Bytes bytes;
};

void send32(std::ostream& out, std::uint32_t n) {
    for (int i : {24, 16, 8, 0})
        out.put(static_cast<char>((n >> i) & 255));
}

std::uint32_t get32(std::istream& in) {
    std::uint32_t n = 0;
    for (int i = 0; i < 4; ++i) {
        int c = in.get();
        if (c < 0) throw std::runtime_error("short response");
        n = n * 256 + static_cast<unsigned>(c);
    }
    return n;
}

Reply call(std::istream& in, std::ostream& out, const std::string& json, const Bytes& bytes, bool large) {
    const std::size_t limit = large ? 76u * 1024 * 1024 : 4194304u;
    if (json.empty() || json.size() > 65536 || bytes.size() > limit)
        throw std::runtime_error("request size");
    send32(out, static_cast<std::uint32_t>(json.size()));
    send32(out, static_cast<std::uint32_t>(bytes.size()));
    out.write(json.data(), json.size());
    if (!bytes.empty()) out.write(bytes.data(), bytes.size());
    if (!out.flush()) throw std::runtime_error("worker write");
    const auto status = get32(in), h = get32(in), b = get32(in);
    if (status > 7 || !h || h > 65536 || b > limit || (status > 1 && b))
        throw std::runtime_error("invalid response");
    Reply result{status, std::string(h, '\0'), Bytes(b)};
    if (!in.read(result.json.data(), h) || (b && !in.read(result.bytes.data(), b)))
        throw std::runtime_error("short response body");
    return result;
}

Reply call(std::istream& in, std::ostream& out, const std::string& json, const Bytes& bytes) {
    return call(in, out, json, bytes, false);
}
} // namespace exchange

// Keep OS file names in their native encoding. Only protocol text needs UTF-8.
#ifdef _MSC_VER
using Argument = wchar_t;
static std::string utf8(const wchar_t* text) {
    const auto size = WideCharToMultiByte(CP_UTF8, WC_ERR_INVALID_CHARS, text, -1, nullptr, 0, nullptr, nullptr);
    if (!size) throw std::runtime_error("invalid argument");
    std::string bytes(size, '\0');
    if (WideCharToMultiByte(CP_UTF8, WC_ERR_INVALID_CHARS, text, -1, bytes.data(), size, nullptr, nullptr) != size)
        throw std::runtime_error("argument encoding");
    bytes.pop_back();
    return bytes;
}
#else
using Argument = char;
static std::string utf8(const char* text) { return text; }
#endif

// Rendered stereo float32 LE. The example consumes preview bytes without publishing them.
// A real host supplies its own render and staging callbacks, then checks the final digest.
int renderExample(int argc, Argument** argv) {
    if (argc != 5 && argc != 6) return 64;
    const auto call = [&](const std::string& body, const exchange::Bytes& bytes = {}) {
        return exchange::call(std::cin, std::cout, R"({"v":1,)" + body, bytes);
    };
    const auto begin = [&](const std::string& op) {
        return call(R"("op":")" + op + "\"," + utf8(argv[3]));
    };
    const auto supply = [&](exchange::Reply reply) {
        std::ifstream source(std::filesystem::path(argv[2]), std::ios::binary);
        if (!source) throw std::runtime_error("render source");
        std::uint64_t at = 0;
        exchange::Bytes block(512 * 8);
        const auto frames = std::stoull(utf8(argv[4]));
        while (reply.status == 0 && at < frames) {
            source.read(block.data(), 512 * 8);
            const auto n = source.gcount();
            if (n <= 0 || n % 8 || source.bad()) throw std::runtime_error("invalid stereo block");
            block.resize(static_cast<std::size_t>(n));
            reply = call(R"("op":"block","at":)" + std::to_string(at) + "}", block);
            at += static_cast<std::uint64_t>(n / 8);
        }
        if (reply.status == 0 && (at != frames || source.peek() != std::char_traits<char>::eof()))
            throw std::runtime_error("changed render length");
        return reply;
    };
    auto preview = supply(begin("preview"));
    std::cerr << preview.json << '\n';
    if (preview.status != 1) return preview.status == 0 ? 67 : static_cast<int>(preview.status);
    std::uint64_t offset = 0;
    for (;;) {
        auto chunk = call(R"("op":"read","offset":)" + std::to_string(offset) + "}");
        if (chunk.status != 0) return static_cast<int>(chunk.status);
        if (chunk.bytes.empty()) break;
        offset += chunk.bytes.size();
        if (offset > 1073741824) return 67;
    }
    if (!offset) return 67;
    if (argc != 6 || utf8(argv[5]) != "--accept-loss")
        return call(R"("op":"cancel"})").status == 6 ? 0 : 66;
    auto result = supply(begin("acceptLoss"));
    std::cerr << result.json << '\n';
    if (result.status != 0) return static_cast<int>(result.status);
    std::cerr << "Checked " << offset << " encoded bytes\n";
    return 0;
}

// Only the example host reads paths. The worker receives bytes and UTF-8 JSON.
#ifdef _MSC_VER
int wmain(int argc, wchar_t** argv) try {
#else
int main(int argc, char** argv) try {
#endif
#ifdef _WIN32
    _setmode(_fileno(stdin), _O_BINARY);
    _setmode(_fileno(stdout), _O_BINARY);
#endif
    if (argc > 1 && utf8(argv[1]) == "--render") return renderExample(argc, argv);
    const bool large = argc > 1 && utf8(argv[1]) == "--large-media";
    if (large) { --argc; ++argv; }
    if (argc == 1) {
        auto r = exchange::call(std::cin, std::cout, R"({"v":1,"op":"capabilities"})", {}, large);
        std::cerr << r.json << '\n';
        return static_cast<int>(r.status);
    }
    if (argc != 3 && argc != 4) return 64;
    const bool inspect = argc == 4 && utf8(argv[3]) == "--notation-parts";
    const auto snapshot = [&]() {
        std::ifstream file(std::filesystem::path(argv[1]), std::ios::binary | std::ios::ate);
        auto size = file.tellg();
        if (size <= 0 || size > (large && !inspect ? 76 * 1024 * 1024 : 4194304)) throw std::runtime_error("input size");
        exchange::Bytes input(static_cast<std::size_t>(size));
        if (!file.seekg(0).read(input.data(), size) || file.peek() != std::char_traits<char>::eof())
            throw std::runtime_error("input changed during read");
        return input;
    };
    // argv[2] is a trusted, JSON-encoded request object suffix, including the final brace.
    const auto request = [&](const std::string& op) {
        return exchange::call(std::cin, std::cout, R"({"v":1,"op":")" + op + "\"," + utf8(argv[2]), snapshot(), large);
    };
    if (inspect) {
        auto catalog = request("notationParts");
        if (!catalog.bytes.empty()) return 67;
        std::cerr << catalog.json << '\n';
        return static_cast<int>(catalog.status);
    }
    auto preview = request("preview");
    std::cerr << preview.json << '\n';
    if (preview.status != 1) return static_cast<int>(preview.status);
    if (argc != 4 || utf8(argv[3]) != "--accept-loss") {
        auto r = exchange::call(std::cin, std::cout, R"({"v":1,"op":"cancel"})", {});
        std::cerr << r.json << '\n';
        return r.status == 6 ? 0 : 66;
    }
    // Re-read the file. An editor would take a fresh snapshot of its in-memory model.
    auto result = request("acceptLoss");
    std::cerr << result.json << '\n';
    if (result.status || result.bytes.empty() || result.bytes != preview.bytes) return 67;
    std::cerr << "Matched " << result.bytes.size() << " bytes\n";
    return 0;
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 68;
}
