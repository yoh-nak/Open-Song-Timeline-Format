# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(OSTFSeparation LANGUAGES CXX)
include(GNUInstallDirs)
include(CMakePackageConfigHelpers)

add_library(ostf_separation src/hpss.cpp src/separation.cpp src/pitch.cpp src/planar.cpp)
add_library(OSTFSeparation::ostf_separation ALIAS ostf_separation)
target_include_directories(ostf_separation PUBLIC
    "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>"
    "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>")
target_compile_features(ostf_separation PRIVATE cxx_std_17)
set_target_properties(ostf_separation PROPERTIES POSITION_INDEPENDENT_CODE ON
    WINDOWS_EXPORT_ALL_SYMBOLS ON)

set(ostf_separation_config_dir "${CMAKE_INSTALL_LIBDIR}/cmake/OSTFSeparation")
configure_package_config_file(
    cmake/OSTFSeparationConfig.cmake.in
    "${CMAKE_CURRENT_BINARY_DIR}/OSTFSeparationConfig.cmake"
    INSTALL_DESTINATION "${ostf_separation_config_dir}")
install(TARGETS ostf_separation EXPORT OSTFSeparationTargets
    RUNTIME DESTINATION "${CMAKE_INSTALL_BINDIR}"
    LIBRARY DESTINATION "${CMAKE_INSTALL_LIBDIR}"
    ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}")
install(FILES include/ostf_hpss.h include/ostf_separation.h DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}")
install(FILES LICENSE DESTINATION "${CMAKE_INSTALL_DATADIR}/licenses/OSTFSeparation")
install(EXPORT OSTFSeparationTargets NAMESPACE OSTFSeparation::
    DESTINATION "${ostf_separation_config_dir}")
install(FILES "${CMAKE_CURRENT_BINARY_DIR}/OSTFSeparationConfig.cmake"
    DESTINATION "${ostf_separation_config_dir}")

if(CMAKE_SOURCE_DIR STREQUAL PROJECT_SOURCE_DIR)
    enable_language(C)
    enable_testing()
    add_executable(hpss_test tests/hpss.c)
    target_link_libraries(hpss_test PRIVATE ostf_separation)
    if(UNIX)
        target_link_libraries(hpss_test PRIVATE m)
    endif()
    add_test(NAME hpss COMMAND hpss_test)
endif()
install(FILES FEATURES.tsv DESTINATION "${CMAKE_INSTALL_DATADIR}/source-separation")
