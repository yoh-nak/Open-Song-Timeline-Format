// SPDX-License-Identifier: MIT
#pragma once
#include <clap/clap.h>

// Experimental example extension, not part of the CLAP standard or SDK ABI.
// All functions run on the main thread. Pointers are borrowed for one call.
// Host copies selections before enqueue returns. Never complete inline.
#define OSTF_CLAP_RENDER_V1 "org.ostf.example.offline-render/1"
typedef struct ostf_voice_request {
    uint64_t snapshot;      // nonzero host handle for immutable score, cast and edits
    uint64_t start_frame;   // absolute, 48 kHz
    uint32_t frame_count;
    const char *voice_id;   // UTF-8
    const char *route;      // host registry alias, never a path or command
} ostf_voice_request_t;

typedef struct ostf_host_render {
    bool (CLAP_ABI *enqueue)(const clap_host_t *, uint64_t ticket,
                             const ostf_voice_request_t *);
} ostf_host_render_t;

typedef struct ostf_plugin_render {
    // Returns zero on rejection. A newer accepted request supersedes the old one.
    uint64_t (CLAP_ABI *request)(const clap_plugin_t *, const ostf_voice_request_t *);
    // Inactive only. Send exactly one OSTFPCM1 state matching the request.
    bool (CLAP_ABI *complete)(const clap_plugin_t *, uint64_t ticket,
                              const uint8_t *state, uint32_t size);
    // Also use for failed jobs. The host owns worker lifetime and diagnostics.
    bool (CLAP_ABI *cancel)(const clap_plugin_t *, uint64_t ticket);
} ostf_plugin_render_t;
