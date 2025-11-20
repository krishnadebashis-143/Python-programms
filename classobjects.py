if __name__ == '__main__':
    N = int(input())   # number of commands
    arr = []           # empty list
    
    for _ in range(N):
        cmd = input().split()   # read command
        op = cmd[0]             # operation name
        args = list(map(int, cmd[1:]))  # arguments (if any)
        
        if op == "print":
            print(arr)
        else:
            getattr(arr, op)(*args)