---
name: tv-drama-graph
description: 电视剧剧情图谱生成器。将电视剧的剧情梗概或剧本文本转换成可交互的 HTML 图谱，包含人物关系、场景地点、势力组织、事件时间线四大视图。使用场景：(1) 用户提供电视剧剧情文本要求生成图谱；(2) 想把追剧笔记做成可视化交互工具；(3) 分析剧集人物关系网络。触发词：电视剧图谱、剧情图谱、追剧图谱、剧集关系图、剧情可视化、drama graph、剧本图谱。
---

# 电视剧剧情图谱 Skill

把电视剧的剧情梗概/剧本转换成可交互 HTML 图谱。核心思路来自"证据驱动、四视图交互"设计：每条人物/关系/事件都要有集数出处，防止模型凭印象编。

## 触发场景

用户会说这类话：
- "帮我做一个 XX 电视剧的图谱"
- "把这个剧的剧情做成可视化"
- "生成 XX 剧的人物关系图/事件时间线"
- 用户发来一段/多段剧情梗概或剧本，问能否做成图谱

## 核心工作流

### 1. 收集素材（问清楚）

先问明白 3 件事：
- **剧名 + 集数范围**（一集 MVP 快速验证，还是全季/多季）
- **数据源类型**：完整剧本 / 剧情梗概 / 分集介绍（粒度不同产出不同）
- **样例数据**：让用户至少发 1 集的原始文本，先做 MVP 验证效果

### 2. 提取结构化数据

从剧情文本提取七类实体，生成 `data.json`：

- **characters**（人物）：`id/name/role/identity/trait/faction/first_ep/avatar`
- **locations**（地点）：`id/name/icon/type/desc`
- **factions**（势力）：`id/name/type/color/desc`
- **relations**（关系）：`from/to/type/label/color`
- **events**（事件）：`id/ep/title/location/characters/desc/evidence/flag`
- **meta**（元数据）：`title/episode_total/current_episode/episode_title/year/location`

**证据原则**：每个事件必须带 `evidence` 字段（说明来自第几集哪个场景），未在原文提到的信息不要瞎编。

**ID 规则**：人物 P01/P02...，地点 L01...，势力 O01...，事件 E01...；ID 稳定，跨集不变，同一角色即使先出称谓后出姓名也复用同一 ID。

**关系类型着色约定**：
- 亲属：`#e11d48` 红
- 朋友/友好：`#10b981` 绿
- 敌对/冲突：`#dc2626` 深红
- 同伴：`#10b981` 绿
- 师生：`#8b5cf6` 紫
- 警察/追寻：`#3b82f6` 蓝
- 旧识：`#f59e0b` 橙

### 3. 校验数据（必做）

生成 HTML 前先跑验证器，检查引用一致性和证据字段：

```bash
python3 scripts/validate_data.py /path/to/data.json
```

校验人物/地点/势力/关系/事件的 ID 引用是否存在、事件是否带 evidence。有 ❌ 错误必须修复后再生成。

### 4. 生成 HTML

运行脚本注入数据到模板：

```bash
python3 scripts/generate.py \
  --data /path/to/data.json \
  --template assets/template.html \
  --output /path/to/output.html
```

生成的单文件 HTML 包含 6 大视图：
1. **总览** - 统计数字+剧集简介+关键伏笔
2. **人物关系** - D3.js 力导向图，可拖拽/点击
3. **人物** - 卡片视图，头像+身份+特征
4. **地点** - 场景带语义图标
5. **势力** - 组织归属，含成员标签
6. **时间线** - 事件按集数/顺序展示，标注伏笔

### 5. 交付

- 单文件 HTML，浏览器直接打开无需部署
- 通过 `openclaw message send --channel openclaw-weixin --account aed2b6add817-im-bot --target <chat_id> --media <absolute_path>` 发送到用户微信
- 询问反馈，收集下一集/其他剧的素材

## 关键约束

### 数据源粒度决定图谱质量

| 数据源 | 粒度 | 图谱能做到 |
|--------|------|-----------|
| 剧情梗概（每集200-500字） | 事件级 | 主线人物+关键事件（推荐 MVP） |
| 分集详细介绍（每集1-2k字） | 场景级 | 细节人物+场景切换+关系演化 |
| 完整剧本 | 对话级 | 每句对话溯源+精细动作 |

先用梗概做 MVP 让用户确认视觉/交互风格，再决定要不要升级数据源。

### 电视剧特色 vs 小说图谱

- 剧本已经是结构化数据（场景头/对话行/动作行），比小说好处理
- 电视剧有分集边界，时间线天然按 `ep` 分组
- 可以加"剧集进度条"功能——拖到某集只显示该集之前已出现的图谱信息

### 视觉规范

- 深色主题（`--bg:#0f172a`），护眼且高级感
- 主角用 `#f59e0b` 金色高亮，与其他角色区分
- 头像用 emoji（👦👩🧒 等），无需真实照片授权，也不额外占用文件体积
- 移动端自适应（微信内也能看）

### 微信投递约定

发送 HTML 到大师微信必须用 CLI 直发（已验证可靠）：

```bash
openclaw message send --channel openclaw-weixin \
  --account aed2b6add817-im-bot \
  --target 'o9cq80yPGhR7ecQLx0tNtmdgHov0@im.wechat' \
  --media '<absolute_path_to_html>'
```

**绝对路径**，不要用 `~` 或相对路径。

## 迭代方向

- 多集拼接：把每集 data.json 合并成整季图谱，加集数过滤器
- 剧集进度条：拖动到第 N 集只显示当时已出现的人物/关系
- 主题切换：深色/浅色/怀旧色
- 演员照片：允许可选传入真实剧照 URL（注意版权）
- 导出：PNG 截图 / JSON 数据回传

## 参考文件

- `assets/template.html` - HTML 模板（含 D3.js + 6 视图 CSS/JS，包含 `/*__DATA__*/` 占位符）
- `assets/data-example.json` - 《隐秘的角落》第 1 集示例数据（参考格式）
- `scripts/generate.py` - 数据注入+生成器
- `scripts/validate_data.py` - 数据校验器（引用一致性+证据字段检查）
- `references/schema.md` - 完整 JSON 字段说明
- `references/extraction-prompt.md` - 证据优先的剧情提取 Prompt + 多集演化数据设计

## 设计致敬

本 skill 的"证据驱动 + 稳定ID + 防剧透 + 进度演化"设计思路借鉴自开源项目 novel-fan-graph（小说迷图谱，MIT License）。电视剧场景做了适配：章节→剧集、防剧透→按 ep 过滤、新增六视图和剧集进度条方向。
