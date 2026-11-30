cmake_minimum_required(VERSION 3.20)
project(ostf_cpp LANGUAGES CXX)

option(OSTF_CPP_BUILD_PACKAGE_READER "Build the JSON and Deflate package reader" OFF)
option(OSTF_CPP_BUILD_READ_ONLY_EXAMPLE "Build the read-only project and recording examples" OFF)

add_library(ostf_cpp_zip STATIC
    src/ostfp_stored_zip.cpp
    src/ostfp_unicode15.cpp
)
add_library(ostf::zip ALIAS ostf_cpp_zip)
target_compile_features(ostf_cpp_zip PUBLIC cxx_std_17)
target_include_directories(ostf_cpp_zip PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")

if(OSTF_CPP_BUILD_PACKAGE_READER OR OSTF_CPP_BUILD_READ_ONLY_EXAMPLE)
    if(WIN32)
        set(ostf_identity_source src/byte_identity_win.cpp)
        set(ostf_identity_library bcrypt)
    else()
        find_package(OpenSSL 3 REQUIRED COMPONENTS Crypto)
        set(ostf_identity_source src/byte_identity_openssl.cpp)
        set(ostf_identity_library OpenSSL::Crypto)
    endif()
    find_package(ZLIB REQUIRED)
    find_path(OSTF_CPP_JSONCONS_INCLUDE_DIR NAMES jsoncons/json.hpp REQUIRED)

    add_library(ostf_cpp_package STATIC
        ${ostf_identity_source}
        src/ostfp_deflate_zlib.cpp
        src/ostfp_manifest_json.cpp
        src/ostfp_manifest_members.cpp
        src/ostfp_member_identity.cpp
        src/ostfp_read_only.cpp
    )
    add_library(ostf::package ALIAS ostf_cpp_package)
    target_include_directories(ostf_cpp_package SYSTEM PRIVATE "${OSTF_CPP_JSONCONS_INCLUDE_DIR}")
    target_link_libraries(ostf_cpp_package PUBLIC ostf::zip PRIVATE ZLIB::ZLIB ${ostf_identity_library})
endif()

if(OSTF_CPP_BUILD_READ_ONLY_EXAMPLE)
    add_executable(selection_frames ../../examples/sdk/selection_frames.cpp)
    target_link_libraries(selection_frames PRIVATE ostf::package)

    add_executable(check_recording ../../examples/sdk/check_recording.cpp)
    target_include_directories(check_recording SYSTEM PRIVATE "${OSTF_CPP_JSONCONS_INCLUDE_DIR}")
    target_link_libraries(check_recording PRIVATE ostf::package)
    add_executable(inspect_ostfp_read_only ../../examples/sdk/inspect_ostfp_read_only.cpp)
    target_include_directories(inspect_ostfp_read_only SYSTEM PRIVATE "${OSTF_CPP_JSONCONS_INCLUDE_DIR}")
    target_link_libraries(inspect_ostfp_read_only PRIVATE ostf::package)
endif()
