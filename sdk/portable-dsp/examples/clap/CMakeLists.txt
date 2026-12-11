# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(PortableDSPCLAP LANGUAGES CXX)

find_package(PortableDSP CONFIG REQUIRED)
find_path(CLAP_INCLUDE_DIR NAMES clap/clap.h REQUIRED)

if(MINGW)
    # A Windows host loading the module may not have the compiler's DLLs on PATH.
    string(APPEND CMAKE_MODULE_LINKER_FLAGS " -static")
endif()

add_library(portable_dsp_gain_clap MODULE gain_plugin.cpp)
target_include_directories(portable_dsp_gain_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_gain_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_gain_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)

add_library(portable_dsp_limiter_clap MODULE limiter_plugin.cpp)
target_include_directories(portable_dsp_limiter_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_limiter_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_limiter_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)

add_library(portable_dsp_sidechain_clap MODULE sidechain_plugin.cpp)
target_include_directories(portable_dsp_sidechain_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sidechain_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sidechain_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)

add_library(portable_dsp_sine_clap MODULE sine_plugin.cpp)
target_include_directories(portable_dsp_sine_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sine_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sine_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)

add_library(portable_dsp_sine_poly_clap MODULE sine_plugin.cpp)
target_compile_definitions(portable_dsp_sine_poly_clap PRIVATE PORTABLE_DSP_CLAP_SINE_POLY)
target_include_directories(portable_dsp_sine_poly_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sine_poly_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sine_poly_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)

add_library(portable_dsp_sine_native_clap MODULE sine_plugin.cpp)
target_compile_definitions(portable_dsp_sine_native_clap PRIVATE
    PORTABLE_DSP_CLAP_SINE_POLY PORTABLE_DSP_CLAP_NATIVE_NOTES)
target_include_directories(portable_dsp_sine_native_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sine_native_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sine_native_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)

include(CTest)
if(BUILD_TESTING)
    find_package(Threads REQUIRED)
    add_library(portable_dsp_switch_clap_fixture MODULE gain_plugin.cpp)
    target_compile_definitions(portable_dsp_switch_clap_fixture PRIVATE PORTABLE_DSP_CLAP_SWITCH_FIXTURE)
    target_include_directories(portable_dsp_switch_clap_fixture SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_switch_clap_fixture PRIVATE PortableDSP::portable_dsp)
    set_target_properties(portable_dsp_switch_clap_fixture PROPERTIES
        PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
    add_library(portable_dsp_choice_clap_fixture MODULE gain_plugin.cpp)
    target_compile_definitions(portable_dsp_choice_clap_fixture PRIVATE PORTABLE_DSP_CLAP_CHOICE_FIXTURE)
    target_include_directories(portable_dsp_choice_clap_fixture SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_choice_clap_fixture PRIVATE PortableDSP::portable_dsp)
    set_target_properties(portable_dsp_choice_clap_fixture PROPERTIES
        PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
    add_library(portable_dsp_metadata_clap_fixture MODULE gain_plugin.cpp)
    target_compile_definitions(portable_dsp_metadata_clap_fixture PRIVATE PORTABLE_DSP_CLAP_METADATA_FIXTURE)
    target_include_directories(portable_dsp_metadata_clap_fixture SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_metadata_clap_fixture PRIVATE PortableDSP::portable_dsp)
    set_target_properties(portable_dsp_metadata_clap_fixture PROPERTIES
        PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
    add_executable(portable_dsp_clap_test host_test.cpp)
    target_compile_features(portable_dsp_clap_test PRIVATE cxx_std_17)
    target_include_directories(portable_dsp_clap_test SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_clap_test PRIVATE PortableDSP::portable_dsp Threads::Threads ${CMAKE_DL_LIBS})
    if(MINGW)
        # Run the reference host with the same system-only PATH as the modules.
        target_link_options(portable_dsp_clap_test PRIVATE -static)
    endif()
    add_test(NAME portable_dsp_clap_host COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_gain_clap>)
    set_tests_properties(portable_dsp_clap_host PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_limiter_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_limiter_clap> --limiter)
    set_tests_properties(portable_dsp_clap_limiter_host PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sidechain_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sidechain_clap> --sidechain)
    set_tests_properties(portable_dsp_clap_sidechain_host PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sidechain_benchmark
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sidechain_clap> --sidechain-benchmark)
    set_tests_properties(portable_dsp_clap_sidechain_benchmark PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sidechain_benchmark_44100
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sidechain_clap> --sidechain-benchmark 44100 64)
    set_tests_properties(portable_dsp_clap_sidechain_benchmark_44100 PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sidechain_automation_benchmark
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sidechain_clap> --sidechain-automation-benchmark 44100 64)
    set_tests_properties(portable_dsp_clap_sidechain_automation_benchmark PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sine_host COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sine_clap> --sine)
    set_tests_properties(portable_dsp_clap_sine_host PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sine_poly_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sine_poly_clap> --sine-poly)
    set_tests_properties(portable_dsp_clap_sine_poly_host PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sine_native_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sine_native_clap> --sine-native)
    set_tests_properties(portable_dsp_clap_sine_native_host PROPERTIES TIMEOUT 30)

    set(CLAP_VALIDATOR_EXECUTABLE "" CACHE FILEPATH "Optional path to an independent clap-validator executable")
    if(CLAP_VALIDATOR_EXECUTABLE)
        add_test(NAME portable_dsp_clap_metadata_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_metadata_clap_fixture>)
        set_tests_properties(portable_dsp_clap_metadata_validator PROPERTIES TIMEOUT 120)
        add_test(NAME portable_dsp_clap_choice_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_choice_clap_fixture>)
        set_tests_properties(portable_dsp_clap_choice_validator PROPERTIES TIMEOUT 120)
        add_test(NAME portable_dsp_clap_switch_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_switch_clap_fixture>)
        set_tests_properties(portable_dsp_clap_switch_validator PROPERTIES TIMEOUT 120)
        add_test(NAME portable_dsp_clap_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_gain_clap>)
        set_tests_properties(portable_dsp_clap_validator PROPERTIES TIMEOUT 120)
        add_test(NAME portable_dsp_clap_limiter_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_limiter_clap>)
        set_tests_properties(portable_dsp_clap_limiter_validator PROPERTIES TIMEOUT 120)
        add_test(NAME portable_dsp_clap_sidechain_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_sidechain_clap>)
        set_tests_properties(portable_dsp_clap_sidechain_validator PROPERTIES TIMEOUT 120)
        add_test(NAME portable_dsp_clap_sine_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_sine_clap>)
        set_tests_properties(portable_dsp_clap_sine_validator PROPERTIES TIMEOUT 120)
        add_test(NAME portable_dsp_clap_sine_poly_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_sine_poly_clap>)
        set_tests_properties(portable_dsp_clap_sine_poly_validator PROPERTIES TIMEOUT 120)
        add_test(NAME portable_dsp_clap_sine_native_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_sine_native_clap>)
        set_tests_properties(portable_dsp_clap_sine_native_validator PROPERTIES TIMEOUT 120)
    endif()

    if(MINGW AND DEFINED ENV{SystemRoot})
        # Exercise both the modules and the reference host without compiler DLLs on PATH.
        get_property(portable_dsp_clap_tests DIRECTORY PROPERTY TESTS)
        set_tests_properties(${portable_dsp_clap_tests} PROPERTIES ENVIRONMENT
            "PATH=$ENV{SystemRoot}/System32\\;$ENV{SystemRoot}")
    endif()
endif()
