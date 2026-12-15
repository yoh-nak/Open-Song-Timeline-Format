// SPDX-License-Identifier: MIT
#pragma once

#include "ostf/ostfp_manifest_json.hpp"

namespace ostf::detail {

// Capture nonblocking findings during Manifest traversal for the opening report.
OstfpExternalAssetAssessment assessExternalAssets(const OstfpStoredZipInspection& archive,
    const std::vector<OstfpSuppliedExternalAsset>& supplied, std::uint64_t maxManifestBytes,
    std::uint64_t maxMemberBytes, std::uint64_t maxSuppliedBytes,
    std::vector<OstfpExternalAssetFinding>* optionalFindings);

} // namespace ostf::detail
