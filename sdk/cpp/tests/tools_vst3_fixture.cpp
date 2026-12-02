#include "ostf/tools_vst3_draft.hpp"
#include "pluginterfaces/base/ibstream.h"
#include "pluginterfaces/vst/ivstcomponent.h"

#include <cstring>

#ifdef OSTF_TOOLS_PROFILE_FIXTURE
#include "tools_vst3_profile_fixture.hpp"
#endif

using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;
namespace {

constexpr TUID toolId = INLINE_UID(0x5db12f1b, 0x37c44ee1, 0xa660e331, 0x8c0d79a7);
constexpr TUID plainId = INLINE_UID(0xcf64f658, 0x08794820, 0x96727c00, 0x48e6faaf);
constexpr char description[] =
    R"({"revisions":[1],"operations":[{"operation":"edit-note-velocity","target":"note-selection","requiredHostFeatures":["edit-transaction"]},{"operation":"edit-scale","target":"harmony-range","requiredHostFeatures":["edit-transaction"]},{"operation":"split-notes","target":"note-selection","requiredHostFeatures":["edit-transaction"]},{"operation":"example.org/quantize-clip-v1","target":"clip-selection","requiredHostFeatures":["edit-transaction"]}]})";

bool sameId(FIDString a, FIDString b) { return a && std::memcmp(a, b, sizeof(TUID)) == 0; }

class Component final : public Vst::IComponent, public draft::IToolDiscovery, public draft::IVelocityProposal,
                        public draft::IScaleProposal, public draft::INoteSplitProposal, public draft::IToolProposal {
public:
    explicit Component(bool tool) : tool_(tool) {}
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
        return editing_profile_fixture::propose(body, buffer, capacity, size);
#else
        return kResultFalse;
#endif
    }

private:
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
                          "Audio Module Class", index == 0 ? "Curve Editor" : "Basic Device");
        return kResultOk;
    }
    tresult PLUGIN_API createInstance(FIDString id, FIDString iid, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        const bool tool = sameId(id, toolId);
        if (!tool && !sameId(id, plainId)) return kInvalidArgument;
        auto* instance = new Component(tool);
        const auto result = instance->queryInterface(iid, out);
        instance->release();
        return result;
    }

private:
    uint32 refs_ = 0;
};
}

extern "C" SMTG_EXPORT_SYMBOL bool InitDll() { return true; }
extern "C" SMTG_EXPORT_SYMBOL bool ExitDll() { return true; }
extern "C" SMTG_EXPORT_SYMBOL IPluginFactory* PLUGIN_API GetPluginFactory() {
    static Factory factory;
    factory.addRef();
    return &factory;
}
