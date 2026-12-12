# ROS 2 Robotics Toolkit

[![CI](https://github.com/RoushanRaj-cmd/ros2-robotics-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/RoushanRaj-cmd/ros2-robotics-toolkit/actions/workflows/ci.yml)
[![ROS 2 Humble](https://img.shields.io/badge/ROS_2-Humble-22314E?logo=ros&logoColor=white)](https://docs.ros.org/en/humble/)
[![C++17](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus&logoColor=white)](https://isocpp.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Modular robotics monorepo uniting four decoupled autonomy subsystems: a ROS 2 real-time camera conversion bridge with runtime service switching, TurtleBot reactive navigation controllers, a C++17 `BehaviorTree.CPP` task planner, and a verified orientation/4-DOF forward kinematics library.

Every package is **independently runnable** — you do not need to build or launch the entire workspace to use a single component.

---

## Workspace Architecture

```mermaid
flowchart TB
    subgraph P1["1. ros2_vision_bridge (ROS 2 Python)"]
        CAM["Camera Topic<br/>/image_raw"] --> IMG["ImageConversionNode<br/>OpenCV Color / Gray"]
        SRV["SetBool Service<br/>Toggle Mode"] --> IMG
        IMG --> IMGOUT["Output Topic<br/>/converted_image"]
    end

    subgraph P2["2. ros2_turtlebot_nav (ROS 2 Python)"]
        SCAN["LiDAR /scan"] --> OBS["ObstacleAvoidanceNode"]
        ODOM["Odometry /odom"] --> GOAL["MoveToGoalNode"]
        KEY["Keyboard / ConstVel"] --> VEL["Velocity Command<br/>/cmd_vel (Twist)"]
        OBS --> VEL
        GOAL --> VEL
    end

    subgraph P3["3. bt_task_planner (C++17 / CMake)"]
        XML["tree.xml"] --> BT["BehaviorTree.CPP<br/>Door -> Fridge -> Apple"]
    end

    subgraph P4["4. kinematics_core (Pure Python)"]
        ROT["RotationConverter<br/>Euler <-> Quaternion"]
        FK["4-DOF Arm FK<br/>Z-X-Z-X Transforms"]
    end
```

---

## Packages & Individual Documentation

Each package has its own dedicated README detailing its internal math, ROS graph, topics/services, and execution flow:

| Package | Runtime Dependencies | Requires ROS 2? | Documentation |
|---|---|---|---|
| **Vision Bridge** (`packages/ros2_vision_bridge`) | ROS 2 Humble, `rclpy`, `cv_bridge`, OpenCV, optional `usb_cam` | Yes | [Read Package README](packages/ros2_vision_bridge/README.md) |
| **TurtleBot Nav** (`packages/ros2_turtlebot_nav`) | ROS 2 Humble, `rclpy`, `geometry_msgs`, `sensor_msgs`, `nav_msgs` | Yes | [Read Package README](packages/ros2_turtlebot_nav/README.md) |
| **Task Planner** (`packages/bt_task_planner`) | C++17 compiler, CMake, `BehaviorTree.CPP` | **No** | [Read Package README](packages/bt_task_planner/README.md) |
| **Kinematics Core** (`packages/kinematics_core`) | Python 3.10+, NumPy (optional Matplotlib for 3D plots) | **No** | [Read Package README](packages/kinematics_core/README.md) |

---

## Selective Execution Matrix (Don't Want to Run Everything?)

Because the four packages share zero hard cross-dependencies, choose the exact subset that fits your machine or simulator:

### Scenario 1 — Only Kinematics & Orientation Math (Zero ROS 2 / Zero C++)
Run directly on Linux, macOS, or Windows with just Python + NumPy:
```bash
pip install numpy pytest
PYTHONPATH=packages/kinematics_core/src python packages/kinematics_core/src/kinematics_core/forward_kinematics.py
PYTHONPATH=packages/kinematics_core/src pytest -v
```

### Scenario 2 — Only the C++17 Behavior Tree Planner (Zero ROS 2)
Build and execute `bt_task_planner` standalone using CMake:
```bash
sudo apt-get install -y libbehaviortree-cpp-dev cmake g++
cd packages/bt_task_planner
cmake -B build && cmake --build build
./build/robot_apple_task
```

### Scenario 3 — Only `ros2_vision_bridge` (With or Without a Physical Webcam)
Build only the vision bridge package with `colcon`:
```bash
mkdir -p ~/ros2_ws/src && cp -r packages/ros2_vision_bridge ~/ros2_ws/src/
cd ~/ros2_ws && colcon build --packages-select ros2_image_conversion
source install/setup.bash
```
- **With a physical USB webcam (`usb_cam` installed):**
  ```bash
  ros2 launch ros2_image_conversion image_conversion_launch.py camera_device:=/dev/video0
  ```
- **Without a physical webcam (using a rosbag, Gazebo camera, or custom publisher):**
  Skip the launch file and start only the conversion node remapped to your existing topic:
  ```bash
  ros2 run ros2_image_conversion image_conversion_node \
    --ros-args -p input_image_topic:=/camera/image_raw -p output_image_topic:=/camera/processed
  ```

### Scenario 4 — Only `ros2_turtlebot_nav` (Gazebo Sim or Physical Differential-Drive Robot)
Build only `turtlebot_control` and run whichever controller node you need:
```bash
mkdir -p ~/ros2_ws/src && cp -r packages/ros2_turtlebot_nav ~/ros2_ws/src/
cd ~/ros2_ws && colcon build --packages-select turtlebot_control
source install/setup.bash

# Pick any single node depending on your test:
ros2 run turtlebot_control constant_velocity    # Open-loop forward drive
ros2 run turtlebot_control keyboard_control     # WASD terminal teleop
ros2 run turtlebot_control move_to_goal         # Closed-loop /odom goal stop
ros2 run turtlebot_control obstacle_avoidance   # Reactive /scan avoidance
```

### Scenario 5 — Combined ROS 2 Stack (`ros2_vision_bridge` + `ros2_turtlebot_nav`)
When running a simulated robot in Gazebo with both a camera and LiDAR, build both packages together in one workspace (or via the provided ROS 2 Humble Docker image):
```bash
docker build -t ros2-robotics-toolkit .
docker run --rm -it --network host ros2-robotics-toolkit
# Inside container:
source /ros2_ws/install/setup.bash
ros2 run ros2_image_conversion image_conversion_node --ros-args -p input_image_topic:=/camera/image_raw &
ros2 run turtlebot_control obstacle_avoidance
```

---

## Testing & Linting

```bash
pip install pytest ruff numpy
ruff check packages/kinematics_core tests
pytest -v
```
