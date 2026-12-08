class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        :type temperatures: List[int]

        Method: Monotonic Stack
        approach: stack each element, if the current temperature is greater than the temperature at the top of the stack, pop the stack and calculate the difference in indices to get the number of days until a warmer temperature. Repeat this process until the stack is empty or the current temperature is not greater than the temperature at the top of the stack. Finally, push the current index onto the stack.  

        """
        stack = []
        res = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                idx = stack.pop()
                res[idx] = i - idx
            stack.append(i)
        return res