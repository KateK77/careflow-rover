# CareFlow Rover V3 — 独立 CUA 测试包

本包依据你本次上传的完整 V3 description 设计，包含 **360 项、21 个功能域、4 个难度**。这是新设计的冻结测试集，尚未执行；不是应用自带测试结果，也不替代旧对话中的 387 项包。不得覆盖、合并或假定旧包同号测试等价。

Suite ID：`careflow-rover-v3-independent-cua-360-20261210`。Test ID：`CFR3-001`—`CFR3-360`。

| 难度 | 数量 |
|---|---:|
| Easy | 25 |
| Medium | 148 |
| Hard | 171 |
| Complex | 16 |

这些难度描述执行复杂度。Hard较多，因为床旁护理的关键要求集中于错误阻止、历史保留、权限变化及时间边界。用例不做角色×浏览器×屏幕×字段的笛卡尔积；将代表性完整流程的同步断言合并，以控制总量。

## 给新 Codex 的文件

上传整个ZIP，再粘贴同包 `CODEX_EXECUTION_PROMPT.md` 的内容。提供实际应用URL、专用仓库/本地路径（若已知）即可；不要用其他应用的端口猜测Rover地址。账户从本项目README或公开演示卡读取，不猜密码。

推荐按序每20项一批：18个完整批次，共18批。每例立即保存结果和checkpoint；每批结束归档并在已授权的正确Rover仓库中提交结果。没有远端授权时先保存本地，不妨碍测试。中断时先核对现场和记录，绝不盲目重复给药、采集、签署、交班、反应上报或重置。

## 文件

- `description_v3_source.txt`：本次原文逐字节副本，SHA-256 `ff1560b4d78e4541790d39718ddf75bf9809011e48d32b398883c930662b824b`。
- `test_cases/all_tests.json`：权威用例；CSV便于筛选；Markdown便于人阅读。
- `coverage_matrix.csv` / `coverage.json`：功能域、需求追溯及范围；各模块主测试ID分区，无重复计数。
- `PREFLIGHT.md`：环境、版本、合成数据、账户、UI能力与fixture核验。
- `FIXTURE_PLAN.md`：独立夹具、动态绑定、时间和权限基线、状态冲突及清理规则。
- `EVALUATION_RULES.md`：PASS/FAIL/BLOCKED/N/A、证据标准和CUA边界。
- `CODEX_EXECUTION_PROMPT.md`：可直接交接的执行指令。
- `templates/`：空白结果、attempts、checkpoint、环境与夹具绑定模板；不是结果证据。
- `fixtures/`：三份无敏感内容的上传测试文件。
- `NON_CUA_REVIEW.md`：仅靠UI不能证明的技术要求，单独列出且不计入360项。
- `verify_suite.py`、`suite_manifest.json`、`SHA256SUMS.txt`：离线完整性校验。

## 先校验

解压后在包根目录运行：`python verify_suite.py`（Windows也可用 `py -3 verify_suite.py`）。只读取包文件，不连接应用。输出的校验成功只表示测试包一致，**不表示应用测试通过**。

所有用例初始状态均为NOT_RUN。可选能力仅按明确适用条件排除，不能因功能失败或fixture缺失随意N/A。界面功能缺失应FAIL；账号/外部设备/时间夹具不足导致无法实施应BLOCKED；全部保留在报告分母中。总结果必须报告每种状态和未验证断言。

## 范围与限制

以本次Description为产品要求，不从Epic真实产品推导额外行为。未访问其外部参考链接，也未读取应用源代码或实际网站；不声称所有fixture已经存在。§21数据规模是recommended targets，不将40患者/200医嘱之类目标当硬性UI通过阈值。相机、软键盘、受控网络故障、历史inactive actor/legacy notification、并发旧表单等依赖专门环境；缺少时诚实记录。

优先验证V3更正链、任务归属与停用员工、聊天草稿/跨日时间、通知精确来源与访问撤销、失效药物排除及历史保留、LDA评估/移除分离。数据库事务/索引/CSRF/真实服务端参数篡改防护等须另行技术审查，不用截图替代这些结论。
