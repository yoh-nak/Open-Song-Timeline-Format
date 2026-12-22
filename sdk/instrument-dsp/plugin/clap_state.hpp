#pragma once
#include <array>
#include <atomic>
#include <cstdint>
#include <cstring>
#include <clap/clap.h>

namespace recall {
// Six bytes per channel, independent of compiler layout and host IDs.
using Setup=std::array<uint8_t,96>;
inline Setup defaults() {
    Setup a{};
    for (unsigned i=0;i<96;i+=6) {
        a[i+1]=100; a[i+2]=64; a[i+3]=127; a[i+4]=a[i+5]=64;
    }
    return a;
}

// Two single-writer snapshots. No waiting for the main thread in process().
// All accesses are sequentially consistent, including individual payload bytes.
static_assert(std::atomic<uint64_t>::is_always_lock_free && std::atomic<uint8_t>::is_always_lock_free);
struct Snapshot {
    std::atomic<uint64_t> sequence{0}, generation{0};
    std::atomic<uint8_t> bytes[96]{};
    void publish(const Setup &a,uint64_t id) {
        ++sequence;
        for (unsigned i=0;i<a.size();++i) bytes[i]=a[i];
        generation=id;
        ++sequence;
    }
    bool read(Setup &a,uint64_t &id) const {
        auto before=sequence.load();
        if (before&1) return false;
        for (unsigned i=0;i<a.size();++i) a[i]=bytes[i];
        id=generation.load();
        return before==sequence.load();
    }
};
struct Exchange {
    Snapshot requested, completed;
    Setup current=defaults(); // audio thread, or while deactivated
    uint64_t applied=0;
    Exchange() {
        requested.publish(current,0);
        completed.publish(current,0);
    }
    bool accept() {
        if (requested.generation.load()==applied) return false;
        Setup next;
        uint64_t id;
        if (!requested.read(next,id)) return false;
        current=next;
        applied=id;
        return true;
    }
    bool capture(Setup &result) const {
        // Save on main thread. A pending load supersedes older audio results.
        for (unsigned tries=0;tries<64;++tries) {
            uint64_t id;
            if (completed.read(result,id))
                return id==requested.generation.load() || requested.read(result,id);
        }
        return false;
    }
};

constexpr char identity[]="CLAP:org.ostf.instrument.synth";
constexpr unsigned offset=sizeof(identity)+1;
using Wire=std::array<uint8_t,offset+96+4>;
inline uint32_t checksum(const Wire &w) {
    uint32_t crc=0xffffffffu;
    for (unsigned i=0;i<offset+96;i++) {
        crc^=w[i];
        for (int b=0;b<8;b++) crc=(crc>>1)^((crc&1)?0xedb88320u:0);
    }
    return ~crc;
}
inline Wire encode(const Setup &a) {
    Wire w{};
    std::memcpy(w.data(),identity,sizeof(identity));
    w[sizeof(identity)]=1;
    std::memcpy(w.data()+offset,a.data(),a.size());
    auto crc=checksum(w);
    for (unsigned i=0;i<4;i++) w[offset+96+i]=uint8_t(crc>>(8*i));
    return w;
}
inline bool save(const Exchange &x,const clap_ostream_t *out) {
    Setup a;
    if (!out || !out->write || !x.capture(a)) return false;
    const auto w=encode(a);
    for (size_t pos=0;pos<w.size();) {
        auto n=out->write(out,w.data()+pos,w.size()-pos);
        if (n<=0 || uint64_t(n)>w.size()-pos) return false;
        pos+=size_t(n);
    }
    return true;
}
inline bool load(Exchange &x,const clap_istream_t *in) {
    if (!in || !in->read) return false;
    Wire w{};
    for (size_t pos=0;pos<w.size();) {
        auto n=in->read(in,w.data()+pos,w.size()-pos);
        if (n<=0 || uint64_t(n)>w.size()-pos) return false;
        pos+=size_t(n);
    }
    uint8_t extra;
    if (in->read(in,&extra,1)!=0) return false;
    Setup a;
    std::memcpy(a.data(),w.data()+offset,a.size());
    for (unsigned i=0;i<a.size();++i)
        if (a[i]>(i%6==0 ? 3 : 127)) return false;
    if (encode(a)!=w) return false; // includes identity, revision and checksum
    x.requested.publish(a,x.requested.generation.load()+1);
    return true;
}
} // namespace recall
