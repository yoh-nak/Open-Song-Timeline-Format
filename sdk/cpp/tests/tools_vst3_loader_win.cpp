#include "ostf/tools_vst3_draft.hpp"
#include "pluginterfaces/base/ibstream.h"
#include "pluginterfaces/vst/ivstcomponent.h"
#include "tools_vst3_parameter_probe.hpp"

#include <windows.h>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <string_view>

using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;

namespace {
constexpr std::size_t stateLimit = 65536;

class StateStream final : public IBStream {
public:
    explicit StateStream(std::string bytes, bool writable = false)
        : bytes_(std::move(bytes)), writable_(writable) {}
    const std::string& bytes() const { return bytes_; }
    bool writeFailed() const { return writeFailed_; }
    tresult PLUGIN_API queryInterface(const TUID id, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (!id || (std::memcmp(id, INLINE_UID_OF(IBStream), sizeof(TUID)) != 0 &&
                    std::memcmp(id, INLINE_UID_OF(FUnknown), sizeof(TUID)) != 0)) return kNoInterface;
        *out = static_cast<IBStream*>(this);
        addRef();
        return kResultOk;
    }
    uint32 PLUGIN_API addRef() override { return ++refs_; }
    uint32 PLUGIN_API release() override {
        const auto count = --refs_;
        if (!count) delete this;
        return count;
    }
    tresult PLUGIN_API read(void* buffer, int32 count, int32* readCount) override {
        if (readCount) *readCount = 0;
        if (count < 0 || (count && !buffer)) return kInvalidArgument;
        const auto available = static_cast<int32>(bytes_.size() - position_);
        const auto copied = count < available ? count : available;
        if (copied) std::memcpy(buffer, bytes_.data() + position_, copied);
        position_ += copied;
        if (readCount) *readCount = copied;
        return kResultOk;
    }
    tresult PLUGIN_API write(void* buffer, int32 count, int32* written) override {
        if (written) *written = 0;
        if (!writable_) return kNotImplemented;
        const auto start = static_cast<std::size_t>(position_);
        if (count < 0 || (count && !buffer) || static_cast<std::size_t>(count) > stateLimit - start) {
            writeFailed_ = true;
            return kInvalidArgument;
        }
        const auto end = start + static_cast<std::size_t>(count);
        if (end > bytes_.size()) bytes_.resize(end);
        if (count) std::memcpy(bytes_.data() + start, buffer, count);
        position_ = static_cast<int64>(end);
        if (written) *written = count;
        return kResultOk;
    }
    tresult PLUGIN_API seek(int64 offset, int32 mode, int64* result) override {
        const auto size = static_cast<int64>(bytes_.size());
        int64 base = 0;
        if (mode == kIBSeekCur) base = position_;
        else if (mode == kIBSeekEnd) base = size;
        else if (mode != kIBSeekSet) return kInvalidArgument;
        if (offset < -base || offset > size - base) return kInvalidArgument;
        position_ = base + offset;
        if (result) *result = position_;
        return kResultOk;
    }
    tresult PLUGIN_API tell(int64* position) override {
        if (!position) return kInvalidArgument;
        *position = position_;
        return kResultOk;
    }
private:
    std::string bytes_;
    bool writable_;
    bool writeFailed_ = false;
    int64 position_ = 0;
    uint32 refs_ = 1;
};

std::string classId(const TUID& id) {
    constexpr char hex[] = "0123456789ABCDEF";
    // Windows uses COM byte order for the first three fields of a TUID.
    constexpr int order[] = {3, 2, 1, 0, 5, 4, 7, 6, 8, 9, 10, 11, 12, 13, 14, 15};
    std::string result;
    result.reserve(32);
    for (const auto index : order) {
        const auto byte = static_cast<unsigned char>(id[index]);
        result.push_back(hex[byte >> 4]);
        result.push_back(hex[byte & 15]);
    }
    return result;
}
}

int wmain(int argc, wchar_t** argv) {
    bool fixture = false;
    bool parameterAudio = false;
    bool sidechainAudio = false;
    bool paddedSidechainAudio = false;
    bool duplicatedSidechainAudio = false;
    bool sidechainProcess = false;
    bool sidechainDetectorProcess = false;
    bool sidechainPartitions = false;
    const wchar_t* sidechainCapturePath = nullptr;
    const wchar_t* sidechainRenderPath = nullptr;
    bool sidechainStereo = false;
    int sidechainRate = 0;
    bool audioInputs = false;
    bool parameterSession = false;
    bool metadataSession = false;
    bool automationSession = false;
    bool automationSeek = false;
    int parameterSteps = 0;
    bool velocityProposal = false;
    const wchar_t* scaleContextPath = nullptr;
    const wchar_t* noteSplitSelectionPath = nullptr;
    const wchar_t* proposalRequestPath = nullptr;
    bool allowProposalDecline = false;
    std::string selected;
    const wchar_t* statePath = nullptr;
    const wchar_t* captureStatePath = nullptr;
    const auto usage = [] {
        std::cerr << "Usage: ostf-tools-vst3-loader MODULE [--fixture [--parameter-audio | --sidechain-audio | --sidechain-padded-audio | --sidechain-duplicated-audio | --sidechain-detector-process-check | --sidechain-process-check | --sidechain-partition-check | --sidechain-render FILE | --sidechain-render-stereo FILE | --parameter-session | --switch-session | --choice-session | --metadata-session | --automation-session | --automation-seek]] [--sidechain-rate 44100|48000] [--sidechain-partition-capture NEW_DIRECTORY] [--audio-inputs] [--velocity-proposal] [--scale-context FILE] [--note-split-selection FILE] [--proposal-request FILE [--allow-proposal-decline]] [--class-id HEX [--state FILE] [--capture-state FILE]]\n";
        return 2;
    };
    if (argc < 2) return usage();
    for (int index = 2; index < argc; ++index) {
        const std::wstring_view option(argv[index]);
        if (option == L"--fixture" && !fixture) {
            fixture = true;
        } else if (option == L"--parameter-audio" && !parameterAudio) {
            parameterAudio = true;
        } else if (option == L"--sidechain-audio" && !sidechainAudio) {
            sidechainAudio = true;
        } else if ((option == L"--sidechain-padded-audio" || option == L"--sidechain-duplicated-audio") &&
                   !paddedSidechainAudio) {
            paddedSidechainAudio = true;
            duplicatedSidechainAudio = option == L"--sidechain-duplicated-audio";
        } else if ((option == L"--sidechain-process-check" || option == L"--sidechain-partition-check" ||
                    option == L"--sidechain-detector-process-check") && !sidechainProcess) {
            sidechainProcess = true;
            sidechainDetectorProcess = option == L"--sidechain-detector-process-check";
            sidechainPartitions = option == L"--sidechain-partition-check";
        } else if (option == L"--sidechain-partition-capture" && !sidechainCapturePath && index + 1 < argc) {
            sidechainCapturePath = argv[++index];
        } else if ((option == L"--sidechain-render" || option == L"--sidechain-render-stereo") &&
                   !sidechainRenderPath && index + 1 < argc) {
            sidechainRenderPath = argv[++index];
            sidechainStereo = option == L"--sidechain-render-stereo";
        } else if (option == L"--sidechain-rate" && !sidechainRate && index + 1 < argc) {
            const std::wstring_view rate(argv[++index]);
            if (rate == L"44100") sidechainRate = 44100;
            else if (rate == L"48000") sidechainRate = 48000;
            else return usage();
        } else if (option == L"--audio-inputs" && !audioInputs) {
            audioInputs = true;
        } else if ((option == L"--automation-session" || option == L"--automation-seek") && !automationSession) {
            automationSession = true;
            automationSeek = option == L"--automation-seek";
        } else if ((option == L"--parameter-session" || option == L"--switch-session" ||
                    option == L"--choice-session" || option == L"--metadata-session") && !parameterSession) {
            parameterSession = true;
            metadataSession = option == L"--metadata-session";
            parameterSteps = option == L"--choice-session" ? 2 : option == L"--switch-session" ? 1 : 0;
        } else if (option == L"--velocity-proposal" && !velocityProposal) {
            velocityProposal = true;
        } else if (option == L"--scale-context" && !scaleContextPath && index + 1 < argc) {
            scaleContextPath = argv[++index];
        } else if (option == L"--note-split-selection" && !noteSplitSelectionPath && index + 1 < argc) {
            noteSplitSelectionPath = argv[++index];
        } else if (option == L"--proposal-request" && !proposalRequestPath && index + 1 < argc) {
            proposalRequestPath = argv[++index];
        } else if (option == L"--allow-proposal-decline" && !allowProposalDecline) {
            allowProposalDecline = true;
        } else if (option == L"--class-id" && selected.empty() && index + 1 < argc) {
            const std::wstring_view input(argv[++index]);
            if (input.size() != 32) return usage();
            for (auto digit : input) {
                if (digit >= L'a' && digit <= L'f') digit -= L'a' - L'A';
                if (!(digit >= L'0' && digit <= L'9') && !(digit >= L'A' && digit <= L'F')) return usage();
                selected.push_back(static_cast<char>(digit));
            }
        } else if (option == L"--state" && !statePath && index + 1 < argc) {
            statePath = argv[++index];
        } else if (option == L"--capture-state" && !captureStatePath && index + 1 < argc) {
            captureStatePath = argv[++index];
        } else return usage();
    }
    if ((parameterAudio || sidechainAudio || paddedSidechainAudio || sidechainProcess || parameterSession || automationSession) &&
        (!fixture || !selected.empty())) return usage();
    if (sidechainRenderPath && (!fixture || selected.empty())) return usage();
    if (sidechainRate && !sidechainRenderPath && !sidechainProcess) return usage();
    if (sidechainCapturePath && !sidechainPartitions) return usage();
    if (audioInputs && !fixture && selected.empty()) return usage();
    if (int(parameterAudio) + int(sidechainAudio) + int(paddedSidechainAudio) + int(sidechainProcess) +
        int(sidechainRenderPath != nullptr) + int(parameterSession) +
        int(automationSession) > 1) return usage();
    const auto readBoundedFile = [](const wchar_t* path, std::string& output, std::streamsize limit = 65536) {
        std::ifstream input(std::filesystem::path(path), std::ios::binary | std::ios::ate);
        const auto size = input.tellg();
        if (size <= 0 || size > limit) return false;
        output.resize(static_cast<std::size_t>(size));
        return !!input.seekg(0).read(output.data(), static_cast<std::streamsize>(size));
    };
    std::string state, scaleContext, noteSplitSelection, proposalRequest, sidechainInput;
    if (statePath && (selected.empty() || !readBoundedFile(statePath, state))) return usage();
    if (captureStatePath && selected.empty()) return usage();
    if (scaleContextPath && !readBoundedFile(scaleContextPath, scaleContext)) return usage();
    if (noteSplitSelectionPath && !readBoundedFile(noteSplitSelectionPath, noteSplitSelection)) return usage();
    if (allowProposalDecline && !proposalRequestPath) return usage();
    if (proposalRequestPath && !readBoundedFile(proposalRequestPath, proposalRequest)) return usage();
    if (sidechainRenderPath && !readBoundedFile(sidechainRenderPath, sidechainInput, sidechainStereo ? 98304 : 65536))
        return usage();
    HMODULE module = LoadLibraryW(argv[1]);
    if (!module) {
        std::cerr << "Could not load VST3 module (Windows error " << GetLastError() << ")\n";
        return 4;
    }
    using Lifecycle = bool (*)();
    const auto init = reinterpret_cast<Lifecycle>(GetProcAddress(module, "InitDll"));
    const auto exit = reinterpret_cast<Lifecycle>(GetProcAddress(module, "ExitDll"));
    const auto getFactory = reinterpret_cast<GetFactoryProc>(GetProcAddress(module, "GetPluginFactory"));
    if (!init || !exit || !getFactory || !init()) {
        std::cerr << "Could not initialize VST3 module\n";
        FreeLibrary(module);
        return 4;
    }
    IPluginFactory* factory = getFactory();
    if (!factory) {
        std::cerr << "VST3 module returned no factory\n";
        exit();
        FreeLibrary(module);
        return 4;
    }

    int discovered = 0;
    int ordinary = 0;
    int probeErrors = 0;
    int matched = 0;
    const auto classCount = factory->countClasses();
    for (int32 index = 0; index < classCount; ++index) {
        PClassInfo info{};
        if (factory->getClassInfo(index, &info) != kResultOk) {
            ++probeErrors;
            std::cerr << "Could not read VST3 class " << index << '\n';
            continue;
        }
        if (std::strncmp(info.category, "Audio Module Class", sizeof(info.category)) != 0) continue;
        const auto id = classId(info.cid);
        if (!selected.empty() && id != selected) continue;
        if (++matched > 1 && !selected.empty()) {
            ++probeErrors;
            std::cerr << "Ambiguous VST3 audio class ID\n";
            continue;
        }
        void* raw = nullptr;
        if (factory->createInstance(info.cid, INLINE_UID_OF(Vst::IComponent), &raw) != kResultOk || !raw) {
            ++probeErrors;
            std::cerr << "Could not create VST3 audio class " << index << '\n';
            continue;
        }
        auto* component = static_cast<Vst::IComponent*>(raw);
        if (component->initialize(nullptr) != kResultOk) {
            ++probeErrors;
            std::cerr << "Could not initialize VST3 audio class " << index << '\n';
            component->release();
            continue;
        }
        if (statePath) {
            auto* stream = new StateStream(state);
            const auto restored = component->setState(stream);
            stream->release();
            if (restored == kResultOk) std::cout << "VST3 component state applied\n";
            else {
                ++probeErrors;
                std::cerr << "VST3 component rejected saved state\n";
            }
        }
        const auto saveComponentState = [&] {
            auto* stream = new StateStream({}, true);
            const auto captured = component->getState(stream);
            if (captured != kResultOk || stream->writeFailed() || stream->bytes().empty()) {
                ++probeErrors;
                std::cerr << "VST3 component did not provide bounded state\n";
            } else {
                std::ofstream output(std::filesystem::path(captureStatePath), std::ios::binary);
                output.write(stream->bytes().data(), static_cast<std::streamsize>(stream->bytes().size()));
                output.close();
                if (!output) ++probeErrors;
            }
            stream->release();
        };
        if (captureStatePath && !sidechainRenderPath) saveComponentState();
        std::string description;
        draft::DiscoveryStage stage{};
        const auto result = draft::readToolDescription(*component, description, &stage);
        if (result == kResultOk) {
            ++discovered;
            std::cout << "OSTF Tools class ID: " << id << '\n';
            if (fixture && description.find("edit-note-velocity") == std::string::npos) ++probeErrors;
            std::cout << "OSTF Tools descriptor: " << description << '\n';
            if (scaleContextPath) {
                std::string proposal;
                if (draft::readScaleProposal(*component, scaleContext, proposal) == kResultOk) {
                    std::cout << "OSTF Tools scale proposal: " << proposal << '\n';
                } else ++probeErrors;
            }
            if (noteSplitSelectionPath) {
                std::string proposal;
                if (draft::readNoteSplitProposal(*component, noteSplitSelection, proposal) == kResultOk) {
                    std::cout << "OSTF Tools note split proposal: " << proposal << '\n';
                } else ++probeErrors;
            }
            if (proposalRequestPath) {
                std::string proposal;
                const auto result = draft::readToolProposal(*component, proposalRequest, proposal);
                if (result == kResultOk) {
                    std::cout << "OSTF Tools shared proposal: " << proposal << '\n';
                } else if (result == kResultFalse && allowProposalDecline) {
                    std::cout << "OSTF Tools shared proposal declined\n";
                } else ++probeErrors;
            }
            if (fixture || velocityProposal) {
                std::string proposal;
                const auto edit = draft::readVelocityProposal(*component,
                    R"([{"noteId":"n1","before":60},{"noteId":"n2","before":null}])", proposal);
                if (edit == kResultOk) std::cout << "OSTF Tools proposal: " << proposal << '\n';
                else ++probeErrors;
                if (fixture && draft::readVelocityProposal(*component, R"([{"noteId":"other","before":60}])", proposal) != kResultFalse) {
                    ++probeErrors;
                }
            }
        } else if (stage == draft::DiscoveryStage::queryInterface && result == kNoInterface && description.empty()) {
            ++ordinary;
            std::cout << "Ordinary VST3 class ID: " << id << '\n';
            if (audioInputs) {
                const auto count = component->getBusCount(Vst::kAudio, Vst::kInput);
                if (count < 0 || count > 64) {
                    ++probeErrors;
                    std::cerr << "Invalid VST3 audio input bus count\n";
                }
                for (int32 busIndex = 0; count <= 64 && busIndex < count; ++busIndex) {
                    Vst::BusInfo bus{};
                    if (component->getBusInfo(Vst::kAudio, Vst::kInput, busIndex, bus) != kResultOk ||
                        bus.mediaType != Vst::kAudio || bus.direction != Vst::kInput || bus.channelCount < 1 ||
                        (bus.busType != Vst::kMain && bus.busType != Vst::kAux)) {
                        ++probeErrors;
                        std::cerr << "Invalid VST3 audio input bus " << busIndex << '\n';
                        continue;
                    }
                    std::cout << "VST3 audio input: " << busIndex << ' ' << (bus.busType == Vst::kAux ? "aux" : "main")
                              << ' ' << bus.channelCount << '\n';
                }
            }
            if (parameterAudio) {
                if (const auto error = parameter_probe::check(*component)) {
                    ++probeErrors;
                    std::cerr << "VST3 parameter audio test failed: " << error << '\n';
                } else {
                    std::cout << "VST3 gain audio samples: 35% -> 25.5% -> 35%\n";
                }
            }
            if (sidechainAudio) {
                if (const auto error = parameter_probe::checkSidechain(*component)) {
                    ++probeErrors;
                    std::cerr << "VST3 auxiliary input test failed: " << error << '\n';
                } else {
                    std::cout << "VST3 auxiliary input matched four audio samples\n";
                }
            }
            if (paddedSidechainAudio) {
                if (const auto* error = parameter_probe::checkPaddedSidechain(*component, duplicatedSidechainAudio)) {
                    ++probeErrors;
                    std::cerr << "VST3 padded detector test failed: " << error << '\n';
                } else {
                    std::cout << "VST3 permitted detector transport matched mono; an independent auxiliary signal was refused\n";
                }
            }
            if (sidechainProcess) {
                if (const auto* error = parameter_probe::checkSidechainProcess(
                        *component, *factory, info.cid, argv[1], sidechainRate ? sidechainRate : 48000, std::cout,
                        sidechainPartitions, sidechainCapturePath, sidechainDetectorProcess)) {
                    ++probeErrors;
                    std::cerr << "VST3 sidechain process check failed: " << error << '\n';
                }
            }
            if (sidechainRenderPath) {
                if (const auto error = parameter_probe::renderSidechainInput(*component, sidechainInput, std::cout,
                                                                          sidechainStereo, sidechainRate ? sidechainRate : 48000)) {
                    ++probeErrors;
                    std::cerr << "VST3 sidechain render failed: " << error << '\n';
                } else if (captureStatePath && probeErrors == 0) {
                    saveComponentState();
                    if (probeErrors == 0)
                        std::cout << "VST3 post-render state process: " << GetCurrentProcessId() << '\n';
                }
            }
            const auto capture = [&] {
                StateStream stream({}, true);
                if (component->getState(&stream) != kResultOk || stream.writeFailed()) return std::string{};
                return stream.bytes();
            };
            const auto restore = [&](Vst::IEditController& controller, const std::string& state) {
                StateStream stream(state);
                return component->setState(&stream) == kResultOk &&
                    stream.seek(0, IBStream::kIBSeekSet, nullptr) == kResultOk &&
                    controller.setComponentState(&stream) == kResultOk;
            };
            if (automationSession) {
                std::int64_t start{};
                const auto state = automationSeek ? gain_session::read_seek_state(std::cin, start) : std::string{};
                const auto controller = automationSeek
                    ? parameter_probe::query<Vst::IEditController>(*component, INLINE_UID_OF(Vst::IEditController))
                    : std::unique_ptr<Vst::IEditController, parameter_probe::Release>{};
                const auto* error = automationSeek && (!controller || state.empty() || !restore(*controller, state))
                    ? "invalid automation seek state"
                    : parameter_probe::automation(*component, std::cin, std::cout, capture);
                if (error) {
                    ++probeErrors;
                    std::cerr << "VST3 automation session failed: " << error << '\n';
                }
            }
            if (parameterSession) {
                if (const auto error = parameter_probe::session(*component, std::cin, std::cout, id, capture, restore,
                                                                 parameterSteps, metadataSession)) {
                    ++probeErrors;
                    std::cerr << "VST3 parameter session failed: " << error << '\n';
                }
            }
        } else {
            ++probeErrors;
            const char* stages[] = {"queryInterface", "description size", "description copy"};
            std::cerr << "Discovery failed for audio class " << index << " during "
                      << stages[static_cast<unsigned>(stage)] << " with tresult " << result << '\n';
        }
        if (component->terminate() != kResultOk) {
            ++probeErrors;
            std::cerr << "Could not terminate VST3 audio class " << index << '\n';
        }
        component->release();
    }
    factory->release();
    if (!exit()) {
        ++probeErrors;
        std::cerr << "Could not shut down VST3 module\n";
    }
    if (!FreeLibrary(module)) {
        ++probeErrors;
        std::cerr << "Could not unload VST3 module\n";
    }
    std::cout << "OSTF Tools components: " << discovered << "; ordinary audio components: " << ordinary << '\n';
    if (probeErrors > 0) return 4;
    if (fixture && selected.empty()) return discovered == 1 && ordinary == 1 ? 0 : 1;
    if (audioInputs) return matched == 1 && ordinary == 1 ? 0 : 3;
    return discovered > 0 ? 0 : 3;
}
