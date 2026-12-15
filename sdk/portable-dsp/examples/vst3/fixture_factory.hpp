// SPDX-License-Identifier: MIT
#pragma once

#include <pluginterfaces/base/ipluginbase.h>
#include <pluginterfaces/vst/ivstaudioprocessor.h>
#include <cstring>
#include <new>

namespace portable_dsp_vst3 {

inline bool same_id(Steinberg::FIDString left, Steinberg::FIDString right) {
    return left && right && std::memcmp(left, right, sizeof(Steinberg::TUID)) == 0;
}

template<class Component>
class FixtureFactory final : public Steinberg::IPluginFactory2 {
    using TUID = Steinberg::TUID;
    using uint32 = Steinberg::uint32;
    using int32 = Steinberg::int32;
    using tresult = Steinberg::tresult;
public:
    FixtureFactory(const TUID& cid, const char* name, const char* category)
        : cid_(cid), name_(name), category_(category) {}

    tresult PLUGIN_API queryInterface(const TUID requested, void** out) override {
        using namespace Steinberg;
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (!same_id(requested, INLINE_UID_OF(FUnknown)) && !same_id(requested, INLINE_UID_OF(IPluginFactory)) &&
            !same_id(requested, INLINE_UID_OF(IPluginFactory2))) return kNoInterface;
        *out = static_cast<IPluginFactory2*>(this);
        addRef();
        return kResultOk;
    }
    uint32 PLUGIN_API addRef() override { return ++refs_; }
    uint32 PLUGIN_API release() override { return --refs_; }
    tresult PLUGIN_API getFactoryInfo(Steinberg::PFactoryInfo* info) override {
        using namespace Steinberg;
        if (!info) return kInvalidArgument;
        *info = PFactoryInfo("OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", 0);
        return kResultOk;
    }
    int32 PLUGIN_API countClasses() override { return 1; }
    tresult PLUGIN_API getClassInfo(int32 index, Steinberg::PClassInfo* info) override {
        using namespace Steinberg;
        if (index != 0 || !info) return kInvalidArgument;
        *info = PClassInfo(cid_, PClassInfo::kManyInstances, kVstAudioEffectClass, name_);
        return kResultOk;
    }
    tresult PLUGIN_API getClassInfo2(int32 index, Steinberg::PClassInfo2* info) override {
        using namespace Steinberg;
        using namespace Steinberg::Vst;
        if (index != 0 || !info) return kInvalidArgument;
        *info = PClassInfo2(cid_, PClassInfo::kManyInstances, kVstAudioEffectClass, name_,
                            0, category_, "OSTF contributors", "0.1.0", kVstVersionString);
        return kResultOk;
    }
    tresult PLUGIN_API createInstance(Steinberg::FIDString cid, Steinberg::FIDString requested, void** out) override {
        using namespace Steinberg;
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (!same_id(cid, cid_)) return kInvalidArgument;
        auto* component = new (std::nothrow) Component;
        if (!component) return kOutOfMemory;
        const auto result = component->queryInterface(requested, out);
        component->release();
        return result;
    }
private:
    const TUID& cid_;
    const char* name_;
    const char* category_;
    uint32 refs_{};
};

}  // namespace portable_dsp_vst3
