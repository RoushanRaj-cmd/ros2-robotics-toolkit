FROM ros:humble-ros-base

WORKDIR /ros2_ws

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-pip \
    python3-colcon-common-extensions \
    ros-humble-cv-bridge \
    ros-humble-usb-cam \
    ros-humble-behaviortree-cpp \
    cmake \
    g++ \
    && rm -rf /var/lib/apt/lists/*

COPY packages/ros2_vision_bridge ./src/ros2_vision_bridge
COPY packages/ros2_turtlebot_nav ./src/ros2_turtlebot_nav
COPY packages/bt_task_planner ./bt_task_planner
COPY packages/kinematics_core ./kinematics_core

RUN /bin/bash -c "source /opt/ros/humble/setup.bash && colcon build && \
    cmake -S /ros2_ws/bt_task_planner -B /ros2_ws/bt_task_planner/build && \
    cmake --build /ros2_ws/bt_task_planner/build"

CMD ["/bin/bash"]
