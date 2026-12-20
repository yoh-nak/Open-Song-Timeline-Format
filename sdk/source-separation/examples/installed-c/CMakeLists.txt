# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(OSTFSeparationExample LANGUAGES C)
find_package(OSTFSeparation CONFIG REQUIRED)
get_target_property(separation_type OSTFSeparation::ostf_separation TYPE)
if(separation_type STREQUAL "STATIC_LIBRARY")
    enable_language(CXX)
endif()
add_executable(ostf_hpss_example main.c pitch.c)
target_link_libraries(ostf_hpss_example PRIVATE OSTFSeparation::ostf_separation)
if(UNIX)
    target_link_libraries(ostf_hpss_example PRIVATE m)
endif()
if(WIN32 AND separation_type STREQUAL "SHARED_LIBRARY")
    add_custom_command(TARGET ostf_hpss_example POST_BUILD
        COMMAND "${CMAKE_COMMAND}" -E copy_if_different
            "$<TARGET_FILE:OSTFSeparation::ostf_separation>"
            "$<TARGET_FILE_DIR:ostf_hpss_example>")
endif()
enable_testing()
add_test(NAME ostf_hpss_installed COMMAND ostf_hpss_example)
