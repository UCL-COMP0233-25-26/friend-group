# io_group.py
import argparse
import json
from pathlib import Path

try:
    import yaml  # PyYAML
    _HAS_YAML = True
except Exception:
    _HAS_YAML = False

# 你已有的分组结构：从 group.py 导入
from group import mygroup


def save_json(data, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_yaml(data, path: Path):
    if not _HAS_YAML:
        raise RuntimeError("需要安装 pyyaml 才能保存 YAML：pip install pyyaml")
    path.parent.mkdir(parents=True, exist_ok=True)
    # 使用 safe_dump，保持缩进与 UTF-8
    with path.open("w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=True)


def load_yaml(path: Path):
    if not _HAS_YAML:
        raise RuntimeError("需要安装 pyyaml 才能读取 YAML：pip install pyyaml")
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    parser = argparse.ArgumentParser(description="Save & load mygroup using JSON or YAML, then verify equality.")
    parser.add_argument("--format", choices=["json", "yaml"], default="json",
                        help="选择文件格式：json 或 yaml（默认 json）")
    parser.add_argument("--outdir", default="data", help="输出目录（默认 data/）")
    args = parser.parse_args()

    outdir = Path(args.outdir)
    if args.format == "json":
        out_path = outdir / "group.json"
        save_json(mygroup, out_path)
        loaded = load_json(out_path)
    else:
        if not _HAS_YAML:
            raise RuntimeError("未安装 pyyaml：请先 pip install pyyaml 再用 --format yaml")
        out_path = outdir / "group.yaml"
        save_yaml(mygroup, out_path)
        loaded = load_yaml(out_path)

    # 验证深度相等
    assert loaded == mygroup, "读回来的结构与原始结构不一致！"
    print(f"OK: {args.format.upper()} 循环读写验证通过 -> {out_path.resolve()}")


if __name__ == "__main__":
    main()
