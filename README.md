# 简历优化专家

> **Resume Polisher** · `resume-polisher`

六步简历优化：诊断、JD 匹配、STAR 改写、去 AI 味。

*6-step resume optimization: diagnosis, JD matching, STAR rewrite, de-AI.*

---

## 📋 功能简介 / Features

求职简历优化 Skill。输入你的简历文本和目标岗位 JD（可选），自动完成：① 简历多维度诊断评分（结构/关键词/量化/STAR/人味）② JD 关键词与能力项拆解 ③ 简历×JD 匹配度分析并列出缺口 ④ 保真 STAR 重写（只改写表达、不编造经历）⑤ 人味化检查（去除 AI 腔）⑥ 输出优化版简历 + 逐条优化说明报告。支持中文简历，面向应届生/跳槽人群。

## 🚀 快速开始 / Quick Start

1. 阅读 `SKILL.md` 了解完整使用方式
   *Read `SKILL.md` for full usage.*
2. 按需安装依赖（见 SKILL.md 环境要求）
   *Install dependencies as listed in SKILL.md.*
3. 用支持 SKILL.md 的 Agent（Claude Code / Codex / OpenClaw / WorkBuddy / Coze）加载使用
   *Load in any SKILL.md-capable agent (Claude Code / Codex / OpenClaw / WorkBuddy / Coze).*

## 📂 目录结构 / Structure

```
skill-resume-polisher/
├── examples/before-after.md
├── examples/sample-jd.md
├── examples/sample-output-report.md
├── examples/sample-resume.md
├── prompts/01-diagnose.md
├── prompts/02-jd-analyze.md
├── prompts/03-match.md
├── prompts/04-rewrite-star.md
└── ...
```

## ✅ 兼容平台 / Platforms

Claude Code · Codex · OpenClaw · WorkBuddy · Coze

## ⚖️ 合规声明 / Compliance

- 纯本地运行，数据不上传（涉及数据采集时仅公开数据）
  *Runs fully local, no data upload (public data only when scraping).*
- 输出为辅助工具结果，不构成专业/投资/法律意见
  *Output is for assistance only, not professional/investment/legal advice.*
- 请遵守各平台服务条款
  *Respect platform ToS.*

## 📄 License

MIT
