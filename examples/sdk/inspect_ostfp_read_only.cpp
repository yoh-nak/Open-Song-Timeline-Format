#include "ostf/ostfp_read_only.hpp"
#include "ostf/ostfp_deflate_zlib.hpp"
#include "ostf/ostfp_unicode15.hpp"

#include <jsoncons/json.hpp>
#include <charconv>
#include <fstream>
#include <iostream>

namespace {
constexpr std::uint64_t archiveLimit = 64 * 1024 * 1024;
constexpr std::uint64_t expandedLimit = 128 * 1024 * 1024;
constexpr std::uint64_t manifestLimit = 1024 * 1024;
constexpr std::uint64_t memberLimit = 64 * 1024 * 1024;

ostf::ByteSequence::Bytes readArchive(const char* path, std::uint64_t limit = archiveLimit) {
    std::ifstream file(path, std::ios::binary | std::ios::ate);
    const std::streamoff length = file.tellg();
    if (length < 0) throw ostf::ByteError("SDK.INPUT_READ_FAILED");
    if (static_cast<std::uint64_t>(length) > limit) throw ostf::ByteError("SDK.RESOURCE_LIMIT");
    ostf::ByteSequence::Bytes bytes(static_cast<std::size_t>(length));
    file.seekg(0);
    if (length && !file.read(reinterpret_cast<char*>(bytes.data()), length))
        throw ostf::ByteError("SDK.INPUT_READ_FAILED");
    return bytes;
}

int inspectExternalAssets(int argc, char** argv) {
    using Json = jsoncons::json;
    const auto archive = ostf::inspectOstfpZip(readArchive(argv[1]), archiveLimit, 1024, expandedLimit,
        ostf::inflateOstfpWithZlib, ostf::ostfpUnicode15PathKey);
    std::vector<ostf::OstfpSuppliedExternalAsset> supplied;
    auto remaining = memberLimit;
    for (int i = 3; i < argc; i += 2) {
        auto bytes = ostf::ByteSequence::capture(readArchive(argv[i + 1], remaining), remaining);
        remaining -= bytes.byteLength();
        supplied.push_back({argv[i], std::move(bytes)});
    }
    const auto report = ostf::preflightOstfpExternalAssets(archive, supplied, manifestLimit, memberLimit, memberLimit);
    Json result(jsoncons::json_object_arg), identity(jsoncons::json_object_arg), findings(jsoncons::json_array_arg);
    identity["sha256"] = report.originalIdentity.sha256;
    identity["byteLength"] = report.originalIdentity.byteLength;
    result["originalIdentity"] = std::move(identity);
    for (const auto& finding : report.findings) {
        Json row(jsoncons::json_object_arg);
        row["code"] = finding.code;
        row["targetId"] = finding.targetId;
        row["pointer"] = finding.pointer;
        row["cause"] = finding.cause;
        findings.push_back(std::move(row));
    }
    result["findings"] = std::move(findings);
    Json unresolved(jsoncons::json_array_arg);
    for (const auto& id : report.unresolvedOptionalAssetIds) unresolved.push_back(id);
    result["unresolvedOptionalAssetIds"] = std::move(unresolved);
    std::cout << result << '\n';
    return report.findings.empty() ? 0 : 1;
}

jsoncons::json planJson(const ostf::OstfPerformancePlanOverview& plan) {
    using Json = jsoncons::json;
    Json row(jsoncons::json_object_arg), visits(jsoncons::json_array_arg);
    row["id"] = plan.id;
    row["defaultRealization"] = plan.defaultRealization;
    for (const auto& visit : plan.visits) {
        Json visitRow(jsoncons::json_object_arg), segments(jsoncons::json_array_arg);
        visitRow["id"] = visit.id;
        for (const auto& segment : visit.segments) {
            Json item(jsoncons::json_object_arg);
            item["sourceStartTick"] = segment.sourceStartTick;
            item["performanceStartTick"] = segment.performanceStartTick;
            item["durationTicks"] = segment.durationTicks;
            segments.push_back(std::move(item));
        }
        visitRow["segments"] = std::move(segments);
        Json parts(jsoncons::json_array_arg);
        for (const auto& part : visit.parts) {
            Json item(jsoncons::json_object_arg);
            item["trackId"] = part.trackId;
            item["realization"] = part.realization;
            if (part.role) item["role"] = *part.role;
            if (part.replacesDirectionIds) {
                Json ids(jsoncons::json_array_arg);
                for (const auto& id : *part.replacesDirectionIds) ids.push_back(id);
                item["replacesDirectionIds"] = std::move(ids);
            }
            parts.push_back(std::move(item));
        }
        visitRow["parts"] = std::move(parts);
        visits.push_back(std::move(visitRow));
    }
    row["visits"] = std::move(visits);
    return row;
}

jsoncons::json inspect(const char* path, std::optional<std::uint64_t> keyTick) {
    using Json = jsoncons::json;
    const auto inspection = ostf::inspectOstfpReadOnly(readArchive(path),
        {archiveLimit, 1024, expandedLimit, manifestLimit, memberLimit});
    Json result(jsoncons::json_object_arg);
    result["packageVersion"] = inspection.versions.packageVersion;
    result["scoreVersion"] = inspection.versions.scoreVersion;
    if (!inspection.overview) {
        result["status"] = "requires-host-reader";
        return result;
    }
    const auto& overview = *inspection.overview;
    result["status"] = "read-only-overview";
    result["title"] = overview.title;
    result["ppq"] = overview.ppq;
    if (keyTick) {
        const auto scale = ostf::ostfEffectiveKeyScale(overview, *keyTick);
        if (scale) {
            Json effective(jsoncons::json_object_arg), tonic(jsoncons::json_object_arg);
            tonic["step"] = std::string(1, scale->tonic.step);
            tonic["alter"] = static_cast<int>(scale->tonic.alter);
            effective["tonic"] = std::move(tonic);
            Json intervals(jsoncons::json_array_arg);
            for (const auto interval : scale->intervals) intervals.push_back(static_cast<unsigned>(interval));
            effective["intervals"] = std::move(intervals);
            result["effectiveKeyScale"] = std::move(effective);
        } else result["effectiveKeyScale"] = Json::null();
    }
    if (overview.primaryMelodyTrackId) result["primaryMelodyTrackId"] = *overview.primaryMelodyTrackId;
    if (overview.primaryLyricDocumentId) result["primaryLyricDocumentId"] = *overview.primaryLyricDocumentId;
    Json tracks(jsoncons::json_array_arg);
    for (const auto& track : overview.tracks) {
        Json row(jsoncons::json_object_arg);
        row["id"] = track.id;
        row["name"] = track.name;
        row["clipCount"] = track.clipCount;
        if (!track.directions.empty()) {
            Json directions(jsoncons::json_array_arg);
            for (const auto& direction : track.directions) {
                Json item(jsoncons::json_object_arg);
                item["id"] = direction.id;
                item["type"] = direction.type;
                if (direction.durationTicks) {
                    item["start"] = direction.startTick;
                    item["duration"] = *direction.durationTicks;
                } else item["at"] = direction.startTick;
                if (direction.label) item["label"] = *direction.label;
                if (direction.playingRole) {
                    Json parameters(jsoncons::json_object_arg);
                    parameters["role"] = *direction.playingRole;
                    item["parameters"] = std::move(parameters);
                }
                if (direction.pitchRange) {
                    Json parameters(jsoncons::json_object_arg);
                    parameters["lowPitch"] = static_cast<unsigned>(direction.pitchRange->lowPitch);
                    parameters["highPitch"] = static_cast<unsigned>(direction.pitchRange->highPitch);
                    parameters["constraint"] = direction.pitchRange->constraint;
                    item["parameters"] = std::move(parameters);
                }
                if (direction.improvisation) {
                    const auto& improvisation = *direction.improvisation;
                    Json parameters(jsoncons::json_object_arg), source(jsoncons::json_object_arg);
                    parameters["adherence"] = improvisation.adherence;
                    source["type"] = improvisation.sourceType;
                    if (!improvisation.scaleIds.empty()) {
                        Json ids(jsoncons::json_array_arg);
                        for (const auto& id : improvisation.scaleIds) ids.push_back(id);
                        source["scaleIds"] = std::move(ids);
                    }
                    if (improvisation.explicitTonic) {
                        Json scale(jsoncons::json_object_arg), tonic(jsoncons::json_object_arg);
                        tonic["step"] = std::string(1, improvisation.explicitTonic->step);
                        tonic["alter"] = static_cast<int>(improvisation.explicitTonic->alter);
                        scale["tonic"] = std::move(tonic);
                        Json intervals(jsoncons::json_array_arg);
                        for (const auto value : improvisation.explicitIntervals) intervals.push_back(static_cast<unsigned>(value));
                        scale["intervals"] = std::move(intervals);
                        if (improvisation.explicitLabel) scale["label"] = *improvisation.explicitLabel;
                        source["scale"] = std::move(scale);
                    }
                    parameters["pitchSource"] = std::move(source);
                    item["parameters"] = std::move(parameters);
                }
                if (direction.phrasing) {
                    const auto& phrasing = *direction.phrasing;
                    Json parameters(jsoncons::json_object_arg);
                    parameters["adherence"] = phrasing.adherence;
                    const auto addRange = [&parameters](const char* name, const auto& range) {
                        if (!range) return;
                        Json value(jsoncons::json_object_arg);
                        value["min"] = range->first;
                        value["max"] = range->second;
                        parameters[name] = std::move(value);
                    };
                    addRange("phraseLengthTicks", phrasing.phraseLengthTicks);
                    addRange("onsetGroupsPerQuarter", phrasing.onsetGroupsPerQuarter);
                    if (phrasing.development) parameters["development"] = *phrasing.development;
                    if (phrasing.contour) parameters["contour"] = *phrasing.contour;
                    if (phrasing.energyShape) parameters["energyShape"] = *phrasing.energyShape;
                    if (phrasing.motifRef) parameters["motifRef"] = *phrasing.motifRef;
                    item["parameters"] = std::move(parameters);
                }
                if (direction.vocalFreedom) {
                    const auto& freedom = *direction.vocalFreedom;
                    Json parameters(jsoncons::json_object_arg);
                    parameters["voiceId"] = freedom.voiceId;
                    parameters["textPolicy"] = freedom.textPolicy;
                    parameters["melodyPolicy"] = freedom.melodyPolicy;
                    parameters["adherence"] = freedom.adherence;
                    if (freedom.vocalizationKind) parameters["vocalizationKind"] = *freedom.vocalizationKind;
                    if (!freedom.candidatePhraseSets.empty()) {
                        Json sets(jsoncons::json_array_arg);
                        for (const auto& set : freedom.candidatePhraseSets) {
                            Json row(jsoncons::json_object_arg), ids(jsoncons::json_array_arg);
                            for (const auto& id : set) ids.push_back(id);
                            row["phraseIds"] = std::move(ids);
                            sets.push_back(std::move(row));
                        }
                        parameters["candidatePhraseSets"] = std::move(sets);
                    }
                    item["parameters"] = std::move(parameters);
                }
                if (direction.vendor) {
                    Json identity(jsoncons::json_object_arg);
                    identity["namespace"] = direction.vendor->namespaceId;
                    identity["name"] = direction.vendor->name;
                    if (direction.vendor->version) identity["version"] = *direction.vendor->version;
                    item["vendor"] = std::move(identity);
                }
                directions.push_back(std::move(item));
            }
            row["directions"] = std::move(directions);
        }
        tracks.push_back(std::move(row));
    }
    result["tracks"] = std::move(tracks);
    for (const auto* kind : {"chords", "scales"}) {
        const auto& spans = std::string_view(kind) == "chords" ? overview.chords : overview.scales;
        if (spans.empty()) continue;
        Json rows(jsoncons::json_array_arg);
        for (const auto& span : spans) {
            Json row(jsoncons::json_object_arg);
            row["id"] = span.id;
            row["start"] = span.startTick;
            row["duration"] = span.durationTicks;
            if (span.label) row["label"] = *span.label;
            const auto setPitch = [&row](const char* field, const std::optional<ostf::OstfSpelledPitchClass>& pitch) {
                if (!pitch) return;
                Json value(jsoncons::json_object_arg);
                value["step"] = std::string(1, pitch->step);
                value["alter"] = static_cast<int>(pitch->alter);
                row[field] = std::move(value);
            };
            setPitch("tonic", span.tonic);
            setPitch("root", span.root);
            setPitch("bass", span.bass);
            if (!span.intervals.empty()) {
                Json intervals(jsoncons::json_array_arg);
                for (const auto interval : span.intervals) intervals.push_back(static_cast<unsigned>(interval));
                row["intervals"] = std::move(intervals);
            }
            if (span.voicing) {
                Json voicing(jsoncons::json_object_arg);
                Json pitches(jsoncons::json_array_arg);
                for (const auto pitch : span.voicing->pitches) pitches.push_back(static_cast<unsigned>(pitch));
                voicing["pitches"] = std::move(pitches);
                if (span.voicing->velocities) {
                    Json velocities(jsoncons::json_array_arg);
                    for (const auto velocity : *span.voicing->velocities) {
                        if (velocity) velocities.push_back(static_cast<unsigned>(*velocity));
                        else velocities.push_back(Json::null());
                    }
                    voicing["velocities"] = std::move(velocities);
                }
                row["voicing"] = std::move(voicing);
            }
            if (!span.targets.empty()) {
                Json targets(jsoncons::json_array_arg);
                for (const auto& target : span.targets) {
                    Json targetRow(jsoncons::json_object_arg);
                    targetRow["type"] = target.type;
                    targetRow["id"] = target.id;
                    targets.push_back(std::move(targetRow));
                }
                row["targets"] = std::move(targets);
            }
            rows.push_back(std::move(row));
        }
        result[kind] = std::move(rows);
    }
    if (!overview.performancePlans.empty()) {
        Json plans(jsoncons::json_array_arg);
        for (const auto& plan : overview.performancePlans) {
            plans.push_back(planJson(plan));
        }
        result["performancePlans"] = std::move(plans);
    }
    if (overview.songScale) {
        const auto& scale = *overview.songScale;
        Json row(jsoncons::json_object_arg), tonic(jsoncons::json_object_arg);
        tonic["step"] = std::string(1, scale.tonic.step);
        tonic["alter"] = static_cast<int>(scale.tonic.alter);
        row["id"] = scale.id;
        row["tonic"] = std::move(tonic);
        if (scale.label) row["label"] = *scale.label;
        Json intervals(jsoncons::json_array_arg);
        for (const auto interval : scale.intervals) intervals.push_back(static_cast<unsigned>(interval));
        row["intervals"] = std::move(intervals);
        result["songScale"] = std::move(row);
    }
    if (!overview.specialTracks.empty()) {
        Json specialTracks(jsoncons::json_array_arg);
        for (const auto& track : overview.specialTracks) {
            Json row(jsoncons::json_object_arg);
            row["id"] = track.id;
            row["name"] = track.name;
            row["kind"] = track.kind;
            if (track.documentId) row["documentId"] = *track.documentId;
            if (track.voiceId) row["voiceId"] = *track.voiceId;
            if (track.trackId) row["trackId"] = *track.trackId;
            if (!track.voiceIds.empty()) {
                Json ids(jsoncons::json_array_arg);
                for (const auto& id : track.voiceIds) ids.push_back(id);
                row["voiceIds"] = std::move(ids);
            }
            if (!track.memberTrackIds.empty()) {
                Json ids(jsoncons::json_array_arg);
                for (const auto& id : track.memberTrackIds) ids.push_back(id);
                row["memberTrackIds"] = std::move(ids);
            }
            specialTracks.push_back(std::move(row));
        }
        result["specialTracks"] = std::move(specialTracks);
    }
    return result;
}
}

int main(int argc, char** argv) {
    const bool externalAssets = argc >= 3 && std::string_view(argv[2]) == "--external-assets";
    if (externalAssets ? (argc - 3) % 2 != 0 : argc != 2 && argc != 3 && argc != 5) {
        std::cerr << "Usage: inspect_ostfp_read_only PROJECT.ostfp [KEY_TICK|--verify-candidate-companion-pins|--prepared-session-route|DOCUMENT_PATH RESOURCE_KIND RESOURCE_ID|--external-assets [ID FILE ...]]\n";
        return 2;
    }
    try {
        if (externalAssets) return inspectExternalAssets(argc, argv);
        if (argc == 5) {
            const auto archive = ostf::inspectOstfpZip(readArchive(argv[1]), archiveLimit, 1024, expandedLimit,
                ostf::inflateOstfpWithZlib, ostf::ostfpUnicode15PathKey);
            const auto resource = ostf::readOstfpDeclaredResource(archive, argv[2], argv[3], argv[4],
                manifestLimit, memberLimit);
            std::cout << resource.identify().sha256 << '\n';
            return 0;
        }
        std::optional<std::uint64_t> keyTick;
        if (argc == 3) {
            std::string_view input(argv[2]);
            if (input == "--verify-candidate-companion-pins" || input == "--prepared-session-route") {
                const auto archive = ostf::inspectOstfpZip(readArchive(argv[1]), archiveLimit, 1024, expandedLimit,
                    ostf::inflateOstfpWithZlib, ostf::ostfpUnicode15PathKey);
                if (input == "--verify-candidate-companion-pins") {
                    ostf::verifyCandidateCompanionScorePins(archive, manifestLimit, memberLimit);
                } else {
                    const auto route = ostf::inspectCandidatePreparedSessionRoute(archive, manifestLimit, memberLimit);
                    if (route) {
                        jsoncons::json result(jsoncons::json_object_arg);
                        result["plan"] = planJson(route->plan);
                        result["anchorIndex"] = route->anchorIndex;
                        result["visitId"] = route->plan.visits.at(route->anchorIndex).id;
                        std::cout << result << '\n';
                    } else {
                        std::cout << "null\n";
                    }
                }
                return 0;
            }
            std::uint64_t value = 0;
            const auto parsed = std::from_chars(input.data(), input.data() + input.size(), value);
            if (parsed.ec != std::errc{} || parsed.ptr != input.data() + input.size())
                throw ostf::ByteError("SDK.INVALID_STRUCTURE");
            keyTick = value;
        }
        std::cout << inspect(argv[1], keyTick) << '\n';
    } catch (const ostf::ByteError& error) {
        std::cerr << error.code() << '\n';
        return 1;
    }
}
