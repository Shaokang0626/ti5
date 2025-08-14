from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import Command, PathJoinSubstitution
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import Command, LaunchConfiguration
from launch.conditions import IfCondition
import os

from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # 路径配置
    moveit_config_pkg = FindPackageShare('T170_ARMS_moveit_config')
    robot_description = Command([
        'xacro ',
        PathJoinSubstitution([
            moveit_config_pkg, 'config', 'T170_ARMS.urdf.xacro'
        ]),

    ])
   

    # 启动项
    return LaunchDescription([
        # 启动 joint_state_publisher_gui
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen',
        ),

        # robot_state_publisher 广播 TF，并发布 /robot_description
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
            output='screen',
        ),
    ])

