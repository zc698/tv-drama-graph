# data.json 完整字段说明

## meta（元数据）
```json
{
  "title": "剧名",
  "episode_total": 12,
  "current_episode": 1,
  "episode_title": "集名",
  "year": 2005,
  "location": "剧集主要地点（如宁州）"
}
```

## characters（人物数组）
| 字段 | 类型 | 说明 |
|-----|------|------|
| id | string | 人物唯一ID，如 P01 |
| name | string | 姓名 |
| role | string | 定位（主角/母亲/警察/朋友） |
| identity | string | 身份职业 |
| trait | string | 性格特征 |
| faction | string\|null | 所属势力 ID |
| first_ep | number | 首次出场集数 |
| avatar | string | Emoji 头像 |

## locations（地点数组）
| 字段 | 类型 | 说明 |
|-----|------|------|
| id | string | 地点唯一ID，如 L01 |
| name | string | 地点名 |
| icon | string | Emoji 图标 |
| type | string | 类型（学校/住宅/商业/景区） |
| desc | string | 描述 |

## factions（势力数组）
| 字段 | 类型 | 说明 |
|-----|------|------|
| id | string | 势力唯一ID，如 O01 |
| name | string | 势力名 |
| type | string | 类型（组织/家族企业/公安机关） |
| color | string | 主题色（十六进制） |
| desc | string | 描述 |

## relations（关系数组）
| 字段 | 类型 | 说明 |
|-----|------|------|
| from | string | 源人物 ID |
| to | string | 目标人物 ID |
| type | string | 关系类型 |
| label | string | 显示标签 |
| color | string | 连线颜色 |

**关系类型规范**：
- `亲属` → `#e11d48`
- `友好` → `#10b981`
- `敌对` → `#dc2626`
- `同伴` → `#10b981`
- `师生` → `#8b5cf6`
- `追寻`/`警察` → `#3b82f6`
- `旧识` → `#f59e0b`

## events（事件数组）
| 字段 | 类型 | 说明 |
|-----|------|------|
| id | string | 事件唯一ID，如 E01 |
| ep | number | 集数 |
| title | string | 事件标题 |
| location | string\|null | 发生地点 ID |
| characters | string[] | 参与人物 ID 列表 |
| desc | string | 事件描述 |
| evidence | string | 原文出处（如"第1集家长会场景"） |
| flag | string? | 特殊标记（如"伏笔"） |

## 完整示例

参考 `assets/data-example.json`（《隐秘的角落》第1集）
