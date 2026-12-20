// SPDX-License-Identifier: MIT
#include <portable_dsp/c_api.h>
#include <portable_dsp/offline_pitch.hpp>
#include <new>

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_pitch_render(
    const portable_dsp_c_pitch_plan* plan, const int16_t* source, size_t frames,
    int16_t* destination, size_t capacity) try {
    if (!plan || !source || !destination || !frames || capacity < frames ||
        !plan->curve || !plan->voiced || plan->curve_count < 2 || !plan->voiced_count ||
        plan->rate_hz < 16000 || plan->rate_hz > 48000)
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    // Bound every count before reading arrays or allocating based on it.
    if (frames > 2 * plan->rate_hz || plan->curve_count > 256 || plan->voiced_count > 40)
        return PORTABLE_DSP_C_RESOURCE_LIMIT;
    if (frames > UINT32_MAX - plan->first_frame) return PORTABLE_DSP_C_INVALID_ARGUMENT;

    portable_dsp::OfflinePitchPlan p{plan->rate_hz, plan->first_frame, {}, {}};
    p.curve.reserve(plan->curve_count);
    for (size_t i = 0; i < plan->curve_count; ++i) {
        const auto& point = plan->curve[i];
        p.curve.push_back({point.frame, point.cents});
    }
    size_t remaining = frames;
    p.voiced.reserve(plan->voiced_count);
    for (size_t i = 0; i < plan->voiced_count; ++i) {
        const auto& span = plan->voiced[i];
        if (!span.contour || !span.contour_count) return PORTABLE_DSP_C_INVALID_ARGUMENT;
        if (span.contour_count > remaining) return PORTABLE_DSP_C_RESOURCE_LIMIT;
        remaining -= span.contour_count;
        p.voiced.push_back({span.first_frame, span.end_frame, {}});
        auto& contour = p.voiced.back().contour;
        contour.reserve(span.contour_count);
        for (size_t j = 0; j < span.contour_count; ++j)
            contour.push_back({span.contour[j].frame, span.contour[j].hz});
    }
    const std::vector<int16_t> input(source, source + frames);
    std::vector<int16_t> result;
    if (!portable_dsp::render_offline_pitch(p, input, result))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    std::copy(result.begin(), result.end(), destination);
    return PORTABLE_DSP_C_OK;
} catch (const std::bad_alloc&) { return PORTABLE_DSP_C_OUT_OF_MEMORY; }
catch (...) { return PORTABLE_DSP_C_INTERNAL_ERROR; }
