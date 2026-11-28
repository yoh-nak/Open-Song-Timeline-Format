#include "ostf/ostfp_stored_zip.hpp"

#include <algorithm>
#include <array>
#include <unordered_set>

namespace ostf {
namespace {
constexpr std::uint32_t localSignature = 0x04034b50;
constexpr std::uint32_t centralSignature = 0x02014b50;
constexpr std::uint32_t endSignature = 0x06054b50;
constexpr std::uint64_t maxCount = 9'007'199'254'740'991ULL;

[[noreturn]] void invalid() { throw ByteError("SDK.INVALID_PACKAGE_HEADER"); }
[[noreturn]] void unsupported() { throw ByteError("SDK.UNSUPPORTED_FORMAT"); }

std::uint32_t read16(const ByteSequence::Bytes& source, std::size_t at) {
    return std::uint32_t(source[at]) | (std::uint32_t(source[at + 1]) << 8);
}

std::uint32_t read32(const ByteSequence::Bytes& source, std::size_t at) {
    return read16(source, at) | (read16(source, at + 2) << 16);
}

constexpr auto crcTable() {
    std::array<std::uint32_t, 256> table{};
    for (std::uint32_t value = 0; value < table.size(); ++value) {
        auto remainder = value;
        for (int bit = 0; bit < 8; ++bit)
            remainder = (remainder >> 1) ^ ((remainder & 1) ? 0xedb88320U : 0);
        table[value] = remainder;
    }
    return table;
}

std::uint32_t crc32(const ByteSequence::Bytes& source, std::size_t start, std::size_t length) {
    static constexpr auto table = crcTable();
    std::uint32_t value = 0xffffffffU;
    for (std::size_t index = 0; index < length; ++index)
        value = (value >> 8) ^ table[(value ^ source[start + index]) & 0xffU];
    return value ^ 0xffffffffU;
}

std::string pathKey(std::string_view path) {
    if (path.empty() || path.size() > 4096) unsupported();
    std::string key;
    key.reserve(path.size());
    while (!path.empty()) {
        const auto separator = path.find('/');
        const auto part = path.substr(0, separator);
        if (part.empty() || part == "." || part == ".." || part.back() == '.') unsupported();
        for (char letter : part) {
            if (letter >= 'A' && letter <= 'Z') letter += 'a' - 'A';
            if (!((letter >= 'a' && letter <= 'z') || (letter >= '0' && letter <= '9') ||
                  letter == '-' || letter == '_' || letter == '.')) unsupported();
            key.push_back(letter);
        }
        if (separator == std::string_view::npos) break;
        key.push_back('/');
        path.remove_prefix(separator + 1);
        if (path.empty()) unsupported();
    }
    return key;
}

std::size_t findEnd(const ByteSequence::Bytes& source) {
    if (source.size() < 22) invalid();
    const auto last = source.size() - 22;
    const auto first = last - std::min<std::size_t>(last, 65535);
    for (auto at = last;; --at) {
        if (read32(source, at) == endSignature && read16(source, at + 20) == last - at) return at;
        if (at == first) invalid();
    }
}
}

ByteSequence OstfpStoredZipInspection::readMember(std::string_view path, std::uint64_t maxByteLength) const {
    const auto entry = std::find_if(members.begin(), members.end(),
        [path](const OstfpStoredMember& member) { return member.path == path; });
    if (entry == members.end()) throw ByteError("SDK.UNRESOLVED_RESOURCE");
    if (entry->inflated) return entry->inflated->snapshotRange(0, entry->byteLength, maxByteLength);
    return original.snapshotRange(entry->dataOffset, entry->byteLength, maxByteLength);
}

OstfpStoredZipInspection inspectOstfpStoredZip(const ByteSequence::Bytes& source,
    std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes) {
    return inspectOstfpZip32(source, maxArchiveBytes, maxMembers, maxExpandedBytes, {});
}

OstfpStoredZipInspection inspectOstfpZip32(const ByteSequence::Bytes& source,
    std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes,
    const InflateOstfpMember& inflate) {
    if (maxMembers > maxCount || maxExpandedBytes > maxCount) throw ByteError("SDK.INVALID_ARGUMENT");
    auto prefix = inspectOstfpPrefix(source, maxArchiveBytes);
    const auto tail = findEnd(source);
    const auto count = read16(source, tail + 10);
    const auto centralSize = read32(source, tail + 12);
    const auto central = read32(source, tail + 16);
    if (read16(source, tail + 4) != 0 || read16(source, tail + 6) != 0 ||
        count == 0xffff || centralSize == 0xffffffffU || central == 0xffffffffU) unsupported();
    if (count > maxMembers) throw ByteError("SDK.RESOURCE_LIMIT");
    if (count < 2 || read16(source, tail + 8) != count || central > tail || centralSize != tail - central) invalid();

    std::vector<std::pair<std::uint32_t, std::size_t>> directory;
    directory.reserve(count);
    std::size_t cursor = central;
    for (std::uint32_t index = 0; index < count; ++index) {
        if (tail - cursor < 46 || read32(source, cursor) != centralSignature) invalid();
        const auto nameLength = read16(source, cursor + 28);
        const auto extraLength = read16(source, cursor + 30);
        const auto commentLength = read16(source, cursor + 32);
        if (nameLength + extraLength + commentLength > tail - cursor - 46) invalid();
        directory.emplace_back(read32(source, cursor + 42), cursor);
        cursor += 46 + nameLength + extraLength + commentLength;
    }
    if (cursor != tail) invalid();
    std::sort(directory.begin(), directory.end());

    std::vector<OstfpStoredMember> members;
    std::unordered_set<std::string> names;
    std::uint64_t expanded = 0;
    std::size_t local = 0;
    for (std::uint32_t index = 0; index < count; ++index) {
        const auto [offset, entry] = directory[index];
        const auto nameLength = read16(source, entry + 28);
        const auto extraLength = read16(source, entry + 30);
        const auto flags = read16(source, entry + 8);
        const auto method = read16(source, entry + 10);
        const auto packed = read32(source, entry + 20);
        const auto size = read32(source, entry + 24);
        const auto attributes = read32(source, entry + 38);
        const auto kind = (attributes >> 16) & 0xf000;
        const bool deflated = method == 8 && bool(inflate);
        const bool descriptor = (flags & 8U) != 0;
        if ((flags & ~(deflated ? 0x080eU : 0x0808U)) != 0 || (method != 0 && !deflated) ||
            extraLength != 0 || read16(source, entry + 34) != 0 ||
            (attributes & 0x10) != 0 || (kind != 0 && kind != 0x8000) ||
            size == 0xffffffffU || packed == 0xffffffffU || offset == 0xffffffffU) unsupported();
        if ((!deflated && packed != size) || local > central || central - local < 30) invalid();
        if (offset != local) invalid();
        const std::string path(reinterpret_cast<const char*>(source.data() + entry + 46), nameLength);
        if (!names.insert(pathKey(path)).second) invalid();
        if ((index == 0 && path != "mimetype") || (index == 1 && path != "manifest.json")) invalid();
        if (size > maxExpandedBytes - expanded) throw ByteError("SDK.RESOURCE_LIMIT");
        expanded += size;

        const auto crc = read32(source, entry + 16);
        const auto matchesLocal = [descriptor](std::uint32_t localValue, std::uint32_t expected) {
            return localValue == expected || (descriptor && localValue == 0);
        };
        if (read32(source, local) != localSignature || read16(source, local + 6) != flags ||
            read16(source, local + 8) != method || !matchesLocal(read32(source, local + 14), crc) ||
            !matchesLocal(read32(source, local + 18), packed) || !matchesLocal(read32(source, local + 22), size) ||
            read16(source, local + 26) != nameLength) invalid();
        if (read16(source, local + 28) != 0) unsupported();
        if (nameLength > central - local - 30) invalid();
        const auto data = local + 30 + nameLength;
        if (!std::equal(path.begin(), path.end(), source.data() + local + 30) || packed > central - data) invalid();
        local = data + packed;
        if (descriptor) {
            const auto next = index + 1 == count ? central : directory[index + 1].first;
            if (next < local || next > central) invalid();
            const auto length = next - local;
            if (length != 12 && length != 16) invalid();
            if (length == 16) {
                if (read32(source, local) != 0x08074b50) invalid();
                local += 4;
            }
            if (read32(source, local) != crc || read32(source, local + 4) != packed ||
                read32(source, local + 8) != size) invalid();
            local = next;
        }
        OstfpStoredMember member{path, data, size};
        if (deflated) {
            ByteSequence::Bytes output(size);
            if (!inflate(source.data() + data, packed, output.data(), output.size()) ||
                crc32(output, 0, output.size()) != crc) invalid();
            member.inflated = ByteSequence::capture(output, size);
        } else if (crc32(source, data, size) != crc) invalid();
        members.push_back(std::move(member));
    }
    if (local != central) invalid();
    return {std::move(prefix.original), std::move(members)};
}

} // namespace ostf
