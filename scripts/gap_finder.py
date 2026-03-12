#!/usr/bin/env python3
"""
gap_finder.py — 连接 Google Search Console，识别缺口区域关键词（可配置位置区间），
生成行动建议，保存 .md 和 .json 报告。
"""

import json
import datetime
from pathlib import Path

from utils import get_gsc_service
from utils.config import (
    gsc_property, lookback_days, gap_zone_min, gap_zone_max, top_keywords,
)


def fetch_gsc_data(service, site_url, days):
    """从 GSC 拉取过去 N 天的查询级数据。"""
    end_date = datetime.date.today()
    start_date = end_date - datetime.timedelta(days=days)

    body = {
        "startDate": start_date.isoformat(),
        "endDate": end_date.isoformat(),
        "dimensions": ["query"],
        "rowLimit": 1000,
        "startRow": 0,
    }

    response = service.searchanalytics().query(siteUrl=site_url, body=body).execute()
    return response.get("rows", [])


def generate_recommendation(keyword, position, impressions, ctr):
    """基于关键词信号生成行动建议。"""
    keyword_lower = keyword.lower()

    if ctr == 0.0:
        rec_type = "NO_PAGE"
        rec = "New article opportunity. No page is capturing clicks for this query. A dedicated post targeting this exact phrase could land page 1 within 30–60 days."
    elif position <= 8 and ctr < 0.03:
        rec_type = "WEAK_TITLE"
        rec = "Update the title and meta description. You're ranking well but not getting clicks — the snippet isn't compelling enough. Add a specific outcome or number to the title."
    elif position > 12 and impressions > 500:
        rec_type = "NO_INTERNAL_LINKS"
        rec = "Add internal links. High impressions but deep ranking suggests the page isn't getting enough internal authority. Add 3–5 links from your highest-traffic posts."
    elif any(word in keyword_lower for word in ["how", "guide", "tutorial", "steps"]):
        rec_type = "STRUCTURAL_ISSUE"
        rec = "Restructure the post. How-to queries reward numbered steps and a clear answer in the first paragraph. If your post buries the process, reorder it."
    elif len(keyword.split()) <= 2:
        rec_type = "NEEDS_HUB"
        rec = "Add a hub page. Short-tail keyword suggests you're ranking for multiple variations without a central article consolidating authority. One hub page can push all variations higher."
    else:
        rec_type = "WEAK_TITLE"
        rec = "Improve content depth. Review the top 3 ranking pages and identify what they cover that you don't. Adding a comparison table or FAQ section often pushes mid-range positions to top 5."

    return rec_type, rec


def run_gap_analysis():
    site_url = gsc_property()
    days = lookback_days()
    zone_min = gap_zone_min()
    zone_max = gap_zone_max()
    top_n = top_keywords()

    print(f"🔍 Connecting to Google Search Console for {site_url}...")
    service = get_gsc_service()

    print(f"📊 Fetching {days}-day ranking data...")
    rows = fetch_gsc_data(service, site_url, days)

    if not rows:
        print("⚠️  No data returned from GSC. Check your site URL and permissions.")
        return

    print(f"✅ Retrieved {len(rows)} keywords. Identifying gap zone (positions {zone_min}–{zone_max})...")

    gap_zone = []
    for row in rows:
        position = row.get("position", 0)
        impressions = row.get("impressions", 0)
        clicks = row.get("clicks", 0)
        ctr = row.get("ctr", 0)
        query = row["keys"][0]

        if zone_min <= position <= zone_max and impressions >= 1:
            rec_type, rec = generate_recommendation(query, position, impressions, ctr)
            gap_zone.append({
                "keyword": query,
                "impressions": int(impressions),
                "position": round(position, 1),
                "clicks": int(clicks),
                "ctr": round(ctr * 100, 1),
                "rec_type": rec_type,
                "recommendation": rec,
            })

    gap_zone.sort(key=lambda x: x["impressions"], reverse=True)
    top_results = gap_zone[:top_n]

    print(f"🎯 Found {len(gap_zone)} gap zone keywords. Top {top_n} saved.")

    # Save JSON
    today = datetime.date.today().isoformat()
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    json_path = reports_dir / f"gap-analysis-{today}.json"
    output_data = {
        "date": today,
        "site_url": site_url,
        "total_gap_keywords": len(gap_zone),
        "top_opportunity": top_results[0] if top_results else None,
        "keywords": top_results,
        "kpis": {
            "total_impressions": sum(r.get("impressions", 0) for r in rows),
            "gap_zone_count": len(gap_zone),
            "avg_position": round(
                sum(r.get("position", 0) for r in rows) / len(rows), 1
            ) if rows else 0,
            "total_clicks": sum(r.get("clicks", 0) for r in rows),
        },
    }

    with open(json_path, "w") as f:
        json.dump(output_data, f, indent=2)

    # Save Markdown
    md_path = reports_dir / f"gap-analysis-{today}.md"
    with open(md_path, "w") as f:
        f.write(f"# Gap Analysis — {site_url}\n")
        f.write(f"**Date:** {today} | **Window:** {days} days | **Gap zone:** positions {zone_min}–{zone_max}\n\n")
        f.write(f"## Summary\n")
        f.write(f"- Total gap zone keywords: {len(gap_zone)}\n")
        f.write(f"- Total impressions (all keywords): {output_data['kpis']['total_impressions']:,}\n")
        f.write(f"- Avg position (all keywords): {output_data['kpis']['avg_position']}\n")
        f.write(f"- Total clicks: {output_data['kpis']['total_clicks']:,}\n\n")

        if top_results:
            f.write(f"## Top Opportunity\n")
            top = top_results[0]
            f.write(f"**\"{top['keyword']}\"** — {top['impressions']:,} impressions, position {top['position']}, {top['ctr']}% CTR\n")
            f.write(f"→ {top['recommendation']}\n\n")

        f.write(f"## Keyword Opportunity Cards (Top {top_n})\n\n")
        for i, kw in enumerate(top_results, 1):
            f.write(f"### {i}. \"{kw['keyword']}\"\n")
            f.write(f"- Impressions: {kw['impressions']:,}\n")
            f.write(f"- Position: {kw['position']}\n")
            f.write(f"- CTR: {kw['ctr']}%\n")
            f.write(f"- Recommendation: {kw['recommendation']}\n\n")

    print(f"\n✅ Reports saved:")
    print(f"   {md_path}")
    print(f"   {json_path}")
    if top_results:
        print(f"\n📋 Top opportunity: \"{top_results[0]['keyword']}\" at position {top_results[0]['position']}")
        print(f"   → {top_results[0]['recommendation']}")
    else:
        print(f"\n📋 No gap zone keywords found in positions {zone_min}–{zone_max}.")

    return output_data


if __name__ == "__main__":
    run_gap_analysis()
