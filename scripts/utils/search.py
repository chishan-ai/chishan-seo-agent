#!/usr/bin/env python3
"""
search.py — 搜索抽象层，支持 DataForSEO + 降级方案。
所有需要搜索竞争对手的脚本共享此模块。
"""

import os

import requests
from dotenv import load_dotenv

from .config import location_code, language_code

load_dotenv()


def search_google(query, num_results=3):
    """搜索 Google 并返回 top 自然搜索结果。优先使用 DataForSEO，否则降级。"""
    login = os.getenv("DATAFORSEO_LOGIN")
    password = os.getenv("DATAFORSEO_PASSWORD")

    if login and password:
        return _search_dataforseo(query, login, password, num_results)
    else:
        return _search_basic(query, num_results)


def _search_dataforseo(query, login, password, num_results=3):
    """使用 DataForSEO SERP API 获取真实竞争对手数据。"""
    url = "https://api.dataforseo.com/v3/serp/google/organic/live/advanced"
    payload = [{
        "keyword": query,
        "location_code": location_code(),
        "language_code": language_code(),
        "depth": 10,
    }]

    try:
        response = requests.post(
            url,
            auth=(login, password),
            json=payload,
            timeout=30,
        )
        data = response.json()
        results = []
        items = data.get("tasks", [{}])[0].get("result", [{}])[0].get("items", [])
        for item in items[:num_results]:
            if item.get("type") == "organic":
                results.append({
                    "url": item.get("url", ""),
                    "domain": item.get("domain", ""),
                    "title": item.get("title", ""),
                    "description": item.get("description", ""),
                    "rank": item.get("rank_absolute", 0),
                })
        return results
    except Exception as e:
        print(f"  DataForSEO 错误：{e}。降级为基础搜索。")
        return _search_basic(query, num_results)


def _search_basic(query, num_results=3):
    """基础降级方案 — 返回占位结构用于演示。"""
    return [
        {
            "domain": f"competitor-{i+1}.com",
            "title": f"Top result {i+1} for {query}",
            "url": f"https://competitor-{i+1}.com/{query.replace(' ', '-')}",
            "rank": i + 1,
        }
        for i in range(num_results)
    ]
