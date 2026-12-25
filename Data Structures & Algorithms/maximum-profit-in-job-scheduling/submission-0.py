class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        intervals = sorted(zip(startTime, endTime, profit))
        n = len(intervals)

        cache = {}

        def dfs(i):
            if i == n:
                return 0

            if i in cache:
                return cache[i]

            # Option 1: Skip the current job.
            skip = dfs(i + 1)

            # Option 2: Take the current job.
            start, end, money = intervals[i]

            # Find the first job whose start time >= current end time.
            left = i + 1
            right = n

            while left < right:
                mid = left + (right - left) // 2

                if intervals[mid][0] >= end:
                    right = mid
                else:
                    left = mid + 1

            next_job = left

            take = money + dfs(next_job)

            cache[i] = max(skip, take)

            return cache[i]

        return dfs(0)