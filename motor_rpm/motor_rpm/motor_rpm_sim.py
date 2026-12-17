import math

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
from std_msgs.msg import Float32

class MotorRPMSim(Node):

    def __init__(self):
        super().__init__('motor_rpm_sim')

        self.radius=0.05            #in meters
        self.time_constant=0.5      #seconds
        self.update_rate=20.0       #hertz
        self.dt=1.0/self.update_rate

        self.target_rpm=0.0
        self.actual_rpm=0.0

        self.last_cmd_time=self.get_clock().now()
        self.cmd_timeout=0.5

        self.subscription=self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10
        )

        self.target_publisher=self.create_publisher(
            Float32,
            '/motor_rpm/target',
            10
        )

        self.actual_publisher=self.create_publisher(
            Float32,
            '/motor_rpm/actual',
            10
        )

        self.timer=self.create_timer(
            self.dt,
            self.simulate_motor_response
        )
        
        self.get_logger().info(
            'Motor RPM Sim is starting...'
        )

    def cmd_vel_callback(self,msg):
        lv=msg.linear.x
        max_rpm=100 #max rpm for the simulated motor
        #check 1 rejecting nan and inf
        if not math.isfinite(lv):
            self.get_logger().warn('Invalid velocity ignored')
            return
        self.last_cmd_time=self.get_clock().now()
        rpm=(lv/(2.0*math.pi*self.radius))*60 #target RPM
        #check 2: limit rpm to motor
        self.target_rpm=max(-max_rpm, min(max_rpm,rpm))
        if abs(rpm)>max_rpm:
            self.get_logger().warn(f'The requested rpm {rpm:.2f} is limited to {self.target_rpm:.2f} RPM due to motor rating ...')
        self.get_logger().info(
            f'Received velocity: {lv:.2f} m/s | '
            f'converted rpm: {self.target_rpm:.2f}'
        )
    def simulate_motor_response (self):
        
        elapsed =(self.get_clock().now()-self.last_cmd_time).nanoseconds/1e9
        if elapsed > self.cmd_timeout:
            self.target_rpm=0.0
        alpha=self.dt/(self.time_constant + self.dt)
        self.actual_rpm+=alpha*(self.target_rpm-self.actual_rpm)
        # publishing the values
        # target RPM
        target_msg=Float32()
        target_msg.data=float(self.target_rpm)
        self.target_publisher.publish(target_msg)
        # actual RPM
        actual_msg=Float32()
        actual_msg.data=float(self.actual_rpm)
        self.actual_publisher.publish(actual_msg)
        self.get_logger().info(
            f'Target RPM:{self.target_rpm:.2f} | '
            f'Actual RPM:{self.actual_rpm:.2f}'
        )

def main(args=None):

    rclpy.init(args=args)

    node=MotorRPMSim()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__=='__main__':
    main()
