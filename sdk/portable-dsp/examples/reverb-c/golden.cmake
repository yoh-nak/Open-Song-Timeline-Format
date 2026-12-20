# SPDX-License-Identifier: MIT
file(SHA256 "${file}" actual)
if(NOT actual STREQUAL digest)
    message(FATAL_ERROR "Legacy PCM mismatch in ${file}")
endif()
