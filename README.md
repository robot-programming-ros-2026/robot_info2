# robot_info2

ROS 2 package for the Robot Programming final assignment.

This package contains a ROS 2 node that receives keyboard movement commands
from the ROS 1 topic `/keyboard_control` through `ros1_bridge`.

## Team

- Luis Ros (`ByRussX`)
- Leandro Bernal (`leannnbm`)
- Nicolás Hernández (`nicohsaurbier`)

GitHub organization:

`robot-programming-ros-2026`

## Environment

- Ubuntu 20.04
- ROS 1 Noetic
- ROS 2 Foxy
- Python 3

## Dependencies

Install the required ROS 2 tools and bridge:

```bash
sudo apt update
sudo apt install python3-colcon-common-extensions ros-foxy-ros1-bridge

## ROS bag

The final ROS 2 bag was recorded from `/keyboard_control` during the integrated ROS 1 and ROS 2 test.

The recorded bag is stored in:

`robot_info2.bag/`
