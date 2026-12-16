# UR5e Physical AI — for Students

## 1. 강의 주제

로봇팔 구조와 ROS2 통신 기초

UR5e 6축 로봇팔을 활용하여 Python으로 ROS2 Publisher와 Subscriber를 구현하고 Topic 통신 및 관절값에 따른 자세 변화를 학습합니다.

## 2. 학생용 교재

[Notion 학생용 교재](https://careful-cord-c39.notion.site/01_Student-63717ebbc25583a796128150695006a7)

## 3. 실습 환경

- Ubuntu 22.04
- ROS2 Humble
- Python 3
- UR5e
- RViz2

## 4. 필수 패키지 설치

```bash
sudo apt update

sudo apt install -y \
  ros-humble-ur-description \
  ros-humble-robot-state-publisher \
  ros-humble-rviz2 \
  ros-humble-xacro \
  ros-humble-rclpy \
  ros-humble-sensor-msgs \
  ros-humble-launch-ros \
  git
```

## 5. 실습 코드 다운로드

```bash
cd ~

git clone -b main --single-branch \
https://github.com/PHYSICAL-AI-VICTOR/ur5e_physical_ai_public.git \
ur5e_student
```

## 6. ROS2 환경 설정

모든 터미널에서 다음 명령어를 실행합니다.

```bash
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=88
cd ~/ur5e_student
```

## 7. 실습 파일

| 파일명 | 역할 |
|---|---|
| ur5e_view.launch.py | UR5e 모델 및 RViz2 실행 |
| joint_publisher.py | 관절 상태 데이터 발행 |
| joint_subscriber.py | 관절 상태 데이터 수신 및 출력 |

학생용 교재를 참고하여 TODO 1~6을 완성합니다.

## 8. 실행 방법

**Terminal 1 — UR5e 모델 실행**

```bash
ros2 launch ur5e_view.launch.py
```

**Terminal 2 — Publisher 실행**

```bash
python3 joint_publisher.py
```

**Terminal 3 — Subscriber 실행**

```bash
python3 joint_subscriber.py
```

**Terminal 4 — Topic 확인**

```bash
ros2 topic info /joint_states
ros2 topic echo /joint_states --once
ros2 topic hz /joint_states
```

## 9. 로봇 모델 출처

- [Universal Robots UR5e](https://www.universal-robots.com/products/ur5e/)
- [Universal Robots ROS2 Description](https://github.com/UniversalRobots/Universal_Robots_ROS2_Description/tree/humble)

공식 ur_description 패키지에서 제공하는 모델을 사용합니다.

## Copyright

Copyright © 2026 이충현 PHYSICAL-AI-VICTOR.

본인이 작성한 코드는 교육 및 평가 목적으로 제공하며, 무단 상업적 이용 및 재배포를 금지합니다.