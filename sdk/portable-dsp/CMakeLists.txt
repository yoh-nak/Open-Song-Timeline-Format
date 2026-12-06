# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(PortableDSP LANGUAGES CXX)

include(GNUInstallDirs)
include(CMakePackageConfigHelpers)

add_library(portable_dsp STATIC src/gain.cpp src/delay.cpp src/gain_timeline.cpp src/one_pole_low_pass.cpp src/biquad.cpp src/fir.cpp src/compressor.cpp src/sample_peak_limiter.cpp src/sine_voice.cpp src/sine_voice_pool.cpp src/saturation.cpp)
add_library(PortableDSP::portable_dsp ALIAS portable_dsp)
target_compile_features(portable_dsp PUBLIC cxx_std_17)
target_include_directories(portable_dsp PUBLIC
    "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>"
    "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>"
)
set_target_properties(portable_dsp PROPERTIES POSITION_INDEPENDENT_CODE ON)
if(MSVC)
    set_source_files_properties(src/biquad.cpp src/fir.cpp src/compressor.cpp src/sample_peak_limiter.cpp src/sine_voice.cpp src/sine_voice_pool.cpp src/saturation.cpp PROPERTIES COMPILE_OPTIONS "/fp:strict")
elseif(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    set_source_files_properties(src/biquad.cpp src/fir.cpp src/compressor.cpp src/sample_peak_limiter.cpp src/sine_voice.cpp src/sine_voice_pool.cpp src/saturation.cpp PROPERTIES COMPILE_OPTIONS "-fno-fast-math;-ffp-contract=off")
endif()

option(PORTABLE_DSP_BUILD_C_API "Build the optional shared Portable DSP C ABI preview" OFF)
if(PORTABLE_DSP_BUILD_C_API)
    add_library(portable_dsp_c SHARED src/c_api.cpp)
    add_library(PortableDSP::portable_dsp_c ALIAS portable_dsp_c)
    target_link_libraries(portable_dsp_c PRIVATE portable_dsp)
    target_compile_definitions(portable_dsp_c PRIVATE PORTABLE_DSP_C_BUILDING_LIBRARY)
    target_include_directories(portable_dsp_c PUBLIC
        "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>"
        "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>"
    )
    set_target_properties(portable_dsp_c PROPERTIES CXX_VISIBILITY_PRESET hidden)
    if(MINGW)
        target_link_options(portable_dsp_c PRIVATE -static)
    elseif(APPLE)
        target_link_options(portable_dsp_c PRIVATE
            "LINKER:-exported_symbol,_portable_dsp_c_abi_version"
            "LINKER:-exported_symbol,_portable_dsp_c_capability_id"
            "LINKER:-exported_symbol,_portable_dsp_c_process_gain"
            "LINKER:-exported_symbol,_portable_dsp_c_gain_smoother_create"
            "LINKER:-exported_symbol,_portable_dsp_c_gain_smoother_process"
            "LINKER:-exported_symbol,_portable_dsp_c_gain_smoother_process_planar"
            "LINKER:-exported_symbol,_portable_dsp_c_gain_smoother_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_gain_smoother_destroy"
            "LINKER:-exported_symbol,_portable_dsp_c_process_hard_clip"
            "LINKER:-exported_symbol,_portable_dsp_c_process_tanh_saturation"
            "LINKER:-exported_symbol,_portable_dsp_c_delay_create"
            "LINKER:-exported_symbol,_portable_dsp_c_delay_process"
            "LINKER:-exported_symbol,_portable_dsp_c_delay_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_delay_destroy"
            "LINKER:-exported_symbol,_portable_dsp_c_low_pass_create"
            "LINKER:-exported_symbol,_portable_dsp_c_low_pass_process"
            "LINKER:-exported_symbol,_portable_dsp_c_low_pass_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_low_pass_destroy"
            "LINKER:-exported_symbol,_portable_dsp_c_biquad_create"
            "LINKER:-exported_symbol,_portable_dsp_c_design_first_order_high_pass"
            "LINKER:-exported_symbol,_portable_dsp_c_design_peaking_eq"
            "LINKER:-exported_symbol,_portable_dsp_c_design_notch"
            "LINKER:-exported_symbol,_portable_dsp_c_design_band_pass"
            "LINKER:-exported_symbol,_portable_dsp_c_biquad_process"
            "LINKER:-exported_symbol,_portable_dsp_c_biquad_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_biquad_destroy"
            "LINKER:-exported_symbol,_portable_dsp_c_fir_create"
            "LINKER:-exported_symbol,_portable_dsp_c_fir_process"
            "LINKER:-exported_symbol,_portable_dsp_c_fir_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_fir_destroy"
            "LINKER:-exported_symbol,_portable_dsp_c_compressor_create"
            "LINKER:-exported_symbol,_portable_dsp_c_compressor_process"
            "LINKER:-exported_symbol,_portable_dsp_c_compressor_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_compressor_destroy"
            "LINKER:-exported_symbol,_portable_dsp_c_sample_peak_limiter_create"
            "LINKER:-exported_symbol,_portable_dsp_c_sample_peak_limiter_process"
            "LINKER:-exported_symbol,_portable_dsp_c_sample_peak_limiter_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_sample_peak_limiter_destroy"
            "LINKER:-exported_symbol,_portable_dsp_c_sample_peak_limiter_create_lookahead"
            "LINKER:-exported_symbol,_portable_dsp_c_sample_peak_limiter_latency_frames"
            "LINKER:-exported_symbol,_portable_dsp_c_sample_peak_limiter_drain"
            "LINKER:-exported_symbol,_portable_dsp_c_sine_voice_create"
            "LINKER:-exported_symbol,_portable_dsp_c_sine_voice_render"
            "LINKER:-exported_symbol,_portable_dsp_c_sine_voice_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_sine_voice_destroy"
            "LINKER:-exported_symbol,_portable_dsp_c_sine_voice_pool_create"
            "LINKER:-exported_symbol,_portable_dsp_c_sine_voice_pool_render"
            "LINKER:-exported_symbol,_portable_dsp_c_sine_voice_pool_reset"
            "LINKER:-exported_symbol,_portable_dsp_c_sine_voice_pool_destroy"
        )
    elseif(CMAKE_SYSTEM_NAME STREQUAL "Linux")
        target_link_options(portable_dsp_c PRIVATE "LINKER:--exclude-libs,ALL")
    endif()
    install(TARGETS portable_dsp_c EXPORT PortableDSPTargets
        RUNTIME DESTINATION "${CMAKE_INSTALL_BINDIR}"
        LIBRARY DESTINATION "${CMAKE_INSTALL_LIBDIR}"
        ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}"
    )
    install(FILES include/portable_dsp/c_api.h DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}/portable_dsp")
    set(portable_dsp_pc_header "${CMAKE_CURRENT_SOURCE_DIR}/include/portable_dsp/c_api.h")
    set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${portable_dsp_pc_header}")
    file(STRINGS "${portable_dsp_pc_header}" portable_dsp_c_abi
        REGEX "^#define PORTABLE_DSP_C_ABI_VERSION UINT32_C\\([0-9]+\\)$")
    string(REGEX REPLACE "^.*UINT32_C\\(([0-9]+)\\)$" "\\1"
        portable_dsp_c_abi "${portable_dsp_c_abi}")
    if(portable_dsp_c_abi STREQUAL "")
        message(FATAL_ERROR "Could not read the Portable DSP C ABI version for pkg-config.")
    endif()
    set(portable_dsp_pc_dir "${CMAKE_INSTALL_LIBDIR}/pkgconfig")
    if(IS_ABSOLUTE "${CMAKE_INSTALL_LIBDIR}")
        set(portable_dsp_pc_prefix "${CMAKE_INSTALL_PREFIX}")
        set(portable_dsp_pc_libdir "${CMAKE_INSTALL_LIBDIR}")
    else()
        file(RELATIVE_PATH portable_dsp_pc_parent
            "${CMAKE_INSTALL_PREFIX}/${portable_dsp_pc_dir}" "${CMAKE_INSTALL_PREFIX}")
        set(portable_dsp_pc_prefix "\${pcfiledir}/${portable_dsp_pc_parent}")
        set(portable_dsp_pc_libdir "\${prefix}/${CMAKE_INSTALL_LIBDIR}")
    endif()
    set(portable_dsp_pc_includedir "${CMAKE_INSTALL_INCLUDEDIR}")
    if(NOT IS_ABSOLUTE "${portable_dsp_pc_includedir}")
        set(portable_dsp_pc_includedir "\${prefix}/${portable_dsp_pc_includedir}")
    endif()
    configure_file(cmake/portable-dsp-c.pc.in portable-dsp-c.pc @ONLY)
    install(FILES "${CMAKE_CURRENT_BINARY_DIR}/portable-dsp-c.pc" DESTINATION "${portable_dsp_pc_dir}")
endif()

option(PORTABLE_DSP_BUILD_TESTS "Build Portable DSP tests" OFF)
if(PORTABLE_DSP_BUILD_TESTS)
    enable_testing()
    add_executable(portable_dsp_tests tests/gain.cpp)
    target_link_libraries(portable_dsp_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_gain COMMAND portable_dsp_tests)
    add_executable(portable_dsp_delay_tests tests/delay.cpp)
    target_link_libraries(portable_dsp_delay_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_delay COMMAND portable_dsp_delay_tests)
    add_executable(portable_dsp_timeline_tests tests/gain_timeline.cpp)
    target_link_libraries(portable_dsp_timeline_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_gain_timeline COMMAND portable_dsp_timeline_tests)
    add_executable(portable_dsp_planar_tests tests/planar.cpp)
    target_link_libraries(portable_dsp_planar_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_planar COMMAND portable_dsp_planar_tests)
    add_executable(portable_dsp_low_pass_tests tests/one_pole_low_pass.cpp)
    target_link_libraries(portable_dsp_low_pass_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_low_pass COMMAND portable_dsp_low_pass_tests)
    add_executable(portable_dsp_biquad_tests tests/biquad.cpp)
    target_link_libraries(portable_dsp_biquad_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_biquad COMMAND portable_dsp_biquad_tests)
    add_executable(portable_dsp_fir_tests tests/fir.cpp)
    target_link_libraries(portable_dsp_fir_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_fir COMMAND portable_dsp_fir_tests)
    add_executable(portable_dsp_compressor_tests tests/compressor.cpp)
    target_link_libraries(portable_dsp_compressor_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_compressor COMMAND portable_dsp_compressor_tests)
    add_executable(portable_dsp_sample_peak_limiter_tests tests/sample_peak_limiter.cpp)
    target_link_libraries(portable_dsp_sample_peak_limiter_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_sample_peak_limiter COMMAND portable_dsp_sample_peak_limiter_tests)
    add_executable(portable_dsp_sine_voice_tests tests/sine_voice.cpp)
    target_link_libraries(portable_dsp_sine_voice_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_sine_voice COMMAND portable_dsp_sine_voice_tests)
    add_executable(portable_dsp_sine_voice_pool_tests tests/sine_voice_pool.cpp)
    target_link_libraries(portable_dsp_sine_voice_pool_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_sine_voice_pool COMMAND portable_dsp_sine_voice_pool_tests)
    add_executable(portable_dsp_hard_clip_tests tests/hard_clip.cpp)
    target_link_libraries(portable_dsp_hard_clip_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_hard_clip COMMAND portable_dsp_hard_clip_tests)
    add_executable(portable_dsp_tanh_saturator_tests tests/tanh_saturator.cpp)
    target_link_libraries(portable_dsp_tanh_saturator_tests PRIVATE PortableDSP::portable_dsp)
    add_test(NAME portable_dsp_tanh_saturator COMMAND portable_dsp_tanh_saturator_tests)
    if(PORTABLE_DSP_BUILD_C_API)
        add_subdirectory(examples/c-api)
    endif()
endif()

install(TARGETS portable_dsp EXPORT PortableDSPTargets ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}")
install(DIRECTORY include/ DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}" PATTERN "c_api.h" EXCLUDE)
set(portable_dsp_config_dir "${CMAKE_INSTALL_LIBDIR}/cmake/PortableDSP")
configure_package_config_file(cmake/PortableDSPConfig.cmake.in "${CMAKE_CURRENT_BINARY_DIR}/PortableDSPConfig.cmake"
    INSTALL_DESTINATION "${portable_dsp_config_dir}")
install(EXPORT PortableDSPTargets NAMESPACE PortableDSP:: DESTINATION "${portable_dsp_config_dir}")
install(FILES "${CMAKE_CURRENT_BINARY_DIR}/PortableDSPConfig.cmake" DESTINATION "${portable_dsp_config_dir}")
install(FILES LICENSE DESTINATION "${CMAKE_INSTALL_DATADIR}/portable-dsp")
