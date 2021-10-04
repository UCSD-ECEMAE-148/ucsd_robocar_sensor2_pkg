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
    some_package = 'sick_scan2'
    some_launch = 'sick_tim_5xx.launch.py'

def generate_launch_description():
    ld = LaunchDescription()
    config = os.path.join(
        get_package_share_directory('ucsd_robocar_sensor_pkg'),
        'config',
        'sick_tim_5xx.yaml'
        )

    node=Node(
        package='sick_scan2',
        node_executable='sick_generic_caller',
        output='screen',
        parameters = [config]
    )
    ld.add_action(node)
    return ld
