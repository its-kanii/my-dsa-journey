# 🗓️ Day 1 : Reverse a String (Two-Pointer Technique)

This repository contains the solution to **Day 1 of my DSA Journey**, where I solved the classic **Reverse a String** problem using the **Two-Pointer Technique**.
This approach is optimal and performs the reversal **in-place** with **O(1) extra memory**.

---

## 📌 Problem Statement

Given an array of characters `s`, reverse the array **in-place**.

### Example

**Input:**

```
["h", "e", "l", "l", "o"]
```

**Output:**

```
["o", "l", "l", "e", "h"]
```

---

## 🧠 Approach — Two Pointer Method

We use:

* **left pointer** → starts at the beginning
* **right pointer** → starts at the end

We swap characters until both pointers meet.

### 🔍 Step-by-Step Explanation

| Step | left          | right   | Action                                 |
| ---- | ------------- | ------- | -------------------------------------- |
| 1    | 0 → "h"       | 4 → "o" | Swap → "o l l e h"                     |
| 2    | 1 → "e"       | 3 → "l" | Swap → "o l l e h" (same in this case) |
| 3    | left >= right | Stop    |                                        |

Pointers move inward after each swap:

```
left += 1  
right -= 1
```

This ensures **O(n/2)** swaps → **O(n)** time complexity.

---

## 💻 Code Implementation (Python)

```python
def reverseString(s):
    # Two pointers: one starts at the beginning, one at the end
    left, right = 0, len(s) - 1

    # Continue swapping until both pointers meet
    while left < right:
        # Swap the characters at left and right indices
        s[left], s[right] = s[right], s[left]

        # Move the pointers inward
        left += 1
        right -= 1

# Example
s = ["h", "e", "l", "l", "o"]
reverseString(s)
print(s)  # Output: ['o', 'l', 'l', 'e', 'h']
```

---

## ⏱️ Complexity Analysis

| Type      | Complexity                            |
| --------- | ------------------------------------- |
| **Time**  | O(n) — only one pass through the list |
| **Space** | O(1) — in-place, no extra memory      |

---

## ✔️ Key Takeaways

* Learned the **Two Pointer Technique**
* Improved understanding of in-place algorithms
* Strong DSA foundation for upcoming problems
