import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math
import numpy as np
from rclpy.qos import qos_profile_sensor_data


class LidarSubscriber(Node):
    def __init__(self):
        super().__init__('lidar_subscriber')

        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            qos_profile_sensor_data
        )

        self.get_logger().info('Lidar Subscriber Started')

    def scan_callback(self, msg: LaserScan):


        angle_min = msg.angle_min
        angle_max = msg.angle_max
        range_min = msg.range_min
        range_max = msg.range_max
        angle_inc = msg.angle_increment


        center_angle = 0.0
        window = math.radians(5)

        valid_ranges = []

        for i, r in enumerate(msg.ranges):
            angle = angle_min + i * angle_inc
            if abs(angle - center_angle) <= window:
                if range_min < r < range_max:
                    valid_ranges.append(r)

        if valid_ranges:
            avg_distance = np.mean(valid_ranges)
            self.get_logger().info(
                f'average distance at 0 deg : {avg_distance:.2f} m'
            )
        else:
            self.get_logger().warn(
                'average distance at 0 deg : no valid data'
            )

        self.get_logger().info(
            f'angle minimum : {math.degrees(angle_min):.2f} deg'
        )
        self.get_logger().info(
            f'angle maximum : {math.degrees(angle_max):.2f} deg'
        )
        self.get_logger().info(
            f'range minimum : {range_min:.2f} m'
        )
        self.get_logger().info(
            f'range maximum : {range_max:.2f} m'
        )


def main():
    rclpy.init()
    node = LidarSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

