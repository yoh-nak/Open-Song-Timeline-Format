/* SPDX-License-Identifier: MIT */
/* Independent C client of the public Score ABI header. */
#define _CRT_SECURE_NO_WARNINGS
#include "ostf_rust_score.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef _WIN32
#ifdef _MSC_VER
/* Windows SDK 10.0.19041 uses a legacy preprocessor macro in winbase.h. */
#pragma warning(push)
#pragma warning(disable: 5105)
#endif
#include <windows.h>
#ifdef _MSC_VER
#pragma warning(pop)
#endif
typedef HMODULE Library;
typedef FARPROC Symbol;
static Library open_library(const char* path) {
    return LoadLibraryExA(path, NULL, LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_SYSTEM32);
}
static Symbol symbol(Library library, const char* name) {
    return GetProcAddress(library, name);
}
static void close_library(Library library) { FreeLibrary(library); }
#else
#include <dlfcn.h>
typedef void* Library;
typedef void* Symbol;
static Library open_library(const char* path) { return dlopen(path, RTLD_NOW | RTLD_LOCAL); }
static Symbol symbol(Library library, const char* name) { return dlsym(library, name); }
static void close_library(Library library) { dlclose(library); }
#endif

typedef uint32_t (*Version)(void);
typedef int32_t (*Title)(const uint8_t*, uint64_t, uint64_t, uint8_t*, uint64_t, uint64_t*);
_Static_assert(sizeof(Version) == sizeof(Symbol), "unexpected version function pointer size");
_Static_assert(sizeof(Title) == sizeof(Symbol), "unexpected title function pointer size");

static uint8_t* read_file(const char* path, size_t limit, size_t* length) {
    FILE* file = fopen(path, "rb");
    if (!file) return NULL;
    uint8_t* bytes = malloc(limit + 1);
    size_t n = bytes ? fread(bytes, 1, limit + 1, file) : 0;
    int failed = ferror(file);
    fclose(file);
    if (failed || n > limit) {
        free(bytes);
        return NULL;
    }
    *length = n;
    return bytes;
}

static int check_title(Title title, const uint8_t* source, size_t size,
                       const uint8_t* expected, size_t length) {
    uint64_t required = 0;
    if (length == 0 ||
        title(source, size, size, NULL, 0, &required) != OSTF_RUST_SCORE_BUFFER_TOO_SMALL ||
        required != length) return 0;

    uint8_t* output = malloc(length + 1);
    if (!output) return 0;
    memset(output, '!', length + 1);
    int passed = title(source, size, size, output, length - 1, &required)
                 == OSTF_RUST_SCORE_BUFFER_TOO_SMALL && required == length;
    for (size_t i = 0; i <= length; ++i) passed &= output[i] == '!';
    passed = passed && title(source, size, size, output, length, &required) == OSTF_RUST_SCORE_OK
             && required == length && memcmp(output, expected, length) == 0 && output[length] == '!';

    required = 999;
    passed = passed && title(source, size, size - 1, output, length, &required)
             == OSTF_RUST_SCORE_RESOURCE_LIMIT && required == 999
             && memcmp(output, expected, length) == 0 && output[length] == '!';
    free(output);
    return passed;
}

static int check_library(const char* path, const uint8_t* source, size_t size,
                         const uint8_t* expected, size_t length) {
    Library library = open_library(path);
    if (!library) return 0;
    Symbol address = symbol(library, "ostf_rust_score_abi_version");
    int passed = 0;
    if (address) {
        Version version;
        memcpy(&version, &address, sizeof(version));
        if (version() == 1) {
            address = symbol(library, "ostf_rust_score_title_v1");
            if (address) {
                Title title;
                memcpy(&title, &address, sizeof(title));
                passed = check_title(title, source, size, expected, length);
            }
        }
    }
    close_library(library);
    return passed;
}

int main(int argc, char** argv) {
    if (argc < 4) {
        fputs("usage: check_c SCORE TITLE_FILE LIBRARY [LIBRARY ...]\n", stderr);
        return 1;
    }
    size_t size = 0, length = 0;
    uint8_t* source = read_file(argv[1], 2000000, &size);
    uint8_t* expected = read_file(argv[2], 2000000, &length);
    int passed = source && expected && size > 0;
    for (int i = 3; passed && i < argc; ++i) {
        passed = check_library(argv[i], source, size, expected, length);
        if (passed) printf("Independent C client passed with %s\n", argv[i]);
        else fprintf(stderr, "Score C ABI check failed: %s\n", argv[i]);
    }
    free(expected);
    free(source);
    return passed ? 0 : 1;
}
