# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(PortableDSPCExample LANGUAGES C)

if(NOT TARGET PortableDSP::portable_dsp_c)
    find_package(PortableDSP CONFIG REQUIRED)
    if(NOT TARGET PortableDSP::portable_dsp_c)
        message(FATAL_ERROR "Install Portable DSP with PORTABLE_DSP_BUILD_C_API=ON.")
    endif()
endif()

add_executable(portable_dsp_c_example main.c)
target_compile_features(portable_dsp_c_example PRIVATE c_std_99)
target_link_libraries(portable_dsp_c_example PRIVATE PortableDSP::portable_dsp_c)
if(WIN32)
    add_custom_target(portable_dsp_c_example_runtime ALL
        COMMAND "${CMAKE_COMMAND}" -E copy_if_different
            "$<TARGET_FILE:PortableDSP::portable_dsp_c>" "$<TARGET_FILE_DIR:portable_dsp_c_example>"
        DEPENDS portable_dsp_c_example
        VERBATIM
    )
endif()

enable_testing()
add_test(NAME portable_dsp_c_example COMMAND portable_dsp_c_example)
