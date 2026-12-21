#include "ostf/tools_vst3_draft.hpp"
#include "pluginterfaces/base/ibstream.h"
#include "pluginterfaces/vst/ivstcomponent.h"
#include "tools_vst3_parameter_fixture.hpp"

#include <cstring>

#ifdef OSTF_TOOLS_PROFILE_FIXTURE
#include "tools_vst3_profile_fixture.hpp"
#include "ostf/tools_project_sync_vst3_draft.hpp"
#include <memory>
#endif

using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;
#ifdef OSTF_MIDI_FIXTURE
tresult midiProposal(std::string_view body, char* buffer, uint32 capacity, uint32* size);
#endif
namespace {

constexpr TUID toolId = INLINE_UID(0x5db12f1b, 0x37c44ee1, 0xa660e331, 0x8c0d79a7);
#if defined(OSTF_VST3_SIDECHAIN_FIXTURE)
constexpr TUID plainId = INLINE_UID(0x3f5a9d4c, 0x9fde4d8a, 0x933f64f6, 0x3eccd642);
#elif defined(OSTF_VST3_AUTOMATION_FIXTURE)
constexpr TUID plainId = INLINE_UID(0xe9754965, 0xf53d4244, 0x90f2fccc, 0x39c4437b);
#elif defined(OSTF_VST3_CHOICE_FIXTURE)
constexpr TUID plainId = INLINE_UID(0xdcd7a6ed, 0x1d3140ab, 0xb5685a62, 0xb61efc2c);
#elif defined(OSTF_VST3_SWITCH_FIXTURE)
constexpr TUID plainId = INLINE_UID(0x4666f86c, 0x7ee24864, 0xad45ae9a, 0xfdb69845);
#elif defined(OSTF_VST3_METADATA_FIXTURE)
constexpr TUID plainId = INLINE_UID(0x84a60b2d, 0xfa3247ce, 0xab48c2d3, 0x1130ed91);
#else
constexpr TUID plainId = INLINE_UID(0xcf64f658, 0x08794820, 0x96727c00, 0x48e6faaf);
#endif
constexpr char description[] =
    R"({"revisions":[1],"operations":[{"operation":"edit-note-velocity","target":"note-selection","requiredHostFeatures":["edit-transaction"]},{"operation":"edit-scale","target":"harmony-range","requiredHostFeatures":["edit-transaction"]},{"operation":"split-notes","target":"note-selection","requiredHostFeatures":["edit-transaction"]},{"operation":"example.org/quantize-clip-v1","target":"clip-selection","requiredHostFeatures":["edit-transaction"]})"
#ifdef OSTF_TOOLS_PROFILE_FIXTURE
    R"(,{"operation":"edit-saved-device-automation-point","target":"saved-device-automation-point","requiredHostFeatures":["edit-transaction","saved-automation-edit"]})"
    R"(,{"operation":"insert-saved-device-automation-point","target":"saved-device-automation-point","requiredHostFeatures":["edit-transaction","saved-automation-insert"]})"
    R"(,{"operation":"remove-saved-device-automation-point","target":"saved-device-automation-point","requiredHostFeatures":["edit-transaction","saved-automation-remove"]})"
#endif
#ifdef OSTF_MIDI_FIXTURE
    R"(,{"operation":"example.org/audition-midi-v1","target":"track-tick-range","requiredHostFeatures":["audition-start","audition-stop","track-instrument-output"]})"
    R"(,{"operation":"example.org/add-adopt-midi-take-v1","target":"track-tick-range","requiredHostFeatures":["midi-take-add","comp-select","edit-transaction","undo"]})"
#endif
    "]}";

bool sameId(FIDString a, FIDString b) { return a && std::memcmp(a, b, sizeof(TUID)) == 0; }

class Component final : public Vst::IComponent, public draft::IToolDiscovery, public draft::IVelocityProposal,
                        public draft::IScaleProposal, public draft::INoteSplitProposal, public draft::IToolProposal
#ifdef OSTF_TOOLS_PROFILE_FIXTURE
                        , public draft::IProjectSyncTool
#endif
{
public:
    explicit Component(bool tool) : tool_(tool) {}
#ifdef OSTF_TOOLS_PROFILE_FIXTURE
    ~Component() { if (syncSource_) syncSource_->release(); }
#endif
    tresult PLUGIN_API queryInterface(const TUID iid, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (sameId(iid, INLINE_UID_OF(Vst::IComponent)) || sameId(iid, INLINE_UID_OF(FUnknown)) ||
            sameId(iid, INLINE_UID_OF(IPluginBase))) *out = static_cast<Vst::IComponent*>(this);
        else if (tool_ && sameId(iid, draft::discovery_iid)) *out = static_cast<draft::IToolDiscovery*>(this);
        else if (tool_ && sameId(iid, draft::velocity_proposal_iid)) *out = static_cast<draft::IVelocityProposal*>(this);
        else if (tool_ && sameId(iid, draft::scale_proposal_iid)) *out = static_cast<draft::IScaleProposal*>(this);
        else if (tool_ && sameId(iid, draft::note_split_proposal_iid)) *out = static_cast<draft::INoteSplitProposal*>(this);
        else if (tool_ && sameId(iid, draft::tool_proposal_iid)) *out = static_cast<draft::IToolProposal*>(this);
#ifdef OSTF_TOOLS_PROFILE_FIXTURE
        else if (tool_ && sameId(iid, draft::project_sync_tool_iid)) *out = static_cast<draft::IProjectSyncTool*>(this);
#endif
        if (!*out) return kNoInterface;
        addRef();
        return kResultOk;
    }
    uint32 PLUGIN_API addRef() override { return ++refs_; }
    uint32 PLUGIN_API release() override {
        const auto remaining = --refs_;
        if (!remaining) delete this;
        return remaining;
    }
    tresult PLUGIN_API initialize(FUnknown*) override { return kResultOk; }
    tresult PLUGIN_API terminate() override { return kResultOk; }
    tresult PLUGIN_API getControllerClassId(TUID) override { return kNotImplemented; }
    tresult PLUGIN_API setIoMode(Vst::IoMode) override { return kResultOk; }
    int32 PLUGIN_API getBusCount(Vst::MediaType, Vst::BusDirection) override { return 0; }
    tresult PLUGIN_API getBusInfo(Vst::MediaType, Vst::BusDirection, int32, Vst::BusInfo&) override { return kInvalidArgument; }
    tresult PLUGIN_API getRoutingInfo(Vst::RoutingInfo&, Vst::RoutingInfo&) override { return kNotImplemented; }
    tresult PLUGIN_API activateBus(Vst::MediaType, Vst::BusDirection, int32, TBool) override { return kInvalidArgument; }
    tresult PLUGIN_API setActive(TBool) override { return kNotImplemented; }
    tresult PLUGIN_API setState(IBStream* stream) override {
        if (!tool_ || !stream) return kInvalidArgument;
        unsigned char bytes[3]{};
        int32 read = 0;
        if (stream->read(bytes, 3, &read) != kResultOk || read != 3 ||
            bytes[0] != 0 || bytes[1] != 255 || bytes[2] != 42) return kResultFalse;
        if (stream->read(bytes, 1, &read) != kResultOk || read != 0) return kResultFalse;
        restored_ = true;
        return kResultOk;
    }
    tresult PLUGIN_API getState(IBStream*) override { return kNotImplemented; }

    tresult PLUGIN_API getToolDescription(char* buffer, uint32 capacity, uint32* size) override {
        return draft::writeToolDescription(description, buffer, capacity, size);
    }

    tresult PLUGIN_API getVelocityProposal(const char* selection, uint32 selectionSize, char* buffer,
                                         uint32 capacity, uint32* size) override {
        if (!selection || selectionSize > 65536) return kInvalidArgument;
        if (std::string_view(selection, selectionSize) != R"([{"noteId":"n1","before":60},{"noteId":"n2","before":null}])") {
            return kResultFalse;
        }
        return draft::writeToolDescription(
            restored_ ? R"([{"noteId":"n1","before":60,"after":66},{"noteId":"n2","before":null,"after":50}])"
                      : R"([{"noteId":"n1","before":60,"after":70},{"noteId":"n2","before":null,"after":50}])",
            buffer, capacity, size);
    }

    tresult PLUGIN_API getScaleProposal(const char* context, uint32 length, char* buffer,
                                       uint32 capacity, uint32* size) override {
        if (!context || length > 65536) return kInvalidArgument;
        if (std::string_view(context, length) !=
            R"({"ppq":960,"startTick":480,"endTick":960,"chords":[{"id":"host-chord","start":240,"duration":480,"label":"G","root":{"step":"G","alter":0},"intervals":[0,4,7]}],"scales":[]})") return kResultFalse;
        return draft::writeToolDescription(
            R"([{"id":"scale.g","start":480,"duration":480,"tonic":{"step":"G","alter":0},"intervals":[0,2,4,7,9]}])",
            buffer, capacity, size);
    }

    tresult PLUGIN_API getNoteSplitProposal(const char* selection, uint32 length, char* buffer,
                                           uint32 capacity, uint32* size) override {
        if (!selection || length > 65536) return kInvalidArgument;
        if (std::string_view(selection, length) !=
            R"([{"noteId":"n1","startTick":320,"endTick":560},{"noteId":"n2","startTick":800,"endTick":1040}])") return kResultFalse;
        return draft::writeToolDescription(
            R"([{"noteId":"n1","strokes":[{"startTick":320,"endTick":410,"velocity":72},{"startTick":440,"endTick":560,"velocity":88}]},{"noteId":"n2","strokes":[]}])",
            buffer, capacity, size);
    }

    tresult PLUGIN_API getProposal(const char* request, uint32 length, char* buffer,
                                   uint32 capacity, uint32* size) override {
        if (!request || length > 65536) return kInvalidArgument;
        const std::string_view body(request, length);
        constexpr std::string_view velocitySelection = R"([{"noteId":"n1","before":60},{"noteId":"n2","before":null}])";
        if (body == R"({"revision":1,"operation":"edit-note-velocity","target":"note-selection","input":[{"noteId":"n1","before":60},{"noteId":"n2","before":null}]})") {
            return getVelocityProposal(velocitySelection.data(), static_cast<uint32>(velocitySelection.size()), buffer, capacity, size);
        }
        if (body == R"({"revision":1,"operation":"example.org/quantize-clip-v1","target":"clip-selection","input":{"clipId":"clip1","startTick":121}})") {
            return draft::writeToolDescription(R"({"clipId":"clip1","startTick":120})", buffer, capacity, size);
        }
#ifdef OSTF_TOOLS_PROFILE_FIXTURE
        if (body == R"({"revision":1,"operation":"example.org/project-sync-fixture-read","target":"project","input":{}})") {
            return readProjectSync(buffer, capacity, size);
        }
        return editing_profile_fixture::propose(body, buffer, capacity, size);
#elif defined(OSTF_MIDI_FIXTURE)
        return midiProposal(body, buffer, capacity, size);
#else
        return kResultFalse;
#endif
    }

#ifdef OSTF_TOOLS_PROFILE_FIXTURE
    tresult PLUGIN_API setProjectSyncSource(draft::IProjectSyncSource* source) override {
        if (source) source->addRef();
        if (syncSource_) syncSource_->release();
        syncSource_ = source;
        pendingRevision_ = source ? 1 : 0;
        cachedRevision_ = 0;
        cachedView_.clear();
        return kResultOk;
    }

    tresult PLUGIN_API projectChanged(uint64 revision) override {
        if (!syncSource_ || !revision) return kInvalidArgument;
        if (revision > cachedRevision_ && revision > pendingRevision_) pendingRevision_ = revision;
        return kResultOk;
    }
#endif

private:
#ifdef OSTF_TOOLS_PROFILE_FIXTURE
    tresult readProjectSync(char* buffer, uint32 capacity, uint32* size) {
        if (!syncSource_) return kResultFalse;
        // This fixture operation pumps the Tool's deferred control work.
        if (pendingRevision_) {
            draft::IProjectSyncView* raw = nullptr;
            const auto capture = syncSource_->capture(pendingRevision_, &raw);
            if (capture != kResultOk || !raw) return kInternalError;
            const auto release = [](draft::IProjectSyncView* view) { view->release(); };
            const std::unique_ptr<draft::IProjectSyncView, decltype(release)> view(raw, release);
            uint64 revision = 0, bytes = 0;
            if (view->describe(&revision, &bytes) != kResultOk || revision < pendingRevision_ ||
                bytes == 0 || bytes > draft::max_description_bytes) return kInternalError;
            std::string next(static_cast<std::size_t>(bytes), char{});
            if (view->copy(0, next.data(), static_cast<uint32>(bytes)) != kResultOk) return kInternalError;
            cachedView_ = std::move(next);
            cachedRevision_ = revision;
            pendingRevision_ = 0;
        }
        return draft::writeToolDescription(cachedView_, buffer, capacity, size);
    }
    draft::IProjectSyncSource* syncSource_ = nullptr;
    uint64 pendingRevision_ = 0;
    uint64 cachedRevision_ = 0;
    std::string cachedView_;
#endif
    bool restored_ = false;
    uint32 refs_ = 1;
    bool tool_;
};

class Factory final : public IPluginFactory {
public:
    tresult PLUGIN_API queryInterface(const TUID iid, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (!sameId(iid, INLINE_UID_OF(FUnknown)) && !sameId(iid, INLINE_UID_OF(IPluginFactory))) return kNoInterface;
        *out = static_cast<IPluginFactory*>(this);
        addRef();
        return kResultOk;
    }
    uint32 PLUGIN_API addRef() override { return ++refs_; }
    uint32 PLUGIN_API release() override { return --refs_; }
    tresult PLUGIN_API getFactoryInfo(PFactoryInfo* info) override {
        if (!info) return kInvalidArgument;
        *info = PFactoryInfo("Fixture Audio", "", "", 0);
        return kResultOk;
    }
    int32 PLUGIN_API countClasses() override { return 2; }
    tresult PLUGIN_API getClassInfo(int32 index, PClassInfo* info) override {
        if (!info || index < 0 || index >= countClasses()) return kInvalidArgument;
        *info = PClassInfo(index == 0 ? toolId : plainId, PClassInfo::kManyInstances,
                          "Audio Module Class", index == 0 ? "Curve Editor" :
                          parameter_fixture::automationFixture ? "Automation Fixture" :
                          parameter_fixture::levelChoice ? "Level Choice Fixture" :
                          parameter_fixture::signalSwitch ? "Signal Switch Fixture" :
                          parameter_fixture::metadataFixture ? "Gain Metadata Fixture" : "Basic Device");
        return kResultOk;
    }
    tresult PLUGIN_API createInstance(FIDString id, FIDString iid, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        const bool tool = sameId(id, toolId);
        if (!tool && !sameId(id, plainId)) return kInvalidArgument;
        Vst::IComponent* instance = tool ? static_cast<Vst::IComponent*>(new Component(true))
                                         : static_cast<Vst::IComponent*>(new parameter_fixture::Gain);
        const auto result = instance->queryInterface(iid, out);
        instance->release();
        return result;
    }

private:
    uint32 refs_ = 0;
};
}

#ifdef __APPLE__
extern "C" SMTG_EXPORT_SYMBOL bool bundleEntry(void* bundle) { return bundle != nullptr; }
extern "C" SMTG_EXPORT_SYMBOL bool bundleExit() { return true; }
#else
extern "C" SMTG_EXPORT_SYMBOL bool InitDll() { return true; }
extern "C" SMTG_EXPORT_SYMBOL bool ExitDll() { return true; }
#endif
extern "C" SMTG_EXPORT_SYMBOL IPluginFactory* PLUGIN_API GetPluginFactory() {
    static Factory factory;
    factory.addRef();
    return &factory;
}
