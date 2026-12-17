# ROS 2 Motor RPM Simulator

A ROS 2 Python package that simulates a generic motor by subscribing to velocity commands (`/cmd_vel`), converting linear velocity into RPM, simulating motor response using a first-order response model, and publishing target and actual RPM telemetry.

## 1. Project Overview

This project demonstrates a basic motor control simulation and ROS 2 communication bridge.

The simulator:

- Subscribes to velocity commands through `/cmd_vel`.
- Converts linear velocity into target motor RPM.
- Limits the requested RPM to a maximum of 100 RPM.
- Simulates motor response using a first-order response model.
- Publishes target and actual RPM on separate ROS 2 topics.
- Implements a command timeout to bring the motor target RPM to zero when commands stop arriving.

**Scope:** This implementation uses a single generic motor to demonstrate velocity-to-RPM conversion, motor response simulation, and ROS 2 telemetry communication. The motor is represented using a simplified mathematical model.

## 2. System Architecture

```text
             /cmd_vel
                 |
                 v
        Motor RPM Simulator
                 |
          Velocity to RPM
             Conversion
                 |
           RPM Limiting
                 |
          Target RPM
                 |
        First-Order Motor
          Response Model
                 |
          Actual RPM
                 |
        +--------+--------+
        |                 |
        v                 v
 /motor_rpm/target  /motor_rpm/actual
```

## 3. Technologies Used

- Ubuntu 22.04
- ROS 2 Humble
- Python 3
- rclpy
- geometry_msgs
- std_msgs

## 4. Motor Model

### Velocity to RPM Conversion

The linear velocity is converted into rotational RPM using:

```text
RPM = (v / (2 × π × r)) × 60
```

Where:

- `v` = commanded linear velocity (m/s)
- `r` = assumed effective drive radius (m)

The effective drive radius used in this simulation is 0.05 m.

### RPM Limiting

The motor is configured with a maximum RPM of 100.

Requested RPM values exceeding this limit are saturated to the allowed range.

### First-Order Motor Response

The actual motor RPM follows the target RPM using a discrete first-order response model.

```text
RPM_actual(t + Δt) = RPM_actual(t) + α × (RPM_target − RPM_actual(t))
```

Where:

```text
α = Δt / (τ + Δt)
```

Parameters:

- Update frequency: 20 Hz
- Time constant (τ): 0.5 seconds
- Time step (Δt): 0.05 seconds

### Command Timeout

If no velocity command is received for 0.5 seconds, the target RPM is set to zero.

The actual RPM gradually decreases towards zero through the first-order response model.

## 5. ROS 2 Topics

| Topic | Message Type | Direction | Description |
|---|---|---|---|
| `/cmd_vel` | `geometry_msgs/msg/Twist` | Subscriber | Receives velocity commands |
| `/motor_rpm/target` | `std_msgs/msg/Float32` | Publisher | Publishes target RPM |
| `/motor_rpm/actual` | `std_msgs/msg/Float32` | Publisher | Publishes simulated actual RPM |

The simulator uses the `linear.x` field of the Twist message.

## 6. Package Structure

```text
motor_rpm/
├── launch/
│   └── motor_rpm_sim.launch.py
├── motor_rpm/
│   ├── __init__.py
│   └── motor_rpm_sim.py
├── resource/
│   └── motor_rpm
├── package.xml
├── setup.py
└── setup.cfg
```

## 7. Installation and Build

Create a ROS 2 workspace if you do not already have one.

```bash
mkdir -p ~/ros2_motor/src
cd ~/ros2_motor/src
```

Place the `motor_rpm` package inside the `src` directory.

Source ROS 2 Humble:

```bash
source /opt/ros/humble/setup.bash
```

Build the package:

```bash
cd ~/ros2_motor
colcon build --packages-select motor_rpm
```

Source the workspace:

```bash
source install/setup.bash
```

## 8. Running the Node

Launch the motor RPM simulator:

```bash
ros2 launch motor_rpm motor_rpm_sim.launch.py
```

## 9. Testing

Open another terminal and source the workspace:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_motor/install/setup.bash
```

### Publish a Velocity Command

Example: 0.3 m/s

```bash
ros2 topic pub -r 10 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.3}}"
```

### Monitor Target RPM

```bash
ros2 topic echo /motor_rpm/target
```

### Monitor Actual RPM

```bash
ros2 topic echo /motor_rpm/actual
```

### Inspect Available Topics

```bash
ros2 topic list
```
