# 用户管理系统（包含多个 bug）

users = []

def add_user(name, age):
    """添加用户"""
    # BUG 1: 没有检查 name 是否为空
    # BUG 2: 没有检查 age 是否为负数
    user = {
        "name": name,
        "age": age
    }
    users.append(user)
    return f"用户 {name} 已添加"

def get_user(name):
    """获取用户信息"""
    # BUG 3: 如果用户不存在会返回 None，但调用者可能没有处理
    for user in users:
        if user["name"] == name:
            return user
    return None

def delete_user(name):
    """删除用户"""
    # BUG 4: 如果没有找到用户，remove 会抛出 ValueError
    for user in users:
        if user["name"] == name:
            users.remove(user)
            return f"用户 {name} 已删除"
    # 应该返回提示而不是 None
    return None

def list_users():
    """列出所有用户"""
    # BUG 5: 如果没有用户，返回空列表，但应该返回提示信息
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
