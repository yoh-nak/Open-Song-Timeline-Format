#pragma once

#include "ostf/tools_project_sync_vst3_draft.hpp"

#include <memory>
#include <utility>

namespace ostf::tools::vst3_reference {

// One control-thread router per Tool. The host owns the Tool and its source grants.
class ProjectNoticeRouter {
    struct Attachment {};

public:
    struct Notice {
        std::shared_ptr<const Attachment> attachment;
        Steinberg::uint64 revision;
    };

    explicit ProjectNoticeRouter(vst3_draft::IProjectSyncTool& tool) : tool_(tool) {}
    ProjectNoticeRouter(const ProjectNoticeRouter&) = delete;
    ProjectNoticeRouter& operator=(const ProjectNoticeRouter&) = delete;

    Steinberg::tresult attach(vst3_draft::IProjectSyncSource* source) {
        // Allocate before changing the Tool. A failed attachment keeps the old token.
        auto next = source ? std::make_shared<const Attachment>() : nullptr;
        const auto result = tool_.setProjectSyncSource(source);
        if (result == Steinberg::kResultOk) attachment_ = std::move(next);
        return result;
    }

    Notice stamp(Steinberg::uint64 revision) const { return {attachment_, revision}; }

    Steinberg::tresult deliver(const Notice& notice) const {
        if (!attachment_ || notice.attachment != attachment_) return Steinberg::kResultFalse;
        return tool_.projectChanged(notice.revision);
    }

private:
    vst3_draft::IProjectSyncTool& tool_;
    std::shared_ptr<const Attachment> attachment_;
};

} // namespace ostf::tools::vst3_reference
