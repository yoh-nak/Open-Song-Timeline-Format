cmake_minimum_required(VERSION 3.20)
project(ostf_cpp_consumer LANGUAGES CXX)

set(OSTF_CPP_BUILD_PACKAGE_READER ON)
add_subdirectory(../.. ostf-sdk)

add_executable(ostf_cpp_consumer smoke.cpp)
target_link_libraries(ostf_cpp_consumer PRIVATE ostf::package)
