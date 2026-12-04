# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(PortableDSP LANGUAGES CXX)

include(GNUInstallDirs)

add_library(portable_dsp STATIC src/gain.cpp src/delay.cpp src/gain_timeline.cpp)
add_library(PortableDSP::portable_dsp ALIAS portable_dsp)
target_compile_features(portable_dsp PUBLIC cxx_std_17)
target_include_directories(portable_dsp PUBLIC
    "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>"
    "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>"
)
set_target_properties(portable_dsp PROPERTIES POSITION_INDEPENDENT_CODE ON)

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
endif()

install(TARGETS portable_dsp EXPORT PortableDSPTargets ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}")
install(DIRECTORY include/ DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}")
install(EXPORT PortableDSPTargets NAMESPACE PortableDSP:: FILE PortableDSPConfig.cmake
    DESTINATION "${CMAKE_INSTALL_LIBDIR}/cmake/PortableDSP")
install(FILES LICENSE DESTINATION "${CMAKE_INSTALL_DATADIR}/portable-dsp")
