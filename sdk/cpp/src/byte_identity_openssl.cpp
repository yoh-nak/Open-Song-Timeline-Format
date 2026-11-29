#include "ostf/byte_sequence.hpp"

#include <openssl/evp.h>

#include <array>

namespace ostf {

ArtifactIdentity ByteSequence::identify() const {
    std::array<unsigned char, EVP_MAX_MD_SIZE> digest{};
    unsigned int digestLength = 0;
    if (EVP_Digest(bytes_.data(), bytes_.size(), digest.data(), &digestLength,
                   EVP_sha256(), nullptr) != 1 || digestLength != 32) {
        throw ByteError("SDK.CRYPTO_UNAVAILABLE");
    }

    constexpr char hex[] = "0123456789abcdef";
    std::string encoded;
    encoded.reserve(digestLength * 2);
    for (unsigned int i = 0; i < digestLength; ++i) {
        const auto byte = digest[i];
        encoded.push_back(hex[byte >> 4]);
        encoded.push_back(hex[byte & 15]);
    }
    return {byteLength(), std::move(encoded)};
}

} // namespace ostf
