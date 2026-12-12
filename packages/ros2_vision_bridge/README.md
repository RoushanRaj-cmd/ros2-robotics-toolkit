# `ros2_vision_bridge` (`ros2_image_conversion`)

Real-time ROS 2 image processing node that subscribes to a raw camera feed, converts frames between color (`bgr8`) and grayscale (`mono8`) using OpenCV + `cv_bridge`, republishes them with preserved message timestamps/frame headers, and exposes a runtime ROS 2 service to toggle conversion mode without restarting the node.

## Node Graph & Data Flow

```mermaid
flowchart TB
    CAM["Camera Publisher<br/>(usb_cam / Gazebo / Bag)"] -->|/image_raw| NODE["ImageConversionNode"]
    SVC["ROS 2 Service Call<br/>std_srvs/SetBool"] -->|Runtime Toggle| NODE
    NODE -->|mode = grayscale| GRAY["cv2.cvtColor BGR2GRAY<br/>encoding: mono8"]
    NODE -->|mode = color| PASS["Passthrough Frame<br/>encoding: bgr8"]
    GRAY --> PUB["Publisher<br/>/converted_image"]
    PASS --> PUB
```

## Internal Process

1. **Parameter Declaration:** Declares `input_image_topic` (default `/image_raw`) and `output_image_topic` (default `/converted_image`) at startup so topics can be remapped via launch files or `--ros-args`.
2. **Bridge Conversion:** On each incoming `sensor_msgs/Image`, `CvBridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')` decodes the ROS image buffer into an OpenCV NumPy matrix.
3. **Runtime Mode Switching:** A `std_srvs/SetBool` service callback flips the internal mode flag live — `True` enables grayscale conversion (`cv2.COLOR_BGR2GRAY` -> `mono8`), `False` passes through color (`bgr8`).
4. **Header Preservation:** Copies `out_msg.header = msg.header` before publishing so downstream SLAM, TF2, or rviz2 consumers keep exact frame IDs and hardware timestamps.

## Running Standalone

### Build Only This Package

```bash
colcon build --packages-select ros2_image_conversion
source install/setup.bash
```

### Launch With `usb_cam`

```bash
sudo apt-get install -y ros-humble-usb-cam ros-humble-cv-bridge
ros2 launch ros2_image_conversion image_conversion_launch.py \
  camera_device:=/dev/video0 \
  camera_topic:=/image_raw \
  output_topic:=/converted_image
```

### Run Node Only (No Physical Camera Needed)

```bash
ros2 run ros2_image_conversion image_conversion_node \
  --ros-args -p input_image_topic:=/camera/image_raw -p output_image_topic:=/converted_image
```

### Toggle Mode at Runtime

```bash
# Inspect active service name
ros2 service list

# Switch between grayscale (true) and color (false)
ros2 service call /set_conversion_mode std_srvs/srv/SetBool "{data: true}"
```
