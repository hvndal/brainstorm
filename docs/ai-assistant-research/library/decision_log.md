# Master decision log

## Round 1 — ClaimGround

- Problem: LLMs hallucinate and citations can be wrong; claims need claim-level evidence checks.
- Decision: provisional_keep
- Reason: Direct legal research products exist, but a general claim-level evidence graph with support verdicts and contradiction detection remains differentiated.

## Round 2 — Real-time fact-checking assistant

- Problem: LLMs can repeat stale or false information.
- Decision: reject
- Reason: VerifEye, Whisp, and Manus already provide live fact-checking workflows.

## Round 3 — Long-document QA with page citations

- Problem: Long contexts lose track of evidence and page locations.
- Decision: reject
- Reason: LongCite and existing long-document prompting products already cover page-level citations.

## Round 4 — Deterministic math verifier

- Problem: LLMs make arithmetic and unit errors.
- Decision: reject
- Reason: QWED, Apify math tools, and deterministic calculator engines already cover verification.

## Round 5 — PlanCheck multi-step plan validator

- Problem: AI agents lose constraints, dependencies, and ordering during execution.
- Decision: provisional_keep
- Reason: Planner/executor/validator GitHub agents exist, but a polished deterministic plan compiler with approval gates remains differentiated.

## Round 6 — Private on-device AI assistant

- Problem: Cloud AI exposes private data.
- Decision: reject
- Reason: Layla, Secret AI, and On Device AI already provide private local assistants.

## Round 7 — Offline-first AI assistant with sync

- Problem: AI assistants fail without connectivity.
- Decision: reject
- Reason: Layla and offline AI agent projects already cover offline operation and sync queues.

## Round 8 — Multimodal document assistant with human verification

- Problem: OCR and vision models make extraction errors.
- Decision: reject
- Reason: Mistral OCR and human verification services already cover document intelligence and review.

## Round 9 — Meeting audio assistant with speaker attribution

- Problem: Meeting notes misattribute speakers and action items.
- Decision: reject
- Reason: Otter and AssemblyAI already cover transcription, speaker labels, and action items.

## Round 10 — Video timestamped summary assistant

- Problem: Long videos are hard to consume.
- Decision: reject
- Reason: Wayin, Video Highlight, and Decopy already provide timestamped video summaries.

## Round 11 — Dyslexia learning assistant

- Problem: Dense text is inaccessible to dyslexic learners.
- Decision: reject
- Reason: ASTI, Yeschat, and DyslexIA already provide audio, simplified text, and visual supports.

## Round 12 — SwiftLens SwiftUI accessibility review

- Problem: SwiftUI is not accessible by default and developers miss issues.
- Decision: provisional_keep
- Reason: Agent skills and guides exist, but no polished dedicated SwiftUI accessibility review app was found.

## Round 13 — No-code API integration assistant

- Problem: Non-technical users cannot safely integrate APIs.
- Decision: reject
- Reason: n8n and Approve AI already provide workflow automation and approval steps.

## Round 14 — Human-in-the-loop approval assistant

- Problem: Autonomous agents can take unsafe actions.
- Decision: reject
- Reason: Microsoft, StackAI, and QueryNow already document and provide approval workflows.

## Round 15 — AI action audit log assistant

- Problem: AI actions are not transparent or auditable.
- Decision: reject
- Reason: Nylas CLI and DPC Pro already provide AI action audit logs.

## Round 16 — Uncertain calibrated confidence assistant

- Problem: LLMs are overconfident and hide uncertainty.
- Decision: provisional_keep
- Reason: Uncertainty signals and calibration research exist, but a general explainability layer with alternatives and abstention remains differentiated.

## Round 17 — Structured data extraction with schema validation

- Problem: LLMs produce malformed or untraceable structured data.
- Decision: reject
- Reason: Botminds and AliceLabs already provide schema-constrained extraction and validation.

## Round 18 — Code execution sandbox assistant

- Problem: LLM-generated code needs safe execution and tests.
- Decision: reject
- Reason: CodeSandbox, TestMu, and Bunnyshell already cover sandboxed coding environments.

## Round 19 — Real-time API data assistant

- Problem: LLMs lack current data.
- Decision: reject
- Reason: Exa and FinancialDatasets already provide real-time data APIs for agents.

## Round 20 — AI memory edit and delete controls

- Problem: Users cannot easily inspect or remove AI memories.
- Decision: reject
- Reason: Provider memory management guides and Mem0 already cover memory editing and deletion.

## Round 21 — Brand voice consistency assistant

- Problem: AI outputs drift from a brand voice.
- Decision: reject
- Reason: Jasper and HubSpot already provide brand voice management.

## Round 22 — Multi-agent collaboration assistant

- Problem: Single models struggle with complex workflows.
- Decision: reject
- Reason: Kimi and Bloome already provide multi-agent collaboration in one chat.

## Round 23 — AI evaluation feedback assistant

- Problem: AI products lack structured evaluation loops.
- Decision: reject
- Reason: Canny and Productboard already provide AI feedback and evaluation tooling.

## Round 24 — AI decision explainability assistant

- Problem: Black-box decisions need explanations.
- Decision: reject
- Reason: DecisionRules and MIT Lincoln Laboratory already cover explainable AI decision support.

## Round 25 — High-stakes domain safety assistant

- Problem: Medical, legal, and financial advice can be harmful when wrong.
- Decision: reject
- Reason: MedLegal AI and regulated-industry guidance already cover verifiable AI and expert review.

## Round 26 — Difficult conversation roleplay coach

- Problem: Users struggle to prepare for high-stakes conversations.
- Decision: reject
- Reason: Coachello, VirtualSpeech, and MetaCoach already provide AI roleplay practice.

## Round 27 — Neurodivergent communication assistant

- Problem: Dense or ambiguous language creates communication barriers.
- Decision: reject
- Reason: Neurodivarsity and dyslexia communication tools already provide plain-language support.

## Round 28 — Accessible document converter

- Problem: Documents are inaccessible to screen readers and dyslexic readers.
- Decision: reject
- Reason: Helperbird and Speechify already provide accessible reading and conversion tools.

## Round 29 — AI cost and latency optimizer

- Problem: AI APIs are expensive or slow.
- Decision: reject
- Reason: Inworld and MindStudio already provide model routing for cost and latency optimization.

## Round 30 — Vendor-neutral model gateway

- Problem: Users are locked into one model provider.
- Decision: reject
- Reason: Model-gateway projects and Kilo already provide vendor-neutral routing.

## Round 31 — Unified AI data portability assistant

- Problem: AI data and memories are locked into providers.
- Decision: reject
- Reason: Export guides and Mem0 already cover memory export and portability.

## Round 32 — On-device model selection assistant

- Problem: Users cannot choose models that fit their device.
- Decision: reject
- Reason: On Device AI and Extentos already provide device-fit model selection.

## Round 33 — Real-world action assistant with API approvals

- Problem: LLMs cannot safely act in the real world.
- Decision: reject
- Reason: AgentDraft and existing email/calendar assistants already provide approved actions.

## Round 34 — Cross-app workflow automation assistant

- Problem: Tools are siloed and workflows are manual.
- Decision: reject
- Reason: Zapier and Adobe Firefly already provide cross-app workflow automation.

## Round 35 — Source-quality browser assistant

- Problem: Misinformation spreads through browsing and summaries.
- Decision: reject
- Reason: FactSentinel and BBC research already cover source and claim review.

## Round 36 — Low-vision image description assistant

- Problem: Visual information is inaccessible to blind and low-vision users.
- Decision: reject
- Reason: Visaria, Envision, and Seeing AI already provide image description and text-to-speech.

## Round 37 — MemoryPort unified AI memory portability

- Problem: AI memories are locked into individual providers.
- Decision: provisional_keep
- Reason: Export guides and Mem0 exist, but a unified cross-provider memory graph with edit, delete, export, and import controls remains differentiated.
