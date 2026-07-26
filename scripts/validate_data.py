#!/usr/bin/env python3
"""
tv-drama-graph 数据验证器
借鉴 novel-fan-graph 的 validate_data.py 设计，校验 data.json 完整性和引用一致性。

Usage:
  python3 validate_data.py <data.json>
"""
import argparse, json, sys, os

def main():
    p = argparse.ArgumentParser(description="Validate TV drama graph data.json")
    p.add_argument('data', help='Path to data.json')
    args = p.parse_args()

    if not os.path.exists(args.data):
        print(f"❌ File not found: {args.data}", file=sys.stderr)
        sys.exit(1)

    with open(args.data, 'r', encoding='utf-8') as f:
        try:
            d = json.load(f)
        except json.JSONDecodeError as e:
            print(f"❌ Invalid JSON: {e}", file=sys.stderr)
            sys.exit(1)

    errors = []
    warnings = []

    # 顶层字段
    for key in ('meta', 'characters', 'locations', 'factions', 'relations', 'events'):
        if key not in d:
            errors.append(f"缺少顶层字段: {key}")

    chars = {c['id'] for c in d.get('characters', [])}
    locs = {l['id'] for l in d.get('locations', [])}
    facs = {f['id'] for f in d.get('factions', [])}

    # 人物ID唯一 + 势力引用
    seen = set()
    for c in d.get('characters', []):
        if c['id'] in seen:
            errors.append(f"人物ID重复: {c['id']}")
        seen.add(c['id'])
        if c.get('faction') and c['faction'] not in facs:
            errors.append(f"人物 {c['id']}({c.get('name')}) 引用了不存在的势力 {c['faction']}")
        for fld in ('name', 'role', 'avatar'):
            if not c.get(fld):
                warnings.append(f"人物 {c['id']} 缺少 {fld}")

    # 关系引用
    for r in d.get('relations', []):
        if r['from'] not in chars:
            errors.append(f"关系 source 不存在: {r['from']}")
        if r['to'] not in chars:
            errors.append(f"关系 target 不存在: {r['to']}")
        if not r.get('label'):
            warnings.append(f"关系 {r['from']}->{r['to']} 缺少 label")

    # 事件引用 + 证据
    for e in d.get('events', []):
        if e.get('location') and e['location'] not in locs:
            errors.append(f"事件 {e['id']} 引用了不存在的地点 {e['location']}")
        for cid in e.get('characters', []):
            if cid not in chars:
                errors.append(f"事件 {e['id']} 引用了不存在的人物 {cid}")
        if not e.get('evidence'):
            warnings.append(f"事件 {e['id']}({e.get('title')}) 缺少 evidence 证据字段（防瞎编原则）")

    # 输出
    print(f"📊 统计: 人物{len(chars)} 地点{len(locs)} 势力{len(facs)} 关系{len(d.get('relations',[]))} 事件{len(d.get('events',[]))}")
    if warnings:
        print(f"\n⚠️  {len(warnings)} 条警告:")
        for w in warnings:
            print(f"   - {w}")
    if errors:
        print(f"\n❌ {len(errors)} 条错误:")
        for e in errors:
            print(f"   - {e}")
        sys.exit(1)
    print("\n✅ 数据校验通过")

if __name__ == '__main__':
    main()
