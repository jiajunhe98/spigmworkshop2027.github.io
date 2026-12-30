---
layout: call
permalink: /submissions/ai-research/
title: Call for AI Research
nav_label: AI Research
track: ai
track_name: AI Research Track
anchor: ai-research-track-experimental
length: 4–9
summary: Studies where AI helps develop a scientific idea, designs a method or leads an investigation.
description: We welcome work in probabilistic inference and generative modeling where AI makes a substantive scientific contribution. You might develop a proof with an AI assistant or ask an autonomous agent to investigate an open question.
format: Use the dedicated AI template. References, disclosure statements and supporting appendices are excluded from the page limit.
review: Each report receives one human review and a separate technical review from an AI agent provided by the organizers. The agent checks derivations, code, experiments and supporting evidence. The human reviewer evaluates the scientific question and workflow and independently checks any concerns the agent raises. Human reviewers and organizers make all acceptance decisions.
presentation: One outstanding paper will be selected for a ten-minute oral presentation. The authors will receive a three-month subscription to an AI research service worth approximately USD 1,000 or an Amazon gift card of equal value.
nav: true
nav_order: 6
---

## Why we created this track

AI is changing how we conduct scientific research, from formulating research questions and developing new theories to designing and conducting experiments.

**What can AI already contribute to scientific discovery in probabilistic inference and generative modeling? How can we make the most of its capabilities today? What might scientific research look like in the future?**

We created the AI Research Track to explore these questions. We welcome a broad spectrum of human–AI collaboration, including fully autonomous research. By bringing together diverse approaches, experiences, successes and failures, we hope to spark discussion about the future of scientific research in our community.

<h2 id="is-this-the-right-track">Which track should I choose?</h2>

Consider how AI shaped the ideas, methods and interpretation of results. AI can write most of the code yet play a limited scientific role. A single insight from AI can change the course of a project, even when you guide the work at every stage.

<table class="track-examples" aria-labelledby="is-this-the-right-track">
  <thead>
    <tr><th scope="col" aria-label="Example number">#</th><th scope="col">Research workflow</th><th scope="col">Recommended track</th></tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">1</th>
      <td>You propose the idea and design the method and experiments. AI writes most of the code and the paper.</td>
      <td class="standard">Standard</td>
    </tr>
    <tr>
      <th scope="row">2</th>
      <td>You propose the idea. AI designs the method and experiments and writes most of the code and the paper. You verify the results.</td>
      <td>Either</td>
    </tr>
    <tr>
      <th scope="row">3</th>
      <td>Over several discussions, AI suggests a key step in a derivation or a new algorithm. You develop the idea further and verify it.</td>
      <td>Either</td>
    </tr>
    <tr>
      <th scope="row">4</th>
      <td>You choose a research direction and relevant papers. AI proposes a research idea. You select it and guide the project throughout. AI implements the method, runs experiments and analyzes the results. You verify the work.</td>
      <td class="ai">AI Research</td>
    </tr>
    <tr>
      <th scope="row">5</th>
      <td>You pose a scientific question. An AI agent independently explores several approaches and uses each experiment’s results to decide what to try next.</td>
      <td class="ai">AI Research</td>
    </tr>
    <tr>
      <th scope="row">6</th>
      <td>An AI agent independently reviews the literature, identifies a problem, proposes a hypothesis, conducts the study and writes the paper. You oversee the work and verify the findings.</td>
      <td class="ai">AI Research</td>
    </tr>
  </tbody>
</table>

These examples are a guide. **Either** means you can choose the [Standard Research Track]({{ '/submissions/' | relative_url }}) or the AI Research Track. There is no sharp boundary between human-led and AI-led research. Choose the track that best fits your work and clearly disclose what you and the AI each contributed.

If AI only helped with writing, literature search or coding, we recommend the Standard Research Track. A general-purpose agent is in scope when it investigates a concrete [workshop problem]({{ '/submissions/#topics' | relative_url }}).

## Report format

**Keep the AI Research Track header and footer on every page**, including references and appendices. Complete the first-page summary of the AI system, its work, human input and verification. We recommend organizing the report into four parts.

1. **Research problem.** State why the question matters and what would count as meaningful progress.
2. **Why AI for this problem?** Explain which parts of the research you chose to pursue with AI and why.
3. **AI prompts and research workflow.** Identify each system and model version. Document prompts, tools, resources, decisions and human interventions. Include code and relevant interaction records so others can inspect the process and reproduce the central results.
4. **AI-developed methods and results.** Present the derivations, methods or experiments. Distinguish AI contributions from human corrections. Explain how you validated the claims and describe failures and limitations.

## Authorship and limits

AI may generate the report. Human authors remain fully responsible for its accuracy, originality, attribution and validity. In the AI use statement, describe who did what, how the human authors checked the claims, citations and code, and what remains unverified. **Each author may appear on at most two AI Research Track submissions.**

<section class="ai-faq" id="faq" aria-labelledby="evaluation">
  <h2 id="evaluation">Frequently asked questions</h2>
  <details>
    <summary>Do the Standard and AI Research Tracks have the same acceptance criteria?</summary>
    <div class="faq-answer">
      <p>Both tracks uphold the same standards of scientific rigor, significance and research integrity. However, they differ in what constitutes a meaningful contribution.</p>
      <p>For the <strong>Standard Research Track</strong>, reviewers primarily assess the scientific significance, technical soundness and clarity of the work, consistent with previous editions of SPIGM.</p>
      <p>For the <strong>AI Research Track</strong>, reviewers will first assess compliance with the track requirements, including clear and comprehensive disclosure of AI and human contributions. The evaluation will then focus on the following aspects.</p>
      <ul>
        <li><strong>Research direction and problem selection.</strong> How important, interesting and well motivated is the scientific question being investigated?</li>
        <li><strong>Significance of the findings.</strong> Do the results meaningfully advance our understanding of the scientific problem or of AI-driven research? What have we learned from this investigation that we did not know before, and why does it matter?</li>
        <li><strong>Critical assessment of the findings.</strong> How thoroughly have the authors and/or AI systems assessed the significance and implications of their own findings? Have they critically examined whether the observed improvements are meaningful, considered alternative explanations, identified limitations and questioned their own conclusions? Do they demonstrate an appropriate understanding of what the results establish and what remains uncertain?</li>
        <li><strong>AI involvement and transparency.</strong> What scientific contributions did AI make? Are the roles of AI and human researchers, including human interventions and corrections, clearly documented?</li>
        <li><strong>Evaluation rigor and integrity.</strong> Does the evaluation genuinely measure progress toward the stated scientific objective? What safeguards were taken against information leakage, exploitation of evaluation metrics, unintended shortcuts and selective reporting?</li>
        <li><strong>Scientific validity and verification.</strong> Are the conclusions supported by sufficient evidence? How have the authors independently verified the derivations, implementations and experimental results produced by AI?</li>
        <li><strong>Reproducibility and auditability.</strong> Are sufficient prompts, interaction records, code and experimental details provided for reviewers to inspect the research process and reproduce the central findings?</li>
        <li><strong>(Optional) Insights into AI-driven research.</strong> What can we learn from this investigation about the capabilities and limitations of AI in conducting scientific research?</li>
      </ul>
      <p>Methodological novelty and the originality of the proposed solution carry less weight in this track. <strong>The scientific significance of the findings remains a central criterion for acceptance.</strong> A rigorously conducted investigation that yields little scientific or methodological insight is unlikely to meet the acceptance criteria. Similarly, a higher degree of AI autonomy does not, in itself, imply a stronger contribution.</p>
    </div>
  </details>
  <details>
    <summary>Will reviewers know which track they are reviewing for?</summary>
    <div class="faq-answer">
      <p>Yes. Reviewers will be informed of the submission track and will evaluate each paper according to the corresponding criteria.</p>
    </div>
  </details>
  <details>
    <summary>Failure cases in AI-driven research</summary>
    <div class="faq-answer">
      <p>We also welcome submissions to the AI Research Track that investigate when, how and why AI systems fail in scientific research. Examples include the following.</p>
      <ul>
        <li><strong>Evaluation hacking</strong>, such as exploiting loopholes in evaluation protocols or information leakage to achieve misleading improvements.</li>
        <li><strong>Scientific reasoning failures</strong>, such as incorrect derivations, unjustified assumptions or conclusions unsupported by experimental evidence.</li>
        <li><strong>Failures of scientific exploration</strong>, such as repeatedly pursuing unproductive directions or failing to revise hypotheses in response to contradictory evidence.</li>
      </ul>
      <p><strong>A failure alone does not constitute a meaningful contribution.</strong> Simply demonstrating that an AI-proposed method performs poorly is insufficient. A valuable failure case should yield substantive insights into why the approach failed, reveal a previously unrecognized limitation, challenge an existing assumption or inform future research practices.</p>
      <p>We encourage authors to document and analyze these failures, investigate their underlying causes and discuss potential mitigation strategies. A successful mitigation is not required for acceptance. Apparent improvements resulting from such failures must not be presented as genuine scientific advances.</p>
      <p>Submissions whose primary contribution is a failure case should use the title format <strong>“A failure case of XXX”</strong>.</p>
    </div>
  </details>
</section>

After the workshop, we’ll publish a summary of what worked, where human intervention was necessary and what the two reviews contributed.
