#define OSTF_KEYS_BUILD
#include "ostf_keys.h"
#include "../host_example.hpp"
#include <memory>
#include <new>
#include <cstddef>
#include <limits>

static_assert(sizeof(ostf_keys_event)==8 && alignof(ostf_keys_event)==4);
static_assert(offsetof(ostf_keys_event,frame)==0 && offsetof(ostf_keys_event,track)==4 &&
              offsetof(ostf_keys_event,midi)==5);
static_assert(sizeof(float)==4 && std::numeric_limits<float>::is_iec559);
static_assert(OSTF_KEYS_MAX_EVENTS==KeysHost::Engine::maxEvents);
static_assert(OSTF_KEYS_MAX_FRAMES==KeysHost::Engine::maxFrames);

struct ostf_keys {
    KeysHost host;
    KeysHost::Event events[OSTF_KEYS_MAX_EVENTS];
    uint32_t limit{};
    bool running{};
};

static int32_t stateResult(KeysHost::Transfer::Result value) noexcept {
    using R=KeysHost::Transfer::Result;
    switch (value) {
    case R::ok: return OSTF_KEYS_OK;
    case R::pluginMissing: return OSTF_KEYS_MISSING;
    case R::identityMismatch: return OSTF_KEYS_ID;
    case R::versionMismatch: return OSTF_KEYS_VERSION;
    case R::corruptState: return OSTF_KEYS_STATE;
    case R::invalidRate: return OSTF_KEYS_RATE;
    case R::invalidBlock: return OSTF_KEYS_BLOCK;
    case R::applyFailed: return OSTF_KEYS_APPLY;
    case R::verificationFailed: return OSTF_KEYS_VERIFY;
    default: return OSTF_KEYS_INTERNAL;
    }
}

extern "C" {
uint32_t OSTF_KEYS_CALL ostf_keys_abi(void) { return OSTF_KEYS_ABI; }

int32_t OSTF_KEYS_CALL ostf_keys_create(uint32_t rate,uint32_t limit,const void* state,
                                       uint32_t size,ostf_keys** out) {
    if (!out) return OSTF_KEYS_ARGUMENT;
    *out=nullptr;
    if ((!state)!=(!size)) return OSTF_KEYS_ARGUMENT;
    if (rate<32000 || rate>192000) return OSTF_KEYS_RATE;
    if (!limit || limit>OSTF_KEYS_MAX_FRAMES) return OSTF_KEYS_BLOCK;
    if (size>KeysHost::Transfer::maxBytes) return OSTF_KEYS_STATE;
    try {
        auto k=std::make_unique<ostf_keys>();
        if (state) {
            const auto result=stateResult(k->host.prepareState(static_cast<int>(rate),limit,
                {static_cast<const char*>(state),size},&KeysHost::Transfer::keys));
            if (result!=OSTF_KEYS_OK) return result;
        } else if (!k->host.prepare({static_cast<int>(rate),limit,false})) return OSTF_KEYS_APPLY;
        k->host.stop();
        k->limit=limit;
        *out=k.release();
        return OSTF_KEYS_OK;
    } catch (const std::bad_alloc&) { return OSTF_KEYS_MEMORY; }
      catch (...) { return OSTF_KEYS_INTERNAL; }
}

void OSTF_KEYS_CALL ostf_keys_destroy(ostf_keys* k) { delete k; }

int32_t OSTF_KEYS_CALL ostf_keys_start(ostf_keys* k) {
    if (!k) return OSTF_KEYS_ARGUMENT;
    k->running=k->host.start();
    return k->running ? OSTF_KEYS_OK : OSTF_KEYS_APPLY;
}

int32_t OSTF_KEYS_CALL ostf_keys_stop(ostf_keys* k) {
    if (!k) return OSTF_KEYS_ARGUMENT;
    k->host.stop();
    k->running=false;
    return OSTF_KEYS_OK;
}

int32_t OSTF_KEYS_CALL ostf_keys_process(ostf_keys* k,float* l,float* r,uint32_t n,
                                        const ostf_keys_event* events,uint32_t count) {
    if (!k || !l || !r) return OSTF_KEYS_ARGUMENT;
    if (!n || n>k->limit) return OSTF_KEYS_BLOCK;
    const auto a=reinterpret_cast<uintptr_t>(l), b=reinterpret_cast<uintptr_t>(r);
    if (a%alignof(float) || b%alignof(float) || (a>b ? a-b : b-a)<n*sizeof(float))
        return OSTF_KEYS_ARGUMENT;
    auto silence=[&](int32_t result) {
        std::fill_n(l,n,0.f);
        std::fill_n(r,n,0.f);
        return result;
    };
    if (!k->running) return silence(OSTF_KEYS_STOPPED);
    if (count>OSTF_KEYS_MAX_EVENTS ||
        (count && (!events || reinterpret_cast<uintptr_t>(events)%alignof(ostf_keys_event))))
        return silence(OSTF_KEYS_EVENTS);
    for (uint32_t i=0;i<count;++i) {
        const auto& e=events[i];
        k->events[i]=KeysHost::Event::midi(e.frame,e.track,{e.midi[0],e.midi[1],e.midi[2]});
    }
    return k->host.process(l,r,n,k->events,count) ? OSTF_KEYS_OK : OSTF_KEYS_EVENTS;
}
}
