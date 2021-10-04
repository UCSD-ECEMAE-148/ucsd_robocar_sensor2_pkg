import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, GroupAction
from launch.substitutions import LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import ThisLaunchFileDir
from launch_ros.actions import Node
from launch_ros.actions import PushRosNamespace

def generate_launch_description():
    sensor_pkg = 'ucsd_robocar_sensor_pkg'
    some_package = 'rplidar_ros'
    some_node = 'rplidar_composition'    
    sensor_params = 'rp_lidar.yaml'


def generate_launch_description():
    config = os.path.join(
        get_package_share_directory(sensor_pkg),
        'config',
        sensor_params
        )

     sensor_node=Node(
            node_executable=some_node,
            package=some_package,
            output='screen',
            parameters=[config],
        )
    ld.add_action(sensor_node)
    return ld

