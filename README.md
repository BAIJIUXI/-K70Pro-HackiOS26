# K70Pro-HackiOS26

面向 Redmi K70 Pro（manet）的 HackiOS / XNU 启动与 GSI 兼容性社区研究项目。

> 本项目属于实验性研究，并非已经实现的原生 iOS 26 移植，也不是 Apple 官方产品。

## 项目分支

- [GSI 分支](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/gsi)：GSI 整合、安装、兼容性和 GPU 研究。
- [主分支](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/main)：设备架构、启动链及主项目研究。

## GSI 来源与开发者

本项目使用并研究上游 HackiOS GSI，原始镜像和上游代码并非本仓库原创。

- 上游项目：https://github.com/oosexgang/hakios-xnu-kernel
- GSI 分支：https://github.com/oosexgang/hakios-xnu-kernel/tree/gsi
- GSI 源码：https://github.com/oosexgang/hakios-gsi
- [安装指南](https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/doc/gsi/install.md)
- [上游 NOTICE](https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/NOTICE.md)

上游 README 列出的开发者：
@oodze、@netusd、@chainarb、@wryzzew、@hxfuxyyXD、@hualuo520。

以上是上游开发者名单，不代表每个人都单独制作了 GSI 镜像或所有组件。

**原始镜像：** `HackiOS-GSI-iOS27.2-arm64.img.xz`

[原始下载地址](https://drive.google.com/file/d/1FKeFIig5hh92RVkNp7Mi3KDN7nO36Bj5/view)

**SHA-256：**
`1e0526052f11eb77bb7e532b631625b4518a0ae8a1a997cbc290d659fa3ee5b5`

各组件版权及许可遵循上游声明和第三方原始许可证。Apple 系统镜像、固件及商标归其各自权利人所有。

## Redmi K70 Pro 实机测试

设备：Redmi K70 Pro（manet）  
芯片：Snapdragon 8 Gen 3（SM8650）  
架构：ARM64

| 测试项目 | 结果 |
|---|---|
| GSI 启动与运行 | 正常 |
| Wi-Fi | 正常 |
| 蓝牙 | 正常 |
| GPU | 尚未正常工作，调查中 |

以上为本仓库独立实机测试结果，不代表上游官方兼容性承诺。

## GSI 持久化启动研究

研究目标是让 GSI 在重启后持续启动，并保留相关数据。

目前仍处于研究阶段，尚未实现或验证永久启动。现有 DSU 安装不会永久替换 Android，也不代表已经实现原生 iOS 安装。

[查看中文持久化启动研究](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/blob/gsi/docs/gsi/PERSISTENT_BOOT.md)

## 主项目研究方向

- 可回退的临时启动方案
- 设备固件与启动链研究
- XNU 平台适配
- 显示、触控、存储、USB、网络及 GPU 驱动研究

临时内存启动不意味着整个 iOS 系统都必须装入 RAM，具体启动和存储方案仍需验证。

**安全提醒：** 不要刷入未经验证的启动镜像或修改 Android 分区。

---

本项目为独立社区研究，与 Apple、Xiaomi 或 Qualcomm 无官方隶属、合作或背书关系。请尊重原作者、版权声明及适用许可证。
