print("Hello, World!")
print('Hello, World!')
#单引号与双引号作用相同

print("He said,'Hello, World!'")
print('He said,"Hello, World!"')
#字符串中含有单/双引号时，使用另一种引号来定义字符串 ？卧槽这咋知道我要说什么

print("\"He said,\'Hello, World!\'\"")
#单双引号同时出现，用反斜杠\转义

print("Hello" +  "World!")
#字符串拼接

print("Python的\\n也用来换行" + " Python的\\t用来缩进")
#1个缩进4个空格

print("""这是一个多行字符串
用来换行输入
可以省略掉\\n""")

name = "Oscar"
print(name)
ex_name = name
name = "calros"
print(name)
print(f"他原来叫{ex_name},现在叫{name}")
#print(f"")用来格式化输出字符串，花括号{}里面的变量会被替换为对应的值

a = 1 + 1
b = 1 - 1
c = 2 * 2
d = 2 / 2
e = 2 // 2  #浮点数除法
f = 2 **2   #指数
print(a,b,c,d,e,f)

#数据类型
#int float str bool NoneType
len('Hello')
print(len('Hello'))
#求字符串长度
print("Hello"[3])
#索引，从0开始

user_age = input("输入你的年龄")
age_after_10_years = int(user_age) + 10
print(f"10年后你的年龄是{age_after_10_years}")
#获取输入数据之后，要用强制类型转换

#BMI= 体重(kg)/身高(m)^2
def BMI(weight, height):
    return weight / height ** 2
weight = float(input("请输入你的体重(kg): "))
height = float(input("请输入你的身高(m): "))
print(f"你的BMI指数是{BMI(weight, height)}")

#逻辑运算：与 或 非  and or not 
#多个逻辑判断中，有一个及以上true，则结果为true，全部为false则结果为false
#not True = False，只能对一个对象运算
#优先级为 not > and > or

#方法与函数
#对象.方法  s.upper()
#函数(变量)  len(s)

list = ["键盘", "鼠标", "显示器"]
print(list)
list.append("主机")
print(list)
list.remove("鼠标")
print(list)
#通过append和remove方法操作列表

print(len(list))
#返回的是元素个数
print(list[0])
list[0] = "耳机"
print(list)

num_list = [2, 90, 36, -8, 0, 1]
print(max(num_list))
print(min(num_list))
print(sorted(num_list))

list = []
list.append("键盘", "键帽") #错误

list.append("键盘")
list.append("键帽")

list.extend(["键盘", "键帽"])
#二者皆可

print(len(list))

#字典：储存键值对儿，key and value
dict = {"name": "Oscar", "age": 18, "gender": "male"}

contact = {"Oscar" : "123456789", 
           "Calros" : "987654321"}
#这里可以缩进
print(contact)
print(contact["Oscar"])
#列表不能作为键，因为键要求不可变，所以引入元组来实现类似功能
tuple = ("name", "age", "gender")
list = ["Oscar", 18, "male"]

contact = {("张伟", 23 ) : "123456789",
           ("张伟", 35 ) : "987654321"}
zhangwei_23_tel = contact[("张伟", 23)]
print(zhangwei_23_tel)
#字典和列表是可变的

contact["张伟47"] = "135792468"
print(contact)
#添加信息至字典

print(("张伟", 23) in contact)
#检测一个键是否在字典中

del contact[("张伟", 23)]
#删除字典中的键值对儿

print(len(contact))


#for 变量名 in 可迭代对象:

#工号对应体温的字典（25个元素）
temperature_dict = {
    "111": 36.7,
    "112": 36.5,
    "113": 36.8,
    "114": 36.9,
    "115": 37.0,
    "116": 36.6,
    "117": 36.4,
    "118": 36.7,
    "119": 36.3,
    "120": 36.5,
    "121": 36.8,
    "122": 37.1,
    "123": 36.6,
    "124": 36.4,
    "125": 36.9,
    "126": 36.7,
    "127": 36.5,
    "128": 36.8,
    "129": 36.6,
    "130": 37.2,
    "131": 36.9,
    "132": 36.5,
    "133": 36.7,
    "134": 36.4,
    "135": 36.6,
}

#temparature_dict.keys()返回所有的键，
#temparature_dict.values()返回所有的值，
#temparature_dict.items()返回所有的键值对儿
abnormal_count = 0  # 计数变量要在循环外初始化，否则每轮都会被重置为 0
for id, temperature in temperature_dict.items():
    if temperature >= 37:
        print(f"工号{id}体温异常，体温为{temperature}℃")
        abnormal_count += 1
print(f"体温异常人数为{abnormal_count}人")

#range(首项，尾项，步长（不填默认为1）)
print(list(range(1,10)))
#尾项不在范围内
for i in range(1, 10, 2):
    print(i)

#写一个等差数列求和公式
first = int(input("输入首项："))
last = int(input("输入尾项（上界，不必在数列中）："))
step = int(input("输入公差："))

if step == 0:
    print("公差不能为 0")
elif (last - first) * step < 0:      # 上界在首项相反方向，走不到
    print("尾项方向与公差相反，数列无法到达")
else:
    n = (last - first) // step + 1       # 项数：不超过 last 的项共有几个
    last_term = first + (n - 1) * step   # 真正的末项
    total = n * (first + last_term) // 2 # 求和公式：(首项+末项)*项数/2
    print(f"数列共 {n} 项，末项为 {last_term}，等差数列的和为：{total}")