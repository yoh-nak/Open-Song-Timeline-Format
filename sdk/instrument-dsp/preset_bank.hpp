#pragma once
#include "keys.hpp"
#include <optional>

namespace instrument {
struct Program {
    int bank{}, number{};
    bool valid() const noexcept {
        return bank >= 0 && bank < 16384 && number >= 0 && number < 128;
    }
};
struct Preset {
    std::optional<Adsr> envelope{};
    FilterSettings filter{};
    // Omission preserves the current controller settings, including CC5/65.
    std::optional<Portamento> portamento{};
    // Only the LFO settings belong to the preset. CC1 stays live.
    std::optional<Vibrato> vibrato{};
};

// Sparse, fixed capacity. Register on the control thread before rendering.
class PresetBank {
public:
    static constexpr std::size_t capacity = 128;
    enum class Status { ok, invalidAddress, invalidPreset, full };
    const Preset* find(Program address) const noexcept {
        const auto i = index(address);
        return i == count ? nullptr : &entries[i].preset;
    }
    Status store(Program address, Preset preset) noexcept {
        if (!address.valid()) return Status::invalidAddress;
        // Accept settings usable at the highest supported rate. Recheck at selection.
        detail::PartFilter probe;
        if ((preset.envelope && !preset.envelope->valid()) ||
            (preset.portamento && !preset.portamento->valid()) ||
            (preset.vibrato && !preset.vibrato->valid()) ||
            !probe.configure(192000,preset.filter)) return Status::invalidPreset;
        preset.filter = probe.configuration();
        const auto i = index(address);
        if (i == capacity) return Status::full;
        entries[i] = {address,preset};
        if (i == count) ++count;
        return Status::ok;
    }
private:
    std::size_t index(Program address) const noexcept {
        for (std::size_t i=0; i<count; ++i)
            if (entries[i].address.bank == address.bank &&
                entries[i].address.number == address.number) return i;
        return count;
    }
    struct Entry { Program address; Preset preset; };
    std::array<Entry,capacity> entries{};
    std::size_t count{};
};
} // namespace instrument
