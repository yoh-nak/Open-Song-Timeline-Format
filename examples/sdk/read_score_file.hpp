#pragma once

#include "ostf/ostfp_manifest_json.hpp"
#include <charconv>
#include <fstream>
#include <string_view>

namespace ostf_example {
inline std::uint64_t limit(std::string_view input) {
    std::uint64_t value = 0;
    const auto end = input.data() + input.size();
    const auto parsed = std::from_chars(input.data(), end, value);
    if (parsed.ec != std::errc{} || parsed.ptr != end || value > 9'007'199'254'740'991ULL)
        throw ostf::ByteError("SDK.INVALID_ARGUMENT");
    return value;
}

inline ostf::ByteSequence snapshot(const char* path, std::uint64_t maxBytes) {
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
