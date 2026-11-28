__version__ = "1.0.0"

LINE = "=" * 58
SUB = "-" * 58

data = {
    "历史第一课": "哈哈",
    "历史第二课": "哈哈哈",
    "历史第三课": "哈哈哈哈",
}

MENU = """  命令：
    help       查看知识库
    添加资料   新增一条
    删除资料   删除已有条目
    更新资料   修改内容
    退出       关闭引擎"""

print(LINE)
print(f"  OBlanKEr Knowledge Engine  v{__version__}")
print("  by OBLanKEr")
print(LINE)
print(f"\n  当前知识库（{len(data)} 条）")
for i, k in enumerate(data, 1):
    print(f"    {i}. {k}")
print()
print(MENU)
print(LINE)

while True:
    search = input("\n  > ").strip()

    if search == "退出":
        print("\n  再见。")
        break

    if not search:
        print("  空输入。请输入命令或资料名。")
        continue

    if search == "help":
        print(f"\n  当前知识库（{len(data)} 条）")
        for i, k in enumerate(data, 1):
            print(f"    {i}. {k}")
        continue

    if search == "添加资料":
        name = input("  名字：").strip()
        if not name:
            print("  名字不能为空。")
            continue
        data[name] = input("  内容：")
        print(f"  已添加：{name}")
        continue

    if search == "删除资料":
        while True:
            name = input("  要删除的名字（quit 取消）：").strip()
            if name == "quit":
                break
            if name not in data:
                print("  没有这个资料。")
                continue
            del data[name]
            print(f"  已删除：{name}")
        continue

    if search == "更新资料":
        while True:
            name = input("  要更新的名字（quit 取消）：").strip()
            if name == "quit":
                break
            if name not in data:
                print("  没有这个资料。")
                continue
            data[name] = input("  新内容：")
            print(f"  已更新：{name}")
        continue

    matches = [k for k in data if search in k]

    if not matches:
        print(f"  没有含「{search}」的资料。")
        continue

    if len(matches) == 1:
        print(SUB)
        print(f"  {matches[0]}")
        print(SUB)
        print(data[matches[0]])
        continue

    print(f"  找到 {len(matches)} 条：")
    for i, k in enumerate(matches, 1):
        print(f"    {i}. {k}")

    pick = input("  看第几个？（quit 取消）：").strip()
    if pick == "quit":
        continue
    if pick.isdigit() and 1 <= int(pick) <= len(matches):
        key = matches[int(pick) - 1]
        print(SUB)
        print(f"  {key}")
        print(SUB)
        print(data[key])
    else:
        print("  没有这个编号。")
