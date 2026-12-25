// SPDX-License-Identifier: MIT
// Offline control-thread example. All process calls are quiescent during a swap.
#pragma once
#include <clap/clap.h>
#include <algorithm>
#include <cstring>
#include <memory>
#include <vector>

namespace ostf_example {
using Bytes = std::vector<unsigned char>;
struct Source { const Bytes &bytes; size_t pos=0; };
inline bool load(const clap_plugin_t *p,const clap_plugin_state_t *state,const Bytes &bytes) {
    Source src{bytes};
    clap_istream_t stream{&src, [](const clap_istream_t *s,void *dst,uint64_t n)->int64_t {
        auto &r=*static_cast<Source *>(s->ctx);
        if (r.pos==r.bytes.size() || !n) return 0;
        size_t size=std::min<size_t>({n, 137, r.bytes.size()-r.pos});
        std::copy_n(r.bytes.data()+r.pos,size,static_cast<unsigned char *>(dst));
        r.pos+=size;
        return size;
    }};
    return state->load(p,&stream);
}

struct PreparedVoice {
    const clap_plugin_t *plugin;
    uint32_t host_rate=0;
    unsigned char extent[16]{};
    bool activated=false, started=false;
    explicit PreparedVoice(const clap_plugin_t *p): plugin(p) {}
    PreparedVoice(const PreparedVoice&)=delete;
    ~PreparedVoice() {
        if (!plugin) return;
        if (started) plugin->stop_processing(plugin);
        if (activated) plugin->deactivate(plugin);
        plugin->destroy(plugin);
    }
    bool prepare(const Bytes& bytes,uint32_t hz=48000,bool defer=false) {
        if (!plugin || !plugin->init(plugin)) return false;
        auto state=static_cast<const clap_plugin_state_t *>(plugin->get_extension(plugin,CLAP_EXT_STATE));
        if (!state || bytes.size()<24 || !load(plugin,state,bytes)) return false;
        std::memcpy(extent,bytes.data()+8,16);
        activated=plugin->activate(plugin,hz,1,512);
        if (!activated) return false;
        host_rate=hz;
        return defer || start();
    }
    bool start() noexcept {
        if (!activated || started) return false;
        started=plugin->start_processing(plugin);
        return started;
    }
};

using Group=std::vector<std::unique_ptr<PreparedVoice>>;

// Audio thread, only for a newly prepared group. Roll back this attempt
// immediately, without stopping the active players or freeing any storage.
inline bool start_group(Group& group) noexcept {
    if (group.empty()) return false;
    size_t count=0;
    for (auto& voice:group) {
        if (!voice || !voice->start()) {
            while (count) {
                auto& active=group[--count];
                active->plugin->stop_processing(active->plugin);
                active->started=false;
            }
            return false;
        }
        ++count;
    }
    return true;
}
template<class Create>
bool replace_group(Group& active,const std::vector<Bytes>& packets,Create create,uint32_t hz=48000,bool defer=false) {
    if (hz!=44100 && hz!=48000 && hz!=96000) return false;
    if (packets.empty() || (!active.empty() && packets.size()!=active.size())) return false;
    Group next;
    for (const auto& bytes:packets) {
        // OSTFPCM1 fields after the magic are rate, length and absolute origin.
        if (bytes.size()<26 || std::memcmp(bytes.data()+8,packets.front().data()+8,16)) return false;
        auto voice=std::make_unique<PreparedVoice>(nullptr);
        voice->plugin=create();
        if (!voice->prepare(bytes,hz,defer)) return false;
        next.push_back(std::move(voice));
    }
    active.swap(next);
    return true;
}
} // namespace ostf_example
