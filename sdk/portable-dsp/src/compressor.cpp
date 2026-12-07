// SPDX-License-Identifier: MIT
#include <portable_dsp/compressor.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <cmath>
#include <limits>

namespace portable_dsp {
namespace {

constexpr std::size_t max_smoothing_frames = 16777216;

double normalized(double value) noexcept {
    return std::abs(value) < std::numeric_limits<double>::min() ? 0.0 : value;
}

double coefficient(std::size_t frames) noexcept {
    return frames == 0 ? 0.0 : std::exp(-1.0 / static_cast<double>(frames));
}

bool valid_db(double value) noexcept {
    return value >= -120.0 && value <= 24.0;
}

}  // namespace

bool Compressor::prepare(ProcessSpec spec, CompressorSettings settings) {
    if (!std::isfinite(spec.sample_rate_hz) || spec.sample_rate_hz <= 0 ||
        spec.channels == 0 || spec.max_block_frames == 0 ||
        spec.max_block_frames > output_.max_size() / spec.channels ||
        !valid_db(settings.threshold_db) || !valid_db(settings.makeup_db) ||
        !(settings.ratio >= 1.0 && settings.ratio <= 1000.0) ||
        !(settings.knee_db >= 0.0 && settings.knee_db <= 48.0) ||
        settings.attack_frames > max_smoothing_frames || settings.release_frames > max_smoothing_frames) {
        return false;
    }
    std::vector<float> output(spec.max_block_frames * spec.channels);
    output_.swap(output);
    channels_ = spec.channels;
    max_block_frames_ = spec.max_block_frames;
    threshold_ = settings.threshold_db;
    slope_ = 1.0 / settings.ratio - 1.0;
    half_knee_ = normalized(settings.knee_db / 2.0);
    knee_width_twice_ = normalized(2.0 * settings.knee_db);
    attack_ = coefficient(settings.attack_frames);
    release_ = coefficient(settings.release_frames);
    makeup_ = settings.makeup_db;
    reset();
    return true;
}

void Compressor::reset() noexcept {
    envelope_ = 0.0;
}

bool Compressor::process(float* interleaved, std::size_t frames) noexcept {
    if (channels_ == 0 || frames > max_block_frames_ || (interleaved == nullptr && frames != 0)) {
        return false;
    }
    const detail::InterleavedBlock block{interleaved, channels_};
    return process_block(block, block, channels_, frames);
}

bool Compressor::process_sidechain(float* interleaved, std::size_t frames, const float* detector,
                                   std::size_t detector_channels) noexcept {
    if (channels_ == 0 || frames > max_block_frames_ || (detector_channels != 1 && detector_channels != 2)) {
        return false;
    }
    if (frames == 0) {
        return true;
    }
    if (interleaved == nullptr || detector == nullptr || frames > std::numeric_limits<std::ptrdiff_t>::max() / detector_channels) {
        return false;
    }
    if (detail::buffers_overlap(interleaved, frames * channels_, detector, frames * detector_channels)) {
        return false;
    }
    struct Sidechain {
        const float* samples;
        std::size_t channels;
        float input(std::size_t frame, std::size_t channel) const noexcept {
            return samples[frame * channels + channel];
        }
    };
    return process_block(detail::InterleavedBlock{interleaved, channels_}, Sidechain{detector, detector_channels},
                         detector_channels, frames);
}

bool Compressor::process_sidechain_planar(const float* const* inputs, float* const* outputs,
                                          std::size_t frames, std::size_t channels,
                                          const float* const* detector, std::size_t detector_channels) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (channels_ == 0 || frames > max_block_frames_ || channels != channels_ ||
        (detector_channels != 1 && detector_channels != 2) || !block.valid_routes(frames)) {
        return false;
    }
    if (frames == 0) {
        return true;
    }
    if (detector == nullptr) {
        return false;
    }
    for (std::size_t key = 0; key < detector_channels; ++key) {
        if (detector[key] == nullptr) {
            return false;
        }
        for (std::size_t channel = 0; channel < channels; ++channel) {
            if (detail::buffers_overlap(outputs[channel], frames, detector[key], frames)) {
                return false;
            }
        }
    }
    struct Sidechain {
        const float* const* planes;
        float input(std::size_t frame, std::size_t channel) const noexcept {
            return planes[channel][frame];
        }
    };
    return process_block(block, Sidechain{detector}, detector_channels, frames);
}

bool Compressor::process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept {
    return process_planar(buffers, buffers, frames, channels);
}

bool Compressor::process_planar(const float* const* inputs, float* const* outputs,
                                std::size_t frames, std::size_t channels) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (channels_ == 0 || frames > max_block_frames_ || channels != channels_ ||
        !block.valid_routes(frames)) {
        return false;
    }
    return process_block(block, block, channels_, frames);
}

double Compressor::gain_for(double envelope) const noexcept {
    const double level = (20.0 * std::log(std::max(envelope, 1e-20))) / std::log(10.0);
    const double over = normalized(level - threshold_);
    double reduction = 0.0;
    if (over >= half_knee_) {
        reduction = normalized(slope_ * over);
    } else if (over > -half_knee_) {
        const double q = normalized(over + half_knee_);
        reduction = normalized(normalized(normalized(slope_ * q) * q) / knee_width_twice_);
    }
    const double exponent = normalized(normalized(normalized(reduction + makeup_) / 20.0) * std::log(10.0));
    return normalized(std::exp(exponent));
}

template <typename Block, typename Detector>
bool Compressor::process_block(Block block, Detector detector, std::size_t detector_channels, std::size_t frames) noexcept {
    double envelope = envelope_;
    constexpr double max_sample = std::numeric_limits<float>::max();
    for (std::size_t frame = 0; frame < frames; ++frame) {
        double peak = 0.0;
        for (std::size_t channel = 0; channel < detector_channels; ++channel) {
            const double input = detector.input(frame, channel);
            if (!std::isfinite(input)) {
                return false;
            }
            peak = std::max(peak, std::abs(input));
        }
        const double a = peak > envelope ? attack_ : release_;
        envelope = normalized(normalized(a * envelope) + normalized(normalized(1.0 - a) * peak));
        const double gain = gain_for(envelope);
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            const double sample = normalized(block.input(frame, channel) * gain);
            if (!(std::abs(sample) <= max_sample)) {
                return false;
            }
            output_[frame * channels_ + channel] = static_cast<float>(sample);
        }
    }
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            block.sample(frame, channel) = output_[frame * channels_ + channel];
        }
    }
    envelope_ = envelope;
    return true;
}

}  // namespace portable_dsp
