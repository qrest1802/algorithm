def solution(d, budget):
    answer = 0
    d.sort()
    total = 0
    for i in d:
        total += i
        if total > budget:
            break
        answer += 1
        
    return answer