# GRD-011：NJU SME Beamer 科研页型扩展

沿用 [qby1210/nju_sme_beamer](https://github.com/qby1210/nju_sme_beamer) 的原主题，增加封面与七种科研正文页型。本扩展的 8 页示例由 Codex 在原模板上编写；原仓库提供的是 2 页起点。图表为合成演示数据，算法和推导为教学示例，计划未执行。

## 准备完整工程

在 Skill 根目录运行，目标目录必须尚不存在：

```bash
python3 assets/GRD-011/prepare.py --dest ../my-nju-talk
```

目标应放在 Skill 目录外；也可指定自己项目里的新目录。`prepare.py` 复制本目录的可编辑源码，并从固定上游提交取得四个校院图像，逐一校验 SHA-256。安装 Skill 本身不会下载资源。

多次创建工程或重试中断的下载时，可用 `--cache-dir` 指定同一个缓存目录。每次读取都会检查文件大小和 SHA-256，只下载缺失或校验失败的文件。四个文件均有效时，全程无需联网。缓存请放在 Skill 和新工程目录之外，避免将校院图像打包分发。

```bash
python3 assets/GRD-011/prepare.py --dest ../another-talk --cache-dir "$HOME/.cache/nju-beamer"
```

已有该版本上游资源时，可以用 `--upstream-dir` 离线准备。该选项与 `--cache-dir` 互斥。

```bash
python3 assets/GRD-011/prepare.py --dest ../my-nju-talk --upstream-dir /path/to/nju_sme_beamer
```

准备后进入新工程，运行：

```bash
python3 build.py
python3 build.py main.tex
```

分别生成 `research-demo.pdf`（8 页）与 `main.pdf`（2 页）。需要已有的 Tectonic 或 XeLaTeX；Python 3.10+。依赖缓存齐全后可加 `--offline`。详见 [START-HERE.md](nju-sme-beamer/START-HERE.md)。

## 来源与分发范围

- 上游固定提交：`00d78fd5c404912eebccb0d586b4771df9e19d93`；[资源哈希](upstream-assets.json)。
- 保留原主题色 `#6A005F`、16:9、页眉页脚、校院标识、水印与内容块。
- 公开版包含 MIT 代码、科研页型和准备脚本；原品牌图像及含品牌的预编译 PDF 不随本仓库分发，准备时从上游取得。
- 字体文件、本机路径、私人反馈和构建日志不随公开版分发。
- 保留模板 [MIT 许可](nju-sme-beamer/LICENSE) 和 [来源声明](nju-sme-beamer/THIRD_PARTY.md)。代码许可不授予校院标识的其他权利，也不表示学校认可本扩展。
