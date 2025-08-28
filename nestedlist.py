nestedlist=[[2,4,6,8],[1,3,5,7]]
print("Acessing the third element of the second list",nestedlist[1][2])
for i in nestedlist:
    for j in i:
        print(j)
