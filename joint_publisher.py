"""
UR5e Joint State Publisher - Student Starter Code

학습 목표:
1. ROS2 Publisher를 생성할 수 있다.
2. Degree를 Radian으로 변환할 수 있다.
3. JointState 메시지를 구성할 수 있다.
4. Topic으로 관절 상태를 발행할 수 있다.

TODO 1 ~ TODO 4를 순서대로 완성하세요.
"""

import math

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


# UR5e의 6개 관절 이름
JOINT_NAMES = [
    'shoulder_pan_joint',
    'shoulder_lift_joint',
    'elbow_joint',
    'wrist_1_joint',
    'wrist_2_joint',
    'wrist_3_joint'
]


# UR5e 실습용 Home 자세 (degree)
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

        # TODO 1: Publisher 생성
        # Message Type: JointState
        # Topic: /joint_states
        # Queue Depth: 10

        self.publisher_ = None

        if self.publisher_ is None:
            self.get_logger().warning(
                'TODO 1: Publisher를 먼저 완성하세요.'
            )
            return

        # 0.1초마다 timer_callback 실행
        self.timer = self.create_timer(
            0.1,
            self.timer_callback
        )

        self.get_logger().info(
            'Joint Publisher started.'
        )


    def timer_callback(self):

        # TODO 2: Degree를 Radian으로 변환
        # JOINT_POSITIONS_DEG의 6개 각도를 변환하세요.
        # Hint: math.radians()

        positions_rad = []

        if len(positions_rad) != len(JOINT_NAMES):
            self.get_logger().warning(
                'TODO 2: 6개 관절 각도를 변환하세요.',
                throttle_duration_sec=2.0
            )
            return

        # JointState 메시지 객체 생성
        msg = JointState()

        # 현재 ROS2 시간 기록
        msg.header.stamp = self.get_clock().now().to_msg()

        # TODO 3: JointState 메시지 구성
        # msg.name에 관절 이름을 저장하세요.
        # msg.position에 Radian 각도를 저장하세요.

        msg.name = []
        msg.position = []

        if (
            len(msg.name) != len(JOINT_NAMES)
            or len(msg.position) != len(JOINT_NAMES)
        ):
            self.get_logger().warning(
                'TODO 3: JointState 메시지를 완성하세요.',
                throttle_duration_sec=2.0
            )
            return

        # TODO 4: 메시지 발행
        # 생성한 Publisher를 사용하여 msg를 발행하세요.

        pass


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
