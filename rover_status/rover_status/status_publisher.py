import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray, String
import random

class RoverStatusPublisher(Node):
    def __init__(self):
        super().__init__('rover_status_publisher')
        
        self.data_pub = self.create_publisher(Float32MultiArray, 'rover_sensors', 10)
        self.health_pub = self.create_publisher(String, 'rover_health', 10)
        self.timer = self.create_timer(1.0, self.publish_status)

    def publish_status(self):
        battery_level = random.uniform(0.0, 100.0)
        temperature = random.uniform(-20.0, 80.0)

        data_msg = Float32MultiArray()
        data_msg.data = [battery_level, temperature]
        self.data_pub.publish(data_msg)

        health_msg = String()
        
        if battery_level < 10.0:
            health_msg.data = "Critical"
        elif battery_level < 20.0:
            health_msg.data = "Warning"
        else:
            health_msg.data = "Healthy"
        self.health_pub.publish(health_msg)
        self.get_logger().info(
            f'Bat: {battery_level}%, Temp: {temperature}C, Status: {health_msg.data}'
        )

def main(args=None):
    rclpy.init(args=args)
    node = RoverStatusPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
