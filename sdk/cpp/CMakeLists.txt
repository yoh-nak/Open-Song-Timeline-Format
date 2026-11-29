cmake_minimum_required(VERSION 3.20)
project(ostf_cpp LANGUAGES CXX)

option(OSTF_CPP_BUILD_PACKAGE_READER "Build the Windows JSON and Deflate package reader" OFF)
option(OSTF_CPP_BUILD_READ_ONLY_EXAMPLE "Build the standalone read-only OSTFP host example" OFF)

add_library(ostf_cpp_zip STATIC
    src/ostfp_stored_zip.cpp
    src/ostfp_unicode15.cpp
)
add_library(ostf::zip ALIAS ostf_cpp_zip)
target_compile_features(ostf_cpp_zip PUBLIC cxx_std_17)
target_include_directories(ostf_cpp_zip PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")

if(OSTF_CPP_BUILD_PACKAGE_READER OR OSTF_CPP_BUILD_READ_ONLY_EXAMPLE)
    if(NOT WIN32)
        message(FATAL_ERROR "The C++ package reader currently requires the Windows CNG SHA-256 backend.")
    endif()
    find_package(ZLIB REQUIRED)
    find_path(OSTF_CPP_JSONCONS_INCLUDE_DIR NAMES jsoncons/json.hpp REQUIRED)

    add_library(ostf_cpp_package STATIC
        src/byte_identity_win.cpp
        src/ostfp_deflate_zlib.cpp
        src/ostfp_manifest_json.cpp
        src/ostfp_manifest_members.cpp
        src/ostfp_member_identity.cpp
        src/ostfp_read_only.cpp
    )
    add_library(ostf::package ALIAS ostf_cpp_package)
    target_include_directories(ostf_cpp_package SYSTEM PRIVATE "${OSTF_CPP_JSONCONS_INCLUDE_DIR}")
    target_link_libraries(ostf_cpp_package PUBLIC ostf::zip PRIVATE ZLIB::ZLIB bcrypt)
endif()

if(OSTF_CPP_BUILD_READ_ONLY_EXAMPLE)
    add_executable(inspect_ostfp_read_only ../../examples/sdk/inspect_ostfp_read_only.cpp)
    target_include_directories(inspect_ostfp_read_only SYSTEM PRIVATE "${OSTF_CPP_JSONCONS_INCLUDE_DIR}")
    target_link_libraries(inspect_ostfp_read_only PRIVATE ostf::package)
endif()
