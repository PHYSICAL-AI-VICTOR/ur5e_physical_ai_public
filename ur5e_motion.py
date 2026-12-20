"""강사 제공 | RViz2 교육용 관절 궤적. 각도는 도, 시간은 초.
URScript나 실제 하드웨어에 명령을 보내지 않습니다.
"""
import math

HOME = (0., -90., 90., -90., 0., 0.)


def _angles(values):
    result = tuple(float(x) for x in values)
    if len(result) != 6 or not all(map(math.isfinite, result)):
        raise ValueError('유한한 관절 각도 6개가 필요합니다.')
    return result


class UR5eMotion:
    """movej와 hold는 동작을 순서대로 등록하고, positions_at은 해당 시점의 자세를 반환합니다."""

    def __init__(self, initial=HOME):
        self._last = _angles(initial)
        self._steps = []
        self.duration = 0.

    def movej(self, target, duration=6.0):
        """목표 관절각 6개를 등록하고 즉시 반환합니다."""
        target = _angles(target)
        seconds = float(duration)
        if not math.isfinite(seconds) or seconds <= 0:
            raise ValueError('이동 시간은 0보다 큰 유한한 값이어야 합니다.')
        self._steps.append((self.duration, seconds, self._last, target))
        self.duration += seconds
        self._last = target

    def hold(self, seconds):
        self.movej(self._last, duration=seconds)

    def positions_at(self, elapsed):
        if not math.isfinite(elapsed):
            raise ValueError('경과 시간을 확인하세요.')
        for begin, seconds, start, goal in self._steps:
            if elapsed < begin + seconds:
                u = max(0., (elapsed - begin) / seconds)
                w = u * u * (3 - 2 * u)
                return tuple(a + (b - a) * w for a, b in zip(start, goal))
        return self._last
