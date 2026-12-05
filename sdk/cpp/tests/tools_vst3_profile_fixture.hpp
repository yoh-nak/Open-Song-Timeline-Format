#pragma once

#include <jsoncons/json.hpp>
#include <sstream>

namespace editing_profile_fixture {

inline Steinberg::tresult proposeSavedAutomation(jsoncons::ojson context, char* buffer,
                                                  Steinberg::uint32 capacity, Steinberg::uint32* size) {
    if (context.size() != 4 || !context.contains("revision") || context["revision"] != 1 ||
        !context.contains("target") || context["target"] != "saved-device-automation-point" ||
        !context.contains("input")) return Steinberg::kResultFalse;
    const bool inserting = context["operation"] == "insert-saved-device-automation-point";
    const bool removing = context["operation"] == "remove-saved-device-automation-point";
    const auto tick = inserting ? 2 : removing ? 1 : 4;
    auto& input = context["input"];
    if (!input.is_object() || input.size() != 6 ||
        !input.contains("projectId") || !input["projectId"].is_string() ||
        !input.contains("baseRevision") || !input["baseRevision"].is_string() ||
        !input.contains("baseSha256") || !input["baseSha256"].is_string() ||
        !input.contains("laneId") || input["laneId"] != "vst3-gain-lane" ||
        !input.contains("atTick") || input["atTick"] != tick ||
        !input.contains("before")) return Steinberg::kResultFalse;
    // The fixture proposes values only. The host checks scope, freshness and the current point.
    if (inserting) {
        if (!input["before"].is_null()) return Steinberg::kResultFalse;
        input["after"] = 0.125;
    } else {
        if (!input["before"].is_number()) return Steinberg::kResultFalse;
        const auto previous = input["before"].as<double>();
        if (removing) {
            if (!(previous >= 0 && previous <= 1)) return Steinberg::kResultFalse;
            input["after"] = jsoncons::ojson::null();
        } else {
            if (!(previous > 0 && previous <= 1)) return Steinberg::kResultFalse;
            input["after"] = previous / 2;
        }
    }
    std::ostringstream proposal;
    context.dump(proposal);
    return ostf::tools::vst3_draft::writeToolDescription(proposal.str(), buffer, capacity, size);
}

// Fixed semantic witnesses from the score used by the two-host example.
// The fixture parses JSON so object key order and inter-token whitespace are irrelevant.
inline Steinberg::tresult propose(std::string_view body, char* buffer, Steinberg::uint32 capacity,
                                  Steinberg::uint32* size) {
    using jsoncons::json;
    struct Case {
        json request;
        std::string_view proposal;
    };
    static const Case cases[] = {
        {
            json::parse(R"({"revision":1,"operation":"edit-note-velocity","target":"note-selection","input":[{"noteId":"lite.note.2.1","before":100},{"noteId":"lite.note.2.2","before":96}]})"),
            R"([{"noteId":"lite.note.2.1","before":100,"after":90}])",
        },
        {
            json::parse(R"({"revision":1,"operation":"edit-note-velocity","target":"note-selection","input":[{"noteId":"lite.note.2.1","before":75}]})"),
            R"([{"noteId":"lite.note.2.1","before":75,"after":65}])",
        },
        {
            json::parse(R"({"revision":1,"operation":"split-notes","target":"note-selection","input":[{"noteId":"lite.note.2.1","startTick":30720,"endTick":32640},{"noteId":"lite.note.2.2","startTick":32640,"endTick":34560}]})"),
            R"([{"noteId":"lite.note.2.1","strokes":[{"startTick":30720,"endTick":31200,"velocity":72},{"startTick":31680,"endTick":32640,"velocity":88}]}])",
        },
        {
            json::parse(R"({"revision":1,"operation":"edit-scale","target":"harmony-range","input":{"ppq":960,"startTick":480,"endTick":960,"chords":[{"id":"lite.chord.1.1","start":0,"duration":3840,"label":"Am"}],"scales":[]}})"),
            R"([{"id":"profile.scale","start":480,"duration":480,"tonic":{"step":"A","alter":0},"intervals":[0,2,3,5,7,8,10]}])",
        },
    };
    try {
        const auto request = json::parse(body);
        if (request.is_object() && request.contains("operation") &&
            (request["operation"] == "edit-saved-device-automation-point" ||
             request["operation"] == "insert-saved-device-automation-point" ||
             request["operation"] == "remove-saved-device-automation-point")) {
            return proposeSavedAutomation(jsoncons::ojson::parse(body), buffer, capacity, size);
        }
        for (const auto& row : cases) {
            if (request == row.request) {
                return ostf::tools::vst3_draft::writeToolDescription(row.proposal, buffer, capacity, size);
            }
        }
    } catch (const jsoncons::ser_error&) {
        return Steinberg::kInvalidArgument;
    }
    return Steinberg::kResultFalse;
}

} // namespace editing_profile_fixture
