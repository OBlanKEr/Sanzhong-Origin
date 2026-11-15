data = {"何意味":324,
        "意味何":234,
        "合味道":42,
        "何日味":42}

print("add添加，help帮助，quit退出，del删除，update更新")
keys = "\n".join(f"{key}"for key in data)
print(f"""已经有了：
{keys}""")
while True:
    search = input("输入关键词")
    if  search == "quit":
        break
    if search == "add":
        name = input("名字")
        text = input("内容")
        data[name] = text
        continue
    if search == "del":
        while True:
            del_text = input("输入要删除的名字，退出此操作输入quit")
            if del_text == "quit":
                break
            if del_text not in data:
                print("库里没有这个")
            else:
                del data[del_text]
                break
        continue
    if search == "help":
        keys = "\n".join(f"{key}"for key in data)
        print(f"""已经有了：
        {keys}""")
        continue
    if search == "update":
        while True:    
            update_key = input("更新什么，退出此操作输入quit")
            if update_key == "quit":
                break
            if update_key in data:
                data[update_key] = input("新内容：")
                continue
            else:
                print("查无此人")
        continue
    if search in data:
        print(data[search])
    else:
        print("查无此人")