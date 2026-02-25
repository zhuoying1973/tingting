#!/usr/bin/env python3
"""本地运行网页小游戏的 Python 启动脚本。

用法:
    python3 app.py
    python3 app.py --port 8000

然后浏览器打开:
    http://127.0.0.1:<port>
"""

from __future__ import annotations

import argparse
import http.server
import socketserver
from pathlib import Path


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def build_handler(web_root: Path):
    """创建固定静态目录的请求处理器。"""

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(web_root), **kwargs)

    return Handler


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="启动网页小游戏本地服务器")
    parser.add_argument("--host", default="127.0.0.1", help="监听地址，默认 127.0.0.1")
    parser.add_argument("--port", type=int, default=4173, help="监听端口，默认 4173")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    web_root = Path(__file__).resolve().parent
    handler = build_handler(web_root)

    with ReusableTCPServer((args.host, args.port), handler) as httpd:
        print("小游戏服务器已启动")
        print(f"目录: {web_root}")
        print(f"地址: http://{args.host}:{args.port}")
        print("按 Ctrl+C 停止。")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n服务器已停止。")


if __name__ == "__main__":
    main()
