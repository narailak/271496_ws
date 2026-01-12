#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from rcl_interfaces.msg import Parameter, ParameterDescriptor


class WhisperNode(Node):

    def __init__(self):
        super().__init__('whisper_660610828')

        who_descriptor = ParameterDescriptor(description='name of speaker')
        speaking_descriptor = ParameterDescriptor(description='speaking type')
        spk_msg_descriptor = ParameterDescriptor(description='my word')

        self.declare_parameter('who', 'PUB', who_descriptor)
        self.declare_parameter('speaking', 'whisper', speaking_descriptor)
        self.declare_parameter('spk_msg', 'gossip_660610828', spk_msg_descriptor)
        self.publisher_ = self.create_publisher(
            String,
            '/gossip_660610828',    
            10
        )

        self.i = 0
        self.timer = self.create_timer(1.0, self.publish_message)

    def publish_message(self):
        who = self.get_parameter('who').get_parameter_value().string_value
        speaking = self.get_parameter('speaking').get_parameter_value().string_value
        spk_msg = self.get_parameter('spk_msg').get_parameter_value().string_value

        msg = String()
        msg.data = f"{spk_msg}: {self.i}"
        self.publisher_.publish(msg)

        # show in terminal
        self.get_logger().info(f"{who} {speaking} {spk_msg}")

        self.i += 2


def main(args=None):
    rclpy.init(args=args)
    node = WhisperNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

