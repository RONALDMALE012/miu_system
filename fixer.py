import os

path = 'templates/base.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("request.resolver_match.url_name=='", "request.resolver_match.url_name == '")
content = content.replace("request.resolver_match.url_name==\"", "request.resolver_match.url_name == \"")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Template fix applied successfully.")
