# 用户管理系统（所有 bug 已修复）

users = []

def add_user(name, age):
    """添加用户"""
    # FIX 1 & 2: 添加参数验证
    if not name or not isinstance(name, str):
        raise ValueError("用户名不能为空且必须是字符串")
    if not isinstance(age, int) or age < 0:
        raise ValueError("年龄必须是非负整数")
    
    user = {
        "name": name,
        "age": age
    }
    users.append(user)
    return f"用户 {name} 已添加"

def get_user(name):
    """获取用户信息"""
    # FIX 3: 返回更友好的提示
    for user in users:
        if user["name"] == name:
            return user
    return {"error": f"用户 '{name}' 不存在"}

def delete_user(name):
    """删除用户"""
    # FIX 4: 返回明确的错误信息
    for user in users:
        if user["name"] == name:
            users.remove(user)
            return f"用户 {name} 已删除"
    return f"错误：用户 '{name}' 不存在，无法删除"

def list_users():
    """列出所有用户"""
    # FIX 5: 空列表时返回友好提示
    if not users:
        return "暂无用户"
    return users

# 测试代码
if __name__ == "__main__":
    print("用户管理系统测试")
    print("================")
    
    # 测试添加用户
    print(add_user("Alice", 30))
    print(add_user("Bob", 25))
    print(add_user("", -5))  # 这里有 bug：空名字和负数年龄
    
    # 测试获取用户
    user = get_user("Alice")
    print(f"获取用户: {user}")
    
    # 测试获取不存在的用户
    user = get_user("Charlie")  # 返回 None，可能引发问题
    print(f"获取不存在的用户: {user}")
    
    # 测试删除用户
    print(delete_user("Bob"))
    print(delete_user("Charlie"))  # 删除不存在的用户
    
    # 列出所有用户
    print(f"所有用户: {list_users()}")
