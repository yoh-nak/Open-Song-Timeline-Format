#pragma once

#include "pluginterfaces/base/funknown.h"

namespace ostf::tools::vst3_draft {

// Experimental revision 1 ABI. Confirm the IID on the live component.
inline constexpr Steinberg::TUID project_sync_tool_iid =
    INLINE_UID(0xC1531D84, 0x9FA94391, 0x8EC71719, 0x05C48301);
inline constexpr Steinberg::TUID project_sync_source_iid =
    INLINE_UID(0x4989CF30, 0xE7E24DFA, 0xA912795D, 0x70123C11);
inline constexpr Steinberg::TUID project_sync_view_iid =
    INLINE_UID(0x8F6737F4, 0x47A54AF3, 0x91CF36B9, 0xB940AF19);

class IProjectSyncView : public Steinberg::FUnknown {
public:
    // Read-only, immutable authorized view. The caller owns the output buffer.
    virtual Steinberg::tresult PLUGIN_API describe(
        Steinberg::uint64* revision, Steinberg::uint64* byteLength) = 0;
    virtual Steinberg::tresult PLUGIN_API copy(
        Steinberg::uint64 offset, char* buffer, Steinberg::uint32 length) = 0;
};

class IProjectSyncSource : public Steinberg::FUnknown {
public:
    // Success returns one owned snapshot reference. A revoked source rejects capture.
    virtual Steinberg::tresult PLUGIN_API capture(
        Steinberg::uint64 minimumRevision, IProjectSyncView** view) = 0;
};

class IProjectSyncTool : public Steinberg::FUnknown {
public:
    // A successful attach retains the source; null detaches and releases it.
    virtual Steinberg::tresult PLUGIN_API setProjectSyncSource(IProjectSyncSource* source) = 0;
    // Mark a newer revision pending. Read the view on the control path after returning.
    virtual Steinberg::tresult PLUGIN_API projectChanged(Steinberg::uint64 revision) = 0;
};

} // namespace ostf::tools::vst3_draft
