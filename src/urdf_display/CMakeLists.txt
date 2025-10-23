cmake_minimum_required(VERSION 3.5)
project(urdf_display)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(robot_state_publisher REQUIRED)
find_package(rviz2 REQUIRED)

install(DIRECTORY launch urdf
  DESTINATION share/${PROJECT_NAME}/
)

ament_package()
