import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class MyNode(Node):

    def __init__(self):
        super().__init__('my_first_node')

        self.counter = 0

        # Create a publisher
        self.publisher = self.create_publisher(
            String,
            'rover_status',
            10
        )

        # Publish every 1 second
        self.timer = self.create_timer(
            1.0,
            self.timer_callback
        )

        self.get_logger().info('Rover status publisher started!')

    def timer_callback(self):
        msg = String()
        self.counter += 1

        msg.data = f'Rover status message: {self.counter}'

        self.publisher.publish(msg)

        self.get_logger().info(f'Published: {msg.data}')


def main(args=None):
    rclpy.init(args=args)

    node = MyNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()