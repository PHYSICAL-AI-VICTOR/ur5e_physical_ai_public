"""UR5e 가상 관절 상태 발행
기본 목표 J1은 45도입니다. --j1 0 옵션으로 Home을 유지합니다.
기본 실습 풀이입니다.
"""
import argparse
import math
import time

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

from ur5e_motion import UR5eMotion

JOINT_NAMES = [
    'shoulder_pan_joint', 'shoulder_lift_joint', 'elbow_joint',
    'wrist_1_joint', 'wrist_2_joint', 'wrist_3_joint'
]
# 학생 실습 | 첫 번째 값이 J1의 목표 각도입니다. 단위는 Degree입니다.
TARGET_DEG = [45., -90., 90., -90., 0., 0.]


def basic_motion(j1=None):
    robot = UR5eMotion()
    target = TARGET_DEG.copy()
    if j1 is not None:
        target[0] = j1
    robot.hold(4.0)
    robot.movej(target, duration=6.0)
    return robot


class JointPublisher(Node):
    def __init__(self, j1=None, motion=None):
        super().__init__('joint_publisher')
        self.robot = basic_motion(j1) if motion is None else motion

        # ANSWER 1. JointState Publisher 생성 | Topic /joint_states, Queue 깊이 10
        self.publisher_ = self.create_publisher(JointState, '/joint_states', 10)
        if self.publisher_ is None:
            self.get_logger().warning('Publisher 생성 코드를 완성하세요.')
            return

        self.started = time.monotonic()
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.get_logger().info('가상 관절 상태 Publishing 시작 | 목표 10 Hz')

    def timer_callback(self):
        # 강사 제공 | 지금 발행할 각도 6개를 도 단위로 계산합니다.
        elapsed = time.monotonic() - self.started
        current_deg = self.robot.positions_at(elapsed)

        # ANSWER 2. current_deg의 각 값을 math.radians()로 변환
        positions_rad = [math.radians(angle) for angle in current_deg]
        if len(positions_rad) != len(JOINT_NAMES):
            self.get_logger().warning('Degree 6개를 변환하세요.', throttle_duration_sec=2.)
            return

        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()

        # ANSWER 3. JOINT_NAMES와 positions_rad를 같은 순서로 저장
        msg.name = JOINT_NAMES
        msg.position = positions_rad
        if len(msg.name) != 6 or len(msg.position) != 6:
            self.get_logger().warning('JointState를 완성하세요.', throttle_duration_sec=2.)
            return

        # ANSWER 4. 생성한 Publisher로 msg 발행
        self.publisher_.publish(msg)


def main(args=None):
    parser = argparse.ArgumentParser(description='UR5e RViz2 실습')
    parser.add_argument('--j1', type=float, help='첫 관절 목표 각도(Degree)')
    options, ros_args = parser.parse_known_args(args)
    if options.j1 is not None and not math.isfinite(options.j1):
        parser.error('J1 각도를 입력하세요.')
    rclpy.init(args=ros_args)
    node = None
    try:
        node = JointPublisher(options.j1)
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
