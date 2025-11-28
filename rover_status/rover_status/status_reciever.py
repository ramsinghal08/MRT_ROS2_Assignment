import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray, String

class RoverStatusSubscriber(Node):
    def __init__(self):
        super().__init__('subscriber')
        self.sensor_sub = self.create_subscription(Float32MultiArray, 'rover_sensors', self.sensor_callback, 10)
        self.health_sub = self.create_subscription(String,'rover_health', self.health_callback,10)
        
    def sensor_callback(self, msg):
        battery = msg.data[0]
        temp = msg.data[1]
        self.get_logger().info(
            f"Battery Level : {battery}%\n"
            f"Temperature   : {temp}°C")
        
    def health_callback(self, msg):
        status = msg.data
        self.get_logger().info(f"Health Status : {status}\n")

def main(args=None):
    rclpy.init(args=args)
    node = RoverStatusSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
