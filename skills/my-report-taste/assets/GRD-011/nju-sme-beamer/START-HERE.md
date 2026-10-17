# NJU SME Beamer：本地科研汇报模板

此目录是可复制的完整工程。保留上游紫色主题、16:9、校院标识、页眉导航、页脚、水印透明度 0.30、球形项目符号和圆角阴影块。原版说明见上游仓库；本扩展的使用方式以本文件为准。

## 编译

使用本机已有的 Tectonic；脚本也支持已安装的 XeLaTeX。Python 需要 3.10 或更高版本。复制本工程后，macOS / Linux 从其上级目录在终端执行：

```sh
cd nju-sme-beamer
python3 build.py
```

生成 `research-demo.pdf`。也可以运行 `make`。首次编译新内容时，Tectonic 会下载所需宏包和字体到自己的缓存；之后可以离线重建当前示例：

```sh
python3 build.py --offline
```

原版两页示例：

```sh
python3 build.py main.tex --offline
```

生成 `main.pdf`。源文件可以使用相对于项目目录的路径，也可以直接从其他工作目录调用 build.py 的绝对路径。无需将主题安装到系统 TeX 目录。

若需要切换到已安装的 XeLaTeX：

```sh
python3 build.py --engine xelatex
```

脚本禁用 shell escape；Tectonic 自动完成必要重编译，XeLaTeX 编译两轮。每轮默认最多 180 秒，可用 `--timeout` 调整。编译输出与日志保存在 `build/` 独立目录；只有成功产生新 PDF 才更新项目根目录中的交付文件。构建失败时根目录的旧 PDF 仍是旧结果，应查看本次日志。

## 如何写自己的汇报

1. 复制整个目录作为一个新工程。
2. 将 `research-demo.tex` 复制为自己的主文件，例如 `my-talk.tex`。
3. 修改标题、姓名、指导老师和日期；按需要调整 section 与 input 顺序。
4. 复用或修改 `slides/` 下的页型，把演示数据换成自己的证据。
5. 执行 `python3 build.py my-talk.tex`，得到 `my-talk.pdf`。

页面入口：

| 页型 | 文件 |
| --- | --- |
| 大图＋结论 | `slides/01-figure.tex` |
| 双栏方法对比 | `slides/02-comparison.tex` |
| 结果与成本表 | `slides/03-results-table.tex` |
| 算法伪代码 | `slides/04-algorithm.tex` |
| 数学推导 | `slides/05-derivation.tex` |
| 研究计划 | `slides/06-research-plan.tex` |
| 参考资料与备查 | `slides/07-references.tex` |

`research-preamble.tex` 复用原始导言区，增加 algpseudocode 和少量辅助命令。算法页使用论文式行号、输入输出、初始化、循环与 return；没有使用浮动 algorithm 容器，以适应 Beamer。

图表用可编辑的 TikZ 坐标绘制。换成真实图片时，可将对应 tikzpicture 替换为 `\includegraphics[width=0.9\textwidth,height=0.48\textheight,keepaspectratio]{figures/result.pdf}`；仍需检查图例、轴标签和结论。包含逐字代码时，使用 `[fragile]` frame。

## 本地适配与来源

- 上游仓库：<https://github.com/qby1210/nju_sme_beamer>
- 固定基线：`00d78fd5c404912eebccb0d586b4771df9e19d93`。
- `nju.sty` 和校院图像保留上游原件；使用 SHA-256 核对。`main.tex` 只增加本地兼容文件的加载，保留原版内容和样式。
- `fonts.tex` 保留字体优先级。回退字体改用 `.otf` 文件名，使 Tectonic 可以按需取得文件，不依赖系统注册字体名。
- `Makefile` 改为调用本地构建脚本，适配现有 Tectonic。
- `local-compat.tex` 精确修正旧版 PGF/dvipdfmx 注册阴影蒙版时的展开顺序，消除内部编号引发的 nullfont 警告，保持阴影外观；新版宏定义不匹配时不做修改。依据 [PGF 上游问题](https://github.com/pgf-tikz/pgf/issues/1167)及上游驱动实现。
- 原始主文件、字体配置与 Makefile 可从上述固定上游提交取得。公开版准备脚本按 SHA-256 核对四个主题图像文件。
- 示例曲线与数值表为演示数据，不能用于论证真实算法性能。数学内容为教学例子；研究计划未执行。

模板代码的 MIT 许可及上游声明见 LICENSE、THIRD_PARTY.md；校院标识权利归原权利人所有。不会因复制代码许可而取得对校院标识的其他授权。

## 验证范围

这套源文件于 2026-10-14 在 macOS ARM64、Homebrew Tectonic 0.16.9 上完成原版 2 页和科研 8 页编译及全页渲染检查。源内容与已验收的本地扩展一致；详细本机日志未随公开版分发。

Tectonic 首次构建需要网络及依赖缓存；`--offline` 只适用于依赖已缓存的环境。新机器上字体回退可能改变换行，应重新编译并检查全部页面。XeLaTeX、Windows、Overleaf 和实际投影设备尚未在这次扩展中验证。
