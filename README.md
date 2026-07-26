<p align="center">
  <h1 align="center">电视剧剧情图谱 · TV Drama Graph</h1>
  <p align="center">
    把追剧时脑海里的人物关系网，变成可交互的可视化图谱
  </p>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/AgentSkill-Ready-blue?style=flat-square" alt="AgentSkill" />
  <img src="https://img.shields.io/badge/D3.js-v7-f59e0b?style=flat-square&logo=d3.js" alt="D3.js v7" />
  <img src="https://img.shields.io/badge/Python-3.8%2B-green?style=flat-square&logo=python" alt="Python 3.8+" />
  <img src="https://img.shields.io/badge/License-MIT-success?style=flat-square" alt="MIT License" />
</p>

> 人物、关系、地点、势力与事件，随剧情逐集展开。
>
> 把一部电视剧的剧情梗概或剧本，转换成一个可以浏览、回看的交互式知识图谱。

---

## 简介

**电视剧剧情图谱** 是一个 AgentSkill：它把电视剧的剧情梗概/剧本整理成可追溯的「人物—关系—地点—势力—事件—证据」数据，并生成可直接在浏览器打开的交互式图谱。

本项目以《隐秘的角落》第 1 集为示例，提供六大视图：总览、人物关系图、人物卡、地点、势力、事件时间线。

## 特色

- **D3.js 力导向人物关系图**，可拖拽、缩放、点击查看详情
- **六大视图**：总览 / 人物关系 / 人物 / 地点 / 势力 / 事件时间线
- **证据驱动**：每个事件必须带 `evidence` 出处字段，数据验证器会拦截缺证据/引用错误的数据，防止模型凭印象编造
- **稳定 ID**：人物/地点/势力/事件 ID 跨集复用，同一角色即使先出称谓后出真名也用同一 ID
- **单文件 HTML**：浏览器直接打开，无需部署（D3.js 走 CDN）
- **深色主题**，主角金色高亮，关系按类型语义配色
- **移动端自适应**，微信内可直接查看

## 项目结构

```
tv-drama-graph/
├── SKILL.md                      # Skill 工作流、触发词、使用规则
├── assets/
│   ├── template.html             # 六视图交互 HTML 模板（含 /*__DATA__*/ 占位符）
│   └── data-example.json         # 《隐秘的角落》第 1 集示例数据
├── scripts/
│   ├── generate.py               # 数据注入生成器（data.json → HTML）
│   └── validate_data.py          # 数据验证器（引用一致性 + 证据字段检查）
├── references/
│   ├── schema.md                 # data.json 完整字段说明
│   └── extraction-prompt.md      # 证据优先的剧情提取 Prompt + 多集演化设计
└── examples/
    └── yinmi-ep01/               # 《隐秘的角落》第 1 集完整案例
        ├── data.json
        └── yinmi-ep01.html       # 可直接打开的交互案例
```

## 快速开始

需要 Python 3.8+。生成的 HTML 使用 D3.js v7 CDN，首次打开需联网加载 D3.js。

```bash
# 1. 校验数据
python3 scripts/validate_data.py examples/yinmi-ep01/data.json

# 2. 生成 HTML
python3 scripts/generate.py \
  --data examples/yinmi-ep01/data.json \
  --template assets/template.html \
  --output examples/yinmi-ep01/yinmi-ep01.html
```

生成后，用浏览器打开 `examples/yinmi-ep01/yinmi-ep01.html`。

## 工作流

1. **收集素材**：剧名 + 集数范围 + 数据源类型（剧情梗概 / 分集介绍 / 完整剧本）
2. **提取结构化数据**：按 `references/extraction-prompt.md` 提取七类实体到 `data.json`
3. **校验数据**：`validate_data.py` 检查引用一致性和证据字段
4. **生成 HTML**：`generate.py` 注入数据到模板
5. **交付**：单文件 HTML 浏览器直接打开

数据源粒度决定图谱质量：剧情梗概 → 事件级图谱（推荐 MVP）；分集详细介绍 → 场景级；完整剧本 → 对话级。

## 案例规模（《隐秘的角落》第 1 集）

- 人物：12
- 关系：15
- 地点：5
- 势力：4
- 事件：9（关键伏笔：六峰山约定）

## 设计致敬

本项目的「证据驱动 + 稳定 ID + 防剧透 + 进度演化」设计思路，借鉴自开源项目 [novel-fan-graph（小说迷图谱）](https://github.com/LucianaiB2004/novel-fan-graph)。电视剧场景做了适配：章节→剧集、防剧透→按集数过滤、四视图→六视图、新增剧集进度条方向。

## 迭代方向

- 多集拼接：合并每集数据成整季图谱 + 集数过滤器
- 剧集进度条：拖到第 N 集只显示当时已出现的人物/关系
- 亮/暗主题切换 + 记忆
- 可选传入真实剧照 URL（注意版权）

## 开源协议

本项目的原创代码、Skill、模板与脚本使用 [MIT License](LICENSE) 开源。

电视剧原文、剧情、人物与世界观等第三方内容的权利归原权利人所有，仅用于学习、研究与功能演示。
