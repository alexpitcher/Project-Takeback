# Research

Takeback draws on human factors, systems engineering and developer-experience research. The following work informs its design; it does not prove that Takeback improves a particular estate. Measure that locally.

## Automation and human recovery

- Lisanne Bainbridge (1983), [Ironies of Automation](https://doi.org/10.1016/0005-1098(83)90046-8). Automation can shift difficult abnormal work to the people least prepared for it. Takeback tests independent recovery, not only routine invocation.
- Mica Endsley and Esin Kiris (1995), [The Out-of-the-Loop Performance Problem and Level of Control in Automation](https://doi.org/10.1518/001872095779064555). Supervisory control can affect situation awareness and manual takeover performance.
- Nadine Sarter and David Woods (1995), [How in the World Did We Ever Get into That Mode?](https://doi.org/10.1518/001872095779049516). Proliferating automation modes increases monitoring demands; make actual state visible.
- David Woods (2018), [The theory of graceful extensibility](https://doi.org/10.1007/s10669-018-9708-3). Retain capacity to adapt to unexpected demands rather than collapsing at the boundary of a fixed workflow.

## Human–AI interaction and usability

- Saleema Amershi et al. (2019), [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/). Eighteen guidelines evaluated through multiple rounds, including 49 practitioners and 20 products. See the [HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/) for design patterns supporting correction and control.
- Jakob Nielsen, [Ten usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/). Visible system status, recognition over recall, clear recovery and control motivate usable native interfaces.

## Operational practice and developer experience

- Abi Noda et al. (2023), [DevEx: What Actually Drives Productivity](https://www.michaelagreiler.com/wp-content/uploads/2024/06/DevEx-WhatDrivesProductivity.pdf). Feedback loops, cognitive load and flow inform the operator-burden assessment.
- Google SRE, [Emergency response](https://sre.google/sre-book/emergency-response/) and [Eliminating toil](https://sre.google/sre-book/eliminating-toil/). Rehearse abnormal recovery and reduce repetitive operator work.
- METR (2025), [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/). In a randomised study of 16 developers and 246 tasks, AI use increased measured completion time by 19%, despite the participants' perception of acceleration. The finding is specific to that sample and early-2025 tools, not a statement about today's models. It motivates measuring actual outcomes.

## Agent evaluation

- [SWE-agent](https://arxiv.org/abs/2405.15793) and [Agentless](https://arxiv.org/abs/2407.01489) motivate comparing usable interfaces and simpler workflows before adopting complex agent loops.
- [tau-bench](https://arxiv.org/abs/2406.12045) motivates state-based evaluation and repeatability; [AI Agents That Matter](https://agents.cs.princeton.edu/) emphasises cost and evaluation rigour.
- [AIOpsLab](https://microsoft.github.io/AIOpsLab/) motivates reproducible operational faults with independent evidence.

Evaluate both authorised should-act tasks and similar genuine should-abstain cases. Include held-out novel tasks, partial failures and takeover. Grade actual effects, not a prescribed tool transcript. A benchmark is not an authority boundary, and observed safe behaviour does not replace independently enforced policy.

## Proportionate software verification

- Martin Fowler, [Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html), and Ham Vocke (2018), [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html): favour a balanced portfolio of focused low-level and integration tests, with fewer costly broad-stack tests for their unique coverage. The pyramid is a heuristic, not a mandated ratio.
- Google Testing Blog (2015), [Just Say No to More End-to-End Tests](https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html): test feedback speed, reliability and diagnostic specificity matter alongside defect detection. Apply the principle by selecting representative end-to-end trials when integration is the actual uncertainty, not by eliminating them.
