    import os
    from ament_index_python.packages import get_package_share_directory
    from launch import LaunchDescription
    from launch_ros.actions import Node

    def generate_launch_description():
        # Get the path to your URDF file
        urdf_file_name = 'SR1.urdf' 
        urdf_path = os.path.join(
            get_package_share_directory('my_robot_description'),
            'urdf',
            urdf_file_name
        )

        # Read the URDF file content
        with open(urdf_path, 'r') as infp:
            robot_desc = infp.read()

        # Define the path to your RViz configuration file (ensure you have one, or RViz will start empty)
        rviz_config_dir = os.path.join(
            get_package_share_directory('my_robot_description'),
            'rviz',
            'urdf.rviz'
        )

        return LaunchDescription([
            Node(
                package='robot_state_publisher',
                executable='robot_state_publisher',
                name='robot_state_publisher',
                output='screen',
                parameters=[{'robot_description': robot_desc}]
            ),
            Node(
                package='rviz2',
                executable='rviz2',
                name='rviz2',
                output='screen',
                arguments=['-d', rviz_config_dir]
            )
        ])
