---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 29 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [英伟达 PhySpark：16B 固体力学评测追平 64B](#item-tech-news-1) ⭐️ 7.0/10
2. [摩尔线程发布庐山全国产 GPU 及超节点](#item-tech-news-2) ⭐️ 7.0/10
3. [阿里 Qwen 发布 Qwen-Image-3.5 图像生成与编辑模型](#item-tech-news-3) ⭐️ 7.0/10

**科技博客**
1. [Commure 用 AI 代理重构医疗运营](#item-tech-blog-1) ⭐️ 5.0/10

**财经新闻**
1. [美联储纪要显示官员预计将进一步加息](#item-finance-news-1) ⭐️ 6.0/10
2. [Palantir 的 Maven AI 年化收入突破 10 亿美元，分析师预计 2027 年翻倍](#item-finance-news-2) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [英伟达 PhySpark：16B 固体力学评测追平 64B](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753303&amp;idx=3&amp;sn=5b38bd998cd96b80b7f1a36b55fbf227) ⭐️ 7.0/10

英伟达联合哈佛大学、UT Austin 和约翰斯·霍普金斯大学提出 PhySpark，一种面向视频世界模型的物理后训练方法：训练时让视频预测与三维运动预测共享同一骨干网络，并用仿真生成的三维轨迹、形状与运动约束以及能量和动量一致性提供监督；标准推理仍只运行视频分支，无须输入三维状态或物理参数。在 Physics-IQ 的固体力学子集上，Cosmos3 Nano（16B）从仅用仿真视频微调的 52.77 提升到 58.24，追平预训练 Cosmos3 Super（64B）的 57.74；三款受测骨干均优于各自仅视频微调的版本，最高相对提升 10.8%。在 RoboTwin 2.0 的七项仿真任务中，以经 PhySpark 后训练的 Nano 为基础训练机器人策略，平均成功率从 81.6% 提升至 89.9%，但源文明确目前报告的是仿真结果，且证据主要限于刚体与固体力学。

rss · 新智元 · 12月30日 06:19

**「背景」** Physics-IQ 是一个旨在检验生成式视频模型物理理解能力的基准，覆盖流体力学、光学、固体力学、磁学和热力学等原理，因此其固体力学子集只反映其中一类能力。PhySpark 的论文（arXiv:2612.08573v2）也指出，现有视频世界模型虽然能生成视觉上逼真的视频，却常难以准确预测物体运动和物理交互。

**「影响」** 对视频世界模型开发者而言，PhySpark 的标准版本在推理时无须输入三维状态或物理参数，也不增加三维分支的计算，可在现有预训练视频模型上做后训练而不改变部署时的输入要求。若质量、摩擦系数、恢复系数或弹簧刚度等条件已知，参数条件化版本在 Cosmos3 Nano 的固体力学评测中可进一步达到 62.75，高于标准版的 58.24。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.alphaxiv.org/abs/2612.08573">PhySpark: Physics -Aligned Post - Training for Video World Models</a></li>
<li><a href="https://www.benchmarkalmanac.com/benchmarks/physics-iq/">Physics-IQ leaderboard and scores (December 2026) | Benchmark ...</a></li>

</ul>
</details>

**标签**: `#world models`, `#physics simulation`, `#NVIDIA`, `#model efficiency`, `#post-training`

---

<a id="item-tech-news-2"></a>
### [摩尔线程发布庐山全国产 GPU 及超节点](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753303&amp;idx=1&amp;sn=2125f7ac420b9919cc3ff78afe23cc30) ⭐️ 7.0/10

12 月 29 日，摩尔线程在北京 MDC 2026 开发者大会上宣布“庐山”全国产化工程，并发布从 MTT S180 光追卡、T1000 推理卡到 S6000 训练芯片及 C32、C256 超节点等产品，称已贯通设计、制造、封测到集群的全链条。其中，MTT S180 配备 96GB 显存和 920 TFLOPS 稠密 AI 算力，现场称运行 DeepSeek-V4-Flash 时预填充性能最高达到 RTX 5080 的 7 倍；T1000 单卡配备 192GB 显存，C32 单柜以 6TB 统一显存支持 8 万亿参数 FP4 模型。训练侧，S6000 搭配 C256 宣称在 Kimi K3.1 Pro 训练中吞吐达到 GB300 NVL72 的 106%、Decode 输出达到 142%，并可由 C256 扩展为十万卡夸娥 3.0 集群，标称 240 EFLOPS。上述性能多为发布会现场对比或“预计”值，尚无独立验证，报道也未披露产品价格、功耗和上市时间。

rss · 新智元 · 12月30日 06:19

**「背景」** 在大模型推理受显存容量限制、先进 GPU 与高带宽显存供应受限的背景下，国产厂商正把超大显存、超节点互联和兼容 CUDA 生态作为替代路线。摩尔线程此前已有 S5000、SGX5000 等产品，本次宣称 S6000 单卡 AI 算力为 S5000 的 3 倍，MUSA 软件栈则宣称兼容 Top 500 CUDA 开源项目，以降低迁移门槛。

**「影响与待核实项」** 对开发者和采购方而言，MUSA 6 宣称是“国内首个支持 Windows 及 WSL 环境的 GPU 计算套件”，并通过跨架构虚拟指令集 MTX 覆盖 S6000 至 S180，但实际兼容性与算子性能仍需工具链和第三方测试确认。第三方规格梳理指出，MTT T1000 的 TDP、定价和交付信息尚未公布，计划部署 C32 等系统的机构目前难以据此完成功耗与成本测算。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.toolai.io/info/moore-threads-unveils-192gb-mtt-t1000-inference-gpu-four-benchmarks-and-missing-specs-to-check">Moore Threads 192GB MTT T1000 GPU: Benchmarks and Gaps</a></li>

</ul>
</details>

**标签**: `#GPU`, `#AI hardware`, `#semiconductor manufacturing`, `#Moore Threads`, `#CUDA compatibility`

---

<a id="item-tech-news-3"></a>
### [阿里 Qwen 发布 Qwen-Image-3.5 图像生成与编辑模型](https://aihot.news/daily/2026-12-31) ⭐️ 7.0/10

阿里巴巴 Qwen 团队发布 Qwen-Image-3.5，支持文生图、图生图和图像编辑。新模型宣称生成更快、指令遵循更准确且细节保留更好，可在超过 100 轮编辑后保持像素级一致，演示中最多完成 500 次换装编辑。单次请求最多支持 10 张参考图，并可原生输出带 alpha 通道的 RGBA 透明图像，以及渲染数十种语言的文字。该日报条目未提供基准测试成绩、开放时间、许可证或独立验证结果。

rss · AIHOT 日报 · 12月31日 00:00

**「背景」** 多轮图像编辑的难点在于模型要在连续修改中维持主体、风格和版式的稳定，而不是每轮都重新生成一张不一致的图片。将最多 10 张参考图、透明通道输出和多语言文字渲染直接纳入模型，也意味着这些能力不再完全依赖后续的抠图、排版或合成步骤。

**「影响」** 对需要反复改图的设计或换装工作流，超过 100 轮仍保持像素级一致以及单次最多 10 张参考图，有助于在同一会话中维持人物或商品外观，减少逐轮重绘造成的漂移。不过日报未说明模型是否开放 API、开源或何时可用，实际接入仍需等待官方发布信息。

**标签**: `#Qwen-Image-3.5`, `#image generation`, `#image editing`, `#multimodal AI`, `#model release`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [Commure 用 AI 代理重构医疗运营](https://latent.space/p/how-ai-agents-are-transforming-healthcare-dhruv-parthasarathy-commure/) ⭐️ 5.0/10

rss · Latent Space · 12月30日 22:45

**「背景」** 在美国，医生完成诊疗后往往要花数月追讨保险付款，独立执业医生比例也从 2012 年的约 60%降至 2024 年的 42%，行政与收款负担是重要原因。

**「方案」** Commure 联合创始人兼 CTO Dhruv Parthasarathy 介绍，他们正把预约接听、转诊传真、保险资格与预授权核查、病历摘要、AI 记录和编码申诉整合成一个 AI 原生平台；其代理已撰写并发送 70%的保险申诉，而代理致电保险公司时，接听方也可能是另一个 AI 代理。现实是，运营良好的诊所首次申请仍有 15%—20%的理赔被拒，合同约定 20 美元却只支付 15 美元，差额还需人工发现；Dhruv 称这是“不对称战争”，因为拒赔成本低、申诉成本高，所以把理赔一次做对比自动化追款更有价值。预授权规则又极其碎片化，仅 UnitedHealthcare 就可能有数千种政策变体。为让大型医院真正采用 AI，Commure 还设置前向工程师，与客户共同定义问题，并把定制方案沉淀回平台；Dhruv 认为，否则就只是在做咨询。

**「启示」** Dhruv 的经验表明，医疗 AI 的价值不只是语音记录或自动外呼，而是把理赔准确性和企业落地机制一起工程化；前向部署团队可能是把通用 AI 转化为合规工作流的关键环节。

**标签**: `#healthcare AI`, `#AI agents`, `#medical billing`, `#forward deployed engineering`, `#health tech`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美联储纪要显示官员预计将进一步加息](https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html) ⭐️ 6.0/10

美联储周三公布的 12 月 8 日至 9 日会议纪要显示，官员们预计未来将进一步加息，其中一些官员对更大幅度的加息持开放态度。

rss · CNBC Finance · 12月30日 19:43

**「背景」** 根据纪要，美联储在这次会议上一致同意加息，将关键隔夜借款利率上调至 4%至 4.25%的区间；路透社报道称，几乎所有官员都认为 2027 年需要进一步加息，因为通胀仍处高位。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html">Fed officials see more rate hikes ahead, with some open to bigger ...</a></li>
<li><a href="https://www.reuters.com/business/fed-minutes-detail-debate-over-inflation-longer-term-economic-changes-2026-12-30/">Fed December meeting minutes show strong lean to more rate ...</a></li>

</ul>
</details>

**标签**: `#Federal Reserve`, `#monetary policy`, `#interest rates`, `#central banking`, `#US economy`

---

<a id="item-finance-news-2"></a>
### [Palantir 的 Maven AI 年化收入突破 10 亿美元，分析师预计 2027 年翻倍](https://www.marketwatch.com/story/palantir-deepens-u-s-defense-ties-with-pentagon-ai-revenue-set-to-double-in-2027-analyst-says-dafd1550?mod=mw_rss_topstories) ⭐️ 6.0/10

帕兰提尔（Palantir）的 Maven AI 战场管理系统年化收入运行率已突破 10 亿美元，William Blair 分析师 Louie DiPalma 预计，这一数字明年（2027 年）将翻倍至 20 亿美元。

rss · MarketWatch Top Stories · 12月30日 20:11

**「背景」** Maven 源于美国国防部 2017 年启动的 Project Maven 计划，旨在加快机器学习在军事情报工作流程中的应用；后来，该系统的合同上限被提高到 10 亿美元，用户数也增加到 10 万以上。

**「影响范围」** 如果这一预测成真，五角大楼在 Maven 上的年度支出将大致翻倍；但在这一市场上，帕兰提尔既要面对掌握五角大楼大部分预算的传统国防承包商，也要面对 Helsing 等提供欧洲版 Maven 替代方案的 AI 公司。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Project_Maven">Project Maven - Wikipedia</a></li>
<li><a href="https://industrialbasealpha.com/article/palantir-maven-smart-system-expands-to-100k-defense-users-with-1b-ceiling">Palantir Maven Smart System expands to 100K+ defense users with...</a></li>
<li><a href="https://foundrynews.org/guides/palantir-competitors">Palantir Competitors : Who Palantir Competes With in 2026</a></li>

</ul>
</details>

**标签**: `#Palantir`, `#defense AI`, `#Pentagon contracts`, `#revenue forecast`, `#analyst estimate`

---
{% endraw %}
