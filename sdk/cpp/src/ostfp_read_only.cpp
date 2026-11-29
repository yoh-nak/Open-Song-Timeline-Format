#include "ostf/ostfp_read_only.hpp"
#include "ostf/ostfp_deflate_zlib.hpp"
#include "ostf/ostfp_unicode15.hpp"

namespace ostf {

OstfpReadOnlyInspection inspectOstfpReadOnly(const ByteSequence::Bytes& bytes, const OstfpReadOnlyLimits& limits) {
    const auto archive = inspectOstfpZip(bytes, limits.archiveBytes, limits.members, limits.expandedBytes,
        inflateOstfpWithZlib, ostfpUnicode15PathKey);
    auto versions = identifyOstfpDeclaredVersions(archive, limits.manifestBytes);
    if (classifyOstfpVersions(versions.packageVersion, versions.scoreVersion) == OstfpVersionFamily::unsupported)
        return {std::move(versions), std::nullopt};
    const auto verified = prepareOstfpReadOnlyScore(archive, limits.manifestBytes, limits.memberBytes);
    return {std::move(versions), inspectOstfScoreOverview(verified.score)};
}

} // namespace ostf
