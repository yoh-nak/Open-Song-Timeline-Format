/* SPDX-License-Identifier: MIT */
#include "ostf/package_c.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint8_t* read_bytes(const char* path, uint64_t limit, uint64_t* length, int32_t* status) {
    FILE* file = fopen(path, "rb");
    if (status != NULL) *status = OSTF_PACKAGE_C_UNRESOLVED_RESOURCE;
    if (file == NULL) return NULL;
    uint8_t* bytes = NULL;
#ifdef _WIN32
    int64_t size = _fseeki64(file, 0, SEEK_END) == 0 ? _ftelli64(file) : -1;
#else
    long size = fseek(file, 0, SEEK_END) == 0 ? ftell(file) : -1;
#endif
    if (size >= 0 && (uint64_t)size > limit) {
        if (status != NULL) *status = OSTF_PACKAGE_C_RESOURCE_LIMIT;
    } else if (size >= 0 && fseek(file, 0, SEEK_SET) == 0) {
        bytes = malloc(size == 0 ? 1 : (size_t)size);
        if (bytes == NULL) {
            if (status != NULL) *status = OSTF_PACKAGE_C_RESOURCE_LIMIT;
        } else if (fread(bytes, 1, (size_t)size, file) != (size_t)size) {
            free(bytes);
            bytes = NULL;
        } else {
            *length = (uint64_t)size;
            if (status != NULL) *status = OSTF_PACKAGE_C_OK;
        }
    }
    fclose(file);
    return bytes;
}

static int valid_asset_id(const char* id) {
    const char* alnum = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz";
    const char* allowed = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz._:-";
    const size_t count = strlen(id);
    return count > 0 && count <= 128 && strchr(alnum, id[0]) != NULL && strspn(id, allowed) == count;
}

static void refuse_asset(int32_t status, const char* id, size_t index,
    const uint8_t* assessment, uint64_t assessment_size) {
    const char* cause = status == OSTF_PACKAGE_C_RESOURCE_LIMIT
        ? "The host-supplied files exceed the assessment limits."
        : "The host-supplied file could not be read.";
    printf("{\"status\":\"host-input-refused\",\"findings\":[{\"code\":\"%s\",\"targetId\":\"%s\","
           "\"pointer\":\"/suppliedAssets/%zu\",\"cause\":\"%s\"}]",
           ostf_package_status_code_v1(status), id, index, cause);
    if (assessment != NULL) {
        fputs(",\"assessmentWithoutSuppliedAssets\":", stdout);
        fwrite(assessment, 1, (size_t)assessment_size, stdout);
    }
    puts("}");
}

typedef int32_t (OSTF_PACKAGE_C_CALL *preflight_fn)(const uint8_t*, uint64_t,
    const ostf_package_external_asset_v1*, uint64_t, const ostf_package_limits_v1*, uint8_t*, uint64_t, uint64_t*);

static int32_t run_preflight(preflight_fn fallback, const char* opening_pin,
    const uint8_t* archive, uint64_t archive_size, const ostf_package_external_asset_v1* assets,
    uint64_t asset_count, const ostf_package_limits_v1* limits,
    uint8_t* report, uint64_t report_capacity, uint64_t* report_size) {
    if (opening_pin == NULL) {
        return fallback(archive, archive_size, assets, asset_count, limits,
            report, report_capacity, report_size);
    }
    return ostf_package_preflight_reviewed_opening_v1(archive, archive_size, assets, asset_count,
        limits, opening_pin, strlen(opening_pin), report, report_capacity, report_size);
}

static int check_overlap(preflight_fn preflight, uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, size_t asset_count, const ostf_package_limits_v1* limits) {
    uint64_t size = UINT64_C(0xabababababababab);
    const uint64_t sentinel = size;
    uint8_t original = archive[0];
    if (preflight(archive, archive_size, assets, asset_count,
            limits, archive, 1, &size) != OSTF_PACKAGE_C_INVALID_ARGUMENT ||
        size != sentinel || archive[0] != original) return 0;
    if (archive_size >= sizeof(size)) {
        uint64_t original_word, current_word;
        memcpy(&original_word, archive, sizeof(original_word));
        int32_t status = preflight(archive, archive_size, assets, asset_count,
            limits, NULL, 0, (uint64_t*)archive);
        memcpy(&current_word, archive, sizeof(current_word));
        if (status != OSTF_PACKAGE_C_INVALID_ARGUMENT || current_word != original_word) return 0;
    }
    if (preflight(archive, archive_size, assets, asset_count,
            limits, (uint8_t*)&size + 1, 1, &size) != OSTF_PACKAGE_C_INVALID_ARGUMENT ||
        size != sentinel) return 0;
    if (preflight(archive, archive_size, assets, asset_count,
            limits, (uint8_t*)limits, 1, &size) != OSTF_PACKAGE_C_INVALID_ARGUMENT ||
        size != sentinel) return 0;
    if (asset_count != 0) {
        if (preflight(archive, archive_size, assets, asset_count,
                limits, (uint8_t*)assets, 1, &size) != OSTF_PACKAGE_C_INVALID_ARGUMENT ||
            size != sentinel) return 0;
        if (preflight(archive, archive_size, assets, asset_count,
                limits, (uint8_t*)assets[0].id, 1, &size) != OSTF_PACKAGE_C_INVALID_ARGUMENT ||
            size != sentinel) return 0;
        if (assets[0].size && (preflight(archive, archive_size, assets, asset_count,
                limits, (uint8_t*)assets[0].bytes, 1, &size) != OSTF_PACKAGE_C_INVALID_ARGUMENT ||
            size != sentinel)) return 0;
    }
    return 1;
}

int main(int argc, char** argv) {
    const uint64_t mib = UINT64_C(1024) * 1024;
    const ostf_package_limits_v1 limits = {64 * mib, 128 * mib, 1024, mib, 64 * mib, 64 * mib, 128};
    ostf_package_external_asset_v1 assets[128] = {0};
    size_t asset_count = 0;
    size_t failed_asset = 0;
    int32_t failed_status = OSTF_PACKAGE_C_OK;
    int assessment_ready = 0;
    uint64_t archive_size = 0, report_size = 0;
    uint8_t* report = NULL;
    int result = 1;
    int check_boundaries = argc >= 4 && strcmp(argv[2], "--check-overlap") == 0;
    int option = check_boundaries ? 3 : 2;
    int opening = argc > option && strcmp(argv[option], "--opening") == 0;
    preflight_fn preflight = opening
        ? ostf_package_preflight_opening_v1 : ostf_package_preflight_external_assets_v1;
    if (opening) ++option;
    const char* archive_sha256 = NULL;
    if (argc > option + 1 && strcmp(argv[option], "--expected-archive-sha256") == 0) {
        archive_sha256 = argv[option + 1];
        option += 2;
    }
    int first_asset = option + 1;
    if (argc < first_asset || strcmp(argv[option], "--external-assets") != 0 || (argc - first_asset) % 2 != 0 ||
        (argc - first_asset) / 2 > 128) {
        fprintf(stderr, "Usage: check_ostfp_package_c PROJECT.ostfp [--check-overlap] [--opening] [--expected-archive-sha256 HASH] --external-assets [ID FILE ...]\n");
        return 2;
    }
    if (ostf_package_c_abi_version() != OSTF_PACKAGE_C_ABI_VERSION) {
        fprintf(stderr, "OSTFP package ABI version mismatch.\n");
        return 1;
    }
    uint8_t* archive = read_bytes(argv[1], limits.max_archive_bytes, &archive_size, NULL);
    if (archive == NULL) goto input_error;
    if (archive_sha256 != NULL) {
        const int32_t identity = ostf_package_check_archive_sha256_v1(archive, archive_size,
            limits.max_archive_bytes, archive_sha256, strlen(archive_sha256));
        if (identity == OSTF_PACKAGE_C_STALE_ARTIFACT) {
            printf("{\"status\":\"host-input-refused\",\"findings\":[{\"code\":\"%s\",\"targetId\":\"archive\","
                   "\"pointer\":\"/originalIdentity/sha256\","
                   "\"cause\":\"The archive changed since the previous assessment.\"}]}\n",
                    ostf_package_status_code_v1(identity));
            goto done;
        }
        if (identity != OSTF_PACKAGE_C_OK) {
            fprintf(stderr, "%s\n", ostf_package_status_code_v1(identity));
            goto done;
        }
    }
    for (int i = first_asset; i < argc; i += 2) {
        const char* id = argv[i];
        if (!valid_asset_id(id)) {
            fprintf(stderr, "%s\n", ostf_package_status_code_v1(OSTF_PACKAGE_C_INVALID_ARGUMENT));
            goto done;
        }
        for (size_t previous = 0; previous < asset_count; ++previous) {
            if (strcmp(assets[previous].id, id) == 0) {
                fprintf(stderr, "%s\n", ostf_package_status_code_v1(OSTF_PACKAGE_C_INVALID_ARGUMENT));
                goto done;
            }
        }
        assets[asset_count].id = id;
        assets[asset_count].id_size = strlen(id);
        ++asset_count;
    }

    uint64_t remaining = limits.max_supplied_bytes;
    for (size_t index = 0; index < asset_count; ++index) {
        ostf_package_external_asset_v1* asset = &assets[index];
        const size_t path_index = (size_t)first_asset + 2 * index + 1;
        int32_t read_status;
        asset->bytes = read_bytes(argv[path_index], remaining, &asset->size, &read_status);
        if (asset->bytes == NULL) {
            failed_asset = index;
            failed_status = read_status;
            if (!opening) goto done;
            break;
        }
        remaining -= asset->size;
    }
    const int refused = failed_status != OSTF_PACKAGE_C_OK;
    const size_t supplied_count = refused ? 0 : asset_count;
    const ostf_package_external_asset_v1* supplied = refused ? NULL : assets;
    if (!refused && check_boundaries &&
        (!archive_size || !check_overlap(preflight, archive, archive_size, supplied, supplied_count, &limits))) {
        fprintf(stderr, "Output overlap was not refused with the original bytes intact.\n");
        goto done;
    }

    const char* opening_pin = opening ? archive_sha256 : NULL;
    uint8_t canary = 0xa5;
    int32_t status = run_preflight(preflight, opening_pin, archive, archive_size,
        supplied, supplied_count, &limits, &canary, 1, &report_size);
    if (status != OSTF_PACKAGE_C_BUFFER_TOO_SMALL) {
        fprintf(stderr, "%s\n", ostf_package_status_code_v1(status));
        goto done;
    }
    if (canary != 0xa5 || report_size <= 1 || report_size > mib) goto input_error;
    report = malloc((size_t)report_size);
    if (report == NULL) goto input_error;
    status = run_preflight(preflight, opening_pin, archive, archive_size,
        supplied, supplied_count, &limits, report, report_size, &report_size);
    if (status != OSTF_PACKAGE_C_OK) {
        fprintf(stderr, "%s\n", ostf_package_status_code_v1(status));
        goto done;
    }
    if (refused) {
        assessment_ready = 1;
        goto done;
    }
    if (fwrite(report, 1, (size_t)report_size, stdout) == report_size && fputc('\n', stdout) != EOF) {
        result = 0;
    }
    goto done;

input_error:
    fprintf(stderr, "Could not read the selected files or allocate the requested report.\n");
done:
    if (failed_status != OSTF_PACKAGE_C_OK) {
        refuse_asset(failed_status, assets[failed_asset].id, failed_asset,
            assessment_ready ? report : NULL, report_size);
    }
    for (size_t i = 0; i < asset_count; ++i) free((void*)assets[i].bytes);
    free(archive);
    free(report);
    return result;
}
