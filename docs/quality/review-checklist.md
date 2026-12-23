# 代码审查清单

本清单用于新功能、缺陷修复、兼容性改动和依赖升级的审查。按风险优先，不能以“能编译”替代未完成的项目级检查。

## 需求与边界

- [ ] 需求目标、非目标、用户可观察行为清楚。
- [ ] Minecraft 目标版本、最低兼容版本和已验证版本已记录；用户给出的版本号保持原样，没有被擅自截断、补段或改写。
- [ ] 对陌生/前沿版本如有疑问，已按 `server-api/minecraft-version-integrity.md` 使用原样 Wiki URL 核验，且核验失败没有被解释为可自动改用其它版本。
- [ ] Spigot/Paper 选择符合用户要求；未明确时没有引入 Paper-only API。
- [ ] NMS/CraftBukkit/反射使用已经得到明确许可并有版本证据。
- [ ] 改动范围没有夹带无关重构、依赖升级或格式化噪声。

## API 与证据

- [ ] 新增的服务端、PluginBase、外部插件类型和成员已按精确版本查询。
- [ ] 证据记录包含坐标/版本、来源、相对路径或锚点、实际签名和适用边界。
- [ ] 已检查弃用、实验性、线程、取消语义和最低版本存在性。
- [ ] 没有用旧项目代码、网络摘要或 AI 记忆作为唯一依据。
- [ ] 证据缺失处没有通过猜测方法名、反射字符串或宽泛异常处理掩盖。

## PluginBase

- [ ] 主类继承 `BukkitPlugin`，没有覆写 `onLoad`、`onEnable`、`onDisable`。
- [ ] Options 与实际使用的数据库、Adventure、Bungee、经济、动态库能力一致。
- [ ] 已复用职责匹配的模块；新增常驻入口默认使用本地 `AbstractModule` + `@AutoRegister`，没有手动重复构造或另写生命周期分发。
- [ ] 模块自身监听优先调用继承的 `registerEvents()`，重载后一次事件仍只处理一次。绕过框架便捷方法时，有具体能力缺口和明确的清理责任人。
- [ ] `@AutoRegister` 类具备正确继承关系和主类构造器。
- [ ] `requirePlugins`、`priority` 与 `plugin.yml` 依赖声明一致。
- [ ] `paper` 模块若被引入，原因是 Spigot/Paper 双端物品/库存兼容或已验证的对应框架能力。
- [ ] 主类按需覆写 `initItemEditor()`、`initInventoryFactory()` 并调用 `PaperFactory`。
- [ ] 箱子容器菜单已按项目统一版本查询 `gui` 模块；若使用配置动作或语言，已按实际启用模块查询 `actions`、`l10n`，且没有把框架源码当作完整业务菜单示例。
- [ ] 调度、重载、数据库和停用路径符合框架生命周期。

## 业务结构与状态

- [ ] 主类只负责项目级编排，业务逻辑位于职责清晰的包和模块。
- [ ] 可选插件 API 被隔离，缺失时核心功能不会类加载失败。
- [ ] 嵌入式外部依赖已按项目锁定的 Maven Central GAV 核对 POM、sources/Javadoc、传递依赖、许可证、实际包名与重定位；没有用文档示例版本替代项目版本。
- [ ] 配置键、默认值、类型、错误和迁移行为完整。
- [ ] Bukkit 枚举或注册表类型没有使用 `Enum.valueOf(...)`/`Material.valueOf(...)` 解析；已使用 `Util.valueOr(...)`、`Util.valueOrNull(...)` 或相应 `Util.parse*` 包装方法，并处理默认值/`null`。
- [ ] 硬编码菜单和其它代码创建/编辑物品图标时优先使用 `AdventureItemStack`；不使用 Adventure 的既有路径或发光/模型等辅助操作使用 `ItemStackUtil` 的已验证方法，没有在业务代码重复散落裸 `ItemMeta` 读改写流程。
- [ ] 构建脚本已安装 `item-nbt-api` 时，真实 `ItemStack` 自定义数据只通过项目适配层的 `NBT.get(...)`/`NBT.modify(...)` 读写；没有使用 `PersistentDataContainer`、`PersistentDataType` 或 `ItemMeta#getPersistentDataContainer()` 保存同一数据。
- [ ] 没有 `new NBTItem(...)`、`applyNBT(...)`、`clearCustomNBT()`、`mergeNBT(...)`、`mergeCustomNBT(...)`、`convertItemtoNBT(...)`、`convertNBTtoItem(...)` 或相关旧数组转换路径；发现 `@Deprecated` 时已阅读弃用描述和替代项。
- [ ] `ItemMeta` 写回在 NBT 修改之后，或使用 `NBT.modifyMeta(...)`；不存在 `setItemMeta(...)` 覆盖先前 NBT 修改的路径。
- [ ] Minecraft `1.20.5+` 的自定义业务数据继续使用 `NBT.get(...)`/`NBT.modify(...)` 的 `custom_data` 范围；只有确有 vanilla component 需求且成员已核验时才使用 component API。
- [ ] 箱子容器菜单为每位玩家创建独立 Holder/会话实例；共享配置模型不保存玩家、分页、点击锁或异步状态。
- [ ] 菜单顶部库存的 Holder、有效 slot、点击、拖拽、玩家背包和输入槽的允许/取消策略明确且已走查。
- [ ] 菜单关闭、玩家退出、重载、停用和父子菜单跳转不会遗留旧实例、临时物品、任务或可执行的异步回调。
- [ ] 配置菜单中的 Action 已注册并在 Java 业务校验后执行；L10n 仅管理用户文本，不绕过权限、事务或 slot 路由。
- [ ] `ItemPacketModifier` 只生成客户端虚拟展示，不用 Lore/NBT 承载真实业务状态；展示追加幂等、客户端回传准确还原、包监听器在重载/停用时释放，且回调不阻塞或越过线程边界访问 Bukkit 状态。
- [ ] `EvalEx-j8` 的每个公式均定义变量白名单、输入类型/范围、结果类型/边界、`BigDecimal` 精度/舍入、解析失败回退和业务副作用前校验；缓存表达式没有跨玩家/线程共享可变变量。
- [ ] 玩家/实体/世界/库存对象在延迟或异步操作前重新验证。
- [ ] 任务、监听器、连接、文件和缓存有明确清理责任。
- [ ] 重载不会保留旧任务、旧监听器、旧配置或已关闭资源的引用。
- [ ] 高频事件和任务有性能边界，不执行无界扫描或阻塞 I/O。

## 交付信息

- [ ] 构建命令和真实结果已记录。
- [ ] 未执行的服务端启动、跨版本或外部依赖测试已明确标出。
- [ ] 已知兼容性边界、风险和回退行为写入交付说明。
