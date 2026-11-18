sales =[12000, 0, 8500, 15000, -200, 9800]
total=0
target=30000
for i in sales:
    if i<=0:
        print("Skipped invalid value ",i)
        continue
    total +=i
    print("Added ",i,"total ",total)
    if(total>=target):
        print("targer reached. Stopped at ",total)
        break