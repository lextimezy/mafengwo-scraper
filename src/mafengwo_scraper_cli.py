"""统一 CLI：支持两种模式 `requests` 与 `playwright`，并为 requests 模式提供并发与代理选项。"""

from __future__ import annotations

import argparse
import json
import logging
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Optional

import requests

from src.mafengwo_scraper import MafengwoScraper, load_config
from src.mafengwo_scraper_playwright import PlaywrightMafengwoScraper

# 配置日志
logger = logging.getLogger(__name__)


def run_requests_mode(
    start_url: str,
    cfg_path: Optional[str],
    output: str,
    concurrency: int,
    proxy: Optional[str],
    max_items: Optional[int],
):
    """运行 requests 模式（支持并发和代理）"""
    cfg = load_config(cfg_path)
    selectors = cfg.get("selectors") if isinstance(cfg, dict) else None
    delay = (
        cfg.get("delay_seconds", cfg.get("delay", 1.5))
        if isinstance(cfg, dict)
        else 1.5
    )
    timeout = cfg.get("timeout", 15) if isinstance(cfg, dict) else 15
    cfg_max = cfg.get("max_items", 100) if isinstance(cfg, dict) else 100
    max_items = max_items or cfg_max

    scraper = MafengwoScraper(
        selectors=selectors, delay=delay, timeout=timeout, max_items=max_items
    )

    # 获取列表页
    list_html = scraper.fetch(start_url)
    if not list_html:
        logger.error("无法获取起始页面，检查网络或 URL")
        return

    links = scraper.extract_list_links(list_html, start_url)
    links = list(dict.fromkeys(links))  # 去重并保持顺序
    links = links[:max_items]
    logger.info(f"从列表页获取 {len(links)} 个链接")

    lock = threading.Lock()
    headers = dict(scraper.session.headers)
    proxies = None
    if proxy:
        proxies = {"http": proxy, "https": proxy}
        logger.info(f"使用代理: {proxy}")

    def worker(url: str) -> Optional[dict]:
        """工作线程：获取单个页面"""
        s = requests.Session()
        s.headers.update(headers)
        if proxies:
            s.proxies.update(proxies)
        try:
            resp = s.get(url, timeout=timeout)
            if resp.status_code != 200:
                logger.warning(f"获取 {url} 返回 {resp.status_code}")
                return None
            item = scraper.parse_detail(resp.text, url)
            return item
        except Exception as e:
            logger.error(f"处理 {url} 失败: {e}")
            return None
        finally:
            try:
                s.close()
            except Exception:
                pass

    # 并发抓取详情页
    with open(output, "w", encoding="utf-8") as fout:
        with ThreadPoolExecutor(max_workers=max(1, concurrency)) as ex:
            futures = {ex.submit(worker, u): u for u in links}
            completed = 0
            for fut in as_completed(futures):
                item = fut.result()
                if item is None:
                    continue
                with lock:
                    fout.write(json.dumps(item, ensure_ascii=False) + "\n")
                completed += 1
                time.sleep(delay)

    logger.info(f"完成! 共获取 {completed} 个页面")


def run_playwright_mode(
    start_url: str, cfg_path: Optional[str], output: str, max_items: Optional[int]
):
    """运行 Playwright 模式"""
    cfg = load_config(cfg_path)
    selectors = cfg.get("selectors") if isinstance(cfg, dict) else None
    delay = (
        cfg.get("delay_seconds", cfg.get("delay", 1.5))
        if isinstance(cfg, dict)
        else 1.5
    )
    timeout = cfg.get("timeout", 15) if isinstance(cfg, dict) else 15
    cfg_max = cfg.get("max_items", 100) if isinstance(cfg, dict) else 100
    max_items = max_items or cfg_max

    scraper = PlaywrightMafengwoScraper(
        selectors=selectors,
        delay=delay,
        timeout=timeout,
        max_items=max_items,
        headless=True,
    )
    try:
        scraper.crawl(start_url, output)
    finally:
        scraper.close()


def main():
    parser = argparse.ArgumentParser(description="Mafengwo 综合爬虫 CLI")
    parser.add_argument(
        "--mode",
        choices=["requests", "playwright"],
        default="requests",
        help="选择爬取方式",
    )
    parser.add_argument("--start-url", required=True, help="起始列表页 URL")
    parser.add_argument("--config", help="YAML 配置文件（可选）")
    parser.add_argument("--output", default="output.jsonl", help="输出 JSONL 文件")
    parser.add_argument(
        "--concurrency", type=int, default=5, help="并发数（仅对 requests 模式生效）"
    )
    parser.add_argument("--proxy", help="代理 URL，例如 http://127.0.0.1:8080")
    parser.add_argument("--max-items", type=int, help="最大抓取条目数（覆盖 config）")
    parser.add_argument("--log-level", default="INFO", help="日志级别")
    args = parser.parse_args()

    # 配置日志
    logging.basicConfig(level=getattr(logging, args.log_level))

    if args.mode == "requests":
        run_requests_mode(
            args.start_url,
            args.config,
            args.output,
            args.concurrency,
            args.proxy,
            args.max_items,
        )
    else:
        run_playwright_mode(args.start_url, args.config, args.output, args.max_items)


if __name__ == "__main__":
    main()
