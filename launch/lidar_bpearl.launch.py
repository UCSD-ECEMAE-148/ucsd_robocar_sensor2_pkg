import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    sensor_pkg = 'rslidar_sdk'
    sensor_params = 'livox_ros2_params.yaml'
    node_name = 'rslidar_sdk_node'

    ld = LaunchDescription()
    
    sensor_node = Node(
        package=sensor_pkg,
        node_namespace=sensor_pkg,
        node_executable=node_name,
        output='screen',
        )

    ld.add_action(sensor_node)
    return ld
