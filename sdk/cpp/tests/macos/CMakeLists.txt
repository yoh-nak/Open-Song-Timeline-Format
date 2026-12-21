# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(OSTFMacPlugins LANGUAGES CXX OBJCXX)
if(NOT CMAKE_SYSTEM_NAME STREQUAL "Darwin")
    message(FATAL_ERROR "This reference host requires macOS")
endif()
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
find_package(PortableDSP CONFIG REQUIRED)
find_path(VST3_SDK_ROOT NAMES pluginterfaces/vst/ivstevents.h REQUIRED)
find_package(Python3 COMPONENTS Interpreter REQUIRED)
set(examples "${CMAKE_CURRENT_SOURCE_DIR}/../../../portable-dsp/examples")
add_subdirectory("${examples}/clap" clap EXCLUDE_FROM_ALL)
add_library(ostf_gain MODULE ../tools_vst3_fixture.cpp midi.mm)
set_target_properties(ostf_gain PROPERTIES OBJCXX_STANDARD 17 OBJCXX_STANDARD_REQUIRED ON)
target_compile_definitions(ostf_gain PRIVATE OSTF_MIDI_FIXTURE)
target_link_libraries(ostf_gain PRIVATE "-framework Foundation")
add_library(ostf_instrument MODULE "${examples}/vst3/instrument_module.cpp")
target_link_libraries(ostf_instrument PRIVATE PortableDSP::portable_dsp)
add_executable(ostf_mac_host host.cpp output.cpp)
target_link_libraries(ostf_mac_host PRIVATE "-framework CoreFoundation" "-framework AudioToolbox" "-framework CoreAudio")
foreach(target IN ITEMS ostf_gain ostf_instrument ostf_mac_host)
    target_include_directories(${target} PRIVATE .. ../../include)
    target_include_directories(${target} SYSTEM PRIVATE "${VST3_SDK_ROOT}")
endforeach()
add_custom_target(mac_plugins ALL
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/bundles.py" "${CMAKE_BINARY_DIR}/plugins"
        "$<TARGET_FILE:ostf_gain>" "$<TARGET_FILE:ostf_instrument>"
        "$<TARGET_FILE:portable_dsp_gain_clap>" "$<TARGET_FILE:portable_dsp_sine_native_clap>"
    DEPENDS ostf_gain ostf_instrument portable_dsp_gain_clap portable_dsp_sine_native_clap
            ostf_mac_host portable_dsp_clap_test
    VERBATIM)
enable_testing()
add_test(NAME mac_plugins COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/verify.py"
    "${CMAKE_BINARY_DIR}/plugins" "$<TARGET_FILE:ostf_mac_host>" "$<TARGET_FILE:portable_dsp_clap_test>")
set_tests_properties(mac_plugins PROPERTIES TIMEOUT 90)
