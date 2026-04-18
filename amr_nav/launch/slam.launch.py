import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    # ----------------------------------------------------------------
    # Package paths
    # ----------------------------------------------------------------
    pkg_amr_nav = get_package_share_directory('amr_nav')

    # ----------------------------------------------------------------
    # Config file paths
    # ----------------------------------------------------------------
    ekf_config  = os.path.join(pkg_amr_nav, 'config', 'localization', 'ekf.yaml')
    slam_config = os.path.join(pkg_amr_nav, 'config', 'slam', 'slam_toolbox_params.yaml')

    # ----------------------------------------------------------------
    # Launch Arguments
    # ----------------------------------------------------------------
    use_sim_time_arg = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation clock'
    )
    use_sim_time = LaunchConfiguration('use_sim_time')

    # ----------------------------------------------------------------
    # 1. robot_localization EKF Node
    #    Fuses /odom + /imu/data → publishes /odometry/filtered
    #    Also broadcasts odom → base_footprint TF
    # ----------------------------------------------------------------
    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=[
            ekf_config,
            {'use_sim_time': use_sim_time}
        ],
        remappings=[
            # Remap EKF output to standard topic name
            ('/odometry/filtered', '/odometry/filtered'),
        ]
    )

    # ----------------------------------------------------------------
    # 2. slam_toolbox — Online Asynchronous SLAM
    #    Subscribes to /scan + /odometry/filtered (via TF)
    #    Publishes /map + map → odom TF correction
    # ----------------------------------------------------------------
    slam_node = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            slam_config,
            {'use_sim_time': use_sim_time}
        ],
    )

    return LaunchDescription([
        use_sim_time_arg,
        ekf_node,
        slam_node,
    ])