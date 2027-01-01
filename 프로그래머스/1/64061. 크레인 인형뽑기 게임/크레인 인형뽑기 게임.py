def solution(board, moves):
    answer = 0
    stack = []
    
    for i in range(len(moves)):
        col = moves[i] - 1
        doll = 0
        for row in range(len(board)):
            if board[row][col] != 0:
                doll = board[row][col]
                board[row][col] = 0
                break
        if doll == 0:
            continue
                
        if stack and stack[-1] == doll:
            stack.pop()
            answer += 2
        else:
            stack.append(doll)      
    return answer