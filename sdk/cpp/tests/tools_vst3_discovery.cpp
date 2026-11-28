#include "ostf/tools_vst3_draft.hpp"

#include <cassert>
#include <cstring>

namespace draft = ostf::tools::vst3_draft;
using namespace Steinberg;

class MockComponent final : public draft::IToolDiscovery {
public:
    bool exposesDiscovery = true;
    bool changesSize = false;
    uint32 references = 1;
    uint32 reportedSize = 2;

    tresult PLUGIN_API queryInterface(const TUID iid, void** object) override {
        *object = nullptr;
        if (!exposesDiscovery || std::memcmp(iid, draft::discovery_iid, sizeof(TUID)) != 0) return kNoInterface;
        *object = static_cast<draft::IToolDiscovery*>(this);
        addRef();
        return kResultOk;
    }

    uint32 PLUGIN_API addRef() override { return ++references; }
    uint32 PLUGIN_API release() override { return --references; }

    tresult PLUGIN_API getToolDescription(char* buffer, uint32 capacity, uint32* size) override {
        if (!size) return kInvalidArgument;
        *size = reportedSize;
        if (!buffer) return capacity == 0 ? kResultOk : kInvalidArgument;
        if (capacity < reportedSize) return kResultFalse;
        if (reportedSize != 2) return kInternalError;
        std::memcpy(buffer, "{}", 2);
        if (changesSize) *size = 1;
        return kResultOk;
    }
};

int main() {
    MockComponent component;
    std::string output = "original";
    assert(draft::readToolDescription(component, output) == kResultOk);
    assert(output == "{}" && component.references == 1);
    output = "original";
    component.changesSize = true;
    assert(draft::readToolDescription(component, output) == kInternalError);
    assert(output == "original" && component.references == 1);
    component.reportedSize = draft::max_description_bytes + 1;
    assert(draft::readToolDescription(component, output) == kInvalidArgument);
    assert(output == "original" && component.references == 1);
    component.exposesDiscovery = false;
    assert(draft::readToolDescription(component, output) == kNoInterface);
    assert(output == "original" && component.references == 1);
}
