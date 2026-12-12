"""Reactive LiDAR obstacle avoidance node for differential-drive robots."""

import math

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class ObstacleAvoidanceNode(Node):
    """Drives forward when clear and pivots away when an obstacle enters the safety radius."""

    def __init__(self):
        super().__init__("obstacle_avoidance_node")
        self.declare_parameter("safety_distance", 0.5)
        self.declare_parameter("linear_speed", 0.2)
        self.declare_parameter("angular_speed", 0.5)

        self.safety_distance = float(self.get_parameter("safety_distance").value)
        self.linear_speed = float(self.get_parameter("linear_speed").value)
        self.angular_speed = float(self.get_parameter("angular_speed").value)

        self.publisher_ = self.create_publisher(Twist, "/cmd_vel", 10)
        self.subscription = self.create_subscription(LaserScan, "/scan", self.scan_callback, 10)
        self.move_cmd = Twist()

    def scan_callback(self, msg: LaserScan):
        valid_ranges = [
            r
            for r in msg.ranges
            if math.isfinite(r) and r >= max(msg.range_min, 0.01) and r <= msg.range_max
        ]
        min_distance = min(valid_ranges) if valid_ranges else float("inf")

        if min_distance < self.safety_distance:
            self.move_cmd.linear.x = 0.0
            self.move_cmd.angular.z = self.angular_speed
        else:
            self.move_cmd.linear.x = self.linear_speed
            self.move_cmd.angular.z = 0.0

        self.publisher_.publish(self.move_cmd)


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidanceNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
