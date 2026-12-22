/* SPDX-License-Identifier: MIT */
/* Negative fixture exports only the version query. */
#include <stdint.h>

__declspec(dllexport) uint32_t __cdecl ostf_package_c_abi_version(void) {
    return UINT32_C(2);
}
