# 测试交互式输入功能
print("测试交互式输入功能")
print("当前目录：", __file__)

# 模拟用户输入
user_input = input("请输入起始章节数（默认1）: ").strip()
if not user_input:
    start_chapter = 1
else:
    try:
        start_chapter = int(user_input)
        if start_chapter < 1:
            print("起始章节数不能小于1，已使用默认值1")
            start_chapter = 1
    except ValueError:
        print("请输入有效的数字，已使用默认值1")
        start_chapter = 1

print(f"起始章节数：{start_chapter}")
print("测试完成！")
input("按任意键退出...")