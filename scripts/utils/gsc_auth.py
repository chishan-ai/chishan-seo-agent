#!/usr/bin/env python3
"""
gsc_auth.py — Google Search Console OAuth 认证抽象层。
所有需要 GSC 访问的脚本共享此模块。
"""

import os
import pickle
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]


def get_gsc_service(token_path=None, secret_file=None):
    """
    获取已认证的 GSC 服务对象。
    首次运行会触发浏览器 OAuth 流程，之后使用缓存的 token。
    """
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build

    if token_path is None:
        token_path = Path("token.pickle")
    else:
        token_path = Path(token_path)

    if secret_file is None:
        secret_file = os.getenv("GSC_CLIENT_SECRET_FILE", "credentials.json")

    creds = None

    if token_path.exists():
        with open(token_path, "rb") as f:
            creds = pickle.load(f)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not Path(secret_file).exists():
                raise FileNotFoundError(
                    f"OAuth 客户端密钥文件未找到：{secret_file}\n"
                    "请按 SETUP.md 指引从 Google Cloud Console 下载 credentials.json"
                )
            flow = InstalledAppFlow.from_client_secrets_file(secret_file, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_path, "wb") as f:
            pickle.dump(creds, f)

    return build("searchconsole", "v1", credentials=creds)
