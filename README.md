# UR5e Physical AI — for Students

[Notion 교재](https://careful-cord-c39.notion.site/For-Students-63717ebbc25583a796128150695006a7)

UR5e 링크와 관절의 구조를 살펴보고 ROS 2 Topic으로 가상 관절 상태를 주고받습니다. Task 1~6을 완성하고 두 Python 파일과 실행 결과를 제출합니다.

## Ubuntu 24.04 LTS · ROS 2 Jazzy Desktop · Python 3.12

ROS 2 Jazzy Desktop을 설치한 환경에서 진행합니다.

```bash
sudo apt update
sudo apt install -y git ros-jazzy-ur-description ros-jazzy-robot-state-publisher ros-jazzy-rviz2 ros-jazzy-xacro ros-jazzy-rclpy ros-jazzy-sensor-msgs ros-jazzy-launch-ros
cd ~
git clone -b main --single-branch https://github.com/PHYSICAL-AI-VICTOR/ur5e_physical_ai_public.git ur5e_student
```

## 30분 실습

- `ur5e_motion.py`는 강사가 제공하는 모듈입니다. movej는 목표 관절각 6개와 이동 시간(초)을 등록하고 즉시 반환합니다. 실제 URScript와 구분되는 RViz2 교육용 함수입니다.
- `joint_publisher.py`의 1~4번에서 Publisher를 만들고 현재 각도 `current_deg`를 Radian으로 변환해 JointState를 발행합니다.
- `joint_subscriber.py`의 5~6번에서 관절 이름과 각도를 구독하여 Radian과 Degree로 표시합니다.

각 터미널에서 다음 설정을 실행하세요.

```bash
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=88
cd ~/ur5e_student
```

1. 터미널 1에서 `ros2 launch ./ur5e_view.launch.py` 실행
2. 터미널 2에서 `python3 joint_subscriber.py` 실행
3. 터미널 3에서 `python3 joint_publisher.py --j1 0`으로 Home 확인 후 Ctrl+C
4. 터미널 3에서 `python3 joint_publisher.py --j1 45` 실행. 옵션 생략 시 TARGET_DEG의 첫번째 값(초기 45도)을 사용합니다.

처음 4초는 Home, 이후 6초간 J1만 회전합니다. 최종 J1은 45°(약 0.7854 rad)이며 J2~J6는 그대로입니다. 기본편은 목표 자세를 계속 유지합니다.

터미널 4에서 확인합니다. /joint_states 토픽의 Publisher는 1개, Subscriber는 2개입니다. 메시지 발행 및 구독 주기는 약 10 Hz이며, 터미널 화면에는 초당 최대 1회 출력됩니다.

```bash
ros2 topic info /joint_states
ros2 topic echo /joint_states --once
ros2 topic hz /joint_states
```

종료할 때 각 터미널에서 Ctrl+C를 누르세요.

## 로봇 모델 출처

[Universal Robots UR5e](https://www.universal-robots.com/products/ur5e/) · [공식 ur_description 패키지](https://github.com/UniversalRobots/Universal_Robots_ROS2_Description/tree/jazzy)

## Copyright

Copyright © 2026 이충현 PHYSICAL-AI-VICTOR