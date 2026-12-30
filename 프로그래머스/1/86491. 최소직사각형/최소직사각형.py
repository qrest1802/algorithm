def solution(sizes):
    answer = 0
    w = h = 0

    for a, b in sizes:
        long = max(a, b)
        short = min(a, b)
        w = max(w, long)
        h = max(h, short)        
    answer = w * h
    return answer