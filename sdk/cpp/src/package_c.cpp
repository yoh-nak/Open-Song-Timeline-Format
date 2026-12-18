// SPDX-License-Identifier: MIT
#include "ostf/package_c.h"
#include "ostf/ostfp_deflate_zlib.hpp"
#include "ostfp_external_asset_assessment.hpp"
#include "ostf/ostfp_unicode15.hpp"

#include <jsoncons/json.hpp>

#include <cstdint>
#include <cstring>
#include <limits>
#include <new>
#include <string_view>

namespace {
constexpr auto maxSafeCount = UINT64_C(9007199254740991);
constexpr auto pointerLimit = static_cast<uint64_t>(std::numeric_limits<std::ptrdiff_t>::max());
constexpr const char* statusNames[] = {
    "SDK.OK", "SDK.BUFFER_TOO_SMALL", "SDK.INVALID_ARGUMENT", "SDK.RESOURCE_LIMIT",
    "SDK.INVALID_PACKAGE_HEADER", "SDK.UNSUPPORTED_FORMAT", "SDK.INVALID_MANIFEST",
    "SDK.UNRESOLVED_RESOURCE", "SDK.CRYPTO_UNAVAILABLE", "SDK.INTERNAL_ERROR", "SDK.STALE_ARTIFACT",
};

bool validId(std::string_view id) {
    constexpr std::string_view alnum = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz";
    return alnum.find(id.front()) != std::string_view::npos &&
        id.find_first_not_of("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz._:-") ==
            std::string_view::npos;
}

bool overlaps(const void* a, uint64_t aSize, const void* b, uint64_t bSize) noexcept {
    if (aSize == 0 || bSize == 0) return false;
    const auto left = reinterpret_cast<std::uintptr_t>(a);
    const auto right = reinterpret_cast<std::uintptr_t>(b);
    return left <= right ? right - left < aSize : left - right < bSize;
}

ostf::ByteSequence::Bytes copyBytes(const uint8_t* bytes, uint64_t size) {
    return size == 0 ? ostf::ByteSequence::Bytes{} :
        ostf::ByteSequence::Bytes(bytes, bytes + static_cast<std::ptrdiff_t>(size));
}

jsoncons::json assetFinding(const ostf::OstfpExternalAssetFinding& finding) {
    jsoncons::json row(jsoncons::json_object_arg);
    row["code"] = finding.code;
    row["targetId"] = finding.targetId;
    row["pointer"] = finding.pointer;
    row["cause"] = finding.cause;
    return row;
}

jsoncons::json assetReport(const ostf::OstfpExternalAssetAssessment& assessment) {
    using Json = jsoncons::json;
    Json report(jsoncons::json_object_arg), original(jsoncons::json_object_arg);
    original["byteLength"] = assessment.originalIdentity.byteLength;
    original["sha256"] = assessment.originalIdentity.sha256;
    report["originalIdentity"] = std::move(original);
    Json findings(jsoncons::json_array_arg), unresolved(jsoncons::json_array_arg);
    for (const auto& finding : assessment.findings) {
        findings.push_back(assetFinding(finding));
    }
    for (const auto& id : assessment.unresolvedOptionalAssetIds) unresolved.push_back(id);
    report["findings"] = std::move(findings);
    report["unresolvedOptionalAssetIds"] = std::move(unresolved);
    return report;
}

jsoncons::json operation(const char* status, const char* reason) {
    jsoncons::json result(jsoncons::json_object_arg);
    result["status"] = status;
    result["reason"] = reason;
    return result;
}

jsoncons::json openingOperations(bool blocked, bool scoreReady, bool hasRetainedCandidate,
                                  const char* blockedReason = "edition-unreadable",
                                  bool requiredOpaqueCompanion = false) {
    using Json = jsoncons::json;
    const auto gated = [&](const char* next) {
        return blocked ? operation("blocked", blockedReason) : operation("requires-check", next);
    };
    const auto withSemantics = [&](const char* next) {
        return gated(requiredOpaqueCompanion ? "required-companion-semantics-required" : next);
    };
    Json operations(jsoncons::json_object_arg);
    operations["preserve"] = operation("ready", "exact-original-bytes");
    operations["read"] = gated("edition-companion-validation-required");
    operations["edit"] = withSemantics("edit-scope-and-dependencies-required");
    operations["preview"] = !blocked && !hasRetainedCandidate
        ? operation("blocked", "no-bound-retained-audio-candidate")
        : withSemantics("retained-audio-subjects-and-decoder-required");
    operations["offlineRender"] = withSemantics("render-invocation-and-resources-required");
    operations["realTime"] = withSemantics("runtime-abi-and-host-evidence-required");
    operations["readScore"] = scoreReady
        ? operation("ready", "bounded-score-overview") : operation("blocked", blockedReason);
    return operations;
}

jsoncons::json staleOpeningReport(const ostf::ArtifactIdentity& identity) {
    using Json = jsoncons::json;
    auto report = assetReport({identity, {}, {}});
    report["version"] = 1;
    report["packageAbiVersion"] = OSTF_PACKAGE_C_ABI_VERSION;
    report["declaredVersions"] = Json::null();
    Json finding(jsoncons::json_object_arg);
    finding["code"] = "SDK.STALE_ARTIFACT";
    finding["targetId"] = "archive";
    finding["pointer"] = "/originalIdentity/sha256";
    finding["cause"] = "The archive changed since the previous assessment.";
    report.at("findings").push_back(std::move(finding));
    report["operations"] = openingOperations(true, false, false, "archive-review-required");
    return report;
}

jsoncons::json damagedZipReport(const ostf::ByteSequence::Bytes& bytes, uint64_t limit) {
    using Json = jsoncons::json;
    auto report = assetReport({ostf::ByteSequence::capture(bytes, limit).identify(), {}, {}});
    report["version"] = 1;
    report["packageAbiVersion"] = OSTF_PACKAGE_C_ABI_VERSION;
    report["declaredVersions"] = Json::null();
    Json finding(jsoncons::json_object_arg);
    finding["code"] = "SDK.INVALID_PACKAGE_HEADER";
    finding["cause"] = "Inconsistent ZIP directory, local record or member CRC.";
    report.at("findings").push_back(std::move(finding));
    report["operations"] = openingOperations(true, false, false);
    return report;
}

jsoncons::json openingReport(const ostf::OstfpStoredZipInspection& archive,
    const std::vector<ostf::OstfpSuppliedExternalAsset>& supplied, const ostf_package_limits_v1& limits) {
    using Json = jsoncons::json;
    const auto assessment = ostf::detail::inspectOpeningVersions(archive, limits.max_manifest_bytes);
    const auto& versions = assessment.versions;
    const auto* binding = versions ? ostf::detail::findOstfpVersionBinding(versions->packageVersion) : nullptr;
    const bool supported = binding && binding->scoreVersion == versions->scoreVersion;
    ostf::detail::OpeningAssetContext opening;
    Json report;
    try {
        report = versions
            ? assetReport(ostf::detail::assessExternalAssets(archive, supplied, limits.max_manifest_bytes,
                limits.max_member_bytes, limits.max_supplied_bytes, &opening))
            : assetReport({archive.original.identify(), {}, {}});
    } catch (const ostf::ByteError& error) {
        const std::string_view code(error.code());
        const bool memberRejected = opening.memberFailure && code == "SDK.INVALID_MANIFEST";
        const bool unsupportedEdition = !supported && code == "SDK.UNSUPPORTED_FORMAT";
        if (!memberRejected && !unsupportedEdition) throw;
        report = assetReport({archive.original.identify(), {}, {}});
    }
    report["version"] = 1;
    report["packageAbiVersion"] = OSTF_PACKAGE_C_ABI_VERSION;
    report["declaredVersions"] = Json::null();
    if (versions) {
        Json declared(jsoncons::json_object_arg);
        declared["package"] = versions->packageVersion;
        declared["score"] = versions->scoreVersion;
        report["declaredVersions"] = std::move(declared);
    }
    auto& findings = report.at("findings");
    for (auto& finding : findings.array_range()) finding["memberPath"] = "manifest.json";
    if (!versions) {
        Json finding(jsoncons::json_object_arg);
        finding["code"] = "SDK.INVALID_MANIFEST";
        finding["memberPath"] = "manifest.json";
        if (*assessment.pointer) finding["pointer"] = assessment.pointer;
        finding["cause"] = assessment.cause;
        findings.push_back(std::move(finding));
    } else if (opening.memberFailure) {
        Json finding(jsoncons::json_object_arg);
        finding["code"] = "SDK.INVALID_MANIFEST";
        const auto& failure = *opening.memberFailure;
        if (failure.declarationPointer.empty()) {
            finding["memberPath"] = failure.memberPath;
            finding["cause"] = failure.cause;
        } else {
            finding["memberPath"] = "manifest.json";
            finding["pointer"] = failure.declarationPointer;
            const auto reason = failure.duplicateDeclaration ? " is declared more than once." : " is absent from the ZIP.";
            finding["cause"] = "Declared member " + Json(failure.memberPath).to_string() + reason;
        }
        if (!failure.targetId.empty()) finding["targetId"] = failure.targetId;
        if (!failure.manifestPointer.empty()) finding["manifestPointer"] = failure.manifestPointer;
        findings.push_back(std::move(finding));
    } else if (!supported) {
        Json finding(jsoncons::json_object_arg);
        finding["code"] = "SDK.UNSUPPORTED_FORMAT";
        finding["memberPath"] = "manifest.json";
        if (binding) {
            finding["pointer"] = "/score/version";
            finding["cause"] = "Expected a Core " + std::string(binding->scoreVersion) + " Score.";
        } else {
            finding["pointer"] = "/packageVersion";
            finding["cause"] = "The declared package version is unsupported.";
        }
        findings.push_back(std::move(finding));
    }

    // An unrelated local member can block the edition after the Score was verified.
    const ostf::ByteSequence* scoreBytes = opening.score ? &*opening.score : nullptr;
    if (opening.memberFailure && opening.memberFailure->verifiedScore)
        scoreBytes = &*opening.memberFailure->verifiedScore;
    Json scoreOverview;
    bool scoreReady = false;
    if (supported && scoreBytes) {
        Json finding(jsoncons::json_object_arg);
        const char* unsupportedHeaderPointer = nullptr;
        try {
            const auto score = ostf::detail::inspectOpeningScoreOverview(*scoreBytes, versions->scoreVersion,
                unsupportedHeaderPointer);
            const auto identity = scoreBytes->identify();
            Json overview(jsoncons::json_object_arg), scoreIdentity(jsoncons::json_object_arg);
            scoreIdentity["byteLength"] = identity.byteLength;
            scoreIdentity["sha256"] = identity.sha256;
            overview["memberPath"] = opening.scorePath;
            overview["version"] = score.version;
            overview["title"] = score.title;
            overview["ppq"] = score.ppq;
            overview["identity"] = std::move(scoreIdentity);
            scoreOverview = std::move(overview);
        } catch (const ostf::ByteError& error) {
            const std::string_view code(error.code());
            if (code != "SDK.INVALID_STRUCTURE" && code != "SDK.UNSUPPORTED_FORMAT" &&
                code != "SDK.UNRESOLVED_RESOURCE") throw;
            finding["code"] = std::string(code);
            finding["memberPath"] = opening.scorePath;
            if (unsupportedHeaderPointer) {
                finding["pointer"] = unsupportedHeaderPointer;
                finding["cause"] = "Expected OSTF Core " + versions->scoreVersion + ".";
            } else {
                finding["cause"] = "The embedded Score failed the bounded native inspection.";
            }
        }
        scoreReady = finding.empty();
        if (!scoreReady) findings.push_back(std::move(finding));
    }
    if (scoreReady && findings.empty()) {
        const auto production = ostf::detail::inspectOpeningCompanions(archive, opening, versions->scoreVersion,
            limits.max_member_bytes);
        if (production) {
            Json finding(jsoncons::json_object_arg);
            finding["code"] = production->code;
            finding["memberPath"] = production->memberPath;
            finding["cause"] = production->cause;
            if (!production->pointer.empty()) finding["pointer"] = production->pointer;
            if (!production->targetId.empty()) finding["targetId"] = production->targetId;
            findings.push_back(std::move(finding));
        }
    }
    const bool blocked = !findings.empty();
    auto operations = openingOperations(blocked, scoreReady,
        !opening.productionAssetBindings.empty() && opening.mayHaveRetainedRender,
        "edition-unreadable", !opening.requiredOpaqueCompanions.empty());
    if (!blocked) {
        for (const auto& finding : opening.optionalFindings) {
            auto row = assetFinding(finding);
            row["memberPath"] = "manifest.json";
            findings.push_back(std::move(row));
        }
        if (const auto& conflict = opening.retainedMembershipFinding) {
            Json finding(jsoncons::json_object_arg);
            finding["code"] = conflict->code;
            finding["cause"] = conflict->cause;
            finding["memberPath"] = conflict->memberPath;
            finding["pointer"] = conflict->pointer;
            finding["targetId"] = conflict->targetId;
            findings.push_back(std::move(finding));
        }
        for (const auto& companion : opening.requiredOpaqueCompanions) {
            Json finding(jsoncons::json_object_arg);
            finding["code"] = "opaque-required-document";
            finding["cause"] = "A required companion has no semantic reader.";
            finding["memberPath"] = companion.path;
            finding["manifestPointer"] = "/documents/" + std::to_string(companion.declarationIndex) + "/required";
            if (!companion.id.empty()) finding["targetId"] = companion.id;
            findings.push_back(std::move(finding));
        }
        for (const auto& resource : opening.unboundProductionAssets) {
            Json finding(jsoncons::json_object_arg);
            finding["code"] = resource.code;
            finding["cause"] = resource.cause;
            finding["memberPath"] = resource.memberPath;
            finding["targetId"] = resource.targetId;
            findings.push_back(std::move(finding));
        }
    }
    if (!blocked && !opening.verifiedExternalAssets.empty()) {
        Json assets(jsoncons::json_array_arg);
        for (const auto& asset : opening.verifiedExternalAssets) {
            Json row(jsoncons::json_object_arg), identity(jsoncons::json_object_arg);
            identity["byteLength"] = asset.identity.byteLength;
            identity["sha256"] = asset.identity.sha256;
            row["id"] = asset.id;
            row["pointer"] = asset.pointer;
            row["identity"] = std::move(identity);
            assets.push_back(std::move(row));
        }
        report["verifiedExternalAssets"] = std::move(assets);
    }
    if (!blocked && opening.retainedAudioCandidates) {
        Json candidates(jsoncons::json_array_arg);
        for (const auto& candidate : *opening.retainedAudioCandidates) {
            Json row(jsoncons::json_object_arg), regions(jsoncons::json_array_arg);
            row["id"] = candidate.id;
            row["deviceId"] = candidate.deviceId;
            row["graphId"] = candidate.graphId;
            row["assetId"] = candidate.assetId;
            row["assetStatus"] = "bound";
            for (const auto& region : candidate.savedRegionIds) regions.push_back(region);
            row["savedRegionIds"] = std::move(regions);
            row["relationship"] = "unassessed";
            row["issues"] = Json(jsoncons::json_array_arg);
            candidates.push_back(std::move(row));
        }
        report["retainedAudioCandidates"] = std::move(candidates);
    }
    if (scoreReady) report["scoreOverview"] = std::move(scoreOverview);
    report["operations"] = std::move(operations);
    return report;
}
}

uint32_t OSTF_PACKAGE_C_CALL ostf_package_c_abi_version(void) {
    return OSTF_PACKAGE_C_ABI_VERSION;
}

const char* OSTF_PACKAGE_C_CALL ostf_package_status_code_v1(int32_t status) {
    return status >= OSTF_PACKAGE_C_OK && status <= OSTF_PACKAGE_C_STALE_ARTIFACT
        ? statusNames[status] : statusNames[OSTF_PACKAGE_C_INTERNAL_ERROR];
}

int32_t OSTF_PACKAGE_C_CALL ostf_package_check_archive_sha256_v1(
    const uint8_t* archive, uint64_t archive_size, uint64_t max_archive_bytes,
    const char* expected_sha256, uint64_t expected_size) {
    if ((!archive && archive_size) || !expected_sha256 || expected_size != 64 ||
        max_archive_bytes > maxSafeCount) return OSTF_PACKAGE_C_INVALID_ARGUMENT;
    const std::string_view expected(expected_sha256, 64);
    if (expected.find_first_not_of("0123456789abcdef") != std::string_view::npos)
        return OSTF_PACKAGE_C_INVALID_ARGUMENT;
    if (archive_size > max_archive_bytes || archive_size > pointerLimit)
        return OSTF_PACKAGE_C_RESOURCE_LIMIT;
    try {
        const auto identity = ostf::ByteSequence::capture(copyBytes(archive, archive_size), max_archive_bytes).identify();
        return identity.sha256 == expected ? OSTF_PACKAGE_C_OK : OSTF_PACKAGE_C_STALE_ARTIFACT;
    } catch (const ostf::ByteError& error) {
        if (std::string_view(error.code()) == statusNames[OSTF_PACKAGE_C_CRYPTO_UNAVAILABLE])
            return OSTF_PACKAGE_C_CRYPTO_UNAVAILABLE;
        return OSTF_PACKAGE_C_INTERNAL_ERROR;
    } catch (const std::bad_alloc&) {
        return OSTF_PACKAGE_C_RESOURCE_LIMIT;
    } catch (...) {
        return OSTF_PACKAGE_C_INTERNAL_ERROR;
    }
}

namespace {
int32_t writeAssessment(const jsoncons::json& assessment, uint8_t* report, uint64_t capacity,
                        uint64_t* reportSize) {
    const auto encoded = assessment.to_string();
    *reportSize = encoded.size();
    if (capacity < encoded.size()) return OSTF_PACKAGE_C_BUFFER_TOO_SMALL;
    std::memcpy(report, encoded.data(), encoded.size());
    return OSTF_PACKAGE_C_OK;
}

int32_t preflight(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size, bool includeOpening, std::string_view expected = {}) {
    if (!limits || !report_size || (!archive && archive_size) || (!assets && asset_count) ||
        (!report && report_capacity) || report_capacity > pointerLimit) return OSTF_PACKAGE_C_INVALID_ARGUMENT;
    if (overlaps(report, report_capacity, report_size, sizeof(*report_size)))
        return OSTF_PACKAGE_C_INVALID_ARGUMENT;
    const auto overlapsOutput = [&](const void* input, uint64_t size) {
        return overlaps(input, size, report, report_capacity) ||
            overlaps(input, size, report_size, sizeof(*report_size));
    };
    if (overlapsOutput(limits, sizeof(*limits)) || overlapsOutput(expected.data(), expected.size()))
        return OSTF_PACKAGE_C_INVALID_ARGUMENT;
    for (const auto limit : {limits->max_archive_bytes, limits->max_expanded_bytes, limits->max_members,
            limits->max_manifest_bytes, limits->max_member_bytes, limits->max_supplied_bytes,
            limits->max_supplied_assets}) {
        if (limit > maxSafeCount) return OSTF_PACKAGE_C_INVALID_ARGUMENT;
    }
    if (archive_size > limits->max_archive_bytes || archive_size > pointerLimit ||
        asset_count > limits->max_supplied_assets ||
        asset_count > pointerLimit / sizeof(ostf_package_external_asset_v1)) return OSTF_PACKAGE_C_RESOURCE_LIMIT;
    if (overlapsOutput(archive, archive_size) ||
        overlapsOutput(assets, asset_count * sizeof(*assets))) return OSTF_PACKAGE_C_INVALID_ARGUMENT;

    try {
        std::optional<ostf::ByteSequence::Bytes> reviewed;
        std::optional<ostf::ArtifactIdentity> stale;
        if (!expected.empty()) {
            reviewed = copyBytes(archive, archive_size);
            auto identity = ostf::ByteSequence::capture(*reviewed, limits->max_archive_bytes).identify();
            if (identity.sha256 != expected) stale = std::move(identity);
        }

        std::vector<ostf::OstfpSuppliedExternalAsset> supplied;
        if (!stale) supplied.reserve(static_cast<std::size_t>(asset_count));
        auto remaining = limits->max_supplied_bytes;
        for (uint64_t index = 0; index < asset_count; ++index) {
            const auto& asset = assets[index];
            if (!asset.id || asset.id_size < 1 || asset.id_size > 128 || (!asset.bytes && asset.size))
                return OSTF_PACKAGE_C_INVALID_ARGUMENT;
            if (asset.size > remaining || asset.size > pointerLimit) return OSTF_PACKAGE_C_RESOURCE_LIMIT;
            if (overlapsOutput(asset.id, asset.id_size) || overlapsOutput(asset.bytes, asset.size))
                return OSTF_PACKAGE_C_INVALID_ARGUMENT;
            remaining -= asset.size;
            if (stale) continue;
            const std::string_view id(asset.id, static_cast<std::size_t>(asset.id_size));
            if (!validId(id)) return OSTF_PACKAGE_C_INVALID_ARGUMENT;
            supplied.push_back({std::string(id),
                ostf::ByteSequence::capture(copyBytes(asset.bytes, asset.size), asset.size)});
        }

        if (stale) return writeAssessment(staleOpeningReport(*stale), report, report_capacity, report_size);
        const auto bytes = reviewed ? std::move(*reviewed) : copyBytes(archive, archive_size);
        const auto inspect = [&]() -> std::optional<ostf::OstfpStoredZipInspection> {
            try {
                return ostf::inspectOstfpZip(bytes, limits->max_archive_bytes, limits->max_members,
                    limits->max_expanded_bytes, ostf::inflateOstfpWithZlib, ostf::ostfpUnicode15PathKey);
            } catch (const ostf::ByteError& error) {
                if (!includeOpening || std::string_view(error.code()) != "SDK.INVALID_PACKAGE_HEADER") throw;
                return std::nullopt;
            }
        };
        const auto parsed = inspect();
        jsoncons::json assessment;
        if (!parsed) {
            assessment = damagedZipReport(bytes, limits->max_archive_bytes);
        } else if (includeOpening) {
            assessment = openingReport(*parsed, supplied, *limits);
        } else {
            assessment = assetReport(ostf::preflightOstfpExternalAssets(*parsed, supplied,
                limits->max_manifest_bytes, limits->max_member_bytes, limits->max_supplied_bytes));
        }
        return writeAssessment(assessment, report, report_capacity, report_size);
    } catch (const ostf::ByteError& error) {
        for (auto status = OSTF_PACKAGE_C_INVALID_ARGUMENT; status < OSTF_PACKAGE_C_INTERNAL_ERROR; ++status) {
            if (std::string_view(error.code()) == statusNames[status]) return status;
        }
        return OSTF_PACKAGE_C_INTERNAL_ERROR;
    } catch (const std::bad_alloc&) {
        return OSTF_PACKAGE_C_RESOURCE_LIMIT;
    } catch (...) {
        return OSTF_PACKAGE_C_INTERNAL_ERROR;
    }
}

} // namespace

int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_external_assets_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size) {
    return preflight(archive, archive_size, assets, asset_count, limits, report, report_capacity, report_size, false);
}

int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size) {
    return preflight(archive, archive_size, assets, asset_count, limits, report, report_capacity, report_size, true);
}

int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_reviewed_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, const char* expected_sha256, uint64_t expected_size,
    uint8_t* report, uint64_t report_capacity, uint64_t* report_size) {
    if (!expected_sha256 || expected_size != 64) return OSTF_PACKAGE_C_INVALID_ARGUMENT;
    const std::string_view expected(expected_sha256, 64);
    if (expected.find_first_not_of("0123456789abcdef") != std::string_view::npos)
        return OSTF_PACKAGE_C_INVALID_ARGUMENT;
    return preflight(archive, archive_size, assets, asset_count, limits,
                     report, report_capacity, report_size, true, expected);
}
