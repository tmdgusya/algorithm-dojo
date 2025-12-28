import pytest
MAX_INT = 2147483647
MIN_INT = -2147483648

class Solution(object):
    def _divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int

        truncate toward zero
        """
        times = 0
        msb = 1

        if dividend < 0:
            msb = 0
            dividend = 0 - (dividend)

        if divisor < 0:
            msb = 1 if msb == 0 else 0 # 이미 마이너스(0) 일 경우에는 + 로
            divisor = 0 - (divisor)

        while dividend >= divisor:
            tmp_divisor = divisor
            temp_quotient = 1

            # find optimal divisor
            while dividend >= (tmp_divisor << 1):
                tmp_divisor = tmp_divisor << 1
                temp_quotient = temp_quotient << 1

                if tmp_divisor > dividend:
                    tmp_divisor = tmp_divisor >> 1
                    temp_quotient = temp_quotient >> 1

            times += temp_quotient
            dividend -= tmp_divisor

        if msb == 0:
            times = 0 - times
        else:
            times = times

        if times > MAX_INT:
            return MAX_INT
        if times < MIN_INT:
            return MIN_INT
        return times

test_data = [
    ((10, 3), 3),
    ((10, 2), 5),
    ((10, 1), 10),
    ((-2147483648, -1), 2147483647)
]

@pytest.mark.parametrize("input, expected", test_data)
def test_divide(input, expected):
    dividend, divisor = input
    assert Solution()._divide(dividend, divisor) == expected
