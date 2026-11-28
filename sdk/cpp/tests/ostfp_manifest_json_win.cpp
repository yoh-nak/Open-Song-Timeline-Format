#include "ostf/ostfp_manifest_json.hpp"
#include "ostf/ostfp_deflate_zlib.hpp"

#include <cassert>
#include <fstream>
#include <iostream>
#include <iterator>

namespace {
void checkUnicodeFixture(const std::string& directory, const std::string& name, bool valid) {
    std::ifstream file(directory + "/ostfp-unicode-" + name + ".ostfp", std::ios::binary);
    assert(file);
    const ostf::ByteSequence::Bytes bytes(std::istreambuf_iterator<char>{file}, {});
    // Policy limited to the exact Unicode paths used by these fixtures.
    const auto key = [](std::string_view path) {
        if (path == u8"assets/\u97f3\u58f0.txt") return std::string(path);
        if (path == u8"assets/Stra\u00dfe.txt") return std::string("assets/strasse.txt");
        std::string result(path);
        for (auto& byte : result) {
            if (static_cast<unsigned char>(byte) >= 0x80) throw ostf::ByteError("SDK.UNSUPPORTED_FORMAT");
            if (byte >= 'A' && byte <= 'Z') byte += 'a' - 'A';
        }
        return result;
    };
    try {
        const auto archive = ostf::inspectOstfpZip(bytes, 65536, 16, 65536, {}, key);
        const auto asset = ostf::readOstfpEmbeddedAsset(archive, "asset-0", 65536, 65536);
        assert(valid && archive.members.back().path == u8"assets/\u97f3\u58f0.txt");
        assert(asset.copyBytes() == archive.readMember(u8"assets/\u97f3\u58f0.txt", 65536).copyBytes());
    } catch (const ostf::ByteError& error) {
        if (valid) std::cerr << name << " " << error.code() << '\n';
        assert(!valid && std::string_view(error.code()) == "SDK.INVALID_PACKAGE_HEADER");
    }
}

ostf::OstfpStoredZipInspection openArchive(const std::string& path) {
    std::ifstream file(path, std::ios::binary);
    assert(file);
    const ostf::ByteSequence::Bytes bytes(std::istreambuf_iterator<char>{file}, {});
    return ostf::inspectOstfpZip(bytes, 2'000'000, 100, 2'000'000, ostf::inflateOstfpWithZlib);
}

void checkScoreFixture(const std::string& directory, std::string_view name, bool valid) {
    const auto archive = openArchive(directory + "/ostfp-score-binding-" + std::string(name) + ".ostfp");
    const auto direct = ostf::readOstfpEmbeddedAsset(archive, "asset", 65536, 65536);
    try {
        const auto resolved = ostf::readOstfpDeclaredResource(archive, "score.ostf", "coreResource", "sample", 65536, 65536);
        assert(valid && resolved.copyBytes() == direct.copyBytes());
    } catch (const ostf::ByteError& error) {
        assert(!valid && std::string_view(error.code()) == "SDK.INVALID_MANIFEST");
    }
}

void checkCompanionFixture(const std::string& directory, const std::string& role) {
    const auto archive = openArchive(directory + "/ostfp-binding-" + role + ".ostfp");
    const auto checked = ostf::readOstfpDeclaredResource(archive, role + ".json",
        role + "Resource", "sample", 65536, 65536);
    assert(checked.copyBytes() == ostf::readOstfpEmbeddedAsset(archive, "asset", 65536, 65536).copyBytes());
}

void checkDependencies(const std::string& directory, const std::string& variant, bool valid) {
    const auto archive = openArchive(directory + "/ostfp-binding-reproducibility-" + variant + ".ostfp");
    try {
        const auto checked = ostf::readOstfpDeclaredResource(archive, "reproducibility.json",
            "reproducibilityResource", "sample", 65536, 65536);
        assert(valid && checked.copyBytes() == ostf::readOstfpEmbeddedAsset(archive, "asset", 65536, 65536).copyBytes());
    } catch (const ostf::ByteError& error) {
        assert(!valid && std::string_view(error.code()) == "SDK.INVALID_MANIFEST");
    }
}

void checkBaselineFixture(const std::string& directory, std::string_view name, std::size_t count) {
    std::ifstream file(directory + "/" + std::string(name) + ".ostfp", std::ios::binary);
    assert(file);
    const ostf::ByteSequence::Bytes bytes(std::istreambuf_iterator<char>{file}, {});
    const auto archive = ostf::inspectOstfpZip32(bytes, 2'000'000, 100, 2'000'000, ostf::inflateOstfpWithZlib);
    assert(archive.original.copyBytes() == bytes);
    const auto manifest = ostf::decodeOstfpManifestJson(archive.readMember("manifest.json", 65536));
    assert(manifest.packageVersion == "1.4.0" && manifest.scoreVersion == "5.4.0");
    assert(manifest.bindings.size() == count);
    ostf::verifyOstfpManifestMembers(archive, ostf::decodeOstfpManifestJson, 65536, 2'000'000);
    for (const auto& binding : manifest.bindings) {
        try {
            const auto checked = ostf::readOstfpDeclaredResource(archive, binding.documentPath,
                binding.resourceKind, binding.resourceId, 65536, 2'000'000);
            const auto direct = ostf::readOstfpEmbeddedAsset(archive, binding.assetId, 65536, 2'000'000);
            assert(checked.copyBytes() == direct.copyBytes());
        } catch (const ostf::ByteError& error) {
            std::cerr << name << " " << binding.documentPath << " " << binding.resourceId << " " << error.code() << '\n';
            throw;
        }
    }
}

void expectRejected(std::string_view text, std::string_view code = "SDK.INVALID_MANIFEST") {
    try {
        const ostf::ByteSequence::Bytes input(text.begin(), text.end());
        ostf::decodeOstfpManifestJson(ostf::ByteSequence::capture(input, input.size()));
    } catch (const ostf::ByteError& error) {
        assert(error.code() == code);
        return;
    }
    assert(false && "Expected a Manifest decode diagnostic");
}
}

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    checkUnicodeFixture(argv[2], "japanese", true);
    checkUnicodeFixture(argv[2], "fold-collision", false);
    const std::uint8_t emptyDeflate[] = {0x03, 0x00, 0x00};
    std::uint8_t output{};
    assert(ostf::inflateOstfpWithZlib(emptyDeflate, 2, nullptr, 0));
    assert(!ostf::inflateOstfpWithZlib(emptyDeflate, 3, nullptr, 0));
    assert(!ostf::inflateOstfpWithZlib(emptyDeflate, 1, nullptr, 0));
    assert(!ostf::inflateOstfpWithZlib(emptyDeflate, 2, &output, 1));
    checkScoreFixture(argv[2], "valid", true);
    checkScoreFixture(argv[2], "descriptor-signed", true);
    checkScoreFixture(argv[2], "descriptor-unsigned", true);
    checkScoreFixture(argv[2], "descriptor-deflate", true);
    checkScoreFixture(argv[2], "zip64", true);
    checkScoreFixture(argv[2], "zip64-descriptor-signed", true);
    checkScoreFixture(argv[2], "zip64-descriptor-unsigned", true);
    try {
        openArchive(std::string(argv[2]) + "/ostfp-zip64-invalid-locator.ostfp");
        assert(false && "Expected a ZIP64 locator diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_PACKAGE_HEADER");
    }
    try {
        openArchive(std::string(argv[2]) + "/ostfp-zip64-descriptor-invalid-size.ostfp");
        assert(false && "Expected a ZIP64 descriptor size diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_PACKAGE_HEADER");
    }
    try {
        openArchive(std::string(argv[2]) + "/ostfp-descriptor-wrong-size.ostfp");
        assert(false && "Expected a descriptor size diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_PACKAGE_HEADER");
    }
    checkScoreFixture(argv[2], "wrong-digest", false);
    checkScoreFixture(argv[2], "missing", false);
    checkScoreFixture(argv[2], "duplicate", false);
    checkScoreFixture(argv[2], "wrong-kind", false);
    checkScoreFixture(argv[2], "missing-uri", false);
    checkCompanionFixture(argv[2], "expression");
    checkCompanionFixture(argv[2], "generation");
    checkCompanionFixture(argv[2], "reproducibility");
    checkDependencies(argv[2], "chain", true);
    checkDependencies(argv[2], "missing", false);
    checkDependencies(argv[2], "duplicate", false);
    checkDependencies(argv[2], "cycle", false);
    checkBaselineFixture(argv[3], "03-musical-expression", 0);
    checkBaselineFixture(argv[3], "04-portable-dsp", 2);
    checkBaselineFixture(argv[3], "05-dsp-fallback", 2);
    checkBaselineFixture(argv[3], "09-reproducibility", 2);
    checkBaselineFixture(argv[3], "10-generative-portable-project", 4);
    checkBaselineFixture(argv[3], "12-generation-candidate", 5);
    const auto archive = openArchive(argv[1]);
    const auto score = ostf::verifyOstfpManifestMembers(archive, ostf::decodeOstfpManifestJson, 65536, 2'000'000);
    const auto manifest = ostf::decodeOstfpManifestJson(archive.readMember("manifest.json", 65536));
    assert(score.identify().sha256 == manifest.score.sha256);
    assert(manifest.packageVersion == "2.0.0" && manifest.scoreVersion == "6.0.0");
    assert(!manifest.assets.empty() && !manifest.history.empty());
    assert(!manifest.bindings.empty());
    for (const auto& binding : manifest.bindings) {
        const auto resolved = ostf::readOstfpBoundResource(archive, binding.documentPath,
            binding.resourceKind, binding.resourceId, 65536, 2'000'000);
        const auto direct = ostf::readOstfpEmbeddedAsset(archive, binding.assetId, 65536, 2'000'000);
        assert(resolved.copyBytes() == direct.copyBytes());
        const auto checked = ostf::readOstfpDeclaredResource(archive, binding.documentPath,
            binding.resourceKind, binding.resourceId, 65536, 2'000'000);
        assert(checked.copyBytes() == direct.copyBytes());
    }
    for (const auto& asset : manifest.assets) {
        const auto resolved = ostf::readOstfpEmbeddedAsset(archive, asset.assetId, 65536, 2'000'000);
        assert(resolved.identify().sha256 == asset.sha256);
    }
    try {
        ostf::readOstfpEmbeddedAsset(archive, "", 65536, 2'000'000);
        assert(false && "Expected an asset lookup diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.ASSET_NOT_FOUND");
    }
    const std::string prefix = R"({"packageFormat":"OSTFP","packageVersion":"2.0.0","score":{"path":"score.ostf","sha256":"x","format":"OSTF","version":"6.0.0"},"documents":[],"assets":)";
    const std::string valid = prefix + R"([],"bindings":[]})";
    expectRejected(prefix +
        R"([{"id":"same","path":"a","sha256":"x","sizeBytes":1},{"id":"same","path":"b","sha256":"y","sizeBytes":1}],"bindings":[]})");
    const std::string binding = R"({"documentPath":"score.ostf","resourceKind":"coreResource","resourceId":"sample","assetId":"a"})";
    expectRejected(prefix + R"([],"bindings":[)" + binding + "]}");
    expectRejected(prefix + R"([{"id":"a","path":"a","sha256":"x","sizeBytes":1}],"bindings":[)" +
        binding + "," + binding + "]}");
    expectRejected(valid + " {}");
    expectRejected("/* comment */" + valid);
    expectRejected(valid.substr(0, valid.size() - 1) + R"(,"\u0061ssets":[]})");
    expectRejected(valid.substr(0, valid.size() - 1) + R"(,"extra":{"id":1,"id":2}})");
    expectRejected(valid.substr(0, valid.size() - 1) + ",\"other\":\"" + char(0xff) + "\"}");
    expectRejected(std::string(70, '[') + "0" + std::string(70, ']'), "SDK.RESOURCE_LIMIT");
}
