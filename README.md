# ROS 2 Robotics Toolkit

[![CI](https://github.com/RoushanRaj-cmd/ros2-robotics-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/RoushanRaj-cmd/ros2-robotics-toolkit/actions/workflows/ci.yml)
[![ROS 2 Humble](https://img.shields.io/badge/ROS_2-Humble-22314E?logo=ros&logoColor=white)](https://docs.ros.org/en/humble/)
[![C++17](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus&logoColor=white)](https://isocpp.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Modular robotics workspace consolidating four core autonomy subsystems: a ROS 2 real-time vision bridge with runtime mode switching, TurtleBot reactive navigation controllers, a C++17 `BehaviorTree.CPP` task planner, and a verified orientation/4-DOF forward kinematics library.

## System Overview

```mermaid
flowchart TB
    subgraph Perception["packages/ros2_vision_bridge"]
        CAM["usb_cam (/image_raw)"] --> IMG["ImageConversionNode\nRuntime Color <-> Grayscale Service"]
        IMG --> OUT["/converted_image"]
    end

    subgraph Navigation["packages/ros2_turtlebot_nav"]
        SCAN["/scan (LaserScan)"] --> OBS["ObstacleAvoidanceNode"]
        ODOM["/odom (Odometry)"] --> GOAL["MoveToGoalNode"]
        OBS --> CMD["/cmd_vel (Twist)"]
        GOAL --> CMD
    end

    subgraph Planning["packages/bt_task_planner (C++17)"]
        XML["tree.xml"] --> BT["BehaviorTree.CPP Engine\nDoor Handling · Fridge Search · Retrieval"]
    end

    subgraph Kinematics["packages/kinematics_core (Python)"]
        ROT["RotationConverter\nZYX Euler <-> Quaternion + Gimbal Lock"]
        FK["4-DOF Forward Kinematics\nZ-X-Z-X Homogeneous Transforms"]
    end
```

## Packages

| Package | Stack | Capabilities |
|---|---|---|
| [`packages/ros2_vision_bridge`](packages/ros2_vision_bridge) | ROS 2 (`rclpy`, `cv_bridge`, `std_srvs`) | Subscribes to camera topics, converts RGB ↔ Grayscale via OpenCV, exposes a runtime toggle service, and ships a parameterized launch file (`usb_cam` referenced as a ROS dependency rather than vendored). |
| [`packages/ros2_turtlebot_nav`](packages/ros2_turtlebot_nav) | ROS 2 (`rclpy`, `geometry_msgs`, `sensor_msgs`, `nav_msgs`) | Four differential-drive nodes: constant velocity, keyboard teleop, odometry-driven goal reaching, and LiDAR obstacle avoidance. |
| [`packages/bt_task_planner`](packages/bt_task_planner) | C++17, CMake, `BehaviorTree.CPP` | Reactive behavior tree (`tree.xml` + custom node actions) modeling room entry, door state checks, fridge search, and object retrieval. |
| [`packages/kinematics_core`](packages/kinematics_core) | Python, NumPy | ZYX Euler ↔ Quaternion converter with gimbal-lock handling, SO(3) rotation matrices, and 4-DOF perpendicular revolute arm forward kinematics. |

## Quickstart

### Kinematics & Unit Tests (No ROS Required)

```bash
pip install numpy pytest ruff
pytest -v
```

### ROS 2 Workspace via Docker (Humble)

```bash
docker build -t ros2-robotics-toolkit .
docker run --rm -it ros2-robotics-toolkit

# Inside container:
source /ros2_ws/install/setup.bash
ros2 launch ros2_image_conversion image_conversion_launch.py
```

### Build BehaviorTree.CPP Planner (C++17)

```bash
cd packages/bt_task_planner
cmake -B build && cmake --build build
./build/robot_apple_task
```
