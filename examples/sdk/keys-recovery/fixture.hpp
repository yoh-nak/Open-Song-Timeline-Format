#pragma once
#include "timeline.hpp"
#include <type_traits>
#include <utility>
#include <chrono>
#include <cmath>
#include <fstream>
#include <iostream>
#include <iterator>
#include <limits>

using T=example::Timeline;
using E=KeysHost::Event;
using R=T::Result;
using State=KeysHost::Transfer;
constexpr std::size_t frames=72000;
#define CHECK(x) do { if (!(x)) { std::cerr<<"failed at "<<__LINE__<<": "<<#x<<'\n'; return 1; } } while(false)

inline int loadFixture(KeysHost& prepared, std::vector<T::Message>& events,
                       std::vector<float>& reference) {
    static_assert(sizeof(float)==4 && std::numeric_limits<float>::is_iec559);
    std::ifstream state("keys.state",std::ios::binary),midi("keys.events");
    std::string bytes(std::istreambuf_iterator<char>{state},{});
    CHECK(prepared.prepareState(48000,512,bytes,&State::keys)==State::Result::ok);
    std::string header;
    CHECK(std::getline(midi,header) && header=="KeysEvents 1 48000 72000");
    for (int i=0;i<20;++i) {
        unsigned at,track,status,a,b;
        CHECK(midi>>at>>track>>status>>a>>b);
        CHECK(track<3 && status>=128 && status<240 && a<128 && b<128);
        events.push_back({at,E::midi(0,track,{static_cast<std::uint8_t>(status),
                           static_cast<std::uint8_t>(a),static_cast<std::uint8_t>(b)})});
    }
    CHECK((midi>>std::ws).eof());
    reference.resize(frames*2);
    std::ifstream expected("original.f32",std::ios::binary);
    CHECK(expected.read(reinterpret_cast<char*>(reference.data()),frames*8));
    CHECK(expected.peek()==std::char_traits<char>::eof());
    CHECK(std::all_of(reference.begin(),reference.end(),[](float x){return std::isfinite(x);}));
    return 0;
}

// Reference host only. The caller must stop playback and suspend callbacks.
// Copying the event vector can allocate. Keep the original until every chunk succeeds.
constexpr T::Frame stoppedLimit=4*T::maxGap;
inline R recoverStopped(T& player,T::Frame target) {
    static_assert(std::is_nothrow_move_assignable_v<T>);
    if (target<player.position()) return R::wrongPosition;
    if (target-player.position()>stoppedLimit) return R::outOfRange;
    if (target-player.position()<=T::maxGap) return player.recover(target);
    T candidate=player;
    while (candidate.position()<target) {
        const auto step=std::min(T::maxGap,target-candidate.position());
        const auto result=candidate.recover(candidate.position()+step);
        if (result!=R::ok) return result;
    }
    player=std::move(candidate);
    return R::ok;
}
