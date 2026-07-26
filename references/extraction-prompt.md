# 剧情提取 Prompt（证据优先）

借鉴 novel-fan-graph 的证据优先提取思路，用于把剧情梗概/剧本转成 data.json。

## 提取原则

1. **证据优先**：每个事件必须能在原文找到出处，写进 `evidence` 字段（如"第3集商场对峙场景"）。找不到出处的信息宁可不写。
2. **稳定 ID**：人物 P01/地点 L01/势力 O01/事件 E01。同一角色跨集复用同一 ID，即使先出现称谓（"黑衣人"）后出现真名。
3. **按集递增**：`events` 按 `ep` 升序；事件引用的人物/地点必须在该集或之前已出现。
4. **不剧透**：多集图谱时，第 N 集只呈现第 1~N 集已明确揭示的信息。

## 单集提取模板

```
你是电视剧剧情分析师。请从以下第{N}集剧情文本中提取结构化数据。

【输出 JSON】
{
  "characters": [{"id":"P0X","name":"","role":"","identity":"","trait":"","faction":"O0X或null","first_ep":N,"avatar":"emoji"}],
  "locations": [{"id":"L0X","name":"","icon":"emoji","type":"","desc":""}],
  "factions": [{"id":"O0X","name":"","type":"","color":"#hex","desc":""}],
  "relations": [{"from":"P0X","to":"P0X","type":"","label":"","color":"#hex"}],
  "events": [{"id":"E0X","ep":N,"title":"","location":"L0X或null","characters":["P0X"],"desc":"","evidence":"第N集xxx场景","flag":"伏笔(可选)"}]
}

【规则】
- 每个事件必须带 evidence 出处
- 关系着色：亲属#e11d48 友好#10b981 敌对#dc2626 师生#8b5cf6 警察/追寻#3b82f6 旧识#f59e0b
- 只提取本集明确出现的信息，不推断未来剧情
- 剧情伏笔标 flag:"伏笔"

【第{N}集剧情】
{剧情文本}
```

## 多集合并（进阶）

做整季图谱时，为支持"剧集进度条"演化视图，人物可扩展为时间数组（参考 novel-fan-graph）：

```json
{
  "id": "P01",
  "name": "朱朝阳",
  "first_ep": 1,
  "identities": [{"text":"内向中学生","ep":1},{"text":"心思深沉少年","ep":8}],
  "statuses": [{"text":"平静","ep":1},{"text":"卷入事件","ep":3}]
}
```

关系可加 `stages` 记录演化：
```json
{
  "from":"P01","to":"P06","type":"友好",
  "stages":[{"type":"陌生","ep":1},{"type":"朋友","ep":1},{"type":"同盟","ep":5}]
}
```

前端进度条拖到第 N 集时，只显示 `ep <= N` 的身份/状态/关系阶段。

## 验证流程

生成 data.json 后必须跑验证器：
```bash
python3 scripts/validate_data.py <data.json>
```
通过后再 generate.py 生成 HTML。
