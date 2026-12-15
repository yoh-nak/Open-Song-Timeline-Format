// SPDX-License-Identifier: MIT
// Read a local mono 48 kHz PCM16 WAV with the Windows Media Foundation source reader.
#include <windows.h>
#include <mfapi.h>
#include <mfidl.h>
#include <mfreadwrite.h>
#include <wrl/client.h>

#include <cstdio>
#include <filesystem>
#include <fcntl.h>
#include <io.h>
#include <stdexcept>
#include <vector>

using Microsoft::WRL::ComPtr;

namespace {
constexpr DWORD stream_index = static_cast<DWORD>(MF_SOURCE_READER_FIRST_AUDIO_STREAM);
constexpr std::size_t max_pcm_bytes = 96000 * 2;

void check(HRESULT result) {
    if (FAILED(result)) {
        throw result;
    }
}

struct ComRuntime {
    ComRuntime() { check(CoInitializeEx(nullptr, COINIT_MULTITHREADED)); }
    ~ComRuntime() { CoUninitialize(); }
};

struct MediaFoundation {
    MediaFoundation() { check(MFStartup(MF_VERSION, MFSTARTUP_LITE)); }
    ~MediaFoundation() { MFShutdown(); }
};

std::vector<BYTE> read_pcm(const std::filesystem::path& source) {
    ComPtr<IMFAttributes> attributes;
    check(MFCreateAttributes(&attributes, 1));
    check(attributes->SetUINT32(MF_READWRITE_DISABLE_CONVERTERS, TRUE));
    ComPtr<IMFSourceReader> reader;
    check(MFCreateSourceReaderFromURL(source.c_str(), attributes.Get(), &reader));
    check(reader->SetStreamSelection(static_cast<DWORD>(MF_SOURCE_READER_ALL_STREAMS), FALSE));
    check(reader->SetStreamSelection(stream_index, TRUE));

    ComPtr<IMFMediaType> type;
    check(reader->GetCurrentMediaType(stream_index, &type));
    GUID subtype{};
    UINT32 rate{}, channels{}, bits{}, alignment{};
    check(type->GetGUID(MF_MT_SUBTYPE, &subtype));
    check(type->GetUINT32(MF_MT_AUDIO_SAMPLES_PER_SECOND, &rate));
    check(type->GetUINT32(MF_MT_AUDIO_NUM_CHANNELS, &channels));
    check(type->GetUINT32(MF_MT_AUDIO_BITS_PER_SAMPLE, &bits));
    check(type->GetUINT32(MF_MT_AUDIO_BLOCK_ALIGNMENT, &alignment));
    if (subtype != MFAudioFormat_PCM || rate != 48000 || channels != 1 || bits != 16 || alignment != 2) {
        throw std::runtime_error("Expected native mono 48 kHz PCM16.");
    }

    std::vector<BYTE> pcm;
    pcm.reserve(max_pcm_bytes);
    for (unsigned attempt = 0; attempt < 1024; ++attempt) {
        DWORD flags{};
        LONGLONG timestamp{};
        ComPtr<IMFSample> sample;
        check(reader->ReadSample(stream_index, 0, nullptr, &flags, &timestamp, &sample));
        if (flags & (MF_SOURCE_READERF_ERROR | MF_SOURCE_READERF_NATIVEMEDIATYPECHANGED |
                     MF_SOURCE_READERF_CURRENTMEDIATYPECHANGED | MF_SOURCE_READERF_STREAMTICK)) {
            throw std::runtime_error("Unexpected stream format change or discontinuity.");
        }
        if (sample) {
            if (pcm.empty() && timestamp != 0) {
                throw std::runtime_error("The first sample must begin at time zero.");
            }
            ComPtr<IMFMediaBuffer> buffer;
            check(sample->ConvertToContiguousBuffer(&buffer));
            BYTE* bytes{};
            DWORD count{};
            check(buffer->Lock(&bytes, nullptr, &count));
            if (count == 0 || count % alignment != 0 || count > max_pcm_bytes - pcm.size()) {
                check(buffer->Unlock());
                throw std::runtime_error("The PCM payload violates frame alignment or the size limit.");
            }
            pcm.insert(pcm.end(), bytes, bytes + count);
            check(buffer->Unlock());
        }
        if (flags & MF_SOURCE_READERF_ENDOFSTREAM) {
            if (pcm.empty()) {
                throw std::runtime_error("The source contained no audio frames.");
            }
            return pcm;
        }
    }
    throw std::runtime_error("The source reader did not finish within the sample limit.");
}
}

int wmain(int argc, wchar_t** argv) {
    if (argc != 2) {
        std::fputs("Usage: windows-media-foundation-wav INPUT.wav > CAPTURE.s16le\n", stderr);
        return 2;
    }
    try {
        const auto path = std::filesystem::absolute(argv[1]);
        if (!std::filesystem::is_regular_file(path)) {
            throw std::runtime_error("Expected a local WAV file.");
        }
        ComRuntime com;
        MediaFoundation media;
        const auto pcm = read_pcm(path);
        if (_setmode(_fileno(stdout), _O_BINARY) == -1 ||
            std::fwrite(pcm.data(), 1, pcm.size(), stdout) != pcm.size() || std::fflush(stdout) != 0) {
            throw std::runtime_error("Could not write the PCM capture.");
        }
        return 0;
    } catch (HRESULT result) {
        std::fprintf(stderr, "Media Foundation error 0x%08lX\n", static_cast<unsigned long>(result));
    } catch (const std::exception& error) {
        std::fprintf(stderr, "%s\n", error.what());
    }
    return 1;
}
