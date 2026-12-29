def solution(answers):
    answer = []
    s1 = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
    s2 = [2, 1, 2, 3, 2, 4, 2, 5]
    s3 = [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    
    c1 = c2 = c3 = 0
    
    for i in range(len(answers)):
        if s1[i % len(s1)] == answers[i]: c1 += 1
        if s2[i % len(s2)] == answers[i]: c2 += 1
        if s3[i % len(s3)] == answers[i]: c3 += 1
    
    scores = [c1, c2, c3]
    for i in range(len(scores)):
        if max(scores) == scores[i]:
            answer.append(i + 1)
    return answer