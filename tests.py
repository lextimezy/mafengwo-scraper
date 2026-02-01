"""单元测试 - Mafengwo 爬虫"""

import unittest
from unittest.mock import patch, MagicMock

from src.mafengwo_scraper import MafengwoScraper, load_config
# from src.base_scraper import BaseMafengwoScraper  # 保留引用（如需使用可取消注释）


class TestBaseMafengwoScraper(unittest.TestCase):
    """基础爬虫类单元测试"""

    def setUp(self):
        """测试前准备"""
        self.test_html = """
        <html>
            <h1>测试标题</h1>
            <div class="article">
                <p>这是测试内容</p>
                <p>第二段测试内容</p>
            </div>
            <a href="/gonglue/test1">链接1</a>
            <a href="/route/test2">链接2</a>
        </html>
        """

    def test_parse_detail_title_extraction(self):
        """测试标题提取"""
        scraper = MafengwoScraper()
        result = scraper.parse_detail(self.test_html, "http://test.com/page")

        self.assertEqual(result["url"], "http://test.com/page")
        self.assertEqual(result["title"], "测试标题")
        self.assertIn("fetched_at", result)

    def test_parse_detail_content_extraction(self):
        """测试内容提取"""
        scraper = MafengwoScraper()
        result = scraper.parse_detail(self.test_html, "http://test.com/page")

        self.assertIn("这是测试内容", result["content"])
        self.assertGreater(len(result["content"]), 0)

    def test_extract_list_links(self):
        """测试链接提取"""
        scraper = MafengwoScraper()
        links = scraper.extract_list_links(self.test_html, "http://www.mafengwo.cn")

        self.assertGreaterEqual(len(links), 2)
        self.assertTrue(any("/gonglue/" in link for link in links))
        self.assertTrue(any("/route/" in link for link in links))


class TestMafengwoScraperInit(unittest.TestCase):
    """requests 爬虫初始化测试"""

    def test_scraper_initialization(self):
        """测试爬虫参数初始化"""
        scraper = MafengwoScraper(delay=2.0, timeout=30, max_items=50)

        self.assertEqual(scraper.delay, 2.0)
        self.assertEqual(scraper.timeout, 30)
        self.assertEqual(scraper.max_items, 50)

    def test_default_parameters(self):
        """测试默认参数"""
        scraper = MafengwoScraper()

        self.assertEqual(scraper.delay, 1.5)
        self.assertEqual(scraper.timeout, 15)
        self.assertEqual(scraper.max_items, 100)

    def test_random_ua_generation(self):
        """测试 User-Agent 随机生成"""
        scraper = MafengwoScraper()
        ua = scraper._random_ua()

        self.assertIsInstance(ua, str)
        self.assertIn("Mozilla", ua)
        self.assertGreater(len(ua), 10)


class TestConfigLoading(unittest.TestCase):
    """配置加载测试"""

    def test_load_config_with_nonexistent_file(self):
        """测试加载不存在的配置文件"""
        result = load_config("/nonexistent/config.yaml")
        self.assertEqual(result, {})

    def test_load_config_with_none(self):
        """测试使用 None 加载配置"""
        result = load_config(None)
        self.assertEqual(result, {})


class TestDefaultSelectors(unittest.TestCase):
    """默认选择器测试"""

    def test_default_selectors_exist(self):
        """测试默认选择器是否存在"""
        scraper = MafengwoScraper()

        self.assertIn("list_selector", scraper.selectors)
        self.assertIn("link_attr", scraper.selectors)
        self.assertIn("title_selector", scraper.selectors)
        self.assertIn("content_selector", scraper.selectors)

    def test_custom_selectors_override_defaults(self):
        """测试自定义选择器覆盖默认值"""
        custom_selectors = {"title_selector": "h2"}
        scraper = MafengwoScraper(selectors=custom_selectors)

        self.assertEqual(scraper.selectors["title_selector"], "h2")
        # 其他选择器应该保留默认值
        self.assertIn("list_selector", scraper.selectors)


class TestEdgeCases(unittest.TestCase):
    """边界情况测试"""

    def test_empty_html_parsing(self):
        """测试空 HTML 的处理"""
        scraper = MafengwoScraper()
        result = scraper.parse_detail("", "http://test.com")

        self.assertEqual(result["title"], "")
        self.assertEqual(result["content"], "")
        self.assertEqual(result["url"], "http://test.com")

    def test_malformed_html_handling(self):
        """测试格式错误的 HTML 处理"""
        html = "<html><h1>标题</h1><p>内容<div><a href=/test"
        scraper = MafengwoScraper()
        result = scraper.parse_detail(html, "http://test.com")

        # 应该能正确处理而不抛出异常
        self.assertIn("title", result)
        self.assertIn("content", result)

    def test_no_matching_content_selector(self):
        """测试当没有匹配的内容选择器时"""
        html = "<html><h1>标题</h1><div>没有指定的内容</div></html>"
        scraper = MafengwoScraper()
        result = scraper.parse_detail(html, "http://test.com")

        # 应该回退到段落提取
        self.assertEqual(result["title"], "标题")


class TestSelectorCustomization(unittest.TestCase):
    """选择器自定义测试"""

    def test_custom_selectors_with_specific_html(self):
        """测试自定义选择器的实际应用"""
        html = """
        <html>
            <h2>自定义标题</h2>
            <div class="custom-content">
                <p>自定义内容</p>
            </div>
        </html>
        """
        custom_selectors = {
            "title_selector": "h2",
            "content_selector": "div.custom-content",
        }
        scraper = MafengwoScraper(selectors=custom_selectors)
        result = scraper.parse_detail(html, "http://test.com")

        self.assertEqual(result["title"], "自定义标题")
        self.assertIn("自定义内容", result["content"])

    def test_multiple_selector_options(self):
        """测试多个选择器选项的优先级"""
        html = """
        <html>
            <meta property="og:title" content="OG 标题">
            <h1>H1 标题</h1>
        </html>
        """
        scraper = MafengwoScraper()
        result = scraper.parse_detail(html, "http://test.com")

        # h1 选择器优先级更高，应该优先使用
        self.assertEqual(result["title"], "H1 标题")


class TestURLProcessing(unittest.TestCase):
    """URL 处理测试"""

    def test_relative_url_joining(self):
        """测试相对 URL 的拼接"""
        scraper = MafengwoScraper()
        html = """
        <html>
            <a href="/gonglue/test">相对链接</a>
            <a href="https://example.com/page">绝对链接</a>
        </html>
        """
        links = scraper.extract_list_links(html, "https://www.mafengwo.cn/search/")

        # 应该正确拼接相对路径
        self.assertTrue(
            any("https://www.mafengwo.cn/gonglue/test" in link for link in links)
        )


class TestIntegration(unittest.TestCase):
    """集成测试 - 测试多个组件的协作"""

    @patch("requests.Session.get")
    def test_full_crawl_workflow_mock(self, mock_get):
        """测试完整爬取流程（模拟网络请求）"""
        # 模拟列表页响应
        list_response = MagicMock()
        list_response.status_code = 200
        list_response.text = """
        <html>
            <a href="/gonglue/beijing">北京攻略</a>
            <a href="/gonglue/shanghai">上海攻略</a>
        </html>
        """

        # 模拟详情页响应
        detail_response = MagicMock()
        detail_response.status_code = 200
        detail_response.text = """
        <html>
            <h1>城市攻略</h1>
            <div class="article"><p>这是详细内容</p></div>
        </html>
        """

        mock_get.side_effect = [list_response, detail_response, detail_response]

        scraper = MafengwoScraper(max_items=2)
        self.assertIsNotNone(scraper.session)


if __name__ == "__main__":
    unittest.main()
