import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    sensor_pkg = 'ucsd_robo_car_aws_deepracer'
    ld = LaunchDescription()
    config = os.path.join(
        get_package_share_directory(sensor_pkg),
        'config',
        'deepracer_config.yaml')

    lane_detection_node = Node(
        package=sensor_pkg,
        executable='lane_detection_node',
        parameters=[config])

    lane_guidance_node = Node(
        package=sensor_pkg,
        executable='lane_guidance_node',
        parameters=[config])

    ld.add_action(lane_detection_node)
    ld.add_action(lane_guidance_node)
    return ld
