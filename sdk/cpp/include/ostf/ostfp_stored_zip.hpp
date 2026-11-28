#ifndef OSTF_OSTFP_STORED_ZIP_HPP
#define OSTF_OSTFP_STORED_ZIP_HPP

#include "ostf/ostfp_prefix.hpp"

#include <string>

namespace ostf {

struct OstfpStoredMember final {
    std::string path;
    std::uint64_t dataOffset;
    std::uint64_t byteLength;
};

struct OstfpStoredZipInspection final {
    const ByteSequence original;
    const std::vector<OstfpStoredMember> members;
    static constexpr std::string_view scope = "stored-zip32";

    ByteSequence readMember(std::string_view path, std::uint64_t maxByteLength) const;
    ByteSequence readVerifiedMember(std::string_view path, const ArtifactIdentity& expected, std::uint64_t maxByteLength) const;
};

/// Validate a stored ZIP32 archive with ordinary ASCII member paths.
OstfpStoredZipInspection inspectOstfpStoredZip(const ByteSequence::Bytes& source,
    std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes);

} // namespace ostf

#endif
