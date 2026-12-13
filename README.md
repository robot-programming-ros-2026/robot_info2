# robot_info2 (ROS 2 Foxy) - listener bridged from ROS 1

ROS 2 package for the Robot Programming final assignment.

It contains `robot_info2_node`, a ROS 2 node that receives the keyboard movement commands
(`RIGHT`, `LEFT`, `UP`, `DOWN`) that `control_node` (ROS 1, package `robot_info`) publishes on the
topic `/keyboard_control` (`std_msgs/String`). The messages cross from ROS 1 to ROS 2 through `ros1_bridge`.

## Team

- Luis Ros (`ByRussX`)
- Leandro Bernal (`leannnbm`)
- Nicolás Hernández (`nicohsaurbier`)

GitHub organization: <https://github.com/robot-programming-ros-2026>

## Environment

- Ubuntu 20.04
- ROS 1 Noetic
- ROS 2 Foxy
- Python 3

## Dependencies

```bash
sudo apt update
sudo apt install python3-colcon-common-extensions ros-foxy-ros1-bridge
```

The ROS 1 side (`robot_info`, `robotinfo_msgs`) is described in the README of the `robot_info` repository.

## Build

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone -b ROS https://github.com/robot-programming-ros-2026/robot_info2.git
cd ~/ros2_ws
source /opt/ros/foxy/setup.bash
colcon build --packages-select robot_info2
source install/setup.bash
```

## Run: ROS 1 -> bridge -> ROS 2

Use one new terminal per step, in this order. `roscore` must be running before the bridge, and the
listener (or the bag recorder) must be active before the arrow keys are pressed.

```bash
# T1 - ROS 1 master (ROS 1 only)
source /opt/ros/noetic/setup.bash
roscore
```

```bash
# T2 - the bridge (the ONLY terminal with ROS 1 and ROS 2 sourced; ROS 1 first)
source /opt/ros/noetic/setup.bash
source /opt/ros/foxy/setup.bash
ros2 run ros1_bridge dynamic_bridge
```

```bash
# T3 - ROS 2 listener (ROS 2 only)
source /opt/ros/foxy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run robot_info2 robot_info2_node
```

```bash
# T4 - record the rosbag (ROS 2 only); stop it with Ctrl+C
source /opt/ros/foxy/setup.bash
cd ~/ros2_ws/src/robot_info2
ros2 bag record -o robot_info2.bag /keyboard_control
```

```bash
# T5 - the ROS 1 game (ROS 1 only)
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash
roslaunch robot_info robot_info.launch
```

Click the **Control** window and move with the arrow keys. The bridge prints
`created 1to2 bridge for topic '/keyboard_control' ...` and the listener (T3) prints
`Command received from ROS1: "LEFT"` for every command.

## Node

| Node | Subscribes to | Type | Behaviour |
|------|---------------|------|-----------|
| `robot_info2_node` | `/keyboard_control` | `std_msgs/String` | Logs every command received through the bridge. |

## ROS bag

The final ROS 2 bag was recorded from `/keyboard_control` during the integrated ROS 1 + ROS 2 test.
In ROS 2 a bag is a folder, stored here as:

`robot_info2.bag/` (`robot_info2.bag_0.db3` + `metadata.yaml`)

```bash
cd ~/ros2_ws/src/robot_info2
ros2 bag info robot_info2.bag      # topic /keyboard_control, type std_msgs/msg/String, message count > 0
ros2 bag play robot_info2.bag      # with the listener running, it prints the recorded commands again
```
