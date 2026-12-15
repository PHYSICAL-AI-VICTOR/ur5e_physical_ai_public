from pathlib import Path

import xacro
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    ur_share = Path(
        get_package_share_directory('ur_description')
    )

    robot_description = xacro.process_file(
        str(ur_share / 'urdf' / 'ur.urdf.xacro'),
        mappings={
            'ur_type': 'ur5e',
            'name': 'ur',
            'tf_prefix': '',
            'safety_limits': 'true',
            'safety_pos_margin': '0.15',
            'safety_k_position': '20'
        }
    ).toxml()

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{
                'robot_description': ParameterValue(
                    robot_description,
                    value_type=str
                )
            }]
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=[
                '-d',
                str(ur_share / 'rviz' / 'view_robot.rviz')
            ]
        )
    ])
