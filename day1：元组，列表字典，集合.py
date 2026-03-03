# 列表有序，可改变，可重复，
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
fruits.insert(1, "grape")
fruits.pop(3)
print(fruits[0:3])
num = fruits.count("grape")
print(num)
print(fruits.index("orange"))

# 元组有序，不可改变，可重复，月份，坐标
coords = (10, 20)
# coords[0] = 15
x,y = coords
print(x,y)

# 字典无序，key唯一不重复，可改 ，json
student = {"name":"Alice","age": 20, "score": 85}
student["score"] = 90
student["city"] = "BEIjing"
print(student)
print(student["name"])

for key,value in student.items():
    print(f"{key}: {value}") # 输出方式

name = student.get("name")
print(name)

student1 = {"name":"Allen","age": 21, "score": 100}
student.update(student1)
print(student)
student1.clear()
print(student1)

# 集合可改，无序，元素唯一
nums = [1, 2, 2, 3, 4, 4, 5]
print(id(nums))
nums = set(nums)
print(nums)
print(id(nums)) # id会改变，因为采用了“=”
set_a = {1, 2, 3}
set_b = {3, 4, 5}
print(set_a & set_b)
print( set_a | set_b)

# 混合运用
cart = {}
cart = {"apple":2,"banana":1}
# 外层双引号，里层单引号
if "orange" in cart:
    print(f"有橙子，有{cart.get("orange")}个")
else:
    print("没有橙子")
    cart["orange"]=1

product_list =list(cart.keys())
print(product_list)

a = '啊'
b = 'ha'
print(a + b)
print(b * 5)