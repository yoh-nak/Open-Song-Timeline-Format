/* SPDX-License-Identifier: MIT */
#ifndef OSTF_PACKAGE_C_H
#define OSTF_PACKAGE_C_H

#include <stdint.h>

#if defined(_WIN32)
#  if defined(OSTF_PACKAGE_C_BUILDING_LIBRARY)
#    define OSTF_PACKAGE_C_API __declspec(dllexport)
#  else
#    define OSTF_PACKAGE_C_API __declspec(dllimport)
#  endif
#  define OSTF_PACKAGE_C_CALL __cdecl
#elif defined(__GNUC__) || defined(__clang__)
#  define OSTF_PACKAGE_C_API __attribute__((visibility("default")))
#  define OSTF_PACKAGE_C_CALL
#else
#  define OSTF_PACKAGE_C_API
#  define OSTF_PACKAGE_C_CALL
#endif

#ifdef __cplusplus
extern "C" {
#endif

/* Optional OSTFP package ABI. Its stable reading scope is packageCStableReading
   in sdk/SCOPE.json. Its version is independent of Portable DSP. */
#define OSTF_PACKAGE_C_ABI_VERSION UINT32_C(1)
#define OSTF_PACKAGE_C_OK INT32_C(0)
#define OSTF_PACKAGE_C_BUFFER_TOO_SMALL INT32_C(1)
#define OSTF_PACKAGE_C_INVALID_ARGUMENT INT32_C(2)
#define OSTF_PACKAGE_C_RESOURCE_LIMIT INT32_C(3)
#define OSTF_PACKAGE_C_INVALID_PACKAGE_HEADER INT32_C(4)
#define OSTF_PACKAGE_C_UNSUPPORTED_FORMAT INT32_C(5)
#define OSTF_PACKAGE_C_INVALID_MANIFEST INT32_C(6)
#define OSTF_PACKAGE_C_UNRESOLVED_RESOURCE INT32_C(7)
#define OSTF_PACKAGE_C_CRYPTO_UNAVAILABLE INT32_C(8)
#define OSTF_PACKAGE_C_INTERNAL_ERROR INT32_C(9)
#define OSTF_PACKAGE_C_STALE_ARTIFACT INT32_C(10)

typedef struct ostf_package_limits_v1 {
    uint64_t max_archive_bytes;
    uint64_t max_expanded_bytes;
    uint64_t max_members;
    uint64_t max_manifest_bytes;
    uint64_t max_member_bytes;
    uint64_t max_supplied_bytes;
    uint64_t max_supplied_assets;
} ostf_package_limits_v1;

typedef struct ostf_package_external_asset_v1 {
    /* 1 to 128 ASCII identifier bytes, without a terminator. */
    const char* id;
    uint64_t id_size;
    const uint8_t* bytes;
    uint64_t size;
} ostf_package_external_asset_v1;

OSTF_PACKAGE_C_API uint32_t OSTF_PACKAGE_C_CALL ostf_package_c_abi_version(void);

/* Static NUL-terminated diagnostic name, valid while the library is loaded. */
OSTF_PACKAGE_C_API const char* OSTF_PACKAGE_C_CALL ostf_package_status_code_v1(int32_t status);

/* Check the exact caller-provided bytes before opening host-selected assets.
   expected_sha256 contains 64 lowercase hexadecimal bytes without a terminator.
   max_archive_bytes bounds the supplied archive. No ZIP parsing or file access
   takes place. The caller keeps the same immutable bytes for subsequent
   preflight and retains ownership. This control-thread operation may allocate.
   A mismatch returns OSTF_PACKAGE_C_STALE_ARTIFACT. */
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_check_archive_sha256_v1(
    const uint8_t* archive, uint64_t archive_size, uint64_t max_archive_bytes,
    const char* expected_sha256, uint64_t expected_size);

/* Inspect local ZIP members and verify host-authorized bytes. No URI is opened.
   The UTF-8 JSON report contains originalIdentity, findings and
   unresolvedOptionalAssetIds. OK can include blocking asset findings.
   A NULL report and zero capacity query its exact size (no NUL terminator).
   OK and BUFFER_TOO_SMALL set report_size. BUFFER_TOO_SMALL and fatal errors
   leave report untouched. Fatal errors also leave report_size untouched.
   Keep input bytes fixed for the call and any retry. All memory is caller-owned.
   Pointers may be NULL only for zero-length byte spans or an empty asset array.
   limits and report_size are required. Overlap of either writable output
   with the other output or any input is refused with INVALID_ARGUMENT.
   All nonempty spans must refer to valid storage. This operation may allocate
   on the control thread. */
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_external_assets_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);


/* Bounded opening assessment with the same caller-owned output and error rules.
   Reports the declared version pair, original byte identity and separately
   gated operations. When readScore is ready, scoreOverview contains the verified
   memberPath, version, title, ppq and identity (byteLength and SHA-256).
   If supplied external assets are verified, verifiedExternalAssets lists their
   IDs, Manifest pointers and byte identities in Manifest order.
   When the bounded reader can identify all retained audio alternatives,
   retainedAudioCandidates lists their IDs and references, including a
   saved active Comp's output if membership and mute flags are consistent.
   The field can be absent if saved membership cannot be verified.
   A finding can identify the unresolved saved reference and its subject ID.
   Full edition reading and later operations require their own checks. */
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);

/* Assess the same archive bytes that match the reviewed SHA-256. The pin is
   exactly 64 lowercase hexadecimal bytes without a terminator. On mismatch,
   the JSON report retains the actual identity and records SDK.STALE_ARTIFACT.
   Opening is blocked and exact preservation remains available. ZIP and asset
   contents are not inspected. Use the same output and lifetime rules as above. */
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_reviewed_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, const char* expected_sha256, uint64_t expected_size,
    uint8_t* report, uint64_t report_capacity, uint64_t* report_size);

#ifdef __cplusplus
}
#endif

#endif
