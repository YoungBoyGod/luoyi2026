#!/usr/bin/env python3
"""
生成LeetCode热题100的题目文件
"""

problems = [
    # 哈希
    (1, "Two Sum", "Easy", "哈希"),
    (49, "Group Anagrams", "Medium", "哈希"),
    (128, "Longest Consecutive Sequence", "Medium", "哈希"),

    # 双指针
    (283, "Move Zeroes", "Easy", "双指针"),
    (11, "Container With Most Water", "Medium", "双指针"),
    (15, "3Sum", "Medium", "双指针"),
    (42, "Trapping Rain Water", "Hard", "双指针"),

    # 滑动窗口
    (3, "Longest Substring Without Repeating Characters", "Medium", "滑动窗口"),
    (438, "Find All Anagrams in a String", "Medium", "滑动窗口"),

    # 子串
    (560, "Subarray Sum Equals K", "Medium", "子串"),
    (239, "Sliding Window Maximum", "Hard", "子串"),
    (76, "Minimum Window Substring", "Hard", "子串"),

    # 普通数组
    (53, "Maximum Subarray", "Medium", "普通数组"),
    (56, "Merge Intervals", "Medium", "普通数组"),
    (189, "Rotate Array", "Medium", "普通数组"),
    (238, "Product of Array Except Self", "Medium", "普通数组"),
    (41, "First Missing Positive", "Hard", "普通数组"),

    # 矩阵
    (73, "Set Matrix Zeroes", "Medium", "矩阵"),
    (54, "Spiral Matrix", "Medium", "矩阵"),
    (48, "Rotate Image", "Medium", "矩阵"),
    (240, "Search a 2D Matrix II", "Medium", "矩阵"),

    # 链表
    (160, "Intersection of Two Linked Lists", "Easy", "链表"),
    (206, "Reverse Linked List", "Easy", "链表"),
    (234, "Palindrome Linked List", "Easy", "链表"),
    (141, "Linked List Cycle", "Easy", "链表"),
    (142, "Linked List Cycle II", "Medium", "链表"),
    (21, "Merge Two Sorted Lists", "Easy", "链表"),
    (2, "Add Two Numbers", "Medium", "链表"),
    (19, "Remove Nth Node From End of List", "Medium", "链表"),
    (24, "Swap Nodes in Pairs", "Medium", "链表"),
    (25, "Reverse Nodes in k-Group", "Hard", "链表"),
    (138, "Copy List with Random Pointer", "Medium", "链表"),
    (148, "Sort List", "Medium", "链表"),
    (23, "Merge k Sorted Lists", "Hard", "链表"),
    (146, "LRU Cache", "Medium", "链表"),

    # 二叉树
    (94, "Binary Tree Inorder Traversal", "Easy", "二叉树"),
    (104, "Maximum Depth of Binary Tree", "Easy", "二叉树"),
    (226, "Invert Binary Tree", "Easy", "二叉树"),
    (101, "Symmetric Tree", "Easy", "二叉树"),
    (543, "Diameter of Binary Tree", "Easy", "二叉树"),
    (102, "Binary Tree Level Order Traversal", "Medium", "二叉树"),
    (108, "Convert Sorted Array to Binary Search Tree", "Easy", "二叉树"),
    (98, "Validate Binary Search Tree", "Medium", "二叉树"),
    (230, "Kth Smallest Element in a BST", "Medium", "二叉树"),
    (199, "Binary Tree Right Side View", "Medium", "二叉树"),
    (114, "Flatten Binary Tree to Linked List", "Medium", "二叉树"),
    (105, "Construct Binary Tree from Preorder and Inorder Traversal", "Medium", "二叉树"),
    (437, "Path Sum III", "Medium", "二叉树"),
    (236, "Lowest Common Ancestor of a Binary Tree", "Medium", "二叉树"),
    (124, "Binary Tree Maximum Path Sum", "Hard", "二叉树"),

    # 图论
    (200, "Number of Islands", "Medium", "图论"),
    (994, "Rotting Oranges", "Medium", "图论"),
    (207, "Course Schedule", "Medium", "图论"),
    (208, "Implement Trie (Prefix Tree)", "Medium", "图论"),

    # 回溯
    (46, "Permutations", "Medium", "回溯"),
    (78, "Subsets", "Medium", "回溯"),
    (17, "Letter Combinations of a Phone Number", "Medium", "回溯"),
    (39, "Combination Sum", "Medium", "回溯"),
    (22, "Generate Parentheses", "Medium", "回溯"),
    (79, "Word Search", "Medium", "回溯"),
    (131, "Palindrome Partitioning", "Medium", "回溯"),
    (51, "N-Queens", "Hard", "回溯"),

    # 二分查找
    (35, "Search Insert Position", "Easy", "二分查找"),
    (74, "Search a 2D Matrix", "Medium", "二分查找"),
    (34, "Find First and Last Position of Element in Sorted Array", "Medium", "二分查找"),
    (33, "Search in Rotated Sorted Array", "Medium", "二分查找"),
    (153, "Find Minimum in Rotated Sorted Array", "Medium", "二分查找"),
    (4, "Median of Two Sorted Arrays", "Hard", "二分查找"),

    # 栈
    (20, "Valid Parentheses", "Easy", "栈"),
    (155, "Min Stack", "Medium", "栈"),
    (394, "Decode String", "Medium", "栈"),
    (739, "Daily Temperatures", "Medium", "栈"),
    (84, "Largest Rectangle in Histogram", "Hard", "栈"),

    # 堆
    (215, "Kth Largest Element in an Array", "Medium", "堆"),
    (347, "Top K Frequent Elements", "Medium", "堆"),
    (295, "Find Median from Data Stream", "Hard", "堆"),

    # 贪心算法
    (121, "Best Time to Buy and Sell Stock", "Easy", "贪心算法"),
    (55, "Jump Game", "Medium", "贪心算法"),
    (45, "Jump Game II", "Medium", "贪心算法"),
    (763, "Partition Labels", "Medium", "贪心算法"),

    # 动态规划
    (70, "Climbing Stairs", "Easy", "动态规划"),
    (118, "Pascal's Triangle", "Easy", "动态规划"),
    (198, "House Robber", "Medium", "动态规划"),
    (279, "Perfect Squares", "Medium", "动态规划"),
    (322, "Coin Change", "Medium", "动态规划"),
    (139, "Word Break", "Medium", "动态规划"),
    (300, "Longest Increasing Subsequence", "Medium", "动态规划"),
    (152, "Maximum Product Subarray", "Medium", "动态规划"),
    (416, "Partition Equal Subset Sum", "Medium", "动态规划"),
    (32, "Longest Valid Parentheses", "Hard", "动态规划"),

    # 多维动态规划
    (62, "Unique Paths", "Medium", "多维动态规划"),
    (64, "Minimum Path Sum", "Medium", "多维动态规划"),
    (5, "Longest Palindromic Substring", "Medium", "多维动态规划"),
    (1143, "Longest Common Subsequence", "Medium", "多维动态规划"),
    (72, "Edit Distance", "Medium", "多维动态规划"),

    # 技巧
    (136, "Single Number", "Easy", "技巧"),
    (169, "Majority Element", "Easy", "技巧"),
    (75, "Sort Colors", "Medium", "技巧"),
    (31, "Next Permutation", "Medium", "技巧"),
    (287, "Find the Duplicate Number", "Medium", "技巧"),
]

for num, title, difficulty, category in problems:
    filename = f"{num:04d}_{title.replace(' ', '_').replace('(', '').replace(')', '')}.py"

    content = f'''"""
LeetCode #{num}: {title}
难度: {difficulty}
分类: {category}

题目描述:
[请访问 https://leetcode.cn/problems/ 查看完整题目描述]

"""

class Solution:
    def solve(self):
        """
        解法说明:

        时间复杂度: O(?)
        空间复杂度: O(?)
        """
        pass


# 测试用例
if __name__ == "__main__":
    solution = Solution()
    # 添加测试用例
    pass
'''

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"已创建: {filename}")

print(f"\n总共创建了 {len(problems)} 个文件")
