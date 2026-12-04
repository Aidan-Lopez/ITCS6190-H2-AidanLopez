'print("Hello, World!")' | Set-Content Hello.py
curl.exe -L https://raw.githubusercontent.com/github/gitignore/main/Python.gitignore -o .gitignore
git add Hello.py .gitignore
git commit -m "Fix Hello.py and add Python gitignore"
git push
