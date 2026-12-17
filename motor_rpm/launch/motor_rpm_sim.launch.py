from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    return LaunchDescription([
        Node(
            package='motor_rpm',
            executable='motor_rpm_sim',
            name='motor_rpm_simulator',
            output='screen'
            )    
    ])