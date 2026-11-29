cmake_minimum_required(VERSION 3.20)
project(ostf_cpp_consumer LANGUAGES CXX)

set(OSTF_CPP_BUILD_PACKAGE_READER ON)
add_subdirectory(../.. ostf-sdk)

add_executable(ostf_cpp_consumer smoke.cpp)
target_link_libraries(ostf_cpp_consumer PRIVATE ostf::package)

set(OSTF_CPP_JUCE_SOURCE_DIR "" CACHE PATH "Optional path to a JUCE source tree for the stream test")
if(OSTF_CPP_JUCE_SOURCE_DIR)
    enable_language(C)
    set(JUCE_MODULES_ONLY ON)
    add_subdirectory("${OSTF_CPP_JUCE_SOURCE_DIR}" juce)
    find_package(ZLIB REQUIRED)

    add_executable(ostfp_juce_stream ../ostfp_juce_stream_win.cpp)
    target_compile_features(ostfp_juce_stream PRIVATE cxx_std_20)
    target_compile_definitions(ostfp_juce_stream PRIVATE JUCE_USE_CURL=0 JUCE_INCLUDE_ZLIB_CODE=0)
    target_link_libraries(ostfp_juce_stream PRIVATE ostf::package juce::juce_core ZLIB::ZLIB)
endif()
