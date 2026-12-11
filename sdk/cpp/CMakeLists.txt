cmake_minimum_required(VERSION 3.20)
project(ostf_cpp LANGUAGES CXX)

include(GNUInstallDirs)
include(CMakePackageConfigHelpers)

option(OSTF_CPP_BUILD_PACKAGE_READER "Build the JSON and Deflate package reader" OFF)
option(OSTF_CPP_BUILD_READ_ONLY_EXAMPLE "Build the read-only project and recording examples" OFF)
option(OSTF_CPP_BUILD_VST3_TEST_FIXTURES "Build the Windows VST3 parameter modules and probe" OFF)
option(OSTF_CPP_BUILD_VST3_PROFILE_FIXTURE "Build the Windows OSTF Tools Editing Profile fixture and probe" OFF)

add_library(ostf_cpp_zip STATIC
    src/ostfp_stored_zip.cpp
    src/ostfp_unicode15.cpp
)
add_library(ostf::zip ALIAS ostf_cpp_zip)
set_target_properties(ostf_cpp_zip PROPERTIES EXPORT_NAME zip)
target_compile_features(ostf_cpp_zip PUBLIC cxx_std_17)
target_include_directories(ostf_cpp_zip PUBLIC
    "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>"
    "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>"
)

set(ostf_cpp_config_dir "${CMAKE_INSTALL_LIBDIR}/cmake/ostf_cpp")
install(TARGETS ostf_cpp_zip EXPORT ostf_cpp_zip_targets ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}")
install(EXPORT ostf_cpp_zip_targets NAMESPACE ostf:: DESTINATION "${ostf_cpp_config_dir}")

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
    set_target_properties(ostf_cpp_package PROPERTIES EXPORT_NAME package)
    target_include_directories(ostf_cpp_package SYSTEM PRIVATE "${OSTF_CPP_JSONCONS_INCLUDE_DIR}")
    target_link_libraries(ostf_cpp_package PUBLIC ostf::zip PRIVATE ZLIB::ZLIB ${ostf_identity_library})
    install(TARGETS ostf_cpp_package EXPORT ostf_cpp_package_targets ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}")
    install(EXPORT ostf_cpp_package_targets NAMESPACE ostf:: DESTINATION "${ostf_cpp_config_dir}")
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

configure_package_config_file(cmake/ostf_cppConfig.cmake.in "${CMAKE_CURRENT_BINARY_DIR}/ostf_cppConfig.cmake"
    INSTALL_DESTINATION "${ostf_cpp_config_dir}")
install(FILES "${CMAKE_CURRENT_BINARY_DIR}/ostf_cppConfig.cmake" DESTINATION "${ostf_cpp_config_dir}")
install(DIRECTORY include/ DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}")
install(FILES ../../LICENSE-CODE UNICODE-LICENSE DESTINATION "${CMAKE_INSTALL_DATADIR}/ostf_cpp")

if(OSTF_CPP_BUILD_VST3_TEST_FIXTURES OR OSTF_CPP_BUILD_VST3_PROFILE_FIXTURE)
    if(NOT WIN32)
        message(FATAL_ERROR "The VST3 test probe requires Windows")
    endif()
    find_path(OSTF_CPP_VST3_SDK_ROOT NAMES pluginterfaces/vst/ivstcomponent.h REQUIRED)
    add_executable(ostf_vst3_fixture_probe tests/tools_vst3_loader_win.cpp)
    set(ostf_vst3_targets ostf_vst3_fixture_probe)
    if(OSTF_CPP_BUILD_VST3_TEST_FIXTURES)
        foreach(kind IN ITEMS gain switch choice sidechain)
            set(fixture "ostf_vst3_${kind}_fixture")
            add_library(${fixture} MODULE tests/tools_vst3_fixture.cpp)
            set_target_properties(${fixture} PROPERTIES PREFIX "" SUFFIX ".vst3")
            list(APPEND ostf_vst3_targets ${fixture})
        endforeach()
        target_compile_definitions(ostf_vst3_switch_fixture PRIVATE OSTF_VST3_SWITCH_FIXTURE)
        target_compile_definitions(ostf_vst3_choice_fixture PRIVATE OSTF_VST3_CHOICE_FIXTURE)
        target_compile_definitions(ostf_vst3_sidechain_fixture PRIVATE OSTF_VST3_SIDECHAIN_FIXTURE)
    endif()
    if(OSTF_CPP_BUILD_VST3_PROFILE_FIXTURE)
        find_path(OSTF_CPP_JSONCONS_INCLUDE_DIR NAMES jsoncons/json.hpp REQUIRED)
        add_library(ostf_vst3_profile_fixture MODULE tests/tools_vst3_fixture.cpp)
        set_target_properties(ostf_vst3_profile_fixture PROPERTIES PREFIX "" SUFFIX ".vst3")
        target_compile_definitions(ostf_vst3_profile_fixture PRIVATE OSTF_TOOLS_PROFILE_FIXTURE)
        target_include_directories(ostf_vst3_profile_fixture SYSTEM PRIVATE "${OSTF_CPP_JSONCONS_INCLUDE_DIR}")
        list(APPEND ostf_vst3_targets ostf_vst3_profile_fixture)
    endif()
    foreach(target IN LISTS ostf_vst3_targets)
        target_compile_features(${target} PRIVATE cxx_std_17)
        target_include_directories(${target} PRIVATE include)
        target_include_directories(${target} SYSTEM PRIVATE "${OSTF_CPP_VST3_SDK_ROOT}")
    endforeach()
    if(MINGW)
        target_link_options(ostf_vst3_fixture_probe PRIVATE -municode)
    endif()
endif()
