class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        
        i = 0
        numbers = sorted(nums)
        answer = []
        
        while i < len(numbers):
            if i > 0 and numbers[i] == numbers[i-1]:
                i += 1
                continue
            left = i + 1
            right = len(numbers) - 1
            current = numbers[i]
            i += 1
            while left < right:
                total = numbers[left] + numbers[right]
                if total == (-1)*current:
                    answer.append([current, numbers[left], numbers[right]])
                    left +=1
                    right -= 1
                    while left < right and numbers[left] == numbers[left - 1]:
                        left += 1
                elif total < -current:
                    left += 1
                elif total > -current:
                    right -= 1
                    
        return answer
        
        