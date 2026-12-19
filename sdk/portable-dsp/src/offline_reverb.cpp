// SPDX-License-Identifier: MIT
#include <portable_dsp/offline_reverb.hpp>
#include <portable_dsp/compressor.hpp>
#include <portable_dsp/detail/hall_engine.hpp>
#include <algorithm>
#include <array>
#include <charconv>
#include <cmath>
#include <limits>
#include <utility>

namespace portable_dsp {
namespace {
constexpr std::string_view hall_id = "portable-dsp.offline-hall/1 ";
constexpr std::string_view room_id = "portable-dsp.offline-room/1 ";
constexpr std::string_view plate_id = "portable-dsp.offline-plate/1 ";
constexpr unsigned rate = 48000;

bool valid(const ReverbPlan& p) {
    return (p.space == ReverbSpace::hall || p.space == ReverbSpace::room || p.space == ReverbSpace::plate) &&
           p.frame_count && p.first_frame <= UINT64_MAX - p.frame_count &&
           (p.direction == ReverbDirection::forward || p.direction == ReverbDirection::reverse) &&
           p.decay_cs >= 20 && p.decay_cs <= 600 && p.pre_ms <= 200 && p.mix_permille <= 1000;
}

bool readable(ReverbInput in, const ReverbPlan& plan) {
    if (!in.samples || in.rate_hz != rate || (in.channels != 1 && in.channels != 2) ||
        in.frames > std::numeric_limits<std::ptrdiff_t>::max()/sizeof(float)/in.channels ||
        plan.first_frame + plan.frame_count > in.frames) return false;
    const auto first = static_cast<std::size_t>(plan.first_frame)*in.channels;
    const auto end = first + static_cast<std::size_t>(plan.frame_count)*in.channels;
    for (auto i = first; i < end; ++i)
        if (!(std::abs(in.samples[i]) <= 1)) return false;
    return true;
}

template<class T> bool take(std::string_view& text, T& value) {
    const auto end = text.find(' ');
    const auto token = text.substr(0, end);
    if (token.empty() || (token.size() > 1 && token.front() == '0')) return false;
    const auto last = token.data()+token.size();
    const auto r = std::from_chars(token.data(), last, value);
    if (r.ec != std::errc{} || r.ptr != last) return false;
    text.remove_prefix(token.size() + (end != std::string_view::npos));
    return true;
}
} // namespace

bool save_reverb_plan(const ReverbPlan& p, std::string& out) {
    if (!valid(p)) return false;
    const auto prefix = p.space == ReverbSpace::room ? room_id :
                        p.space == ReverbSpace::plate ? plate_id : hall_id;
    out = std::string(prefix) + std::to_string(p.first_frame) + " " + std::to_string(p.frame_count)
        + " " + std::to_string(p.direction == ReverbDirection::reverse)
        + " " + std::to_string(p.keep_length) + " " + std::to_string(p.duck_wet)
        + " " + std::to_string(p.decay_cs) + " " + std::to_string(p.pre_ms)
        + " " + std::to_string(p.mix_permille);
    return true;
}

bool restore_reverb_plan(std::string_view text, ReverbPlan& out) {
    const auto end = text.find(' ');
    if (end == std::string_view::npos || text.back() == ' ') return false;
    const auto prefix = text.substr(0, end+1);
    ReverbPlan p;
    if (prefix == room_id) p.space = ReverbSpace::room;
    else if (prefix == plate_id) p.space = ReverbSpace::plate;
    else if (prefix != hall_id) return false;
    text.remove_prefix(prefix.size());
    unsigned direction{}, keep{}, duck{};
    if (!take(text, p.first_frame) || !take(text, p.frame_count) || !take(text, direction) ||
        !take(text, keep) || !take(text, duck) || !take(text, p.decay_cs) ||
        !take(text, p.pre_ms) || !take(text, p.mix_permille) || !text.empty() ||
        direction > 1 || keep > 1 || duck > 1) return false;
    p.direction = direction ? ReverbDirection::reverse : ReverbDirection::forward;
    p.keep_length = keep != 0;
    p.duck_wet = duck != 0;
    if (!valid(p)) return false;
    out = p;
    return true;
}

bool render_offline_reverb(const ReverbPlan& p, ReverbInput source, ReverbOutput& out, ReverbInput key) {
    if (!valid(p) || !readable(source, p)) return false;
    if (p.duck_wet) {
        if (key.frames != source.frames || !readable(key, p)) return false;
    } else if (key.samples || key.channels || key.frames || key.rate_hz) return false;

    const auto first = static_cast<std::size_t>(p.first_frame);
    const auto count = static_cast<std::size_t>(p.frame_count);
    const bool reverse = p.direction == ReverbDirection::reverse;
    // Same bounded export horizon as the standalone 48 kHz hall WAV example.
    const std::size_t extension = p.keep_length || !p.mix_permille ? 0 :
                                  p.decay_cs*480 + p.pre_ms*48 + 4830;
    ReverbOutput result;
    if (count > result.stereo.max_size()/2 - extension) return false;
    result.dry_offset_frames = reverse ? extension : 0;
    result.tail_frames = reverse ? 0 : extension;
    const auto total = count + extension;
    result.stereo.resize(total*2);
    detail::hall::Reverb hall;
    using Space = detail::hall::Space;
    const auto space = p.space == ReverbSpace::room ? Space::room :
                       p.space == ReverbSpace::plate ? Space::plate : Space::hall;
    if (!hall.prepare(space, p.pre_ms, p.decay_cs, 8, 100, 100)) return false;
    using Frame = std::array<float, 2>;
    const auto input = [&](std::size_t n) {
        const float* v = source.samples + (first+n)*source.channels;
        return Frame{v[0], v[source.channels-1]};
    };
    std::array<Frame, 512> block{};
    for (std::size_t base = 0; base < total; base += block.size()) {
        const auto size = std::min(block.size(), total-base);
        for (std::size_t j = 0; j < size; ++j) {
            const auto n = base+j;
            block[j] = n < count ? input(reverse ? count-1-n : n) : Frame{};
        }
        if (!hall.process(block.data(), size)) return false;
        for (std::size_t j = 0; j < size; ++j) {
            const auto dst = reverse ? total-1-(base+j) : base+j;
            std::copy_n(block[j].data(), 2, result.stereo.data()+2*dst);
        }
    }
    // The key follows source time, never the reversed processing clock.
    if (p.duck_wet) {
        Compressor duck;
        if (!duck.prepare({rate, 512, 2}, {-24, 4, 0, 0, 0, 0})) return false;
        for (std::size_t n = 0; n < count; n += 512) {
            if (!duck.process_sidechain(result.stereo.data()+2*(result.dry_offset_frames+n),
                                        std::min<std::size_t>(512, count-n),
                                        key.samples + (first+n)*key.channels, key.channels)) return false;
        }
    }
    const double mix = p.mix_permille/1000.0;
    for (std::size_t n = 0; n < total; ++n) {
        const auto offset = result.dry_offset_frames;
        const auto dry = n >= offset && n-offset < count ? input(n-offset) : Frame{};
        for (unsigned ch = 0; ch < 2; ++ch) {
            auto& x = result.stereo[2*n+ch];
            x = static_cast<float>((1-mix)*dry[ch] + mix*x);
            if (!std::isfinite(x)) return false;
        }
    }
    out = std::move(result);
    return true;
}
} // namespace portable_dsp
