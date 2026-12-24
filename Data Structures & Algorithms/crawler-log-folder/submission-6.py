class Solution:
    def minOperations(self, logs: List[str]) -> int:
        stack = []
        for log in logs:
            if log  == "../":
                if not stack:
                    continue
                stack.pop()
            elif log == "./":
                continue
            else:
                folder = log.split("/")
                stack.append(folder[0])
        return len(stack)