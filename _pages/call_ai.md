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
      <td>Both</td>
    </tr>
    <tr>
      <th scope="row">3</th>
      <td>Over several discussions, AI suggests a key step in a derivation or a new algorithm. You develop the idea further and verify it.</td>
      <td>Both</td>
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

These examples are a guide. **Both** means either the [Standard Research Track]({{ '/submissions/' | relative_url }}) or the AI Research Track is a good fit. There is no sharp boundary between human-led and AI-led research. Choose the track that best fits your work and clearly disclose what you and the AI each contributed.

If AI only helped with writing, literature search or coding, we recommend the Standard Research Track. A general-purpose agent is in scope when it investigates a concrete [workshop problem]({{ '/submissions/#topics' | relative_url }}).

## Report format

**Keep the AI Research Track header and footer on every page**, including references and appendices. Complete the first-page summary of the AI system, its work, human input and verification. We recommend organizing the report into four parts.

1. **Research problem.** State why the question matters and what would count as meaningful progress.
2. **Why AI for this problem?** Explain which parts of the research you chose to pursue with AI and why.
3. **AI prompts and research workflow.** Identify each system and model version. Document prompts, tools, resources, decisions and human interventions. Include code and relevant interaction records so others can inspect the process and reproduce the central results.
4. **AI-developed methods and results.** Present the derivations, methods or experiments. Distinguish AI contributions from human corrections. Explain how you validated the claims and describe failures and limitations.

## Authorship and limits

AI may generate the report. Human authors remain fully responsible for its accuracy, originality, attribution and validity. In the AI use statement, describe who did what, how the human authors checked the claims, citations and code, and what remains unverified. **Each author may appear on at most two AI Research Track submissions.**

## Evaluation

Reviewers will assess scientific significance, the strength of the evidence and transparency. An unsuccessful investigation can make a valuable contribution if it yields scientific or methodological insight. Autonomy alone does not establish merit.

After the workshop, we’ll publish a summary of what worked, where human intervention was necessary and what the two reviews contributed.
