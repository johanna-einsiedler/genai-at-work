# Split extraction, a trial — AI Empowers the Teaching Reconstruction of “Introduction to Information Technology”: Practice Based on DeepSeek (19c9c16cc882)

Four passes run 2026-11-17 23:39 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 58,686 input and 58,156 output tokens, about $0.82. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Introduction to Information Technology course | Students were assigned to a control group with traditional teaching or an experimental group with a DeepSeek-empowered teaching model. During the course, they completed a smart campus IoT project and virtual-real lab practices. The paper also reports several post-tests and longitudinal measures without the AI in use, which are not listed as estimands here: cutting-edge technology term recognition test accuracy, final exam average score, cutting-edge technology and basic theory question score rates, subsequent professional course GPA, technical competition award rate, and starting salary gap. | Students from 4 applied undergraduate universities | p. 5 ✓ “通过分层抽样选取四川、甘肃两地 4 所应用型本科院校的 1268 名学生，按自然班级分为实验组(n = 672)与对照组(n = 596)。” |
| T2 | Teacher course preparation | Teachers' course preparation time using the DeepSeek dynamic knowledge transfer path was compared to traditional preparation. | Teachers in the pilot | p. 6 ✓ “试点数据显示，新路径下学生的技术前沿认知准确率提升 58%，教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” |
| T3 | University A pilot project | A University A pilot project where students optimized a campus facial recognition system using the virtual-real integration model. | University A students and institution | p. 4 ✗ “实体课堂则聚焦复杂问题解决，如 A 大学将“校园人脸识别系统优化”设为学期项目” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Traditional teaching model | Control group students | 596 | p. 5 ✓ “按自然班级分为实验组(n = 672)与对照组(n = 596)。” | p. 5 ✓ “通过分层抽样选取四川、甘肃两地 4 所应用型本科院校的 1268 名学生，按自然班级分为实验组(n = 672)与对照组(n = 596)。” |
| T1 | T1 |  |  | DeepSeek Model | DeepSeek-empowered teaching model (dynamic knowledge update, virtual-real integration practice, personalized growth tracking) | Experimental group students | 672 | p. 5 ✓ “按自然班级分为实验组(n = 672)与对照组(n = 596)。” | p. 5 ✓ “通过分层抽样选取四川、甘肃两地 4 所应用型本科院校的 1268 名学生，按自然班级分为实验组(n = 672)与对照组(n = 596)。” |
| C2 | T2 | yes | no_ai_prior | Traditional Preparation | Traditional course preparation | Teachers in the pilot |  |  | p. 6 ✓ “试点数据显示，新路径下学生的技术前沿认知准确率提升 58%，教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” |
| T2 | T2 |  |  | DeepSeek Preparation | DeepSeek dynamic knowledge transfer path | Teachers in the pilot |  |  | p. 6 ✓ “试点数据显示，新路径下学生的技术前沿认知准确率提升 58%，教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” |
| C3 | T3 | yes | no_ai_prior | Traditional Physical Lab | Pure physical entity training without virtual-real integration | University A students and institution |  |  | p. 4 ✗ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%，学生系统设计能力达标率从 41%提升至 68%。” |
| T3 | T3 |  |  | Virtual-Real Integration | Virtual-real integration training framework based on DeepSeek | University A students and institution |  |  | p. 4 ✗ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%，学生系统设计能力达标率从 41%提升至 68%。” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | 系统部署成功率 | % | up | performance | pass_rate | productivity_quality | worker | 实体操作 | p. 7 ✗ “这种分层设计既保留了虚拟训练的安全性，又通过实体操作使学生的系统部署成功率从 52%提升至 89%。” |
| O2 | 故障率 | % | down | performance | error_count | productivity_quality | worker | 实训操作统计 | p. 7 ✗ “三阶架构使实验组故障率降至 8.6%，显著低于对照组的 43%，证明渐进式训练能有效降低操作风险。” |
| O3 | 系统架构设计得分 | 分 | up | performance | rating | productivity_quality | worker | 智慧校园物联网系统实战项目评分 | p. 8 ✗ “实验组学生在系统架构设计的平均得分为 4.3 分(满分 5 分)，对照组为 3.1 分” |
| O4 | 故障诊断效率得分 | 分 | up | performance | rating | productivity_quality | worker | 智慧校园物联网系统实战项目评分 | p. 8 ✗ “在故障诊断效率方面，实验组学生平均得分为 4.1 分(满分 5 分)，对照组为 2.8 分” |
| O5 | 技术预见力得分 | 分 | up | performance | rating | productivity_quality | worker | 智慧校园物联网系统实战项目评分 | p. 8 ✗ “技术预见力方面，实验组学生平均得分为 4.0 分(满分 5 分)，对照组为 2.5 分” |
| O6 | 跨学科协作得分 | 分 | up | performance | rating | productivity_quality | worker | 智慧校园物联网系统实战项目评分 | p. 8 ✓ “跨学科协作 4.2 ± 0.5 3.4 ± 0.7 0.003 Git 协作提交频次、文档规范性” |
| O7 | 虚拟阶段调试方案尝试次数 | 次 | up | behaviour |  | other | worker | 虚拟环境操作日志 | p. 8 ✗ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)” |
| O8 | 实体阶段错误率 | % | down | performance | error_count | productivity_quality | worker | 实体操作日志统计 | p. 8 ✗ “但其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” |
| O9 | 课程满意度 | % | up | subjective |  | secondary_outcome | worker | 调查问卷 | p. 8 ✗ “在学习体验质量方面，实验组课程满意度达 93%，而对照组仅为 68%” |
| O10 | 教师备课周均耗时 | 小时 | down | performance | duration | productivity_time | worker | 试点数据统计 | p. 6 ✗ “教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64。” |
| O11 | 设备运维成本 | % | down | performance | other | other | output | 实验室管理统计 | p. 4 ✗ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%” |
| O12 | 系统设计能力达标率 | % | up | performance | pass_rate | productivity_quality | worker | 学期项目评估 | p. 4 ✗ “学生系统设计能力达标率从 41%提升至 68%。” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In Introduction to Information Technology course, DeepSeek Model versus Control on 系统部署成功率, for full sample. | p. 7 ✗ “这种分层设计既保留了虚拟训练的安全性，又通过实体操作使学生的系统部署成功率从 52%提升至 89%。” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Introduction to Information Technology course, DeepSeek Model versus Control on 故障率, for full sample. | p. 7 ✗ “三阶架构使实验组故障率降至 8.6%，显著低于对照组的 43%，证明渐进式训练能有效降低操作风险。” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In Introduction to Information Technology course, DeepSeek Model versus Control on 系统架构设计得分, for full sample. | p. 8 ✗ “实验组学生在系统架构设计的平均得分为 4.3 分(满分 5 分)，对照组为 3.1 分，差异 1.2 分” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3 | In Introduction to Information Technology course, DeepSeek Model versus Control on 故障诊断效率得分, for full sample. | p. 8 ✗ “在故障诊断效率方面，实验组学生平均得分为 4.1 分(满分 5 分)，对照组为 2.8 分，差异 1.3 分” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3 | In Introduction to Information Technology course, DeepSeek Model versus Control on 技术预见力得分, for full sample. | p. 8 ✗ “技术预见力方面，实验组学生平均得分为 4.0 分(满分 5 分)，对照组为 2.5 分，差异 1.5 分。” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3 | In Introduction to Information Technology course, DeepSeek Model versus Control on 跨学科协作得分, for full sample. | p. 8 ✗ “实验组学生的成绩显著领先，表 3 展示了实验组和对照组的能力发展维度对比情况。” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In Introduction to Information Technology course, DeepSeek Model versus Control on 虚拟阶段调试方案尝试次数, for full sample. | p. 8 ✗ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 4 | In Introduction to Information Technology course, DeepSeek Model versus Control on 实体阶段错误率, for full sample. | p. 8 ✗ “但其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  |  | In Introduction to Information Technology course, DeepSeek Model versus Control on 课程满意度, for full sample. | p. 8 ✗ “在学习体验质量方面，实验组课程满意度达 93%，而对照组仅为 68%” |
| E10 | T2 | T2 vs C2 | O10 | full sample |  | ai_vs_no_ai |  |  | In Teacher course preparation, DeepSeek Preparation versus Traditional Preparation on 教师备课周均耗时, for full sample. | p. 6 ✓ “试点数据显示，新路径下学生的技术前沿认知准确率提升 58%，教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64。” |
| E11 | T3 | T3 vs C3 | O11 | full sample |  | ai_vs_no_ai |  |  | In University A pilot project, Virtual-Real Integration versus Traditional Physical Lab on 设备运维成本, for full sample. | p. 4 ✗ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%” |
| E12 | T3 | T3 vs C3 | O12 | full sample |  | ai_vs_no_ai |  |  | In University A pilot project, Virtual-Real Integration versus Traditional Physical Lab on 系统设计能力达标率, for full sample. | p. 4 ✗ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%，学生系统设计能力达标率从 41%提升至 68%。” |

## b. The exhibits as printed

### Table 1 (p. 3) — Table 1. Comparison of the pros and cons of mode types 表 1. 模式类型的优劣对比

Cells found on the page: 5/5 (table_cells).

| 模式类型 | 技术载体 | 优势 | 局限性 | 典型研究 |
|---|---|---|---|---|
| 自适应学习 | Knewton/Aleks | 精准诊断知识盲点 | 依赖结构化题库 | 文献[9] |
| 虚拟仿真 | Labster/PhET | 高风险实验安全模拟 | 硬件成本高昂 | 文献[10] |
| 学习分析 | Moodle/xAPI | 实时监测学习行为 | 数据解释主观性强 | 文献[11] |
| 大模型赋能 | GPT-4/DeepSeek | 自然语言交互能力 | 存在幻觉(Hallucination)风险 | 文献[12] |

### Table 2 (p. 5) — Table 2. Sampling distribution characteristics of experimental data 表 2. 实验样本分布特征

Cells found on the page: 16/16 (table_cells).

| 特征维度 | 实验组 n = 627 | 对照组 n = 596 | χ2/t | p |
|---|---|---|---|---|
| 性别(男:女) | 412:206 | 367:299 | 0.18 | 0.672 |
| 生源地(城镇:农村) | 483:189 | 425:171 | 0.05 | 0.823 |
| 前期课程成绩(μ ± α) | 82.3 ± 6.7 | 81.9 ± 7.2 | 1.04 | 0.298 |
| 院校类型(重点:普通) | 336:336 | 298:298 | 0 | 1 |

### Table 3 (p. 8) — Table 3. Comparison of capability development dimensions 表 3. 能力发展维度对比

Cells found on the page: 14/14 (table_cells).

| 能力维度 | 实验组得分 (均值 ± 标准差) | 对照组得分 (均值 ± 标准差) | p 值 | 评分标准示例 |
|---|---|---|---|---|
| 系统架构设计 | 4.3 ± 0.6 | 3.1 ± 0.9 | <0.001 | 模块化、扩展性、容错设计 |
| 故障诊断效率 | 4.1 ± 0.7 | 2.8 ± 1.0 | <0.001 | 平均修复时间(MTTR) ≤ 15 分钟 |
| 技术预见力 | 4.0 ± 0.8 | 2.5 ± 1.1 | <0.001 | 技术选型的前瞻性(如选用 K8s) |
| 跨学科协作 | 4.2 ± 0.5 | 3.4 ± 0.7 | 0.003 | Git 协作提交频次、文档规范性 |

*Notes:* 评分标准：由3 名指导教师进行盲评，采用5 分制(1 = 未达标，5 = 卓越)，组内评分一致性ICC = 0.86 (高信度) 数据来源：学生在“智慧校园物联网系统”项目中的真实表现记录(代码仓库、设计文档、操作日志)。

### Table 4 (p. 8) — Table 4. Error rate at entity stage 表 4. 实体阶段的错误率

Cells found on the page: 4/4 (table_cells).

| 组别 | 操作总次数 | 错误次数(定义) |
|---|---|---|
| 实验组 | 300 次 | 设备宕机、配置丢失等严重错误(21 次) |
| 对照组 | 300 次 | 同类错误(63 次) |

### Figure 1 (p. 4) — Figure 1. Trinity teaching model 图 1. 三位一体教学模式

The figure illustrates the trinity teaching model.

### Figure 2 (p. 5) — Figure 2. Traditional knowledge transmission pathways 图 2. 传统知识传递路径

The figure illustrates the traditional knowledge transmission pathways.

### Figure 3 (p. 6) — Figure 3. Intelligent dynamic knowledge transfer path 图 3. 智能动态知识传递路径

The figure illustrates the intelligent dynamic knowledge transfer path.

### Figure 4 (p. 6) — Figure 4. The three-stage training framework of virtual-real integration 图 4. 虚实融合的实训三阶架构

The figure outlines the three-stage training framework of virtual-real integration.

### Figure 5 (p. 7) — Figure 5. Multi-dimensional verification framework of teaching effectiveness 图 5. 教学效果多维度验证框架

The figure details the multi-dimensional verification framework of teaching effectiveness.

### Numbers stated in the text

- p. 2 ✓ “2016 年后，学习分析技术的兴起标志着教育进入数据驱动阶段，Baker 等[4]利用 Knewton 平台构建的自适应系统，通过项目反应理论动态推荐学习内容，使学习效率提升 23%。” — Effect of an adaptive system on learning efficiency
- p. 3 ✗ “为应对知识碎片化挑战，《计算机应用基础》课程采用模块化设计与微认证体系，使课程完成率从 58%提升至 81% [7]。” — Course completion rate before and after redesign
- p. 3 ✗ “国内深圳某中学引入智能教学系统，实时分析学生学习数据，教学效率提高 20%，学生成绩明显提升。” — Increase in teaching efficiency using a smart system
- p. 4 ✗ “试点班级数据显示，该模式下学生对前沿技术的认知准确率较传统教学提升 58%，且 83%的学生反馈“课程内容与行业趋势高度契合”。” — Improvement in accuracy and student feedback percentage
- p. 4 ✗ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%，学生系统设计能力达标率从 41%提升至 68%。” — Reduction in maintenance cost and improvement in passing rate
- p. 4 ✓ “备课阶段，教师通过 DeepSeek 的“教学策略生成器”快速获取跨学科资源(如用生物信息学案例讲解数据处理)，教学设计效率提升 45%；” — Increase in teaching design efficiency
- p. 5 ✓ “通过分层抽样选取四川、甘肃两地 4 所应用型本科院校的 1268 名学生，按自然班级分为实验组(n = 672)与对照组(n = 596)。” — Sample size for experimental and control groups
- p. 6 ✗ “式(1)的计算结果表明，教材与产业需求的“剪刀差”达到 3.2 年。” — Gap in years between textbook content and industry needs
- p. 6 ✓ “其中实验组 672 人，正确人数 589 人，错误人数83 人；对照组正确人数 317 人，错误人数 295 人。” — Distribution of correct and incorrect answers between groups
- p. 6 ✓ “试点数据显示，新路径下学生的技术前沿认知准确率提升 58%，教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” — Teacher preparation time reduction and efficiency improvement
- p. 6 ✗ “实验组的前沿技术认知准确率 84.6%显著高于对照组 51.8%，证明动态知识传递系统有效缓解了教学内容滞后问题。” — Cognition accuracy comparison between experimental and control groups
- p. 7 ✓ “统计结果显示，实验组故障次数58 次，正常次数614 次；对照组故障次数215 次，正常次数285 次，总故障率约 23.3%。” — Operational failure and success counts for both groups
- p. 7 ✗ “这种分层设计既保留了虚拟训练的安全性，又通过实体操作使学生的系统部署成功率从 52%提升至 89%。” — Increase in system deployment success rate
- p. 7 ✗ “三阶架构使实验组故障率降至 8.6%，显著低于对照组的 43%，证明渐进式训练能有效降低操作风险。” — Comparison of error rates between groups
- p. 7 ✓ “实验组在期末考试中展现出全方位优势，平均成绩达 85.4 分(满分 100)，较对照组的 72.1 分提升18.4%。” — Final exam score comparison between groups
- p. 8 ✗ “实验组学生在系统架构设计的平均得分为 4.3 分(满分 5 分)，对照组为 3.1 分，差异 1.2 分；” — Average score in system architecture design by group
- p. 8 ✗ “在故障诊断效率方面，实验组学生平均得分为 4.1 分(满分 5 分)，对照组为 2.8 分，差异 1.3 分；” — Average score in fault diagnosis efficiency by group
- p. 8 ✗ “技术预见力方面，实验组学生平均得分为 4.0 分(满分 5 分)，对照组为 2.5 分，差异 1.5 分。” — Average score in technology foresight by group
- p. 8 ✓ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)，但其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” — Comparison of debugging attempts and subsequent physical error rates
- p. 9 ✗ “教师反馈指出：“过去只能通过考试成绩猜测学生问题，现在系统直接告诉我‘32%的学生在指针概念上存在混淆’，指导效率提升了 4 倍。”” — Efficiency improvement in teaching guidance and student diagnosis
- p. 9 ✓ “结构方程模型显示，教学模式重构对长期竞争力的标准化路径系数为 0.61 (p < 0.001)，解释方差达 37%。” — SEM path coefficient and explained variance for long-term competitiveness
- p. 9 ✓ “实证研究表明，基于DeepSeek的动态知识传递系统能够将教学内容与行业实践的同步周期从 3.2 年缩短至 2.1 天，学生在前沿技术认知准确率上实现 58%的提升” — Summary of effects on synchronization cycle and cognition accuracy

## c. The estimates mapped to the estimands

### E1 — In Introduction to Information Technology course, DeepSeek Model versus Control on 系统部署成功率, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Comparison of system deployment success rates |  | 52 |  |  | 89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “这种分层设计既保留了虚拟训练的安全性，又通过实体操作使学生的系统部署成功率从 52%提升至 89%。” |  |

*Why est_E1 is the main estimate:* Reported in the main text as the primary result for system deployment success.

### E2 — In Introduction to Information Technology course, DeepSeek Model versus Control on 故障率, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | text | Comparison of operational error rates between groups |  | 43 |  |  | 8.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “三阶架构使实验组故障率降至 8.6%，显著低于对照组的 43%，证明渐进式训练能有效降低操作风险。” |  |

*Why est_E2 is the main estimate:* Reported in the main text as the primary result for operational error rate.

### E3 — In Introduction to Information Technology course, DeepSeek Model versus Control on 系统架构设计得分, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 3, col 对照组得分 (均值 ± 标准差), row 系统架构设计 | Comparison of system architecture design score |  | 3.1 | 0.9 |  | 4.3 | 0.6 |  | 1.2 | 1.2 | mean_difference |  |  |  |  | <0.001 |  |  | p. 8 ✓ “系统架构设计 \| 4.3 ± 0.6 \| 3.1 ± 0.9 \| <0.001 \| 模块化、扩展性、容错设计” | p. 8 ✗ “实验组学生在系统架构设计的平均得分为 4.3 分(满分 5 分)，对照组为 3.1 分，差异 1.2 分；” |

*Why est_E3 is the main estimate:* Reported in the main table analyzing capability development.

### E4 — In Introduction to Information Technology course, DeepSeek Model versus Control on 故障诊断效率得分, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 3, col 对照组得分 (均值 ± 标准差), row 故障诊断效率 | Comparison of fault diagnosis efficiency score |  | 2.8 | 1.0 |  | 4.1 | 0.7 |  | 1.3 | 1.3 | mean_difference |  |  |  |  | <0.001 |  |  | p. 8 ✓ “故障诊断效率 \| 4.1 ± 0.7 \| 2.8 ± 1.0 \| <0.001 \| 平均修复时间(MTTR) ≤ 15 分钟” | p. 8 ✗ “在故障诊断效率方面，实验组学生平均得分为 4.1 分(满分 5 分)，对照组为 2.8 分，差异 1.3 分；” |

*Why est_E4 is the main estimate:* Reported in the main table analyzing capability development.

### E5 — In Introduction to Information Technology course, DeepSeek Model versus Control on 技术预见力得分, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 3, col 对照组得分 (均值 ± 标准差), row 技术预见力 | Comparison of technology foresight score |  | 2.5 | 1.1 |  | 4.0 | 0.8 |  | 1.5 | 1.5 | mean_difference |  |  |  |  | <0.001 |  |  | p. 8 ✓ “技术预见力 \| 4.0 ± 0.8 \| 2.5 ± 1.1 \| <0.001 \| 技术选型的前瞻性(如选用 K8s)” | p. 8 ✗ “技术预见力方面，实验组学生平均得分为 4.0 分(满分 5 分)，对照组为 2.5 分，差异 1.5 分。” |

*Why est_E5 is the main estimate:* Reported in the main table analyzing capability development.

### E6 — In Introduction to Information Technology course, DeepSeek Model versus Control on 跨学科协作得分, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 3, col 对照组得分 (均值 ± 标准差), row 跨学科协作 | Comparison of interdisciplinary collaboration score |  | 3.4 | 0.7 |  | 4.2 | 0.5 |  |  |  |  |  |  |  |  | 0.003 |  |  | p. 8 ✓ “跨学科协作 \| 4.2 ± 0.5 \| 3.4 ± 0.7 \| 0.003 \| Git 协作提交频次、文档规范性” |  |

*Why est_E6 is the main estimate:* Reported in the main table analyzing capability development.

### E7 — In Introduction to Information Technology course, DeepSeek Model versus Control on 虚拟阶段调试方案尝试次数, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | text | Comparison of debugging attempts in virtual stage |  | 4.3 |  |  | 15.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✗ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)” |  |

*Why est_E7 is the main estimate:* Reported in the main text as a primary result for virtual stage attempts.

### E8 — In Introduction to Information Technology course, DeepSeek Model versus Control on 实体阶段错误率, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 4, col 错误次数(定义), row 实验组 | Comparison of entity stage error rate | 300 | 21 |  | 300 | 7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✗ “实验组 \| 300 次 \| 设备宕机、配置丢失等严重错误(21 次)” | p. 8 ✓ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)，但其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” |

*Why est_E8 is the main estimate:* Reported in the main table tracking error rate at the physical stage.

### E9 — In Introduction to Information Technology course, DeepSeek Model versus Control on 课程满意度, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Comparison of course satisfaction |  | 68 |  |  | 93 |  |  |  |  |  |  |  |  |  | < 0.001 | χ2 = 45.2 |  | p. 8 ✓ “在学习体验质量方面，实验组课程满意度达 93%，而对照组仅为 68%，χ2 = 45.2，p < 0.001” |  |

*Why est_E9 is the main estimate:* Reported in the main text as a primary result for course satisfaction.

### E10 — In Teacher course preparation, DeepSeek Preparation versus Traditional Preparation on 教师备课周均耗时, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Comparison of teacher preparation time per week |  | 14.2 |  |  | 5.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✗ “教师备课周均耗时从 14.2 小时降至 5.1 小时” |  |

*Why est_E10 is the main estimate:* Reported in the main text as a primary finding regarding teacher course preparation efficiency.

### E11 — In University A pilot project, Virtual-Real Integration versus Traditional Physical Lab on 设备运维成本, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Comparison of maintenance cost using virtual-real integration |  |  |  |  |  |  |  | 72% | -72 | percent_change | percent |  |  |  |  |  |  | p. 4 ✗ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%” |  |

*Why est_E11 is the main estimate:* Reported in the main text as a primary result for maintenance cost.

### E12 — In University A pilot project, Virtual-Real Integration versus Traditional Physical Lab on 系统设计能力达标率, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | text | Comparison of system design capability pass rate |  | 41 |  |  | 68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✗ “学生系统设计能力达标率从 41%提升至 68%。” |  |

*Why est_E12 is the main estimate:* Reported in the main text as a primary result for system design capability.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "other" [proposed: quasi-experiment] (p. 5 ✗) |
| identification_strategy | "regression_adjustment" (p. 5 ✗) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✗) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1268 (p. 5 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: teaching reconstruction and effectiveness] (p. 3 ✗) |
| focus_topic_secondary | ["productivity"] (p. 9 ✓) |
| focus_dimension | ["supply"] (p. 3 ✗) |
| study_notes | "The paper reports a quasi-experiment across 4 universities in China, studying a DeepSeek-empowered teaching model." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Introduction to Information Technology course" |
| task_label | "other" [proposed: academic coursework] (p. 3 ✗) |
| soc_major_group | "15" (p. 3 ✗) |
| task_structure | "open_ended" (p. 8 ✗) |
| task_embodiment | "co_present" (p. 4 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "对照组" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✗) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "Traditional teaching model" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "DeepSeek Model" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "实验组" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✗) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "DeepSeek-empowered teaching model (dynamic knowledge update, virtual-real integration practice, personalized growth tracking)" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Teacher course preparation" |
| task_label | "other" [proposed: lesson planning] (p. 4 ✗) |
| soc_major_group | "25" (p. 4 ✗) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 6 ✗) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Traditional Preparation" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "教师" (p. 4 ✗) |
| sample_population_type | "professionals_in_domain" (p. 4 ✗) |
| sample_expertise | "expert" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Traditional course preparation" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "DeepSeek Preparation" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "教师" (p. 4 ✗) |
| sample_population_type | "professionals_in_domain" (p. 4 ✗) |
| sample_expertise | "expert" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | null (p. 6 ✓) |
| arm_description | "DeepSeek dynamic knowledge transfer path" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "University A pilot project" |
| task_label | "programming" (p. 4 ✗) |
| soc_major_group | "15" (p. 4 ✗) |
| task_structure | "open_ended" (p. 4 ✗) |
| task_embodiment | "co_present" (p. 4 ✗) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Traditional Physical Lab" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "学生" (p. 4 ✗) |
| sample_population_type | "students" (p. 4 ✗) |
| sample_expertise | "intermediate" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Pure physical entity training without virtual-real integration" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Virtual-Real Integration" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "学生" (p. 4 ✗) |
| sample_population_type | "students" (p. 4 ✗) |
| sample_expertise | "intermediate" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 4 ✗) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Virtual-real integration training framework based on DeepSeek" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✗) |

## The assembled record and its checks

3 task(s), 6 arm(s), 24 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 82/130.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | 系统部署成功率 | full sample |  | reference | ✓ |  | 52 |  |  |  |  | text |
| T1 | T1 | C | 系统部署成功率 | full sample |  | main | ✓ |  | 89 |  |  |  |  | text |
| T1 | C |  | 故障率 | full sample |  | reference | ✓ |  | 43 |  |  |  |  | text |
| T1 | T1 | C | 故障率 | full sample |  | main | ✓ |  | 8.6 |  |  |  |  | text |
| T1 | C |  | 系统架构设计得分 | full sample |  | reference | ✓ |  | 3.1 | 0.9 |  |  |  | Table 3, col 对照组得分 (均值 ± 标准差), row 系统架构设计 |
| T1 | T1 | C | 系统架构设计得分 | full sample |  | main | ✓ |  | 4.3 | 0.6 | 1.2 |  | <0.001 | Table 3, col 对照组得分 (均值 ± 标准差), row 系统架构设计 |
| T1 | C |  | 故障诊断效率得分 | full sample |  | reference | ✓ |  | 2.8 | 1.0 |  |  |  | Table 3, col 对照组得分 (均值 ± 标准差), row 故障诊断效率 |
| T1 | T1 | C | 故障诊断效率得分 | full sample |  | main | ✓ |  | 4.1 | 0.7 | 1.3 |  | <0.001 | Table 3, col 对照组得分 (均值 ± 标准差), row 故障诊断效率 |
| T1 | C |  | 技术预见力得分 | full sample |  | reference | ✓ |  | 2.5 | 1.1 |  |  |  | Table 3, col 对照组得分 (均值 ± 标准差), row 技术预见力 |
| T1 | T1 | C | 技术预见力得分 | full sample |  | main | ✓ |  | 4.0 | 0.8 | 1.5 |  | <0.001 | Table 3, col 对照组得分 (均值 ± 标准差), row 技术预见力 |
| T1 | C |  | 跨学科协作得分 | full sample |  | reference | ✓ |  | 3.4 | 0.7 |  |  |  | Table 3, col 对照组得分 (均值 ± 标准差), row 跨学科协作 |
| T1 | T1 | C | 跨学科协作得分 | full sample |  | main | ✓ |  | 4.2 | 0.5 |  |  | 0.003 | Table 3, col 对照组得分 (均值 ± 标准差), row 跨学科协作 |
| T1 | C |  | 虚拟阶段调试方案尝试次数 | full sample |  | reference | ✓ |  | 4.3 |  |  |  |  | text |
| T1 | T1 | C | 虚拟阶段调试方案尝试次数 | full sample |  | main | ✓ |  | 15.2 |  |  |  |  | text |
| T1 | C |  | 实体阶段错误率 | full sample |  | reference | ✓ | 300 | 21 |  |  |  |  | Table 4, col 错误次数(定义), row 实验组 |
| T1 | T1 | C | 实体阶段错误率 | full sample |  | main | ✓ | 300 | 7 |  |  |  |  | Table 4, col 错误次数(定义), row 实验组 |
| T1 | C |  | 课程满意度 | full sample |  | reference | ✓ |  | 68 |  |  |  |  | text |
| T1 | T1 | C | 课程满意度 | full sample |  | main | ✓ |  | 93 |  |  |  | < 0.001 | text |
| T2 | C2 |  | 教师备课周均耗时 | full sample |  | reference | ✓ |  | 14.2 |  |  |  |  | text |
| T2 | T2 | C2 | 教师备课周均耗时 | full sample |  | main | ✓ |  | 5.1 |  |  |  |  | text |
| T3 | C3 |  | 设备运维成本 | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C3 | 设备运维成本 | full sample |  | main | ✓ |  |  |  | 72% |  |  | text |
| T3 | C3 |  | 系统设计能力达标率 | full sample |  | reference | ✓ |  | 41 |  |  |  |  | text |
| T3 | T3 | C3 | 系统设计能力达标率 | full sample |  | main | ✓ |  | 68 |  |  |  |  | text |

### Checks: 51 failing, 9 warnings

- **fail** `study.research_design` quote_not_found: quote not found in the PDF text (p. 5): "教育准实验研究的设计逻辑源于现实教学场景中难以实现完全随机分组的客观限制。……本研究采用非等效对照组前测– 后测设计。"
- **fail** `study.identification_strategy` quote_not_found: quote not found in the PDF text (p. 5): "为控制混杂变量，采用协方差分析调整学生前期《信息技术导论》课程成绩差异"
- **fail** `study.data_source` quote_not_found: quote not found in the PDF text (p. 5): "本研究采用非等效对照组前测– 后测设计。"
- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 3): "探索信息技术基础课程从“工具应用”到“思维建构”的转型可能，为人工智能赋能学科教学提供实证范式。"
- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 3): "探索信息技术基础课程从“工具应用”到“思维建构”的转型可能"
- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 3): "《信息技术导论》课程"
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 3): "《信息技术导论》课程"
- **fail** `tasks[0].task_structure` quote_not_found: quote not found in the PDF text (p. 8): "“智慧校园物联网系统” 实战项目。"
- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 4): "实体课堂则聚焦复杂问题解决"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "虚拟环境中...实体实验室"
- **fail** `tasks[0].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "应用型本科院校"
- **fail** `tasks[0].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 5): "四川、甘肃"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "应用型本科院校"
- **fail** `tasks[0].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 5): "四川、甘肃"
- **fail** `tasks[0].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 4): "备课阶段"
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 4): "教师"
- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 6): "教师备课周均耗时"
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "教师"
- **fail** `tasks[1].interdependence` quote_not_found: quote not found in the PDF text (p. 4): "快速获取跨学科资源(如用生物信息学案例讲解数据处理)"
- **fail** `tasks[1].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[1].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[1].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "教师"
- **fail** `tasks[1].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[1].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[1].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[1].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[1].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[1].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[1].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 4): "部分教师反馈："
- **fail** `tasks[2].task_label` quote_not_found: quote not found in the PDF text (p. 4): "完成算法训练"
- **fail** `tasks[2].soc_major_group` quote_not_found: quote not found in the PDF text (p. 4): "学生需在虚拟环境中完成算法训练"
- **fail** `tasks[2].task_structure` quote_not_found: quote not found in the PDF text (p. 4): "“校园人脸识别系统优化”"
- **fail** `tasks[2].task_embodiment` quote_not_found: quote not found in the PDF text (p. 4): "再于实体实验室部署调试"
- **fail** `tasks[2].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "学生需在虚拟环境中完成算法训练"
- **fail** `tasks[2].interdependence` quote_not_found: quote not found in the PDF text (p. 4): "再于实体实验室部署调试"
- **fail** `tasks[2].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "虚拟环境中...实体实验室"
- **fail** `tasks[2].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "A 大学...学生需在虚拟环境中完成算法训练"
- **fail** `tasks[2].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "学生需在虚拟环境中完成算法训练"
- **fail** `tasks[2].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "学生"
- **fail** `tasks[2].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "A 大学"
- **fail** `tasks[2].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 4): "A 大学"
- **fail** `tasks[2].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "A 大学...学生需在虚拟环境中完成算法训练"
- **fail** `tasks[2].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "学生"
- **fail** `tasks[2].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "学生"
- **fail** `tasks[2].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "A 大学"
- **fail** `tasks[2].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 4): "A 大学"
- **fail** `tasks[2].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 4): "学生需在虚拟环境中完成算法训练"
- **fail** `estimates[est_E3]` source_cell_mismatch: effect 1.2 is not printed in the cited cell “3.1 ± 0.9” (Table 3, row “系统架构设计”, column “对照组得分 (均值 ± 标准差)”)
- **fail** `estimates[est_E4]` source_cell_mismatch: effect 1.3 is not printed in the cited cell “2.8 ± 1.0” (Table 3, row “故障诊断效率”, column “对照组得分 (均值 ± 标准差)”)
- **fail** `estimates[est_E5]` source_cell_mismatch: effect 1.5 is not printed in the cited cell “2.5 ± 1.1” (Table 3, row “技术预见力”, column “对照组得分 (均值 ± 标准差)”)
- **warn** `estimates[est_E8]` number_not_in_source_row: mean_treat = 7 is not in the cited row “实验组” nor its SE row
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “实验组得分 (均值 ± 标准差)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “评分标准示例” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “对照组” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “操作总次数” of Table 4 is never cited although the panel is in use
- **warn** `estimates[est_E3]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[est_E4]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[est_E5]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[est_E6]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 12 of 12
- estimands: 12 in both runs, 0 only here, 0 only in r2
- estimates: 12 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/12, arms 48/48
- design cells over 0 runs and the primary: 67 agree, 6 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also yes (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: 3 readings, no majority: other (1), problem_solving_reasoning (1), programming (1)
- `tasks[0].task_embodiment`: 'physical' by 2 of 3 readings; also co_present (1)
- `tasks[0].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[2].task_label`: 'programming' by 2 of 3 readings; also problem_solving_reasoning (1)
- `tasks[2].task_embodiment`: 'physical' by 2 of 3 readings; also co_present (1)
