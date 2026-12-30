# K70Pro-HackiOS26

**Redmi K70 Pro（manet）HackiOS GSI 体验与设备适配研究项目。**

> 实验性社区项目，非 Apple、Xiaomi 官方项目。目前重点是现有 GSI 的运行、兼容性和持久化启动研究。

## 项目主入口

### GSI 体验与研究

<badge>当前主要方向</badge>

围绕现有 HackiOS GSI，整理安装方法、启动流程、设备兼容性、实机测试以及持久化启动方案。

**进入 GSI 研究分支：**

https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/gsi

**中文 GSI 文档：**

https://github.com/BAIJIUXI/-K70Pro-HackiOS26/blob/gsi/docs/gsi/README.md

**GSI 持久化启动研究：**

https://github.com/BAIJIUXI/-K70Pro-HackiOS26/blob/gsi/docs/gsi/PERSISTENT_BOOT.md

## 当前设备测试

| 项目 | 测试结果 |
|---|---|
| 设备 | Redmi K70 Pro（manet） |
| 芯片 | Snapdragon 8 Gen 3（SM8650） |
| GSI 启动 | 已成功 |
| Wi-Fi | 正常 |
| 蓝牙 | 正常 |
| GPU | 尚未正常工作，研究中 |

## GSI 来源与作者

本项目使用并研究上游 HackiOS GSI，原始镜像及上游代码并非本仓库原创。

- 上游项目：https://github.com/oosexgang/hakios-xnu-kernel
- 上游 GSI 源码：https://github.com/oosexgang/hakios-gsi
- 上游 NOTICE 与致谢：https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/NOTICE.md
- 上游开发者名单：@oodze、@netusd、@chainarb、@wryzzew、@hxfuxyyXD、@hualuo520

以上为上游项目列出的开发者名单，不代表每个人都单独制作了 GSI 镜像或所有组件。

原始镜像：`HackiOS-GSI-iOS27.2-arm64.img.xz`

原始下载地址：
https://drive.google.com/file/d/1FKeFIig5hh92RVkNp7Mi3KDN7nO36Bj5/view

SHA-256：

`1e0526052f11eb77bb7e532b631625b4518a0ae8a1a997cbc290d659fa3ee5b5`

第三方代码、镜像及组件遵循各自原始许可证和版权声明。

---

## 自主构建 iOS

<badge color="secondary">规划阶段</badge>

未来研究方向包括启动环境、XNU 内核适配、设备驱动和硬件兼容性。

目前尚未开放完整的自主构建流程，因此暂不作为当前项目的主要使用入口。

## 安全说明

不要随意刷入未经验证的 boot、vendor_boot、init_boot、vbmeta、super 或其他分区镜像。实验过程中应尽量保留 Android 原系统及恢复能力。

本项目属于独立社区研究，与 Apple、Xiaomi、Qualcomm 均无官方隶属、合作或背书关系。
