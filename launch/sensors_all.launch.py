import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, LogInfo
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import ThisLaunchFileDir
from launch_ros.actions import Node


def generate_launch_description():
    some_package = 'counter_package'
    some_launch = 'counter_package_launch_file.launch.py'

    ld = LaunchDescription()
    counter_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory(some_package),
                some_launch)
        )
    )
    ld.add_action(counter_launch)
    return ld 
