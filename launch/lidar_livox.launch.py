import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    sensor_pkg = 'ucsd_robo_car_aws_deepracer'
    livox_ros2_params = 'livox_ros2_params.yaml'

    ld = LaunchDescription()
    config = os.path.join(
        get_package_share_directory(sensor_pkg),
        'config',
        livox_ros2_params)

    livox_driver = Node(
        package='livox_ros2_driver',
        executable='livox_ros2_driver_node',
        name='livox_lidar_publisher',
        output='screen',
        parameters=[config]
        )

    lane_guidance_node = Node(
        package=sensor_pkg,
        executable='lane_guidance_node',
        parameters=[config]
        )

    ld.add_action(livox_driver)
    return ld
