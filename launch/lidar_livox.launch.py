import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    sensor_pkg = 'ucsd_robocar_sensor_pkg'
    livox_launch = 'livox.launch.py'
    rp_launch = 'rp.launch.py'
    bpearl_launch = 'bpearl.launch.py'

    ld = LaunchDescription()
    launch.actions.DeclareLaunchArgument(
            'test',
            default_value='different_default_value',
            description='test arg that overlaps arg in included file',
            ),
        LogInfo(msg=[
            'Including launch file located at: ', 
            ThisLaunchFileDir(), 
            livox_launch]),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([ThisLaunchFileDir(), 
            livox_launch]),
            launch_arguments={'node_name': 'bar'}.items(),
        )
    return ld
