"""강사 확장 예제. 기존 Publisher를 종료하고 이 파일만 실행합니다."""
import sys
import time
from select import select
from ur5e_motion import HOME, UR5eMotion


def sequence():
    robot = UR5eMotion()
    robot.hold(10)
    targets = [
        ( 45, -90,  90,  -90,  0, 0),
        (-45, -90,  90,  -90,  0, 0),
        (-45, -65,  65,  -90,  0, 0),
        ( 20, -80, 105, -115, 30, 0),
        HOME,
    ]
    for target in targets:
        robot.movej(target, duration=6.0)
        robot.hold(4.0)
    return robot


def main():
    import rclpy
    from joint_publisher import JointPublisher

    rclpy.init()
    node = JointPublisher(motion=UR5eMotion())
    running = False
    try:
        print('Home 발행 중. Enter로 시작, Ctrl+C로 종료합니다.')
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.1)
            if running and time.monotonic() - node.started >= node.robot.duration:
                running = False
                print('60초 완료. Enter로 반복합니다.')
            if select([sys.stdin], [], [], 0)[0]:
                if not sys.stdin.readline():
                    break
                if not running:
                    node.robot = sequence()
                    node.started = time.monotonic()
                    running = True
                    print('시연 시작')
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    if sys.argv[1:] == ['--check']:
        robot = sequence()
        for t in range(6, 60, 10):
            print(t, robot.positions_at(t))
    else:
        main()
