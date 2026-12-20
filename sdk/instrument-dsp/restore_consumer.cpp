#include "state_transfer.hpp"
#include <algorithm>
#include <fstream>
#include <iostream>
#include <vector>
#include <limits>

using namespace instrument;
using T=StateTransfer;
using E=SharedKeys::Event;

static const char* diagnostic(T::Result status) {
    using R=T::Result;
    switch (status) {
    case R::pluginMissing: return "pluginMissing";
    case R::identityMismatch: return "identityMismatch";
    case R::versionMismatch: return "versionMismatch";
    case R::corruptState: return "corruptState";
    case R::applyFailed: return "applyFailed";
    case R::verificationFailed: return "verificationFailed";
    case R::invalidRate: return "invalidRate";
    case R::invalidBlock: return "invalidBlock";
    case R::unprepared: return "unprepared";
    case R::ok: return "ok";
    }
    return "unknown";
}

// Consumer-local lookup. No writer slot, path or display name is used.
struct ConsumerAdapter {
    const T::Identity* resolve(std::string_view handle) const {
        return handle=="session/B" ? &T::keys : nullptr;
    }
    static bool confirm(const SharedKeys& candidate) noexcept {
        return candidate.midiChannelForTrack(0)==3 && candidate.midiChannelForTrack(1)==3 &&
               candidate.midiChannelForTrack(2)==11 && !candidate.midiChannelForTrack(3);
    }
};

int main() {
    static_assert(std::numeric_limits<float>::is_iec559 && sizeof(float)==4);
    std::ifstream state("keys.state",std::ios::binary);
    char buf[T::maxBytes+1];
    state.read(buf,sizeof buf);
    if (!state.eof() || state.bad()) return 1;
    SharedKeys rack;
    ConsumerAdapter adapter;
    auto status=T::restore(rack,48000,{buf,static_cast<std::size_t>(state.gcount())},
                           adapter.resolve("session/B"),adapter.confirm);
    if (status!=T::Result::ok) {
        std::cerr<<diagnostic(status)<<'\n';
        return 2;
    }
    std::ifstream in("keys.events");
    std::string header;
    if (!std::getline(in,header) || header!="KeysEvents 1 48000 72000") return 3;
    std::vector<E> score;
    for (int i=0;i<20;++i) {
        unsigned frame,track,st,a,b;
        if (!(in>>frame>>track>>st>>a>>b) || frame>=72000 || track>2 ||
            st<128 || st>=240 || a>=128 || b>=128 ||
            (!score.empty() && frame<score.back().frame)) return 4;
        score.push_back(E::midi(frame,track,{static_cast<std::uint8_t>(st),
            static_cast<std::uint8_t>(a),static_cast<std::uint8_t>(b)}));
    }
    if (!(in>>std::ws).eof()) return 5;
    std::ofstream audio("restored.f32",std::ios::binary);
    std::size_t next=0;
    for (std::size_t pos=0;pos<72000;pos+=127) {
        const auto n=std::min<std::size_t>(127,72000-pos);
        std::array<E,SharedKeys::maxEvents> local;
        std::size_t count=0;
        while (next<score.size() && score[next].frame<pos+n) {
            auto e=score[next++];
            e.frame-=pos;
            local[count++]=e;
        }
        SharedKeys::CombinedBlock out;
        if (rack.renderCombined(out,n,local.data(),count)!=SharedKeys::Result::ok) return 6;
        for (std::size_t i=0;i<n;++i) {
            audio.write(reinterpret_cast<const char*>(&out.stereo.mix.left[i]),sizeof(float));
            audio.write(reinterpret_cast<const char*>(&out.stereo.mix.right[i]),sizeof(float));
        }
    }
    audio.close();
    return audio && next==score.size() ? 0 : 7;
}
