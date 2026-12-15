"""
UR5e Joint State Subscriber - Student Starter Code

학습 목표:
1. ROS2 Subscriber를 생성할 수 있다.
2. Callback 함수의 역할을 이해할 수 있다.
3. JointState 메시지에서 관절 데이터를 추출할 수 있다.
4. Radian을 Degree로 변환할 수 있다.

TODO 5 ~ TODO 6을 순서대로 완성하세요.
"""

import math
import time

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


class JointSubscriber(Node):

    def __init__(self):

        super().__init__('joint_subscriber')

        # 메시지 수신 횟수
        self.message_count = 0

        # 화면 출력 주기 관리
        self.last_display_time = None

        # TODO 5: Subscriber 생성
        # Message Type: JointState
        # Topic: /joint_states
        # Callback: self.listener_callback
        # Queue Depth: 10

        self.subscription = None

        if self.subscription is None:
            self.get_logger().warning(
                'TODO 5: Subscriber를 먼저 완성하세요.'
            )
            return

        self.get_logger().info(
            'Joint Subscriber started.'
        )


    def listener_callback(self, msg):

        # 메시지를 수신할 때마다 횟수 증가
        self.message_count += 1

        # TODO 6-1: JointState 데이터 추출
        # msg에서 관절 이름과 위치를 가져오세요.

        joint_names = []
        positions_rad = []

        if (
            len(joint_names) != 6
            or len(positions_rad) != 6
        ):
            self.get_logger().warning(
                'TODO 6-1: 6개 관절 데이터를 추출하세요.',
                throttle_duration_sec=2.0
            )
            return

        # TODO 6-2: Radian을 Degree로 변환
        # Hint: math.degrees()

        positions_deg = []

        if len(positions_deg) != len(joint_names):
            self.get_logger().warning(
                'TODO 6-2: Radian을 Degree로 변환하세요.',
                throttle_duration_sec=2.0
            )
            return

        # 화면 출력은 최대 초당 1회로 제한
        current_time = time.monotonic()

        if (
            self.last_display_time is not None
            and current_time - self.last_display_time < 1.0
        ):
            return

        self.last_display_time = current_time

        # 수신 데이터 출력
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
