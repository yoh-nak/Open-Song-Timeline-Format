// SPDX-License-Identifier: MIT
#include <portable_dsp/c_api.h>
#include "reverb_extent.hpp"
#include <algorithm>
#include <new>

namespace {
using namespace portable_dsp;
int32_t decode(const char* text, size_t bytes, ReverbPlan& p, portable_dsp_c_reverb_info& info) {
    if (!text || !bytes || bytes > 128 || !restore_reverb_plan({text, bytes}, p))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const auto extra = detail::reverb_extension(p);
    if (p.frame_count > std::vector<float>().max_size()/2 - extra ||
        p.first_frame + p.frame_count > SIZE_MAX/sizeof(float))
        return PORTABLE_DSP_C_RESOURCE_LIMIT;
    const bool reverse = p.direction == ReverbDirection::reverse;
    const auto space = p.space == ReverbSpace::room ? PORTABLE_DSP_C_ROOM :
                       p.space == ReverbSpace::plate ? PORTABLE_DSP_C_PLATE : PORTABLE_DSP_C_HALL;
    info = {p.first_frame, p.frame_count, space, reverse, p.keep_length, p.duck_wet,
            p.decay_cs, p.pre_ms, p.mix_permille, static_cast<size_t>(p.frame_count)+extra,
            reverse ? extra : 0, reverse ? 0 : extra, 0};
    return PORTABLE_DSP_C_OK;
}

bool view(const portable_dsp_c_reverb_input& in, ReverbInput& out) {
    if (!in.channels || in.sample_count % in.channels) return false;
    out = {in.samples, in.sample_count/in.channels, in.channels, in.rate_hz};
    return true;
}
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_inspect(
    const char* text, size_t bytes, portable_dsp_c_reverb_info* result) try {
    if (!result) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    portable_dsp::ReverbPlan plan;
    return decode(text, bytes, plan, *result);
} catch (...) { return PORTABLE_DSP_C_INTERNAL_ERROR; }

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_render(
    const char* text, size_t bytes, const portable_dsp_c_reverb_input* source,
    const portable_dsp_c_reverb_input* key, float* stereo, size_t capacity) try {
    portable_dsp::ReverbPlan plan;
    portable_dsp_c_reverb_info info;
    const auto status = decode(text, bytes, plan, info);
    if (status) return status;
    portable_dsp::ReverbInput input{}, detector{};
    if (!source || !stereo || capacity < 2*info.output_frames || !view(*source, input) ||
        plan.duck_wet != (key != nullptr) || (key && !view(*key, detector)))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    portable_dsp::ReverbOutput rendered;
    if (!portable_dsp::render_offline_reverb(plan, input, rendered, detector))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (rendered.stereo.size() != 2*info.output_frames || rendered.dry_offset_frames != info.dry_offset_frames ||
        rendered.tail_frames != info.tail_frames || rendered.latency_frames != info.latency_frames)
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    std::copy(rendered.stereo.begin(), rendered.stereo.end(), stereo);
    return PORTABLE_DSP_C_OK;
} catch (const std::bad_alloc&) { return PORTABLE_DSP_C_OUT_OF_MEMORY; }
catch (...) { return PORTABLE_DSP_C_INTERNAL_ERROR; }
