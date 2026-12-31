import time

import rclpy
from example_interfaces.srv import AddTwoInts
from geometry_msgs.msg import Twist
from rclpy.node import Node


class MoveRobotServer(Node):
    def __init__(self):
        super().__init__('move_robot_server')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.srv = self.create_service(AddTwoInts, 'move_robot', self.move_callback)

    def move_callback(self, request, response):
        seconds = request.a
        time.sleep(1)
        msg = Twist()
        msg.linear.x = 1.0
        self.publisher.publish(msg)
        time.sleep(seconds)
        msg.linear.x = 0.0
        self.publisher.publish(msg)
        response.sum = seconds
        return response


def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(MoveRobotServer())


if __name__ == '__main__':
    main()
