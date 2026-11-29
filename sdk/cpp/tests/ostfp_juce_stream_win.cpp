#include "../../../examples/sdk/inspect_ostfp_juce_stream.hpp"

#include <iostream>

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    constexpr ostf::OstfpReadOnlyLimits limits{2'000'000, 100, 2'000'000, 65536, 2'000'000};
    juce::FileInputStream input(juce::File::getCurrentWorkingDirectory().getChildFile(
        juce::String::fromUTF8(argv[1])));
    if (!input.openedOk() || !input.setPosition(4)) return 2;
    try {
        const auto result = ostf::examples::inspectJuceOstfpStream(input, limits);
        if (input.getPosition() != 4 || result.versions.scoreVersion != argv[2]) return 1;
        if (!result.overview) return std::string_view(argv[3]) == "host-reader" ? 0 : 1;
        return result.overview->title == argv[3] ? 0 : 1;
    } catch (const ostf::ByteError& error) {
        std::cerr << error.code() << '\n';
        return input.getPosition() == 4 && std::string_view(argv[3]) == error.code() ? 0 : 1;
    }
}
