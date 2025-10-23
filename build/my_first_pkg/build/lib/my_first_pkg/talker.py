import rclpy
from rclpy.node import Node

class HelloParameter(Node):
    def __init__(self):
        super().__init__('hello_parameter_node')
        self.declare_parameter('greeting', 'Hello, Srivandhi!')
        self.timer = self.create_timer(2.0, self.timer_callback)

    def timer_callback(self):
        greeting = self.get_parameter('greeting').get_parameter_value().string_value
        self.get_logger().info(greeting)

def main(args=None):
    rclpy.init(args=args)
    node = HelloParameter()
    rclpy.spin(node)
    rclpy.shutdown()
