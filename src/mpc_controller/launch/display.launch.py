from ament_index_python.packages import get_package_share_directory
import os

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command

def generate_launch_description():

  urdf_path = "/opt/ros/humble/share/turtlebot3_description/urdf/turtlebot3_burger.urdf"
  
  robot_description = open(urdf_path).read()

  return LaunchDescription([
      Node(
          package="robot_state_publisher",
          executable="robot_state_publisher",
          parameters=[{"robot_description": robot_description}],
          output="screen"
      ),

      Node(
          package="joint_state_publisher_gui",
          executable="joint_state_publisher_gui",
          output="screen"
      ),

      Node(
          package="rviz2",
          executable="rviz2",
          output="screen"
      )
  ])