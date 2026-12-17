# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(PortableDSPExample LANGUAGES CXX)

find_package(PortableDSP CONFIG REQUIRED)
add_executable(portable_dsp_example main.cpp)
target_link_libraries(portable_dsp_example PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_gain_timeline render_gain_timeline.cpp)
target_link_libraries(portable_dsp_gain_timeline PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_stereo_compressor compress_stereo.cpp)
target_link_libraries(portable_dsp_stereo_compressor PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_sidechain duck_stereo.cpp)
target_link_libraries(portable_dsp_sidechain PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_stereo_limiter limit_stereo.cpp)
target_link_libraries(portable_dsp_stereo_limiter PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_planar_effect_chain filter_and_limit_stereo.cpp)
target_link_libraries(portable_dsp_planar_effect_chain PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_sine_voice play_sine_voice.cpp)
target_link_libraries(portable_dsp_sine_voice PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_ump_rotation play_ump_rotation.cpp)
target_link_libraries(portable_dsp_ump_rotation PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_mpe_members play_mpe_members.cpp)
target_link_libraries(portable_dsp_mpe_members PRIVATE PortableDSP::portable_dsp)

if(WIN32)
    add_executable(portable_dsp_mpe_winmm_probe probe_winmm_mpe.cpp)
    target_compile_features(portable_dsp_mpe_winmm_probe PRIVATE cxx_std_17)
    target_link_libraries(portable_dsp_mpe_winmm_probe PRIVATE winmm)
endif()

add_executable(portable_dsp_voice_delay mix_voice_delay.cpp)
target_link_libraries(portable_dsp_voice_delay PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_chord play_chord.cpp)
target_link_libraries(portable_dsp_chord PRIVATE PortableDSP::portable_dsp)
if(MINGW)
    target_link_options(portable_dsp_chord PRIVATE -municode)
endif()

add_executable(portable_dsp_stereo_hard_clip clip_stereo.cpp)
target_link_libraries(portable_dsp_stereo_hard_clip PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_stereo_tanh_saturator saturate_stereo.cpp)
target_link_libraries(portable_dsp_stereo_tanh_saturator PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_dc_block remove_dc.cpp)
target_link_libraries(portable_dsp_dc_block PRIVATE PortableDSP::portable_dsp)

add_executable(portable_dsp_wav_gain wav_gain.cpp)
target_link_libraries(portable_dsp_wav_gain PRIVATE PortableDSP::portable_dsp)
if(MINGW)
    target_link_options(portable_dsp_wav_gain PRIVATE -municode)
endif()

enable_testing()
if(TARGET portable_dsp_mpe_winmm_probe)
    add_test(NAME portable_dsp_winmm_ci_parser COMMAND portable_dsp_mpe_winmm_probe --self-test-ci)
endif()
add_test(NAME portable_dsp_standalone COMMAND portable_dsp_example)
add_test(NAME portable_dsp_standalone_gain_timeline COMMAND portable_dsp_gain_timeline)
add_test(NAME portable_dsp_stereo_compressor COMMAND portable_dsp_stereo_compressor)
add_test(NAME portable_dsp_sidechain COMMAND portable_dsp_sidechain)
add_test(NAME portable_dsp_sidechain_planar COMMAND portable_dsp_sidechain --planar)
add_test(NAME portable_dsp_sidechain_curve COMMAND portable_dsp_sidechain --curve)
add_test(NAME portable_dsp_stereo_limiter COMMAND portable_dsp_stereo_limiter)
add_test(NAME portable_dsp_stereo_lookahead COMMAND portable_dsp_stereo_limiter --lookahead)
add_test(NAME portable_dsp_planar_effect_chain COMMAND portable_dsp_planar_effect_chain)
add_test(NAME portable_dsp_low_pass_retune_example COMMAND portable_dsp_planar_effect_chain --retune)
add_test(NAME portable_dsp_planar_parameters_44100 COMMAND portable_dsp_planar_effect_chain --parameters 44100)
set_tests_properties(portable_dsp_planar_parameters_44100 PROPERTIES PASS_REGULAR_EXPRESSION
    "cutoffHz \\(0, 22050\\) Hz[\r\n]+ceilingDb \\[-120, 0\\] dBFS[\r\n]+releaseFrames \\[0, 16777216\\] frames[\r\n]+lookaheadFrames \\[1, 16777216\\] frames")
add_test(NAME portable_dsp_planar_parameters_96000 COMMAND portable_dsp_planar_effect_chain --parameters 96000)
set_tests_properties(portable_dsp_planar_parameters_96000 PROPERTIES PASS_REGULAR_EXPRESSION "cutoffHz \\(0, 48000\\) Hz")
add_test(NAME portable_dsp_planar_parameters_invalid_rate COMMAND portable_dsp_planar_effect_chain --parameters 0)
add_test(NAME portable_dsp_planar_parameters_invalid_text COMMAND portable_dsp_planar_effect_chain --parameters 48000Hz)
set_tests_properties(portable_dsp_planar_parameters_invalid_rate portable_dsp_planar_parameters_invalid_text
    PROPERTIES WILL_FAIL TRUE)
add_test(NAME portable_dsp_standalone_sine COMMAND portable_dsp_sine_voice)
add_test(NAME portable_dsp_standalone_sine_planar COMMAND portable_dsp_sine_voice --planar)
add_test(NAME portable_dsp_standalone_sine_note_gain COMMAND portable_dsp_sine_voice --note-gain)
add_test(NAME portable_dsp_standalone_sine_note_frequency COMMAND portable_dsp_sine_voice --note-frequency)
add_test(NAME portable_dsp_standalone_voice_delay COMMAND portable_dsp_voice_delay)
add_test(NAME portable_dsp_standalone_chord COMMAND portable_dsp_chord)
add_test(NAME portable_dsp_standalone_hard_clip COMMAND portable_dsp_stereo_hard_clip)
add_test(NAME portable_dsp_standalone_tanh_saturator COMMAND portable_dsp_stereo_tanh_saturator)
add_test(NAME portable_dsp_standalone_dc_block COMMAND portable_dsp_dc_block)
find_package(Python3 COMPONENTS Interpreter QUIET)
if(Python3_Interpreter_FOUND)
    add_test(NAME portable_dsp_standalone_chord_wav
        COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/test_chord_wav.py"
                $<TARGET_FILE:portable_dsp_chord>)
    add_test(NAME portable_dsp_wav_gain
        COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/test_wav_gain.py"
                $<TARGET_FILE:portable_dsp_wav_gain>)
endif()

add_executable(portable_dsp_eq_morph eq_morph.cpp)
target_link_libraries(portable_dsp_eq_morph PRIVATE PortableDSP::portable_dsp)
add_test(NAME portable_dsp_eq_morph COMMAND portable_dsp_eq_morph)

add_executable(portable_dsp_stereo_echo stereo_echo.cpp)
target_link_libraries(portable_dsp_stereo_echo PRIVATE PortableDSP::portable_dsp)
add_test(NAME portable_dsp_stereo_echo COMMAND portable_dsp_stereo_echo)
if(Python3_Interpreter_FOUND)
    add_test(NAME portable_dsp_stereo_echo_wav
        COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/test_stereo_echo.py"
                $<TARGET_FILE:portable_dsp_stereo_echo>)
endif()
