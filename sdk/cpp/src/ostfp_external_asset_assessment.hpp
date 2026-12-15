// SPDX-License-Identifier: MIT
#pragma once

#include "ostf/ostfp_manifest_json.hpp"
#include "ostfp_manifest_verification.hpp"

namespace ostf::detail {

// Keep the verified Score and optional diagnostics for the opening report.
struct OpeningAssetContext {
    std::string scorePath;
    std::vector<OstfpMemberDeclaration> productionDocuments;
    std::optional<ByteSequence> score;
    std::optional<MemberVerificationFailure> memberFailure;
    std::vector<OstfpExternalAssetFinding> optionalFindings;
};
OstfpExternalAssetAssessment assessExternalAssets(const OstfpStoredZipInspection& archive,
    const std::vector<OstfpSuppliedExternalAsset>& supplied, std::uint64_t maxManifestBytes,
    std::uint64_t maxMemberBytes, std::uint64_t maxSuppliedBytes,
    OpeningAssetContext* opening);

struct OpeningProductionFinding {
    std::string memberPath;
    const char* pointer;
    const char* cause;
};

std::optional<OpeningProductionFinding> inspectOpeningProduction(
    const OstfpStoredZipInspection& archive, const std::vector<OstfpMemberDeclaration>& documents,
    std::uint64_t maxMemberBytes);

} // namespace ostf::detail
