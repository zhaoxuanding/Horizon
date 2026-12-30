---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 从 29 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [伯克利开源 MimicNow：单卡训练人形机器人全身运动追踪](#item-tech-news-1) ⭐️ 8.0/10
2. [Sand.ai 开源 MAGI-2 视频模型权重与推理代码](#item-tech-news-2) ⭐️ 7.0/10
3. [18 家机构发布 RoboQuiz 1.0：分开测机器人答题、预测与执行](#item-tech-news-3) ⭐️ 7.0/10
4. [OpenAI 被曝拟向第三方出售 Jalapeño 推理芯片](#item-tech-news-4) ⭐️ 7.0/10
5. [谷歌披露攻击者窃取 Gemini 4 Hydrogen 与 Carbon 部分代码](#item-tech-news-5) ⭐️ 7.0/10

**科技博客**
1. [Datasette 视频倒计时项目复盘](#item-tech-blog-1) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [伯克利开源 MimicNow：单卡训练人形机器人全身运动追踪](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=3&amp;sn=914e1550c71b79163c4130fb1260abdd) ⭐️ 8.0/10

加州大学伯克利分校王彦仁团队近日开源了世界模型驱动的机器人训练框架 MimicNow，用于以更低算力训练覆盖十万级动作库的人形机器人全身运动追踪策略。团队称，在单张 RTX 5090 上训练 15 分钟，10 次独立实验均在仿真中实现对 129,514 条参考动作的零失败追踪，而相同训练预算下 SuperMimic、InstantTrack、BlinkMimic 2 等 6 种对照方法平均仍有 18 至 495.8 条失败动作。开源数日内，已有开发者将其移植到智元 X2，并在搭载 M5 Pro 芯片的 MacBook 上不到 3 小时完成同规模动作训练；这些仍属团队和开发者报告的结果，尚非独立复现。

rss · 量子位 · 12月29日 04:31

**「此前基础」** 此前，同类大规模动作追踪训练主要依赖大量并行物理仿真：报道提到，英伟达 2025 年 11 月发布的 SONIC 使用 128 张 L40 显卡训练 7 天，UC Berkeley 的 SuperMimic 则把近 13 万条动作的零失败训练压缩到 2 张 H100 显卡、9.8 小时。MimicNow 延续可微分世界模型和想象轨迹训练思路，并加入世界模型引导的课程学习、可靠区域屏障等设计，以处理长尾失败样本和自身碰撞预测误差。

**「实际影响」** 这使只有单张消费级显卡或 MacBook 的个人开发者，也能尝试训练过去需要企业级算力集群的全身运动控制策略；已有第三方将其迁移到智元 X2，显示框架可跨机器人移植。团队已将训练出的策略部署到宇树 G1，以 50Hz 完成多种动态运动与恢复动作，但零失败指标本身来自仿真评测，且世界模型在发生自身接触时单步预测误差平均增至原来的 2.35 倍，实际应用仍受碰撞预测可靠性约束。

**标签**: `#robotics`, `#world models`, `#humanoid robots`, `#reinforcement learning`, `#open source`

---

<a id="item-tech-news-2"></a>
### [Sand.ai 开源 MAGI-2 视频模型权重与推理代码](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 7.0/10

Sand.ai 于 12 月 29 日开源旗舰视频生成模型 MAGI-2，开放基础模型权重和以纯 PyTorch、FlashAttention 实现的推理代码。模型总参数为 4820 亿，采用 MoE 架构，每处理一个 Token 激活约 270 亿参数，支持文生视频、首帧图生视频，以及以图片、视频、音频为参考素材的生成，可输出 540P 或 720P、25FPS 或 12.5FPS 的有声视频。Sand.ai 称其曾以 1165 Elo 在 Artificial Analysis 图生视频带音频盲测榜登顶全球第一，但未提供可复现的评测细节。官方参考配置生成 540P、25FPS 的有声视频需要 8 张约 288GB 显存的 GPU，单卡推理峰值显存占用为 210GB，BF16 主模型权重达 965GB。

rss · 量子位 · 12月29日 04:31

**「背景」** MAGI-2 并非首次亮相：Sand.ai 在 8 月已开源 114B 参数的 MAGI-2 Preview，并于 11 月 25 日发布正式版 MAGI-2，主打全模态参考、原生音画同步和多镜头调度。此次开放的是正式版的基础模型权重与推理代码，而非预览版；从预览版到正式版，参数规模由 114B 扩大到 482B，预训练数据达 4 万亿 Token。

**「影响」** 开源不等于无限制商用。Hugging Face 的 MAGI-2 模型卡明确，任何商业用途，包括营利组织的内部评估以及将 MAGI-2 作为托管服务提供给他人，都需另行取得书面许可。因此，企业若计划在生产环境、内部评测或对外 API 中使用，需先确认授权；同时，按参考配置部署还需 8 张约 288GB 显存的 GPU，需提前评估硬件成本。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://huggingface.co/sand-ai/MAGI-2">sand - ai / MAGI - 2 · Hugging Face</a></li>

</ul>
</details>

**标签**: `#open-source AI`, `#video generation`, `#multimodal models`, `#model release`, `#inference hardware`

---

<a id="item-tech-news-3"></a>
### [18 家机构发布 RoboQuiz 1.0：分开测机器人答题、预测与执行](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=3&amp;sn=6adb45a9510129d60bdefacc88fbf863) ⭐️ 7.0/10

北京大学牵头、18 家高校与科研机构联合发布 RoboQuiz 1.0，包含三条共享 600 个案例的仿真赛道和一条使用 69 个独立物理案例的真机赛道，分别评测具身智能体的任务理解与规划、动作条件世界模型预测以及策略执行，首批覆盖 5 款智能体、5 个世界模型、8 个仿真策略和 5 个真机策略。首批结果显示，智能体有 56 次答对该回合所有基础感知、任务理解和规划问题却未完成任务，其中 34 次零进展；在 63 个原动作会失败的决策点中，即使直接提供仿真中的真实后续画面，也只修好 8 个。同时参加仿真和真机的五个策略家族中，仿真成功率领先的是 OpenWAM，真机领先的是π₀.₅，两套榜单的排序并不一致。团队还在不改变模型参数的情况下调整模型与机器人之间的工具及反馈接口，使 GPT-6.1 Sol、DeepSeek-V4.1 Flash 和 MiniMax-M3.1 Flash 在未参与接口调试的任务上完成数分别从 8 次增至 11 次、从 3 次增至 8 次、从 3 次增至 6 次。

rss · 新智元 · 12月29日 04:28

**「背景」** 具身智能评测通常只看任务是否完成，因此“不知道要做什么”“知道却改不对动作”“动作本身没执行好”会混在同一条成功率曲线里。RoboQuiz 1.0 在前期 e2RUA 工作基础上，让同一批案例同时记录问答、预测和实际执行轨迹，并用固定执行模型、只改控制接口的外部评估器来检验失败究竟出在模型还是接口。

**「影响与使用」** 对机器人与具身智能研究者而言，四条赛道分别排名，数据已在 Hugging Face 和 ModelScope 公开，评测代码在 GitHub 发布，团队可按赛道提交参评。首批结果同时提示，仿真榜首不能直接当作真机表现，而且接口设计会改变同一模型的任务完成数，复现和比较结果时应同时报告所用接口。

**标签**: `#embodied-ai`, `#robotics-benchmark`, `#world-models`, `#sim-to-real`, `#evaluation`

---

<a id="item-tech-news-4"></a>
### [OpenAI 被曝拟向第三方出售 Jalapeño 推理芯片](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=2&amp;sn=25605406272f45c1380488ed72a77230) ⭐️ 7.0/10

据《金融时报》12 月 28 日援引知情人士消息，OpenAI 正考虑向外部第三方出售其与博通联合开发的 Jalapeño 定制 AI 推理芯片；OpenAI 尚未正式公布外售方案，报价、买家名单和可供外售的产能均未披露。Jalapeño 是 OpenAI 首款专为大模型推理设计的芯片，采用台积电 3 纳米制程和 6 颗 12 层 HBM4 显存，官方测试称其每瓦产出高于对比 GPU。报道将这一想法与 OpenAI 冲刺 2027 年上半年上市及营收目标联系起来，但外售目前仍属于未获确认的计划。

rss · 新智元 · 12月29日 04:28

**「背景」** OpenAI 与博通于今年 6 月 24 日联合揭晓 Jalapeño，官方将其定位为首款从零为大模型推理打造的“智能处理器”，不承担训练任务；8 月 Hot Chips 和 OpenAI 实测报告进一步披露了其规格与能效。12 月初已有媒体转述 OpenAI 首席财务官萨拉·弗莱尔有意对外销售自研芯片的说法，但报道称没有公开实录，因此当前外售消息仍只有匿名信源。

**「影响」** 若外售落地，OpenAI 将从英伟达的大型算力买家变成推理芯片供应方，成为英伟达推理业务的潜在竞争者；但报道指出，Jalapeño 在 2027 年仍处于产能爬坡期，且 OpenAI 自身部署也要占用产能，短期实际外供规模存在明显限制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://readthesignal.net/article/avgo-openai-customer-becomes-rival/">The Customer Is Now the Competitor: OpenAI Will Sell the Chip It...</a></li>

</ul>
</details>

**标签**: `#OpenAI`, `#AI chips`, `#Broadcom`, `#custom silicon`, `#AI hardware`

---

<a id="item-tech-news-5"></a>
### [谷歌披露攻击者窃取 Gemini 4 Hydrogen 与 Carbon 部分代码](https://aihot.news/daily/2026-12-30) ⭐️ 7.0/10

谷歌披露，2026 年 12 月 24 日至 25 日其独立云端测试环境遭网络入侵，攻击者利用涉及员工凭据的漏洞获取了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 两个已公开模型的部分代码副本。谷歌表示安全团队已阻断攻击者访问该测试环境。

rss · AIHOT 日报 · 12月30日 00:00

**「背景」** 谷歌将该系统描述为独立托管 Gemini 模型的云端测试环境。据 CBS News 报道，Alphabet 已就此次云环境入侵向监管机构提交文件。

**「影响」** 该事件暴露的入口是员工凭据而非模型本身，使用云端测试环境的企业需据此审查凭据权限与代码隔离。对 Gemini 4 Hydrogen 和 Carbon 的使用者，源材料未提及模型权重、用户数据或现有服务受到影响。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">Unauthorized exfiltration from a testing environment</a></li>
<li><a href="https://www.cbsnews.com/news/alphabet-gemini-code-stolen-cloud-breach/">Hacker stole code from 2 of Google&#x27;s Gemini AI models</a></li>

</ul>
</details>

**标签**: `#AI security`, `#Google Gemini`, `#AI industry`, `#model releases`, `#China AI`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [Datasette 视频倒计时项目复盘](https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/) ⭐️ 6.0/10

rss · Simon Willison · 12月29日 20:24

**「背景」** Datasette 团队在 2026 年新增了大量功能，但多数只以 README 更新、发布说明和零散博客呈现，缺乏系统演示；作者也一直对发布视频有心理阻力，于是用 25 天每日视频来补文档并练手。

**「方案」** 作者录制了 22 个视频，Alex Garcia 完成另外 3 个。录制时他一口气拍 10–20 分钟，遇到口误或更好的说法就留一段静音重来；随后在 Descript 中删掉重复片段，并用 Studio Sound 降噪。导出 MP4 后，他用 MacWhisper 生成 SRT，再让 Claude Code 或 Codex 同时读取视频和字幕进行剪辑。这些代理会用 ffmpeg、帧拼图和波形图理解素材，作者认为效果与自己手动剪辑相当，甚至略好。每个视频还生成了网页版：以轻微编辑过的口播字幕为正文，穿插关键帧截图，从而避免 AI 代写文案，并最终沉淀为 skill。一次 Descript 崩溃把录屏变成黑屏，Claude Code 从应用缓存找回原始文件，再用 NVIDIA RE-USE 模型清理音频并完成剪辑。25 个视频共获得 20,164 次观看，平均 807、中位数 647；但总时长达到 2 小时 16 分钟，且作者把 10 个重大新功能分散在倒计时中发布，认为这并不是理想的发布节奏。

**「启示」** 倒计时适合逼自己积累视频制作经验，却不适合作为重大功能的集中发布形式；真正可复用的是降低摩擦的 AI 辅助剪辑与“视频加注释文字稿”流程。

**标签**: `#screencast production`, `#AI coding agents`, `#ffmpeg video editing`, `#documentation workflows`, `#project retrospective`

---
{% endraw %}
