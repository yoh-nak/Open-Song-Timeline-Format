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

option(PORTABLE_DSP_BUILD_TIMING_EXAMPLE "Build the installed C ABI timing example" OFF)
if(PORTABLE_DSP_BUILD_TIMING_EXAMPLE)
    add_executable(portable_dsp_c_timing timing.c)
    target_compile_features(portable_dsp_c_timing PRIVATE c_std_99)
    target_link_libraries(portable_dsp_c_timing PRIVATE PortableDSP::portable_dsp_c)
    if(WIN32)
        add_dependencies(portable_dsp_c_timing portable_dsp_c_example_runtime)
    elseif(UNIX)
        target_link_libraries(portable_dsp_c_timing PRIVATE m)
    endif()
    add_test(NAME portable_dsp_c_timing COMMAND portable_dsp_c_timing)
endif()

option(PORTABLE_DSP_CHECK_DEBUG_HEAP "Observe DLL heap calls with the MSVC debug CRT" OFF)
if(PORTABLE_DSP_CHECK_DEBUG_HEAP)
    if(NOT MSVC)
        message(FATAL_ERROR "The DLL heap probe requires the MSVC debug CRT.")
    endif()
    add_executable(portable_dsp_c_prepared_heap prepared_heap.c)
    target_compile_features(portable_dsp_c_prepared_heap PRIVATE c_std_99)
    target_link_libraries(portable_dsp_c_prepared_heap PRIVATE PortableDSP::portable_dsp_c)
    add_dependencies(portable_dsp_c_prepared_heap portable_dsp_c_example_runtime)
    add_test(NAME portable_dsp_c_prepared_heap COMMAND portable_dsp_c_prepared_heap)
endif()
