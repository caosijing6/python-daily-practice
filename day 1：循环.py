# # 九九乘法表
row = 1
while row <= 9:
    col = 1
    while col <= row:
        print(f"{row} * {col} = {row * col}",end="\t")
        col += 1
    print("")
    row += 1


# for else
find_name = input()
name_list = ["张婕妤","李陈", "王美人"]
for name in name_list:
    if name ==find_name:
        print("找到了")
        break
else:
    print("无")


# 阶乘之和
n = int(input())
result = 0
num = 1 # 不能是0

for i in range(1,n+1):
    num *= i
    result += num
print(result)










