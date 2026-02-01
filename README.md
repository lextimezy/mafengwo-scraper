# 马蜂窝（Mafengwo）路由攻略爬虫

## 简介

这是一个轻量的 Python 爬虫项目，用来抓取马蜂窝网站的"路由/攻略"页面并导出为 JSONL。

### 特性

- ✅ 使用 `requests` + `BeautifulSoup` 的快速无头爬虫（默认）
- ✅ 支持 `Playwright` 处理 JavaScript 渲染内容
- ✅ 可配置的 CSS 选择器（`config_example.yaml`）
- ✅ 并发抓取和代理支持
- ✅ 统一 CLI 工具支持多种模式切换
- ✅ 完整的日志记录和错误处理

## 安装

### 基础安装

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\Activate.ps1
# Linux/Mac
source .venv/bin/activate

pip install -r requirements.txt
```

### Playwright 支持（可选）

如需处理 JavaScript 动态加载内容，运行：

```bash
playwright install
```

## 使用方法

### 方式 1：requests 模式（推荐，快速）

```bash
# 基础用法
python -m src.mafengwo_scraper --start-url "https://www.mafengwo.cn/search/s.php?q=攻略"

# 带配置文件
python -m src.mafengwo_scraper --start-url "..." --config config_example.yaml --output out.jsonl
```

### 方式 2：Playwright 模式（JS 渲染）

```bash
python -m src.mafengwo_scraper_playwright --start-url "https://www.mafengwo.cn/search/s.php?q=攻略"
```

### 方式 3：统一 CLI（推荐）

```bash
# requests 模式，并发 8
python -m src.mafengwo_scraper_cli --mode requests \
  --start-url "https://www.mafengwo.cn/search/s.php?q=攻略" \
  --concurrency 8 --output out.jsonl

# Playwright 模式
python -m src.mafengwo_scraper_cli --mode playwright \
  --start-url "https://www.mafengwo.cn/search/s.php?q=攻略" \
  --output out.jsonl
```

## CLI 参数

### requests 模式和爬虫脚本通用参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--start-url` | 起始列表页 URL | 必需 |
| `--config` | YAML 配置文件路径 | 无 |
| `--output` | 输出 JSONL 文件路径 | `output.jsonl` |
| `--max-items` | 最大抓取条目数 | 100 |
| `--log-level` | 日志级别（DEBUG/INFO/WARNING/ERROR） | INFO |

### CLI 特定参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--mode` | 爬虫模式：`requests` 或 `playwright` | `requests` |
| `--concurrency` | 并发数（requests 模式） | 5 |
| `--proxy` | 代理 URL（http://127.0.0.1:8080） | 无 |

## 输出格式

JSONL 格式（每行一个 JSON 对象），包含字段：

```json
{
  "url": "https://www.mafengwo.cn/...",
  "title": "页面标题",
  "content": "页面内容文本...",
  "fetched_at": "2025-02-02T10:30:45.123456Z"
}
```

## 配置文件

编辑 `config_example.yaml` 调整爬虫行为：

```yaml
selectors:
  list_selector: 'a[href*="/gonglue/"], a[href*="/route/"]'  # 列表选择器
  link_attr: href                                              # 链接属性
  title_selector: 'h1'                                         # 标题选择器
  content_selector: 'div.article, div.content'                # 内容选择器

max_items: 100                 # 最大条目数
delay_seconds: 1.5            # 请求延迟（秒）
timeout: 15                   # 超时时间（秒）
```

## 项目结构

```
mafengwo/
├── src/
│   ├── base_scraper.py                  # 基础爬虫类（共享逻辑）
│   ├── mafengwo_scraper.py              # requests 爬虫实现
│   ├── mafengwo_scraper_playwright.py   # Playwright 爬虫实现
│   ├── mafengwo_scraper_cli.py          # 统一 CLI 入口
│   └── __init__.py                      # 包初始化
├── config_example.yaml                   # 配置示例
├── requirements.txt                      # 依赖
└── README.md                             # 本文件
```

## 故障排查

| 问题 | 解决方案 |
|------|--------|
| `ModuleNotFoundError` | 确保在虚拟环境中运行 `pip install -r requirements.txt` |
| Playwright 找不到浏览器 | 运行 `playwright install` 安装浏览器驱动 |
| 获取页面为空 | 检查 URL 是否正确；或使用 Playwright 模式处理 JS 动态加载 |
| 被网站拒绝（403/429） | 增加 `--delay` 延迟参数或使用代理 `--proxy` |
| 编码错误（中文乱码） | 确保终端和文件编码为 UTF-8 |

## 性能优化建议

1. **并发数调整**：根据网络状况调整 `--concurrency`（推荐 5-20）
2. **延迟设置**：增加 `delay_seconds` 以避免被封 IP（建议 1-3 秒）
3. **选择器优化**：针对不同页面调整 CSS 选择器提高准确度
4. **内存优化**：使用流式写入 JSONL，不在内存中存储全部数据

## 注意事项

- ⚠️ 马蜂窝页面结构可能变化，请根据需要调整 CSS 选择器
- ⚠️ 使用代理和延迟参数以尊重服务器（避免被封 IP）
- ⚠️ 请遵守网站 `robots.txt` 和使用条款
- ⚠️ 不要用于商业用途或大规模数据抓取

## 许可证

MIT License

## 更新日志

### v2.0 - 优化版本
- ✨ 重构代码：提取共用基础爬虫类 `BaseMafengwoScraper`
- ✨ 添加日志记录和错误处理
- ✨ 改进 CLI 参数和使用文档
- 🐛 修复 requests 和 Playwright 模式中的重复代码
- 📝 完善配置文件和项目文档

### v1.0 - 初始版本
- 基础 requests 爬虫实现
- Playwright 支持
- 配置文件支持
