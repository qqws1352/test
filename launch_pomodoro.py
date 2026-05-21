"""番茄钟桌面启动器 - 无依赖，双击运行即可打开番茄钟"""
import webbrowser
import os

html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pomodoro.html')
webbrowser.open('file:///' + html_path.replace('\\', '/'))
print('番茄钟已在浏览器中打开！')
print('按 Ctrl+C 或关闭此窗口退出。')
try:
    input()
except KeyboardInterrupt:
    pass
