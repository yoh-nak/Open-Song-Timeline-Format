#include "ostf/tools_vst3_draft.hpp"

#include <cassert>
#include <cstring>

namespace draft = ostf::tools::vst3_draft;
using namespace Steinberg;

class MockComponent final : public draft::IToolDiscovery {
public:
    bool exposesDiscovery = true;
    bool changesSize = false;
    bool nullOnSuccess = false;
    tresult queryFailure = kResultOk;
    tresult sizeFailure = kResultOk;
    tresult copyFailure = kResultOk;
    uint32 references = 1;
    uint32 reportedSize = 2;

    tresult PLUGIN_API queryInterface(const TUID iid, void** object) override {
        *object = nullptr;
        if (queryFailure != kResultOk) return queryFailure;
        if (!exposesDiscovery || std::memcmp(iid, draft::discovery_iid, sizeof(TUID)) != 0) return kNoInterface;
        if (nullOnSuccess) return kResultOk;
        *object = static_cast<draft::IToolDiscovery*>(this);
        addRef();
        return kResultOk;
    }

    uint32 PLUGIN_API addRef() override { return ++references; }
    uint32 PLUGIN_API release() override { return --references; }

    tresult PLUGIN_API getToolDescription(char* buffer, uint32 capacity, uint32* size) override {
        if (!size) return kInvalidArgument;
        *size = reportedSize;
        if (!buffer) return capacity == 0 ? sizeFailure : kInvalidArgument;
        if (copyFailure != kResultOk) return copyFailure;
        if (capacity < reportedSize) return kResultFalse;
        if (reportedSize != 2) return kInternalError;
        std::memcpy(buffer, "{}", 2);
        if (changesSize) *size = 1;
        return kResultOk;
    }
};

int main() {
    char buffer[] = "xxx";
    uint32 length = 0;
    assert(draft::writeToolDescription("{}", nullptr, 0, &length) == kResultOk && length == 2);
    assert(draft::writeToolDescription("{}", buffer, 1, &length) == kResultFalse && length == 2);
    assert(std::strcmp(buffer, "xxx") == 0);
    assert(draft::writeToolDescription("{}", buffer, 2, &length) == kResultOk && length == 2);
    assert(std::strcmp(buffer, "{}x") == 0);
    assert(draft::writeToolDescription("{}", nullptr, 1, &length) == kInvalidArgument);
    assert(draft::writeToolDescription("{}", buffer, 2, nullptr) == kInvalidArgument);
    assert(draft::writeToolDescription("", buffer, 2, &length) == kInvalidArgument);
    const std::string oversized(draft::max_description_bytes + 1, 'x');
    assert(draft::writeToolDescription(oversized, nullptr, 0, &length) == kInvalidArgument);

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

    component = MockComponent{};
    draft::DiscoveryStage stage{};
    component.queryFailure = kResultFalse;
    assert(draft::readToolDescription(component, output, &stage) == kResultFalse);
    assert(stage == draft::DiscoveryStage::queryInterface && output == "original" && component.references == 1);

    component.queryFailure = kResultOk;
    component.nullOnSuccess = true;
    assert(draft::readToolDescription(component, output, &stage) == kInternalError);
    assert(stage == draft::DiscoveryStage::queryInterface && output == "original" && component.references == 1);

    component.nullOnSuccess = false;
    component.sizeFailure = kNoInterface;
    assert(draft::readToolDescription(component, output, &stage) == kNoInterface);
    assert(stage == draft::DiscoveryStage::descriptionSize && output == "original" && component.references == 1);

    component.sizeFailure = kResultOk;
    component.copyFailure = kNoInterface;
    assert(draft::readToolDescription(component, output, &stage) == kNoInterface);
    assert(stage == draft::DiscoveryStage::descriptionCopy && output == "original" && component.references == 1);
}
