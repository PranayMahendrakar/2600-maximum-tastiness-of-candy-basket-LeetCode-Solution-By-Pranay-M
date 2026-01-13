class Solution:
    def maximumTastiness(self, price: List[int], k: int) -> int:
        price.sort()
        
        def canSelect(minDiff):
            count = 1
            lastPrice = price[0]
            for p in price[1:]:
                if p - lastPrice >= minDiff:
                    count += 1
                    lastPrice = p
                    if count >= k:
                        return True
            return count >= k
        
        left, right = 0, price[-1] - price[0]
        result = 0
        
        while left <= right:
            mid = (left + right) // 2
            if canSelect(mid):
                result = mid
                left = mid + 1
            else:
                right = mid - 1
        
        return result