#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class RobotInfo2Node(Node):

    def __init__(self):
        super().__init__('robot_info2_node')

        self.subscription = self.create_subscription(
            String,
            '/keyboard_control',
            self.keyboard_callback,
            10
        )

        self.get_logger().info(
            'robot_info2_node started, listening on /keyboard_control'
        )

    def keyboard_callback(self, msg):
        self.get_logger().info(
            'Command received from ROS1: "{}"'.format(msg.data)
        )


def main(args=None):

    rclpy.init(args=args)

    node = RobotInfo2Node()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()