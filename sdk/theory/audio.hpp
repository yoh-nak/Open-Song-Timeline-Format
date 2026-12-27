#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <stdexcept>

namespace ostf::theory {

using ChromaEnergy = std::array<double, 12>;

struct TriadGate {
    double minimumTone = 0.045;
    double coverage = 0.65;
    double separation = 0.045;
    double energyFloor = 1e-6; // total energy divided by squared window length
};

enum class TriadStatus { shortBlock, quiet, incomplete, ambiguous, detected };

struct TriadEstimate {
    ChromaEnergy energy{};
    int frames = 0;
    double total = 0, best = 0, runner = 0;
    int root = -1, third = 0;
    TriadStatus status = TriadStatus::shortBlock;
};

// Power evidence, not a commitment to a chord spelling, key or timeline.
inline TriadEstimate classifyTriad(const ChromaEnergy& energy, int frames, TriadGate gate = {}) {
    if (frames < 1 || !std::isfinite(gate.energyFloor) || gate.energyFloor < 0)
        throw std::invalid_argument("Invalid power scale");
    for (double x : {gate.minimumTone, gate.coverage, gate.separation})
        if (!(x >= 0 && x <= 1)) throw std::invalid_argument("Invalid triad threshold");
    TriadEstimate out;
    out.energy = energy;
    out.frames = frames;
    for (double x : energy) {
        out.total += x;
        if (!(x >= 0) || !std::isfinite(out.total))
            throw std::invalid_argument("Expected finite nonnegative chroma power");
    }
    if (out.total == 0 || out.total < double(frames) * frames * gate.energyFloor) {
        out.status = TriadStatus::quiet;
        return out;
    }
    int winner = -1, quality = 0;
    for (int root = 0; root < 12; ++root) {
        for (int third : {3, 4}) {
            const double a = energy[root], b = energy[(root + third) % 12], c = energy[(root + 7) % 12];
            if ((std::min)({a, b, c}) < gate.minimumTone * out.total) continue;
            const double sum = a + b + c;
            if (sum > out.best) {
                out.runner = out.best;
                out.best = sum;
                winner = root;
                quality = third;
            } else if (sum > out.runner) out.runner = sum;
        }
    }
    if (winner < 0 || out.best < gate.coverage * out.total) {
        out.status = TriadStatus::incomplete;
    } else if (out.best - out.runner < gate.separation * out.total) {
        out.status = TriadStatus::ambiguous;
    } else {
        out.status = TriadStatus::detected;
        out.root = winner;
        out.third = quality;
    }
    return out;
}

// Four octaves of Goertzel bins, MIDI 36..83, A4 = 440 Hz. Each channel
// contributes its own power so opposite polarities cannot cancel.
class TriadAnalyzer {
    static constexpr double tau = 6.283185307179586476925286766559;
    std::array<double, 48> bins_{};
    int stride_ = 1;
public:
    explicit TriadAnalyzer(double sampleRate) {
        if (!(sampleRate >= 8000 && sampleRate <= 384000))
            throw std::invalid_argument("Expected sample rate in Hz from 8000 to 384000");
        stride_ = static_cast<int>(sampleRate / 8000);
        const double rate = sampleRate / stride_;
        for (int k = 0; k < 48; ++k)
            bins_[k] = 2 * std::cos(tau * 440 * std::pow(2., (k - 33) / 12.) / rate);
    }

    int minimumSamples() const noexcept { return 512 * stride_; }

    TriadEstimate analyze(const float* const* planes, int channels, int count, TriadGate gate = {}) const {
        if (channels < 1 || count < 0 || !planes) throw std::invalid_argument("Invalid planar block");
        for (int ch = 0; ch < channels; ++ch)
            if (!planes[ch]) throw std::invalid_argument("Missing audio channel");
        const int frames = (std::min)(2048, count / stride_);
        if (frames < 512) return {};
        const int offset = (count - frames * stride_) / 2;
        ChromaEnergy energy{};
        std::array<double, 2048> signal;
        for (int ch = 0; ch < channels; ++ch) {
            const float* src = planes[ch] + offset;
            for (int i = 0; i < frames; ++i) {
                double sum = 0;
                for (int j = 0; j < stride_; ++j) sum += src[i * stride_ + j];
                signal[i] = sum * ((0.5 - 0.5 * std::cos(tau * i / (frames - 1))) / stride_);
                if (!std::isfinite(signal[i])) throw std::invalid_argument("Invalid sample in window");
            }
            for (int k = 0; k < 48; ++k) {
                double prev = 0, older = 0;
                for (int i = 0; i < frames; ++i) {
                    const double current = signal[i] + bins_[k] * prev - older;
                    older = prev;
                    prev = current;
                }
                const double power = prev * prev + older * older - bins_[k] * prev * older;
                if (power > 0) energy[k % 12] += power;
            }
        }
        return classifyTriad(energy, frames, gate);
    }
};

} // namespace ostf::theory
