# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(SeparationHost LANGUAGES CXX)
find_package(OSTFSeparation CONFIG REQUIRED)
find_package(Threads REQUIRED)
add_executable(separation_host main.cpp)
target_compile_features(separation_host PRIVATE cxx_std_17)
target_link_libraries(separation_host PRIVATE OSTFSeparation::ostf_separation Threads::Threads)
get_target_property(kind OSTFSeparation::ostf_separation TYPE)
if(WIN32 AND kind STREQUAL "SHARED_LIBRARY")
    add_custom_command(TARGET separation_host POST_BUILD
        COMMAND "${CMAKE_COMMAND}" -E copy_if_different
        "$<TARGET_FILE:OSTFSeparation::ostf_separation>" "$<TARGET_FILE_DIR:separation_host>")
endif()
enable_testing()
add_test(NAME separation_host COMMAND separation_host)
