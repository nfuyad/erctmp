from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_descroption():
    return LaunchDescription([
        Node(
            package='joy',
            executable= 'joy_node',
            name='joy_node',
            parameters=[{
                'deadzone': 0.05,
                'autorepeat_rate': 0.0
            }]
        )
    ])