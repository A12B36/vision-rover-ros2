
import json
import urllib.request

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu


class PhyphoxPublisher(Node):

    def __init__(self):
        super().__init__('phyphox_imu_publisher')

        self.publisher = self.create_publisher(
            Imu,
            '/imu/data',
            10
        )

        self.url = 'http://172.27.2.52:8080/get?accX&accY&accZ'

        self.timer = self.create_timer(0.1, self.read_phyphox)

        self.get_logger().info('Phyphox IMU publisher started!')

    def read_phyphox(self):
        try:
            with urllib.request.urlopen(self.url, timeout=2) as response:
                data = json.loads(response.read().decode())

            ax = data['buffer']['accX']['buffer'][-1]
            ay = data['buffer']['accY']['buffer'][-1]
            az = data['buffer']['accZ']['buffer'][-1]

            msg = Imu()
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.header.frame_id = 'phone_imu'

            # Accelerometer values are already in m/s^2
            msg.linear_acceleration.x = float(ax)
            msg.linear_acceleration.y = float(ay)
            msg.linear_acceleration.z = float(az)

            # No gyroscope or orientation data in this experiment
            msg.orientation_covariance[0] = -1.0
            msg.angular_velocity_covariance[0] = -1.0

            self.publisher.publish(msg)

        except Exception as error:
            self.get_logger().warning(f'Phyphox read failed: {error}')


def main(args=None):
    rclpy.init(args=args)
    node = PhyphoxPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
