---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 27 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [CV-OPD 用负向视觉教师抑制视觉蒸馏捷径](#item-tech-news-1) ⭐️ 7.0/10
2. [Anthropic 承认 Claude 移动端曾含反欺诈测试代码](#item-tech-news-2) ⭐️ 7.0/10
3. [xAI 发布 Grok 5 beta，主打工程、编程与知识工作](#item-tech-news-3) ⭐️ 7.0/10

**科技博客**
1. [unkernel：编译为 WebAssembly 的 Linux 内核](#item-tech-blog-1) ⭐️ 4.0/10
2. [Grok 5 与 River-1-Base：少见的训练算力披露](#item-tech-blog-2) ⭐️ 4.0/10
3. [Grok 5 发布：跃升与争议](#item-tech-blog-3) ⭐️ 4.0/10

**财经新闻**
1. [2026 年秋季波斯湾至亚洲油轮运费飙升至每日逾 100 万美元](#item-finance-news-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [CV-OPD 用负向视觉教师抑制视觉蒸馏捷径](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975143&amp;idx=3&amp;sn=91ab83f2d96017c77305d9f12d840bc7) ⭐️ 7.0/10

厦门大学与 Moxin Technology 团队提出 CV-OPD（对比式视觉在线策略蒸馏），在正向视觉教师之外加入接收无关图像区域的负向教师，并用对比散度损失和差异感知门控，促使多模态模型依赖关键视觉证据。团队报告称，在 8 张 A100 上仅用一个 epoch、6,241 条样本训练 Qwen3.5-4B，在 V\*、ZoomBench、HR-Bench 4K/8K 和 MME-RealWorld EN/CN 六项评测上的平均准确率达到 78.24%，比基础模型高 7.12 个百分点，比 Vision-OPD 高 2.32 个百分点。遮挡关键视觉证据时，CV-OPD 对原正确答案的命中率较 Vision-OPD 分别下降 7.86 和 9.95 个百分点，目标框内注意力占比为 12.67%，高于 Vision-OPD 的 7.23%。论文、项目主页和代码仓库均已公开；所给正文没有提供与 GPT-5.4 的对比，标题中的“打赢 GPT-5.4”说法缺乏材料支持。

rss · 量子位 · 12月31日 07:51

**「背景」** 在线策略蒸馏（OPD）通过教师模型沿学生自行生成的回答逐 token 提供密集监督。此前的 Vision-OPD 让教师看到与答案相关的局部图像、学生只看整图，但只对齐输出分布，并不能保证学生真正关注决定答案的区域，因此模型仍可能依靠语言先验或无关线索猜中答案。

**「影响」** 对开展多模态后训练团队而言，CV-OPD 的监督不仅需要问答数据，还需要为每条样本构造答案相关的局部区域和与其低重叠的无关区域；论文与代码虽已公开，但报告结果仅限 Qwen3.5-4B 和六项细粒度视觉评测，迁移到其他模型或数据的效果仍需复现验证。

**标签**: `#multimodal LLM`, `#knowledge distillation`, `#vision-language models`, `#post-training`, `#shortcut learning`

---

<a id="item-tech-news-2"></a>
### [Anthropic 承认 Claude 移动端曾含反欺诈测试代码](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753597&amp;idx=2&amp;sn=7e7c8a841b3d4f8d2fbab8c27b1b89e1) ⭐️ 7.0/10

Anthropic 更新官方支持页面，确认 Claude 的 iOS 和 Android 应用也曾包含与反欺诈测试相关的代码，相关测试现已关闭、不再收集数据。公司称正在删除此前收集的相关数据，并将在未来的移动端更新中移除相关代码；用户目前无需操作，更新推出后通过 App Store 或 Google Play 安装即可。官方没有说明哪些移动端版本已完成移除，也未给出数据删除的时间表。该报道称，第三方对 Android 版 1.261218.19 的静态审计只能证明客户端具备读取设备标识、VPN 与代理状态、Root 和模拟器环境、SIM 状态等信息的能力，尚不能证明这些字段实际上传；iOS 端也缺少与 Android 同等深度、可独立复核的公开拆解。

rss · 新智元 · 12月31日 04:26

**「背景」** Anthropic 的支持页面称，桌面端这项反欺诈测试覆盖不到 10% 的 Free、Pro、Max 和 Ultra 账号，未覆盖 Team 和 Enterprise，并称测试没有读取聊天内容、文档或用户输入。此前 LiteLoaderCC 已发布对 Claude Android 1.261218.19 安装包的静态分析报告，这也说明判断此类问题时需要区分代码具备的读取能力与数据是否实际上传。

**「影响」** 对需要评估隐私或合规风险的移动端用户和组织而言，官方未给出具体修复版本号与数据删除时间表，且应用商店更新日志仅笼统描述为修复问题和改善体验，因此仅凭商店版本号和更新说明无法核实当前安装是否仍含相关代码、历史数据是否已清除；用户只能等待更新并关注 Anthropic 后续是否公布具体版本信息。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude">Removing a fraud prevention test from Claude | Claude Help Center</a></li>
<li><a href="https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/android/REPORT-1.261218.19.md">LiteloaderCC/android/REPORT-1.261218.19.md at main ... - GitHub</a></li>

</ul>
</details>

**标签**: `#AI隐私`, `#移动安全`, `#Anthropic Claude`, `#代码审计`, `#数据收集`

---

<a id="item-tech-news-3"></a>
### [xAI 发布 Grok 5 beta，主打工程、编程与知识工作](https://aihot.news/daily/2027-01-01) ⭐️ 7.0/10

xAI 以 beta 形式发布 Grok 5，定位为面向编程、工程和知识工作的前沿模型，并称其在 SpaceX 与 Tesla 的真实工程基准上超过所有公开模型。日报称该模型为 1.8 万亿参数的 looped transformer，使用 100 万亿 token、22 万块 NVIDIA GPU 训练 11 天；Artificial Analysis 的 Intelligence Index 评测为 60 分，与 Gemini 4 Neon（xhigh）相当。同一日报还列出千问 Qwen-Audio-4 系列（Live、TTS、ASR 三款）、Anthropic 将 Chat 与 Cowork 合并为同一会话并自动选用 Gmail、Calendar、Drive 等工具，以及《纽约时报》关于 SpaceX 用 Claude 蒸馏训练 Grok、马斯克否认等报道。该日报未附一手来源或技术细节，Grok 5 的基准与训练规模说法尚未得到独立验证。

rss · AIHOT 日报 · 1月1日 00:00

**「背景」** 据模型发布追踪站 aireleasetracker，Grok 5 于 2026 年 12 月 31 日作为 1.8 万亿参数模型被预览，距 Grok 4.7 约 101 天；Grokipedia 将其描述为 Grok 系列的第五个大版本，并称其处于有限 beta 测试。

**「影响」** 对开发者和企业选型者而言，Grok 5 目前仍是 beta，且该日报未给出 API 定价、上下文长度或可用地区；在独立复现其 SpaceX/Tesla 基准结果前，不宜把“超过所有公开模型”作为接入或采购依据。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://aireleasetracker.com/model/xai/grok-5">Grok 5 — Benchmarks, Specs &amp; Release Date</a></li>
<li><a href="https://grokipedia.com/page/Grok_5">Grok 5 — Grokipedia</a></li>

</ul>
</details>

**标签**: `#AI models`, `#xAI Grok`, `#model releases`, `#AI industry news`, `#benchmarks`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [unkernel：编译为 WebAssembly 的 Linux 内核](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 4.0/10

rss · Simon Willison · 12月31日 23:47

**「背景」** 要在 WebAssembly 中运行 Linux，常见做法是用 v86 等项目模拟整台计算机；Simon Willison 则关注更轻量的实现路径。

**「方案」** 他介绍的 unkernel 由 Pooya Parsa 发起，项目自称“真正的 Linux 内核，编译为 WebAssembly”。它并不模拟整机，而是让以原生 WASM 运行的内核直接处理系统调用，因此比 v86 更小、更快。项目于 11 月发布后已吸引不少活动；它能在浏览器中良好运行，作者也看好它作为服务端代码稳健沙箱的潜力。配套的 unkernel-rs 提供 Rust 和 Python 包，以 Wasmtime 为 WebAssembly 引擎运行 Linux 7.x 微型虚拟机；作者给出 uv 一行命令创建虚拟机并执行 uname -a，得到 unkernel 7.3.4+、aarch64 Linux 的输出。他是在研究 Steve Faulkner 的 computerplease 时发现该项目的，后者利用 unkernel 在 Cloudflare Durable Objects 中运行成本极低的完整 Linux 机器。

**「启示」** 这篇短文更像项目引介：它呈现了 unkernel 以原生 WASM 内核直接承接系统调用的架构差异和可复现演示，并提示了浏览器与低成本服务端沙箱两种应用方向，但没有展开其实现机制、性能或限制等权衡。

**标签**: `#webassembly`, `#linux`, `#virtualization`, `#sandboxing`, `#link-blog`

---

<a id="item-tech-blog-2"></a>
### [Grok 5 与 River-1-Base：少见的训练算力披露](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 4.0/10

rss · Simon Willison · 12月31日 23:33

**「背景」** 2026 年最后一天，SpaceX Super Intelligence 发布闭源模型 Grok 5，初创公司 River 同日发布开权重模型 River-1-Base。Simon Willison 将两则消息放在一起，认为它们罕见地披露了训练算力信息，并说明自己尚未使用这两款模型。

**「方案」** 据 SpaceXSI 公告，Grok 5 是 1.8 万亿参数的循环 Transformer，使用 100 万亿 token，在新的 C++ 栈上以 22 万块 NVIDIA GPU 训练 11 天。公告还披露：单台 GB300 NVL72 机柜额定功率 136 千瓦，训练期间中位机柜功率达到额定值的 86%，下一代模型已达 91%。其内部基准称 Grok 5 在 SpaceX 和 Tesla 的真实工程任务上超过所有公开模型；Artificial Analysis 评分为 60，与 Gemini 4 Neon 持平、略逊于 OpenAI 和 Anthropic 的最佳模型，但比 Grok 4.7 高 25 分。River-1-Base 来自前 xAI 联合创始人 Igor Babuschkin 领导的团队，是 2.66 万亿参数、52.8B 激活、100 万上下文的开权重模型；4 人团队用约 60 天、138 万 GB300 GPU 小时完成，按示例时价 5.45 美元/小时计约 750 万美元，稳态速度下约 600 万美元。它约 5.32 TB，许可证要求下游模型名称必须含 “River”。作者尚未试用 River-1，期待它作为指令微调版出现在 OpenRouter。

**「启示」** 作者认为，闭源与开权重实验室能在年末同时公开具体训练算力和成本，是一种令人耳目一新的透明化；这些信息目前主要来自公告和基准声明，作者也尚未独立使用或验证两款模型。

**标签**: `#AI model releases`, `#training compute transparency`, `#open-weight models`, `#benchmark claims`, `#industry news`

---

<a id="item-tech-blog-3"></a>
### [Grok 5 发布：跃升与争议](https://latent.space/p/ainews-grok-5/) ⭐️ 4.0/10

rss · Latent Space · 1月1日 02:03

**「背景」** Grok 4 系列口碑不佳促使 SpaceXSI 调整路线，并在 2026 年末以仅限申请的早期测试版推出 Grok 5，声称重回前沿。

**「方案」** 据这篇新闻汇总，Grok 5 基于 1.8T 参数的 looped 基础模型，支持 500K 上下文和四档推理；≤256K 时每百万 token 输入 2 美元、缓存输入 0.2 美元、输出 6 美元，超长上下文价格翻倍，缓存折扣提至 90%，而 3.6T 后继模型处于 18 天预训练的 35% 进度。Artificial Analysis 智能指数为 60，较 Grok 4.7 高 25 分并与 Gemini 4 Neon 持平；SemiAnalysis GDPx 以 29.9% 排第三，单任务约 51 美元，低于 GPT-6.3 Astra 的 118 美元；Mercor APEX-Agents 首测 84%，FrontierRSI 以 83.44 居首。作者提醒，不少评测依赖厂商或社区转述，分析师的算力与推理成本推算也未获 SpaceXSI 确认。围绕《纽约时报》报道的蒸馏传闻，SemiAnalysis 的 Dylan Patel 以领域得分和失败模式差异反驳。同时，Anthropic 限制模型用于预训练研究，被视为 Grok 5 强调不会为 AI 研究削弱能力的背景，\#DeClaude 风波也放大了 FrontierRSI 这一原本冷门基准的分量。

**「启示」** 该汇总认为，Grok 5 的大幅跃升得到多项第三方评测印证，并以明显低于 Astra 的单任务成本进入前沿竞争；其对 AI 研究不设限的定位又赶上 Anthropic 争议，但不少证据仍来自厂商说法与分析师推断。

**标签**: `#LLM benchmarks`, `#model releases`, `#AI news roundup`, `#inference pricing`, `#benchmark skepticism`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [2026 年秋季波斯湾至亚洲油轮运费飙升至每日逾 100 万美元](https://www.cnbc.com/2026/12/31/bwet-oil-tanker-etf-hormuz-freight-rates-2026.html) ⭐️ 7.0/10

2026 年秋季，伊朗加大对经霍尔木兹海峡油轮的袭击，推动波斯湾至亚洲的油轮运费飙升至每日逾 100 万美元。

rss · CNBC Investing · 12月31日 16:06

**「背景」** Breakwave Tanker Shipping ETF（BWET）是首只专注于原油油轮运费期货的交易所交易产品，因此油轮运价走势是其表现的核心驱动因素。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://amplifyetfs.com/bwet/">Pure play exposure to crude oil tanker shipping futures - Amplify ETFs</a></li>

</ul>
</details>

**标签**: `#oil shipping`, `#Strait of Hormuz`, `#freight rates`, `#geopolitical risk`, `#energy markets`

---
{% endraw %}
