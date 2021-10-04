import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    sensor_pkg = 'sick_scan2'
    node_name = 'sick_generic_caller'

    ld = LaunchDescription()
    sensor_node =Node(
        package=sensor_pkg,
        node_executable=node_name,
        output='screen',
        parameters = [config]
    )
    
    ld.add_action(sensor_node )
    return ld
