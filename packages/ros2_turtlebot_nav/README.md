# `ros2_turtlebot_nav` (`turtlebot_control`)

Collection of four modular ROS 2 Python motion-control nodes for differential-drive mobile robots (tested against TurtleBot3 in Gazebo), progressing from open-loop velocity commands to closed-loop odometry and reactive LiDAR obstacle avoidance.

## Control Nodes Overview

```mermaid
flowchart TB
    CV["constant_velocity<br/>Fixed 0.2 m/s Timer"] --> CMD["/cmd_vel<br/>geometry_msgs/Twist"]
    KB["keyboard_control<br/>Raw Terminal WASD"] --> CMD
    ODOM["/odom<br/>nav_msgs/Odometry"] --> MTG["move_to_goal<br/>Euclidean Distance Stop"] --> CMD
    SCAN["/scan<br/>sensor_msgs/LaserScan"] --> OBS["obstacle_avoidance<br/>Reactive Range Check"] --> CMD
```

## Process Behind Each Node

| Executable | Subscribes | Publishes | Control Logic |
|---|---|---|---|
| `constant_velocity` | — | `/cmd_vel` (10 Hz) | Publishes a steady `linear.x = 0.2 m/s` `Twist` message on a `0.1 s` timer to verify motor/simulator bring-up. |
| `keyboard_control` | `stdin` (raw tty) | `/cmd_vel` (10 Hz) | Reads non-blocking single keystrokes via `termios`/`tty` (`w`/`s` linear `±0.2 m/s`, `a`/`d` angular `±0.2 rad/s`, `q` emergency stop) and restores terminal attributes cleanly. |
| `move_to_goal` | `/odom` | `/cmd_vel` (10 Hz) | Computes radial displacement $\sqrt{x^2 + y^2}$ from origin in `odom_callback`; drives forward until `current_distance >= goal_distance` (`1.0 m`), then commands zero velocity. |
| `obstacle_avoidance` | `/scan` | `/cmd_vel` | Evaluates forward LiDAR beam distances; cruises forward when clear and pivots angularly whenever an obstacle breaches the safety clearance threshold. |

## Running Standalone

```bash
colcon build --packages-select turtlebot_control
source install/setup.bash

# Example: run obstacle avoidance against a Gazebo TurtleBot3 world
ros2 run turtlebot_control obstacle_avoidance

# Inspect outgoing velocity commands
ros2 topic echo /cmd_vel
```

> *Note: Only one node should publish to `/cmd_vel` at a time unless you add a `twist_mux` priority multiplexer.*
