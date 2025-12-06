# ---------------------------------------------------------
# Reverse a string (list of characters) in-place
# Using the Two-Pointer Technique
#
# Example:
# Input : ["h", "e", "l", "l", "o"]
# Output: ["o", "l", "l", "e", "h"]
#
# Time Complexity:  O(n)
# Space Complexity: O(1)  (in-place modification)
# ---------------------------------------------------------


def reverseString(s):
    """
    Reverses the list of characters 's' in place.

    Parameters:
        s (List[str]): The input list of characters.

    Returns:
        None: The function modifies the list in place.
    """

    # Two pointers: one starts at the beginning, one at the end
    left, right = 0, len(s) - 1

    # Continue swapping until both pointers meet
    while left < right:
        # Swap the characters at left and right indices
        s[left], s[right] = s[right], s[left]

        # Move the pointers inward
        left += 1
        right -= 1


# -------------------------
# Example usage:
# -------------------------

s = ["h", "e", "l", "l", "o"]
reverseString(s)      # Reverse the list in-place
print(s)              # Output: ['o', 'l', 'l', 'e', 'h']
