"""Mafengwo 爬虫 - requests + BeautifulSoup 实现

用法示例:
  python -m src.mafengwo_scraper --start-url "https://www.mafengwo.cn/search/s.php?q=攻略"
"""

from __future__ import annotations

import argparse
import logging
import random
from typing import Optional

import requests
import yaml

from src.base_scraper import BaseMafengwoScraper

# 配置日志
logger = logging.getLogger(__name__)


class MafengwoScraper(BaseMafengwoScraper):
    """使用 requests 的 Mafengwo 爬虫实现"""

    def __init__(
        self,
        selectors: dict | None = None,
        delay: float = 1.5,
        timeout: int = 15,
        max_items: int = 100,
    ):
        super().__init__(
            selectors=selectors, delay=delay, timeout=timeout, max_items=max_items
        )
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": self._random_ua(),
                "Accept-Language": "zh-CN,zh;q=0.9",
            }
        )

    @staticmethod
    def _random_ua() -> str:
        """返回随机 User-Agent"""
        uas = [
            (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0 Safari/537.36"
            ),
            (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0 Safari/537.36"
            ),
            (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.4 Safari/605.1.15"
            ),
        ]
        return random.choice(uas)

    def fetch(self, url: str) -> Optional[str]:
        """获取 URL 内容"""
        try:
            resp = self.session.get(url, timeout=self.timeout)
            if resp.status_code == 200:
                return resp.text
            logger.warning(f"请求 {url} 返回状态码 {resp.status_code}")
            return None
        except requests.RequestException as e:
            logger.error(f"获取 {url} 失败: {e}")
            return None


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
        description="Mafengwo route/攻略 爬虫（requests + BeautifulSoup）"
    )
    parser.add_argument("--start-url", required=True, help="起始列表页 URL")
    parser.add_argument("--config", help="配置文件路径（YAML），可覆盖选择器等")
    parser.add_argument("--output", default="output.jsonl", help="输出 JSONL 文件路径")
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

    scraper = MafengwoScraper(
        selectors=selectors, delay=delay, timeout=timeout, max_items=max_items
    )
    scraper.crawl(args.start_url, args.output)
    logger.info(f"爬虫完成，结果已保存到 {args.output}")


if __name__ == "__main__":
    main()
