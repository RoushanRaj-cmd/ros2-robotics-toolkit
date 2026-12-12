cmake_minimum_required(VERSION 3.10)
project(robot_apple_task LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(behaviortree_cpp REQUIRED)

add_executable(robot_apple_task main.cpp)

if(TARGET BT::behaviortree_cpp)
    target_link_libraries(robot_apple_task PRIVATE BT::behaviortree_cpp)
elseif(TARGET behaviortree_cpp::behaviortree_cpp)
    target_link_libraries(robot_apple_task PRIVATE behaviortree_cpp::behaviortree_cpp)
else()
    target_link_libraries(robot_apple_task PRIVATE behaviortree_cpp)
endif()
