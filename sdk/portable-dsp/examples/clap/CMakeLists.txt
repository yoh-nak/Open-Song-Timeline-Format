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

add_library(portable_dsp_basic_graph_clap MODULE basic_graph_plugin.cpp)
target_include_directories(portable_dsp_basic_graph_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_basic_graph_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_basic_graph_clap PROPERTIES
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
option(PORTABLE_DSP_CLAP_SINE_CONTROL_STATE_V2 "Build an isolated incompatible preset version for conformance" OFF)
if(PORTABLE_DSP_CLAP_SINE_CONTROL_STATE_V2)
    target_compile_definitions(portable_dsp_sine_poly_clap PRIVATE PORTABLE_DSP_CLAP_SINE_CONTROL_STATE_V2)
endif()
target_include_directories(portable_dsp_sine_poly_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sine_poly_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sine_poly_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)

add_library(portable_dsp_sine_native_clap MODULE sine_plugin.cpp)
target_compile_definitions(portable_dsp_sine_native_clap PRIVATE
    PORTABLE_DSP_CLAP_SINE_POLY PORTABLE_DSP_CLAP_NATIVE_NOTES)
option(PORTABLE_DSP_CLAP_NOTE_TRACE "Build opt-in CLAP event and PCM observation fixtures" OFF)
option(PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY "Observe callback resources with the Windows debug CRT" OFF)
if(PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY)
    if(NOT WIN32 OR NOT MSVC OR NOT PORTABLE_DSP_CLAP_NOTE_TRACE)
        message(FATAL_ERROR "Callback observation requires Windows, MSVC and CLAP note tracing.")
    endif()
    foreach(target portable_dsp_gain_clap portable_dsp_sidechain_clap)
        target_compile_definitions(${target} PRIVATE PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY)
    endforeach()
endif()
add_library(portable_dsp_sine_mpe_clap MODULE sine_plugin.cpp)
target_compile_definitions(portable_dsp_sine_mpe_clap PRIVATE PORTABLE_DSP_CLAP_SINE_POLY PORTABLE_DSP_CLAP_MPE)
target_include_directories(portable_dsp_sine_mpe_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sine_mpe_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sine_mpe_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
add_library(portable_dsp_sine_ump_clap MODULE sine_plugin.cpp)
target_compile_definitions(portable_dsp_sine_ump_clap PRIVATE PORTABLE_DSP_CLAP_SINE_POLY PORTABLE_DSP_CLAP_UMP)
target_include_directories(portable_dsp_sine_ump_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sine_ump_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sine_ump_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
add_library(portable_dsp_sine_ump_mpe_clap MODULE sine_plugin.cpp)
target_compile_definitions(portable_dsp_sine_ump_mpe_clap PRIVATE
    PORTABLE_DSP_CLAP_SINE_POLY PORTABLE_DSP_CLAP_UMP PORTABLE_DSP_CLAP_DUAL_UMP)
target_include_directories(portable_dsp_sine_ump_mpe_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sine_ump_mpe_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sine_ump_mpe_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
if(PORTABLE_DSP_CLAP_NOTE_TRACE)
    add_library(portable_dsp_source_selector_clap MODULE gain_plugin.cpp)
    target_compile_definitions(portable_dsp_source_selector_clap PRIVATE PORTABLE_DSP_CLAP_SOURCE_SELECTOR_FIXTURE)
    target_include_directories(portable_dsp_source_selector_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_source_selector_clap PRIVATE PortableDSP::portable_dsp)
    set_target_properties(portable_dsp_source_selector_clap PROPERTIES
        PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
    add_library(portable_dsp_sidechain_handoff_clap MODULE gain_plugin.cpp)
    target_compile_definitions(portable_dsp_sidechain_handoff_clap PRIVATE PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE)
    if(PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY)
        target_compile_definitions(portable_dsp_sidechain_handoff_clap PRIVATE PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY)
    endif()
    target_include_directories(portable_dsp_sidechain_handoff_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_sidechain_handoff_clap PRIVATE PortableDSP::portable_dsp)
    set_target_properties(portable_dsp_sidechain_handoff_clap PROPERTIES
        PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
    add_library(portable_dsp_planar_chain_clap_fixture MODULE basic_graph_plugin.cpp)
    target_compile_definitions(portable_dsp_planar_chain_clap_fixture PRIVATE PORTABLE_DSP_CLAP_PLANAR_CHAIN_TRACE)
    target_include_directories(portable_dsp_planar_chain_clap_fixture SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_planar_chain_clap_fixture PRIVATE PortableDSP::portable_dsp)
    set_target_properties(portable_dsp_planar_chain_clap_fixture PROPERTIES
        PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
    foreach(target portable_dsp_planar_chain_clap_fixture portable_dsp_sine_clap portable_dsp_sine_native_clap portable_dsp_sine_poly_clap portable_dsp_sine_mpe_clap
                   portable_dsp_sine_ump_clap portable_dsp_sine_ump_mpe_clap
                   portable_dsp_gain_clap portable_dsp_basic_graph_clap portable_dsp_source_selector_clap
                   portable_dsp_sidechain_clap portable_dsp_sidechain_handoff_clap)
        target_compile_definitions(${target} PRIVATE PORTABLE_DSP_CLAP_NOTE_TRACE)
        if(MSVC)
            target_compile_definitions(${target} PRIVATE _CRT_SECURE_NO_WARNINGS)
        endif()
    endforeach()
endif()
target_include_directories(portable_dsp_sine_native_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
target_link_libraries(portable_dsp_sine_native_clap PRIVATE PortableDSP::portable_dsp)
set_target_properties(portable_dsp_sine_native_clap PROPERTIES
    PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)

include(CTest)
option(PORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST "Build the independent-host worker handoff fixture" OFF)
if(PORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST)
    find_package(Threads REQUIRED)
    add_library(portable_dsp_worker_handoff_clap MODULE worker_handoff_fixture.cpp)
    target_include_directories(portable_dsp_worker_handoff_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_worker_handoff_clap PRIVATE PortableDSP::portable_dsp Threads::Threads)
    if(MSVC)
        target_compile_options(portable_dsp_worker_handoff_clap PRIVATE /EHsc)
        target_compile_definitions(portable_dsp_worker_handoff_clap PRIVATE _CRT_SECURE_NO_WARNINGS)
    endif()
    set_target_properties(portable_dsp_worker_handoff_clap PROPERTIES
        PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
    add_library(portable_dsp_preset_handoff_clap MODULE preset_handoff_fixture.cpp)
    target_include_directories(portable_dsp_preset_handoff_clap SYSTEM PRIVATE "${CLAP_INCLUDE_DIR}")
    target_link_libraries(portable_dsp_preset_handoff_clap PRIVATE PortableDSP::portable_dsp Threads::Threads)
    if(MSVC)
        target_compile_options(portable_dsp_preset_handoff_clap PRIVATE /EHsc)
        target_compile_definitions(portable_dsp_preset_handoff_clap PRIVATE _CRT_SECURE_NO_WARNINGS)
    endif()
    set_target_properties(portable_dsp_preset_handoff_clap PROPERTIES
        PREFIX "" SUFFIX ".clap" CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN ON)
endif()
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
    add_test(NAME portable_dsp_clap_gain_pair COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_gain_clap> --gain-pair)
    set_tests_properties(portable_dsp_clap_host PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_planar_chain_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_gain_clap> --planar-chain)
    set_tests_properties(portable_dsp_clap_planar_chain_host PROPERTIES TIMEOUT 30)
    if(TARGET portable_dsp_planar_chain_clap_fixture)
        get_filename_component(ostf_root "${CMAKE_CURRENT_SOURCE_DIR}/../../../.." ABSOLUTE)
        set(check_planar_capture "${ostf_root}/examples/sdk/check-planar-chain-callback.py")
        if(EXISTS "${check_planar_capture}" AND EXISTS "${ostf_root}/sdk/python/src/ostf_sdk")
            find_package(Python3 QUIET COMPONENTS Interpreter)
            if(Python3_Interpreter_FOUND)
                add_test(NAME portable_dsp_clap_planar_chain_transport
                    COMMAND "${CMAKE_COMMAND}" -E env "PYTHONPATH=${ostf_root}/sdk/python/src"
                        "${Python3_EXECUTABLE}" -B "${check_planar_capture}" --reference
                        $<TARGET_FILE:portable_dsp_clap_test> $<TARGET_FILE:portable_dsp_planar_chain_clap_fixture>)
                set_tests_properties(portable_dsp_clap_planar_chain_transport PROPERTIES TIMEOUT 45)
            endif()
        endif()
    endif()
    option(PORTABLE_DSP_CLAP_DENSE_GAIN_PROCESS_CHECK
        "Observe dense CLAP gain processing with the shared MSVC Debug CRT" OFF)
    if(WIN32 AND MSVC AND PORTABLE_DSP_CLAP_DENSE_GAIN_PROCESS_CHECK)
        foreach(rate IN ITEMS 48000 96000)
            foreach(block IN ITEMS 256 480)
                set(test portable_dsp_clap_dense_gain_process_${rate}_${block})
                add_test(NAME ${test} COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_gain_clap>
                    --gain-dense-process-check ${rate} ${block} CONFIGURATIONS Debug)
                set_tests_properties(${test} PROPERTIES TIMEOUT 30)
            endforeach()
        endforeach()
    endif()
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
    if(CMAKE_SIZEOF_VOID_P EQUAL 8 AND CMAKE_SYSTEM_PROCESSOR MATCHES "^(x86_64|AMD64|amd64)$")
        add_test(NAME portable_dsp_clap_sidechain_denormal_benchmark
            COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sidechain_clap>
                --sidechain-denormal-benchmark)
        set_tests_properties(portable_dsp_clap_sidechain_denormal_benchmark PROPERTIES TIMEOUT 30)
    endif()
    option(PORTABLE_DSP_CLAP_SIDECHAIN_PROCESS_CHECK
        "Observe CLAP sidechain processing with the shared MSVC Debug CRT" OFF)
    if(WIN32 AND MSVC AND PORTABLE_DSP_CLAP_SIDECHAIN_PROCESS_CHECK)
        add_test(NAME portable_dsp_clap_sidechain_process_44100
            COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sidechain_clap>
                --sidechain-process-check 44100 64 CONFIGURATIONS Debug)
        add_test(NAME portable_dsp_clap_sidechain_process_48000
            COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sidechain_clap>
                --sidechain-process-check 48000 256 CONFIGURATIONS Debug)
        set_tests_properties(portable_dsp_clap_sidechain_process_44100
            portable_dsp_clap_sidechain_process_48000 PROPERTIES TIMEOUT 30)
    endif()
    add_test(NAME portable_dsp_clap_sine_host COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sine_clap> --sine)
    set_tests_properties(portable_dsp_clap_sine_host PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sine_poly_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sine_poly_clap> --sine-poly)
    set_tests_properties(portable_dsp_clap_sine_poly_host PROPERTIES TIMEOUT 30)
    add_test(NAME portable_dsp_clap_sine_native_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sine_native_clap> --sine-native)
    set_tests_properties(portable_dsp_clap_sine_native_host PROPERTIES TIMEOUT 30)
    option(PORTABLE_DSP_CLAP_ISOLATED_GAIN_PROCESS_CHECK
        "Observe CLAP isolated instrument gain processing with the shared MSVC Debug CRT" OFF)
    if(WIN32 AND MSVC AND PORTABLE_DSP_CLAP_ISOLATED_GAIN_PROCESS_CHECK)
        add_test(NAME portable_dsp_clap_sine_isolated_gain_process
            COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sine_native_clap>
                --sine-isolated-gain-process-check CONFIGURATIONS Debug)
        set_tests_properties(portable_dsp_clap_sine_isolated_gain_process PROPERTIES TIMEOUT 30)
    endif()
    add_test(NAME portable_dsp_clap_mpe_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_sine_mpe_clap> --sine-mpe)
    set_tests_properties(portable_dsp_clap_mpe_host PROPERTIES TIMEOUT 30)

    add_test(NAME portable_dsp_clap_basic_graph_host
        COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_basic_graph_clap> --basic-graph)
    set_tests_properties(portable_dsp_clap_basic_graph_host PROPERTIES TIMEOUT 30)

    if(WIN32 AND MSVC AND PORTABLE_DSP_CLAP_NOTE_TRACE AND
       (CMAKE_CONFIGURATION_TYPES OR CMAKE_BUILD_TYPE STREQUAL "Debug"))
        foreach(rate IN ITEMS 44100 48000 96000)
            set(plan "${CMAKE_CURRENT_BINARY_DIR}/basic-graph-gain-${rate}.txt")
            file(GENERATE OUTPUT "${plan}" CONTENT "OSTF-Gain-Steps-1 ${rate} 0.25 3\n4 0.5\n62 0.75\n65 0.25\n")
            add_test(NAME portable_dsp_clap_basic_graph_saved_gain_${rate}
                COMMAND portable_dsp_clap_test $<TARGET_FILE:portable_dsp_basic_graph_clap>
                    --basic-graph-saved-gain-check ${rate} CONFIGURATIONS Debug)
            set_tests_properties(portable_dsp_clap_basic_graph_saved_gain_${rate} PROPERTIES
                TIMEOUT 30 ENVIRONMENT "OSTF_CLAP_PREPARED_GAIN_STEPS=${plan}")
        endforeach()
    endif()

    set(CLAP_VALIDATOR_EXECUTABLE "" CACHE FILEPATH "Optional path to an independent clap-validator executable")
    if(CLAP_VALIDATOR_EXECUTABLE)
        if(TARGET portable_dsp_planar_chain_clap_fixture)
            add_test(NAME portable_dsp_clap_planar_chain_validator
                COMMAND "${CMAKE_COMMAND}" -E env --unset=OSTF_CLAP_PREPARED_GAIN_STEPS --unset=OSTF_CLAP_NOTE_TRACE_DIR
                    "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_planar_chain_clap_fixture>)
            set_tests_properties(portable_dsp_clap_planar_chain_validator PROPERTIES TIMEOUT 120)
        endif()
        add_test(NAME portable_dsp_clap_basic_graph_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_basic_graph_clap>)
        set_tests_properties(portable_dsp_clap_basic_graph_validator PROPERTIES TIMEOUT 120)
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
        add_test(NAME portable_dsp_clap_sine_ump_mpe_validator
            COMMAND "${CLAP_VALIDATOR_EXECUTABLE}" validate --only-failed $<TARGET_FILE:portable_dsp_sine_ump_mpe_clap>)
        set_tests_properties(portable_dsp_clap_sine_ump_mpe_validator PROPERTIES TIMEOUT 120)
    endif()

    if(MINGW AND DEFINED ENV{SystemRoot})
        # Exercise both the modules and the reference host without compiler DLLs on PATH.
        get_property(portable_dsp_clap_tests DIRECTORY PROPERTY TESTS)
        set_tests_properties(${portable_dsp_clap_tests} PROPERTIES ENVIRONMENT
            "PATH=$ENV{SystemRoot}/System32\\;$ENV{SystemRoot}")
    endif()
endif()
