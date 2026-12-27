# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(singing_consumer LANGUAGES CXX)
find_package(ostf_singing CONFIG REQUIRED)
add_executable(singing_consumer main.cpp)
target_link_libraries(singing_consumer PRIVATE ostf::singing)
enable_testing()
add_test(NAME voice COMMAND singing_consumer)
