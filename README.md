# UR5e Physical AI

로봇팔 구조와 ROS2 통신 기초

## Branch

- main: 학생용 실습 시작 코드
- solution: 강사용 정답 코드

코드잇 강의 평가를 위해 두 Branch를 모두 공개합니다.
실제 강의에서는 실습 종료 후 정답을 제공합니다.

## Environment

- Ubuntu 22.04
- ROS2 Humble
- Python 3
- UR5e / RViz2

## Installation

```bash
sudo apt update
sudo apt install -y ros-humble-ur-description \
    ros-humble-robot-state-publisher \
    ros-humble-rviz2 ros-humble-xacro \
    ros-humble-rclpy ros-humble-sensor-msgs \
    ros-humble-launch-ros git
```

## Clone

학생용:

```bash
git clone -b main --single-branch https://github.com/PHYSICAL-AI-VICTOR/ur5e_physical_ai_public.git ur5e_student
```

강사용:

```bash
git clone -b solution --single-branch https://github.com/PHYSICAL-AI-VICTOR/ur5e_physical_ai_public.git ur5e_solution
```

## Execution

모든 Terminal에서 다음 명령어를 실행합니다.

```bash
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=88
```

Clone한 디렉토리로 이동한 후 각각 실행합니다.

Terminal 1:

```bash
ros2 launch ur5e_view.launch.py
```

Terminal 2:

```bash
python3 joint_publisher.py
```

Terminal 3:

```bash
python3 joint_subscriber.py
```

학생용 코드는 TODO 구현 완료 후 정상 동작합니다.

## Robot Model

Universal Robots UR5e

https://github.com/UniversalRobots/Universal_Robots_ROS2_Description/tree/humble

공식 ur_description 패키지를 사용합니다.
외부 로봇 모델 파일은 직접 배포하지 않습니다.

## Copyright

Copyright (c) 2026 PHYSICAL-AI-VICTOR.

직접 작성한 코드는 교육 실습 및 강의 평가용으로 제공됩니다.
허가 없는 상업적 이용 및 재배포를 금지합니다.
