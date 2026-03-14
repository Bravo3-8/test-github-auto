# 简单的计算器程序（带有故意 bug）

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # FIX: 添加除零检查
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def main():
    print("简单计算器")
    print("==========")
    
    # 测试用例
    print(f"10 + 5 = {add(10, 5)}")
    print(f"10 - 5 = {subtract(10, 5)}")
    print(f"10 * 5 = {multiply(10, 5)}")
    
    # 这会触发 ZeroDivisionError
    print(f"10 / 0 = {divide(10, 0)}")

if __name__ == "__main__":
    main()
