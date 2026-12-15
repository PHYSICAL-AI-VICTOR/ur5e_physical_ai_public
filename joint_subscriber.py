"""
UR5e Joint State Subscriber - Instructor Solution

학습 목표:
1. ROS2 Subscriber 생성
2. Subscription Callback 이해
3. JointState 메시지에서 관절 데이터 추출
4. Radian을 Degree로 변환

실행 방법:
    python3 solution/joint_subscriber.py
"""

import math
import time

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


class JointSubscriber(Node):

    def __init__(self):

        super().__init__('joint_subscriber')

        # Callback 실행 횟수
        self.message_count = 0

        # 화면 출력 주기 관리
        self.last_display_time = None

        # ANSWER 5: Subscriber 생성
        #
        # Publisher와 동일한 Message Type과
        # Topic 이름을 사용합니다.
        #
        # 메시지가 수신되어 처리될 때
        # listener_callback 함수가 실행됩니다.

        self.subscription = self.create_subscription(
            JointState,
            '/joint_states',
            self.listener_callback,
            10
        )

        self.get_logger().info(
            'Joint Subscriber started.'
        )


    def listener_callback(self, msg):

        # Callback 실행 횟수 증가
        self.message_count += 1

        # ANSWER 6-1: JointState 데이터 추출
        #
        # 수신한 메시지 객체에서
        # 관절 이름과 위치를 가져옵니다.

        joint_names = msg.name
        positions_rad = msg.position

        # UR5e 실습용 기본 데이터 검사
        if (
            len(joint_names) != 6
            or len(positions_rad) != 6
        ):
            self.get_logger().warning(
                'Invalid joint data count.',
                throttle_duration_sec=2.0
            )
            return

        # ANSWER 6-2: Radian을 Degree로 변환
        #
        # ROS2 통신에서는 Radian을 사용하고,
        # 사람이 쉽게 이해하도록 Degree도 출력합니다.

        positions_deg = [
            math.degrees(angle)
            for angle in positions_rad
        ]

        if len(positions_deg) != len(joint_names):
            self.get_logger().warning(
                'Joint conversion count mismatch.',
                throttle_duration_sec=2.0
            )
            return

        # 화면 출력만 최대 초당 1회로 제한합니다.
        # 메시지 수신 주파수를 변경하지 않습니다.

        current_time = time.monotonic()

        if (
            self.last_display_time is not None
            and current_time - self.last_display_time < 1.0
        ):
            return

        self.last_display_time = current_time

        # 관절 상태 출력
        print('\n' + '=' * 65)

        print(
            f'Received Messages: {self.message_count}'
        )

        print('-' * 65)

        print(
            f'{"Joint Name":<28}'
            f'{"Radian":>15}'
            f'{"Degree":>15}'
        )

        print('-' * 65)

        # 동일한 Index의 데이터를 함께 출력합니다.
        for name, rad, deg in zip(
            joint_names,
            positions_rad,
            positions_deg
        ):

            print(
                f'{name:<28}'
                f'{rad:>15.4f}'
                f'{deg:>15.2f}'
            )

        print('=' * 65, flush=True)


def main(args=None):

    rclpy.init(args=args)

    node = JointSubscriber()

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
