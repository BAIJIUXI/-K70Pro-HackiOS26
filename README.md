# HackiOS 27

## Redmi K70 Pro 运行 HackiOS 27

**目标设备：** Redmi K70 Pro（manet）

这是一个围绕 Redmi K70 Pro 开展的 HackiOS 27 实验与适配研究项目，主要研究启动环境、XNU 内核、硬件适配以及 GSI 启动和持久化方案。

> 本项目为实验性社区研究，并非 Apple 官方产品。目前的 DSU 真机启动验证不代表已经完成原生 iOS 移植。

---

## DSU GSI 真机启动进展

目前已经通过 Android 的 **DSU 方式启动 HackiOS GSI**，并在 Redmi K70 Pro 上完成真机启动验证。

这意味着现有 GSI 已经能够在目标设备上启动运行。接下来的工作主要围绕系统适配、数据保留以及脱离 DSU 后的独立启动展开。

<badge color="success">已有真机启动验证</badge>

---

## DSU GSI 安装与下载

已有 HackiOS GSI 已在 Redmi K70 Pro 上完成 DSU 真机启动验证。

- [查看 GSI 安装说明、镜像信息与校验值](https://github.com/BAIJIUXI/-K70Pro-HackiOS27/blob/gsi/docs/gsi/README.md)
- [查看上游 DSU GSI 安装教程](https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/doc/gsi/install.md)
- [下载原始 GSI 镜像](https://drive.google.com/file/d/1FKeFIig5hh92RVkNp7Mi3KDN7nO36Bj5/view)

---
## 🚀 GSI 双方案启动入口

目前收录两种不同的 HackiOS GSI 方案。

### 🟢 方案一：HackiOS GSI · iOS 27.2

**状态：Redmi K70 Pro 已完成 DSU 真机启动验证**

- DSU 启动与系统运行
- UEFI 启动环境研究
- GSI 数据保留与永久固化研究

**[进入 HackiOS GSI 研究资料](https://github.com/BAIJIUXI/-K70Pro-HackiOS27/tree/gsi/docs/gsi)**

---

### 🟢 方案二：iGSI · 20261225-4

**状态：Redmi K70 Pro 多项硬件功能实测可用**

**空间要求：50GB 以上**

| 功能可用 | 暂不可用 |
|---|---|
| Wi-Fi、声音、蓝牙 | USB 调试 |
| 震动、GPS、屏幕旋转 | App Store |
| 亮度、GPU、读卡 | Apple ID 服务 |
| 快充 | Face ID、指纹 |

**[查看 iGSI 详细测试记录](docs/gsi/IGSI.md)**

**[查看 iGSI 官方发布页](https://github.com/erfanoabdi/iGSI/releases/tag/20261225-4)**

---

## 选择研究方向

### ① 自主构建 iOS 27

**状态：研究中**

从零开始研究 Redmi K70 Pro 的 HackiOS 27 构建与设备适配，包括：

- 开发环境与构建工具准备
- UEFI 启动环境研究
- XNU 内核构建与适配
- 设备树、硬件接口与驱动研究
- 显示、触控、网络及 GPU 适配
- 启动日志、调试与真机验证

**[进入自主构建研究中心](docs/README.md)**

---

### ② GSI 永久固化启动

**状态：研究中**

以目前已经完成 DSU 真机启动验证的 HackiOS GSI 为基础，研究如何让 GSI 在重启后保留启动状态，并探索后续独立启动方案。

研究内容包括：

- DSU Sticky Mode 持续启动
- GSI 数据与配置保留
- Apple 固件下载与保存
- UEFI 启动环境研究
- 启动链分析与持久化方案
- 启动失败恢复及分区安全

**[进入 GSI 永久固化研究](https://github.com/BAIJIUXI/-K70Pro-HackiOS27/blob/gsi/docs/gsi/PERSISTENT_BOOT.md)**

---

## 上游来源与作者致谢

本项目使用的原始 HackiOS GSI 并非本仓库原创。

- 上游项目：[OOSEX GANG / HakiOS](https://github.com/oosexgang/hakios-xnu-kernel)
- 上游开发者：@oodze、@netusd、@chainarb、@wryzzew、@hxfuxyyXD、@hualuo520
- 原始镜像：HackiOS-GSI-iOS27.2-arm64.img.xz
- SHA-256：`1e0526052f11eb77bb7e532b631625b4518a0ae8a1a997cbc290d659fa3ee5b5`

原始代码、镜像及第三方组件的版权和许可证归各自作者所有。本仓库主要记录 Redmi K70 Pro 的独立测试、适配和研究。

## 设备信息

| 项目 | 信息 |
|---|---|
| 设备 | Redmi K70 Pro |
| 设备代号 | manet |
| SoC | Snapdragon 8 Gen 3 |
| 平台 | SM8650 |
| 架构 | ARM64 |
| 自主构建目标 | iOS 27 |
| 现有 GSI 版本 | iOS 27.2 |

---

## 项目声明

本项目与 Apple、Xiaomi、Qualcomm 无官方隶属、合作或背书关系。

GSI 真机启动验证不代表所有硬件功能均已适配，也不代表设备已经实现原生 iOS 启动。所有尚未完成的功能均以实际测试结果为准。

请尊重上游作者、原始项目、版权声明及适用许可证。不要随意刷写未经验证的底层分区镜像。

本项目仅用于个人学习与技术研究，非商业用途。
若原作者认为有不妥，请联系删除或调整。
