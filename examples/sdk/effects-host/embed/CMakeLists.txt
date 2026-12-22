# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(ping_embedding LANGUAGES C)
find_package(PortableDSP CONFIG REQUIRED)
add_subdirectory(.. ping-dsp)
add_executable(embed_check main.c)
target_link_libraries(embed_check PRIVATE OSTF::ping_insert)
target_compile_features(embed_check PRIVATE c_std_99)
if(WIN32)
    add_custom_command(TARGET embed_check POST_BUILD COMMAND ${CMAKE_COMMAND} -E copy_if_different
        "$<TARGET_FILE:PortableDSP::portable_dsp_c>" "$<TARGET_FILE_DIR:embed_check>")
endif()
enable_testing()
add_test(NAME embed_check COMMAND embed_check)
