#ifndef OSTF_OSTFP_MANIFEST_JSON_HPP
#define OSTF_OSTFP_MANIFEST_JSON_HPP

#include "ostf/ostfp_manifest_members.hpp"

namespace ostf {

/// Decode local Manifest declarations using the optional jsoncons backend.
OstfpManifestProjection decodeOstfpManifestJson(const ByteSequence& manifest);

} // namespace ostf

#endif
