import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu


class ImuPublisher(Node):

    def __init__(self):
        super().__init__('imu_publisher')

        self.publisher = self.create_publisher(
            Imu,
            '/imu/data',
            10
        )

        self.timer = self.create_timer(0.1, self.publish_imu)

        self.get_logger().info('IMU Publisher Started!')

    def publish_imu(self):
        msg = Imu()

        msg.header.frame_id = 'imu_link'

        # Orientation
        msg.orientation.w = 1.0

        # Angular velocity
        msg.angular_velocity.x = 0.0
        msg.angular_velocity.y = 0.0
        msg.angular_velocity.z = 0.1

        # Linear acceleration
        msg.linear_acceleration.x = 0.0
        msg.linear_acceleration.y = 0.0
        msg.linear_acceleration.z = 9.81

        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = ImuPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()