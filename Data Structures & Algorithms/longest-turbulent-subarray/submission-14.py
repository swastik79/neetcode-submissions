class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res, cnt = 0, 0
        sign = -1

        for i in range(len(arr) - 1):
            if arr[i] > arr[i + 1]:
                if sign == 0:
                    cnt += 1
                else:
                    cnt = 1
                sign = 1
            elif arr[i] < arr[i + 1]:
                if sign == 1:
                    cnt += 1
                else:
                    cnt = 1
                sign = 0
            else:
                cnt = 0
                sign = -1

            res = max(res, cnt)
        return res + 1

        