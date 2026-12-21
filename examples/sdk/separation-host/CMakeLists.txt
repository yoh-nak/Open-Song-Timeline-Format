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
add_executable(separation_blocks blocks.cpp)
target_compile_features(separation_blocks PRIVATE cxx_std_17)
target_link_libraries(separation_blocks PRIVATE OSTFSeparation::ostf_separation Threads::Threads)
if(WIN32 AND kind STREQUAL "SHARED_LIBRARY")
    # Both executables use the same runtime directory.
    add_dependencies(separation_blocks separation_host)
endif()
enable_testing()
add_test(NAME separation_blocks COMMAND separation_blocks)
add_test(NAME separation_host COMMAND separation_host)

if(WIN32)
    # An executable cannot be a directory. Only this child sees the bad path.
    add_test(NAME separation_no_temp COMMAND separation_blocks --no-temp)
    set_tests_properties(separation_no_temp PROPERTIES
        ENVIRONMENT "TMP=$<TARGET_FILE:separation_blocks>;TEMP=$<TARGET_FILE:separation_blocks>")
endif()
