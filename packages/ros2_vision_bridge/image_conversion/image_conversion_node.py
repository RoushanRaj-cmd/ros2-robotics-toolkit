import cv2
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_srvs.srv import SetBool


class ImageConversionNode(Node):
    def __init__(self):
        super().__init__("image_conversion")
        self.declare_parameter("input_image_topic", "/image_raw")
        self.declare_parameter("output_image_topic", "/converted_image")
        self.input_topic = (
            self.get_parameter("input_image_topic").get_parameter_value().string_value
        )
        self.output_topic = (
            self.get_parameter("output_image_topic").get_parameter_value().string_value
        )
        self.mode_greyscale = True
        self.img_sub = self.create_subscription(Image, self.input_topic, self.on_image, 10)
        self.img_pub = self.create_publisher(Image, self.output_topic, 10)
        self.srv = self.create_service(SetBool, "set_conversion_mode", self.service_callback)
        self.bridge = CvBridge()

    def service_callback(self, request, response):
        self.mode_greyscale = request.data
        response.success = True
        response.message = "Mode set to greyscale" if self.mode_greyscale else "Mode set to color"
        self.get_logger().info(response.message)
        return response

    def on_image(self, msg):
        try:
            cv_img = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
            if self.mode_greyscale:
                out_img = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
                out_msg = self.bridge.cv2_to_imgmsg(out_img, encoding="mono8")
            else:
                out_msg = self.bridge.cv2_to_imgmsg(cv_img, encoding="bgr8")
            out_msg.header = msg.header
            self.img_pub.publish(out_msg)
        except Exception as e:
            self.get_logger().error(f"Image conversion failed: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = ImageConversionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
