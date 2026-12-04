a=(25,32,25,56,23,32)
b=(25,82,32,56)
c=()
for i in a:
    if i in b:
        if i not in c:
            c +=(i,)
print(c)
