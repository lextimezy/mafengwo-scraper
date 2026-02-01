# 贡献指南

感谢您有兴趣为 Mafengwo 爬虫项目做贡献！

## 如何贡献

### 报告问题

- 使用 GitHub Issues 来报告 Bug
- 清晰地描述问题，包括：
  - 期望的行为
  - 实际的行为
  - 重现步骤
  - 你的环境（Python 版本、OS 等）

### 提交改进建议

- 在 Issues 中讨论主要功能
- 提供使用案例和优势说明

### 提交代码

1. Fork 项目仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 开发指南

### 环境设置

```bash
# 克隆仓库
git clone https://github.com/your-username/mafengwo-scraper.git
cd mafengwo-scraper

# 创建虚拟环境
python -m venv .venv
.\.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate     # Linux/Mac

# 安装依赖
pip install -r requirements.txt

# 安装开发工具（可选）
pip install pytest black flake8
```

### 代码规范

- 遵循 PEP 8 风格指南
- 使用类型提示（Type Hints）
- 添加文档字符串（Docstrings）
- 单元测试覆盖新功能

### 运行测试

```bash
# 运行所有测试
python -m pytest tests.py -v

# 运行特定测试
python -m pytest tests.py::TestBaseMafengwoScraper -v

# 显示覆盖率
python -m pytest tests.py --cov=src
```

### 代码检查

```bash
# 检查代码风格
flake8 src/ tests.py

# 格式化代码
black src/ tests.py

# 检查类型
mypy src/
```

### pre-commit（推荐）

项目使用 `pre-commit` 来在提交前自动运行格式化与静态检查（`black`, `isort`, `flake8`, `mypy` 等）。建议在本地安装并启用：

```bash
pip install -r dev-requirements.txt
pre-commit install
# 手动运行一次所有钩子
pre-commit run --all-files
```

如果需要在 CI 中保持一致，已在 `.github/workflows/ci.yml` 中添加相应的 lint/类型检查步骤。

### Codecov 与 Coverage

CI 会生成 `coverage.xml` 并尝试上传到 Codecov。要启用自动上传，请在 GitHub 仓库的 `Settings -> Secrets` 中添加 `CODECOV_TOKEN`（如果使用私有 token）。

示例：

1. 登录 https://codecov.io 并获取仓库 token
2. 在 GitHub 项目页面选择 `Settings -> Secrets and variables -> Actions -> New repository secret`
3. 名称填写 `CODECOV_TOKEN`，值填写 token

上传步骤会在 CI 中使用该 secret；如果未设置，上传将会失败并在 CI 中报告错误。


## 提交清单

在提交 PR 前，请确保：

- [ ] 代码遵循项目的风格指南
- [ ] 代码包含适当的文档
- [ ] 添加或更新了相关的单元测试
- [ ] 所有测试都通过（`pytest tests.py`）
- [ ] 没有引入新的警告或错误
- [ ] 更新了相关文档（README、QUICKSTART 等）
- [ ] 提交信息清晰有意义

## 项目结构

```
mafengwo-scraper/
├── src/
│   ├── __init__.py                  # 包初始化
│   ├── base_scraper.py              # 抽象爬虫类
│   ├── mafengwo_scraper.py          # requests 实现
│   ├── mafengwo_scraper_playwright.py # Playwright 实现
│   └── mafengwo_scraper_cli.py      # CLI 工具
├── tests.py                         # 单元测试
├── README.md                        # 项目文档
├── QUICKSTART.md                    # 快速开始
├── requirements.txt                 # 依赖列表
├── config_example.yaml              # 配置示例
├── setup.py                         # 打包配置
├── LICENSE                          # MIT 许可证
└── .gitignore                       # Git 忽略文件
```

## 主要改进方向

### 短期（v1.1）

- [ ] 增强选择器自动检测
- [ ] 添加更多的错误恢复机制
- [ ] 支持更多网站的爬虫模板

### 中期（v1.2-v1.5）

- [ ] 数据去重和清洗工具
- [ ] 导出到 CSV/Excel/数据库
- [ ] Web UI 监控界面
- [ ] 分布式爬虫支持

### 长期（v2.0+）

- [ ] API 接口
- [ ] 反爬虫对策优化
- [ ] 云端部署支持
- [ ] 机器学习辅助选择器识别

## 问题联系

- 📧 邮件：your-email@example.com
- 💬 讨论：使用 GitHub Discussions

感谢您的贡献！
