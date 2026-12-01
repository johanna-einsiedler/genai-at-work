# Split extraction, a trial — AI Empowers the Teaching Reconstruction of “Introduction to Information Technology”: Practice Based on DeepSeek (19c9c16cc882)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 59,117 input and 86,840 output tokens, about $1.16. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | 前沿技术术语辨识测试 | Students completed a 50-question test identifying frontier technology terms, covering domains like blockchain and edge computing. | 实验组与对照组学生 | p. 6 ✓ “所涉及的对比实验中，实验组(使用动态知识传递系统)与对照组(传统教学)完成“前沿技术术语辨识测试”(共 50 题，涵盖区块链、边缘计算等 10 个领域)。” |
| T2 | 虚实融合与实体设备实训 | Students performed system debugging and equipment deployment in virtual and entity environments, with their attempts, faults, and success rates recorded. | 实验组与对照组学生 | p. 8 ✓ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)，但其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” |
| T3 | 期末考试 | Students took a final exam covering both basic theory and frontier technology questions. | 实验组与对照组学生 | p. 7 ✓ “实验组在期末考试中展现出全方位优势，平均成绩达 85.4 分(满分 100)，较对照组的 72.1 分提升 18.4%。” |
| T4 | “智慧校园物联网系统”实战项目 | Students completed a practical IoT project evaluated by instructors on system design, diagnosis efficiency, and other capabilities. | 实验组与对照组学生 | p. 8 ✗ “为突破传统“纸上谈兵”的局限，教学过程中设计了“智慧校园物联网系统”实战项目。” |
| T5 | 课程体验与满意度调查 | Students provided self-reported evaluation of their course satisfaction. | 实验组与对照组学生 | p. 8 ✓ “在学习体验质量方面，实验组课程满意度达 93%，而对照组仅为 68%” |
| T6 | 长期职业发展纵向追踪 | A 2-year longitudinal study tracked students' subsequent professional course GPA, competition awards, and starting salary. | 实验组与对照组学生 | p. 9 ✓ “本文构建了为期 2 年的纵向追踪机制，每学期采集实验组与对照组学生的专业课程 GPA、竞赛获奖、实习评价等数据。” |
| T7 | 教师备课与教学设计 | Instructors prepared lessons and designed instruction, with their preparation time and efficiency evaluated. | 授课教师 | p. 6 ✓ “试点数据显示，新路径下学生的技术前沿认知准确率提升 58%，教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” |
| T8 | 教师学情诊断与指导 | Teachers identified student learning difficulties and provided dynamic guidance in class. | 授课教师 | p. 9 ✓ “教师反馈指出：“过去只能通过考试成绩猜测学生问题，现在系统直接告诉我‘32%的学生在指针概念上存在混淆’，指导效率提升了 4 倍。”” |
| T9 | 认知薄弱学生定制强化训练 | Students identified with cognitive weaknesses received customized intensive training and their score improvement was measured. | 认知薄弱学生 | p. 4 ✓ “在某高校试点中，教师通过系统提供的“认知薄弱点热力图”，为 32%的学生定制强化训练方案” |
| T10 | 课程内容更新 | The cycle of synchronizing course teaching content with industry practice was measured. | 教学内容/系统 | p. 6 ✓ “这一转变不仅缩短内容更新周期至 72 小时，更通过个性化推送机制...实现“千人千面”的学习适配。” |
| T11 | 实验室设备运维 | The operation and maintenance costs of laboratory equipment were evaluated under the new mode. | 实验室设备 | p. 4 ✓ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%” |
| T12 | 虚拟实训平台性能对比 | The latency of the virtual-real integration platform was measured and compared against a benchmark platform. | 虚拟实训平台 | p. 4 ✓ “在实训成本控制上，浏览器端 200 ms 延迟优于 Labster 的专用客户端方案” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7, T8, T10, T11 | yes | no_ai_concurrent | 对照组 (传统教学) | 传统教学模式 | 应用型本科院校学生及授课教师 | 596 | p. 5 ✓ “按自然班级分为实验组(n = 672)与对照组(n = 596)。” | p. 5 ✓ “按自然班级分为实验组(n = 672)与对照组(n = 596)。” |
| T1 | T1, T2, T3, T4, T5, T6, T7, T8, T10, T11 |  |  | 实验组 (基于 DeepSeek 的实践) | 基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式 | 应用型本科院校学生及授课教师 | 672 | p. 5 ✓ “按自然班级分为实验组(n = 672)与对照组(n = 596)。” | p. 1 ✓ “本文构建了基于DeepSeek平台的 “动态知识更新–虚实融合实践–个性成长追踪” 教学模式。” |
| C2 | T9 | yes | no_ai_concurrent | 自主复习组 | 自主复习 | 认知薄弱学生 |  |  | p. 4 ✓ “显著高于自主复习组(提升 8~15 分)。” |
| T2 | T9 |  |  | 定制强化训练方案组 | 基于系统诊断定制的强化训练方案 | 认知薄弱学生 |  |  | p. 4 ✓ “为 32%的学生定制强化训练方案，其期末成绩较中期提升 21~38 分” |
| C3 | T12 | yes | placebo_tool | Labster 专用客户端方案 | Labster 专用客户端方案 | 虚拟实训平台 |  |  | p. 4 ✗ “优于 Labster 的专用客户端方案” |
| T3 | T12 |  |  | 浏览器端部署方案 (DeepSeek) | 基于 Web 端部署的浏览器直接访问方案 | 虚拟实训平台 |  |  | p. 4 ✗ “在 Web 端部署的虚拟实验室支持浏览器直接访问” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_1 | 前沿技术认知准确率 | % | up | performance | pass_rate | productivity_quality | worker | 50题辨识测试得分计算准确率 | p. 6 ✓ “实验组的前沿技术认知准确率 84.6%显著高于对照组 51.8%” |
| O2_1 | 虚拟阶段调试方案尝试次数 | count | up | behaviour |  | adoption_usage | worker | System recorded debugging attempts in the virtual phase | p. 8 ✓ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)” |
| O2_2 | 实体阶段的错误率 | % | down | performance | error_count | productivity_quality | worker | Recorded serious errors out of total operations at entity stage | p. 8 ✓ “其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” |
| O2_3 | 故障次数 | count | down | performance | error_count | productivity_quality | worker | Number of faults during operation | p. 7 ✓ “实验组故障次数58 次，正常次数614 次；对照组故障次数215 次，正常次数285 次” |
| O2_4 | 正常操作次数 | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | Number of normal operations without fault | p. 7 ✓ “实验组故障次数58 次，正常次数614 次；对照组故障次数215 次，正常次数285 次” |
| O2_5 | 系统部署成功率 | % | up | performance | pass_rate | productivity_quality | worker | Success rate of system deployment in entity operation | p. 7 ✓ “实体操作使学生的系统部署成功率从 52%提升至 89%。” |
| O2_6 | 设备故障率 | % | down | performance | error_count | productivity_quality | worker | Failure rate of equipment during operations | p. 7 ✓ “三阶架构使实验组故障率降至 8.6%，显著低于对照组的 43%” |
| O2_7 | 学生系统设计能力达标率 | % | up | performance | pass_rate | productivity_quality | worker | Pass rate of student system design capability | p. 4 ✓ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%，学生系统设计能力达标率从 41%提升至 68%。” |
| O3_1 | 期末考试平均成绩 | score | up | performance | rating | productivity_quality | worker | Final exam score out of 100 | p. 7 ✓ “平均成绩达 85.4 分(满分 100)，较对照组的 72.1 分提升 18.4%。” |
| O3_2 | 前沿技术认知类题目得分率 | % | up | performance | pass_rate | productivity_quality | worker | Score rate on frontier technology questions | p. 8 ✗ “实验组在前沿技术认知类题目(如“解释 Transformer 架构的核心创新”)的得分率高达 92%，而对照组仅为 51%” |
| O3_3 | 基础理论部分得分率 | % | up | performance | pass_rate | productivity_quality | worker | Score rate on basic theory part questions | p. 8 ✓ “在基础理论部分(如二进制转换、操作系统调度算法)，实验组得分(89%)虽仍领先对照组(83%)” |
| O4_1 | 系统架构设计得分 | score | up | performance | rating | productivity_quality | worker | Rated by 3 instructors on a 1-5 scale | p. 8 ✓ “实验组学生在系统架构设计的平均得分为 4.3 分(满分 5 分)，对照组为 3.1 分” |
| O4_2 | 故障诊断效率得分 | score | up | performance | rating | productivity_quality | worker | Rated by 3 instructors on a 1-5 scale | p. 8 ✓ “在故障诊断效率方面，实验组学生平均得分为 4.1 分(满分 5 分)，对照组为 2.8 分” |
| O4_3 | 技术预见力得分 | score | up | performance | rating | productivity_quality | worker | Rated by 3 instructors on a 1-5 scale | p. 8 ✓ “技术预见力方面，实验组学生平均得分为 4.0 分(满分 5 分)，对照组为 2.5 分” |
| O4_4 | 跨学科协作得分 | score | up | performance | rating | productivity_quality | worker | Rated by 3 instructors on a 1-5 scale | p. 8 ✓ “跨学科协作 4.2 ± 0.5 3.4 ± 0.7 0.003 Git 协作提交频次、文档规范性” |
| O5_1 | 课程满意度 | % | up | subjective |  | secondary_outcome | worker | Self-reported satisfaction rate | p. 8 ✓ “实验组课程满意度达 93%，而对照组仅为 68%” |
| O6_1 | 后续专业课程平均 GPA | GPA | up | performance | rating | productivity_quality | worker | Grade Point Average from subsequent professional courses | p. 9 ✓ “实验组学生在后续专业课程中平均 GPA 3.42，显著高于对照组 GPA 2.89” |
| O6_2 | 省级以上技术竞赛获奖率 | % | up | performance | pass_rate | productivity_quality | worker | Rate of students winning awards in technical competitions | p. 9 ✓ “省级以上技术竞赛获奖率实验组为 31%，而对照组仅为 9%” |
| O6_3 | 起薪差异 | gap % | up | labour_market |  | wages_earnings | worker | Difference in starting salary between groups | p. 9 ✓ “就业竞争力方面，两组起薪差距 28%，差异显著。” |
| O7_1 | 教师备课周均耗时 | hours | down | performance | duration | productivity_time | worker | Average hours spent preparing lessons per week | p. 6 ✓ “教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” |
| O7_2 | 教学设计效率 | % | up | performance | throughput | productivity_time | worker | Percentage improvement in instructional design efficiency | p. 4 ✓ “教学设计效率提升 45%” |
| O8_1 | 指导效率 | 倍 (multiplier) | up | performance | throughput | productivity_time | worker | Self-reported efficiency multiplier by teachers | p. 9 ✓ “现在系统直接告诉我‘32%的学生在指针概念上存在混淆’，指导效率提升了 4 倍。” |
| O8_2 | 无效互动时间 |  | down | performance | duration | productivity_time | worker | Teacher observation in class | p. 5 ✗ “动态调整讨论分组策略，使无效互动时间显著减少；” |
| O9_1 | 成绩提升幅度 | score | up | performance | rating | productivity_quality | worker | Score improvement from mid-term to final exam | p. 4 ✓ “其期末成绩较中期提升 21~38 分，显著高于自主复习组(提升 8~15 分)。” |
| O10_1 | 内容更新周期 | time | down | performance | duration | productivity_time | output | Calculated time to update course content to industry needs | p. 6 ✓ “这一转变不仅缩短内容更新周期至 72 小时” |
| O11_1 | 设备运维成本 | % reduction | down | performance |  | other | output | Percentage reduction in equipment maintenance costs | p. 4 ✓ “这种虚实衔接的模式使设备运维成本降低 72%” |
| O12_1 | 操作延迟 | ms | down | performance | duration | productivity_time | output | Measured latency of virtual platform operation | p. 4 ✓ “浏览器端 200 ms 延迟优于 Labster 的专用客户端方案” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | T1 | T1 vs C | O1_1 | full sample |  | ai_vs_no_ai |  |  | In 前沿技术术语辨识测试, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 前沿技术认知准确率. | p. 6 ✓ “实验组的前沿技术认知准确率 84.6%显著高于对照组 51.8%” |
| E2_1 | T2 | T1 vs C | O2_1 | full sample |  | ai_vs_no_ai |  |  | In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 虚拟阶段调试方案尝试次数. | p. 8 ✓ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)” |
| E2_2 | T2 | T1 vs C | O2_2 | full sample |  | ai_vs_no_ai |  | Table 4 | In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 实体阶段的错误率. | p. 8 ✓ “其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” |
| E2_3 | T2 | T1 vs C | O2_3 | full sample |  | ai_vs_no_ai |  |  | In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 故障次数. | p. 7 ✓ “实验组故障次数58 次，正常次数614 次；对照组故障次数215 次，正常次数285 次” |
| E2_4 | T2 | T1 vs C | O2_4 | full sample |  | ai_vs_no_ai |  |  | In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 正常操作次数. | p. 7 ✓ “实验组故障次数58 次，正常次数614 次；对照组故障次数215 次，正常次数285 次” |
| E2_5 | T2 | T1 vs C | O2_5 | full sample |  | ai_vs_no_ai |  |  | In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 系统部署成功率. | p. 7 ✓ “实体操作使学生的系统部署成功率从 52%提升至 89%。” |
| E2_6 | T2 | T1 vs C | O2_6 | full sample |  | ai_vs_no_ai |  |  | In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 设备故障率. | p. 7 ✓ “三阶架构使实验组故障率降至 8.6%，显著低于对照组的 43%” |
| E2_7 | T2 | T1 vs C | O2_7 | full sample |  | ai_vs_no_ai |  |  | In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 学生系统设计能力达标率. | p. 4 ✓ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%，学生系统设计能力达标率从 41%提升至 68%。” |
| E3_1 | T3 | T1 vs C | O3_1 | full sample |  | ai_vs_no_ai |  |  | In 期末考试, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 期末考试平均成绩. | p. 7 ✓ “平均成绩达 85.4 分(满分 100)，较对照组的 72.1 分提升 18.4%。” |
| E3_2 | T3 | T1 vs C | O3_2 | full sample |  | ai_vs_no_ai |  |  | In 期末考试, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 前沿技术认知类题目得分率. | p. 8 ✗ “实验组在前沿技术认知类题目(如“解释 Transformer 架构的核心创新”)的得分率高达 92%，而对照组仅为 51%” |
| E3_3 | T3 | T1 vs C | O3_3 | full sample |  | ai_vs_no_ai |  |  | In 期末考试, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 基础理论部分得分率. | p. 8 ✓ “在基础理论部分(如二进制转换、操作系统调度算法)，实验组得分(89%)虽仍领先对照组(83%)” |
| E4_1 | T4 | T1 vs C | O4_1 | full sample |  | ai_vs_no_ai |  | Table 3 | In “智慧校园物联网系统”实战项目, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 系统架构设计得分. | p. 8 ✓ “实验组学生在系统架构设计的平均得分为 4.3 分(满分 5 分)，对照组为 3.1 分” |
| E4_2 | T4 | T1 vs C | O4_2 | full sample |  | ai_vs_no_ai |  | Table 3 | In “智慧校园物联网系统”实战项目, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 故障诊断效率得分. | p. 8 ✓ “在故障诊断效率方面，实验组学生平均得分为 4.1 分(满分 5 分)，对照组为 2.8 分” |
| E4_3 | T4 | T1 vs C | O4_3 | full sample |  | ai_vs_no_ai |  | Table 3 | In “智慧校园物联网系统”实战项目, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 技术预见力得分. | p. 8 ✓ “技术预见力方面，实验组学生平均得分为 4.0 分(满分 5 分)，对照组为 2.5 分” |
| E4_4 | T4 | T1 vs C | O4_4 | full sample |  | ai_vs_no_ai |  | Table 3 | In “智慧校园物联网系统”实战项目, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 跨学科协作得分. | p. 8 ✓ “跨学科协作 4.2 ± 0.5 3.4 ± 0.7 0.003 Git 协作提交频次、文档规范性” |
| E5_1 | T5 | T1 vs C | O5_1 | full sample |  | ai_vs_no_ai |  |  | In 课程体验与满意度调查, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 课程满意度. | p. 8 ✓ “实验组课程满意度达 93%，而对照组仅为 68%” |
| E6_1 | T6 | T1 vs C | O6_1 | full sample | 2年纵向追踪 | ai_vs_no_ai |  |  | In 长期职业发展追踪, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 后续专业课程平均 GPA, at 2年纵向追踪. | p. 9 ✓ “实验组学生在后续专业课程中平均 GPA 3.42，显著高于对照组 GPA 2.89” |
| E6_2 | T6 | T1 vs C | O6_2 | full sample | 2年纵向追踪 | ai_vs_no_ai |  |  | In 长期职业发展追踪, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 省级以上技术竞赛获奖率, at 2年纵向追踪. | p. 9 ✓ “省级以上技术竞赛获奖率实验组为 31%，而对照组仅为 9%” |
| E6_3 | T6 | T1 vs C | O6_3 | full sample | 2年纵向追踪 | ai_vs_no_ai |  |  | In 长期职业发展追踪, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 起薪差异, at 2年纵向追踪. | p. 9 ✓ “就业竞争力方面，两组起薪差距 28%，差异显著。” |
| E7_1 | T7 | T1 vs C | O7_1 | full sample |  | ai_vs_no_ai |  |  | In 教师备课与教学设计, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 教师备课周均耗时. | p. 6 ✓ “教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” |
| E7_2 | T7 | T1 vs C | O7_2 | full sample |  | ai_vs_no_ai |  |  | In 教师备课与教学设计, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 教学设计效率. | p. 4 ✓ “教学设计效率提升 45%” |
| E8_1 | T8 | T1 vs C | O8_1 | full sample |  | ai_vs_no_ai |  |  | In 教师学情诊断与指导, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 指导效率. | p. 9 ✓ “现在系统直接告诉我‘32%的学生在指针概念上存在混淆’，指导效率提升了 4 倍。” |
| E8_2 | T8 | T1 vs C | O8_2 | full sample |  | ai_vs_no_ai |  |  | In 教师学情诊断与指导, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 无效互动时间. | p. 5 ✗ “动态调整讨论分组策略，使无效互动时间显著减少；” |
| E9_1 | T9 | T2 vs C2 | O9_1 | full sample |  | ai_vs_no_ai |  |  | In 认知薄弱学生定制强化训练, 定制强化训练方案组 versus 自主复习组 on 成绩提升幅度. | p. 4 ✓ “其期末成绩较中期提升 21~38 分，显著高于自主复习组(提升 8~15 分)。” |
| E10_1 | T10 | T1 vs C | O10_1 | full sample |  | ai_vs_no_ai |  |  | In 课程内容更新, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 内容更新周期. | p. 6 ✓ “这一转变不仅缩短内容更新周期至 72 小时” |
| E11_1 | T11 | T1 vs C | O11_1 | full sample |  | ai_vs_no_ai |  |  | In 实验室设备运维, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 设备运维成本. | p. 4 ✓ “这种虚实衔接的模式使设备运维成本降低 72%” |
| E12_1 | T12 | T3 vs C3 | O12_1 | full sample |  | ai_vs_no_ai |  |  | In 虚拟实训平台性能对比, 浏览器端部署方案 (DeepSeek) versus Labster 专用客户端方案 on 操作延迟. | p. 4 ✓ “浏览器端 200 ms 延迟优于 Labster 的专用客户端方案” |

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
- p. 3 ✓ “为应对知识碎片化挑战，《计算机应用基础》课程采用模块化设计与微认证体系，使课程完成率从 58%提升至 81% [7]。” — Course completion rate before and after redesign
- p. 3 ✓ “国内深圳某中学引入智能教学系统，实时分析学生学习数据，教学效率提高 20%，学生成绩明显提升。” — Increase in teaching efficiency using a smart system
- p. 4 ✓ “试点班级数据显示，该模式下学生对前沿技术的认知准确率较传统教学提升 58%，且 83%的学生反馈“课程内容与行业趋势高度契合”。” — Improvement in accuracy and student feedback percentage
- p. 4 ✓ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%，学生系统设计能力达标率从 41%提升至 68%。” — Reduction in maintenance cost and improvement in passing rate
- p. 4 ✓ “备课阶段，教师通过 DeepSeek 的“教学策略生成器”快速获取跨学科资源(如用生物信息学案例讲解数据处理)，教学设计效率提升 45%；” — Increase in teaching design efficiency
- p. 5 ✓ “通过分层抽样选取四川、甘肃两地 4 所应用型本科院校的 1268 名学生，按自然班级分为实验组(n = 672)与对照组(n = 596)。” — Sample size for experimental and control groups
- p. 6 ✓ “式(1)的计算结果表明，教材与产业需求的“剪刀差”达到 3.2 年。” — Gap in years between textbook content and industry needs
- p. 6 ✓ “其中实验组 672 人，正确人数 589 人，错误人数83 人；对照组正确人数 317 人，错误人数 295 人。” — Distribution of correct and incorrect answers between groups
- p. 6 ✓ “试点数据显示，新路径下学生的技术前沿认知准确率提升 58%，教师备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” — Teacher preparation time reduction and efficiency improvement
- p. 6 ✓ “实验组的前沿技术认知准确率 84.6%显著高于对照组 51.8%，证明动态知识传递系统有效缓解了教学内容滞后问题。” — Cognition accuracy comparison between experimental and control groups
- p. 7 ✓ “统计结果显示，实验组故障次数58 次，正常次数614 次；对照组故障次数215 次，正常次数285 次，总故障率约 23.3%。” — Operational failure and success counts for both groups
- p. 7 ✓ “这种分层设计既保留了虚拟训练的安全性，又通过实体操作使学生的系统部署成功率从 52%提升至 89%。” — Increase in system deployment success rate
- p. 7 ✓ “三阶架构使实验组故障率降至 8.6%，显著低于对照组的 43%，证明渐进式训练能有效降低操作风险。” — Comparison of error rates between groups
- p. 7 ✓ “实验组在期末考试中展现出全方位优势，平均成绩达 85.4 分(满分 100)，较对照组的 72.1 分提升18.4%。” — Final exam score comparison between groups
- p. 8 ✓ “实验组学生在系统架构设计的平均得分为 4.3 分(满分 5 分)，对照组为 3.1 分，差异 1.2 分；” — Average score in system architecture design by group
- p. 8 ✓ “在故障诊断效率方面，实验组学生平均得分为 4.1 分(满分 5 分)，对照组为 2.8 分，差异 1.3 分；” — Average score in fault diagnosis efficiency by group
- p. 8 ✓ “技术预见力方面，实验组学生平均得分为 4.0 分(满分 5 分)，对照组为 2.5 分，差异 1.5 分。” — Average score in technology foresight by group
- p. 8 ✓ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)，但其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” — Comparison of debugging attempts and subsequent physical error rates
- p. 9 ✓ “教师反馈指出：“过去只能通过考试成绩猜测学生问题，现在系统直接告诉我‘32%的学生在指针概念上存在混淆’，指导效率提升了 4 倍。”” — Efficiency improvement in teaching guidance and student diagnosis
- p. 9 ✓ “结构方程模型显示，教学模式重构对长期竞争力的标准化路径系数为 0.61 (p < 0.001)，解释方差达 37%。” — SEM path coefficient and explained variance for long-term competitiveness
- p. 9 ✓ “实证研究表明，基于DeepSeek的动态知识传递系统能够将教学内容与行业实践的同步周期从 3.2 年缩短至 2.1 天，学生在前沿技术认知准确率上实现 58%的提升” — Summary of effects on synchronization cycle and cognition accuracy

## c. The estimates mapped to the estimands

### E1_1 — In 前沿技术术语辨识测试, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 前沿技术认知准确率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | text | Comparison of cognition accuracy on frontier technology between groups |  | 51.8 |  | 672 | 84.6 |  |  | 58% | 58 | percent_change | percent |  |  | 0.001 | < 0.001 | χ2 = 34.7 |  | p. 6 ✓ “实验组的前沿技术认知准确率 84.6%显著高于对照组 51.8%，证明动态知识传递系统有效缓解了教学内容滞后问题。 ... 新路径下学生的技术前沿认知准确率提升 58%” |  |

*Why est_E1_1 is the main estimate:* Results section states this comparison directly in the text.

### E2_1 — In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 虚拟阶段调试方案尝试次数.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | text | Comparison of average debugging attempts in the virtual phase |  | 4.3 |  |  | 15.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “实验组学生在虚拟阶段平均尝试 15.2 次调试方案(对照组仅 4.3 次)” |  |

*Why est_E2_1 is the main estimate:* Stated directly in the text to compare virtual phase attempts.

### E2_2 — In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 实体阶段的错误率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_2 | main | Table 4, col 错误次数(定义), row 实验组 | Comparison of error rates at the entity stage as percentages | 300 | 21 |  | 300 | 7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “设备宕机、配置丢失等严重错误(21 次)” | p. 8 ✓ “但其在实体阶段的错误率(7%)却低于对照组(21%)，见表 4。” |

*Why est_E2_2 is the main estimate:* Table 4 presents the entity stage errors and text quotes the corresponding rates.

### E2_3 — In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 故障次数.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_3 | main | text | Comparison of operation fault counts between groups |  | 215 |  |  | 58 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “统计结果显示，实验组故障次数58 次...；对照组故障次数215 次...” |  |

*Why est_E2_3 is the main estimate:* Results state the number of faults during operation.

### E2_4 — In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 正常操作次数.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_4 | main | text | Comparison of normal operation counts between groups |  | 285 |  |  | 614 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “正常次数614 次；... 正常次数285 次” |  |

*Why est_E2_4 is the main estimate:* Results state the number of normal operations without faults.

### E2_5 — In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 系统部署成功率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_5 | main | text | Comparison of system deployment success rate |  | 52 |  |  | 89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “使学生的系统部署成功率从 52%提升至 89%” |  |

*Why est_E2_5 is the main estimate:* Text states the improvement in system deployment success rate.

### E2_6 — In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 设备故障率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_6 | main | text | Comparison of overall equipment failure rate |  | 43 |  |  | 8.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “实验组故障率降至 8.6%，显著低于对照组的 43%” |  |

*Why est_E2_6 is the main estimate:* Text reports the failure rate of equipment comparing groups.

### E2_7 — In 虚实融合与实体设备实训, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 学生系统设计能力达标率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_7 | main | text | Comparison of pass rate of student system design capability |  | 41 |  |  | 68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “学生系统设计能力达标率从 41%提升至 68%” |  |

*Why est_E2_7 is the main estimate:* Text highlights improvement in students' system design capability pass rate.

### E3_1 — In 期末考试, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 期末考试平均成绩.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | Comparison of final exam mean scores |  | 72.1 |  |  | 85.4 |  |  | 18.4% | 18.4 | percent_change | percent |  |  | 0.001 | <0.001 | t = 10.33 |  | p. 7 ✓ “平均成绩达 85.4 分(满分 100)，较对照组的 72.1 分提升18.4%。独立样本 t 检验(t = 10.33, p <0.001)” |  |
| est_E3_1_sd | supporting | text | Standardized difference comparison for final exam scores |  | 72.1 |  |  | 85.4 |  |  | 1.02 | 1.02 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “效应量 d = 1.02” |  |

*Why est_E3_1 is the main estimate:* Results explicitly present average final exam scores.

### E3_2 — In 期末考试, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 前沿技术认知类题目得分率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_2 | main | text | Comparison of score rates on frontier technology questions |  | 51 |  |  | 92 |  |  |  |  |  |  |  |  | 0.001 | < 0.001 | χ2 = 34.7 |  | p. 8 ✗ “实验组在前沿技术认知类题目(如“解释 Transformer 架构的核心创新”)的得分率高达 92%，而对照组仅为 51%，其中 χ2 = 34.7, p < 0.001。” |  |

*Why est_E3_2 is the main estimate:* Stated directly in the text.

### E3_3 — In 期末考试, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 基础理论部分得分率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_3 | main | text | Comparison of score rates on basic theory part questions |  | 83 |  |  | 89 |  |  |  |  |  |  |  |  | 0.032 | 0.032 | t = 2.15 |  | p. 8 ✓ “实验组得分(89%)虽仍领先对照组(83%)，但差距较小 t = 2.15，p = 0.032” |  |

*Why est_E3_3 is the main estimate:* Stated directly in the text.

### E4_1 — In “智慧校园物联网系统”实战项目, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 系统架构设计得分.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 3, col 实验组得分 (均值 ± 标准差), row 系统架构设计 | Comparison of system architecture design score on 1-5 scale |  | 3.1 | 0.9 |  | 4.3 | 0.6 |  | 1.2 | 1.2 | mean_difference | score |  |  | 0.001 | <0.001 |  |  | p. 8 ✓ “4.3 ± 0.6” | p. 8 ✓ “实验组学生在系统架构设计的平均得分为 4.3 分(满分 5 分)，对照组为 3.1 分，差异 1.2 分” |

*Why est_E4_1 is the main estimate:* Table 3 details the scores explicitly and the text cites the point difference.

### E4_2 — In “智慧校园物联网系统”实战项目, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 故障诊断效率得分.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_2 | main | Table 3, col 实验组得分 (均值 ± 标准差), row 故障诊断效率 | Comparison of fault diagnosis efficiency score on 1-5 scale |  | 2.8 | 1.0 |  | 4.1 | 0.7 |  | 1.3 | 1.3 | mean_difference | score |  |  | 0.001 | <0.001 |  |  | p. 8 ✓ “4.1 ± 0.7” | p. 8 ✓ “在故障诊断效率方面，实验组学生平均得分为 4.1 分(满分 5 分)，对照组为 2.8 分，差异 1.3 分” |

*Why est_E4_2 is the main estimate:* Table 3 details the scores explicitly and the text cites the point difference.

### E4_3 — In “智慧校园物联网系统”实战项目, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 技术预见力得分.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_3 | main | Table 3, col 实验组得分 (均值 ± 标准差), row 技术预见力 | Comparison of technology foresight score on 1-5 scale |  | 2.5 | 1.1 |  | 4.0 | 0.8 |  | 1.5 | 1.5 | mean_difference | score |  |  | 0.001 | <0.001 |  |  | p. 8 ✓ “4.0 ± 0.8” | p. 8 ✓ “技术预见力方面，实验组学生平均得分为 4.0 分(满分 5 分)，对照组为 2.5 分，差异 1.5 分。” |

*Why est_E4_3 is the main estimate:* Table 3 details the scores explicitly and the text cites the point difference.

### E4_4 — In “智慧校园物联网系统”实战项目, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 跨学科协作得分.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_4 | main | Table 3, col 实验组得分 (均值 ± 标准差), row 跨学科协作 | Comparison of interdisciplinary collaboration score on 1-5 scale |  | 3.4 | 0.7 |  | 4.2 | 0.5 |  |  |  |  |  |  |  | 0.003 | 0.003 |  |  | p. 8 ✓ “4.2 ± 0.5” |  |

*Why est_E4_4 is the main estimate:* Table 3 details the scores explicitly.

### E5_1 — In 课程体验与满意度调查, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 课程满意度.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | text | Comparison of self-reported course satisfaction |  | 68 |  |  | 93 |  |  |  |  |  |  |  |  | 0.001 | < 0.001 | χ2 = 45.2 |  | p. 8 ✓ “实验组课程满意度达 93%，而对照组仅为 68%，χ2 = 45.2，p < 0.001” |  |

*Why est_E5_1 is the main estimate:* Text provides course satisfaction percentage difference.

### E6_1 — In 长期职业发展追踪, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 后续专业课程平均 GPA, at 2年纵向追踪.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | Comparison of subsequent professional courses GPA |  | 2.89 |  |  | 3.42 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “实验组学生在后续专业课程中平均 GPA 3.42，显著高于对照组 GPA 2.89” |  |

*Why est_E6_1 is the main estimate:* Tracking findings directly quote the group GPA.

### E6_2 — In 长期职业发展追踪, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 省级以上技术竞赛获奖率, at 2年纵向追踪.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_2 | main | text | Comparison of students winning awards in technical competitions |  | 9 |  |  | 31 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “省级以上技术竞赛获奖率实验组为 31%，而对照组仅为 9%” |  |

*Why est_E6_2 is the main estimate:* Direct comparison in the longitudinal track.

### E6_3 — In 长期职业发展追踪, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 起薪差异, at 2年纵向追踪.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_3 | main | text | Difference in starting salary between groups |  |  |  |  |  |  |  | 28% | 28 | percent_change | percent |  |  |  |  |  |  | p. 9 ✓ “就业竞争力方面，两组起薪差距 28%，差异显著。” |  |

*Why est_E6_3 is the main estimate:* Salary discrepancy resulting from the new teaching mode.

### E7_1 — In 教师备课与教学设计, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 教师备课周均耗时.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | text | Comparison of average teacher weekly preparation time |  | 14.2 |  |  | 5.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “教师备课周均耗时从 14.2 小时降至 5.1 小时” |  |

*Why est_E7_1 is the main estimate:* Teacher outcomes stated directly.

### E7_2 — In 教师备课与教学设计, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 教学设计效率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_2 | main | text | Percentage improvement in teaching design efficiency |  |  |  |  |  |  |  | 64% | 64 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “备课周均耗时从 14.2 小时降至 5.1 小时，效率提高 64%。” |  |

*Why est_E7_2 is the main estimate:* Explicit efficiency improvement tied to preparation time decrease.

### E8_1 — In 教师学情诊断与指导, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 指导效率.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | text | Multiplier of improvement in student guidance efficiency |  |  |  |  |  |  |  | 4 | 4 | ratio | multiplier |  |  |  |  |  |  | p. 9 ✓ “指导效率提升了 4 倍。” |  |

*Why est_E8_1 is the main estimate:* Teacher feedback directly quantifies guidance efficiency.

### E8_2 — In 教师学情诊断与指导, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 无效互动时间.

*No estimate mapped.*

### E9_1 — In 认知薄弱学生定制强化训练, 定制强化训练方案组 versus 自主复习组 on 成绩提升幅度.

*No estimate mapped.*

### E10_1 — In 课程内容更新, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 内容更新周期.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | text | Comparison of course content synchronization cycle with industry, Control in years, treat in days |  | 3.2 |  |  | 2.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “将教学内容与行业实践的同步周期从 3.2 年缩短至 2.1 天” |  |

*Why est_E10_1 is the main estimate:* Summarizes the reduction of content update cycle.

### E11_1 — In 实验室设备运维, 实验组 (基于 DeepSeek 的实践) versus 对照组 (传统教学) on 设备运维成本.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | text | Percentage reduction in lab equipment maintenance cost |  |  |  |  |  |  |  | 72% | 72 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “实践表明，这种虚实衔接的模式使设备运维成本降低 72%” |  |

*Why est_E11_1 is the main estimate:* States explicit percentage reduction of lab costs.

### E12_1 — In 虚拟实训平台性能对比, 浏览器端部署方案 (DeepSeek) versus Labster 专用客户端方案 on 操作延迟.

*No estimate mapped.*

### Estimands without a number

- E8_2: Text mentions '无效互动时间显著减少' but provides no numerical estimate.
- E9_1: Text reports score improvements as ranges (21~38 分, 8~15 分) rather than a single point estimate for the means or effect.
- E12_1: Text provides latency for the experimental group (173 ms) but does not provide a number for the Labster benchmark platform.

### Effect estimates in the exhibits that belong to no estimand

- text, page 9: SEM path coefficient of teaching mode reconstruction on long-term competitiveness

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "quasi_experiment" (p. 5 ✗) |
| identification_strategy | "regression_adjustment" (p. 5 ✗) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✗) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1268 (p. 5 ✓) |
| preregistered | "not_stated" (p. 5 ✗) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | "other" [proposed: educational outcomes] (p. 4 ✗) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✗) |
| study_notes | "A quasi-experiment evaluating an AI-powered teaching model." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "前沿技术术语辨识测试" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 1 ✓) |
| ai_role | "ai_prepares_inputs" (p. 4 ✗) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "虚实融合与实体设备实训" |
| task_label | "physical_manual_tasks" (p. 8 ✗) |
| soc_major_group | "15" (p. 7 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "physical" (p. 8 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 1 ✓) |
| ai_role | "ai_prepares_inputs" (p. 4 ✗) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "期末考试" |
| task_label | "other" [proposed: test taking] (p. 7 ✗) |
| soc_major_group | "not_applicable" (p. 7 ✗) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 1 ✓) |
| ai_role | "ai_prepares_inputs" (p. 4 ✗) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "“智慧校园物联网系统”实战项目" |
| task_label | "analytical_problem_solving" (p. 8 ✗) |
| soc_major_group | "15" (p. 8 ✗) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 1 ✓) |
| ai_role | "ai_prepares_inputs" (p. 4 ✗) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "课程体验与满意度调查" |
| task_label | "other" [proposed: survey] (p. 8 ✓) |
| soc_major_group | "not_applicable" (p. 8 ✓) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 1 ✓) |
| ai_role | "ai_prepares_inputs" (p. 4 ✗) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "长期职业发展纵向追踪" |
| task_label | "other" [proposed: longitudinal tracking] (p. 9 ✗) |
| soc_major_group | "not_applicable" (p. 9 ✗) |
| task_structure | "open_ended" (p. 9 ✗) |
| task_embodiment | "remote" (p. 9 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "应用型本科院校学生" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 1 ✓) |
| ai_role | "ai_prepares_inputs" (p. 4 ✗) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "教师备课与教学设计" |
| task_label | "planning" (p. 4 ✓) |
| soc_major_group | "25" (p. 6 ✗) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "授课教师" (p. 4 ✗) |
| sample_population_type | "professionals_in_domain" (p. 4 ✗) |
| sample_expertise | "expert" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "授课教师" (p. 4 ✗) |
| sample_population_type | "professionals_in_domain" (p. 4 ✗) |
| sample_expertise | "expert" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "教师学情诊断与指导" |
| task_label | "evaluating_classifying" (p. 4 ✓) |
| soc_major_group | "25" (p. 4 ✗) |
| task_structure | "open_ended" (p. 5 ✗) |
| task_embodiment | "remote" (p. 4 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "授课教师" (p. 4 ✗) |
| sample_population_type | "professionals_in_domain" (p. 4 ✗) |
| sample_expertise | "expert" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "授课教师" (p. 4 ✗) |
| sample_population_type | "professionals_in_domain" (p. 4 ✗) |
| sample_expertise | "expert" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 1 ✓) |
| ai_role | "ai_prepares_inputs" (p. 4 ✗) |
| ai_use_required | "required" (p. 4 ✗) |
| is_agentic | false (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "认知薄弱学生定制强化训练" |
| task_label | "other" [proposed: training] (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "自主复习组" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "认知薄弱学生" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "自主复习" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "定制强化训练方案组" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "认知薄弱学生" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "基于系统诊断定制的强化训练方案" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 4 ✓) |
| ai_role | "ai_prepares_inputs" (p. 8 ✓) |
| ai_use_required | "required" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✗) |

### Task T10

| field | value |
|---|---|
| task_id | "T10" |
| task_name | "课程内容更新" |
| task_label | "other" [proposed: content updating] (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✗) |
| task_structure | "closed" (p. 1 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "教学内容/系统" (p. 4 ✗) |
| sample_population_type | "other" [proposed: system process] (p. 4 ✗) |
| sample_expertise | "not_applicable" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "教学内容/系统" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | "required" (p. 4 ✗) |
| is_agentic | true (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 4 ✗) |

### Task T11

| field | value |
|---|---|
| task_id | "T11" |
| task_name | "实验室设备运维" |
| task_label | "other" [proposed: equipment maintenance] (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "physical" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "对照组 (传统教学)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "实验室设备" (p. 4 ✓) |
| sample_population_type | "other" [proposed: equipment] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 596 (p. 5 ✓) |
| arm_description | "传统教学模式" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "实验组 (基于 DeepSeek 的实践)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "实验室设备" (p. 4 ✓) |
| sample_population_type | "other" [proposed: equipment] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 5 ✓) |
| n_arm | 672 (p. 5 ✓) |
| arm_description | "基于 DeepSeek 的“动态知识更新–虚实融合实践–个性成长追踪”教学模式" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 1 ✓) |
| ai_role | "other" [proposed: system maintenance impact] (p. 4 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | null |
| ai_measure | "experimental_access" (p. 6 ✗) |

### Task T12

| field | value |
|---|---|
| task_id | "T12" |
| task_name | "虚拟实训平台性能对比" |
| task_label | "other" [proposed: platform performance test] (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 4 ✗) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Labster 专用客户端方案" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✗) |
| sample_population | "虚拟实训平台" (p. 4 ✗) |
| sample_population_type | "other" [proposed: software platform] (p. 4 ✗) |
| sample_expertise | "not_applicable" (p. 4 ✗) |
| sample_representativeness | "non_representative_sample" (p. 4 ✗) |
| countries | ["China"] (p. 5 ✗) |
| n_arm | null (p. 4 ✗) |
| arm_description | "Labster 专用客户端方案" (p. 4 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "浏览器端部署方案 (DeepSeek)" |
| is_baseline | false |
| control_type | null (p. 4 ✗) |
| sample_population | "虚拟实训平台" (p. 4 ✓) |
| sample_population_type | "other" [proposed: software platform] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 5 ✗) |
| n_arm | null (p. 4 ✗) |
| arm_description | "基于 Web 端部署的浏览器直接访问方案" (p. 4 ✗) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 4 ✓) |
| ai_role | "ai_only" (p. 7 ✗) |
| ai_use_required | "required" (p. 7 ✗) |
| is_agentic | true (p. 7 ✗) |
| ai_measure | "experimental_access" (p. 7 ✗) |

## The assembled record and its checks

12 task(s), 24 arm(s), 49 result row(s) (24 reference-arm rows, 48 marked main). Quotes found: 294/444.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | 前沿技术认知准确率 | full sample |  | reference | ✓ |  | 51.8 |  |  |  |  | text |
| T1 | T1 | C | 前沿技术认知准确率 | full sample |  | main | ✓ | 672 | 84.6 |  | 58% |  | < 0.001 | text |
| T2 | C |  | 虚拟阶段调试方案尝试次数 | full sample |  | reference | ✓ |  | 4.3 |  |  |  |  | text |
| T2 | T1 | C | 虚拟阶段调试方案尝试次数 | full sample |  | main | ✓ |  | 15.2 |  |  |  |  | text |
| T2 | C |  | 实体阶段的错误率 | full sample |  | reference | ✓ | 300 | 21 |  |  |  |  | Table 4, col 错误次数(定义), row 实验组 |
| T2 | T1 | C | 实体阶段的错误率 | full sample |  | main | ✓ | 300 | 7 |  |  |  |  | Table 4, col 错误次数(定义), row 实验组 |
| T2 | C |  | 故障次数 | full sample |  | reference | ✓ |  | 215 |  |  |  |  | text |
| T2 | T1 | C | 故障次数 | full sample |  | main | ✓ |  | 58 |  |  |  |  | text |
| T2 | C |  | 正常操作次数 | full sample |  | reference | ✓ |  | 285 |  |  |  |  | text |
| T2 | T1 | C | 正常操作次数 | full sample |  | main | ✓ |  | 614 |  |  |  |  | text |
| T2 | C |  | 系统部署成功率 | full sample |  | reference | ✓ |  | 52 |  |  |  |  | text |
| T2 | T1 | C | 系统部署成功率 | full sample |  | main | ✓ |  | 89 |  |  |  |  | text |
| T2 | C |  | 设备故障率 | full sample |  | reference | ✓ |  | 43 |  |  |  |  | text |
| T2 | T1 | C | 设备故障率 | full sample |  | main | ✓ |  | 8.6 |  |  |  |  | text |
| T2 | C |  | 学生系统设计能力达标率 | full sample |  | reference | ✓ |  | 41 |  |  |  |  | text |
| T2 | T1 | C | 学生系统设计能力达标率 | full sample |  | main | ✓ |  | 68 |  |  |  |  | text |
| T3 | C |  | 期末考试平均成绩 | full sample |  | reference | ✓ |  | 72.1 |  |  |  |  | text |
| T3 | T1 | C | 期末考试平均成绩 | full sample |  | main | ✓ |  | 85.4 |  | 18.4% |  | <0.001 | text |
| T3 | T1 | C | 期末考试平均成绩 | full sample |  | supporting |  |  | 85.4 |  | 1.02 |  |  | text |
| T3 | C |  | 前沿技术认知类题目得分率 | full sample |  | reference | ✓ |  | 51 |  |  |  |  | text |
| T3 | T1 | C | 前沿技术认知类题目得分率 | full sample |  | main | ✓ |  | 92 |  |  |  | < 0.001 | text |
| T3 | C |  | 基础理论部分得分率 | full sample |  | reference | ✓ |  | 83 |  |  |  |  | text |
| T3 | T1 | C | 基础理论部分得分率 | full sample |  | main | ✓ |  | 89 |  |  |  | 0.032 | text |
| T4 | C |  | 系统架构设计得分 | full sample |  | reference | ✓ |  | 3.1 | 0.9 |  |  |  | Table 3, col 实验组得分 (均值 ± 标准差), row 系统架构设计 |
| T4 | T1 | C | 系统架构设计得分 | full sample |  | main | ✓ |  | 4.3 | 0.6 | 1.2 |  | <0.001 | Table 3, col 实验组得分 (均值 ± 标准差), row 系统架构设计 |
| T4 | C |  | 故障诊断效率得分 | full sample |  | reference | ✓ |  | 2.8 | 1.0 |  |  |  | Table 3, col 实验组得分 (均值 ± 标准差), row 故障诊断效率 |
| T4 | T1 | C | 故障诊断效率得分 | full sample |  | main | ✓ |  | 4.1 | 0.7 | 1.3 |  | <0.001 | Table 3, col 实验组得分 (均值 ± 标准差), row 故障诊断效率 |
| T4 | C |  | 技术预见力得分 | full sample |  | reference | ✓ |  | 2.5 | 1.1 |  |  |  | Table 3, col 实验组得分 (均值 ± 标准差), row 技术预见力 |
| T4 | T1 | C | 技术预见力得分 | full sample |  | main | ✓ |  | 4.0 | 0.8 | 1.5 |  | <0.001 | Table 3, col 实验组得分 (均值 ± 标准差), row 技术预见力 |
| T4 | C |  | 跨学科协作得分 | full sample |  | reference | ✓ |  | 3.4 | 0.7 |  |  |  | Table 3, col 实验组得分 (均值 ± 标准差), row 跨学科协作 |
| T4 | T1 | C | 跨学科协作得分 | full sample |  | main | ✓ |  | 4.2 | 0.5 |  |  | 0.003 | Table 3, col 实验组得分 (均值 ± 标准差), row 跨学科协作 |
| T5 | C |  | 课程满意度 | full sample |  | reference | ✓ |  | 68 |  |  |  |  | text |
| T5 | T1 | C | 课程满意度 | full sample |  | main | ✓ |  | 93 |  |  |  | < 0.001 | text |
| T6 | C |  | 后续专业课程平均 GPA | full sample | 2年纵向追踪 | reference | ✓ |  | 2.89 |  |  |  |  | text |
| T6 | T1 | C | 后续专业课程平均 GPA | full sample | 2年纵向追踪 | main | ✓ |  | 3.42 |  |  |  |  | text |
| T6 | C |  | 省级以上技术竞赛获奖率 | full sample | 2年纵向追踪 | reference | ✓ |  | 9 |  |  |  |  | text |
| T6 | T1 | C | 省级以上技术竞赛获奖率 | full sample | 2年纵向追踪 | main | ✓ |  | 31 |  |  |  |  | text |
| T6 | C |  | 起薪差异 | full sample | 2年纵向追踪 | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T1 | C | 起薪差异 | full sample | 2年纵向追踪 | main | ✓ |  |  |  | 28% |  |  | text |
| T7 | C |  | 教师备课周均耗时 | full sample |  | reference | ✓ |  | 14.2 |  |  |  |  | text |
| T7 | T1 | C | 教师备课周均耗时 | full sample |  | main | ✓ |  | 5.1 |  |  |  |  | text |
| T7 | C |  | 教学设计效率 | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T7 | T1 | C | 教学设计效率 | full sample |  | main | ✓ |  |  |  | 64% |  |  | text |
| T8 | C |  | 指导效率 | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T8 | T1 | C | 指导效率 | full sample |  | main | ✓ |  |  |  | 4 |  |  | text |
| T10 | C |  | 内容更新周期 | full sample |  | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T10 | T1 | C | 内容更新周期 | full sample |  | main | ✓ |  | 2.1 |  |  |  |  | text |
| T11 | C |  | 设备运维成本 | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T11 | T1 | C | 设备运维成本 | full sample |  | main | ✓ |  |  |  | 72% |  |  | text |

### Checks: 159 failing, 13 warnings

- **fail** `study.research_design` quote_not_found: quote not found in the PDF text (p. 5): "受实际教学管理限制，本研究采用非等效对照组前测– 后测设计。"
- **fail** `study.identification_strategy` quote_not_found: quote not found in the PDF text (p. 5): "采用协方差分析调整学生前期《信息技术导论》课程成绩差异"
- **fail** `study.data_source` quote_not_found: quote not found in the PDF text (p. 5): "教育准实验研究的设计逻辑源于现实教学场景"
- **fail** `study.preregistered` quote_not_found: quote not found in the PDF text (p. 5): "教育准实验研究的设计"
- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 4): "旨在破解信息技术课程长期存在的 “内容滞后于技术发展” “实训脱离真实场景” “评价缺乏过程支持”等核心问题。"
- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 4): "旨在破解信息技术课程长期存在的 “内容滞后于技术发展” “实训脱离真实场景” “评价缺乏过程支持”等核心问题。"
- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 6): "完成“前沿技术术语辨识测试”"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 6): "正确人数"
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "系统每日自动采集...生成包含原理动画...及沙箱实验(模拟智能合约开发)的混合资源包"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "系统根据操作记录自动生成优化建议"
- **fail** `tasks[0].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)与对照组(传统教学)"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 8): "在虚拟环境反复练习，再到实体设备操作时...设备宕机、配置丢失等严重错误"
- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 8): "再到实体设备操作时"
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "完成 Linux 系统配置"
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "正常次数"
- **fail** `tasks[1].interdependence` quote_not_found: quote not found in the PDF text (p. 7): "故障次数"
- **fail** `tasks[1].resources_context` quote_not_found: quote not found in the PDF text (p. 8): "在虚拟环境反复练习，再到实体设备操作时"
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[1].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "系统每日自动采集...生成包含原理动画...及沙箱实验(模拟智能合约开发)的混合资源包"
- **fail** `tasks[1].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "系统根据操作记录自动生成优化建议"
- **fail** `tasks[1].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)与对照组(传统教学)"
- **fail** `tasks[2].task_label` quote_not_found: quote not found in the PDF text (p. 7): "期末考试中展现出全方位优势"
- **fail** `tasks[2].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "期末考试中展现出全方位优势"
- **fail** `tasks[2].task_embodiment` quote_not_found: quote not found in the PDF text (p. 7): "期末考试中展现出全方位优势"
- **fail** `tasks[2].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "期末考试"
- **fail** `tasks[2].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "平均成绩"
- **fail** `tasks[2].interdependence` quote_not_found: quote not found in the PDF text (p. 7): "考试"
- **fail** `tasks[2].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[2].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "系统每日自动采集...生成包含原理动画...及沙箱实验(模拟智能合约开发)的混合资源包"
- **fail** `tasks[2].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "系统根据操作记录自动生成优化建议"
- **fail** `tasks[2].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)与对照组(传统教学)"
- **fail** `tasks[3].task_label` quote_not_found: quote not found in the PDF text (p. 8): "系统架构设计...故障诊断效率...技术预见力"
- **fail** `tasks[3].soc_major_group` quote_not_found: quote not found in the PDF text (p. 8): "智慧校园物联网系统” 实战项目"
- **fail** `tasks[3].task_embodiment` quote_not_found: quote not found in the PDF text (p. 8): "系统架构设计...跨学科协作"
- **fail** `tasks[3].knowledge_education` quote_not_found: quote not found in the PDF text (p. 8): "系统架构设计"
- **fail** `tasks[3].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 8): "实战项目"
- **fail** `tasks[3].interdependence` quote_not_found: quote not found in the PDF text (p. 8): "系统架构设计"
- **fail** `tasks[3].resources_context` quote_not_found: quote not found in the PDF text (p. 8): "跨学科协作"
- **fail** `tasks[3].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[3].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "系统每日自动采集...生成包含原理动画...及沙箱实验(模拟智能合约开发)的混合资源包"
- **fail** `tasks[3].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "系统根据操作记录自动生成优化建议"
- **fail** `tasks[3].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)与对照组(传统教学)"
- **fail** `tasks[4].task_embodiment` quote_not_found: quote not found in the PDF text (p. 8): "实验组课程满意度"
- **fail** `tasks[4].knowledge_education` quote_not_found: quote not found in the PDF text (p. 8): "课程体验"
- **fail** `tasks[4].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 8): "满意度达"
- **fail** `tasks[4].interdependence` quote_not_found: quote not found in the PDF text (p. 8): "满意度"
- **fail** `tasks[4].resources_context` quote_not_found: quote not found in the PDF text (p. 8): "满意度调查"
- **fail** `tasks[4].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[4].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "系统每日自动采集...生成包含原理动画...及沙箱实验(模拟智能合约开发)的混合资源包"
- **fail** `tasks[4].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "系统根据操作记录自动生成优化建议"
- **fail** `tasks[4].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)与对照组(传统教学)"
- **fail** `tasks[5].task_label` quote_not_found: quote not found in the PDF text (p. 9): "纵向追踪机制，每学期采集实验组与对照组学生的专业课程 GPA、竞赛获奖、实习评价"
- **fail** `tasks[5].soc_major_group` quote_not_found: quote not found in the PDF text (p. 9): "专业课程 GPA、竞赛获奖、实习评价等数据"
- **fail** `tasks[5].task_structure` quote_not_found: quote not found in the PDF text (p. 9): "专业课程 GPA、竞赛获奖、实习评价"
- **fail** `tasks[5].task_embodiment` quote_not_found: quote not found in the PDF text (p. 9): "纵向追踪机制"
- **fail** `tasks[5].knowledge_education` quote_not_found: quote not found in the PDF text (p. 9): "专业课程"
- **fail** `tasks[5].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 9): "职业发展"
- **fail** `tasks[5].interdependence` quote_not_found: quote not found in the PDF text (p. 9): "追踪机制"
- **fail** `tasks[5].resources_context` quote_not_found: quote not found in the PDF text (p. 9): "实习评价"
- **fail** `tasks[5].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[5].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "系统每日自动采集...生成包含原理动画...及沙箱实验(模拟智能合约开发)的混合资源包"
- **fail** `tasks[5].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "系统根据操作记录自动生成优化建议"
- **fail** `tasks[5].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)与对照组(传统教学)"
- **fail** `tasks[6].soc_major_group` quote_not_found: quote not found in the PDF text (p. 6): "教师备课周均耗时"
- **fail** `tasks[6].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "教学策略生成器"
- **fail** `tasks[6].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 4): "备课阶段"
- **fail** `tasks[6].interdependence` quote_not_found: quote not found in the PDF text (p. 4): "教学设计"
- **fail** `tasks[6].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "教学策略生成器"
- **fail** `tasks[6].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[6].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[6].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[6].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[6].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[6].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[6].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[6].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[6].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].soc_major_group` quote_not_found: quote not found in the PDF text (p. 4): "课堂即时反馈系统"
- **fail** `tasks[7].task_structure` quote_not_found: quote not found in the PDF text (p. 5): "为每位学生撰写千字个性化成长建议"
- **fail** `tasks[7].task_embodiment` quote_not_found: quote not found in the PDF text (p. 4): "课堂即时反馈系统"
- **fail** `tasks[7].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "学情诊断"
- **fail** `tasks[7].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 4): "学习状态预警"
- **fail** `tasks[7].interdependence` quote_not_found: quote not found in the PDF text (p. 5): "成长建议"
- **fail** `tasks[7].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "实时推送"
- **fail** `tasks[7].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[7].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "由教师团队进行教育学转化"
- **fail** `tasks[7].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "教师基于系统实时推送的“小组协作效能榜”，动态调整讨论分组策略...结合系统生成的“能力发展对比曲线”"
- **fail** `tasks[7].arms[1].ai_use_required` quote_not_found: quote not found in the PDF text (p. 4): "教师基于系统实时推送的“小组协作效能榜”"
- **fail** `tasks[7].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "教师基于系统实时推送的“小组协作效能榜”"
- **fail** `tasks[7].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)与对照组(传统教学)"
- **fail** `tasks[8].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "定制强化训练"
- **fail** `tasks[8].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 4): "强化训练方案"
- **fail** `tasks[8].interdependence` quote_not_found: quote not found in the PDF text (p. 4): "训练"
- **fail** `tasks[8].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "方案"
- **fail** `tasks[8].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "显著高于自主复习组"
- **fail** `tasks[8].arms[1].ai_use_required` quote_not_found: quote not found in the PDF text (p. 8): "系统自动推送精简版微课"
- **fail** `tasks[8].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "系统自动推送精简版微课"
- **fail** `tasks[8].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 8): "系统自动推送精简版微课"
- **fail** `tasks[9].soc_major_group` quote_not_found: quote not found in the PDF text (p. 1): "教学内容与行业实践的同步周期"
- **fail** `tasks[9].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "自动采集"
- **fail** `tasks[9].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 4): "自动整合"
- **fail** `tasks[9].interdependence` quote_not_found: quote not found in the PDF text (p. 1): "同步周期"
- **fail** `tasks[9].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "GitHub平台"
- **fail** `tasks[9].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "传统教材更新周期长"
- **fail** `tasks[9].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "传统教材更新周期长"
- **fail** `tasks[9].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "传统教材更新周期长"
- **fail** `tasks[9].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "传统教材更新周期长"
- **fail** `tasks[9].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "传统教材更新周期长"
- **fail** `tasks[9].arms[1].ai_use_required` quote_not_found: quote not found in the PDF text (p. 4): "自动整合...生成"
- **fail** `tasks[9].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "自动采集...提取核心知识点...自动整合"
- **fail** `tasks[9].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 4): "自动采集"
- **fail** `tasks[10].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "设备运维"
- **fail** `tasks[10].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 4): "成本"
- **fail** `tasks[10].interdependence` quote_not_found: quote not found in the PDF text (p. 4): "成本"
- **fail** `tasks[10].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "实验室"
- **fail** `tasks[10].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "对照组(传统教学)"
- **fail** `tasks[10].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "实验组(使用动态知识传递系统)与对照组(传统教学)"
- **fail** `tasks[11].task_embodiment` quote_not_found: quote not found in the PDF text (p. 4): "在 Web 端部署的虚拟实验室支持浏览器直接访问"
- **fail** `tasks[11].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "延迟"
- **fail** `tasks[11].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 4): "延迟"
- **fail** `tasks[11].interdependence` quote_not_found: quote not found in the PDF text (p. 4): "延迟"
- **fail** `tasks[11].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "延迟"
- **fail** `tasks[11].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 4): "优于 Labster 的专用客户端方案"
- **fail** `tasks[11].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 4): "优于 Labster 的专用客户端方案"
- **fail** `tasks[11].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 4): "优于 Labster 的专用客户端方案"
- **fail** `tasks[11].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 4): "优于 Labster 的专用客户端方案"
- **fail** `tasks[11].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 4): "优于 Labster 的专用客户端方案"
- **fail** `tasks[11].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 5): "四川、甘肃两地"
- **fail** `tasks[11].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 4): "优于 Labster 的专用客户端方案"
- **fail** `tasks[11].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 4): "优于 Labster 的专用客户端方案"
- **fail** `tasks[11].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "优于 Labster 的专用客户端方案"
- **fail** `tasks[11].arms[1].control_type` quote_not_found: quote not found in the PDF text (p. 4): "在 Web 端部署的虚拟实验室支持浏览器直接访问"
- **fail** `tasks[11].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 5): "四川、甘肃两地"
- **fail** `tasks[11].arms[1].n_arm` quote_not_found: quote not found in the PDF text (p. 4): "在 Web 端部署的虚拟实验室支持浏览器直接访问"
- **fail** `tasks[11].arms[1].arm_description` quote_not_found: quote not found in the PDF text (p. 4): "在 Web 端部署的虚拟实验室支持浏览器直接访问"
- **fail** `tasks[11].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 7): "数字孪生技术将虚拟参数映射至实体设备"
- **fail** `tasks[11].arms[1].ai_use_required` quote_not_found: quote not found in the PDF text (p. 7): "数字孪生技术将虚拟参数映射至实体设备"
- **fail** `tasks[11].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 7): "数字孪生技术将虚拟参数映射至实体设备"
- **fail** `tasks[11].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 7): "数字孪生技术将虚拟参数映射至实体设备"
- **fail** `tasks[2].results[3].stats` quote_not_found: quote not found in the PDF text (p. 8): "实验组在前沿技术认知类题目(如“解释 Transformer 架构的核心创新”)的得分率高达 92%，而对照组仅为 51%，其中 χ2 = 34.7, p < 0.001。"
- **fail** `tasks[2].results[4].stats` quote_not_found: quote not found in the PDF text (p. 8): "实验组在前沿技术认知类题目(如“解释 Transformer 架构的核心创新”)的得分率高达 92%，而对照组仅为 51%，其中 χ2 = 34.7, p < 0.001。"
- **fail** `tasks[2].results[4].effect` quote_not_found: quote not found in the PDF text (p. 8): "实验组在前沿技术认知类题目(如“解释 Transformer 架构的核心创新”)的得分率高达 92%，而对照组仅为 51%，其中 χ2 = 34.7, p < 0.001。"
- **fail** `tasks[2].results[2].stats:mean` number_not_in_quote: mean = 85.4 does not appear in its quote
- **fail** `tasks[3].results[0].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[3].results[2].stats:sd` number_not_in_quote: sd = 1.0 does not appear in its quote
- **fail** `tasks[3].results[4].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[3].results[6].stats:mean` number_not_in_quote: mean = 3.4 does not appear in its quote
- **fail** `tasks[3].results[6].stats:sd` number_not_in_quote: sd = 0.7 does not appear in its quote
- **fail** `estimates[est_E4_1]` source_cell_mismatch: effect 1.2 is not printed in the cited cell “4.3 ± 0.6” (Table 3, row “系统架构设计”, column “实验组得分 (均值 ± 标准差)”)
- **fail** `estimates[est_E4_2]` source_cell_mismatch: effect 1.3 is not printed in the cited cell “4.1 ± 0.7” (Table 3, row “故障诊断效率”, column “实验组得分 (均值 ± 标准差)”)
- **fail** `estimates[est_E4_3]` source_cell_mismatch: effect 1.5 is not printed in the cited cell “4.0 ± 0.8” (Table 3, row “技术预见力”, column “实验组得分 (均值 ± 标准差)”)
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 672 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].stats:n` number_on_page_not_in_quote: n = 300 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].stats:n` number_on_page_not_in_quote: n = 300 is on the cited page but not in the quote
- **warn** `tasks[3].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `estimates[est_E2_2]` number_not_in_source_row: mean_treat = 7 is not in the cited row “实验组” nor its SE row
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “对照组得分 (均值 ± 标准差)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “评分标准示例” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “对照组” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “操作总次数” of Table 4 is never cited although the panel is in use
- **warn** `estimates[est_E4_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[est_E4_2]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[est_E4_3]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[est_E4_4]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference

## Stability across runs (primary vs r2)

- tasks: 12 of 12 aligned (12 in r2); arms 6 of 6; outcomes 27 of 27
- estimands: 27 in both runs, 0 only here, 0 only in r2
- estimates: 25 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 36/48, arms 172/192
- design cells over 0 runs and the primary: 207 agree, 37 settled by a majority (uncertainty marker), 10 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also yes (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].ai_role`: 'ai_prepares_inputs' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].task_label`: 3 readings, no majority: physical_manual_tasks (1), other (1), analytical_problem_solving (1)
- `tasks[1].arms[1].ai_role`: 3 readings, no majority: ai_prepares_inputs (1), open_ended_assistance (1), ai_review (1)
- `tasks[2].task_label`: 3 readings, no majority: other (1), None (1), analytical_problem_solving (1)
- `tasks[2].arms[1].ai_role`: 'ai_prepares_inputs' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[3].arms[1].ai_role`: 3 readings, no majority: ai_prepares_inputs (1), open_ended_assistance (1), ai_review (1)
- `tasks[4].task_label`: None by 2 of 3 readings; also other (1)
- `tasks[4].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[4].task_structure`: 3 readings, no majority: closed (1), open_ended (1), None (1)
- `tasks[4].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[4].arms[1].ai_role`: 'ai_prepares_inputs' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[5].task_label`: None by 2 of 3 readings; also other (1)
- `tasks[5].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[5].task_structure`: 3 readings, no majority: open_ended (1), closed (1), None (1)
- `tasks[5].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[5].arms[1].ai_role`: 'ai_prepares_inputs' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[7].task_embodiment`: 'remote' by 2 of 3 readings; also co_present (1)
- `tasks[7].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also ai_prepares_inputs (1)
- `tasks[8].task_label`: 3 readings, no majority: other (1), None (1), analytical_problem_solving (1)
- `tasks[9].task_label`: None by 2 of 3 readings; also other (1)
- `tasks[9].soc_major_group`: 3 readings, no majority: not_applicable (1), 25 (1), None (1)
- `tasks[9].task_structure`: 'closed' by 2 of 3 readings; also None (1)
- `tasks[9].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[9].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[9].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also expert (1)
- `tasks[9].arms[1].sample_population_type`: 3 readings, no majority: ai_alone (1), professionals_in_domain (1), other (1)
- `tasks[9].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also expert (1)
- `tasks[9].arms[1].ai_role`: 'ai_prepares_inputs' by 2 of 3 readings; also ai_only (1)
- `tasks[9].arms[1].is_agentic`: False by 2 of 3 readings; also True (1)
- `tasks[10].task_label`: None by 2 of 3 readings; also other (1)
- `tasks[10].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[10].task_structure`: 'closed' by 2 of 3 readings; also None (1)
- `tasks[10].task_embodiment`: 'physical' by 2 of 3 readings; also None (1)
- `tasks[10].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also ai_alone (1)
- `tasks[10].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also ai_alone (1)
- `tasks[10].arms[1].ai_role`: 3 readings, no majority: other (1), ai_only (1), ai_prepares_inputs (1)
- `tasks[10].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[11].task_label`: None by 2 of 3 readings; also other (1)
- `tasks[11].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[11].task_structure`: 'closed' by 2 of 3 readings; also None (1)
- `tasks[11].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[11].arms[0].sample_population_type`: 'ai_alone' by 2 of 3 readings; also other (1)
- `tasks[11].arms[1].sample_population_type`: 'ai_alone' by 2 of 3 readings; also other (1)
- `tasks[11].arms[1].is_agentic`: False by 2 of 3 readings; also True (1)
