"""Day 01：确认环境、完成第一次 Git 提交。

运行：
    E:\\Application\\anaconda3\\python.exe day01\\hello.py
"""

from datetime import date


def main() -> None:
    today = date.today().isoformat()
    print(f"[{today}] Agent Journey 开始。")
    print("今天的目标：Python 能跑、Git 能用、第一次 commit 完成。")


if __name__ == "__main__":
    main()
