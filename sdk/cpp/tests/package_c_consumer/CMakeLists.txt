cmake_minimum_required(VERSION 3.20)
project(ostf_package_c_consumer LANGUAGES C)

find_package(ostf_cpp CONFIG REQUIRED COMPONENTS package_c)

add_executable(check_ostfp_package_c "../../../../examples/sdk/check_ostfp_package_c.c")
target_compile_features(check_ostfp_package_c PRIVATE c_std_99)
target_link_libraries(check_ostfp_package_c PRIVATE ostf::package_c)

if(WIN32)
    add_custom_command(TARGET check_ostfp_package_c POST_BUILD
        COMMAND ${CMAKE_COMMAND} -E copy_if_different
            "$<TARGET_FILE:ostf::package_c>" "$<TARGET_FILE_DIR:check_ostfp_package_c>"
        VERBATIM)
endif()
