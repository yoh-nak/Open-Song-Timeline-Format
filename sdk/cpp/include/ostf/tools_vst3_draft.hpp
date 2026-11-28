#pragma once

#include "pluginterfaces/base/funknown.h"

#include <cstring>
#include <memory>
#include <string>
#include <string_view>
#include <utility>

namespace ostf::tools::vst3_draft {

inline constexpr Steinberg::TUID discovery_iid =
    INLINE_UID(0x20FDA269, 0x4A5644E5, 0x97495EF6, 0x91965433);
inline constexpr Steinberg::uint32 max_description_bytes = 65536;

class IToolDiscovery : public Steinberg::FUnknown {
public:
    // Control-thread call. A null buffer with zero capacity requests the size.
    // The tool reports the byte length without a terminator in written_or_required.
    virtual Steinberg::tresult PLUGIN_API getToolDescription(
        char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* written_or_required) = 0;
};

/** Serve a stable UTF-8 declaration prepared by the plug-in. */
inline Steinberg::tresult writeToolDescription(std::string_view declaration, char* buffer,
                                              Steinberg::uint32 capacity, Steinberg::uint32* size) noexcept {
    using namespace Steinberg;
    if (!size || (!buffer && capacity != 0)) return kInvalidArgument;
    if (declaration.empty() || declaration.size() > max_description_bytes) return kInvalidArgument;
    *size = static_cast<uint32>(declaration.size());
    if (!buffer) return kResultOk;
    if (capacity < *size) return kResultFalse;
    std::memcpy(buffer, declaration.data(), *size);
    return kResultOk;
}

enum class DiscoveryStage { queryInterface, descriptionSize, descriptionCopy };

/** Read a component's discovery description. The caller still validates the JSON declaration. */
inline Steinberg::tresult readToolDescription(Steinberg::FUnknown& component, std::string& description,
                                             DiscoveryStage* stage = nullptr) {
    if (stage) *stage = DiscoveryStage::queryInterface;
    void* raw = nullptr;
    const auto query = component.queryInterface(discovery_iid, &raw);
    if (query != Steinberg::kResultOk) return query;
    if (!raw) return Steinberg::kInternalError;
    const auto release = [](IToolDiscovery* value) { value->release(); };
    const std::unique_ptr<IToolDiscovery, decltype(release)> discovery(static_cast<IToolDiscovery*>(raw), release);
    Steinberg::uint32 size = 0;
    if (stage) *stage = DiscoveryStage::descriptionSize;
    const auto sized = discovery->getToolDescription(nullptr, 0, &size);
    if (sized != Steinberg::kResultOk) return sized;
    if (size == 0 || size > max_description_bytes) return Steinberg::kInvalidArgument;
    std::string bytes(size, '\0');
    Steinberg::uint32 written = 0;
    if (stage) *stage = DiscoveryStage::descriptionCopy;
    const auto copied = discovery->getToolDescription(bytes.data(), size, &written);
    if (copied != Steinberg::kResultOk) return copied;
    if (written != size) return Steinberg::kInternalError;
    description = std::move(bytes);
    return Steinberg::kResultOk;
}

} // namespace ostf::tools::vst3_draft
