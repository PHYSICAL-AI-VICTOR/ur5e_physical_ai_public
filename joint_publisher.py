"""
UR5e Joint State Publisher - Instructor Solution

학습 목표:
1. ROS2 Publisher 생성
2. Degree를 Radian으로 변환
3. JointState 메시지 구성
4. Topic을 통한 관절 상태 발행

실행 방법:
    python3 solution/joint_publisher.py

주의:
    실제 로봇을 제어하는 코드가 아닙니다.
    RViz2 시각화를 위한 가상의 관절 상태를 발행합니다.
"""

import math

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


# URDF에 정의된 UR5e의 6개 회전 관절 이름
JOINT_NAMES = [
    'shoulder_pan_joint',
    'shoulder_lift_joint',
    'elbow_joint',
    'wrist_1_joint',
    'wrist_2_joint',
    'wrist_3_joint'
]


# 실습용 Home 자세 (Degree)
JOINT_POSITIONS_DEG = [
    0.0,
    -90.0,
    90.0,
    -90.0,
    0.0,
    0.0
]


class JointPublisher(Node):

    def __init__(self):

        super().__init__('joint_publisher')

        # ANSWER 1: Publisher 생성
        #
        # JointState 타입의 메시지를
        # /joint_states Topic으로 발행합니다.
        #
        # 마지막 인자 10은 Queue Depth이며
        # 발행 주파수를 의미하지 않습니다.

        self.publisher_ = self.create_publisher(
            JointState,
            '/joint_states',
            10
        )

        # 0.1초마다 Callback 실행을 예약합니다.
        # 목표 발행 주파수: 1 / 0.1 = 10Hz

        self.timer = self.create_timer(
            0.1,
            self.timer_callback
        )

        self.get_logger().info(
            'Joint Publisher started.'
        )


    def timer_callback(self):

        # ANSWER 2: Degree를 Radian으로 변환
        #
        # ROS2 JointState에서 회전 관절의
        # position 단위는 Radian입니다.

        positions_rad = [
            math.radians(angle)
            for angle in JOINT_POSITIONS_DEG
        ]

        # 관절 이름과 각도의 개수가 일치해야 합니다.
        if len(positions_rad) != len(JOINT_NAMES):
            self.get_logger().warning(
                'Joint position count mismatch.',
                throttle_duration_sec=2.0
            )
            return

        # JointState 메시지 객체 생성
        msg = JointState()

        # 메시지 생성 시점의 ROS2 시간 기록
        msg.header.stamp = self.get_clock().now().to_msg()

        # ANSWER 3: JointState 메시지 구성
        #
        # name[i]와 position[i]는
        # 동일한 관절을 나타냅니다.

        msg.name = JOINT_NAMES
        msg.position = positions_rad

        if (
            len(msg.name) != len(JOINT_NAMES)
            or len(msg.position) != len(JOINT_NAMES)
        ):
            self.get_logger().warning(
                'Invalid JointState message.',
                throttle_duration_sec=2.0
            )
            return

        # ANSWER 4: 메시지 발행
        #
        # /joint_states를 구독하는 호환 가능한
        # Subscriber들이 메시지를 수신할 수 있습니다.

        self.publisher_.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = JointPublisher()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
