import sys
#family = sys.stdin.read()
family = """8
0 1
0 2
0 3
7 0
1 4
1 5
3 6"""
family = family.splitlines()
number_family = int(family.pop(0))

def f_int_family():
    global family
    k=[]
    j=[]
    for i in family:
        i = i.split()
        for x in i:
            x = int(x)
            k.append(x)
        j.append(k)
        k = []
    family = j
f_int_family()

first_number = sorted(family)
second_number = sorted(family,key=lambda x:x[1])

def counter():
    global first_number,second_number,family
    j = 0
    temporary_counter = []
    for i in range(len(family)):
        counter = 0
        new_family = family
        for j in range(len(family)):
            if first_number[j][0] == second_number[i][1]:
                x = j
                for k in range(1,len(new_family)):
                    x += 1
                    if len(new_family) <= x:
                        break
                    if first_number[j][1] == new_family[x][0]:
                        j = k
                        counter += 1
                        del new_family[x]
                        x -= 1
                temporary_counter.append(counter + 1)
                counter = 0
        
        pass
    return temporary_counter
temporary_counter = counter()
print(family)
print(first_number)
print(second_number)
print(temporary_counter)