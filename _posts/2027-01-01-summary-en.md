---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: en
---

{% raw %}
> From 27 items, 7 important content pieces were selected

---

**Technology News**
1. [CV-OPD Adds a Negative Visual Teacher to Curb Shortcut Learning](#item-tech-news-1) ⭐️ 7.0/10
2. [Anthropic says Claude mobile apps included fraud-test code](#item-tech-news-2) ⭐️ 7.0/10
3. [xAI releases Grok 5 beta for engineering, coding, and knowledge work](#item-tech-news-3) ⭐️ 7.0/10

**Technology Blog**
1. [unkernel: A Linux Kernel Compiled to WebAssembly](#item-tech-blog-1) ⭐️ 4.0/10
2. [Grok 5 and River-1-Base: Year-End Releases with Compute Transparency](#item-tech-blog-2) ⭐️ 4.0/10
3. [Grok 5 Beta: Benchmark Leap and Anti-Refusal Stance](#item-tech-blog-3) ⭐️ 4.0/10

**Financial News**
1. [Persian Gulf-to-Asia tanker freight rates top $1 million a day amid Hormuz attacks](#item-finance-news-1) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [CV-OPD Adds a Negative Visual Teacher to Curb Shortcut Learning](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975143&amp;idx=3&amp;sn=91ab83f2d96017c77305d9f12d840bc7) ⭐️ 7.0/10

Researchers from Xiamen University and Moxin Technology propose CV-OPD, a contrastive on-policy visual distillation framework that adds a negative visual teacher to standard Vision-OPD. Using 6,241 visual reasoning samples for one epoch on eight A100 GPUs, CV-OPD raises Qwen3.5-4B's average accuracy to 78.24% across six fine-grained vision benchmarks—7.12 points above the base model and 2.32 points above Vision-OPD. Ablations that remove the contrastive divergence loss or the discrepancy-aware gate drop average accuracy to 76.81% and 76.88%, respectively. The paper, project page, and GitHub repository are public, though the article's headline claim about beating GPT-5.4 is not supported by the reported results.

rss · 量子位 · Dec 31, 07:51

**「Background」** Vision-OPD, the baseline this work targets, gives the teacher an answer-relevant image crop while the student sees the full image, then supplies token-level supervision along the student's own generated trajectories. That objective optimizes agreement with the teacher's output distribution but does not directly ensure that the student relies on the decisive visual evidence, the researchers argue.

**「Impact」** For multimodal post-training, the masked-evidence results show that benchmark accuracy alone can conceal shortcut reliance: Vision-OPD scored higher than the base model even when answer-relevant regions were replaced, while CV-OPD increased attention inside the target box from 7.23% to 12.67% of attention and identified missing visual evidence in 91.06% of its errors under occlusion. Practitioners evaluating fine-grained visual question answering should therefore pair accuracy with occlusion diagnostics.

**Tags**: `#multimodal LLM`, `#knowledge distillation`, `#vision-language models`, `#post-training`, `#shortcut learning`

---

<a id="item-tech-news-2"></a>
### [Anthropic says Claude mobile apps included fraud-test code](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753597&amp;idx=2&amp;sn=7e7c8a841b3d4f8d2fbab8c27b1b89e1) ⭐️ 7.0/10

Anthropic's support page now acknowledges that the Claude iOS and Android apps contained code related to a similar anti-fraud test, that the test has been switched off, and that it is deleting collected data and will remove the code in upcoming app updates. Anthropic says the desktop test covered fewer than 10% of Free, Pro, Max and Ultra accounts, excluded Team and Enterprise, and did not read chats, documents or typed content; it has not published comparable mobile figures, duration, data fields, or a specific app version that removes the code. As of the report, the US App Store build 1.261225.19 and the Google Play listing updated Dec. 25 carried only generic release notes. A third-party static audit of Android build 1.261218.19 by LiteLoaderCC found an encrypted Anthropic device check alongside a Sift risk SDK and Google Play Integrity; static code indicated access to device identifiers, root and emulator status, VPN/proxy state and SIM state, but the team did not capture live traffic or fully decrypt the component, so what was actually uploaded remains unverified.

rss · 新智元 · Dec 31, 04:26

**「Background」** The disclosure followed a paying user's reverse-engineering of the Claude desktop client after an account ban, which surfaced an encrypted module that waited for a server-supplied key and scanned the machine; security firm Symbolic Software reportedly cataloged 185 checks and called it spyware. Anthropic's help page says the desktop test covered fewer than 10% of Free, Pro, Max and Ultra accounts, excluded Team and Enterprise, and did not read chats, documents or typed content.

**「Impact」** Affected mobile users should install the forthcoming App Store or Google Play update—or leave automatic updates enabled—because Anthropic has not identified a specific build that removes the code, leaving current installations unverified. For security teams, the Android audit supports treating build 1.261218.19 as capable of collecting device fingerprints, even though live uploads were not observed.

<details><summary>References</summary>
<ul>
<li><a href="https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude">Removing a fraud prevention test from Claude | Claude Help Center</a></li>

</ul>
</details>

**Tags**: `#AI隐私`, `#移动安全`, `#Anthropic Claude`, `#代码审计`, `#数据收集`

---

<a id="item-tech-news-3"></a>
### [xAI releases Grok 5 beta for engineering, coding, and knowledge work](https://aihot.news/daily/2027-01-01) ⭐️ 7.0/10

xAI has released Grok 5 in beta, positioning it as a frontier model for coding, engineering, and knowledge work and claiming it outperforms all publicly available models on SpaceX and Tesla real-world engineering benchmarks. The digest describes Grok 5 as a 1.8-trillion-parameter looped transformer trained on 100 trillion tokens using 220,000 NVIDIA GPUs over 11 days. It also cites an Artificial Analysis evaluation giving Grok 5 an Intelligence Index score of 60, comparable to Gemini 4 Neon \(xhigh\). These figures are headline-level claims in an aggregated digest without linked primary sources or detailed methodology.

rss · AIHOT 日报 · Jan 1, 00:00

**「Background」** A looped transformer, the architecture the digest attributes to Grok 5, reuses a set of layers iteratively instead of passing each token through a fixed stack only once, increasing effective depth at the cost of additional computation. A third-party release tracker dates the Grok 5 preview to Dec. 31, 2026, 101 days after Grok 4.7, making it the next major step in xAI's Grok line.

**「Impact」** For teams choosing coding models, xAI's claim that Grok 5 beats all public models applies to SpaceX and Tesla engineering benchmarks, while the cited third-party index places Grok 5 level with Gemini 4 Neon \(xhigh\), so developers should validate it on their own workloads before treating it as a general-purpose leader.

<details><summary>References</summary>
<ul>
<li><a href="https://aireleasetracker.com/model/xai/grok-5">Grok 5 — Benchmarks, Specs &amp; Release Date</a></li>

</ul>
</details>

**Tags**: `#AI models`, `#xAI Grok`, `#model releases`, `#AI industry news`, `#benchmarks`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [unkernel: A Linux Kernel Compiled to WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 4.0/10

rss · Simon Willison · Dec 31, 23:47

**「Background」** Simon Willison had previously experimented with v86 for running Linux in WebAssembly, but that project emulates an entire computer.

**「Solution」** He points to unkernel, a new project from Pooya Parsa — creator and maintainer of Nitro, H3, and UnJS — which describes itself as "a real Linux kernel, compiled to WebAssembly." Unlike v86, unkernel offers a smaller, faster mechanism in which syscalls are handled directly by the kernel running as native WASM. Launched in November, the project is already seeing a flurry of activity. Willison notes it works well in a browser but says he is also excited about its potential as a robust sandbox for server-side code. A companion package, unkernel-rs, provides Rust and Python bindings for running Linux 7.x micro-VMs with Wasmtime as the WebAssembly engine; a uv one-liner invoking \`unkernel\_rs.Vm\(\).shell\("uname -a"\)\` returned \`Linux unkernel 7.3.4+ \#603f80190af8 SMP Mon Nov 30 11:42:45 UTC 2026 aarch64 Linux\`. He encountered the project while looking into computerplease by Steve Faulkner, which uses unkernel to run very cheap full Linux machines inside Cloudflare Durable Objects. The entry is a short pointer and offers no benchmarks or deeper explanation of the syscall mechanism.

**「Takeaway」** unkernel's approach — handling syscalls in a native-WASM kernel rather than emulating a whole machine — makes it interesting both for in-browser Linux and as a lightweight server-side sandbox, though the post leaves its performance and limits unexamined.

**Tags**: `#webassembly`, `#linux`, `#virtualization`, `#sandboxing`, `#link-blog`

---

<a id="item-tech-blog-2"></a>
### [Grok 5 and River-1-Base: Year-End Releases with Compute Transparency](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 4.0/10

rss · Simon Willison · Dec 31, 23:33

**「Background」** On the final day of 2026, two labs released new models: Grok 5 from SpaceX Super Intelligence and River-1-Base from startup River. The pair stood out less for benchmark leadership than for unusually frank disclosures about training compute from both a proprietary and an open-weight lab.

**「Solution」** SpaceX Super Intelligence, formerly SpaceXSI, describes Grok 5 as a 1.8-trillion-parameter looped transformer trained on 100 trillion tokens using a new C++ stack. The run used 220,000 NVIDIA GPUs over 11 days, with GB300 NVL72 racks rated at 136 kilowatts drawing a median 86% of rated power; the next model is already at 91%. Internal SpaceX and Tesla engineering benchmarks place Grok 5 above all public models, while Artificial Analysis scores it at 60, equal to Gemini 4 Neon and just behind OpenAI and Anthropic’s best, 25 points above Grok 4.7. It is in closed beta. River-1-Base is a 2.66-trillion-parameter open-weight model with 52.8 billion active parameters and a 1M context, built by a team of four in about 60 days on GB300 GPUs. River says the run consumed roughly 1.38 million GB300 GPU-hours, estimated at about $7.5 million at a $5.45 hourly market rate or roughly $6 million at steady-state speed. The 5.32 TB Hugging Face release carries a license requiring downstream models to include “River” in their names. Simon Willison has not accessed either model and is waiting for River-1 to appear on OpenRouter, ideally as an instruct-tuned variant.

**「Takeaway」** Willison welcomes the year ending with both a closed and an open-weight lab reporting concrete training-compute figures, even though he has not independently tested either model or its benchmark claims.

**Tags**: `#AI model releases`, `#training compute transparency`, `#open-weight models`, `#benchmark claims`, `#industry news`

---

<a id="item-tech-blog-3"></a>
### [Grok 5 Beta: Benchmark Leap and Anti-Refusal Stance](https://latent.space/p/ainews-grok-5/) ⭐️ 4.0/10

rss · Latent Space · Jan 1, 02:03

**「Background」** After a poorly received Grok 4 series and an internal shakeup, SpaceXSI's Grok 5 beta arrives as a claimed return to the frontier, framed around both benchmark gains and unrestricted research.

**「Solution」** SpaceXSI released Grok 5 in request-only early beta as a 1.8T-parameter looped model with a 500K-token context, effort tiers, and $2/$6 per million input/output tokens; Musk said a 3.6T looped successor is 35% through an 18-day pretraining run. On Artificial Analysis, Grok 5 reaches 60 at high and max effort, a 25-point jump over Grok 4.7 that ties Gemini 4 Neon, while high effort matches max at 57% lower cost per task \($2.98 vs. $6.97\). SemiAnalysis ranks it \#3 on GDPx at 29.9%, behind Claude Opus 5.6 \(33.7%\) and GPT-Ada \(33.6%\) but ahead of GPT-6.3 Astra \(29.3%\), at $51 vs. $118 per task. Mercor puts it \#2 on APEX-Agents at 84.0%, just behind Gemini 4 Carbon's 84.2%, while FrontierRSI ranks it \#1 on AI research tasks. The company and Musk emphasize no restrictions on cybersecurity, biomedical, or AI/superintelligence research. Analyst @teortaxesTex estimates ~220K GB300 GPUs and an inference breakeven near $1.50 per million output tokens, implying 60%+ margins; Dylan Patel argues GDPx divergence and failure patterns rebut distillation rumors.

**「Takeaway」** The roundup's larger point is that a fourth competitive frontier lab, explicitly unrestricted on research, could reshape benchmark competition and pricing; however, the case still rests heavily on early benchmark and vendor claims rather than methodological scrutiny.

**Tags**: `#LLM benchmarks`, `#model releases`, `#AI news roundup`, `#inference pricing`, `#benchmark skepticism`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Persian Gulf-to-Asia tanker freight rates top $1 million a day amid Hormuz attacks](https://www.cnbc.com/2026/12/31/bwet-oil-tanker-etf-hormuz-freight-rates-2026.html) ⭐️ 7.0/10

Freight rates for oil tankers traveling from the Persian Gulf to Asia rose above $1 million per day in fall 2026 as Iran escalated attacks on vessels transiting the Strait of Hormuz, CNBC reported.

rss · CNBC Investing · Dec 31, 16:06

**「Background」** The ETF referenced, BWET, is an exchange-traded fund designed to track crude oil tanker freight rates through futures contracts, according to its sponsor, Amplify ETFs.

**「Impact」** Oil buyers shipping crude from the Gulf to Asia face higher transport costs when these freight rates rise.

<details><summary>References</summary>
<ul>
<li><a href="https://amplifyetfs.com/bwet/">Pure play exposure to crude oil tanker shipping futures - Amplify ETFs</a></li>

</ul>
</details>

**Tags**: `#oil shipping`, `#Strait of Hormuz`, `#freight rates`, `#geopolitical risk`, `#energy markets`

---
{% endraw %}
