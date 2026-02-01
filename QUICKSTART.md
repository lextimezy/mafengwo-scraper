# 快速开始指南

## 安装与配置

### 步骤 1：创建虚拟环境

```bash
cd d:\mafengwo
python -m venv .venv
.\.venv\Scripts\Activate.ps1  # Windows PowerShell
# 或 source .venv/bin/activate  # Linux/Mac
```

### 步骤 2：安装依赖

```bash
pip install -r requirements.txt
# 如需 Playwright 支持
playwright install
```

## 基础用法

### 方式 1：快速开始（requests 模式）

```bash
python -m src.mafengwo_scraper \
  --start-url "https://www.mafengwo.cn/search/s.php?q=北京" \
  --output beijing_guides.jsonl \
  --max-items 20
```

### 方式 2：使用配置文件

```bash
python -m src.mafengwo_scraper \
  --start-url "https://www.mafengwo.cn/search/s.php?q=上海" \
  --config config_example.yaml \
  --output shanghai_guides.jsonl
```

### 方式 3：并发抓取（推荐）

```bash
python -m src.mafengwo_scraper_cli \
  --mode requests \
  --start-url "https://www.mafengwo.cn/search/s.php?q=攻略" \
  --concurrency 8 \
  --output guides.jsonl \
  --max-items 50
```

### 方式 4：处理动态加载内容

```bash
python -m src.mafengwo_scraper_cli \
  --mode playwright \
  --start-url "https://www.mafengwo.cn/search/s.php?q=攻略" \
  --output dynamic_guides.jsonl \
  --max-items 30
```

## 查看结果

```bash
# 查看输出文件
type guides.jsonl | head -n 1  # Windows
cat guides.jsonl | head -n 1   # Linux/Mac

# 格式化查看 JSON
python -m json.tool guides.jsonl | head -n 50
```

## 使用代理

```bash
python -m src.mafengwo_scraper_cli \
  --mode requests \
  --start-url "..." \
  --proxy http://127.0.0.1:8080 \
  --concurrency 5 \
  --output guides.jsonl
```

## 调整爬虫参数

编辑 `config_example.yaml`：

```yaml
# 更改这些参数
delay_seconds: 2.0          # 增加延迟避免被封 IP
timeout: 20                 # 增加超时时间
max_items: 200              # 增加爬取数量

# 自定义 CSS 选择器
selectors:
  list_selector: 'a[href*="/gonglue/"]'  # 调整选择器
```

## 常见问题

### Q: 爬虫速度太慢？
**A**: 增加 `--concurrency` 值（试试 10-20）

### Q: 被网站拒绝（403）？
**A**: 增加 `delay_seconds` 参数，使用代理 `--proxy`

### Q: 页面加载为空？
**A**: 使用 Playwright 模式处理 JavaScript 动态加载

### Q: 中文显示乱码？
**A**: 确保终端编码为 UTF-8

## 运行测试

```bash
python -m unittest tests.py -v
```

## 输出数据格式

每行一个 JSON 对象：

```json
{
  "url": "https://www.mafengwo.cn/gonglue/detail_...",
  "title": "北京5天自由行攻略",
  "content": "位于北京市中心的故宫博物院...",
  "fetched_at": "2025-02-02T10:30:45.123456Z"
}
```

## 下一步

1. 📖 查看 [README.md](README.md) 了解完整文档
2. 📊 查看 [OPTIMIZATION_REPORT.md](OPTIMIZATION_REPORT.md) 了解优化详情
3. 🔧 编辑 `config_example.yaml` 自定义选择器
4. 📝 查看 [tests.py](tests.py) 了解代码实现

## 支持

遇到问题？
- 增加 `--log-level DEBUG` 查看详细日志
- 检查网络连接和代理设置
- 确保依赖已正确安装 (`pip list`)
