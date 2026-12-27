# SPDX-License-Identifier: MIT
cmake_minimum_required(VERSION 3.20)
project(ostf_singing LANGUAGES CXX)
include(GNUInstallDirs)
add_library(ostf_singing INTERFACE)
add_library(ostf::singing ALIAS ostf_singing)
set_target_properties(ostf_singing PROPERTIES EXPORT_NAME singing)
target_compile_features(ostf_singing INTERFACE cxx_std_17)
target_include_directories(ostf_singing INTERFACE
    "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>"
    "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>")
install(TARGETS ostf_singing EXPORT ostf_singing_targets)
install(EXPORT ostf_singing_targets FILE ostf_singingConfig.cmake
    NAMESPACE ostf:: DESTINATION "${CMAKE_INSTALL_LIBDIR}/cmake/ostf_singing")
install(DIRECTORY include/ DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}")
install(DIRECTORY example/ DESTINATION "${CMAKE_INSTALL_DATADIR}/ostf_singing/example")
file(READ "${CMAKE_CURRENT_SOURCE_DIR}/README.md" manual)
file(RELATIVE_PATH headers "${CMAKE_INSTALL_FULL_DATADIR}/ostf_singing" "${CMAKE_INSTALL_FULL_INCLUDEDIR}")
string(REPLACE "](include/" "](${headers}/" manual "${manual}")
file(WRITE "${CMAKE_CURRENT_BINARY_DIR}/README.md" "${manual}")
install(FILES LICENSE "${CMAKE_CURRENT_BINARY_DIR}/README.md" FEATURES.tsv DESTINATION "${CMAKE_INSTALL_DATADIR}/ostf_singing")
