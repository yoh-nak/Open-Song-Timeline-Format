#ifndef OSTF_KEYS_H
#define OSTF_KEYS_H
#include <stdint.h>
#if defined(_WIN32)
# if defined(OSTF_KEYS_BUILD)
#  define OSTF_KEYS_API __declspec(dllexport)
# else
#  define OSTF_KEYS_API __declspec(dllimport)
# endif
# define OSTF_KEYS_CALL __cdecl
#else
# define OSTF_KEYS_API __attribute__((visibility("default")))
# define OSTF_KEYS_CALL
#endif
#ifdef __cplusplus
extern "C" {
#endif

#define OSTF_KEYS_ABI 1u
#define OSTF_KEYS_MAX_FRAMES 512u
#define OSTF_KEYS_MAX_EVENTS 64u

typedef struct ostf_keys ostf_keys;
typedef struct ostf_keys_event {
    uint32_t frame; /* zero based within this block */
    uint8_t track;
    uint8_t midi[3]; /* explicit channel status and two data bytes */
} ostf_keys_event;

enum {
    OSTF_KEYS_OK = 0, OSTF_KEYS_ARGUMENT = 1, OSTF_KEYS_RATE = 2,
    OSTF_KEYS_STATE = 3, OSTF_KEYS_ID = 4, OSTF_KEYS_VERSION = 5,
    OSTF_KEYS_APPLY = 6, OSTF_KEYS_VERIFY = 7, OSTF_KEYS_MEMORY = 8,
    OSTF_KEYS_STOPPED = 9, OSTF_KEYS_BLOCK = 10, OSTF_KEYS_EVENTS = 11,
    OSTF_KEYS_INTERNAL = 12, OSTF_KEYS_MISSING = 13
};

OSTF_KEYS_API uint32_t OSTF_KEYS_CALL ostf_keys_abi(void);
/* Control thread. NULL/0 selects the default four-track routing.
   On success the new instance is stopped. The DLL owns its storage. */
OSTF_KEYS_API int32_t OSTF_KEYS_CALL ostf_keys_create(
    uint32_t rate, uint32_t max_frames, const void *state, uint32_t state_bytes,
    ostf_keys **out);
OSTF_KEYS_API void OSTF_KEYS_CALL ostf_keys_destroy(ostf_keys *keys);
OSTF_KEYS_API int32_t OSTF_KEYS_CALL ostf_keys_start(ostf_keys *keys);
OSTF_KEYS_API int32_t OSTF_KEYS_CALL ostf_keys_stop(ostf_keys *keys);
/* One caller per handle. Separate non-overlapping writable float channels.
   Invalid buffer geometry is untouched. Other failures silence valid outputs. */
OSTF_KEYS_API int32_t OSTF_KEYS_CALL ostf_keys_process(
    ostf_keys *keys, float *left, float *right, uint32_t frames,
    const ostf_keys_event *events, uint32_t count);

#ifdef __cplusplus
}
#endif
#endif
