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

add_executable(portable_dsp_c_compressor_preflight compressor_preflight.c)
target_compile_features(portable_dsp_c_compressor_preflight PRIVATE c_std_99)
target_link_libraries(portable_dsp_c_compressor_preflight PRIVATE PortableDSP::portable_dsp_c)
if(WIN32)
    add_dependencies(portable_dsp_c_compressor_preflight portable_dsp_c_example_runtime)
endif()
add_test(NAME portable_dsp_c_compressor_preflight COMMAND portable_dsp_c_compressor_preflight)

option(PORTABLE_DSP_CHECK_RUNTIME_INVENTORY "Check actual dynamic ABI discovery and refusal fixtures" OFF)
if(PORTABLE_DSP_CHECK_RUNTIME_INVENTORY)
    find_package(Python3 REQUIRED COMPONENTS Interpreter)
    foreach(kind older newer missing_capability missing_export duplicate)
        add_library(portable_dsp_inventory_${kind} MODULE runtime_inventory_control.c)
        target_compile_features(portable_dsp_inventory_${kind} PRIVATE c_std_99)
    endforeach()
    target_compile_definitions(portable_dsp_inventory_older PRIVATE CONTROL_ABI=0)
    target_compile_definitions(portable_dsp_inventory_newer PRIVATE CONTROL_ABI=2)
    target_compile_definitions(portable_dsp_inventory_missing_capability PRIVATE CONTROL_ABI=1 CONTROL_MISSING_CAPABILITY)
    target_compile_definitions(portable_dsp_inventory_missing_export PRIVATE CONTROL_ABI=1 CONTROL_MISSING_EXPORT)
    target_compile_definitions(portable_dsp_inventory_duplicate PRIVATE CONTROL_ABI=1 CONTROL_DUPLICATE)
    add_test(NAME portable_dsp_runtime_inventory_controls
        COMMAND "${Python3_EXECUTABLE}" -B "${CMAKE_CURRENT_SOURCE_DIR}/check_runtime_inventory_controls.py"
            "$<TARGET_FILE:PortableDSP::portable_dsp_c>"
            "$<TARGET_FILE:portable_dsp_inventory_older>"
            "$<TARGET_FILE:portable_dsp_inventory_newer>"
            "$<TARGET_FILE:portable_dsp_inventory_missing_capability>"
            "$<TARGET_FILE:portable_dsp_inventory_missing_export>"
            "$<TARGET_FILE:portable_dsp_inventory_duplicate>")
    set_tests_properties(portable_dsp_runtime_inventory_controls PROPERTIES TIMEOUT 30)
endif()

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
    target_link_libraries(portable_dsp_c_prepared_heap PRIVATE PortableDSP::portable_dsp_c advapi32)
    add_dependencies(portable_dsp_c_prepared_heap portable_dsp_c_example_runtime)
    add_test(NAME portable_dsp_c_prepared_heap COMMAND portable_dsp_c_prepared_heap)
    add_test(NAME portable_dsp_c_wait_chain COMMAND portable_dsp_c_prepared_heap --wait-chain)
    set_tests_properties(portable_dsp_c_wait_chain PROPERTIES TIMEOUT 30)
endif()

option(PORTABLE_DSP_BUILD_WASAPI_EXAMPLE "Build the MSVC Windows audio endpoint probe" OFF)
option(PORTABLE_DSP_WASAPI_CLAP "Allow the Windows endpoint probe to host the fixed CLAP graph" OFF)
if(PORTABLE_DSP_BUILD_WASAPI_EXAMPLE)
    if(NOT WIN32 OR NOT MSVC)
        message(FATAL_ERROR "The WASAPI example requires MSVC and the Windows SDK.")
    endif()
    enable_language(CXX)
    add_executable(portable_dsp_c_wasapi wasapi.cpp)
    target_compile_features(portable_dsp_c_wasapi PRIVATE cxx_std_17)
    target_link_libraries(portable_dsp_c_wasapi PRIVATE PortableDSP::portable_dsp_c ole32 uuid mmdevapi)
    if(PORTABLE_DSP_WASAPI_CLAP)
        find_path(CLAP_INCLUDE_DIR NAMES clap/clap.h REQUIRED)
        target_include_directories(portable_dsp_c_wasapi SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
        target_compile_definitions(portable_dsp_c_wasapi PRIVATE PORTABLE_DSP_WASAPI_CLAP)
    endif()
    add_dependencies(portable_dsp_c_wasapi portable_dsp_c_example_runtime)
    add_test(NAME portable_dsp_c_wasapi_samples COMMAND portable_dsp_c_wasapi --self-test)
    add_test(NAME portable_dsp_c_wasapi_planar_chain_samples COMMAND portable_dsp_c_wasapi --planar-chain --self-test)
    add_test(NAME portable_dsp_c_wasapi_sidechain_samples COMMAND portable_dsp_c_wasapi --sidechain --self-test)
endif()

foreach(target IN ITEMS pitch_worker test_pitch_c)
    add_executable(${target} ${target}.c)
    target_compile_features(${target} PRIVATE c_std_99)
    target_link_libraries(${target} PRIVATE PortableDSP::portable_dsp_c)
    if(WIN32)
        add_dependencies(${target} portable_dsp_c_example_runtime)
    endif()
endforeach()
add_test(NAME portable_dsp_c_pitch COMMAND test_pitch_c)
