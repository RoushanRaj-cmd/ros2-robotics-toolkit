cmake_minimum_required(VERSION 3.16)
project(robot_apple_task)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find BehaviorTree.CPP package
find_package(behaviortree_cpp REQUIRED)

# Create executable
add_executable(${PROJECT_NAME} main.cpp)

# Link against BehaviorTree.CPP
target_link_libraries(${PROJECT_NAME} behaviortree_cpp)