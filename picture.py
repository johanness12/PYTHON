from turtle import *

file=open('kasud.txt', encoding='utf-8') 

for row in file:
    command = row.strip().split(',')
    if command[0] == 'otse':
        forward(int(command[1]))
    elif command[0] == 'paremale':
        right(int(command[1]))
    elif command[0] == 'vasakmale':
        left(int(command[1]))
    print(command)
done()

file.close()

'''

cube_count = int(input('Sisestage kuubikute arv: '))

for N in range(cube_count):
    for i in range(4):
        forward(100)
        left(90)
    N += 1 
    right(70)
    forward(50)
done()
'''