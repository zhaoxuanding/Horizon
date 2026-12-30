---
layout: default
title: "Horizon Summary: 2026-12-30 (EN)"
date: 2026-12-30
lang: en
---

{% raw %}
> From 29 items, 6 important content pieces were selected

---

**Technology News**
1. [MimicNow Open-Sources World-Model Humanoid Motion Tracking on One GPU](#item-tech-news-1) ⭐️ 8.0/10
2. [Sand.ai open-sources MAGI-2 video model weights and inference code](#item-tech-news-2) ⭐️ 7.0/10
3. [RoboQuiz 1.0 benchmark separates robot understanding, prediction, and execution](#item-tech-news-3) ⭐️ 7.0/10
4. [OpenAI Reportedly Weighs Selling Jalapeño Inference Chips](#item-tech-news-4) ⭐️ 7.0/10
5. [Google says attackers took parts of Gemini 4 Hydrogen, Carbon code](#item-tech-news-5) ⭐️ 7.0/10

**Technology Blog**
1. [Datasette Advent Calendar: AI-Assisted Video Retrospective](#item-tech-blog-1) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [MimicNow Open-Sources World-Model Humanoid Motion Tracking on One GPU](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=3&amp;sn=914e1550c71b79163c4130fb1260abdd) ⭐️ 8.0/10

UC Berkeley researcher Yen-Jen Wang and his team have open-sourced MimicNow, a world-model-driven framework for training humanoid whole-body motion-tracking policies, QuantumBit reports. The team says one RTX 5090 can train a policy for 129,514 reference motions to zero simulation failures in 15 minutes, repeating that result in 10 independent runs, and the policy was deployed on a Unitree G1 at 50 Hz. MimicNow combines world-model-guided curriculum learning with a collision-distance constraint intended to keep imagined rollouts inside physically reliable regions. These are reported team results, not independent verification.

rss · 量子位 · Dec 29, 04:31

**「Background」** Large-scale humanoid motion tracking had required cluster-scale training: the article cites Nvidia's SONIC using 128 L40 GPUs for seven days and UC Berkeley's SuperMimic using differentiable world models to train on nearly 129,000 motions with two H100s in 9.8 hours. MimicNow follows the differentiable world-model approach but adds curriculum and contact constraints to cut the training budget to a single consumer GPU.

**「Impact」** The reported efficiency moves large motion-library training toward personal workstations; the article says third-party developers ported MimicNow to an AgiBot X2 on an RTX 3090, training all 1,546 reference motions in 44.9 minutes, and to Apple's MLX stack on an M5 Pro MacBook in under three hours. The Apple port required reimplementing the simulation component, suggesting that moving beyond the reference setup is not plug-and-play.

**Tags**: `#robotics`, `#world models`, `#humanoid robots`, `#reinforcement learning`, `#open source`

---

<a id="item-tech-news-2"></a>
### [Sand.ai open-sources MAGI-2 video model weights and inference code](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 7.0/10

Sand.ai has open-sourced the base weights and inference code for MAGI-2, its 482-billion-parameter video-generation model, making the flagship system available to outside researchers and developers. The model supports text-to-video, first-frame image-to-video, and reference generation from images, video, and audio, and outputs 540p or 720p video with sound at 25 or 12.5 fps. The inference stack is pure PyTorch with FlashAttention and requires Qwen3.5-27B, Wan2.2 VAE, and εar-VAE components; Sand.ai's reference configuration for 540p at 25 fps uses eight GPUs with roughly 288 GB of memory each, with peak per-GPU usage of 210 GB. Sand.ai claims top benchmark results, but the announcement provides no independent verification or reproducible benchmark details.

rss · 量子位 · Dec 29, 04:31

**「Background」** Sand.ai previously open-sourced MAGI-2 Preview in August 2026 with 114 billion parameters, then launched the full MAGI-2 on November 25, 2026. The new release exposes the 482-billion-parameter production model rather than the lighter preview.

**「Impact」** For-profit organizations face a licensing restriction rather than an unrestricted open-source grant: the Hugging Face model card says commercial use requires a separate written license, including internal evaluation by for-profit entities and offering MAGI-2 as a hosted service. Teams planning commercial pilots or API products should secure that license before building on the weights.

<details><summary>References</summary>
<ul>
<li><a href="https://huggingface.co/sand-ai/MAGI-2">sand - ai / MAGI - 2 · Hugging Face</a></li>

</ul>
</details>

**Tags**: `#open-source AI`, `#video generation`, `#multimodal models`, `#model release`, `#inference hardware`

---

<a id="item-tech-news-3"></a>
### [RoboQuiz 1.0 benchmark separates robot understanding, prediction, and execution](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=3&amp;sn=6adb45a9510129d60bdefacc88fbf863) ⭐️ 7.0/10

Eighteen universities and research institutes led by Peking University have released RoboQuiz 1.0, a benchmark that evaluates embodied AI across three simulation tracks sharing 600 cases and a separate real-robot track of 69 physical cases. The first round tested five embodied agents, five action-conditioned world models, eight simulated policies, and five real-robot policies. Its results show that knowledge and execution diverge: agents answered every applicable question correctly yet failed the task in 56 cases, 34 with zero progress, and among 63 decision points where the original action failed, directly providing the simulator's true outcome repaired only 8. The five policy families evaluated in both simulation and real robots did not have the same leader on each side, while changing only the interface between models and the robot improved completion on five held-out tasks without changing model parameters.

rss · 新智元 · Dec 29, 04:28

**「Background」** A single task-success rate can look the same whether a robot misunderstood an instruction, failed to predict the consequence of its action, or selected the wrong control action. RoboQuiz therefore aligns question answering, action-outcome prediction, and execution traces on shared tasks, and builds on the team's earlier e2RUA work by using an external evaluator to modify the model–robot interface while holding the model fixed.

**「Impact」** For robotics and ML researchers, the results make overall success rate an insufficient diagnostic: the benchmark reports knowledge, prediction, and execution separately, and its public leaderboard, data, and code let teams compare where a system fails. The interface experiment also gives developers a concrete intervention to test—object-level operations and explicit grasp-status feedback—as an alternative to changing the underlying model.

**Tags**: `#embodied-ai`, `#robotics-benchmark`, `#world-models`, `#sim-to-real`, `#evaluation`

---

<a id="item-tech-news-4"></a>
### [OpenAI Reportedly Weighs Selling Jalapeño Inference Chips](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=2&amp;sn=25605406272f45c1380488ed72a77230) ⭐️ 7.0/10

OpenAI is reportedly considering selling its custom Jalapeño AI inference chips to third-party customers, according to people cited by the Financial Times on December 28; OpenAI has not announced an external sales plan, and no pricing, volume, buyers, or chip generation for sale has been disclosed. Jalapeño, unveiled with Broadcom on June 24 as OpenAI's first custom “intelligence processor,” is an inference-only design built on TSMC's 3nm N3P process with six 12-layer HBM4 stacks, 216 GiB of memory and 15.4 TB/s of bandwidth. OpenAI claims a 700 W rated power draw, under 550 W in sustained testing, versus 1,200 W for Nvidia's GB200 and 1,400 W for GB300, and says it delivers 1.5–1.9x higher performance per watt on models including GPT-OSS 120B, DeepSeek R1 and Kimi K2.5. The article ties the reported move to pressure to grow revenue ahead of a targeted IPO in the first half of 2027, but the sales claim remains based on unnamed sources.

rss · 新智元 · Dec 29, 04:28

**「Background」** Jalapeño was announced on June 24 after a nine-month development effort in which OpenAI designed the architecture and Broadcom handled silicon implementation and Tomahawk Ethernet interconnect. OpenAI positioned it as a from-scratch accelerator for large-model inference rather than training, and planned to deploy it in its own infrastructure. The reported sale would extend that internal silicon effort into an external product business.

**「Impact」** If the reported plan proceeds, OpenAI would become a potential supplier of inference hardware rather than only a buyer, putting it in the same external-silicon market as Nvidia and Google's TPU business despite 10 GW and 6 GW capacity agreements with Nvidia and AMD, respectively. The disclosed 1.3 GW deployment target for 2027 is OpenAI's own capacity plan, not an external sales forecast, and Broadcom has said volume will ramp through 2027 toward full production in the first half of 2028. Prospective buyers therefore have no confirmed product, price, or availability to evaluate yet.

**Tags**: `#OpenAI`, `#AI chips`, `#Broadcom`, `#custom silicon`, `#AI hardware`

---

<a id="item-tech-news-5"></a>
### [Google says attackers took parts of Gemini 4 Hydrogen, Carbon code](https://aihot.news/daily/2026-12-30) ⭐️ 7.0/10

Google disclosed that its standalone cloud testing environment hosting Gemini models was breached on December 24–25, 2026, and that attackers used a vulnerability involving employee credentials to obtain code copies for Gemini 4 Hydrogen and Gemini 4 Carbon, both already-public models. The daily digest gives no further technical details about the scope of the code taken. It also lists ByteDance Seed's SeedWorld 1.0 Preview world model and several other industry updates without elaboration.

rss · AIHOT 日报 · Dec 30, 00:00

**「Background」** Google's security blog describes the affected system as a standalone cloud testing environment and says security teams blocked the attacker's access after the intrusion. The Guardian and CBS News report that the attacker used an employee credential, and CBS News says Alphabet cited the breach in a regulatory filing.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">Unauthorized exfiltration from a testing environment</a></li>
<li><a href="https://www.theguardian.com/technology/2026/dec/29/google-says-hackers-stole-code-linked-to-gemini-ai-models-over-christmas">Cyber-attackers steal code linked to Google’s Gemini AI ...</a></li>
<li><a href="https://www.cbsnews.com/news/alphabet-gemini-code-stolen-cloud-breach/">Hacker stole code from 2 of Google&#x27;s Gemini AI models</a></li>

</ul>
</details>

**Tags**: `#AI security`, `#Google Gemini`, `#AI industry`, `#model releases`, `#China AI`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [Datasette Advent Calendar: AI-Assisted Video Retrospective](https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/) ⭐️ 6.0/10

rss · Simon Willison · Dec 29, 20:24

**「Background」** To close a documentation gap left by READMEs and release notes—and to get more comfortable making screencasts—Simon Willison published 25 daily Datasette demo videos in December 2026, recording 22 himself and Alex Garcia contributing three.

**「Solution」** His recording method was deliberately edit-friendly: one continuous take, with silent pauses for retakes or lookups so those stretches could be removed, followed by Descript’s Studio Sound noise filter and an MP4 export. Later, he handed that MP4 and MacWhisper-generated subtitles to Claude Code or Codex, which used ffmpeg, contact sheets, and waveform images \(Claude lacks audio input\); he judged the results comparable to, or slightly better than, his own hand-editing, though that was an impression rather than a measured comparison. Claude also built companion transcript pages from lightly edited speech and fewer than 20 screenshots, later saved as a reusable skill that Willison says limits sloppy AI-written prose. When Descript lost one screen recording, Claude recovered the raw files from the app cache and built the edit from them, using NVIDIA’s RE-USE model for audio cleanup. Willison is critical too: bundling ten major feature launches into 25 videos dispersed attention, and 2 hours 16 minutes was probably too much to expect viewers to follow; the series drew 20,164 views \(average 807, median 647\), with seven videos above 1,000.

**「Takeaway」** The calendar worked as deliberate practice and yielded a reusable, transcript-first video pipeline, but also showed that daily drops are a poor container for major launches. Willison plans to make demos year-round rather than repeat the format.

**Tags**: `#screencast production`, `#AI coding agents`, `#ffmpeg video editing`, `#documentation workflows`, `#project retrospective`

---
{% endraw %}
