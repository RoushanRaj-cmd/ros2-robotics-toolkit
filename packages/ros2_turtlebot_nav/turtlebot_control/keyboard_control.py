"""Non-blocking terminal keyboard teleoperation node publishing /cmd_vel Twist messages."""

import select
import sys
import termios
import tty

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


class KeyboardControlNode(Node):
    """Maps WASD keys to linear/angular velocities and Q to stop without blocking rclpy.spin."""

    def __init__(self):
        super().__init__("keyboard_control_node")
        self.publisher_ = self.create_publisher(Twist, "/cmd_vel", 10)
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.move_cmd = Twist()
        self.settings = termios.tcgetattr(sys.stdin)

    def get_key(self) -> str:
        tty.setraw(sys.stdin.fileno())
        try:
            ready, _, _ = select.select([sys.stdin], [], [], 0.0)
            return sys.stdin.read(1) if ready else ""
        finally:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.settings)

    def timer_callback(self):
        key = self.get_key()
        if not key:
            return
        if key == "w":
            self.move_cmd.linear.x = 0.2
            self.move_cmd.angular.z = 0.0
        elif key == "s":
            self.move_cmd.linear.x = -0.2
            self.move_cmd.angular.z = 0.0
        elif key == "a":
            self.move_cmd.linear.x = 0.0
            self.move_cmd.angular.z = 0.2
        elif key == "d":
            self.move_cmd.linear.x = 0.0
            self.move_cmd.angular.z = -0.2
        else:
            self.move_cmd.linear.x = 0.0
            self.move_cmd.angular.z = 0.0

        self.publisher_.publish(self.move_cmd)


def main(args=None):
    rclpy.init(args=args)
    node = KeyboardControlNode()
    try:
        rclpy.spin(node)
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, node.settings)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
