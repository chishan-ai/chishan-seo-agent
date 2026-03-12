#!/usr/bin/env python3
"""
config.py — 加载并校验 config.yaml 配置文件。
"""

import sys
from pathlib import Path

import yaml


_config = None


def load_config(config_path=None):
    """加载 config.yaml，返回配置字典。"""
    global _config
    if _config is not None and config_path is None:
        return _config

    if config_path is None:
        # 从项目根目录查找 config.yaml
        root = Path(__file__).resolve().parent.parent.parent
        config_path = root / "config.yaml"

    config_path = Path(config_path)
    if not config_path.exists():
        print(f"❌ 配置文件未找到：{config_path}")
        print("   请复制 config.example.yaml 为 config.yaml 并填入你的信息：")
        print("   cp config.example.yaml config.yaml")
        sys.exit(1)

    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    _validate(config)
    _config = config
    return config


def _validate(config):
    """校验必填字段。"""
    required = {
        "site.name": _get_nested(config, "site", "name"),
        "site.url": _get_nested(config, "site", "url"),
        "site.gsc_property": _get_nested(config, "site", "gsc_property"),
    }

    missing = [k for k, v in required.items() if not v]
    if missing:
        print(f"❌ config.yaml 缺少必填字段：{', '.join(missing)}")
        print("   请参考 config.example.yaml 填写完整。")
        sys.exit(1)


def _get_nested(d, *keys):
    """安全获取嵌套字典值。"""
    for key in keys:
        if not isinstance(d, dict):
            return None
        d = d.get(key)
    return d


def get_config(section=None):
    """获取已加载的配置，可选指定 section。"""
    config = load_config()
    if section:
        return config.get(section, {})
    return config


# 便捷访问函数
def site_name():
    return get_config("site").get("name", "")

def site_url():
    return get_config("site").get("url", "")

def gsc_property():
    return get_config("site").get("gsc_property", "")

def audience_primary():
    return get_config("audience").get("primary", "")

def audience_industry():
    return get_config("audience").get("industry", "")

def gap_zone_min():
    return get_config("seo").get("gap_zone_min", 5)

def gap_zone_max():
    return get_config("seo").get("gap_zone_max", 20)

def lookback_days():
    return get_config("seo").get("lookback_days", 90)

def top_keywords():
    return get_config("seo").get("top_keywords", 10)

def high_authority_domains():
    return get_config("competitors").get("high_authority_domains", [])

def location_code():
    return get_config("competitors").get("location_code", 2840)

def language_code():
    return get_config("competitors").get("language_code", "en")

def dashboard_title():
    return get_config("dashboard").get("title", "SEO Intelligence")

def dashboard_primary_color():
    return get_config("dashboard").get("primary_color", "#22d3ee")

def dashboard_footer():
    return get_config("dashboard").get("footer", "SEO Agent — Powered by Claude Code")


if __name__ == "__main__":
    config = load_config()
    print("✅ config.yaml 校验通过！")
    print(f"   站点名称：{site_name()}")
    print(f"   站点 URL：{site_url()}")
    print(f"   GSC 资源：{gsc_property()}")
    print(f"   目标受众：{audience_primary()}")
    print(f"   行业：{audience_industry()}")
    print(f"   缺口区间：{gap_zone_min()}–{gap_zone_max()}")
    print(f"   回溯天数：{lookback_days()}")
    print(f"   仪表盘标题：{dashboard_title()}")
