"""Mafengwo 爬虫包 - 轻量的旅游攻略爬虫框架

模块：
        - base_scraper: 抽象爬虫基类
        - mafengwo_scraper: requests 实现
        - mafengwo_scraper_playwright: Playwright 实现
        - mafengwo_scraper_cli: 统一 CLI

快速开始：
        from src.mafengwo_scraper import MafengwoScraper
        scraper = MafengwoScraper()
        scraper.crawl("https://www.mafengwo.cn/...", "output.jsonl")

或使用 CLI：
        python -m src.mafengwo_scraper_cli --mode requests --start-url "..." --output out.jsonl
"""

__version__ = "1.0.0"
__author__ = "GitHub Copilot"
__description__ = "Lightweight travel guide scraper for Mafengwo"

from src.base_scraper import BaseMafengwoScraper
from src.mafengwo_scraper import MafengwoScraper

__all__ = [
    "BaseMafengwoScraper",
    "MafengwoScraper",
    "__version__",
    "__author__",
]
