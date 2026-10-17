---
stance_mode: factual
primary_recommendation: none
user_decision_status: not_required
---

# 科研页型扩展计划

Communication job: 展示可复制的科研汇报页型，不构造真实研究结论。

Source of truth: 上游 qby1210/nju_sme_beamer，commit 00d78fd5c404912eebccb0d586b4771df9e19d93；用户授权“先把本地编译跑通，保留原来的风格，再补几种常用的科研汇报页面”。数值和曲线为明确标注的演示数据；梯度下降与动量公式为教学示例。

Scope: 独立 research-demo.tex 示例集，8 页；原始 main.tex 两页示例保留。复用原主题、10pt/16:9、字体优先级、水印透明度 0.30、页眉页脚及导航按钮。此处为模板页型展示，无真实论文叙事与试讲时长要求。

Taste: 用户指定的 NJU SME Beamer 原风格；口头演示；不套用其他主题或写入长期品味库。

## S01
- role: main
- page_role: cover
- title: 科研汇报页面示例
- claim: 常用科研页型可在原版主题中直接复用。
- evidence: 原版封面结构与示例集说明。
- next: 大图和结论页。

## S02
- role: main
- page_role: result
- title: 大图与结论：验证损失曲线
- claim: 同页呈现曲线、坐标、比较口径和一句判断。
- evidence: 明确标注的合成曲线；图例同时使用线型区分。
- next: 方法对比页。

## S03
- role: main
- page_role: method
- title: 双栏对比：梯度下降与动量
- claim: 并排比较更新公式和状态需求。
- evidence: 梯度下降与动量的教学公式；不作性能优劣断言。
- next: 实验结果表。

## S04
- role: main
- page_role: result
- title: 结果表：同时报告指标与成本
- claim: 均值、波动和资源成本应在相同口径下比较。
- evidence: 三行虚构结果、单位、方向、均值与标准差、训练设置；显著注明演示数据。
- next: 规范算法页。

## S05
- role: main
- page_role: method
- title: 算法伪代码：动量梯度法
- claim: 算法页保留输入、输出、初始化、循环与返回。
- evidence: algpseudocode 排版的教学算法，与 S03 动量公式一致。
- next: 数学推导页。

## S06
- role: main
- page_role: method
- title: 公式推导：二次目标的下降条件
- claim: 标量二次目标在适当步长下收敛。
- evidence: \(\lambda>0\)、\(0<\eta<2/\lambda\)，aligned 推导和适用范围。
- next: 研究问题与实验计划页。

## S07
- role: main
- page_role: progress
- title: 研究计划：问题、对照与验收
- claim: 计划页应说明研究问题、控制变量和判断依据。
- evidence: 有限的教学实验计划；不声称已经完成实验。
- next: 参考文献与备查页。

## S08
- role: backup
- page_role: reference
- title: 参考资料与复用入口
- claim: 保留来源、版本、文件入口和示例边界。
- evidence: 上游仓库、模板许可、实际本地页型文件；无虚构文献。
- next: 按需复制页型并替换为真实证据。
