# K70Pro-HackiOS26

Redmi K70 Pro（manet）上的 HackiOS / XNU 启动、GSI 运行与设备适配社区研究。

> 实验性项目：目前不代表已经完成 K70 Pro 原生 iOS 26 移植，也不是 Apple 官方产品。

## 快速入口｜选择你要看的内容

| ① GSI 现成方案研究 | ② 自主构建 iOS 研究 |
|---|---|
| 研究已有 HackiOS GSI：安装、启动、实机运行、兼容性和持久化。 | 研究从启动环境、XNU 内核到设备驱动的构建与适配。 |
| [进入 GSI 分支](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/gsi) | [进入主分支](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/main) |
| [GSI 文档总览](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/blob/gsi/docs/gsi/README.md) | [主项目研究记录](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/main) |
| [持久化启动研究](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/blob/gsi/docs/gsi/PERSISTENT_BOOT.md) | [驱动兼容性表](docs/DRIVER_MATRIX.md) |

不知道选哪个？想先体验现有 GSI，选左边；想研究自己构建启动环境和系统适配，选右边。

---

# ① GSI｜现成 HackiOS GSI 研究

本分支集中整理上游 GSI 的来源、安装、K70 Pro 实测、兼容性问题和持续启动研究。

## 当前实机测试

设备：Redmi K70 Pro（manet）  
芯片：Snapdragon 8 Gen 3（SM8650）  
架构：ARM64

| 测试项目 | 结果 |
|---|---|
| GSI 启动与运行 | 正常 |
| Wi-Fi | 正常 |
| 蓝牙 | 正常 |
| GPU | 尚未正常工作，调查中 |

## GSI 文档入口

- [GSI 分支文档总览](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/blob/gsi/docs/gsi/README.md)
- [中文：GSI 持久化启动研究](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/blob/gsi/docs/gsi/PERSISTENT_BOOT.md)
- [上游 GSI 安装指南](https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/doc/gsi/install.md)
- [上游 GSI 源码分支](https://github.com/oosexgang/hakios-xnu-kernel/tree/gsi)
- [GSI 源码项目](https://github.com/oosexgang/hakios-gsi)

## 来源、作者与版权

本项目使用并研究上游 HackiOS GSI。原始镜像、上游代码和第三方组件并非本仓库原创。

上游项目：[oosexgang/hakios-xnu-kernel](https://github.com/oosexgang/hakios-xnu-kernel)

上游 NOTICE 与致谢：[查看原始声明](https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/NOTICE.md)

上游 README 列出的开发者：

@oodze、@netusd、@chainarb、@wryzzew、@hxfuxyyXD、@hualuo520。

该名单是上游项目开发者名单，不代表每个人都单独制作了 GSI 镜像或所有组件。

原始镜像：`HackiOS-GSI-iOS27.2-arm64.img.xz`

[上游下载地址](https://drive.google.com/file/d/1FKeFIig5hh92RVkNp7Mi3KDN7nO36Bj5/view)

SHA-256：

`1e0526052f11eb77bb7e532b631625b4518a0ae8a1a997cbc290d659fa3ee5b5`

各组件遵循其原始许可证和版权声明；Apple 系统镜像、固件及商标归各自权利人所有。重新分发前请查阅上游 LICENSE、NOTICE 和第三方许可证。

---

# ② 主分支｜自主构建与设备移植研究

这一部分不是安装现成 GSI，而是研究如何为 Redmi K70 Pro 建立自己的启动环境、适配 XNU，并逐步实现硬件支持。

## 研究路线

1. **启动环境**：研究设备启动链、固件交接和可回退的临时启动方式。
2. **内核适配**：研究 XNU 与 SM8650 平台之间的兼容性。
3. **基础硬件**：逐步调查显示、触控、存储、USB 和电源管理。
4. **网络与图形**：研究 Wi-Fi、蓝牙及 GPU 驱动适配。
5. **调试验证**：记录启动日志、设备树和实际运行结果。

## 主分支资料入口

- [主分支文件与研究记录](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/main)
- [安全说明](docs/SAFETY.md)
- [设备驱动兼容性表](docs/DRIVER_MATRIX.md)

设备目标：Redmi K70 Pro（manet）  
SoC：Qualcomm Snapdragon 8 Gen 3（SM8650）  
架构：ARM64

## 重要技术说明

iOS 不是通用 ARM64 系统。仅有 ARM64 处理器并不足以启动 iOS，还需要匹配的固件交接、平台支持、启动环境、系统组件和设备驱动。

iPhone IPSW 或其他 Android 设备的内核不能直接视为与 K70 Pro 兼容。

临时／内存启动也不代表整个 iOS 系统都必须放进 RAM；启动载荷和系统根文件系统可以分开设计，具体实现仍需研究验证。

> 当前状态：本仓库是实验性研究框架，不宣称已经构建出可在 K70 Pro 上完整启动的原生 iOS 系统。

---

## 安全与项目声明

不要刷入未经验证的 boot、vendor_boot、init_boot、vbmeta、super 或分区镜像。研究初期应避免改写 Android 分区，并保留可恢复方案。

本项目为独立社区研究，与 Apple、Xiaomi 或 Qualcomm 无官方隶属、合作或背书关系。请尊重所有原作者、版权声明及适用许可证。
