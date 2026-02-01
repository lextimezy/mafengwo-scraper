"""基础爬虫类 - 提取公共逻辑以减少代码重复"""

from __future__ import annotations

import json
import time
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Set
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from tqdm import tqdm

DEFAULT_SELECTORS = {
    "list_selector": 'a[href*="/gonglue/"], a[href*="/route/"], a[href*="/travel/"]',
    "link_attr": "href",
    "title_selector": "h1",
    "content_selector": "div.article, div.entry, div.content, div.article-content",
}


class BaseMafengwoScraper(ABC):
    """基础爬虫类，定义通用的数据提取和处理逻辑"""

    def __init__(
        self,
        selectors: dict | None = None,
        delay: float = 1.5,
        timeout: int = 15,
        max_items: int = 100,
    ):
        self.selectors = {**DEFAULT_SELECTORS, **(selectors or {})}
        self.delay = float(delay)
        self.timeout = int(timeout)
        self.max_items = int(max_items)

    @abstractmethod
    def fetch(self, url: str) -> str | None:
        """获取 URL 内容，返回 HTML 字符串或 None"""
        pass

    def extract_list_links(self, html: str, base_url: str) -> List[str]:
        """从列表页面提取链接"""
        soup = BeautifulSoup(html, "lxml")
        sel = self.selectors.get("list_selector")
        raw = soup.select(sel) if sel else []
        links: List[str] = []
        for tag in raw:
            href = tag.get(self.selectors.get("link_attr", "href"))
            if not href:
                continue
            if isinstance(href, (list, tuple)):
                href = href[0] if href else ""
            href = str(href)
            full = urljoin(base_url, href)
            links.append(str(full))
        return links

    def parse_detail(self, html: str, url: str) -> dict:
        """从详情页面解析标题和内容"""
        soup = BeautifulSoup(html, "lxml")

        # 提取标题
        title = None
        title_sel = self.selectors.get("title_selector")
        if title_sel:
            t = soup.select_one(title_sel)
            if t:
                title = t.get_text(strip=True)
        if not title:
            og = soup.select_one('meta[property="og:title"]')
            if og and og.get("content"):
                title = str(og.get("content"))

        # 提取内容
        content_sel = self.selectors.get("content_selector")
        content = ""
        if content_sel:
            block = soup.select_one(content_sel)
            if block:
                content = block.get_text(separator="\n", strip=True)
        if not content:
            # 回退：使用段落
            paragraphs = soup.select("p")
            content = "\n".join(p.get_text(strip=True) for p in paragraphs[:50])

        return {
            "url": url,
            "title": title or "",
            "content": content or "",
            "fetched_at": datetime.utcnow().isoformat() + "Z",
        }

    def crawl(self, start_url: str, output_path: str) -> None:
        """爬虫主函数"""
        seen: Set[str] = set()
        to_visit: List[str] = [start_url]

        pbar = tqdm(total=self.max_items, desc="Collecting")
        with open(output_path, "w", encoding="utf-8") as fout:
            while to_visit and len(seen) < self.max_items:
                list_url = to_visit.pop(0)
                html = self.fetch(list_url)
                time.sleep(self.delay)
                if not html:
                    continue

                links = self.extract_list_links(html, list_url)
                for link in links:
                    if len(seen) >= self.max_items:
                        break
                    if link in seen:
                        continue

                    detail_html = self.fetch(link)
                    time.sleep(self.delay)
                    if not detail_html:
                        seen.add(link)
                        pbar.update(1)
                        continue

                    item = self.parse_detail(detail_html, link)
                    fout.write(json.dumps(item, ensure_ascii=False) + "\n")
                    seen.add(link)
                    pbar.update(1)

            pbar.close()
