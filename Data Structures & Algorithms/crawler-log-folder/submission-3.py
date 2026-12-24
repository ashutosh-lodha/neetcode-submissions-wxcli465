class Solution:
    def minOperations(self, logs: List[str]) -> int:
        stack = []
        for log in logs:
            folder = log.split("/")
            print(folder[0])
            if folder[0]  == "..":
                if not stack:
                    continue
                stack.pop()
            elif folder[0] == ".":
                continue
            else:
                stack.append(folder[0])
        return len(stack)