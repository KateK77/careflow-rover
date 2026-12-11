# 交给新 Codex 的完整执行 Prompt

请执行我上传的 CareFlow Rover V3 独立 CUA 测试包，共 **360 项**，Suite ID `careflow-rover-v3-independent-cua-360-20261210`，CFR3-001～CFR3-360。

这是**执行评测任务，不是开发或修复任务**。只针对这次包内原文与冻结用例；不要替换为之前387项、应用自带tests或其他网站的测试。所有项目初始NOT_RUN，不得编造PASS。

1. 先解压并阅读README、PREFLIGHT、FIXTURE_PLAN、EVALUATION_RULES、manifest和all_tests.json；运行离线verify_suite.py验证数量、源文档和哈希。按源文档评估，不删除/新增/改写/弱化任何用例、顺序、断言、难度或预期。
2. 核对实际CareFlow Rover网站、URL、仓库路径、git branch/HEAD/status与版本。文档建议仓库为KateK77/careflow-rover，但必须核实，不要向careflow-ehr或其他clone上传。实际URL和演示凭据从我已提供的信息、连接页面、项目README/演示卡确定；不要猜端口或密码。确实缺少URL时一次简短询问，同时先完成可独立进行的包校验。
3. 使用我连接并指定的浏览器做**真实CUA**。先读取浏览器工具说明。应用操作只用可见UI：点击、输入、滚动、浏览器导航、文件选择器和截图。不得用API、requests/curl、SQL、Django shell、应用源码推断、Playwright/Selenium脚本、DOM/JS注入代替。shell只用于包/证据/统计/Git等辅助工作。
4. 所有临床写入仅合成模拟环境和专属测试记录，按fixture计划绑定真实ID。普通范围内的UI模拟操作已获授权，不要逐项问我。不要修改应用代码/冻结测试、迁移/重播seed、改服务器时间、覆盖旧报告、重置共享demo数据库。无法建立的特殊场景记BLOCKED，不偷偷改库造fixture。重置用例仅可在已确认可抛弃的克隆中执行；无克隆直接BLOCKED并继续。
5. 保持顺序，每20项一批，18批。每例立即记录证据和结果；每批归档后自动继续后续项目，不要完成一批就停下来等“继续”。只有真正必须用户提供信息/权限或工具不可恢复时停在受影响边界；其余不依赖项目继续。
6. 每例执行前记录账号、患者/encounter、目标记录ID、初始状态、实际fixture与唯一marker。一例内完成所有预期，包括指定的MAR/Brain/summary/trend/history/timeline/audit跨模块核对、刷新或重登录。保护样本独立性，不能把已给药或已采集对象拿来做下一例正常流程。
7. 特别严格验证：最新HR84→86及多级更正、旧测量不取代更新测量、stale/duplicate correction、LDA评估不移除且移除须unchecked明确确认、任务理由及停用员工归属、四类不可用药物从开放列表/待办/交班排除但历史保留、旧表单拒绝、聊天草稿/日期/窄屏、通知current/legacy精确会话与权限撤销、两人血制品验证和交班真实换账号。
8. 功能明确违背要求记FAIL；缺环境/fixture导致无法验证记BLOCKED；只有JSON明确适用门槛可NOT_APPLICABLE。功能缺失不是BLOCKED。不能只看到按钮就PASS。每例逐断言记实际结果及证据；部分已发现失败仍记FAIL并说明未验证断言。每种状态保留在总数里。
9. 使用独立目录 `experiments/round-03/cua-evaluation/careflow-rover-v3-independent-cua-360-20261210/runs/<RUN_ID>/` 保存results.json/csv、attempts.jsonl、checkpoint.json、environment.json、fixture_bindings.json、evidence/、batch_reports/、upload_receipts/。不要覆盖任何已存在run；同一次中断恢复用原RUN_ID。冻结文件在suite副本保存且不改哈希。
10. 恢复任务时，先读最近checkpoint、results、attempts及批次报告，再核对远端最新commit和当前浏览器现场。明确最后已判定ID、中断ID、最后实际动作/目标、已核验上传批次与下一项。若上次可能提交给药、采样、签署、反应或确认，先只读检查记录/历史再继续，禁止重复提交。已PASS/FAIL/BLOCKED/N/A项不自动重跑。
11. 每20项做批次报告和校验和。如会话已有向正确Rover仓库上传结果的授权，创建不覆盖旧工作的结果分支，提交**本测试集及结果证据**并推送；不得改应用、合并主分支或force-push。未获远端写入授权/身份不明则先完成并保存本地，不默认要求我每批批准。上传后核对实际remote branch/commit及本批文件hash，再记verified receipt。不能因为checkpoint写UPLOAD_PENDING就说上传失败，也不能只看push返回就声称所有文件核验成功。
12. 每批给简短进度：当前ID范围、本批与累计PASS/FAIL/BLOCKED/N/A/NOT_RUN、剩余数量、主要阻碍、证据位置、最后已核验commit。工具中断时先保存checkpoint；不要无证据说完成。
13. 全部处理后交付 `CareFlow_Rover_V3_CUA_Final_Results_<RUN_ID>.zip`：逐例结果、attempts、checkpoint、环境/fixture绑定、批次报告、截图、缺陷列表、BLOCKED/N/A原因、coverage与三个分母指标、源规范和套件哈希、远端receipt（如有）。技术架构review单列，不计入360项通过率。

现在开始核验环境与测试包，然后从最早尚未判定的项目继续。不要实际执行本prompt之外其他网站的工作。
