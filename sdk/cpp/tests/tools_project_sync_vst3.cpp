#include "ostf/tools_project_sync_vst3_draft.hpp"
#include "tools_project_sync_reference_host.hpp"
#ifdef _WIN32
#include "ostf/tools_vst3_draft.hpp"
#include "pluginterfaces/vst/ivstcomponent.h"
#include <windows.h>
#endif

#include <algorithm>
#include <cassert>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <string>
#include <utility>

using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;
using ostf::tools::vst3_reference::ProjectNoticeRouter;

template<class Interface, const TUID& Id>
class Component : public Interface {
public:
    tresult PLUGIN_API queryInterface(const TUID id, void** result) override {
        if (!result) return kInvalidArgument;
        *result = nullptr;
        if (std::memcmp(id, Id, sizeof(TUID)) != 0 &&
            std::memcmp(id, INLINE_UID_OF(FUnknown), sizeof(TUID)) != 0) return kNoInterface;
        *result = static_cast<Interface*>(this);
        addRef();
        return kResultOk;
    }
    uint32 PLUGIN_API addRef() override { return ++refs; }
    uint32 PLUGIN_API release() override { return --refs; }
    uint32 refs = 1;
};

class View final : public Component<draft::IProjectSyncView, draft::project_sync_view_iid> {
public:
    View(uint64 revision, std::string json) : revision_(revision), json_(std::move(json)) {}
    tresult PLUGIN_API describe(uint64* revision, uint64* bytes) override {
        if (!revision || !bytes) return kInvalidArgument;
        *revision = revision_;
        *bytes = json_.size();
        return kResultOk;
    }
    tresult PLUGIN_API copy(uint64 offset, char* target, uint32 length) override {
        if (!target || offset > json_.size() || length > json_.size() - offset) return kInvalidArgument;
        std::memcpy(target, json_.data() + offset, length);
        return kResultOk;
    }
    uint32 PLUGIN_API release() override {
        const auto count = Component::release();
        if (!count) delete this;
        return count;
    }
private:
    uint64 revision_;
    std::string json_;
};

class Source final : public Component<draft::IProjectSyncSource, draft::project_sync_source_iid> {
public:
    uint64 revision = 1;
    uint64 requestedRevision = 0;
    int requests = 0;
    int captures = 0;
    bool active = true;
    bool staleReply = false;
    std::string json = R"({"harmony":[]})";
    tresult PLUGIN_API capture(uint64 minimum, draft::IProjectSyncView** result) override {
        if (!result) return kInvalidArgument;
        *result = nullptr;
        ++requests;
        if (!active || minimum == 0) return kResultFalse;
        requestedRevision = minimum;
        if (minimum > revision) return kResultFalse;
        ++captures;
        *result = new View(staleReply ? revision - 1 : revision, json);
        return kResultOk;
    }
};

class Tool final : public Component<draft::IProjectSyncTool, draft::project_sync_tool_iid> {
public:
    tresult PLUGIN_API setProjectSyncSource(draft::IProjectSyncSource* next) override {
        if (refuseAttachment) return kInternalError;
        if (next) next->addRef();
        if (source_) source_->release();
        source_ = next;
        pending = next ? 1 : 0;
        applied = 0;
        json.clear();
        return kResultOk;
    }
    tresult PLUGIN_API projectChanged(uint64 revision) override {
        if (!source_ || revision == 0) return kInvalidArgument;
        if (revision > applied) pending = std::max(pending, revision);
        return kResultOk;
    }
    void refresh() {
        if (!source_ || !pending) return;
        draft::IProjectSyncView* view = nullptr;
        assert(source_->capture(pending, &view) == kResultOk && view);
        uint64 revision = 0, length = 0;
        assert(view->describe(&revision, &length) == kResultOk);
        assert(revision >= pending && length <= 64);
        std::string next(static_cast<std::size_t>(length), '\0');
        const auto half = static_cast<uint32>(length / 2);
        assert(view->copy(0, next.data(), half) == kResultOk);
        assert(view->copy(half, next.data() + half, static_cast<uint32>(length) - half) == kResultOk);
        view->release();
        json = std::move(next);
        applied = revision;
        pending = 0;
    }
    uint64 applied = 0;
    uint64 pending = 0;
    std::string json;
    bool refuseAttachment = false;
private:
    draft::IProjectSyncSource* source_ = nullptr;
};

void verifyNoticeRouting() {
    Tool firstTool;
    Tool secondTool;
    Source initial;
    Source replacement;
    Source secondSource;
    ProjectNoticeRouter first(firstTool);
    ProjectNoticeRouter second(secondTool);
    assert(first.attach(&initial) == kResultOk);
    assert(second.attach(&secondSource) == kResultOk);
    const auto delayed = first.stamp(3);
    const auto live = second.stamp(2);
    assert(second.deliver(delayed) == kResultFalse);
    assert(first.deliver(live) == kResultFalse);
    assert(firstTool.pending == 1 && secondTool.pending == 1);

    firstTool.refuseAttachment = true;
    assert(first.attach(&replacement) == kInternalError);
    assert(first.deliver(delayed) == kResultOk && firstTool.pending == 3);
    firstTool.refuseAttachment = false;
    assert(first.attach(&replacement) == kResultOk && initial.refs == 1);
    assert(first.deliver(delayed) == kResultFalse && firstTool.pending == 1);
    assert(second.deliver(live) == kResultOk && secondTool.pending == 2);

    const auto beforeDetach = first.stamp(4);
    assert(first.attach(nullptr) == kResultOk && replacement.refs == 1);
    assert(first.deliver(beforeDetach) == kResultFalse && firstTool.pending == 0);
    const auto whileDetached = first.stamp(4);
    assert(first.attach(&replacement) == kResultOk);
    assert(first.deliver(beforeDetach) == kResultFalse);
    assert(first.deliver(whileDetached) == kResultFalse);
    assert(first.deliver(first.stamp(2)) == kResultOk && firstTool.pending == 2);
    assert(secondTool.pending == 2 && secondSource.refs == 2);
    assert(first.attach(nullptr) == kResultOk);
    assert(second.attach(nullptr) == kResultOk);
}

#ifdef _WIN32
struct SavedViews {
    std::string initialHarmony = R"({"harmony":[]})";
    std::string savedHarmony = R"({"harmony":["A minor"]})";
    std::string undoneHarmony = initialHarmony;
    std::string selectedNote = R"({"notes":[]})";
    std::string sections = R"({"sections":["Chorus"]})";
};

std::string readFixture(const std::filesystem::path& path) {
    std::ifstream file(path, std::ios::binary | std::ios::ate);
    assert(file);
    const auto length = file.tellg();
    assert(length > 0 && length <= draft::max_description_bytes);
    std::string result(static_cast<std::size_t>(length), '\0');
    assert(file.seekg(0) && file.read(result.data(), static_cast<std::streamsize>(length)));
    return result;
}

SavedViews readSavedViews(const char* directory) {
    const std::filesystem::path path(directory);
    return {readFixture(path / "initial-harmony.json"), readFixture(path / "saved-harmony.json"),
            readFixture(path / "undone-harmony.json"), readFixture(path / "selected-note.json"),
            readFixture(path / "sections.json")};
}

uint64 readRevision(const std::filesystem::path& path, bool allowAbsent = false) {
    const auto text = readFixture(path);
    assert(text.find_first_not_of("0123456789") == std::string::npos);
    const auto revision = std::stoull(text);
    assert(revision > 0 || allowAbsent);
    return revision;
}

void requestProposal(Vst::IComponent& tool, const std::string& request, const std::filesystem::path& output) {
    std::string proposal;
    assert(draft::readToolProposal(tool, request, proposal) == kResultOk && !proposal.empty());
    std::ofstream file(output, std::ios::binary | std::ios::trunc);
    assert(file.write(proposal.data(), static_cast<std::streamsize>(proposal.size())));
    file.close();
    assert(file);
}

enum class NativeViewTrace { parameter, savedAutomation, rebasedAutomation, savedInsertion, savedRemoval, savedTypedParameter };

void replaySavedTypedParameterViews(
    const std::filesystem::path& directory, Vst::IComponent* const (&components)[2],
    ProjectNoticeRouter (&routers)[2], Source (&initial)[2], std::string_view request) {
    Source reopened[2];
    Source* active = initial;
    ProjectNoticeRouter::Notice retired[2]{};
    int retiredRequests[2]{};
    uint64 previous = 0;
    constexpr std::size_t reopenAt = 14;
    constexpr uint64 revisions[]{1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 5, 6, 6, 1, 2, 3};
    for (std::size_t index = 0; index < std::size(revisions); ++index) {
        const auto stem = "stage-" + std::to_string(index);
        const auto revision = readRevision(directory / (stem + "-revision.txt"));
        assert(revision == revisions[index]);
        const auto view = readFixture(directory / (stem + "-view.json"));
        if (index == reopenAt) {
            assert(previous == 6 && revision == 1);
            for (int tool = 0; tool < 2; ++tool) {
                retired[tool] = routers[tool].stamp(previous);
                initial[tool].active = false;
                assert(routers[tool].attach(nullptr) == kResultOk && initial[tool].refs == 1);
                draft::IProjectSyncView* denied = nullptr;
                assert(initial[tool].capture(previous, &denied) == kResultFalse && !denied);
                retiredRequests[tool] = initial[tool].requests;
            }
            active = reopened;
        }
        const bool opening = index == 0 || index == reopenAt;
        const bool advances = !opening && revision != previous;
        for (int tool = 0; tool < 2; ++tool) {
            auto& source = active[tool];
            if (opening || advances) {
                source.revision = revision;
                source.json = view;
            }
            if (opening) {
                assert(routers[tool].attach(&source) == kResultOk);
            } else if (advances) {
                assert(revision == previous + 1);
                assert(routers[tool].deliver(routers[tool].stamp(revision)) == kResultOk);
            } else {
                assert(source.json == view);
            }
            if (index >= reopenAt) {
                assert(routers[tool].deliver(retired[tool]) == kResultFalse);
                assert(initial[tool].requests == retiredRequests[tool]);
            }
            if (index == reopenAt + 1) {
                source.staleReply = true;
                std::string observed = "unread";
                assert(draft::readToolProposal(*components[tool], request, observed) == kInternalError);
                assert(observed == "unread");
                source.staleReply = false;
            }
            const auto captures = source.captures;
            const auto requests = source.requests;
            for (int attempt = 0; attempt < 2; ++attempt) {
                std::string observed;
                assert(draft::readToolProposal(*components[tool], request, observed) == kResultOk && observed == view);
                assert(routers[tool].deliver(routers[tool].stamp(revision)) == kResultOk);
            }
            assert(source.captures == captures + (opening || advances));
            assert(source.requests == requests + (opening || advances));
            assert(source.requestedRevision == revision);
        }
        previous = revision;
    }
    for (int tool = 0; tool < 2; ++tool) {
        assert(initial[tool].captures == 6 && reopened[tool].captures == 4);
        assert(routers[tool].attach(nullptr) == kResultOk && reopened[tool].refs == 1);
    }
    std::cout << "Native saved typed parameter views: " << std::size(revisions)
              << " stages, 2 Tool instances, reopen and retired notices checked.\n";
}

void replayNativeParameterViews(
    const std::filesystem::path& directory, Vst::IComponent* const (&components)[2],
    ProjectNoticeRouter (&routers)[2], Source (&sources)[2], std::string_view request, NativeViewTrace trace) {
    Source narrowed;
    Source* editor = &sources[0];
    auto& watcher = sources[1];
    ProjectNoticeRouter::Notice retiredNotice{};
    uint64 current = 0;
    const auto readView = [&](int tool, const std::string& expected) {
        std::string observed;
        assert(draft::readToolProposal(*components[tool], request, observed) == kResultOk);
        assert(observed == expected);
    };
    constexpr uint64 parameterRevisions[]{1, 2, 3, 4, 4, 5, 6, 6};
    constexpr uint64 automationRevisions[]{1, 1, 1, 2, 2, 2, 3};
    constexpr uint64 rebasedRevisions[]{1, 2, 2, 3, 4, 4, 5};
    constexpr uint64 insertionRevisions[]{1, 1, 1, 2, 3, 4, 4, 5, 6, 7, 7, 7, 7};
    constexpr uint64 removalRevisions[]{1, 1, 1, 2, 3, 4, 4, 4, 5, 6, 7, 7};
    struct Config {
        const uint64* revisions;
        std::size_t stageCount;
        std::size_t narrowAt;
        int editorCaptures;
        int narrowedCaptures;
        int watcherCaptures;
        const char* label;
    };
    const Config configs[]{
        {parameterRevisions, std::size(parameterRevisions), 3, 4, 3, 7, "Native parameter views"},
        {automationRevisions, std::size(automationRevisions), 4, 2, 2, 4, "Native saved automation views"},
        {rebasedRevisions, std::size(rebasedRevisions), std::size(rebasedRevisions),
         5, 0, 6, "Native rebased automation views"},
        {insertionRevisions, std::size(insertionRevisions), std::size(insertionRevisions),
         7, 0, 8, "Native saved insertion views"},
        {removalRevisions, std::size(removalRevisions), std::size(removalRevisions),
         7, 0, 8, "Native saved removal views"},
    };
    assert(trace != NativeViewTrace::savedTypedParameter);
    const auto& config = configs[static_cast<int>(trace)];
    const auto stageCount = config.stageCount;
    const auto narrowAt = config.narrowAt;
    for (std::size_t index = 0; index < stageCount; ++index) {
        const auto stem = "stage-" + std::to_string(index);
        const auto revision = readRevision(directory / (stem + "-revision.txt"));
        assert(revision == config.revisions[index]);
        const auto editorView = readFixture(directory / (stem + "-editor.json"));
        const auto watcherView = readFixture(directory / (stem + "-watcher.json"));
        const bool advances = revision != current;
        if (index == 0) {
            editor->json = editorView;
            watcher.json = watcherView;
            assert(routers[0].attach(editor) == kResultOk);
            assert(routers[1].attach(&watcher) == kResultOk);
        } else if (advances) {
            assert(revision == current + 1);
            editor->revision = watcher.revision = revision;
            editor->json = index == narrowAt ? readFixture(directory / (stem + "-retiring-editor.json")) : editorView;
            watcher.json = watcherView;
            const auto beforeEditor = editor->captures;
            const auto beforeWatcher = watcher.captures;
            const auto editorNotice = routers[0].stamp(revision);
            const auto watcherNotice = routers[1].stamp(revision);
            assert(routers[0].deliver(watcherNotice) == kResultFalse);
            assert(routers[1].deliver(editorNotice) == kResultFalse);
            assert(routers[0].deliver(editorNotice) == kResultOk && routers[1].deliver(watcherNotice) == kResultOk);
            assert(editor->captures == beforeEditor && watcher.captures == beforeWatcher);
            if (revision == 2) {
                // A late snapshot labelled with the previous revision cannot
                // fill the pending view, even when the source already has new bytes.
                watcher.staleReply = true;
                std::string unchanged = "unread";
                assert(draft::readToolProposal(*components[1], request, unchanged) == kInternalError);
                assert(unchanged == "unread");
                watcher.staleReply = false;
            }
        }
        if (index == narrowAt) {
            readView(0, readFixture(directory / (stem + "-retiring-editor.json")));
            retiredNotice = routers[0].stamp(revision);
            editor->active = false;
            assert(routers[0].attach(&narrowed) == kResultOk && editor->refs == 1);
            draft::IProjectSyncView* denied = nullptr;
            assert(editor->capture(revision, &denied) == kResultFalse && !denied);
            editor = &narrowed;
            narrowed.revision = revision;
            narrowed.json = editorView;
        }
        current = revision;
        if (index >= narrowAt) assert(routers[0].deliver(retiredNotice) == kResultFalse);
        const auto editorReads = editor->captures;
        const auto watcherReads = watcher.captures;
        readView(0, editorView);
        readView(1, watcherView);
        const auto refreshesEditor = advances || index == narrowAt;
        assert(editor->captures == editorReads + refreshesEditor && watcher.captures == watcherReads + advances);
        for (auto& router : routers) assert(router.deliver(router.stamp(revision)) == kResultOk);
        readView(0, editorView);
        readView(1, watcherView);
        assert(editor->captures == editorReads + refreshesEditor && watcher.captures == watcherReads + advances);
    }
    assert(sources[0].captures == config.editorCaptures && narrowed.captures == config.narrowedCaptures &&
           watcher.captures == config.watcherCaptures);
    assert(routers[0].attach(nullptr) == kResultOk && editor->refs == 1);
    assert(routers[1].attach(nullptr) == kResultOk && watcher.refs == 1);
    std::cout << config.label << ": " << stageCount << " stages, 2 Tool instances, "
              << "committed views and late delivery checked.\n";
}

void runNative(const char* path, const SavedViews& views, const char* reloadDirectory = nullptr,
               const char* redoDirectory = nullptr, const char* walDirectory = nullptr, bool retryConflict = false,
               const char* parameterDirectory = nullptr, NativeViewTrace trace = NativeViewTrace::parameter) {
    assert(views.initialHarmony != views.savedHarmony && views.initialHarmony == views.undoneHarmony);
    HMODULE module = LoadLibraryA(path);
    assert(module);
    using Lifecycle = bool (*)();
    const auto init = reinterpret_cast<Lifecycle>(GetProcAddress(module, "InitDll"));
    const auto exit = reinterpret_cast<Lifecycle>(GetProcAddress(module, "ExitDll"));
    const auto getFactory = reinterpret_cast<GetFactoryProc>(GetProcAddress(module, "GetPluginFactory"));
    assert(init && exit && getFactory && init());
    auto* factory = getFactory();
    PClassInfo info{};
    assert(factory && factory->getClassInfo(0, &info) == kResultOk);
    Vst::IComponent* components[2]{};
    draft::IProjectSyncTool* tools[2]{};
    Source sources[2];
    const auto createTool = [&](Vst::IComponent*& component, draft::IProjectSyncTool*& tool) {
        void* raw = nullptr;
        assert(factory->createInstance(info.cid, INLINE_UID_OF(Vst::IComponent), &raw) == kResultOk);
        component = static_cast<Vst::IComponent*>(raw);
        assert(component->initialize(nullptr) == kResultOk);
        assert(component->queryInterface(draft::project_sync_tool_iid, &raw) == kResultOk);
        tool = static_cast<draft::IProjectSyncTool*>(raw);
    };
    for (int index = 0; index < 2; ++index) {
        sources[index].json = views.initialHarmony;
        createTool(components[index], tools[index]);
    }
    ProjectNoticeRouter routers[] = {ProjectNoticeRouter(*tools[0]), ProjectNoticeRouter(*tools[1])};
    constexpr std::string_view request =
        R"({"revision":1,"operation":"example.org/project-sync-fixture-read","target":"project","input":{}})";
    const auto finish = [&] {
        for (int index = 0; index < 2; ++index) {
            assert(routers[index].attach(nullptr) == kResultOk);
            std::string unused;
            assert(draft::readToolProposal(*components[index], request, unused) == kResultFalse);
            tools[index]->release();
            assert(components[index]->terminate() == kResultOk);
            components[index]->release();
        }
        factory->release();
        assert(exit());
        FreeLibrary(module);
    };
    if (parameterDirectory) {
        if (trace == NativeViewTrace::savedTypedParameter) {
            replaySavedTypedParameterViews(parameterDirectory, components, routers, sources, request);
        } else {
            replayNativeParameterViews(parameterDirectory, components, routers, sources, request, trace);
        }
        finish();
        return;
    }
    for (int index = 0; index < 2; ++index) {
        assert(routers[index].attach(&sources[index]) == kResultOk);
    }
    const auto checkScope = [&](int index, const Source& expected) {
        std::string observed;
        assert(draft::readToolProposal(*components[index], request, observed) == kResultOk);
        assert(observed == expected.json);
    };
    const auto check = [&](const Source& first, const Source& second) {
        checkScope(0, first);
        checkScope(1, second);
    };
    check(sources[0], sources[1]);
    for (auto& source : sources) {
        source.revision = 2;
        source.json = views.savedHarmony;
    }
    for (auto& router : routers) assert(router.deliver(router.stamp(2)) == kResultOk);
    for (const auto& source : sources) assert(source.captures == 1);
    check(sources[0], sources[1]);

    // Narrow only the first Tool while both Tools are at the saved edit.
    Source replacement;
    replacement.revision = 2;
    replacement.json = views.selectedNote;
    sources[0].active = false;
    assert(routers[0].attach(&replacement) == kResultOk && sources[0].refs == 1);
    check(replacement, sources[1]);
    replacement.revision = 3;
    sources[1].revision = 3;
    sources[1].json = views.undoneHarmony;
    for (auto& router : routers) {
        assert(router.deliver(router.stamp(3)) == kResultOk);
        assert(router.deliver(router.stamp(2)) == kResultOk);
        assert(router.deliver(router.stamp(3)) == kResultOk);
    }
    sources[1].staleReply = true;
    std::string rejected = "untouched";
    assert(draft::readToolProposal(*components[1], request, rejected) == kInternalError);
    assert(rejected == "untouched");
    sources[1].staleReply = false;
    check(replacement, sources[1]);
    check(replacement, sources[1]); // Duplicate notices do not cause another capture.
    assert(sources[0].captures == 2 && sources[1].captures == 4 && replacement.captures == 2);
    for (auto& source : sources) source.active = false;
    std::string observed;

    replacement.revision = 4;
    const auto queued = routers[0].stamp(replacement.revision);
    // Keep a reference to a view that was returned before revocation.
    draft::IProjectSyncView* oldView = nullptr;
    assert(replacement.capture(4, &oldView) == kResultOk && oldView);
    uint64 oldRevision = 0, oldLength = 0;
    assert(oldView->describe(&oldRevision, &oldLength) == kResultOk && oldRevision == 4);
    replacement.active = false;
    Source reopened;
    reopened.json = R"({"sections":[]})";
    assert(routers[0].attach(&reopened) == kResultOk && replacement.refs == 1);
    assert(routers[0].deliver(queued) == kResultFalse);
    draft::IProjectSyncView* denied = nullptr;
    assert(replacement.capture(4, &denied) == kResultFalse && !denied);
    assert(draft::readToolProposal(*components[0], request, observed) == kResultOk);
    assert(observed == reopened.json && reopened.captures == 1);
    oldView->release();

    reopened.revision = 2;
    reopened.json = views.sections;
    assert(routers[0].deliver(routers[0].stamp(2)) == kResultOk);
    assert(reopened.captures == 1);
    assert(draft::readToolProposal(*components[0], request, observed) == kResultOk);
    assert(observed == reopened.json && reopened.captures == 2);

    Source reloadSources[2];
    Source reboundSections;
    Source freshSections;
    Source reconnectedTitle;
    if (reloadDirectory) {
        const std::filesystem::path directory(reloadDirectory);
        const auto previousRevision = readRevision(directory / "discard-before-revision.txt");
        const auto savedRevision = readRevision(directory / "discard-saved-revision.txt");
        assert(savedRevision > previousRevision);
        reloadSources[0].json = readFixture(directory / "discard-before-title.json");
        reloadSources[1].json = readFixture(directory / "discard-before-notes.json");
        const auto title = readFixture(directory / "discard-saved-title.json");
        const auto notes = readFixture(directory / "discard-saved-notes.json");
        assert(title != reloadSources[0].json && notes == reloadSources[1].json && title != notes);
        for (int index = 0; index < 2; ++index) {
            reloadSources[index].revision = previousRevision;
            assert(routers[index].attach(&reloadSources[index]) == kResultOk);
        }
        check(reloadSources[0], reloadSources[1]);
        reloadSources[0].json = title;
        reloadSources[1].json = notes;
        for (int index = 0; index < 2; ++index) {
            auto& source = reloadSources[index];
            source.revision = savedRevision;
            assert(routers[index].deliver(routers[index].stamp(savedRevision)) == kResultOk);
            assert(routers[index].deliver(routers[index].stamp(previousRevision)) == kResultOk);
            assert(source.captures == 1);
            source.staleReply = true;
            std::string rejected = "untouched";
            assert(draft::readToolProposal(*components[index], request, rejected) == kInternalError);
            assert(rejected == "untouched" && source.requestedRevision == savedRevision);
            source.staleReply = false;
        }
        check(reloadSources[0], reloadSources[1]);
        check(reloadSources[0], reloadSources[1]);
        for (const auto& source : reloadSources) {
            assert(source.captures == 3 && source.requestedRevision == savedRevision);
        }

        // The old note read is already queued at the same revision as the new section grant.
        const auto queuedNote = routers[1].stamp(savedRevision);
        const auto queuedTitle = routers[0].stamp(savedRevision + 1);
        auto& oldNotes = reloadSources[1];
        draft::IProjectSyncView* queuedNotes = nullptr;
        assert(oldNotes.capture(savedRevision, &queuedNotes) == kResultOk && queuedNotes);
        uint64 queuedNoteRevision = 0, queuedNoteLength = 0;
        assert(queuedNotes->describe(&queuedNoteRevision, &queuedNoteLength) == kResultOk);
        assert(queuedNoteRevision == savedRevision && queuedNoteLength == notes.size());
        oldNotes.active = false;
        reboundSections.revision = savedRevision;
        reboundSections.json = readFixture(directory / "discard-rebound-sections.json");
        assert(reboundSections.json != notes && reboundSections.json != title);
        assert(routers[1].attach(&reboundSections) == kResultOk && oldNotes.refs == 1);
        assert(routers[1].deliver(queuedNote) == kResultFalse);
        assert(routers[0].deliver(queuedNote) == kResultFalse);
        assert(routers[1].deliver(queuedTitle) == kResultFalse);
        draft::IProjectSyncView* deniedNote = nullptr;
        assert(oldNotes.capture(savedRevision, &deniedNote) == kResultFalse && !deniedNote);
        check(reloadSources[0], reboundSections);
        assert(reloadSources[0].captures == 3 && reboundSections.captures == 1);
        queuedNotes->release();

        const auto editedRevision = readRevision(directory / "discard-edited-revision.txt");
        assert(editedRevision == savedRevision + 1);
        reloadSources[0].json = readFixture(directory / "discard-edited-title.json");
        assert(title != reloadSources[0].json);
        assert(reboundSections.json == readFixture(directory / "discard-edited-sections.json"));
        reloadSources[0].revision = editedRevision;
        reboundSections.revision = editedRevision;
        assert(queuedTitle.revision == editedRevision && routers[0].deliver(queuedTitle) == kResultOk);
        assert(routers[1].deliver(routers[1].stamp(editedRevision)) == kResultOk);
        check(reloadSources[0], reboundSections);
        assert(reloadSources[0].captures == 4 && reloadSources[0].requestedRevision == editedRevision);
        assert(reboundSections.captures == 2 && reboundSections.requestedRevision == editedRevision);
        // The manager saved the edit at the same project revision and issued no notice.
        check(reloadSources[0], reboundSections);
        assert(reloadSources[0].captures == 4 && reboundSections.captures == 2 && oldNotes.captures == 4);

        // A delayed notice from the saved session must not raise the new session's minimum.
        const auto previousSectionNotice = routers[1].stamp(editedRevision);
        reboundSections.active = false;
        assert(routers[1].attach(nullptr) == kResultOk && reboundSections.refs == 1);
        std::string detached = "untouched";
        assert(draft::readToolProposal(*components[1], request, detached) == kResultFalse);
        assert(detached == "untouched");
        freshSections.revision = readRevision(directory / "discard-reopened-revision.txt");
        freshSections.json = readFixture(directory / "discard-reopened-sections.json");
        assert(freshSections.revision == 1 && freshSections.json == reboundSections.json);
        assert(routers[1].attach(&freshSections) == kResultOk);
        assert(routers[1].deliver(previousSectionNotice) == kResultFalse);
        draft::IProjectSyncView* deniedSection = nullptr;
        assert(reboundSections.capture(editedRevision, &deniedSection) == kResultFalse && !deniedSection);
        check(reloadSources[0], freshSections);
        assert(reloadSources[0].captures == 4 && reboundSections.captures == 2);
        assert(freshSections.captures == 1 && freshSections.requestedRevision == 1);

        Vst::IComponent* unrelatedComponent = nullptr;
        draft::IProjectSyncTool* unrelatedTool = nullptr;
        createTool(unrelatedComponent, unrelatedTool);
        Source unrelatedSource;
        unrelatedSource.revision = readRevision(directory / "unrelated-before-revision.txt");
        unrelatedSource.json = readFixture(directory / "unrelated-before-title.json");
        const auto unrelatedInitial = unrelatedSource.json;
        ProjectNoticeRouter unrelated(*unrelatedTool);
        assert(unrelated.attach(&unrelatedSource) == kResultOk);
        assert(draft::readToolProposal(*unrelatedComponent, request, observed) == kResultOk);
        assert(observed == unrelatedInitial && unrelatedSource.captures == 1);

        const auto mainNotice = routers[0].stamp(editedRevision);
        assert(unrelated.deliver(mainNotice) == kResultFalse);
        const auto earlySections = routers[1].stamp(freshSections.revision + 1);
        const auto earlyUnrelated = unrelated.stamp(unrelatedSource.revision + 1);
        const auto readySectionsRevision = readRevision(directory / "discard-reopened-latest-revision.txt");
        freshSections.revision = earlySections.revision;
        assert(freshSections.json == readFixture(directory / "discard-reopened-latest-sections.json"));
        unrelatedSource.revision = readRevision(directory / "unrelated-edited-revision.txt");
        unrelatedSource.json = readFixture(directory / "unrelated-edited-title.json");
        assert(unrelatedSource.json != unrelatedInitial && unrelatedSource.json != reloadSources[0].json);
        const auto unrelatedNotice = unrelated.stamp(unrelatedSource.revision);
        const auto latestSections = routers[1].stamp(readySectionsRevision);
        assert(latestSections.revision == unrelatedNotice.revision);
        assert(earlySections.revision + 1 == latestSections.revision && earlyUnrelated.revision + 1 == unrelatedNotice.revision);
        assert(routers[0].deliver(unrelatedNotice) == kResultFalse);
        assert(routers[1].deliver(unrelatedNotice) == kResultFalse);
        assert(unrelated.deliver(latestSections) == kResultFalse);
        assert(routers[1].deliver(previousSectionNotice) == kResultFalse);
        assert(draft::readToolProposal(*unrelatedComponent, request, observed) == kResultOk);
        assert(observed == unrelatedInitial && unrelatedSource.captures == 1);

        // Mix new, delayed, duplicate and foreign notices before either Tool captures.
        assert(unrelated.deliver(unrelatedNotice) == kResultOk);
        assert(routers[1].deliver(latestSections) == kResultOk);
        assert(unrelated.deliver(earlyUnrelated) == kResultOk);
        assert(routers[1].deliver(earlySections) == kResultOk);
        assert(unrelated.deliver(unrelatedNotice) == kResultOk);
        assert(routers[1].deliver(latestSections) == kResultOk);
        assert(unrelatedSource.captures == 1 && freshSections.captures == 1);
        std::string waiting = "untouched";
        assert(draft::readToolProposal(*components[1], request, waiting) == kInternalError);
        assert(waiting == "untouched" && freshSections.captures == 1);
        assert(freshSections.requestedRevision == readySectionsRevision);

        assert(draft::readToolProposal(*unrelatedComponent, request, observed) == kResultOk);
        assert(observed == unrelatedSource.json && unrelatedSource.captures == 2);
        assert(unrelatedSource.requestedRevision == unrelatedSource.revision);

        // The delayed source can now satisfy the pending read without a new notice.
        assert(routers[1].deliver(earlySections) == kResultOk);
        freshSections.revision = readySectionsRevision;
        check(reloadSources[0], freshSections);
        assert(reloadSources[0].captures == 4 && freshSections.captures == 2);
        assert(freshSections.requestedRevision == freshSections.revision);
        assert(unrelated.deliver(earlyUnrelated) == kResultOk);
        assert(routers[1].deliver(earlySections) == kResultOk);
        assert(draft::readToolProposal(*unrelatedComponent, request, observed) == kResultOk);
        assert(observed == unrelatedSource.json && unrelatedSource.captures == 2);
        check(reloadSources[0], freshSections);
        assert(reloadSources[0].captures == 4 && freshSections.captures == 2);

        // Revoke a lagging attachment before its pending read can finish.
        const auto waitingRevision = readRevision(directory / "discard-reopened-pending-revision.txt");
        assert(waitingRevision == freshSections.revision + 1);
        const auto retiredNotice = routers[1].stamp(waitingRevision);
        assert(routers[1].deliver(retiredNotice) == kResultOk);
        waiting = "untouched";
        assert(draft::readToolProposal(*components[1], request, waiting) == kInternalError);
        assert(waiting == "untouched" && freshSections.requestedRevision == waitingRevision);
        assert(freshSections.captures == 2);
        freshSections.active = false;
        assert(routers[1].attach(nullptr) == kResultOk && freshSections.refs == 1);
        assert(routers[1].deliver(retiredNotice) == kResultFalse);

        reconnectedTitle.revision = readRevision(directory / "discard-reconnected-revision.txt");
        reconnectedTitle.json = readFixture(directory / "discard-reconnected-title.json");
        assert(reconnectedTitle.revision == 1 && reconnectedTitle.json != freshSections.json);
        assert(routers[1].attach(&reconnectedTitle) == kResultOk);
        freshSections.revision = waitingRevision;
        assert(routers[1].deliver(retiredNotice) == kResultFalse);
        draft::IProjectSyncView* retiredView = nullptr;
        assert(freshSections.capture(waitingRevision, &retiredView) == kResultFalse && !retiredView);
        check(reloadSources[0], reconnectedTitle);
        assert(reconnectedTitle.requestedRevision == 1 && reconnectedTitle.captures == 1);
        assert(reloadSources[0].captures == 4 && freshSections.captures == 2);
        assert(unrelatedSource.captures == 2);

        // The first edit on the replacement attachment must still be deliverable at revision 2.
        const auto reconnectedInitial = reconnectedTitle.json;
        reconnectedTitle.revision = readRevision(directory / "discard-reconnected-edited-revision.txt");
        reconnectedTitle.json = readFixture(directory / "discard-reconnected-edited-title.json");
        assert(reconnectedTitle.revision == 2 && reconnectedTitle.json != reconnectedInitial);
        const auto reconnectedNotice = routers[1].stamp(reconnectedTitle.revision);
        assert(routers[1].deliver(reconnectedNotice) == kResultOk);
        assert(routers[1].deliver(retiredNotice) == kResultFalse);
        assert(reconnectedTitle.captures == 1);
        check(reloadSources[0], reconnectedTitle);
        assert(reconnectedTitle.requestedRevision == 2 && reconnectedTitle.captures == 2);
        assert(routers[1].deliver(reconnectedNotice) == kResultOk);
        check(reloadSources[0], reconnectedTitle);
        assert(reconnectedTitle.captures == 2 && reloadSources[0].captures == 4);
        assert(draft::readToolProposal(*unrelatedComponent, request, observed) == kResultOk);
        assert(observed == unrelatedSource.json && unrelatedSource.captures == 2);

        assert(unrelated.attach(nullptr) == kResultOk && unrelatedSource.refs == 1);
        unrelatedTool->release();
        assert(unrelatedComponent->terminate() == kResultOk);
        unrelatedComponent->release();

        // Collect the proposal bytes on the same live Tool across a grant replacement.
        Source retiredHarmony;
        Source previewHarmony;
        Source currentHarmony;
        retiredHarmony.json = readFixture(directory / "reconnected-scale-harmony.json");
        previewHarmony.json = retiredHarmony.json;
        currentHarmony.json = retiredHarmony.json;
        const auto scaleRequest = readFixture(directory / "reconnected-scale-request.json");
        assert(routers[1].attach(&retiredHarmony) == kResultOk);
        const auto formerGrant = routers[1].stamp(1);
        requestProposal(*components[1], scaleRequest, directory / "retired-scale-proposal.json");
        retiredHarmony.active = false;
        assert(routers[1].attach(&previewHarmony) == kResultOk && retiredHarmony.refs == 1);
        assert(routers[1].deliver(formerGrant) == kResultFalse);
        const auto readOnlyGrant = routers[1].stamp(1);
        requestProposal(*components[1], scaleRequest, directory / "preview-scale-proposal.json");
        previewHarmony.active = false;
        assert(routers[1].attach(&currentHarmony) == kResultOk && previewHarmony.refs == 1);
        assert(routers[1].deliver(readOnlyGrant) == kResultFalse);
        requestProposal(*components[1], scaleRequest, directory / "replacement-scale-proposal.json");
        assert(routers[1].attach(nullptr) == kResultOk && currentHarmony.refs == 1);
    }
    if (redoDirectory) {
        const std::filesystem::path directory(redoDirectory);
        struct Stage { const char* name; uint64 revision; uint64 notice; };
        const Stage stages[] = {
            {"initial", 8, 0}, {"redo", 9, 9}, {"conflict", 9, 0}, {"retry", 9, 0},
            {"rejected-reload", 9, 0}, {"reload", 10, 10}, {"edit", 11, 11}, {"save", 11, 0},
            {"undo", 12, 12}, {"undo-save", 12, 0}, {"rejected-switch", 12, 0},
            {"retained-edit", 13, 13}, {"retained-save", 13, 0},
            {"retained-undo", 14, 14}, {"retained-undo-save", 14, 0},
            {"incomplete-projection", 14, 0}, {"projection-retry", 15, 15}, {"projection-save", 15, 0},
            {"undo-projection-failed", 15, 0}, {"projection-undo", 16, 16}, {"projection-undo-save", 16, 0},
            {"redo-projection-failed", 16, 0}, {"projection-redo", 17, 17}, {"projection-redo-save", 17, 0},
            {"restoration-undo", 18, 18}, {"restoration-undo-save", 18, 0},
        };
        enum class Replay { ordered, delayedNotice, laggingHarmony, revokeHarmony };
        const auto replay = [&](Replay mode, bool delayRetainedEdit = false) {
            const bool delayReloadNotice = mode != Replay::ordered;
            Source redoSources[2];
            Source replacementSections;
            Source* second = &redoSources[1];
            decltype(routers[0].stamp(1)) queuedReload[2]{};
            decltype(routers[0].stamp(1)) queuedEdit[2]{};
            std::string beforeEdit[2];
            int captures = 1;
            int capturesBeforeReplacement = 0;
            int rejectedUndoReplies = 0;
            for (const auto& stage : stages) {
                const std::string name(stage.name);
                const auto revision = readRevision(directory / (name + "-revision.txt"));
                const auto notice = readRevision(directory / (name + "-notice.txt"), true);
                assert(revision == stage.revision && notice == stage.notice);
                const bool lagging = notice == 11 && (mode == Replay::laggingHarmony || mode == Replay::revokeHarmony);
                redoSources[0].json = readFixture(directory / (name + "-title.json"));
                redoSources[0].revision = revision;
                if (!lagging) {
                    auto filename = name + "-harmony.json";
                    if (second == &replacementSections) {
                        if (name == "undo" || name == "undo-save") filename = "rebound-undo-sections.json";
                        else if (name == "save") filename = "rebound-edit-sections.json";
                        else filename = name + "-sections.json";
                    }
                    second->json = readFixture(directory / filename);
                    second->revision = revision;
                }

                if (delayReloadNotice && notice == 10) {
                    for (int index = 0; index < 2; ++index) queuedReload[index] = routers[index].stamp(notice);
                    continue;
                }
                if (delayRetainedEdit && name == "rejected-switch") {
                    beforeEdit[0] = redoSources[0].json;
                    beforeEdit[1] = second->json;
                }
                if (delayRetainedEdit && revision == 13) {
                    if (notice) {
                        assert(readFixture(directory / "retained-edit-harmony.json") !=
                               readFixture(directory / "rejected-switch-harmony.json"));
                        for (int index = 0; index < 2; ++index) queuedEdit[index] = routers[index].stamp(notice);
                    }
                    continue;
                }
                const bool undoFirst = delayRetainedEdit && notice == 14;
                if (undoFirst) assert(redoSources[0].json == beforeEdit[0] && second->json == beforeEdit[1]);
                for (int index = 0; index < 2; ++index) {
                    if (revision == stages[0].revision) {
                        assert(routers[index].attach(&redoSources[index]) == kResultOk);
                    } else if (notice) {
                        const auto current = routers[index].stamp(notice);
                        assert(routers[index].deliver(current) == kResultOk);
                        if (delayReloadNotice && notice == 11) {
                            assert(routers[index].deliver(queuedReload[index]) == kResultOk);
                            assert(routers[index].deliver(current) == kResultOk);
                        }
                        if (undoFirst) {
                            assert(routers[index].deliver(queuedEdit[index]) == kResultOk);
                            assert(routers[index].deliver(current) == kResultOk);
                        }
                    }
                }
                if (notice) ++captures;
                if (lagging) {
                    auto& harmony = redoSources[1];
                    assert(harmony.revision == 10 && harmony.captures == captures - 1);
                    const auto expectPending = [&]() {
                        std::string unchanged = "untouched";
                        assert(draft::readToolProposal(*components[1], request, unchanged) == kInternalError);
                        assert(unchanged == "untouched" && harmony.requestedRevision == revision);
                        assert(harmony.captures == captures - 1);
                    };
                    expectPending();
                    checkScope(0, redoSources[0]);
                    assert(redoSources[0].requestedRevision == revision && redoSources[0].captures == captures);
                    assert(routers[1].deliver(queuedReload[1]) == kResultOk);
                    expectPending();
                    if (mode == Replay::revokeHarmony) {
                        // Retire the grant while that read is still pending.
                        const auto retiredEdit = routers[1].stamp(notice);
                        harmony.active = false;
                        assert(routers[1].attach(nullptr) == kResultOk && harmony.refs == 1);
                        std::string closed = "untouched";
                        assert(draft::readToolProposal(*components[1], request, closed) == kResultFalse);
                        assert(closed == "untouched");
                        harmony.json = readFixture(directory / (name + "-harmony.json"));
                        harmony.revision = revision;
                        draft::IProjectSyncView* denied = nullptr;
                        assert(harmony.capture(revision, &denied) == kResultFalse && !denied);
                        assert(routers[1].deliver(retiredEdit) == kResultFalse);
                        replacementSections.revision = revision;
                        replacementSections.json = readFixture(directory / "rebound-edit-sections.json");
                        assert(replacementSections.json != harmony.json && replacementSections.json != redoSources[0].json);
                        assert(routers[1].attach(&replacementSections) == kResultOk);
                        assert(routers[1].deliver(retiredEdit) == kResultFalse);
                        second = &replacementSections;
                        capturesBeforeReplacement = captures - 1;
                    } else {
                        harmony.json = readFixture(directory / (name + "-harmony.json"));
                        harmony.revision = revision;
                    }
                }
                if (undoFirst) {
                    Source* undoSources[] = {&redoSources[0], second};
                    const char* editedViewFiles[] = {
                        "retained-edit-title.json",
                        second == &replacementSections ? "retained-edit-sections.json" : "retained-edit-harmony.json",
                    };
                    for (int index = 0; index < 2; ++index) {
                        auto& source = *undoSources[index];
                        const auto restored = source.json;
                        const auto priorCaptures = source.captures;
                        source.staleReply = true;
                        source.json = readFixture(directory / editedViewFiles[index]);
                        for (int reply = 0; reply < 2; ++reply) {
                            // First return the previous edit, then give the same old revision the restored payload.
                            std::string untouched = "untouched";
                            assert(draft::readToolProposal(*components[index], request, untouched) == kInternalError);
                            assert(untouched == "untouched" && source.requestedRevision == revision);
                            assert(source.captures == priorCaptures + reply + 1);
                            source.json = restored;
                        }
                        source.staleReply = false;
                    }
                    rejectedUndoReplies = 2;
                }
                check(redoSources[0], *second);
                if (delayReloadNotice && notice == 11) {
                    assert(routers[0].deliver(queuedReload[0]) == kResultOk);
                    assert(routers[1].deliver(queuedReload[1]) ==
                           (second == &replacementSections ? kResultFalse : kResultOk));
                }
                if (undoFirst) {
                    for (int index = 0; index < 2; ++index) {
                        assert(routers[index].deliver(queuedEdit[index]) == kResultOk);
                    }
                }
                check(redoSources[0], *second);
                const auto minimum = revision == stages[0].revision ? 1 : revision;
                const auto secondMinimum = second == &replacementSections && revision == 11 ? 1 : minimum;
                assert(redoSources[0].captures == captures + rejectedUndoReplies && redoSources[0].requestedRevision == minimum);
                assert(second->captures == captures - capturesBeforeReplacement + rejectedUndoReplies &&
                       second->requestedRevision == secondMinimum);
                if (second == &replacementSections) assert(redoSources[1].captures == capturesBeforeReplacement);
            }
            assert(routers[0].attach(nullptr) == kResultOk && redoSources[0].refs == 1);
            assert(routers[1].attach(nullptr) == kResultOk && second->refs == 1);
        };
        replay(Replay::ordered);
        replay(Replay::delayedNotice);
        replay(Replay::laggingHarmony);
        replay(Replay::revokeHarmony);
        replay(Replay::ordered, true);
        replay(Replay::revokeHarmony, true);

        const Stage branchStages[] = {
            {"branch-initial", 18, 0}, {"branch-edit-failed", 18, 0},
            {"branch-scale-redo", 19, 19}, {"branch-scale-undo", 20, 20},
            {"branch-velocity-edit", 21, 21}, {"branch-redo-rejected", 21, 0},
            {"branch-velocity-save", 21, 0}, {"branch-velocity-undo", 22, 22},
            {"branch-undo-save", 22, 0},
            {"handoff-redo", 23, 23}, {"handoff-redo-save", 23, 0}, {"handoff-external-save", 23, 0},
            {"handoff-local-undo", 24, 24}, {"handoff-save-conflict", 24, 0}, {"handoff-rejected-reload", 24, 0},
            {"handoff-confirmed-reload", 25, 25}, {"handoff-resumed-edit", 26, 26}, {"handoff-resumed-save", 26, 0},
        };
        Source branchSources[2];
        ProjectNoticeRouter::Notice retiredBranchNotices[2]{};
        int branchCaptures = 1;
        const auto initialNotes = readFixture(directory / "branch-initial-notes.json");
        const auto editedNotes = readFixture(directory / "branch-velocity-edit-notes.json");
        const auto initialTitle = readFixture(directory / "branch-initial-title.json");
        const auto reloadedTitle = readFixture(directory / "handoff-confirmed-reload-title.json");
        const auto resumedTitle = readFixture(directory / "handoff-resumed-edit-title.json");
        assert(initialNotes != editedNotes);
        assert(initialTitle != reloadedTitle && reloadedTitle != resumedTitle && initialTitle != resumedTitle);
        for (const auto& stage : branchStages) {
            const std::string name(stage.name);
            assert(readRevision(directory / (name + "-revision.txt")) == stage.revision);
            const auto notice = readRevision(directory / (name + "-notice.txt"), true);
            assert(notice == stage.notice);
            branchSources[0].json = readFixture(directory / (name + "-title.json"));
            branchSources[1].json = readFixture(directory / (name + "-notes.json"));
            const bool velocityEdited = stage.revision == 21 || stage.revision == 23 || stage.revision >= 25;
            const auto& expectedTitle = stage.revision < 25 ? initialTitle : stage.revision == 25 ? reloadedTitle : resumedTitle;
            assert(branchSources[0].json == expectedTitle);
            assert(branchSources[1].json == (velocityEdited ? editedNotes : initialNotes));
            for (int index = 0; index < 2; ++index) {
                auto& source = branchSources[index];
                source.revision = stage.revision;
                if (name == "branch-initial") {
                    assert(routers[index].attach(&source) == kResultOk);
                } else if (notice) {
                    assert(routers[index].deliver(routers[index].stamp(notice)) == kResultOk);
                }
                if (name == "branch-velocity-save") {
                    const std::string scope = index == 0 ? "title" : "notes";
                    const auto formerNotice = readRevision(directory / ("branch-reopen-" + scope + "-old-notice.txt"));
                    assert(formerNotice == stage.revision);
                    retiredBranchNotices[index] = routers[index].stamp(formerNotice);
                }
            }
            if (notice) ++branchCaptures;
            check(branchSources[0], branchSources[1]);
            check(branchSources[0], branchSources[1]);
            for (const auto& source : branchSources) {
                assert(source.captures == branchCaptures);
                assert(source.requestedRevision == (stage.revision == 18 ? 1 : stage.revision));
            }
        }
        Source reopenedBranch[2];
        for (int index = 0; index < 2; ++index) {
            const std::string scope = index == 0 ? "title" : "notes";
            const auto prefix = "branch-reopen-" + scope;
            reopenedBranch[index].revision = readRevision(directory / (prefix + "-revision.txt"));
            reopenedBranch[index].json = readFixture(directory / (prefix + ".json"));
            assert(reopenedBranch[index].revision == 1);
            branchSources[index].active = false;
            assert(routers[index].attach(&reopenedBranch[index]) == kResultOk && branchSources[index].refs == 1);
            assert(routers[index].deliver(retiredBranchNotices[index]) == kResultFalse);
        }
        assert(reopenedBranch[1].json == editedNotes);
        check(reopenedBranch[0], reopenedBranch[1]);
        for (int index = 0; index < 2; ++index) {
            assert(routers[index].deliver(retiredBranchNotices[index]) == kResultFalse);
        }
        check(reopenedBranch[0], reopenedBranch[1]);
        for (int index = 0; index < 2; ++index) {
            assert(reopenedBranch[index].captures == 1 && reopenedBranch[index].requestedRevision == 1);
            const std::string scope = index == 0 ? "title" : "notes";
            const auto prefix = "branch-reopen-" + scope + "-updated";
            auto& source = reopenedBranch[index];
            source.revision = readRevision(directory / (prefix + "-revision.txt"));
            const auto next = readFixture(directory / (prefix + ".json"));
            assert(source.revision == 2 && (next != source.json) == (index == 0));
            source.json = next;
            assert(routers[index].deliver(routers[index].stamp(source.revision)) == kResultOk);
            assert(routers[index].deliver(retiredBranchNotices[index]) == kResultFalse);
        }
        check(reopenedBranch[0], reopenedBranch[1]);
        check(reopenedBranch[0], reopenedBranch[1]);
        for (int index = 0; index < 2; ++index) {
            assert(reopenedBranch[index].captures == 2 && reopenedBranch[index].requestedRevision == 2);
            assert(branchSources[index].captures == branchCaptures);
            assert(routers[index].attach(nullptr) == kResultOk && reopenedBranch[index].refs == 1);
        }
    }
    if (walDirectory) {
        const std::filesystem::path directory(walDirectory);
        struct Stage { const char* name; uint64 revision; uint64 notice; };
        const Stage stages[] = {
            {"open", 1, 0}, {"edit", 2, 2}, {"edit-save", 2, 0},
            {"undo", 3, 3}, {"undo-save", 3, 0}, {"redo", 4, 4}, {"redo-save", 4, 0},
        };
        const auto originalTitle = readFixture(directory / "open-title.json");
        const auto editedTitle = readFixture(directory / "edit-title.json");
        const auto notes = readFixture(directory / "open-notes.json");
        assert(originalTitle != editedTitle && originalTitle != notes && editedTitle != notes);
        enum class WalReplay { ordered, delayedUndo, laggingNotes, narrowPendingNotes };
        const auto replayWal = [&](WalReplay mode) {
            Source walSources[2];
            ProjectNoticeRouter::Notice queuedUndo[2]{};
            uint64 lastDelivered = 1;
            int captures = 1;
            int rejectedNoteReplies = 0;
            for (const auto& stage : stages) {
                const std::string name(stage.name);
                assert(readRevision(directory / (name + "-revision.txt")) == stage.revision);
                const auto& title = stage.revision == 1 || stage.revision == 3 ? originalTitle : editedTitle;
                const bool holdUndo = mode == WalReplay::delayedUndo && stage.revision == 3;
                const bool releaseUndo = mode == WalReplay::delayedUndo && stage.notice == 4;
                const bool narrowNotes = mode == WalReplay::narrowPendingNotes && stage.notice == 4;
                const bool lagNotes = (mode == WalReplay::laggingNotes && stage.notice == 4) || narrowNotes;
                for (int index = 0; index < 2; ++index) {
                    auto& source = walSources[index];
                    const auto prefix = name + (index == 0 ? "-title" : "-notes");
                    const auto notice = readRevision(directory / (prefix + "-notice.txt"), true);
                    assert(notice == stage.notice);
                    source.json = readFixture(directory / (prefix + ".json"));
                    assert(source.json == (index == 0 ? title : notes));
                    if (!lagNotes || index == 0) source.revision = stage.revision;
                    if (stage.revision == 1) {
                        assert(routers[index].attach(&source) == kResultOk);
                    } else if (notice) {
                        const auto pending = routers[index].stamp(notice);
                        if (holdUndo) {
                            queuedUndo[index] = pending;
                        } else {
                            assert(routers[index].deliver(pending) == kResultOk);
                        }
                    }
                }
                if (stage.notice && !holdUndo) {
                    lastDelivered = stage.notice;
                    ++captures;
                }
                if (lagNotes) {
                    auto& noteSource = walSources[1];
                    assert(noteSource.revision == 3 && noteSource.captures == captures - 1);
                    checkScope(0, walSources[0]);
                    assert(walSources[0].captures == captures && walSources[0].requestedRevision == stage.revision);
                    const auto expectPendingNote = [&]() {
                        std::string observed = "untouched";
                        assert(draft::readToolProposal(*components[1], request, observed) == kInternalError);
                        assert(observed == "untouched" && noteSource.requestedRevision == stage.revision);
                    };
                    for (int attempt = 0; attempt < 2; ++attempt) {
                        expectPendingNote();
                        assert(noteSource.captures == captures - 1);
                    }
                    if (narrowNotes) {
                        const auto retired = routers[1].stamp(readRevision(directory / "narrowed-retired-notice.txt"));
                        assert(retired.revision == stage.revision);
                        const auto retiredRequests = noteSource.requests;
                        Source pitchOnly;
                        pitchOnly.revision = readRevision(directory / "narrowed-revision.txt");
                        pitchOnly.json = readFixture(directory / "narrowed-pitch.json");
                        assert(pitchOnly.revision == stage.revision && pitchOnly.json != notes);
                        noteSource.active = false;
                        assert(routers[1].attach(&pitchOnly) == kResultOk && noteSource.refs == 1);
                        assert(routers[1].deliver(retired) == kResultFalse);
                        noteSource.revision = stage.revision;
                        check(walSources[0], pitchOnly);
                        assert(routers[1].deliver(retired) == kResultFalse);
                        check(walSources[0], pitchOnly);
                        assert(pitchOnly.requests == 1 && pitchOnly.captures == 1 && pitchOnly.requestedRevision == 1);
                        assert(noteSource.requests == retiredRequests && noteSource.captures == captures - 1);
                        assert(walSources[0].captures == captures && walSources[0].requestedRevision == stage.revision);
                        const auto pitchView = pitchOnly.json;
                        const auto nextTitle = readFixture(directory / "narrowed-edit-title.json");
                        assert(nextTitle != editedTitle && nextTitle != originalTitle);
                        const auto freshTitle = readFixture(directory / "narrowed-fresh-edit-title.json");
                        assert(freshTitle != nextTitle && freshTitle != editedTitle && freshTitle != originalTitle);
                        const Stage followup[] = {
                            {"narrowed-retired-edit-denied", 4, 0}, {"narrowed-pitch-edit-denied", 4, 0},
                            {"narrowed-edit", 5, 5}, {"narrowed-edit-save", 5, 0}, {"narrowed-edit-replay-denied", 5, 0},
                            {"narrowed-fresh-edit", 6, 6}, {"narrowed-fresh-edit-save", 6, 0},
                        };
                        for (const auto& next : followup) {
                            const std::string phase(next.name);
                            assert(readRevision(directory / (phase + "-revision.txt")) == next.revision);
                            const auto& expectedTitle = next.revision == 4 ? editedTitle :
                                                        next.revision == 5 ? nextTitle : freshTitle;
                            const auto extraCaptures = static_cast<int>(next.revision - 4);
                            Source* activeSources[] = {&walSources[0], &pitchOnly};
                            for (int index = 0; index < 2; ++index) {
                                auto& source = *activeSources[index];
                                const auto prefix = phase + (index == 0 ? "-title" : "-note-pitch");
                                const auto notice = readRevision(directory / (prefix + "-notice.txt"), true);
                                assert(notice == next.notice);
                                source.revision = next.revision;
                                source.json = readFixture(directory / (prefix + ".json"));
                                assert(source.json == (index == 0 ? expectedTitle : pitchView));
                                if (notice) assert(routers[index].deliver(routers[index].stamp(notice)) == kResultOk);
                            }
                            assert(routers[1].deliver(retired) == kResultFalse);
                            check(walSources[0], pitchOnly);
                            check(walSources[0], pitchOnly);
                            assert(walSources[0].captures == captures + extraCaptures &&
                                   walSources[0].requestedRevision == next.revision);
                            assert(pitchOnly.captures == 1 + extraCaptures &&
                                   pitchOnly.requestedRevision == (extraCaptures ? next.revision : 1));
                            assert(noteSource.requests == retiredRequests);
                        }
                        Source reopened[2];
                        Source* former[] = {&walSources[0], &pitchOnly};
                        ProjectNoticeRouter::Notice retiredReconnect[2]{};
                        int formerRequests[2]{};
                        for (int index = 0; index < 2; ++index) {
                            const std::string prefix = index == 0 ? "reopened-title" : "reopened-note-pitch";
                            retiredReconnect[index] = routers[index].stamp(
                                readRevision(directory / (prefix + "-retired-notice.txt")));
                            assert(retiredReconnect[index].revision == former[index]->revision);
                            reopened[index].revision = readRevision(directory / (prefix + "-revision.txt"));
                            reopened[index].json = readFixture(directory / (prefix + ".json"));
                            assert(reopened[index].revision == 1 && reopened[index].json == former[index]->json);
                            formerRequests[index] = former[index]->requests;
                            former[index]->active = false;
                            assert(routers[index].attach(&reopened[index]) == kResultOk && former[index]->refs == 1);
                            assert(routers[index].deliver(retiredReconnect[index]) == kResultFalse);
                        }
                        check(reopened[0], reopened[1]);
                        for (int index = 0; index < 2; ++index) {
                            assert(routers[index].deliver(retiredReconnect[index]) == kResultFalse);
                        }
                        check(reopened[0], reopened[1]);
                        for (int index = 0; index < 2; ++index) {
                            assert(reopened[index].captures == 1 && reopened[index].requestedRevision == 1);
                            assert(former[index]->requests == formerRequests[index]);
                        }
                        const auto reopenedTitle = readFixture(directory / "reopened-edit-title.json");
                        assert(reopenedTitle != freshTitle);
                        const auto unsavedTitle = readFixture(directory / "reopened-conflict-local-edit-title.json");
                        const auto winningTitle = readFixture(directory / "reopened-conflict-reloaded-title.json");
                        const auto resumedTitle = readFixture(directory / "reopened-conflict-resumed-edit-title.json");
                        const auto interveningTitle = retryConflict ?
                            readFixture(directory / "reopened-retry-conflict-reloaded-title.json") : std::string{};
                        const auto finalTitle = retryConflict ?
                            readFixture(directory / "reopened-retry-conflict-edited-title.json") : std::string{};
                        assert(unsavedTitle != winningTitle && unsavedTitle != reopenedTitle && winningTitle != reopenedTitle);
                        assert(resumedTitle != winningTitle && resumedTitle != unsavedTitle);
                        assert(!retryConflict || (interveningTitle != resumedTitle && finalTitle != interveningTitle));
                        const std::string* reopenedTitles[] = {
                            &freshTitle, &reopenedTitle, &unsavedTitle, &winningTitle, &resumedTitle, &interveningTitle, &finalTitle,
                            &interveningTitle, &finalTitle, &finalTitle,
                        };
                        const Stage reopenedStages[] = {
                            {"retired-edit-denied", 1, 0}, {"edit", 2, 2}, {"edit-save", 2, 0},
                            {"conflict-local-edit", 3, 3}, {"conflict-save-denied", 3, 0}, {"conflict-reloaded", 4, 4},
                            {"conflict-resumed-edit", 5, 5}, {"conflict-resumed-save-failed", 5, 0},
                            {retryConflict ? "conflict-resumed-retry-denied" : "conflict-resumed-save", 5, 0},
                            {"retry-conflict-reloaded", 6, 6}, {"retry-conflict-edited", 7, 7}, {"retry-conflict-saved", 7, 0},
                            {"retry-conflict-undo", 8, 8}, {"retry-conflict-undo-save", 8, 0},
                            {"retry-conflict-redo", 9, 9}, {"retry-conflict-redo-save", 9, 0},
                            {"retry-conflict-velocity-denied", 9, 0},
                            {"retry-conflict-velocity", 10, 10}, {"retry-conflict-velocity-save", 10, 0},
                        };
                        for (const auto& next : reopenedStages) {
                            if (!retryConflict && next.revision > 5) break;
                            const auto phase = std::string("reopened-") + next.name;
                            assert(readRevision(directory / (phase + "-revision.txt")) == next.revision);
                            for (int index = 0; index < 2; ++index) {
                                auto& source = reopened[index];
                                const auto prefix = phase + (index == 0 ? "-title" : "-note-pitch");
                                const auto notice = readRevision(directory / (prefix + "-notice.txt"), true);
                                assert(notice == next.notice);
                                source.revision = next.revision;
                                source.json = readFixture(directory / (prefix + ".json"));
                                const auto& expectedTitle = *reopenedTitles[next.revision - 1];
                                assert(source.json == (index == 0 ? expectedTitle : pitchView));
                                if (notice) assert(routers[index].deliver(routers[index].stamp(notice)) == kResultOk);
                                assert(routers[index].deliver(retiredReconnect[index]) == kResultFalse);
                            }
                            check(reopened[0], reopened[1]);
                            check(reopened[0], reopened[1]);
                            for (int index = 0; index < 2; ++index) {
                                assert(reopened[index].captures == static_cast<int>(next.revision) &&
                                       reopened[index].requestedRevision == next.revision);
                                assert(former[index]->requests == formerRequests[index]);
                            }
                        }
                        if (retryConflict) {
                            constexpr const char* scopes[] = {"notes", "note-pitch"};
                            Source savedNotes;
                            savedNotes.revision = reopened[1].revision;
                            savedNotes.json = readFixture(directory / "velocity-session-notes.json");
                            assert(routers[0].attach(&savedNotes) == kResultOk && reopened[0].refs == 1);
                            assert(routers[0].deliver(routers[0].stamp(savedNotes.revision)) == kResultOk);
                            check(savedNotes, reopened[1]);

                            Source fresh[2];
                            Source* previous[] = {&savedNotes, &reopened[1]};
                            ProjectNoticeRouter::Notice delayed[2]{};
                            int previousRequests[2]{};
                            for (int index = 0; index < 2; ++index) {
                                const auto prefix = std::string("velocity-reopen-") + scopes[index];
                                delayed[index] = routers[index].stamp(readRevision(directory / (prefix + "-retired-notice.txt")));
                                assert(delayed[index].revision == previous[index]->revision);
                                fresh[index].revision = readRevision(directory / (prefix + "-revision.txt"));
                                fresh[index].json = readFixture(directory / (prefix + ".json"));
                                assert(fresh[index].revision == 1 && fresh[index].json == previous[index]->json);
                                previousRequests[index] = previous[index]->requests;
                                previous[index]->active = false;
                                if (index == 0) fresh[index].revision = 0; // The new note snapshot is not ready yet.
                                assert(routers[index].attach(&fresh[index]) == kResultOk && previous[index]->refs == 1);
                                assert(routers[index].deliver(delayed[index]) == kResultFalse);
                            }
                            for (int attempt = 1; attempt <= 2; ++attempt) {
                                std::string observed = "untouched";
                                assert(draft::readToolProposal(*components[0], request, observed) == kInternalError);
                                assert(observed == "untouched" && fresh[0].requests == attempt);
                                assert(fresh[0].captures == 0 && fresh[0].requestedRevision == 1);
                                checkScope(1, fresh[1]);
                                assert(fresh[1].captures == 1 && fresh[1].requestedRevision == 1);
                                assert(routers[0].deliver(delayed[0]) == kResultFalse);
                            }
                            fresh[0].revision = 1;
                            check(fresh[0], fresh[1]);
                            for (int index = 0; index < 2; ++index) {
                                assert(routers[index].deliver(delayed[index]) == kResultFalse);
                            }
                            check(fresh[0], fresh[1]);
                            for (int index = 0; index < 2; ++index) {
                                assert(fresh[index].captures == 1 && fresh[index].requestedRevision == 1);
                                assert(previous[index]->requests == previousRequests[index]);
                                const auto prefix = std::string("velocity-reopen-") + scopes[index];
                                fresh[index].revision = readRevision(directory / (prefix + "-edit-revision.txt"));
                                assert(fresh[index].revision == 2);
                                assert(readFixture(directory / (prefix + "-edit.json")) == fresh[index].json);
                                assert(routers[index].deliver(routers[index].stamp(fresh[index].revision)) == kResultOk);
                                assert(routers[index].deliver(delayed[index]) == kResultFalse);
                            }
                            check(fresh[0], fresh[1]);
                            for (int index = 0; index < 2; ++index) {
                                assert(routers[index].deliver(routers[index].stamp(2)) == kResultOk);
                            }
                            check(fresh[0], fresh[1]);
                            for (int index = 0; index < 2; ++index) {
                                assert(fresh[index].captures == 2 && fresh[index].requestedRevision == 2);
                                assert(previous[index]->requests == previousRequests[index]);
                            }
                            const Stage history[] = {
                                {"undo", 3, 3}, {"undo-save", 3, 0}, {"redo", 4, 4}, {"redo-save", 4, 0},
                                {"native-velocity-denied", 4, 0}, {"native-velocity", 5, 5}, {"native-velocity-save", 5, 0},
                            };
                            for (const auto& next : history) {
                                for (int index = 0; index < 2; ++index) {
                                    const auto prefix = std::string("velocity-reopen-") + scopes[index] + "-" + next.name;
                                    const auto notice = readRevision(directory / (prefix + "-notice.txt"), true);
                                    assert(notice == next.notice);
                                    const auto view = readFixture(directory / (prefix + ".json"));
                                    if (index == 0 && next.revision == 5 && notice) {
                                        assert(view != fresh[index].json);
                                        fresh[index].json = view;
                                    } else {
                                        assert(view == fresh[index].json);
                                    }
                                    fresh[index].revision = next.revision;
                                    if (notice) assert(routers[index].deliver(routers[index].stamp(notice)) == kResultOk);
                                    assert(routers[index].deliver(delayed[index]) == kResultFalse);
                                }
                                check(fresh[0], fresh[1]);
                                for (int index = 0; index < 2; ++index) {
                                    assert(fresh[index].captures == static_cast<int>(next.revision));
                                    assert(fresh[index].requestedRevision == next.revision);
                                    assert(previous[index]->requests == previousRequests[index]);
                                }
                                if (std::string_view(next.name) == "redo-save") {
                                    requestProposal(*components[0], readFixture(directory / "velocity-after-reopen-redo-request.json"),
                                                    directory / "velocity-after-reopen-redo-proposal.json");
                                    assert(fresh[0].captures == 4 && fresh[1].captures == 4);
                                }
                            }
                            for (int index = 0; index < 2; ++index) {
                                assert(routers[index].attach(nullptr) == kResultOk && fresh[index].refs == 1);
                            }
                            return;
                        }
                        for (int index = 0; index < 2; ++index) {
                            assert(routers[index].attach(nullptr) == kResultOk && reopened[index].refs == 1);
                        }
                        return;
                    }
                    // Retry the pending read once the note source publishes Redo, with no new notice.
                    noteSource.revision = stage.revision;
                    // The old and new note views have identical bytes. Only the revision distinguishes them.
                    noteSource.staleReply = true;
                    expectPendingNote();
                    ++rejectedNoteReplies;
                    assert(noteSource.captures == captures - 1 + rejectedNoteReplies);
                    noteSource.staleReply = false;
                }
                if (holdUndo) {
                    // The newer snapshot is available from the host, but its notice is still queued.
                    for (int index = 0; index < 2; ++index) {
                        std::string observed;
                        assert(draft::readToolProposal(*components[index], request, observed) == kResultOk);
                        assert(observed == (index == 0 ? editedTitle : notes));
                    }
                } else {
                    check(walSources[0], walSources[1]);
                    if (releaseUndo) {
                        for (int index = 0; index < 2; ++index) {
                            assert(routers[index].deliver(queuedUndo[index]) == kResultOk);
                            assert(routers[index].deliver(routers[index].stamp(stage.notice)) == kResultOk);
                        }
                    }
                    check(walSources[0], walSources[1]);
                }
                assert(walSources[0].captures == captures && walSources[0].requestedRevision == lastDelivered);
                assert(walSources[1].captures == captures + rejectedNoteReplies &&
                       walSources[1].requestedRevision == lastDelivered);
            }
            for (int index = 0; index < 2; ++index) {
                assert(routers[index].attach(nullptr) == kResultOk && walSources[index].refs == 1);
            }
        };
        replayWal(WalReplay::ordered);
        replayWal(WalReplay::delayedUndo);
        replayWal(WalReplay::laggingNotes);
        replayWal(WalReplay::narrowPendingNotes);
    }
    finish();
    for (const auto& source : sources) assert(source.refs == 1);
    assert(replacement.refs == 1);
    assert(reopened.refs == 1);
    for (const auto& source : reloadSources) assert(source.refs == 1);
    assert(reboundSections.refs == 1);
    assert(freshSections.refs == 1);
    assert(reconnectedTitle.refs == 1);
}
#endif

int main(int argc, char** argv) {
    verifyNoticeRouting();
#ifdef _WIN32
    assert(argc <= 4);
    if (argc == 4 && std::string_view(argv[3]) == "--redo-sync") {
        runNative(argv[1], {}, nullptr, argv[2]);
    } else if (argc == 4 && std::string_view(argv[3]) == "--wal-sync") {
        runNative(argv[1], {}, nullptr, nullptr, argv[2]);
    } else if (argc == 4 && std::string_view(argv[3]) == "--wal-sync-retry-conflict") {
        runNative(argv[1], {}, nullptr, nullptr, argv[2], true);
    } else if (argc == 4 && std::string_view(argv[3]) == "--parameter-sync") {
        runNative(argv[1], {}, nullptr, nullptr, nullptr, false, argv[2]);
    } else if (argc == 4 && std::string_view(argv[3]) == "--saved-automation-sync") {
        runNative(argv[1], {}, nullptr, nullptr, nullptr, false, argv[2], NativeViewTrace::savedAutomation);
    } else if (argc == 4 && std::string_view(argv[3]) == "--rebased-automation-sync") {
        runNative(argv[1], {}, nullptr, nullptr, nullptr, false, argv[2], NativeViewTrace::rebasedAutomation);
    } else if (argc == 4 && std::string_view(argv[3]) == "--saved-typed-parameter-sync") {
        runNative(argv[1], {}, nullptr, nullptr, nullptr, false, argv[2], NativeViewTrace::savedTypedParameter);
    } else if (argc == 4 && std::string_view(argv[3]) == "--saved-insertion-sync") {
        runNative(argv[1], {}, nullptr, nullptr, nullptr, false, argv[2], NativeViewTrace::savedInsertion);
    } else if (argc == 4 && std::string_view(argv[3]) == "--saved-removal-sync") {
        runNative(argv[1], {}, nullptr, nullptr, nullptr, false, argv[2], NativeViewTrace::savedRemoval);
    } else if (argc >= 2) {
        assert(argc != 4 || std::string_view(argv[3]) == "--discard-reload");
        runNative(argv[1], argc >= 3 ? readSavedViews(argv[2]) : SavedViews{}, argc == 4 ? argv[2] : nullptr);
    }
#else
    (void)argc;
    (void)argv;
#endif
    Source source;
    Source secondSource;
    Source unrelated;
    Tool tool;
    Tool second;
    Tool other;
    void* iface = nullptr;
    assert(tool.queryInterface(draft::project_sync_tool_iid, &iface) == kResultOk);
    auto* sync = static_cast<draft::IProjectSyncTool*>(iface);
    assert(sync->setProjectSyncSource(&source) == kResultOk && source.refs == 2);
    assert(second.setProjectSyncSource(&secondSource) == kResultOk && secondSource.refs == 2);
    assert(other.setProjectSyncSource(&unrelated) == kResultOk);
    tool.refresh();
    second.refresh();
    other.refresh();
    draft::IProjectSyncView* held = nullptr;
    assert(source.capture(1, &held) == kResultOk);

    source.revision = 2;
    source.json = R"({"harmony":["A minor"]})";
    secondSource.revision = source.revision;
    secondSource.json = source.json;
    assert(sync->projectChanged(2) == kResultOk);
    assert(second.projectChanged(2) == kResultOk);
    assert(source.captures == 2 && tool.applied == 1 && other.applied == 1);
    tool.refresh();
    second.refresh();
    assert(tool.json == source.json && second.json == source.json && other.json == unrelated.json);

    uint64 revision = 0, size = 0;
    assert(held->describe(&revision, &size) == kResultOk && revision == 1);
    char guard = 'x';
    assert(held->copy(size, &guard, 1) == kInvalidArgument && guard == 'x');
    held->release();

    source.revision = 3;
    source.json = unrelated.json;
    assert(sync->projectChanged(3) == kResultOk);
    assert(sync->projectChanged(2) == kResultOk);
    tool.refresh();
    assert(tool.applied == 3 && tool.json == unrelated.json);
    source.active = false;
    assert(source.capture(3, &held) == kResultFalse && !held);
    assert(sync->setProjectSyncSource(nullptr) == kResultOk);
    assert(second.setProjectSyncSource(nullptr) == kResultOk);
    assert(other.setProjectSyncSource(nullptr) == kResultOk);
    assert(source.refs == 1 && secondSource.refs == 1 && unrelated.refs == 1);
    assert(sync->projectChanged(3) == kInvalidArgument);
    sync->release();
    assert(tool.refs == 1);
}
