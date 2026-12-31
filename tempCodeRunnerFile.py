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