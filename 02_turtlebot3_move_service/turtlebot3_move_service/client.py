import sys

import rclpy
from example_interfaces.srv import AddTwoInts
from rclpy.node import Node


class MoveRobotClient(Node):
    def __init__(self):
        super().__init__('move_robot_client')
        self.cli = self.create_client(AddTwoInts, 'move_robot')

    def send_request(self, seconds):
        req = AddTwoInts.Request()
        req.a = seconds
        req.b = 0
        future = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)


def main(args=None):
    rclpy.init(args=args)
    node = MoveRobotClient()
    node.send_request(int(sys.argv[1]))


if __name__ == '__main__':
    main()
