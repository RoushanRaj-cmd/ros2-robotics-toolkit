from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # Declare launch arguments
    camera_device_arg = DeclareLaunchArgument(
        'camera_device',
        default_value='/dev/video0',
        description='Camera device path'
    )
    
    camera_topic_arg = DeclareLaunchArgument(
        'camera_topic',
        default_value='/image_raw',
        description='Topic name for camera output'
    )
    
    output_topic_arg = DeclareLaunchArgument(
        'output_topic',
        default_value='/converted_image',
        description='Topic name for converted image output'
    )
    
    camera_device = LaunchConfiguration('camera_device')
    camera_topic = LaunchConfiguration('camera_topic')
    output_topic = LaunchConfiguration('output_topic')
    
    # USB Camera Node with topic remapping
    usb_cam_node = Node(
        package='usb_cam',
        executable='usb_cam_node_exe',
        name='usb_cam',
        output='screen',
        parameters=[{
            'video_device': camera_device
        }],
        remappings=[
            ('/image_raw', camera_topic)  # Remap default topic to custom topic
        ]
    )
    
    # Image Conversion Node
    image_conversion_node = Node(
        package='ros2_image_conversion',
        executable='image_conversion_node',
        name='image_conversion',
        output='screen',
        parameters=[{
            'input_image_topic': camera_topic,
            'output_image_topic': output_topic
        }]
    )
    
    return LaunchDescription([
        camera_device_arg,
        camera_topic_arg,
        output_topic_arg,
        usb_cam_node,
        image_conversion_node
    ])
