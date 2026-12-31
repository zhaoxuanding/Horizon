---
layout: default
title: "Horizon Summary: 2026-12-31 (EN)"
date: 2026-12-31
lang: en
---

{% raw %}
> From 29 items, 6 important content pieces were selected

---

**Technology News**
1. [NVIDIA's PhySpark post-training lets 16B world model match 64B on solid mechanics](#item-tech-news-1) ⭐️ 7.0/10
2. [Moore Threads announces China-made GPU lineup, 96GB card and 100,000-chip cluster plan](#item-tech-news-2) ⭐️ 7.0/10
3. [Alibaba's Qwen releases Qwen-Image-3.5 for generation and multi-turn editing](#item-tech-news-3) ⭐️ 7.0/10

**Technology Blog**
1. [Commure's Dhruv Parthasarathy on AI Agents in Medical Billing](#item-tech-blog-1) ⭐️ 5.0/10

**Financial News**
1. [Fed Minutes Point to More Rate Hikes, Some Open to Bigger Moves](#item-finance-news-1) ⭐️ 6.0/10
2. [Palantir's Maven AI revenue run-rate tops $1 billion, analyst sees $2 billion in 2027](#item-finance-news-2) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [NVIDIA's PhySpark post-training lets 16B world model match 64B on solid mechanics](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753303&amp;idx=3&amp;sn=5b38bd998cd96b80b7f1a36b55fbf227) ⭐️ 7.0/10

NVIDIA, with Harvard, UT Austin and Johns Hopkins, introduced PhySpark, a post-training method that trains a shared video backbone jointly on paired simulation videos and 3D motion, adding supervision on trajectory and shape consistency plus mechanical energy and linear momentum computed from Isaac Sim/PhysX data \(12 physical mechanisms, 28 scenes, 5,469 events totaling 11.29 hours\). On the Physics-IQ solid mechanics subset, Cosmos 3 Nano \(16B\) rose from 49.31 pretrained and 52.77 after video-only fine-tuning to 58.24 with PhySpark, essentially matching the pretrained Cosmos 3 Super \(64B\) at 57.74 under the same conditioning inputs and scoring protocol. Robot policies built on the PhySpark-post-trained Nano reached 89.9% average closed-loop success across seven RoboTwin 2.0 simulated tasks, up from 81.6% for the pretrained baseline using the same 50 demonstrations per task. The reported gains are simulation-based and limited to rigid bodies and solid mechanics, and standard inference keeps only the video branch, requiring no 3D states or physical parameters.

rss · 新智元 · Dec 30, 06:19

**「Context」** Physics-IQ was built to test whether generative video models understand physical principles including fluid dynamics, optics, solid mechanics, magnetism and thermodynamics, and its authors reported that such models often lack physical understanding despite producing visually realistic video \(tool-2-1, tool-2-2, tool-2-3\). PhySpark, posted as arXiv 2612.08573 with a December 5, 2026 submission date, targets exactly that gap, with its NVIDIA authors noting that modern video world models struggle to predict object motion and physical interactions accurately \(tool-1-3\).

**「What it means in practice」** Because the 3D encoder and decoder are dropped at inference, teams can adopt the PhySpark-post-trained checkpoint without extra 3D inputs or added video-generation compute; when parameters such as mass, friction, restitution or spring stiffness are known, the parameter-conditioned variant raised the Cosmos 3 Nano solid-mechanics score further to 62.75 \(67.09 when combined with WMReward selection over five candidate scales\). The evidence currently stops at simulated benchmarks, so real-robot transfer and more complex physics remain untested, though the study also reports out-of-training-range gains on 663 held-out simulation events with parameters outside the trained envelope.

<details><summary>References</summary>
<ul>
<li><a href="https://www.alphaxiv.org/abs/2612.08573">PhySpark: Physics -Aligned Post - Training for Video World Models</a></li>
<li><a href="https://physics-iq.github.io/">Physics - IQ Benchmark : Do generative video models understand...</a></li>
<li><a href="https://www.benchmarkalmanac.com/benchmarks/physics-iq/">Physics-IQ leaderboard and scores (December 2026) | Benchmark ...</a></li>
<li><a href="https://arxiv.org/abs/2501.09038">[2501.09038] Do generative video models understand physical ...</a></li>

</ul>
</details>

**Tags**: `#world models`, `#physics simulation`, `#NVIDIA`, `#model efficiency`, `#post-training`

---

<a id="item-tech-news-2"></a>
### [Moore Threads announces China-made GPU lineup, 96GB card and 100,000-chip cluster plan](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753303&amp;idx=1&amp;sn=2125f7ac420b9919cc3ff78afe23cc30) ⭐️ 7.0/10

At its MDC 2026 developer conference in Beijing on December 29, Moore Threads announced the “Lushan” program, which it says covers a 100% China-made chain from chip design and wafer fabrication through packaging, cards, servers, supernodes and clusters. The lineup includes the MTT S180, a 96 GB ray-tracing card with 920 TFLOPS of dense AI compute and 57.6 TFLOPS of graphics, and the MTT T1000, a 192 GB PCIe inference card; 32 T1000s form the C32 supernode, which the company says can hold an 8-trillion-parameter FP4 model in 6 TB of unified memory. For training, Moore Threads introduced the MTT S6000 and the 256-chip C256 liquid-cooled supernode, rated at 610 PFLOPS, alongside a KUAE 3.0 cluster planned for 100,000 chips and 240 EFLOPS. The comparisons are vendor-run and several figures are explicitly projections, not independently validated results: they include up to 7x prefilling against a 16 GB RTX 5080, which the article says could not hold the full model weights, and 106% training throughput against a GB300 NVL72.

rss · 新智元 · Dec 30, 06:19

**「Why the domestic supply chain matters」** Moore Threads' push comes amid US restrictions on high-end AI chips, high-bandwidth memory and advanced manufacturing; the article describes the company's 2023 addition to the Entity List as the start of a three-year effort to build a domestic supply chain. The “Lushan” program is presented as spanning more than 100 process steps, from design and fabrication to packaging and cluster deployment.

**「Developer and deployment considerations」** For developers, the practical opening is software: Moore Threads says MUSA has passed 1 million developers, that its stack is compatible with the Top 500 CUDA open-source projects, and that MUSA 6 adds Windows/WSL support and a cross-architecture virtual instruction set called MTX for one codebase across S180-to-S6000 hardware. Those claims cover the listed projects rather than all CUDA code, and a third-party review notes that TDP, pricing and delivery details remain undisclosed, so teams should verify their own kernels and deployment requirements before committing.

<details><summary>References</summary>
<ul>
<li><a href="https://www.toolai.io/info/moore-threads-unveils-192gb-mtt-t1000-inference-gpu-four-benchmarks-and-missing-specs-to-check">Moore Threads 192GB MTT T1000 GPU: Benchmarks and Gaps</a></li>

</ul>
</details>

**Tags**: `#GPU`, `#AI hardware`, `#semiconductor manufacturing`, `#Moore Threads`, `#CUDA compatibility`

---

<a id="item-tech-news-3"></a>
### [Alibaba's Qwen releases Qwen-Image-3.5 for generation and multi-turn editing](https://aihot.news/daily/2026-12-31) ⭐️ 7.0/10

Alibaba's Qwen team has released Qwen-Image-3.5, a model for text-to-image generation, image-to-image work, and multi-turn editing. It accepts up to 10 reference images per request, natively outputs RGBA images with an alpha channel for transparency, renders text in dozens of languages, and is claimed to generate faster with better instruction following and detail retention than its predecessor. Qwen says the model can sustain more than 100 edits while preserving pixel-level consistency—with a demonstration reaching 500 outfit changes—but the digest provides no independent benchmarks or detailed availability information.

rss · AIHOT 日报 · Dec 31, 00:00

**「Background」** Qwen-Image-3.5 is the successor to Qwen's earlier Qwen-Image generation and is presented as a single model for both creating and iteratively editing images. That combination is the setting for its claims about multi-turn consistency and reference-image inputs.

**「Impact」** Teams that depend on repeated edits or localized design assets would need to test the model on their own reference images and typography, because the 100-plus-round and 500-edit figures come from Qwen's demonstration rather than independent evaluation.

**Tags**: `#Qwen-Image-3.5`, `#image generation`, `#image editing`, `#multimodal AI`, `#model release`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [Commure's Dhruv Parthasarathy on AI Agents in Medical Billing](https://latent.space/p/how-ai-agents-are-transforming-healthcare-dhruv-parthasarathy-commure/) ⭐️ 5.0/10

rss · Latent Space · Dec 30, 22:45

**「Background」** US medical practices lose money not only to care but to the administrative work of getting paid: eligibility checks, prior authorization, coding, and appeals against insurers. Dhruv Parthasarathy, Commure's cofounder and CTO, treats that operational complexity — not any single clinical task — as the real target for AI agents.

**「Solution」** Commure grew out of Athelas, whose FDA-cleared home blood-count device for chemotherapy patients led the team to build billing software when doctors could not reliably get paid for remote monitoring; the companies merged in October 2023, and Commure now sells an AI-native platform spanning intake and scheduling through coverage checks, scribing, coding, and appeals. Parthasarathy says even well-run practices get only 80–90% of claims paid on first pass, and an insurer may pay $15 on a contracted $20 service, leaving the practice to notice the gap — an imbalance he calls "asymmetric warfare." Commure's agents now write and send 70% of insurance appeals, though some insurers ban bots in their contracts and can drop practices that use them, and prior authorization is its own tangle, with UnitedHealthcare alone having thousands of policy variations. Large health systems know they need AI but not where to apply it, so Commure runs a forward-deployed engineering team to co-discover use cases and generalize custom work back into the platform rather than becoming a consultancy. He also argues the window for standalone AI scribe startups has closed as EHR vendors bundle their own.

**「Takeaway」** For Parthasarathy, the durable healthcare AI opportunity is not automating an isolated task but making the whole revenue cycle correct the first time, with forward-deployed engineers translating vague enterprise AI demand into reusable platform capability.

**Tags**: `#healthcare AI`, `#AI agents`, `#medical billing`, `#forward deployed engineering`, `#health tech`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Fed Minutes Point to More Rate Hikes, Some Open to Bigger Moves](https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html) ⭐️ 6.0/10

Federal Reserve officials saw more interest-rate increases ahead, with some open to larger moves, according to minutes of their Dec. 8-9 meeting released Wednesday.

rss · CNBC Finance · Dec 30, 19:43

**「Background」** At that meeting, officials unanimously raised the Fed's benchmark overnight borrowing rate to a range of 4%-4.25%, and Reuters reported that nearly all saw the need for further hikes in 2027 with inflation still elevated.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html">Fed officials see more rate hikes ahead, with some open to bigger ...</a></li>
<li><a href="https://www.reuters.com/business/fed-minutes-detail-debate-over-inflation-longer-term-economic-changes-2026-12-30/">Fed December meeting minutes show strong lean to more rate ...</a></li>

</ul>
</details>

**Tags**: `#Federal Reserve`, `#monetary policy`, `#interest rates`, `#central banking`, `#US economy`

---

<a id="item-finance-news-2"></a>
### [Palantir's Maven AI revenue run-rate tops $1 billion, analyst sees $2 billion in 2027](https://www.marketwatch.com/story/palantir-deepens-u-s-defense-ties-with-pentagon-ai-revenue-set-to-double-in-2027-analyst-says-dafd1550?mod=mw_rss_topstories) ⭐️ 6.0/10

The annualized revenue run-rate for Palantir's Maven AI battlefield-management system has crossed $1 billion, and William Blair analyst Louie DiPalma expects it to roughly double to about $2 billion in 2027.

rss · MarketWatch Top Stories · Dec 30, 20:11

**「Background」** Project Maven is a Pentagon initiative launched in 2017 to accelerate machine learning and data integration in military intelligence workflows; the Maven Smart System now holds program-of-record status, placing it in the military's formal multi-year budget with a protected line item.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Project_Maven">Project Maven - Wikipedia</a></li>
<li><a href="https://in.investing.com/analysis/palantirs-valuation-tests-how-much-ai-growth-investors-will-pay-for-200637217">Palantir ’s Valuation Tests How Much AI Growth Investors Will Pay For</a></li>

</ul>
</details>

**Tags**: `#Palantir`, `#defense AI`, `#Pentagon contracts`, `#revenue forecast`, `#analyst estimate`

---
{% endraw %}
