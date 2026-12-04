# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(PortableDSPExample LANGUAGES CXX)

find_package(PortableDSP CONFIG REQUIRED)
add_executable(portable_dsp_example main.cpp)
target_link_libraries(portable_dsp_example PRIVATE PortableDSP::portable_dsp)

enable_testing()
add_test(NAME portable_dsp_standalone COMMAND portable_dsp_example)
