# HackiOS 27

Redmi K70 Pro（manet）实验与适配研究项目。

本仓库围绕 HackiOS 27 展开，分为自主构建研究与现成 GSI 方案两个独立方向。

## 选择研究方向

### ① 自主构建 iOS 27

**当前状态：研究中**

从开发环境、启动环境、UEFI、XNU 内核到硬件驱动，逐步研究如何为 Redmi K70 Pro 构建和适配 iOS 27 运行环境。

**[进入自主构建研究](docs/README.md)**

### ② GSI 现成方案 · iOS 27.2

**当前状态：DSU 已有真机启动验证**

已有 HackiOS GSI 已在 Redmi K70 Pro 上完成 DSU 真机启动验证。这代表 GSI 启动路径已经在真机运行，不代表所有硬件功能均已适配。

**永久固化启动：研究中**

继续研究 DSU Sticky Mode、数据保留、启动链以及后续独立启动方案。真正的永久固化启动尚未完成验证。

**[进入 GSI 方案](https://github.com/BAIJIUXI/-K70Pro-HackiOS27/tree/gsi)**

---

**版本说明：**

自主构建方向的研究目标为 iOS 27；GSI 方向使用的原始镜像版本为 iOS 27.2。两者的技术路线和验证状态分别记录。

本项目目前属于社区研究与适配项目。DSU GSI 已有 Redmi K70 Pro 真机启动验证，但不代表设备已经实现原生 iOS 27 启动。
