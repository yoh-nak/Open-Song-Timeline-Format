#pragma once
#include "pluginterfaces/base/ibstream.h"
#include <cstring>
#include <string>
#include <utility>

namespace ostf::fixture {
using namespace Steinberg;
constexpr std::size_t stateLimit = 65536;

class StateStream final : public IBStream {
public:
    explicit StateStream(std::string bytes, bool writable = false)
        : bytes_(std::move(bytes)), writable_(writable) {}
    const std::string& bytes() const { return bytes_; }
    bool writeFailed() const { return writeFailed_; }
    tresult PLUGIN_API queryInterface(const TUID id, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (!id || (std::memcmp(id, INLINE_UID_OF(IBStream), sizeof(TUID)) != 0 &&
                    std::memcmp(id, INLINE_UID_OF(FUnknown), sizeof(TUID)) != 0)) return kNoInterface;
        *out = static_cast<IBStream*>(this);
        addRef();
        return kResultOk;
    }
    uint32 PLUGIN_API addRef() override { return ++refs_; }
    uint32 PLUGIN_API release() override {
        const auto count = --refs_;
        if (!count) delete this;
        return count;
    }
    tresult PLUGIN_API read(void* buffer, int32 count, int32* readCount) override {
        if (readCount) *readCount = 0;
        if (count < 0 || (count && !buffer)) return kInvalidArgument;
        const auto available = static_cast<int32>(bytes_.size() - position_);
        const auto copied = count < available ? count : available;
        if (copied) std::memcpy(buffer, bytes_.data() + position_, copied);
        position_ += copied;
        if (readCount) *readCount = copied;
        return kResultOk;
    }
    tresult PLUGIN_API write(void* buffer, int32 count, int32* written) override {
        if (written) *written = 0;
        if (!writable_) return kNotImplemented;
        const auto start = static_cast<std::size_t>(position_);
        if (count < 0 || (count && !buffer) || static_cast<std::size_t>(count) > stateLimit - start) {
            writeFailed_ = true;
            return kInvalidArgument;
        }
        const auto end = start + static_cast<std::size_t>(count);
        if (end > bytes_.size()) bytes_.resize(end);
        if (count) std::memcpy(bytes_.data() + start, buffer, count);
        position_ = static_cast<int64>(end);
        if (written) *written = count;
        return kResultOk;
    }
    tresult PLUGIN_API seek(int64 offset, int32 mode, int64* result) override {
        const auto size = static_cast<int64>(bytes_.size());
        int64 base = 0;
        if (mode == kIBSeekCur) base = position_;
        else if (mode == kIBSeekEnd) base = size;
        else if (mode != kIBSeekSet) return kInvalidArgument;
        if (offset < -base || offset > size - base) return kInvalidArgument;
        position_ = base + offset;
        if (result) *result = position_;
        return kResultOk;
    }
    tresult PLUGIN_API tell(int64* position) override {
        if (!position) return kInvalidArgument;
        *position = position_;
        return kResultOk;
    }
private:
    std::string bytes_;
    bool writable_;
    bool writeFailed_ = false;
    int64 position_ = 0;
    uint32 refs_ = 1;
};
}
