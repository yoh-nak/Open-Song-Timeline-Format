#include "ostf/ostfp_manifest_json.hpp"

#include <jsoncons/json.hpp>
#include <unordered_set>

namespace ostf {
namespace {
using Json = jsoncons::json;

[[noreturn]] void invalid() { throw ByteError("SDK.INVALID_MANIFEST"); }

const Json& required(const Json& object, const char* name) {
    if (!object.is_object() || !object.contains(name)) invalid();
    return object.at(name);
}

std::string text(const Json& object, const char* name) {
    const auto& value = required(object, name);
    if (!value.is_string()) invalid();
    return value.as<std::string>();
}

OstfpMemberDeclaration member(const Json& object, const char* sizeField) {
    OstfpMemberDeclaration result{text(object, "path"), text(object, "sha256"), std::nullopt};
    if (sizeField) {
        const auto& length = required(object, sizeField);
        if (!length.is_uint64() || length.as<std::uint64_t>() > 9'007'199'254'740'991ULL) invalid();
        result.byteLength = length.as<std::uint64_t>();
    }
    return result;
}

std::vector<OstfpMemberDeclaration> members(const Json& manifest, const char* field, const char* sizeField,
                                           bool optional = false, bool withAssetIds = false) {
    if (optional && !manifest.contains(field)) return {};
    const auto& entries = required(manifest, field);
    if (!entries.is_array()) invalid();
    std::vector<OstfpMemberDeclaration> result;
    result.reserve(entries.size());
    std::unordered_set<std::string> ids;
    for (const auto& row : entries.array_range()) {
        auto declaration = member(row, sizeField);
        if (withAssetIds) {
            declaration.assetId = text(row, "id");
            if (declaration.assetId.empty() || !ids.insert(declaration.assetId).second) invalid();
        }
        result.push_back(std::move(declaration));
    }
    return result;
}

void rejectDuplicateKeys(const std::string& source, const jsoncons::json_options& options) {
    using Event = jsoncons::staj_event_type;
    std::vector<std::unordered_set<std::string>> objects;
    for (jsoncons::json_string_cursor cursor(source, options); !cursor.done(); cursor.next()) {
        const auto& event = cursor.current();
        switch (event.event_type()) {
        case Event::begin_object:
            objects.emplace_back();
            break;
        case Event::end_object:
            objects.pop_back();
            break;
        case Event::key:
            if (!objects.back().insert(event.get<std::string>()).second) invalid();
            break;
        default:
            break;
        }
    }
}
}

OstfpManifestProjection decodeOstfpManifestJson(const ByteSequence& manifest) {
    const auto bytes = manifest.copyBytes();
    const std::string source(bytes.begin(), bytes.end());
    const auto options = jsoncons::json_options{}.allow_comments(false).max_nesting_depth(64);
    try {
        rejectDuplicateKeys(source, options);
        const auto root = Json::parse(source, options);
        const auto& score = required(root, "score");
        return {text(root, "packageFormat"), text(root, "packageVersion"), text(score, "format"),
                text(score, "version"), member(score, nullptr), members(root, "documents", nullptr),
                members(root, "assets", "sizeBytes", false, true), members(root, "history", "byteLength", true)};
    } catch (const jsoncons::ser_error& error) {
        if (error.code() == jsoncons::json_errc::max_nesting_depth_exceeded) throw ByteError("SDK.RESOURCE_LIMIT");
        invalid();
    }
}

ByteSequence readOstfpEmbeddedAsset(const OstfpStoredZipInspection& archive, std::string_view assetId,
    std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes) {
    std::optional<std::string> path;
    verifyOstfpManifestMembers(archive, [&](const ByteSequence& bytes) {
        auto manifest = decodeOstfpManifestJson(bytes);
        for (const auto& asset : manifest.assets) {
            if (asset.assetId == assetId) path = asset.path;
        }
        return manifest;
    }, maxManifestBytes, maxMemberBytes);
    if (!path) throw ByteError("SDK.ASSET_NOT_FOUND");
    return archive.readMember(*path, maxMemberBytes);
}

} // namespace ostf
