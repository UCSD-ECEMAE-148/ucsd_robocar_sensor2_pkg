import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    sensor_pkg = 'livox_ros2_driver'
    sensor_params = 'livox_ros2_params.yaml'
    node_name = 'livox_ros2_driver_node'

    ld = LaunchDescription()
    config = os.path.join(
        get_package_share_directory(sensor_pkg),
        'config',
        rp_ros2_params)

    sensor_node = Node(
        package=sensor_pkg,
        executable=node_name,
        output='screen',
        parameters=[config]
        )

    ld.add_action(sensor_node)
    return ld
