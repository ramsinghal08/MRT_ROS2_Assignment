from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rover_status',
            executable='publisher_node',
            name='status_publisher',
            output='screen'
        ),
        Node(
            package='rover_status',
            executable='subscriber_node',
            name='status_subscriber',
            output='screen'
        )
    ])
