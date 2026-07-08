import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray



class VSATeleoperationMobileNode(Node):
    def __init__(self):
        super().__init__('vsa_teleoperation_mobile_node')

        self.from_app_msg_sub = self.create_subscription(Float64MultiArray, '/from_mobile', self.from_app_msg_callback, 10)
        self.to_app_msg_pub = self.create_publisher(Float64MultiArray, '/to_mobile', 10)

        self.teleoperation_pub = self.create_publisher(Float64MultiArray, '/teleoperation', 10)

        self.to_app_timer = self.create_timer(5, self.to_app_timer_callback)


    def from_app_msg_callback(self, msg):
        enable_teleop: float = msg.data[0]
        thruster: float = msg.data[1]
        yaw_rudders: float = msg.data[2]
        pitch_rudders: float = 0.0
        
        teleop_msg_list: list = [
            enable_teleop,
            thruster,
            yaw_rudders,
            pitch_rudders
        ]

        teleop_msg: Float64MultiArray = Float64MultiArray()
        teleop_msg.data = teleop_msg_list

        self.teleoperation_pub.publish(teleop_msg)

    def to_app_timer_callback(self):
        output_msg_list: list = [
            1.0,
            270.0,
            1.0,
            3.0,
            10.0
        ]

        output_msg: Float64MultiArray = Float64MultiArray()
        output_msg.data = output_msg_list

        self.to_app_msg_pub.publish(output_msg)


def main(args=None):
    rclpy.init(args=args)
    node = VSATeleoperationMobileNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("Ctrl+C detectado. Encerrando com segurança...")
        node.stop_all()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
