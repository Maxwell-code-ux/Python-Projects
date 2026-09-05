your_name = str(input())
agents = int(input())
others = input().split()
others.append(your_name)
others.sort()
position = others.index(your_name)
#position starts from 0
time = (position // agents + 1) * 20
print(time)