# UR5e Physical AI — for Tutor

[Notion 교재](https://careful-cord-c39.notion.site/For-Tutor-48917ebbc2558306908f01eb925f9fec)

UR5e 링크와 관절의 구조를 살펴보고 ROS 2 Topic으로 가상 관절 상태를 주고받습니다. 기본 과제 풀이와 선택형 연속 동작 예제를 제공합니다.

## Ubuntu 24.04 LTS · ROS 2 Jazzy Desktop · Python 3.12

ROS 2 Jazzy Desktop을 설치한 환경에서 진행합니다.

```bash
sudo apt update
sudo apt install -y git ros-jazzy-ur-description ros-jazzy-robot-state-publisher ros-jazzy-rviz2 ros-jazzy-xacro ros-jazzy-rclpy ros-jazzy-sensor-msgs ros-jazzy-launch-ros
cd ~
git clone -b solution --single-branch https://github.com/PHYSICAL-AI-VICTOR/ur5e_physical_ai_public.git ur5e_solution
```

## 30분 실습

- `ur5e_motion.py`는 강사가 제공하는 모듈입니다. movej는 목표 관절각 6개(도)와 이동 시간(초)을 등록하고 즉시 반환합니다. 실제 URScript와 구분되는 RViz2 교육용 함수입니다.
- `joint_publisher.py`의 1~4번에서 발행자를 만들고 현재 각도 `current_deg`를 라디안으로 변환해 JointState를 발행합니다.
- `joint_subscriber.py`의 5~6번에서 관절 이름과 각도를 수신하여 라디안과 도로 표시합니다.

각 터미널에서 다음 설정을 실행하세요.

```bash
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=88
cd ~/ur5e_solution
```

1. 터미널 1에서 `ros2 launch ./ur5e_view.launch.py` 실행
2. 터미널 2에서 `python3 joint_subscriber.py` 실행
3. 터미널 3에서 `python3 joint_publisher.py --j1 0`으로 Home 확인 후 Ctrl+C
4. 터미널 3에서 `python3 joint_publisher.py --j1 45` 실행. 옵션 생략 시 TARGET_DEG의 첫 값(초기 45도)을 사용합니다.

처음 4초는 Home, 이후 6초간 J1만 회전합니다. 최종 J1은 45°(약 0.7854 rad)이며 J2~J6는 그대로입니다. 기본편은 목표 자세를 계속 유지합니다.

터미널 4에서 확인합니다. 다른 검사 도구가 없으면 발행자 1개와 구독자 2개가 예상됩니다. 수신 빈도는 약 10 Hz이고 표 출력은 초당 최대 1회입니다.

```bash
ros2 topic info /joint_states
ros2 topic echo /joint_states --once
ros2 topic hz /joint_states
```

종료할 때 각 터미널에서 Ctrl+C를 누르세요.

## 강사용 확장 예제

기본 Publisher만 Ctrl+C로 종료하고 같은 터미널에서 아래 명령을 실행합니다.

```bash
python3 joint_publisher_motion.py
```

Enter를 누르면 처음 10초간 Home을 유지한 뒤 5개 목표를 순서대로 실행합니다. 각 구간은 6초 이동과 4초 유지로 구성됩니다. 60초 후 Enter로 반복합니다. 학생 필수 과제에는 포함되지 않습니다.

## 로봇 모델 출처

[Universal Robots UR5e](https://www.universal-robots.com/products/ur5e/) · [공식 ur_description 패키지](https://github.com/UniversalRobots/Universal_Robots_ROS2_Description/tree/jazzy)

## Copyright

Copyright © 2026 이충현 PHYSICAL-AI-VICTOR.

본인이 작성한 코드는 교육 및 평가 목적으로 제공하며, 무단 상업적 이용 및 재배포를 금지합니다.
