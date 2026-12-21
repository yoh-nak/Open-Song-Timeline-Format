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
enable_testing()
add_test(NAME ostf_hpss_installed COMMAND ostf_hpss_example)

# Simulate a plug-in module in a host that does not link the DSP library.
add_library(clip_worker MODULE worker.c)
target_link_libraries(clip_worker PRIVATE OSTFSeparation::ostf_separation)
add_executable(planar_host planar.c)
target_include_directories(planar_host PRIVATE
    "$<TARGET_PROPERTY:OSTFSeparation::ostf_separation,INTERFACE_INCLUDE_DIRECTORIES>")
if(UNIX)
    target_link_libraries(planar_host PRIVATE m ${CMAKE_DL_LIBS})
endif()
add_dependencies(planar_host clip_worker)
if(WIN32 AND separation_type STREQUAL "SHARED_LIBRARY")
    add_custom_target(copy_separation_runtime ALL
        COMMAND "${CMAKE_COMMAND}" -E copy_if_different
            "$<TARGET_FILE:OSTFSeparation::ostf_separation>"
            "$<TARGET_FILE_DIR:clip_worker>")
    add_dependencies(clip_worker copy_separation_runtime)
    add_dependencies(ostf_hpss_example copy_separation_runtime)
endif()
add_test(NAME ostf_planar_module COMMAND planar_host "$<TARGET_FILE:clip_worker>")
