#!/usr/bin/env python3
"""
tv-drama-graph 生成器
将 data.json 注入 template.html 生成最终 HTML 图谱。

Usage:
  python3 generate.py --data <data.json> --template <template.html> --output <out.html>
"""
import argparse, json, sys, os

def main():
    p = argparse.ArgumentParser(description="Generate TV drama graph HTML")
    p.add_argument('--data', required=True, help='Path to data.json')
    p.add_argument('--template', required=True, help='Path to template.html')
    p.add_argument('--output', required=True, help='Path to output HTML')
    args = p.parse_args()

    for f in (args.data, args.template):
        if not os.path.exists(f):
            print(f"❌ File not found: {f}", file=sys.stderr)
            sys.exit(1)

    with open(args.data, 'r', encoding='utf-8') as f:
        data_str = f.read()
    try:
        json.loads(data_str)
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in {args.data}: {e}", file=sys.stderr)
        sys.exit(1)

    with open(args.template, 'r', encoding='utf-8') as f:
        tpl = f.read()

    if '/*__DATA__*/' not in tpl:
        print("❌ Template missing /*__DATA__*/ placeholder", file=sys.stderr)
        sys.exit(1)

    out = tpl.replace('/*__DATA__*/', data_str)

    os.makedirs(os.path.dirname(os.path.abspath(args.output)) or '.', exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(out)

    print(f"✅ Generated: {args.output} ({len(out)} bytes)")

if __name__ == '__main__':
    main()
