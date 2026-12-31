class Solution(object):
    def multiply(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        res = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            d1 = ord(num1[i]) - ord('0')
            for j in range(n - 1, -1, -1):
                d2 = ord(num2[j]) - ord('0')
                total = res[i + j + 1] + d1 * d2
                res[i + j + 1] = total % 10
                res[i + j] += total // 10

        start = 0
        while start < len(res) and res[start] == 0:
            start += 1

        return "".join(str(d) for d in res[start:])
