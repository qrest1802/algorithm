def solution(nums):
    answer = 0
    take = len(nums) // 2
    count = len(set(nums))
    
    answer = min(take, count)
    return answer