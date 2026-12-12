# `bt_task_planner` (`robot_apple_task`)

Standalone C++17 reactive task planner built with **`BehaviorTree.CPP`** — requires **no ROS 2 runtime**. Models an autonomous domestic robot tasked with entering a room (opening a closed door if needed), locating and opening a refrigerator, picking an apple, and exiting cleanly.

## Behavior Tree Structure (`tree.xml`)

```mermaid
flowchart TB
    ROOT["MainTree<br/>Sequence"] --> R1["Approach Room Door"]
    ROOT --> DOOR["Door Subtree<br/>Fallback"]
    DOOR --> D1["Is Door Open?<br/>(Condition)"]
    DOOR --> D2["Open Room Door<br/>(Action)"]
    ROOT --> R2["Enter Room"]
    ROOT --> R3["Move to Fridge"]
    ROOT --> FRIDGE["Fridge Subtree<br/>Fallback"]
    FRIDGE --> F1["Is Fridge Open?<br/>(Condition)"]
    FRIDGE --> F2["Open Fridge Door<br/>(Action)"]
    ROOT --> R4["Pick Apple & Exit"]
```

## How the Reactive Tree Executes

- **Separation of Logic & Topology:** Task execution structure is declared declaratively in [`tree.xml`](tree.xml), while C++ action/condition leaf nodes live in [`robot_nodes.h`](robot_nodes.h) and are registered via `BT::BehaviorTreeFactory` in [`main.cpp`](main.cpp).
- **Fallback Pattern for Preconditions:** Both door entry and fridge access use a `Fallback` selector: if the condition (`IsDoorOpen` / `IsFridgeOpen`) returns `SUCCESS`, the opening action is skipped automatically; if it returns `FAILURE`, the fallback ticks the `OpenDoor` action before resuming the parent `Sequence`.
- **Zero-ROS Portability:** Compiles as a pure C++17 binary against `BehaviorTree.CPP`, making it trivial to test mission logic before binding leaf actions to ROS 2 Nav2 / MoveIt action clients.

## Build & Run Standalone

```bash
# Install BehaviorTree.CPP development headers (Ubuntu/Debian)
sudo apt-get update && sudo apt-get install -y libbehaviortree-cpp-dev cmake g++

cd packages/bt_task_planner
cmake -B build
cmake --build build
./build/robot_apple_task
```
