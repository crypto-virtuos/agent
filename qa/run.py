"""Run one trusted repository skill against local JSON evidence."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1] / ".agents" / "skills"


def validate(value, template, path):
    if type(value) is not type(template):
        raise ValueError(f"{path} 类型应为 {type(template).__name__}")
    if isinstance(value, dict):
        if path in ("inputs.positions", "inputs.balances"):
            for key, item in value.items():
                validate(item, next(iter(template.values())), path + "." + key)
            return
        if value.keys() != template.keys():
            raise ValueError(f"{path} 字段差异 {sorted(value.keys() ^ template.keys())}")
        for key, item in value.items():
            validate(item, template[key], path + "." + key)
    elif isinstance(value, list):
        if path in ("inputs.events[]", "inputs.collateral[]"):
            if len(value) != len(template):
                raise ValueError(f"{path} 记录长度不符")
            for item, spec in zip(value, template):
                validate(item, spec, path + "[]")
        else:
            for item in value:
                validate(item, template[0], path + "[]")
    elif (type(value) is int and value < 0 and path != "inputs.left") or (
            isinstance(value, str) and not value.strip()):
        raise ValueError(f"{path} 取值无效")


def check(name, source):
    base = ROOT / name
    data = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) != {"inputs", "observed"}:
        raise ValueError("需提供 inputs 和 observed")
    template = json.loads((base / "pass.json").read_text(encoding="utf-8"))
    validate(data["inputs"], template["inputs"], "inputs")
    spec = importlib.util.spec_from_file_location(name, base / "check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    expected = module.expected(data["inputs"])
    actual = data["observed"]
    if not isinstance(actual, dict) or actual.keys() != expected.keys():
        raise ValueError("observed 须包含且仅包含 " + ", ".join(expected))
    differences = {}
    for field, target in expected.items():
        observed = actual[field]
        if type(observed) is not type(target) or observed != target:
            differences[field] = {"expected": target, "observed": observed}
    return dict(status="FAIL" if differences else "PASS", expected=expected, differences=differences)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=sorted(f.parent.name for f in ROOT.glob("*/check.py")))
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--negative", action="store_true")
    choice.add_argument("--input", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    source = args.input or ROOT / args.name / ("fail.json" if args.negative else "pass.json")
    report = {"skill": args.name, "source": "custom" if args.input else "demo"}
    try:
        report.update(check(args.name, source))
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        report.update(status="BLOCKED", reason=str(exc))
    text = json.dumps(report, ensure_ascii=False, indent=2)
    print(text)
    if args.report:
        try:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            with args.report.open("x", encoding="utf-8") as output:
                output.write(text + "\n")
        except OSError as exc:
            print(f"无法写入新报告，请检查路径或更换文件名。{exc}", file=sys.stderr)
            return 2
    return {"PASS": 0, "FAIL": 1, "BLOCKED": 2}[report["status"]]


if __name__ == "__main__":
    sys.exit(main())
