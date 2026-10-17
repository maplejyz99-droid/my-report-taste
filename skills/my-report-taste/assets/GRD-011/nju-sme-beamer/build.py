#!/usr/bin/env python3
"""Build this Beamer project using an existing Tectonic or XeLaTeX installation."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def find_engine(requested: str) -> tuple[str, str]:
    if requested in ("auto", "tectonic"):
        candidates = [shutil.which("tectonic"), os.environ.get("CODEX_TECTONIC_PATH")]
        candidates += ["/opt/homebrew/bin/tectonic"]
        for candidate in candidates:
            if candidate and os.access(candidate, os.X_OK):
                return "tectonic", candidate
    if requested in ("auto", "xelatex"):
        for candidate in (shutil.which("xelatex"), "/Library/TeX/texbin/xelatex"):
            if candidate and os.access(candidate, os.X_OK):
                return "xelatex", candidate
    raise RuntimeError(f"没有找到 {requested} 编译器；请安装 Tectonic 或 XeLaTeX，或将它加入 PATH。")


def stop_process_group(process: subprocess.Popen) -> None:
    """Stop only this build's group, including TeX child processes."""
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        pass
    try:
        os.killpg(process.pid, 0)
    except ProcessLookupError:
        return
    os.killpg(process.pid, signal.SIGKILL)
    process.wait()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", default="research-demo.tex", help="项目目录内的主 .tex 文件")
    parser.add_argument("--engine", choices=("auto", "tectonic", "xelatex"), default="auto")
    parser.add_argument("--offline", action="store_true", help="Tectonic 仅使用已缓存依赖；XeLaTeX 为本地编译")
    parser.add_argument("--timeout", type=int, default=180, help="每轮编译的最长秒数（默认 180）")
    args = parser.parse_args()
    source = (ROOT / args.source).resolve()
    if not source.is_relative_to(ROOT) or source.suffix != ".tex" or not source.is_file():
        parser.error("source 必须是本项目内已存在的 .tex 文件")
    if args.timeout <= 0:
        parser.error("--timeout 必须大于 0")

    engine, executable = find_engine(args.engine)
    build_parent = ROOT / "build"
    build_parent.mkdir(exist_ok=True)
    # 每次使用新的输出目录，避免失败时把旧 PDF 误判为新结果。
    output = Path(tempfile.mkdtemp(prefix=f"{source.stem}-", dir=build_parent))
    log_path = output / "console.log"
    if engine == "tectonic":
        command = [executable, "-X", "compile", "--untrusted", "--keep-logs", "--outdir", str(output)]
        if args.offline:
            command.append("--only-cached")
        command.append(str(source.relative_to(ROOT)))
        passes = 1  # Tectonic 自动重编译，更新导航与页数。
    else:
        command = [executable, "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
                   "-no-shell-escape", f"-output-directory={output}", str(source.relative_to(ROOT))]
        passes = 2
    print(f"编译器：{executable}\n主文件：{source}\n日志：{log_path}", flush=True)
    with log_path.open("w", encoding="utf-8") as log:
        for _ in range(passes):
            process = subprocess.Popen(command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT,
                                       start_new_session=True)
            try:
                result = process.wait(timeout=args.timeout)
            except (subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
                stop_process_group(process)
                print(f"编译{'超时' if isinstance(exc, subprocess.TimeoutExpired) else '已中断'}；已终止本次进程组。", file=sys.stderr)
                return 124 if isinstance(exc, subprocess.TimeoutExpired) else 130
            if result:
                stop_process_group(process)
                print(log_path.read_text(encoding="utf-8", errors="replace")[-8000:], file=sys.stderr)
                return result
    built_pdf = output / f"{source.stem}.pdf"
    if not built_pdf.is_file():
        raise RuntimeError(f"编译器退出但未生成 PDF；请查看 {log_path}")
    target = ROOT / built_pdf.name
    staged = output / "publish.pdf"
    shutil.copy2(built_pdf, staged)
    os.replace(staged, target)
    print(log_path.read_text(encoding="utf-8", errors="replace")[-3500:])
    print(f"完成：{target}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError) as error:
        print(f"错误：{error}", file=sys.stderr)
        raise SystemExit(1)
