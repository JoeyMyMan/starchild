#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
StarChild Web App Server
为形状识别游戏提供 Web 界面
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

PORT = 8080

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

    def log_message(self, format, *args):
        # 简化日志输出
        print(f"[{self.log_date_time_string()}] {args[0]}")

def start_server():
    # 切换到 WebApp 目录
    webapp_dir = Path(__file__).parent
    os.chdir(webapp_dir)

    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"\n{'='*50}")
        print(f"🌟 星星的孩子 - Web 版已启动!")
        print(f"{'='*50}")
        print(f"\n📱 请在浏览器中访问:")
        print(f"   http://localhost:{PORT}")
        print(f"\n💡 确保 CVModule 服务已在运行:")
        print(f"   http://localhost:1337")
        print(f"\n{'='*50}")
        print(f"按 Ctrl+C 停止服务")
        print(f"{'='*50}\n")

        # 自动打开浏览器
        try:
            webbrowser.open(f'http://localhost:{PORT}')
            print("✅ 已自动打开浏览器")
        except:
            print("⚠️  请手动打开浏览器访问上述地址")

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n👋 服务已停止")

if __name__ == '__main__':
    start_server()
