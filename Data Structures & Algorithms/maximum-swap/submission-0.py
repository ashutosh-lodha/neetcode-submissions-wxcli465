class Solution:
    def maximumSwap(self, num: int) -> int:
        # Convert the number into a list of digits so that we can swap individual digits.
        digits = list(str(num))
        # Store the last position of every digit. This helps us quickly find where a larger digit appears.
        last = {}
        for i, digit in enumerate(digits):
            last[digit] = i

        # Start from the left because changing an earlier digi has a bigger impact on the final number.
        for i, digit in enumerate(digits):
            # Check for a digit larger than the current digit. Start from 9 because we want the largest possible digit.
            for larger in range(9, int(digit), -1):
                # Find the last occurrence of this larger digit. If it doesn't exist, return -1.
                j = last.get(str(larger), -1)
                # Make sure the larger digit is to the right.
                if j > i:
                    # Swap the current digit with the larger digit.
                    digits[i], digits[j] = digits[j], digits[i]
                    # Convert the modified digit list back to an integer.
                    return int(''.join(digits))

        # If no beneficial swap is possible, return the original number.
        return num
