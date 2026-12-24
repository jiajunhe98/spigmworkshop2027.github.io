---
layout: call
permalink: /submissions/ai-research/
title: Call for AI Research
nav_label: AI Research
track: ai
track_name: AI Research Track
anchor: ai-research-track-experimental
length: 4–9
summary: Investigations led by AI agents, with a record of how the research was done and verified.
description: Can an AI agent make progress on a concrete problem in probabilistic inference or generative modeling? We invite reports of largely autonomous investigations, including informative failures.
format: Use the dedicated AI template. References, disclosure statements and supporting appendices are excluded from the page limit.
review: Each report receives one human review and a separate technical review from an AI agent provided by the organizers. The agent checks derivations, code, experiments and supporting evidence. The human reviewer evaluates the scientific question and workflow and independently checks any concerns the agent raises. Human reviewers and organizers make all acceptance decisions.
presentation: One outstanding paper will be selected for a ten-minute oral presentation. The authors will receive a three-month subscription to an AI research service worth approximately USD 1,000 or an Amazon gift card of equal value.
nav: true
nav_order: 6
---

## Is this the right track?

You may use language models and research agents that can call tools, run experiments or analyze results. You may choose the problem and design the initial workflow. The AI system should carry out the investigation with minimal human intervention. **Document when and how people intervened.**

If AI only assisted with drafting, literature search or coding, submit to the [Standard Research Track]({{ '/submissions/' | relative_url }}). A general-purpose research agent is in scope only when it investigates a concrete [workshop problem]({{ '/submissions/#topics' | relative_url }}).

## Report format

**Keep the AI Research Track header and footer on every page**, including references and appendices. Complete the first-page summary of the AI system, its work, human input and verification. We recommend organizing the report into four parts.

1. **Research problem.** State why the question matters and what would count as meaningful progress.
2. **Why AI for this problem?** Explain which steps you chose to automate and why an agent might help.
3. **AI prompts and research workflow.** Identify each system and model version. Document prompts, tools, resources, decisions and human interventions. Include code and relevant interaction records so others can inspect the process and reproduce the central results.
4. **AI-developed methods and results.** Present the derivations, methods or experiments. Distinguish AI contributions from human corrections. Explain how you validated the claims and describe failures and limitations.

## Authorship and limits

AI may generate the report. Human authors remain fully responsible for its accuracy, originality, attribution and validity. In the AI use statement, describe who did what, how the human authors checked the claims, citations and code, and what remains unverified. **Each author may appear on at most two AI Research Track submissions.**

## Evaluation

Reviewers will assess scientific significance, the strength of the evidence and transparency. An unsuccessful investigation can make a valuable contribution if it yields scientific or methodological insight. Autonomy alone does not establish merit.

After the workshop, we’ll publish a summary of what worked, where human intervention was necessary and what the two reviews contributed.
