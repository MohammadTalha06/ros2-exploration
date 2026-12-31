import math

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
from turtlesim.msg import Pose


class DistancePublisher(Node):

    def __init__(self):
        super().__init__('distance_node')

        self.subscriber = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.calculate_distance,
            10
        )

        self.publisher = self.create_publisher(
            Float64,
            '/turtle1/distance_from_origin',
            10
        )

    def calculate_distance(self, msg):
        distance = math.sqrt(msg.x**2 + msg.y**2)
        output = Float64()
        output.data = distance
        self.publisher.publish(output)


def main():
    rclpy.init()
    node = DistancePublisher()
    rclpy.spin(node)


if __name__ == '__main__':
    main()
