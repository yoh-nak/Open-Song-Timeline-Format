// SPDX-License-Identifier: MIT
#pragma once

#include <pluginterfaces/vst/ivstevents.h>
#include <cstring>

namespace portable_dsp_vst3 {
using namespace Steinberg;
using namespace Steinberg::Vst;

class InputEvents final : public IEventList {
public:
    InputEvents(const Event* input, int32 count) : input_(input), count_(count) {}
    tresult PLUGIN_API queryInterface(const TUID requested, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (!requested || (std::memcmp(requested, INLINE_UID_OF(FUnknown), sizeof(TUID)) != 0 &&
                           std::memcmp(requested, INLINE_UID_OF(IEventList), sizeof(TUID)) != 0))
            return kNoInterface;
        *out = static_cast<IEventList*>(this);
        addRef();
        return kResultOk;
    }
    uint32 PLUGIN_API addRef() override { return ++refs_; }
    uint32 PLUGIN_API release() override { return --refs_; }
    int32 PLUGIN_API getEventCount() override { return count_; }
    tresult PLUGIN_API getEvent(int32 index, Event& out) override {
        if (index < 0 || index >= count_) return kInvalidArgument;
        out = input_[index];
        return kResultOk;
    }
    tresult PLUGIN_API addEvent(Event&) override { return kNotImplemented; }
private:
    const Event* input_;
    int32 count_;
    uint32 refs_{1};
};

} // namespace portable_dsp_vst3
