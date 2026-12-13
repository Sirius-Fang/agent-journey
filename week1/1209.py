import json

raw = '{"name": "me", "age": 25, "skills": ["python", "git"]}'
data = json.loads(raw)        # 字符串 -> 字典
print(data["name"])           # me
print(data["skills"][1])      # git

text = json.dumps(data, ensure_ascii=False)  # 字典 -> 字符串
print(text)