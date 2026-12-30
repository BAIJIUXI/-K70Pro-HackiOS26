# HackiOS GSI 持久化启动研究

目标设备：Redmi K70 Pro（manet）
当前状态：研究中，尚未完成永久启动验证。

## 一、当前启动流程

澎湃 OS / Android → DSU HackiOS GSI → HackiOS 设置界面 → Wi-Fi → 下载 Apple 固件 → 启动 iOS。

第一阶段目标是让 DSU GSI 在重启后继续启动。

## 二、尝试启用持续启动

进入 HackiOS GSI 后，在 Root 终端执行：

    su -c 'gsi_tool enable'

此命令尝试启用 DSU Sticky Mode，K70 Pro 是否支持仍需实测。

## 三、验证方法

1. 进入 HackiOS GSI。
2. 执行启用命令。
3. 重启手机，观察是否继续进入 GSI。
4. 再次重启，检查启动目标是否保留。
5. 如果返回澎湃 OS，记录实际结果和错误信息。

## 四、关闭持续启动

在支持该命令的环境中执行：

    su -c 'gsi_tool disable'

## 五、保护下载数据

不要随意移除 DSU 或执行 Discard，以免丢失已下载的固件和安装进度。

## 六、真正的永久启动研究

DSU Sticky Mode 不等于原生 UEFI 永久启动。

后续需要研究 K70 Pro 启动链、UEFI 启动入口、内核加载、持久化存储和原系统恢复机制。

在没有验证之前，不要直接修改 boot、vendor_boot、init_boot、vbmeta 或 super 分区。

## 七、上游资料

安装说明：https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/doc/gsi/install.md
设置说明：https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/doc/gsi/setup.md
GSI 架构：https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/doc/gsi/gsi.md
Android DSU 官方说明：https://developer.android.com/topic/dsu
