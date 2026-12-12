# `bt_task_planner` (`robot_apple_task`)

Standalone C++17 reactive task planner built with **`BehaviorTree.CPP`** — requires **no ROS 2 runtime**. Models an autonomous domestic robot tasked with entering a room (opening a closed door if needed), locating and opening a refrigerator, picking an apple, and exiting cleanly.

## Behavior Tree Structure (`tree.xml`)

<p align="center">
  <img src="docs/architecture.svg" alt="bt_task_planner Architecture" width="100%" />
</p>

## How the Reactive Tree Executes

- **Separation of Logic & Topology:** Task execution structure is declared declaratively in [`tree.xml`](tree.xml), while C++ action/condition leaf nodes live in [`robot_nodes.h`](robot_nodes.h) and are registered via `BT::BehaviorTreeFactory` in [`main.cpp`](main.cpp).
- **Fallback Pattern for Preconditions:** Both door entry and fridge access use a `Fallback` selector paired with `<Inverter><IsDoorClosed door_type="room|fridge"/></Inverter>`: if the door is already open, the inverted condition returns `SUCCESS` and skips opening; if closed, the fallback ticks the open action before resuming the parent `Sequence`.
- **Zero-ROS Portability:** Compiles as a pure C++17 binary against `BehaviorTree.CPP`, making it trivial to test mission logic before binding leaf actions to ROS 2 Nav2 / MoveIt action clients.

## Build & Run Standalone

```bash
# Install BehaviorTree.CPP development headers (Ubuntu/Debian)
# Requires BehaviorTree.CPP v4 (via ROS 2 Humble apt package or built from source)
sudo apt-get update && sudo apt-get install -y ros-humble-behaviortree-cpp cmake g++
source /opt/ros/humble/setup.bash

cd packages/bt_task_planner
cmake -B build
cmake --build build
./build/robot_apple_task
```
