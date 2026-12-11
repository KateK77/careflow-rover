# 执行前核验（不计入360项）

1. 读取本包README、manifest、冻结用例和所有执行规则；运行verify_suite.py。原文、用例、顺序、断言、ID均冻结。若文件不一致，停止执行受影响集并报告，不自修测试哈希。
2. 核对实际应用为CareFlow Rover，而非careflow-ehr、AdaCare、CareMatch等同机站点。记录实际base URL、本地仓库绝对路径、git remote、branch、HEAD、git status、应用声明版本。路径和端口未知从连接的页面、现有README及用户提供信息核实；不要假造。
3. 版本描述以本包原文为评估基线；应用可能尚未完整实现V3，不能以旧README弱化明确的新要求。保留V1/V2/V3和此前报告；检测到旧测试包时隔离目录，禁止重命名冒充当前360项。
4. 用已连接、用户指定的浏览器执行真实CUA；先读取该工具的操作说明。记录浏览器版本、viewport CSS尺寸、时区、当前应用时间、服务器/浏览器时差、日期、语言和Mobile Preview模式。五个viewport必须有真实尺寸证据，不能用截图物理像素代替CSS px。
5. 读取本项目公开demo账户与角色说明；以UI确认真实账户全名、角色、用户名。不得读取/保存session token、生产密码。确认nurse01.demo是否存在；缺少是可发现性测试的证据，不编造账户。
6. 确认只连接合成临床模拟数据。默认用户已授权在本任务范围内对专属测试记录进行模拟写入；发现真实患者或外部真实临床系统立即停止相关操作。不要要求用户对每条测试重复授权。
7. 执行前备份已有环境只属于保护性setup：如已有本地权限，读取并按项目说明保存数据库/上传目录一致性备份，不覆盖原文件；不得修改数据、运行migration、seed、reset或升级应用。没有主机访问不能声称已备份；使用已经隔离的演示环境可继续普通可逆/专属记录测试。重置用例须另有可抛弃克隆。
8. 填写environment.json和fixture_bindings.json，按FIXTURE_PLAN逐项绑定。记录UI发现的真实患者ID、MRN、encounter、order、occurrence、task、specimen、conversation、note、device及账号。样例Emily Carter/SYN-10027/PAT-SYN-10027不是存在证明。
9. 冻结应用文档中的角色矩阵、允许状态转换、演示阈值、时间窗、上传类型/大小、轮询间隔、会话及条码TTL、时区、班次/24h窗口定义。缺定义可先记录观察，但不可看见失败后反向编一条更宽规则使其通过。
10. 对必需界面功能做可达性检查。缺失功能直接在对应测试记FAIL；无专用边缘fixture、受控故障实例、摄像头或独立会话则在相关用例记BLOCKED或严格适用门槛下N/A，继续不依赖它的后续测试。
11. 确认截图和下载目录可写、输出可持久保存；不得用shell/API替代应用UI。工具正常读取、写证据、计算hash、解析测试、读取版本/git metadata不属于绕过UI。不得通过数据库/请求造测试结果。
12. 首次运行输出简短preflight结论后自动从CFR3-001开始；恢复运行先读checkpoint/results/attempts/batch reports/upload receipt，再核查现场。遇到不确定已提交事件先只读确认，不能重试消耗性动作。
