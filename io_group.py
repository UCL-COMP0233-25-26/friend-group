# io_group.py  —— minimal JSON only
import json
from pathlib import Path
from group import mygroup  # 你在 group.py 里定义的字典

def main():
    # 始终相对脚本目录写入，避免 CWD 跑偏
    outdir = (Path(__file__).parent / "data").resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    out_path = outdir / "group.json"

    # 写 JSON
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(mygroup, f, ensure_ascii=False, indent=2, sort_keys=True)

    # 读回校验（满足作业“是否相同”的要求）
    with out_path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)

    assert loaded == mygroup, "读回的数据与原始结构不一致！"
    print(f"OK: JSON 写入并验证成功 -> {out_path}")

if __name__ == "__main__":
    main()
