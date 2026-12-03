#include "ostf/tools_project_sync_vst3_draft.hpp"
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
#include <string>
#include <utility>

using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;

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
    int captures = 0;
    bool active = true;
    bool staleReply = false;
    std::string json = R"({"harmony":[]})";
    tresult PLUGIN_API capture(uint64 minimum, draft::IProjectSyncView** result) override {
        if (!result) return kInvalidArgument;
        *result = nullptr;
        if (!active || minimum == 0 || minimum > revision) return kResultFalse;
        ++captures;
        requestedRevision = minimum;
        *result = new View(staleReply ? revision - 1 : revision, json);
        return kResultOk;
    }
};

class Tool final : public Component<draft::IProjectSyncTool, draft::project_sync_tool_iid> {
public:
    tresult PLUGIN_API setProjectSyncSource(draft::IProjectSyncSource* next) override {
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
private:
    draft::IProjectSyncSource* source_ = nullptr;
};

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

uint64 readRevision(const std::filesystem::path& path) {
    const auto text = readFixture(path);
    assert(text.find_first_not_of("0123456789") == std::string::npos);
    const auto revision = std::stoull(text);
    assert(revision > 0);
    return revision;
}

void runNative(const char* path, const SavedViews& views, const char* reloadDirectory = nullptr) {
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
    for (int index = 0; index < 2; ++index) {
        sources[index].json = views.initialHarmony;
        void* raw = nullptr;
        assert(factory->createInstance(info.cid, INLINE_UID_OF(Vst::IComponent), &raw) == kResultOk);
        components[index] = static_cast<Vst::IComponent*>(raw);
        assert(components[index]->initialize(nullptr) == kResultOk);
        assert(components[index]->queryInterface(draft::project_sync_tool_iid, &raw) == kResultOk);
        tools[index] = static_cast<draft::IProjectSyncTool*>(raw);
        assert(tools[index]->setProjectSyncSource(&sources[index]) == kResultOk);
    }
    constexpr std::string_view request =
        R"({"revision":1,"operation":"example.org/project-sync-fixture-read","target":"project","input":{}})";
    const auto check = [&](const Source& first, const Source& second) {
        const Source* expected[] = {&first, &second};
        for (int index = 0; index < 2; ++index) {
            std::string observed;
            assert(draft::readToolProposal(*components[index], request, observed) == kResultOk);
            assert(observed == expected[index]->json);
        }
    };
    check(sources[0], sources[1]);
    for (auto& source : sources) {
        source.revision = 2;
        source.json = views.savedHarmony;
    }
    for (auto* tool : tools) assert(tool->projectChanged(2) == kResultOk);
    for (const auto& source : sources) assert(source.captures == 1);
    check(sources[0], sources[1]);

    // Narrow only the first Tool while both Tools are at the saved edit.
    Source replacement;
    replacement.revision = 2;
    replacement.json = views.selectedNote;
    sources[0].active = false;
    assert(tools[0]->setProjectSyncSource(&replacement) == kResultOk && sources[0].refs == 1);
    check(replacement, sources[1]);
    replacement.revision = 3;
    sources[1].revision = 3;
    sources[1].json = views.undoneHarmony;
    for (auto* tool : tools) {
        assert(tool->projectChanged(3) == kResultOk);
        assert(tool->projectChanged(2) == kResultOk);
        assert(tool->projectChanged(3) == kResultOk);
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

    // The host control queue tags a notice with the attachment that produced it.
    uint64 attachment = 1;
    const auto queuedAttachment = attachment;
    replacement.revision = 4;
    const auto queuedRevision = replacement.revision;
    const auto deliver = [&](uint64 candidateAttachment, uint64 revision) {
        if (candidateAttachment != attachment) return false;
        assert(tools[0]->projectChanged(revision) == kResultOk);
        return true;
    };
    // Keep a reference to a view that was returned before revocation.
    draft::IProjectSyncView* oldView = nullptr;
    assert(replacement.capture(4, &oldView) == kResultOk && oldView);
    uint64 oldRevision = 0, oldLength = 0;
    assert(oldView->describe(&oldRevision, &oldLength) == kResultOk && oldRevision == 4);
    replacement.active = false;
    Source reopened;
    reopened.json = R"({"sections":[]})";
    assert(tools[0]->setProjectSyncSource(&reopened) == kResultOk && replacement.refs == 1);
    ++attachment;
    assert(!deliver(queuedAttachment, queuedRevision));
    draft::IProjectSyncView* denied = nullptr;
    assert(replacement.capture(4, &denied) == kResultFalse && !denied);
    assert(draft::readToolProposal(*components[0], request, observed) == kResultOk);
    assert(observed == reopened.json && reopened.captures == 1);
    oldView->release();

    reopened.revision = 2;
    reopened.json = views.sections;
    assert(deliver(attachment, 2));
    assert(reopened.captures == 1);
    assert(draft::readToolProposal(*components[0], request, observed) == kResultOk);
    assert(observed == reopened.json && reopened.captures == 2);

    Source reloadSources[2];
    Source reboundSections;
    Source freshSections;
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
            assert(tools[index]->setProjectSyncSource(&reloadSources[index]) == kResultOk);
        }
        check(reloadSources[0], reloadSources[1]);
        reloadSources[0].json = title;
        reloadSources[1].json = notes;
        for (int index = 0; index < 2; ++index) {
            auto& source = reloadSources[index];
            source.revision = savedRevision;
            assert(tools[index]->projectChanged(savedRevision) == kResultOk);
            assert(tools[index]->projectChanged(previousRevision) == kResultOk);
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
        uint64 noteAttachment = 1;
        const auto queuedNoteAttachment = noteAttachment;
        auto& oldNotes = reloadSources[1];
        draft::IProjectSyncView* queuedNotes = nullptr;
        assert(oldNotes.capture(savedRevision, &queuedNotes) == kResultOk && queuedNotes);
        uint64 queuedNoteRevision = 0, queuedNoteLength = 0;
        assert(queuedNotes->describe(&queuedNoteRevision, &queuedNoteLength) == kResultOk);
        assert(queuedNoteRevision == savedRevision && queuedNoteLength == notes.size());
        const auto deliverNoteNotice = [&](uint64 candidateAttachment, uint64 revision) {
            if (candidateAttachment != noteAttachment) return false;
            assert(tools[1]->projectChanged(revision) == kResultOk);
            return true;
        };
        oldNotes.active = false;
        reboundSections.revision = savedRevision;
        reboundSections.json = readFixture(directory / "discard-rebound-sections.json");
        assert(reboundSections.json != notes && reboundSections.json != title);
        assert(tools[1]->setProjectSyncSource(&reboundSections) == kResultOk && oldNotes.refs == 1);
        ++noteAttachment;
        assert(!deliverNoteNotice(queuedNoteAttachment, queuedNoteRevision));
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
        assert(tools[0]->projectChanged(editedRevision) == kResultOk);
        assert(deliverNoteNotice(noteAttachment, editedRevision));
        check(reloadSources[0], reboundSections);
        assert(reloadSources[0].captures == 4 && reloadSources[0].requestedRevision == editedRevision);
        assert(reboundSections.captures == 2 && reboundSections.requestedRevision == editedRevision);
        // The manager saved the edit at the same project revision and issued no notice.
        check(reloadSources[0], reboundSections);
        assert(reloadSources[0].captures == 4 && reboundSections.captures == 2 && oldNotes.captures == 4);

        // A delayed notice from the saved session must not raise the new session's minimum.
        const auto previousSectionAttachment = noteAttachment;
        reboundSections.active = false;
        assert(tools[1]->setProjectSyncSource(nullptr) == kResultOk && reboundSections.refs == 1);
        std::string detached = "untouched";
        assert(draft::readToolProposal(*components[1], request, detached) == kResultFalse);
        assert(detached == "untouched");
        freshSections.revision = readRevision(directory / "discard-reopened-revision.txt");
        freshSections.json = readFixture(directory / "discard-reopened-sections.json");
        assert(freshSections.revision == 1 && freshSections.json == reboundSections.json);
        assert(tools[1]->setProjectSyncSource(&freshSections) == kResultOk);
        ++noteAttachment;
        assert(!deliverNoteNotice(previousSectionAttachment, editedRevision));
        draft::IProjectSyncView* deniedSection = nullptr;
        assert(reboundSections.capture(editedRevision, &deniedSection) == kResultFalse && !deniedSection);
        check(reloadSources[0], freshSections);
        assert(reloadSources[0].captures == 4 && reboundSections.captures == 2);
        assert(freshSections.captures == 1 && freshSections.requestedRevision == 1);
    }
    for (int index = 0; index < 2; ++index) {
        assert(tools[index]->setProjectSyncSource(nullptr) == kResultOk);
        std::string unused;
        assert(draft::readToolProposal(*components[index], request, unused) == kResultFalse);
        tools[index]->release();
        assert(components[index]->terminate() == kResultOk);
        components[index]->release();
    }
    for (const auto& source : sources) assert(source.refs == 1);
    assert(replacement.refs == 1);
    assert(reopened.refs == 1);
    for (const auto& source : reloadSources) assert(source.refs == 1);
    assert(reboundSections.refs == 1);
    assert(freshSections.refs == 1);
    factory->release();
    assert(exit());
    FreeLibrary(module);
}
#endif

int main(int argc, char** argv) {
#ifdef _WIN32
    assert(argc <= 4);
    assert(argc != 4 || std::string_view(argv[3]) == "--discard-reload");
    if (argc >= 2) runNative(argv[1], argc >= 3 ? readSavedViews(argv[2]) : SavedViews{}, argc == 4 ? argv[2] : nullptr);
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
