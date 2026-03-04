# 知识点1.检验是否可以迭代
from collections.abc import Iterable
isinstance('abc', Iterable) # str是否可迭代

isinstance([1,2,3], Iterable) # list是否可迭代

isinstance(123, Iterable) # 整数是否可迭代


# 知识点2.对list实现类似Java那样的下标循环
for i, value in enumerate(['A', 'B', 'C']):
     print(i, value)





########## 循环练习
# # 1.九九乘法表
row = 1
while row <= 9:
    col = 1
    while col <= row:
        print(f"{row} * {col} = {row * col}",end="\t")
        col += 1
    print("")
    row += 1


# 2.for else
find_name = input()
name_list = ["张婕妤","李陈", "王美人"]
for name in name_list:
    if name ==find_name:
        print("找到了")
        break
else:
    print("无")


# 3.阶乘之和
n = int(input())
result = 0
num = 1 # 不能是0

for i in range(1,n+1):
    num *= i
    result += num
print(result)

a = 9
print(id(a))
a = 8
print(id(a))

# 4,使用迭代查找一个list中最小和最大值，并返回一个tuple：
def findMinAndMax(L):
    if not L:
        return (None, None)
    min_num = L[0]
    max_num = L[0]
    for num in L:
        if num < min_num:
            min_num = num
        if num > max_num:
            max_num = num
    return (min_num, max_num)

# 测试
if findMinAndMax([]) != (None, None):
    print('测试失败!')
elif findMinAndMax([7]) != (7, 7):
    print('测试失败!')
elif findMinAndMax([7, 1]) != (1, 7):
    print('测试失败!')
elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
    print('测试失败!')
else:
    print('测试成功!')

# 不迭代的方法
def findMinAndMax(L):
    if not L:
        return (None, None)
    x = max(L)
    y = min(L)
    return (y,x)

# 测试
if findMinAndMax([]) != (None, None):
    print('测试失败!')
elif findMinAndMax([7]) != (7, 7):
    print('测试失败!')
elif findMinAndMax([7, 1]) != (1, 7):
    print('测试失败!')
elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
    print('测试失败!')
else:
    print('测试成功!')
















