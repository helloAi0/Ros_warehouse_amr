# 🏭 Warehouse Autonomous Mobile Robot (AMR)

[![ROS 2](https://img.shields.io/badge/ROS2-Jazzy-blue?logo=ros)](https://docs.ros.org/en/jazzy/)
[![Gazebo](https://img.shields.io/badge/Gazebo-Harmonic-orange)](https://gazebosim.org/)
[![License](https://img.shields.io/badge/License-Apache_2.0-green.svg)](LICENSE)
[![Build](https://img.shields.io/badge/build-passing-brightgreen)]()

A portfolio-grade **Autonomous Mobile Robot** simulation built with ROS 2 Jazzy and Gazebo Harmonic.
This project demonstrates a full navigation stack — from sensor fusion and SLAM to a **custom C++ A\* planner**
and full Nav2 integration with dynamic obstacle avoidance.

---

## ✨ Key Features

| Feature | Implementation |
|---|---|
| 🗺️ SLAM Mapping | `slam_toolbox` (online async mode) |
| 📍 Localization | `robot_localization` EKF fusing wheel odometry + IMU |
| 🧭 Custom Planning | Hand-written **A\* global planner** as a Nav2 C++ plugin |
| 🚧 Obstacle Avoidance | Nav2 DWB local planner with tuned inflation layers |
| 🌍 Simulation | Gazebo Harmonic warehouse environment with dynamic actors |
| 🔧 Sensor Suite | 2D LiDAR, IMU, differential drive encoder odometry |

---

## 📦 Package Structure

ros2_ws/src/
├── amr_description/        # Robot URDF, meshes, Gazebo worlds
│   ├── urdf/               # Xacro robot description
│   ├── meshes/             # Visual & collision geometry
│   ├── worlds/             # Gazebo .sdf world files
│   └── launch/             # Robot & Gazebo launch files
│
├── amr_nav/                # Navigation configuration
│   ├── config/
│   │   ├── nav2/           # Nav2 costmap & planner params
│   │   ├── slam/           # slam_toolbox params
│   │   └── localization/   # robot_localization EKF params
│   ├── maps/               # Saved SLAM maps
│   └── launch/             # Full navigation launch files
│
└── amr_custom_planner/     # Custom C++ A* Nav2 plugin
├── include/            # Header files
└── src/                # A* implementation
_____________________________________________________________________________________________________________________
### Prerequisites
- ROS 2 Jazzy
- Gazebo Harmonic
- WSL2 (Ubuntu 24.04) or native Ubuntu

### Installation

```bash
# 1. Clone the repository
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/YOUR_USERNAME/warehouse_amr.git .

# 2. Install dependencies
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y

# 3. Build
colcon build --symlink-install
source install/setup.bash
```

### Launch Simulation

```bash
# Terminal 1: Launch Gazebo + Robot
ros2 launch amr_description sim.launch.py

# Terminal 2: Launch SLAM
ros2 launch amr_nav slam.launch.py

# Terminal 3: Launch Navigation
ros2 launch amr_nav navigation.launch.py
```

---

## 🗺️ Architecture

┌─────────────────────────────────────────────────────┐
│                   Gazebo Harmonic                   │
│  ┌──────────┐  ┌─────────┐  ┌──────────────────┐  │
│  │  LiDAR   │  │   IMU   │  │  Diff Drive Ctrl │  │
│  └────┬─────┘  └────┬────┘  └────────┬─────────┘  │
└───────┼─────────────┼───────────────┼──────────────┘
│             │               │
▼             ▼               ▼
/scan topic   /imu/data      /odom topic
│             │               │
│      ┌──────┴───────┐       │
│      │robot_localiz-│◄──────┘
│      │ation (EKF)   │
│      └──────┬───────┘
│             │ /odometry/filtered
▼             ▼
┌────────────────────────┐
│      slam_toolbox      │──► /map
└────────────────────────┘
│
▼
┌────────────────────────┐
│        Nav2 Stack      │
│  ┌──────────────────┐  │
│  │ amr_custom_planner│  │  ◄── Phase 4
│  │   (A* Plugin)    │  │
│  └──────────────────┘  │
│  ┌──────────────────┐  │
│  │  DWB Controller  │  │
│  └──────────────────┘  │
└────────────┬───────────┘
│ /cmd_vel
▼
Robot Motion

---

## 📸 Screenshots

> *(Screenshots will be added as the project progresses)*

---

## 🔭 Roadmap

- [x] Phase 1: Repository & workspace setup
- [ ] Phase 2: URDF robot model & Gazebo warehouse
- [ ] Phase 3: SLAM with `slam_toolbox` & EKF localization
- [ ] Phase 4: Custom C++ A\* planner plugin
- [ ] Phase 5: Full Nav2 integration & dynamic obstacle avoidance

---

## 📄 License

Licensed under the [Apache 2.0 License](LICENSE).
