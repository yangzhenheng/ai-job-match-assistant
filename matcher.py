from collections import Counter
from pathlib import Path
import re


STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "岗位", "能力", "负责", "相关", "使用", "具备", "进行", "以及", "可以", "需要"
}

SKILL_TERMS = [
    "python", "fastapi", "flask", "rag", "openai", "faiss", "docker", "linux", "git", "pandas",
    "excel", "pdf", "api", "小程序", "后台", "数据处理", "知识库", "向量", "提示词", "自动化"
]


def tokenize(text: str) -> list[str]:
    words = re.findall(r"[A-Za-z0-9+#.]+|[\u4e00-\u9fff]{2,}", text.lower())
    return [word for word in words if word not in STOPWORDS and len(word) > 1]


def extract_keywords(text: str, limit: int = 20) -> list[str]:
    tokens = tokenize(text)
    skill_hits = [term for term in SKILL_TERMS if term in text.lower()]
    common = [word for word, _ in Counter(tokens).most_common(limit)]
    merged = []
    for word in skill_hits + common:
        if word not in merged:
            merged.append(word)
    return merged[:limit]


def analyze_match(jd_text: str, resume_text: str) -> dict:
    jd_keywords = extract_keywords(jd_text)
    resume_lower = resume_text.lower()
    matched = [word for word in jd_keywords if word.lower() in resume_lower]
    missing = [word for word in jd_keywords if word.lower() not in resume_lower]
    score = round(len(matched) / max(len(jd_keywords), 1) * 100)
    return {"keywords": jd_keywords, "matched": matched, "missing": missing, "score": score}


def build_report(jd_text: str, resume_text: str) -> dict:
    result = analyze_match(jd_text, resume_text)
    suggestions = [
        f"在项目经历中补充 `{term}` 的具体场景、工具和结果。" for term in result["missing"][:6]
    ]
    if result["score"] >= 75:
        suggestions.insert(0, "当前简历与岗位匹配度较高，建议突出可运行项目链接和量化结果。")
    questions = [
        "请介绍你如何搭建一个企业知识库 RAG 问答系统。",
        "如果模型回答不稳定，你会如何排查检索、提示词和数据质量问题？",
        "请说明 Python 处理 Excel/PDF 数据时常见的清洗步骤。",
        "你如何使用 Git、Linux 和 Docker 完成一个 AI 工具的基础部署？",
    ]
    return {**result, "suggestions": suggestions, "questions": questions}


def render_markdown(report: dict) -> str:
    lines = [
        "# AI 岗位匹配报告",
        "",
        f"匹配度：**{report['score']}%**",
        "",
        "## 岗位关键词",
        ", ".join(report["keywords"]),
        "",
        "## 已匹配能力",
        ", ".join(report["matched"]) or "暂无",
        "",
        "## 建议补充",
        *[f"- {item}" for item in report["suggestions"]],
        "",
        "## 面试题",
        *[f"- {item}" for item in report["questions"]],
        "",
    ]
    return "\n".join(lines)


def write_report(jd_path: str, resume_path: str, output_path: str) -> None:
    jd_text = Path(jd_path).read_text(encoding="utf-8")
    resume_text = Path(resume_path).read_text(encoding="utf-8")
    report = build_report(jd_text, resume_text)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(render_markdown(report), encoding="utf-8")
