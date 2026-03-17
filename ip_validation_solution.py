# IP地址验证问题解决方案
# 验证输入字符串是否是有效的 IPv4 或 IPv6 地址

"""
题目要求：
- IPv4: 4个十进制数(0-255)，用"."分割，不能有前导0
- IPv6: 8组16进制数，用":"分割，每组1-4位，不允许空组(::)，不允许超过4位的前导0
- 返回 "IPv4", "IPv6", 或 "Neither"
"""

class Solution:
    def solve(self, IP: str) -> str:
        if '.' in IP:
            # 验证 IPv4
            parts = IP.split('.')
            if len(parts) != 4:
                return "Neither"

            for part in parts:
                # 检查是否为空或不是数字
                if not part or not part.isdigit():
                    return "Neither"
                # 检查前导0（"0"本身是合法的）
                if len(part) > 1 and part[0] == '0':
                    return "Neither"
                # 检查范围 0-255
                if int(part) > 255:
                    return "Neither"

            return "IPv4"

        elif ':' in IP:
            # 验证 IPv6
            parts = IP.split(':')
            if len(parts) != 8:
                return "Neither"

            for part in parts:
                # 检查是否为空（不允许::）或长度超过4
                if not part or len(part) > 4:
                    return "Neither"
                # 检查是否都是16进制字符
                if not all(c in '0123456789abcdefABCDEF' for c in part):
                    return "Neither"

            return "IPv6"

        return "Neither"


# 测试用例
if __name__ == "__main__":
    solution = Solution()

    # 测试 IPv4
    print(solution.solve("172.16.254.1"))  # 输出: IPv4

    # 测试 IPv6
    print(solution.solve("2001:0db8:85a3:0:0:8A2E:0370:7334"))  # 输出: IPv6

    # 测试无效地址
    print(solution.solve("256.256.256.256"))  # 输出: Neither

    # 其他测试用例
    print(solution.solve("172.16.254.01"))  # 输出: Neither (前导0)
    print(solution.solve("2001:0db8:85a3::8A2E:0370:7334"))  # 输出: Neither (空组)
    print(solution.solve("02001:0db8:85a3:0000:0000:8a2e:0370:7334"))  # 输出: Neither (超过4位)
