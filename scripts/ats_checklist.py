#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ATS 关键词自查清单生成器
给用户一个可勾选的简历投递前检查清单（对标 Jobscan 的 ATS 检测简化版）。
纯本地运行，无网络请求，数据不上传。

用法:
    python scripts/ats_checklist.py [--jd "目标岗位JD文本"] [--out checklist.md]
    python scripts/ats_checklist.py --demo   # 演示模式

输出:
    - 关键词命中自查表（用户手动勾选）
    - 投递前检查清单
"""

import argparse
import re
import sys
from datetime import datetime

# Windows 控制台默认 GBK，无法打印 ☐ 等 Unicode 字符 → 强制 UTF-8
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

# 常见岗位通用硬关键词（按岗位族分组，供提示用）
KEYWORD_BANK = {
    "通用办公": ["Excel", "PPT", "Word", "数据分析", "项目管理", "跨部门协作", "文档撰写"],
    "互联网/产品": ["用户调研", "需求分析", "PRD", "数据驱动", "A/B测试", "埋点", "竞品分析", "迭代"],
    "运营/市场": ["转化率", "ROI", "私域", "用户增长", "内容运营", "活动策划", "渠道", "GMV"],
    "技术": ["Python", "Java", "SQL", "Git", "Linux", "API", "Docker", "测试", "部署"],
    "设计": ["Figma", "Sketch", "用户流程", "设计规范", "组件库", "可用性测试", "视觉", "交互"],
    "销售/商务": ["客户", "成交", "合同", "续约", "商机", "招投标", "CRM", "拜访"],
}

# 简历投递前检查清单（通用）
PRE_SUBMIT_CHECKLIST = [
    "简历文件名是否规范（姓名-岗位-学校/年限，如：张三-产品经理-3年.pdf）",
    "导出格式是否为 PDF（Word 版易乱码，ATS 解析率低）",
    "基本信息是否完整（电话/邮箱/城市/到岗时间）",
    "目标岗位关键词是否在简历前 1/3 出现（HR 只看前 1/3）",
    "每段经历是否有数字支撑（哪怕只是【建议补充】标记）",
    "自我评价是否删掉了空话套话",
    "简历是否针对本岗位定制过（不是海投同一版）",
    "是否有错别字/格式混乱（PDF 预览检查一遍）",
    "时间线是否连贯（无莫名空窗且未说明）",
    "是否通过朗读测试（读起来像真人写的）",
]


def extract_keywords_from_jd(jd: str) -> list:
    """从 JD 文本中粗提候选关键词（英文词/驼峰/常见中文工具词）。"""
    found = set()
    # 英文/技术词
    for m in re.finditer(r"\b[A-Za-z][A-Za-z0-9+#.]{1,20}\b", jd):
        w = m.group()
        if len(w) >= 2 and w.lower() not in {"the", "and", "for", "with", "that", "this"}:
            found.add(w)
    # 常见中文工具/术语（简单扫描关键词库）
    for group, words in KEYWORD_BANK.items():
        for w in words:
            if w.lower() in jd.lower():
                found.add(w)
    return sorted(found)


def main():
    parser = argparse.ArgumentParser(description="ATS 关键词自查清单生成器")
    parser.add_argument("--jd", type=str, default="", help="目标岗位 JD 文本")
    parser.add_argument("--out", type=str, default="", help="输出文件路径（默认打印）")
    parser.add_argument("--demo", action="store_true", help="演示模式")
    args = parser.parse_args()

    if args.demo:
        args.jd = "负责电商平台运营，要求熟悉数据分析、Excel、私域运营，有转化率提升经验，会用 SQL 优先。"

    lines = []
    lines.append("# ATS 投递前自查清单")
    lines.append("")
    lines.append(f"> 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')} · 纯本地生成，数据不上传")
    lines.append("")

    if args.jd.strip():
        kws = extract_keywords_from_jd(args.jd)
        lines.append("## 一、JD 关键词命中自查")
        lines.append("")
        lines.append("对照你的简历，逐条勾选：")
        lines.append("")
        lines.append("| 关键词 | 简历中是否出现 | 位置备注 |")
        lines.append("|---|---|---|")
        for kw in kws:
            lines.append(f"| `{kw}` | ☐ 有 / ☐ 无 | |")
        lines.append("")
        lines.append("> 提示：命中率 < 60% 时，建议针对性补词后再投；只补你真实做过的内容。")
        lines.append("")

    lines.append("## 二、投递前通用检查清单")
    lines.append("")
    for i, item in enumerate(PRE_SUBMIT_CHECKLIST, 1):
        lines.append(f"- [ ] {i}. {item}")
    lines.append("")

    lines.append("## 三、使用说明")
    lines.append("")
    lines.append("1. 这是自查工具，不能替代简历诊断/STAR 改写（用 Skill 完整流水线）。")
    lines.append("2. 关键词命中 ≠ 造假：只补真实经历对应的词。")
    lines.append("3. 全部勾选完成后再投递，能显著减少'石沉大海'。")
    lines.append("")

    output = "\n".join(lines)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"已生成：{args.out}")
    else:
        print(output)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
