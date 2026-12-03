import asyncio
import unittest

from description_generation.rate_limiter import AsyncRateLimiter


class LimiterTests(unittest.TestCase):
    #가상 시계로 연속 요청 두 건의 대기 시간 측정
    def run_case(self, rpm=None, tpm=None, tokens=10, safety=1):
        now = [0.0]
        #대기 시간만큼 가상 시계 진행
        async def sleep(delay):
            now[0] += delay
            await asyncio.sleep(0)
        limiter = AsyncRateLimiter(rpm, tpm, safety, clock=lambda: now[0], sleep=sleep)
        #요청 두 건의 순차 예약 실행
        async def run():
            await limiter.acquire(tokens)
            await limiter.acquire(tokens)
        asyncio.run(run())
        return now[0], limiter

    #최근 60초 기준 요청 한도와 대기 시간 검증
    def test_rpm_rolling_window(self):
        elapsed, limiter = self.run_case(rpm=1)
        self.assertEqual(elapsed, 60)
        self.assertEqual(limiter.wait_seconds, 60)

    #분당 토큰 한도와 안전 계수 적용 검증
    def test_tpm_and_safety(self):
        self.assertEqual(self.run_case(tpm=100, tokens=45, safety=.8)[0], 60)
        self.assertEqual(self.run_case(tpm=100, tokens=40, safety=.8)[0], 0)

    #요청 한도 미설정 시 즉시 예약 검증
    def test_unconfigured(self):
        self.assertEqual(self.run_case()[0], 0)

    #토큰 한도 초과 요청의 즉시 오류 처리 검증
    def test_oversized_request_fails_without_hanging(self):
        limiter = AsyncRateLimiter(tpm=10)
        with self.assertRaises(ValueError):
            asyncio.run(limiter.acquire(20))

    #공통 대기 시간과 동시 요청의 예약 간격 검증
    def test_shared_cooldown_and_atomic_reservations(self):
        now = [0.0]
        admissions = []
        #대기 시간만큼 가상 시계 진행
        async def sleep(delay):
            now[0] += delay
            await asyncio.sleep(0)
        limiter = AsyncRateLimiter(rpm=1, safety=1, clock=lambda: now[0], sleep=sleep)
        #요청 예약 및 허용 시각 기록
        async def worker():
            await limiter.acquire(10)
            admissions.append(now[0])
        #공통 대기 시간 설정 후 동시 예약 실행
        async def run():
            await limiter.cooldown(90)
            await asyncio.gather(*(worker() for _ in range(3)))
        asyncio.run(run())
        self.assertGreaterEqual(admissions[0], 90)
        self.assertTrue(all(b - a >= 60 for a, b in zip(admissions, admissions[1:])))

    #유효하지 않은 요청 한도 및 안전 계수 거부 검증
    def test_invalid_settings(self):
        for kwargs in ({"rpm": 0}, {"tpm": -1}, {"safety": 0}, {"safety": 2}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                AsyncRateLimiter(**kwargs)
