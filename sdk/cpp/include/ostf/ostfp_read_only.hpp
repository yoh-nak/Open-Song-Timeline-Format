#ifndef OSTF_OSTFP_READ_ONLY_HPP
#define OSTF_OSTFP_READ_ONLY_HPP

#include "ostf/ostfp_manifest_json.hpp"

namespace ostf {

struct OstfpReadOnlyLimits final {
    std::uint64_t archiveBytes;
    std::uint64_t members;
    std::uint64_t expandedBytes;
    std::uint64_t manifestBytes;
    std::uint64_t memberBytes;
};

struct OstfpReadOnlyInspection final {
    OstfpDeclaredVersions versions;
    std::optional<OstfScoreOverview> overview;
};

/// Inspect a bounded OSTFP with the built-in ZIP, Unicode and JSON adapters.
/// An empty overview delegates the declared version pair to the host's reader.
OstfpReadOnlyInspection inspectOstfpReadOnly(const ByteSequence::Bytes& bytes, const OstfpReadOnlyLimits& limits);

} // namespace ostf
#endif
