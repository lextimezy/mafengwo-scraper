"""Playwright 版本的 Mafengwo 攻略爬虫（用于处理 JS 渲染）

使用前请安装依赖并安装浏览器：
  pip install -r requirements.txt
  playwright install

运行示例：
  python -m src.mafengwo_scraper_playwright --start-url "https://www.mafengwo.cn/search/s.php?q=攻略"
"""

from __future__ import annotations

import argparse
import logging
from typing import Optional

import yaml
from playwright.sync_api import sync_playwright

from src.base_scraper import BaseMafengwoScraper

# 配置日志
logger = logging.getLogger(__name__)


class PlaywrightMafengwoScraper(BaseMafengwoScraper):
    """使用 Playwright 的 Mafengwo 爬虫实现"""

    def __init__(
        self,
        selectors: dict | None = None,
        delay: float = 1.5,
        timeout: int = 15,
        max_items: int = 100,
        headless: bool = True,
    ):
        super().__init__(
            selectors=selectors, delay=delay, timeout=timeout, max_items=max_items
        )
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=headless)

    def close(self) -> None:
        """关闭浏览器和 Playwright"""
        try:
            self.browser.close()
        finally:
            self.playwright.stop()

    def fetch(self, url: str) -> Optional[str]:
        """使用 Playwright 获取 URL 内容"""
        page = self.browser.new_page()
        try:
            page.goto(url, timeout=self.timeout * 1000)
            try:
                page.wait_for_load_state("networkidle", timeout=2000)
            except Exception:
                pass
            return page.content()
        except Exception as e:
            logger.error(f"Playwright 获取 {url} 失败: {e}")
            return None
        finally:
            try:
                page.close()
            except Exception:
                pass


def load_config(path: Optional[str]) -> dict:
    """加载 YAML 配置文件"""
    if not path:
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except (FileNotFoundError, yaml.YAMLError) as e:
        logger.error(f"加载配置文件 {path} 失败: {e}")
        return {}


def main():
    parser = argparse.ArgumentParser(
        description="Mafengwo Playwright 爬虫（处理 JS 渲染）"
    )
    parser.add_argument("--start-url", required=True, help="起始列表页 URL")
    parser.add_argument("--config", help="配置文件路径（YAML）")
    parser.add_argument(
        "--output", default="output_playwright.jsonl", help="输出 JSONL 文件路径"
    )
    parser.add_argument("--max-items", type=int, help="最大抓取条目数（覆盖 config）")
    parser.add_argument("--log-level", default="INFO", help="日志级别")
    args = parser.parse_args()

    # 配置日志
    logging.basicConfig(level=getattr(logging, args.log_level))

    cfg = load_config(args.config)
    selectors = cfg.get("selectors") if isinstance(cfg, dict) else None
    delay = (
        cfg.get("delay_seconds", cfg.get("delay", 1.5))
        if isinstance(cfg, dict)
        else 1.5
    )
    timeout = cfg.get("timeout", 15) if isinstance(cfg, dict) else 15
    max_items = args.max_items or cfg.get("max_items", 100)

    scraper = PlaywrightMafengwoScraper(
        selectors=selectors,
        delay=delay,
        timeout=timeout,
        max_items=max_items,
        headless=True,
    )
    try:
        scraper.crawl(args.start_url, args.output)
        logger.info(f"爬虫完成，结果已保存到 {args.output}")
    finally:
        scraper.close()


if __name__ == "__main__":
    main()
