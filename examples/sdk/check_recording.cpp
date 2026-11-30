#include "read_score_file.hpp"

#include <jsoncons/json.hpp>
#include <iostream>

int main(int argc, char** argv) {
    if (argc != 4 && argc != 6) {
        std::cerr << "Usage: check_recording SCORE RESOURCE_ID SELECTED_FILE [MAX_SCORE_BYTES MAX_FILE_BYTES]\n";
        return 2;
    }
    try {
        const auto score = ostf_example::snapshot(argv[1], argc == 6 ? ostf_example::limit(argv[4]) : 8 * 1024 * 1024);
        const auto selected = ostf_example::snapshot(argv[3], argc == 6 ? ostf_example::limit(argv[5]) : 64 * 1024 * 1024);
        const auto result = ostf::inspectSuppliedCoreResource(score, argv[2], selected);
        std::cout << "Resource: " << jsoncons::json(result.resourceId) << " (" << result.kind << ")\n";
        std::cout << "Saved URI: " << jsoncons::json(result.uri) << '\n';
        if (result.declaredSha256) std::cout << "Matched saved SHA-256: " << *result.declaredSha256 << '\n';
        else std::cout << "No saved SHA-256\n";
        std::cout << "Selected file: " << result.identity.byteLength << " bytes, " << result.identity.sha256 << '\n';
        std::cout << "Score: " << result.scoreIdentity.byteLength << " bytes, " << result.scoreIdentity.sha256 << '\n';
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
