import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Hearer1Node(Node):

    def __init__(self):
        super().__init__('hearer1_660610828')

        self.create_subscription(
            String,
            '/gossip_660610828',
            self.callback,
            10
        )

    def callback(self, msg):
        self.get_logger().info("SUB1 get /gossip_660610828")


def main(args=None):
    rclpy.init(args=args)
    node = Hearer1Node()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

