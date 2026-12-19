# UR5e Physical AI — for Tutor

## 1. 강의 주제

로봇팔 구조와 ROS2 통신 기초

본 Repository의 solution Branch는 학생용 실습 문제에 대한 예시 풀이 코드를 제공합니다.

## 2. 강사용 교재

[Notion 강사용 교재 및 실습 해설](https://careful-cord-c39.notion.site/For-Tutor-48917ebbc2558306908f01eb925f9fec)

## 3. 실습 환경

- Ubuntu 24.04 LTS
- ROS2 Jazzy
- Python 3.12
- UR5e
- RViz2

## 4. 필수 패키지 설치

ROS2 Jazzy Desktop이 설치된 Ubuntu 24.04 LTS 환경에서 진행합니다.

```bash
sudo apt update

sudo apt install -y \
  ros-jazzy-ur-description \
  ros-jazzy-robot-state-publisher \
  ros-jazzy-rviz2 \
  ros-jazzy-xacro \
  ros-jazzy-rclpy \
  ros-jazzy-sensor-msgs \
  ros-jazzy-launch-ros \
  git
```

## 5. 예시 풀이 코드 다운로드

```bash
cd ~

git clone -b solution --single-branch \
https://github.com/PHYSICAL-AI-VICTOR/ur5e_physical_ai_public.git \
ur5e_solution
```

## 6. ROS2 환경 설정

모든 터미널에서 다음 명령어를 실행합니다.

```bash
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=88
cd ~/ur5e_solution
```

## 7. 실습 파일

| 파일명 | 역할 |
|---|---|
| ur5e_view.launch.py | UR5e 모델 및 RViz2 실행 |
| joint_publisher.py | 관절 상태 데이터 발행 예시 풀이 |
| joint_subscriber.py | 관절 상태 데이터 수신 및 출력 예시 풀이 |

## 8. 실행 방법

**Terminal 1 — UR5e 모델 실행**

```bash
ros2 launch ./ur5e_view.launch.py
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

## 9. 정상 실행 결과

- Publisher: 1개
- Subscription: 2개
- 메시지 발행 주파수: 약 10 Hz
- 6개 관절의 Radian 및 Degree 출력
- J1 관절값을 0도에서 45도로 변경하고 Publisher를 재실행하면 RViz2 자세 변경

상세 풀이 및 결과 해석은 강사용 Notion 교재를 참고합니다.

## 10. 로봇 모델 출처

- [Universal Robots UR5e](https://www.universal-robots.com/products/ur5e/)
- [Universal Robots ROS2 Description](https://github.com/UniversalRobots/Universal_Robots_ROS2_Description/tree/jazzy)

공식 ur_description 패키지에서 제공하는 모델을 사용합니다.

## Copyright

Copyright © 2026 이충현 PHYSICAL-AI-VICTOR.

본인이 작성한 코드는 교육 및 평가 목적으로 제공하며, 무단 상업적 이용 및 재배포를 금지합니다.
