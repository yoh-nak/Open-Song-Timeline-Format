#include "ostfp_manifest_verification.hpp"

#include <unordered_map>

namespace ostf {

OstfpVersionFamily classifyOstfpVersions(std::string_view packageVersion, std::string_view scoreVersion) noexcept {
    if (packageVersion == "1.4.0" && scoreVersion == "5.4.0") return OstfpVersionFamily::baseline54;
    if (packageVersion == "2.0.0" && scoreVersion == "6.0.0") return OstfpVersionFamily::candidate60;
    return OstfpVersionFamily::unsupported;
}

ByteSequence verifyOstfpManifestMembers(const OstfpStoredZipInspection& archive,
    const DecodeOstfpManifest& decode, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes) {
    return detail::verifyManifestMembers(archive, decode, maxManifestBytes, maxMemberBytes, nullptr);
}

ByteSequence detail::verifyManifestMembers(const OstfpStoredZipInspection& archive,
    const DecodeOstfpManifest& decode, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes,
    std::optional<MemberVerificationFailure>* failure) {
    const auto manifest = decode(archive.readMember("manifest.json", maxManifestBytes));
    if (manifest.packageFormat != "OSTFP" || manifest.scoreFormat != "OSTF" ||
        classifyOstfpVersions(manifest.packageVersion, manifest.scoreVersion) == OstfpVersionFamily::unsupported) {
        throw ByteError("SDK.UNSUPPORTED_FORMAT");
    }

    std::unordered_map<std::string_view, const OstfpStoredMember*> remaining;
    for (const auto& member : archive.members) {
        if (member.path != "mimetype" && member.path != "manifest.json") {
            remaining.emplace(member.path, &member);
        }
    }

    const auto reject = [&](const std::string& path, const char* cause) {
        if (failure) failure->emplace(MemberVerificationFailure{path, cause, std::nullopt});
        throw ByteError("SDK.INVALID_MANIFEST");
    };
    const auto verify = [&](const OstfpMemberDeclaration& declaration, bool requiresLength) {
        const auto entry = remaining.find(declaration.path);
        if (entry == remaining.end())
            reject(declaration.path, "Expected a uniquely declared ZIP member.");
        if (requiresLength && !declaration.byteLength)
            reject(declaration.path, "Member byte length is required.");
        if (declaration.byteLength && *declaration.byteLength != entry->second->byteLength)
            reject(declaration.path, "Member byte length mismatch.");
        if (declaration.sha256.size() != 64 ||
            declaration.sha256.find_first_not_of("0123456789abcdef") != std::string::npos)
            reject(declaration.path, "Expected a lowercase SHA-256 digest.");
        const auto& member = *entry->second;
        auto bytes = member.inflated
            ? member.inflated->snapshotRange(0, member.byteLength, maxMemberBytes)
            : archive.original.snapshotRange(member.dataOffset, member.byteLength, maxMemberBytes);
        if (bytes.identify().sha256 != declaration.sha256) reject(member.path, "Member SHA-256 mismatch.");
        remaining.erase(entry);
        return bytes;
    };

    auto score = verify(manifest.score, false);
    try {
        for (const auto& member : manifest.documents) verify(member, false);
        for (const auto& member : manifest.assets) verify(member, true);
        for (const auto& member : manifest.history) verify(member, true);
        if (!remaining.empty()) {
            for (const auto& member : archive.members) {
                if (remaining.count(member.path)) reject(member.path, "ZIP member is not declared in the Manifest.");
            }
        }
    } catch (const ByteError&) {
        if (failure && *failure) (*failure)->verifiedScore.emplace(std::move(score));
        throw;
    }
    return score;
}

} // namespace ostf
