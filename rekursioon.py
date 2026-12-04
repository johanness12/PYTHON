def print_NumDesc(num):
    print(num, end=' ')
    if num > 1:
        print_NumDesc(num - 1)

