#include "ostf/ostfp_manifest_json.hpp"
#include "ostf/ostfp_deflate_zlib.hpp"
#include "ostf/ostfp_unicode15.hpp"

#include <cassert>
#include <fstream>
#include <iostream>
#include <iterator>

namespace {
void checkFrameVectors(const char* path) {
    std::ifstream vectors(path);
    assert(vectors);
    std::size_t count = 0;
    std::uint32_t ppq, rate;
    std::uint64_t start, end, numerator, denominator;
    ostf::OstfTempoOverview a{}, b{}, c{};
    while (vectors >> ppq >> rate >> start >> end >> a.atTick >> a.bpm >> b.atTick >> b.bpm >>
        c.atTick >> c.bpm >> numerator >> denominator) {
        ostf::OstfScoreOverview score{"6.0.0", "", ppq, {}};
        score.timeline.tempos = {a, b, c};
        const auto actual = ostf::ostfElapsedSampleFrames(score, start, end, rate);
        assert(actual.numerator == numerator && actual.denominator == denominator);
        ++count;
    }
    assert(vectors.eof() && count == 112);
}

void checkUnicodeFixture(const std::string& directory, const std::string& name, bool valid) {
    std::ifstream file(directory + "/ostfp-unicode-" + name + ".ostfp", std::ios::binary);
    assert(file);
    const ostf::ByteSequence::Bytes bytes(std::istreambuf_iterator<char>{file}, {});
    try {
        const auto archive = ostf::inspectOstfpZip(bytes, 65536, 16, 65536, {}, ostf::ostfpUnicode15PathKey);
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
    const auto view = ostf::prepareOstfpReadOnlyScore(archive, 65536, 2'000'000);
    assert(view.family == ostf::OstfpVersionFamily::baseline54);
    const auto overview = ostf::inspectOstfScoreOverview(view.score);
    assert(overview.version == "5.4.0" && !overview.title.empty());
    const bool chorus = name == "03-musical-expression" || name == "10-generative-portable-project" ||
        name == "12-generation-candidate";
    assert(overview.ppq == (chorus ? 960U : 480U) && overview.tracks.size() == (chorus ? 1U : 0U));
    if (name == "03-musical-expression") {
        const auto& track = overview.tracks.front();
        assert(track.clipCount == 2 && track.clips.size() == 2);
        assert(track.clips[0].id == "lite.clip.1" && track.clips[0].startTick == 0 &&
            track.clips[0].durationTicks == 30720 && track.clips[0].noteCount == 3 && track.clips[0].enabled);
        assert(track.clips[1].id == "lite.clip.2" && track.clips[1].startTick == 30720 &&
            track.clips[1].durationTicks == 30720 && track.clips[1].noteCount == 2);
    }
    assert(view.score.copyBytes() == archive.readMember(manifest.score.path, 2'000'000).copyBytes());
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
    if (argc < 4 || argc > 6) return 2;
    if (argc == 6) checkFrameVectors(argv[5]);
    const std::string timelinePrefix =
        R"({"format":"OSTF","version":"6.0.0","song":{"title":"x","key":{"state":"tonal","tonic":{"step":"F","alter":1},"mode":"custom-mode"}},"ppq":480,)"
        R"("timeline":{"sections":[{"id":"intro","name":"Intro","start":0,"duration":960}],"tempoChanges":[{"at":0,"bpm":89.5},{"at":960,"bpm":120}],)"
        R"("meterChanges":[{"at":0,"numerator":7,"denominator":8,"beatGroups":[2,2,3]}],"barOrigin":120,"keyChanges":[{"id":"key1","at":960,"key":{"state":"atonal"}}]},)";
    const std::string invalidClip = timelinePrefix + R"("soundSlots":[],"tracks":[{"id":"t","name":"t","clips":[{"id":"clip","start":0,"duration":0,"notes":[]}]}]})";
    try {
        ostf::inspectOstfScoreOverview(ostf::ByteSequence::capture(
            {invalidClip.begin(), invalidClip.end()}, invalidClip.size()));
        assert(false && "Expected a positive duration diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_STRUCTURE");
    }
    std::string slotted = timelinePrefix + R"("soundSlots":[{"id":"kick"}],"tracks":[{"id":"t","name":"t","clips":[{"id":"clip","start":120,"duration":480,"notes":[{"id":"note","start":-12,"duration":1,"soundSlotId":"kick"}]}]}]})";
    const auto readOverview = [](const std::string& json) {
        return ostf::inspectOstfScoreOverview(ostf::ByteSequence::capture({json.begin(), json.end()}, json.size()));
    };
    const auto slottedOverview = readOverview(slotted);
    const auto& timeline = slottedOverview.timeline;
    auto displayClock = slottedOverview;
    displayClock.timeline.tempos = {{0, 120}, {480, 60}, {960, 240}};
    assert(ostf::ostfElapsedScoreSeconds(displayClock, 0, 1440) == 1.75);
    assert(ostf::ostfElapsedScoreSeconds(displayClock, 240, 720) == 0.75);
    assert(ostf::ostfElapsedScoreSeconds(displayClock, 480, 960) == 1.0);
    assert(ostf::ostfElapsedScoreSeconds(displayClock, 960, 960) == 0.0);
    const auto mixedFrames = ostf::ostfElapsedSampleFrames(displayClock, 0, 1440, 48000);
    assert(mixedFrames.numerator == 84000 && mixedFrames.denominator == 1);
    auto sampleClock = displayClock;
    sampleClock.timeline.tempos = {{0, 128}};
    const auto exact = ostf::ostfElapsedSampleFrames(sampleClock, 0, 1, 44100);
    assert(exact.numerator == 11025 && exact.denominator == 256);
    sampleClock.timeline.tempos.front().bpm = 89.5;
    const auto fractionalBpm = ostf::ostfElapsedSampleFrames(sampleClock, 0, 1, 44100);
    assert(fractionalBpm.numerator == 11025 && fractionalBpm.denominator == 179);
    sampleClock.timeline.tempos.front().bpm = 1e-100;
    try {
        ostf::ostfElapsedSampleFrames(sampleClock, 0, 1, 44100);
        assert(false && "Expected a bounded fraction diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.RESOURCE_LIMIT");
    }
    displayClock.timeline.tempos.front().atTick = 120;
    try {
        ostf::ostfElapsedScoreSeconds(displayClock, 0, 480);
        assert(false && "Expected a missing initial tempo diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.UNRESOLVED_RESOURCE");
    }
    displayClock.timeline.tempos[1].atTick = 120;
    try {
        ostf::ostfElapsedScoreSeconds(displayClock, 120, 480);
        assert(false && "Expected a duplicate tempo position diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_STRUCTURE");
    }
    assert(timeline.tempos.size() == 2 && timeline.tempos[0].bpm == 89.5 && timeline.tempos[1].atTick == 960);
    assert(timeline.meters.size() == 1 && timeline.meters.front().numerator == 7 &&
        timeline.meters.front().denominator == 8 && timeline.meters.front().beatGroups.back() == 3);
    assert(timeline.barOriginTick == 120 && !timeline.durationTicks);
    assert(timeline.sections.size() == 1 && timeline.sections[0].id == "intro" && timeline.sections[0].durationTicks == 960);
    assert(timeline.initialKey && timeline.initialKey->tonic->step == 'F' &&
        timeline.initialKey->tonic->alter == 1 && timeline.initialKey->mode == "custom-mode");
    assert(timeline.keyChanges.size() == 1 && timeline.keyChanges[0].atTick == 960 && timeline.keyChanges[0].key.state == "atonal");
    auto invalidKeyTick = slotted;
    const std::string tickMarker = "\"at\":960,\"key\"";
    invalidKeyTick.replace(invalidKeyTick.find(tickMarker), tickMarker.size(), "\"at\":0,\"key\"");
    try {
        readOverview(invalidKeyTick);
        assert(false && "Expected a tick-zero key change diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_STRUCTURE");
    }
    auto invalidMeter = slotted;
    invalidMeter.replace(invalidMeter.find("[2,2,3]"), 7, "[2,2,2]");
    try {
        readOverview(invalidMeter);
        assert(false && "Expected a beat group total diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_STRUCTURE");
    }
    const auto& note = slottedOverview.tracks.front().clips.front().notes.front();
    assert(note.relativeStartTick == -12 && note.startTick == 108 && note.soundSlotId == "kick" && !note.pitch && !note.velocity);
    slotted.replace(slotted.rfind("kick"), 4, "missing");
    try {
        readOverview(slotted);
        assert(false && "Expected an unresolved Sound Slot diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.UNRESOLVED_RESOURCE");
    }
    if (argc >= 5) {
        const auto studio = std::string(argv[4]);
        const auto legacy11 = ostf::identifyOstfpDeclaredVersions(openArchive(studio + "/blue-hour-waltz.ostfp"), 65536);
        assert(legacy11.packageVersion == "1.1.0" && legacy11.scoreVersion == "5.1.0");
        const auto legacy12 = ostf::identifyOstfpDeclaredVersions(openArchive(studio + "/four-notes-pitch-study.ostfp"), 65536);
        assert(legacy12.packageVersion == "1.2.0" && legacy12.scoreVersion == "5.2.0");
        assert(ostf::classifyOstfpVersions(legacy11.packageVersion, legacy11.scoreVersion) == ostf::OstfpVersionFamily::unsupported);
    }
    assert(ostf::ostfpUnicode15PathKey(u8"\uac01") == u8"\uac01");
    assert(ostf::ostfpUnicode15PathKey(u8"\u00c5") == u8"\u00e5");
    try {
        ostf::ostfpUnicode15PathKey(u8"a\u0300\U00011f41");
        assert(false && "Expected a Unicode 15 canonical order diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_PACKAGE_HEADER");
    }
    checkUnicodeFixture(argv[2], "japanese", true);
    checkUnicodeFixture(argv[2], "fold-collision", false);
    const std::uint8_t emptyDeflate[] = {0x03, 0x00, 0x00};
    std::uint8_t output{};
    assert(ostf::inflateOstfpWithZlib(emptyDeflate, 2, nullptr, 0));
    assert(!ostf::inflateOstfpWithZlib(emptyDeflate, 3, nullptr, 0));
    assert(!ostf::inflateOstfpWithZlib(emptyDeflate, 1, nullptr, 0));
    assert(!ostf::inflateOstfpWithZlib(emptyDeflate, 2, &output, 1));
    checkScoreFixture(argv[2], "valid", true);
    const auto wrongVersion = openArchive(std::string(argv[2]) + "/ostfp-score-binding-wrong-score-version.ostfp");
    const auto verifiedBytes = ostf::verifyOstfpManifestMembers(wrongVersion, ostf::decodeOstfpManifestJson, 65536, 65536);
    assert(ostf::identifyOstfScoreVersion(verifiedBytes) == "5.4.0");
    assert(ostf::identifyOstfpDeclaredVersions(wrongVersion, 65536).scoreVersion == "6.0.0");
    try {
        ostf::prepareOstfpReadOnlyScore(wrongVersion, 65536, 65536);
        assert(false && "Expected a mismatched Score version diagnostic");
    } catch (const ostf::ByteError& error) {
        assert(std::string_view(error.code()) == "SDK.INVALID_MANIFEST");
    }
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
    const auto versions = ostf::identifyOstfpDeclaredVersions(archive, 65536);
    assert(versions.packageVersion == "2.0.0" && versions.scoreVersion == "6.0.0");
    const auto view = ostf::prepareOstfpReadOnlyScore(archive, 65536, 2'000'000);
    assert(view.family == ostf::OstfpVersionFamily::candidate60);
    const auto overview = ostf::inspectOstfScoreOverview(view.score);
    assert(overview.version == "6.0.0" && overview.title == "Portable DSP processing-plan fixture" &&
        overview.ppq == 480 && overview.tracks.empty());
    assert(ostf::classifyOstfpVersions("1.4.0", "6.0.0") == ostf::OstfpVersionFamily::unsupported);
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
