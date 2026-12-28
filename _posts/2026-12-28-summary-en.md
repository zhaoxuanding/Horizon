---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 19 items, 1 important content pieces were selected

---

**Technology News**
1. [NTU Study Maps Context Handoffs Between Planners and VLA Executors](#item-tech-news-1) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [NTU Study Maps Context Handoffs Between Planners and VLA Executors](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652752644&amp;idx=3&amp;sn=384cef0e22fdaf922cec98e57aa8d904) ⭐️ 7.0/10

Researchers at NTU's S-Lab, the University of Washington and the National University of Singapore have published a controlled study of the text handoff between high-level robot planners \(System 2\) and pretrained VLA executors \(System 1\), training and evaluating 453 policies across six VLA families — π0.5, GR00T N1.6, Hy-VLA, X-VLA, OpenVLA-OFT and NEO-VLA — on LIBERO, RoboMME, RoboCasa365 and LIBERO-Mem. Passing accurate context to an off-the-shelf VLA at inference time raised success by at most 3.1 percentage points, but post-training the model together with that context raised success by up to 57.0 points, with the gains coming from information the camera cannot see — prior history \(L3\) or the next action \(L4\) — rather than descriptions of the current scene \(L1/L2, at most 3.8 points\). On RoboMME's eight occlusion and video-goal tasks, giving history averaged 22.2% success, naming the next subgoal 40.1%, and specifying gripper displacement 80.9%. In closed-loop tests with fine-tuned Qwen3.5-9B and Qwen3.5-27B planners, VLAs trained on ground-truth context fell below the planner-free baseline, while VLAs post-trained on the planner's own error-carrying text beat it by 15.4 to 34.9 percentage points. The team has open-sourced the 9B and 27B planner weights, the context annotation data, and all evaluation results and training curves.

rss · 新智元 · Dec 27, 07:00

**「Why the handoff matters」** Fast/slow dual-system designs are a common embodied architecture: a high-level System 2 model plus a runtime harness interprets the scene, decomposes the task and checks progress, while a System 1 executor such as a VLA handles high-frequency continuous control, with instructions and context crossing a handoff interface between them. Earlier evaluations typically bundled planner, memory module, prompt format and action model together, making it hard to attribute a gain or failure to any one component; this study isolates the interface by fixing the executor training recipe, demonstrations and action labels within each model family and changing a single context condition at a time.

**「Design implications」** For teams building hierarchical embodied systems, the most actionable result is that a VLA should be post-trained on the errors the deployed planner actually makes: training on ground-truth context is not merely less effective but can push closed-loop success below the no-planner baseline \(down 1.7 and 8.3 points for π0.5 and GR00T, and about 28 points on RoboCasa365 with a 9B planner\). The authors also report that deleting context fields after a model has trained on them costs 22.7 points on average, and that switching the same content between natural language, JSON and code reduced success in 64 of 66 cross-format comparisons, so the interface format should be settled before training. Teams that cannot relabel data can instead append a single accurate subgoal sentence, which raised success by 16.6 to 20.6 points with a 9B planner, whereas swapping to the 27B planner in the subgoal-only closed-loop setting reduced success by 4.0 to 7.5 points.

**Tags**: `#embodied AI`, `#VLA`, `#robot learning`, `#system architecture`, `#control experiments`

---
{% endraw %}
