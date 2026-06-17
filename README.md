# ai-job-match-assistant

AI 岗位匹配与简历优化助手 Demo。输入岗位 JD 和简历文本后，工具会提取岗位关键词、计算技能匹配度、输出简历优化建议，并生成面试题。示例输入为 demo 数据，可替换为真实 JD 和简历。

## 核心功能

- 自动提取岗位关键词
- 分析简历与 JD 的技能匹配度
- 输出简历优化建议
- 自动生成 AI 助理工程师方向面试题
- 支持 Flask 页面和 CLI
- 输出 Markdown 报告

## 技术栈

Python、Flask、正则文本处理、Markdown 报告生成、Git。

## 运行方式

CLI：

```bash
python cli.py --jd samples/sample_jd.txt --resume samples/sample_resume.txt --output outputs/match_report.md
```

Web 页面：

```bash
pip install -r requirements.txt
python app.py
```

打开 `http://127.0.0.1:5000`，粘贴 JD 和简历文本生成报告。

## 岗位匹配能力

该项目体现文本处理、关键词抽取、简历优化逻辑、Flask 后台页面开发和 Markdown 自动报告生成能力，适合展示 AI 助理工程师对招聘场景 AI 工具的落地理解。

## 目录结构

```text
app.py              Flask 页面入口
cli.py              命令行入口
matcher.py          关键词、匹配度和报告生成逻辑
samples/            demo JD 与简历
outputs/            Markdown 分析报告
templates/          页面模板
static/             页面样式
```

## 演示说明

`outputs/match_report.md` 已提供基于 demo JD 和 demo 简历生成的报告，可直接在 GitHub 中预览。
