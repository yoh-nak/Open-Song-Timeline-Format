// Host one Apple mixer through AudioToolbox, without opening an audio device.
#include <AudioToolbox/AudioToolbox.h>
#include <CoreFoundation/CoreFoundation.h>

#include <algorithm>
#include <cmath>
#include <iostream>
#include <memory>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
constexpr auto volume = kMultiChannelMixerParam_Volume;

void checked(OSStatus status, const char* operation) {
    if (status != noErr) {
        throw std::runtime_error(std::string(operation) + ": " + std::to_string(status));
    }
}

struct Release {
    void operator()(CFTypeRef value) const { CFRelease(value); }
};
using PropertyList = std::unique_ptr<const void, Release>;

class Mixer {
public:
    Mixer() {
        const AudioComponentDescription description{
            kAudioUnitType_Mixer, kAudioUnitSubType_MultiChannelMixer, kAudioUnitManufacturer_Apple, 0, 0,
        };
        const auto component = AudioComponentFindNext(nullptr, &description);
        if (!component) throw std::runtime_error("Apple Multichannel Mixer was not found");
        checked(AudioComponentInstanceNew(component, &unit_), "instantiate mixer");
        try {
            select_volume();
            // Establish a known fixture value before comparing the original and restored instances.
            set(1.0F);
            if (read() != 1.0F) throw std::runtime_error("mixer did not accept the fixture volume");
        } catch (...) {
            AudioComponentInstanceDispose(unit_);
            throw;
        }
    }

    Mixer(const Mixer&) = delete;
    Mixer& operator=(const Mixer&) = delete;
    ~Mixer() { AudioComponentInstanceDispose(unit_); }

    AudioUnitScope scope() const { return scope_; }

    float read() const {
        AudioUnitParameterValue value = 0;
        checked(AudioUnitGetParameter(unit_, volume, scope_, 0, &value), "read mixer volume");
        return value;
    }

    void set(float value) {
        checked(AudioUnitSetParameter(unit_, volume, scope_, 0, value, 0), "set mixer volume");
    }

    PropertyList capture() const {
        CFPropertyListRef state = nullptr;
        UInt32 size = sizeof(state);
        checked(AudioUnitGetProperty(unit_, kAudioUnitProperty_ClassInfo, kAudioUnitScope_Global, 0, &state, &size),
                "capture mixer state");
        PropertyList captured(state);
        if (!captured || CFGetTypeID(captured.get()) != CFDictionaryGetTypeID()) {
            throw std::runtime_error("mixer did not return a state dictionary");
        }
        return captured;
    }

    void restore(CFPropertyListRef state) {
        auto status = AudioUnitSetProperty(unit_, kAudioUnitProperty_ClassInfoFromDocument,
                                          kAudioUnitScope_Global, 0, &state, sizeof(state));
        if (status != noErr) {
            status = AudioUnitSetProperty(unit_, kAudioUnitProperty_ClassInfo, kAudioUnitScope_Global, 0, &state, sizeof(state));
        }
        checked(status, "restore mixer state");
    }

private:
    void select_volume() {
        for (const auto scope : {kAudioUnitScope_Output, kAudioUnitScope_Global}) {
            UInt32 size = 0;
            if (AudioUnitGetPropertyInfo(unit_, kAudioUnitProperty_ParameterList, scope, 0, &size, nullptr) != noErr
                || size == 0 || size % sizeof(AudioUnitParameterID) != 0) continue;
            std::vector<AudioUnitParameterID> parameters(size / sizeof(AudioUnitParameterID));
            checked(AudioUnitGetProperty(unit_, kAudioUnitProperty_ParameterList, scope, 0, parameters.data(), &size),
                    "enumerate mixer parameters");
            if (std::find(parameters.begin(), parameters.end(), volume) == parameters.end()) continue;

            AudioUnitParameterInfo info{};
            size = sizeof(info);
            checked(AudioUnitGetProperty(unit_, kAudioUnitProperty_ParameterInfo, scope, volume, &info, &size),
                    "inspect mixer volume");
            if ((info.flags & kAudioUnitParameterFlag_CFNameRelease) && info.cfNameString) CFRelease(info.cfNameString);
            const auto access = kAudioUnitParameterFlag_IsReadable | kAudioUnitParameterFlag_IsWritable;
            if ((info.flags & access) != access || info.minValue != 0 || info.maxValue < 1) continue;
            AudioUnitParameterValue current = 0;
            if (AudioUnitGetParameter(unit_, volume, scope, 0, &current) != noErr) continue;
            scope_ = scope;
            return;
        }
        throw std::runtime_error("mixer does not expose a readable and writable 0-to-1 volume range");
    }

    AudioUnit unit_ = nullptr;
    AudioUnitScope scope_ = kAudioUnitScope_Global;
};

void publish(const char* status, float value) {
    std::cout << "{\"status\":\"" << status << "\",\"value\":" << value << "}" << std::endl;
}
} // namespace

int main() {
    try {
        auto mixer = std::make_unique<Mixer>();
        std::cout << "{\"status\":\"ready\",\"scope\":" << mixer->scope() << ",\"parameterId\":" << volume
                  << "}" << std::endl;
        for (std::string line; std::getline(std::cin, line);) {
            std::istringstream input(line);
            std::string operation;
            input >> operation;
            if (operation == "quit") break;
            if (operation == "read") {
                publish("value", mixer->read());
            } else if (operation == "set") {
                float before = 0;
                float after = 0;
                if (!(input >> before >> after) || !std::isfinite(before) || !std::isfinite(after) || after < 0 || after > 1) {
                    std::cout << "{\"status\":\"invalid-value\"}" << std::endl;
                } else if (mixer->read() != before) {
                    std::cout << "{\"status\":\"stale\"}" << std::endl;
                } else {
                    mixer->set(after);
                    publish("applied", mixer->read());
                }
            } else if (operation == "reopen") {
                const auto expected = mixer->read();
                const auto state = mixer->capture();
                PropertyList bytes(CFPropertyListCreateData(nullptr, state.get(), kCFPropertyListBinaryFormat_v1_0, 0, nullptr));
                if (!bytes) throw std::runtime_error("could not serialize the mixer state");
                PropertyList restored(CFPropertyListCreateWithData(nullptr, static_cast<CFDataRef>(bytes.get()),
                                                                 kCFPropertyListImmutable, nullptr, nullptr));
                if (!restored) throw std::runtime_error("could not decode the saved mixer state");
                auto fresh = std::make_unique<Mixer>();
                if (fresh->scope() != mixer->scope()) throw std::runtime_error("mixer scope changed on reopen");
                const auto fresh_value = fresh->read();
                fresh->restore(restored.get());
                const auto recalled = fresh->read();
                const bool matches = recalled == expected;
                std::cout << "{\"status\":\"" << (matches ? "restored" : "state-mismatch") << "\",\"fresh\":"
                          << fresh_value << ",\"value\":" << recalled << "}" << std::endl;
                if (matches) mixer = std::move(fresh);
            } else if (operation == "replay-volume") {
                unsigned scope = 0;
                unsigned parameter = 0;
                float value = 0;
                if (!(input >> scope >> parameter >> value) || scope != mixer->scope() || parameter != volume
                    || !std::isfinite(value) || value < 0 || value > 1) {
                    std::cout << "{\"status\":\"invalid-value\"}" << std::endl;
                    continue;
                }
                auto fresh = std::make_unique<Mixer>();
                if (fresh->scope() != scope) throw std::runtime_error("mixer scope changed on parameter replay");
                fresh->set(value);
                publish("replayed", fresh->read());
                mixer = std::move(fresh);
            } else {
                throw std::runtime_error("unknown mixer probe operation");
            }
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
