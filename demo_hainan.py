#!/usr/bin/env python3
"""
海南旅游攻略爬虫 - 演示脚本
演示如何使用本项目的爬虫功能
"""

import time
import json
from src.mafengwo_scraper import MafengwoScraper, load_config

# 创建示例配置
config = {
    "selectors": {
        "list_selector": 'a[href*="/gonglue/"], a[href*="/route/"]',
        "link_attr": "href",
        "title_selector": "h1",
        "content_selector": "div.article, div.entry, div.content, div.article-content",
    },
    "delay_seconds": 2.0,  # 增加延迟
    "timeout": 20,
    "max_items": 10,
}

# 使用不同的 URL 尝试
urls = [
    "https://www.mafengwo.cn/gonglue/",  # 直接访问攻略页面
    "https://www.mafengwo.cn/route/",  # 路线页面
]

print("=" * 70)
print("海南旅游攻略爬虫 - 演示")
print("=" * 70)

for i, url in enumerate(urls, 1):
    print(f"\n[{i}] 尝试 URL: {url}")
    print("-" * 70)

    try:
        # 创建爬虫实例
        scraper = MafengwoScraper(
            selectors=config.get("selectors"),
            delay=config.get("delay_seconds", 1.5),
            timeout=config.get("timeout", 15),
            max_items=config.get("max_items", 10),
        )

        # 获取页面
        print(f"正在获取页面...")
        html = scraper.fetch(url)

        if html:
            print(f"✓ 成功获取页面 ({len(html)} 字符)")
            time.sleep(config.get("delay_seconds", 1.5))

            # 提取链接
            print(f"正在提取攻略链接...")
            links = scraper.extract_list_links(html, url)
            print(f"✓ 提取了 {len(links)} 个链接")

            if links:
                # 只处理前3个链接作为演示
                print(f"\n前3个链接:")
                for j, link in enumerate(links[:3], 1):
                    print(f"  {j}. {link}")

                    # 获取详情页
                    print(f"  正在获取详情...")
                    detail_html = scraper.fetch(link)
                    if detail_html:
                        time.sleep(config.get("delay_seconds", 1.5))
                        item = scraper.parse_detail(detail_html, link)
                        print(f"  ✓ 标题: {item['title'][:50]}...")
                        print(f"  ✓ 内容长度: {len(item['content'])} 字符")
                    else:
                        print(f"  ✗ 获取详情失败")

                break  # 成功获取，不需要尝试其他 URL
        else:
            print(f"✗ 获取页面失败")
            print(f"  提示: 网站可能要求更多延迟或需要浏览器渲染")

    except Exception as e:
        print(f"✗ 出错: {e}")

print("\n" + "=" * 70)
print("演示完成")
print("\n提示:")
print("1. 如果 requests 模式失败，可尝试使用 Playwright 模式:")
print("   python -m src.mafengwo_scraper_cli --mode playwright ...")
print("\n2. 增加 --delay-seconds 参数以避免被限流")
print("\n3. 使用 --proxy 参数配置代理")
print("=" * 70)
