"""pytest 配置文件 - 共享测试工具和 fixtures"""

import pytest
import logging
from unittest.mock import MagicMock
from src.mafengwo_scraper import MafengwoScraper

# 配置日志
logging.basicConfig(level=logging.DEBUG)


@pytest.fixture
def mock_scraper():
    """创建 mock 爬虫实例"""
    scraper = MagicMock(spec=MafengwoScraper)
    scraper.delay = 1.5
    scraper.timeout = 15
    scraper.max_items = 100
    return scraper


@pytest.fixture
def sample_html():
    """示例 HTML 内容"""
    return """
    <html>
        <head>
            <title>测试页面</title>
            <meta property="og:title" content="OG 标题">
        </head>
        <body>
            <h1>主标题</h1>
            <div class="article">
                <p>第一段内容</p>
                <p>第二段内容</p>
            </div>
            <div class="entry">
                <p>备用内容</p>
            </div>
            <a href="/gonglue/test1">攻略链接1</a>
            <a href="/route/test2">路由链接2</a>
            <a href="/travel/test3">旅行链接3</a>
        </body>
    </html>
    """


@pytest.fixture
def sample_list_html():
    """示例列表页 HTML"""
    return """
    <html>
        <body>
            <h1>搜索结果</h1>
            <ul class="result-list">
                <li><a href="/gonglue/beijing-travel">北京旅游攻略</a></li>
                <li><a href="/route/shanghai-route">上海路线</a></li>
                <li><a href="/travel/guangzhou">广州游记</a></li>
            </ul>
        </body>
    </html>
    """


@pytest.fixture(scope="session")
def test_config():
    """测试配置"""
    return {
        "selectors": {
            "list_selector": 'a[href*="/gonglue/"], a[href*="/route/"]',
            "title_selector": "h1",
            "content_selector": "div.article",
        },
        "delay_seconds": 0.1,  # 测试用的快速延迟
        "timeout": 5,
        "max_items": 10,
    }


# pytest 钩子函数
def pytest_configure(config):
    """pytest 启动前配置"""
    # 注册自定义标记
    config.addinivalue_line("markers", "unit: 单元测试")
    config.addinivalue_line("markers", "integration: 集成测试")
    config.addinivalue_line("markers", "slow: 慢速测试")


def pytest_collection_modifyitems(config, items):
    """修改收集的测试项"""
    for item in items:
        # 自动标记所有测试为 unit
        if "integration" not in item.keywords:
            item.add_marker(pytest.mark.unit)
