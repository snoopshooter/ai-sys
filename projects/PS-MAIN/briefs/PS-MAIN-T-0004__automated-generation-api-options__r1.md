=== BRIEF PS-MAIN-T-0004 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: — (Deep Research per P-RES)
stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0
model: Claude Opus with web research   audit plan: self-check + A1; P1 facts cross-checked by OpenAI before VERIFIED (P-RES§5)
tools allowed: web search, web fetch   deadline / budget: one session

GOAL (why): The Principal requires image generation to be automated (DR-0008). A ChatGPT Plus subscription is a chat product; automation runs through an image-generation API, executed by an Operator under manifests (RS-PS-04§1.1). The API's licence must permit stock licensing of outputs (L6§3.3); its resolution decides post-processing (RS-PS-06); its price must fit USD 100/month (DR-0007).

DELIVERABLE (what, one sentence): A RESEARCH report establishing, for OpenAI's image-generation API and for up to three alternative image-generation APIs, the facts behind keys PS-TOOL-LIC-<api> (rights in outputs and permitted commercial use including stock licensing, under the API's own business terms), PS-TOOL-SPEC-<api> (output sizes/aspect ratios, formats, rate limits), PS-TOOL-PRICE-<api> (price basis per image at each size/quality) and PS-TOOL-PROV-<api> (embedded provenance metadata or watermarks), with a neutral comparison including images per month achievable within USD 100.

INPUTS:
- DR-0003 (current generator: ChatGPT Plus), DR-0007 (USD 100/month on top of subscriptions), DR-0008 (automation required).
- Profile: projects/PS-MAIN/profile.md.
- Related task PS-MAIN-T-0002 covers the ChatGPT consumer terms; this task covers API terms, which may differ — note any difference you find.

SCOPE:
- OpenAI image-generation API: mandatory.
- Alternatives: up to three image-generation APIs that are widely used for commercial work and publish API terms and pricing. Selection criteria, in order: terms that permit commercial use of outputs; native output resolution; published per-image pricing. State why each was chosen.

CONSTRAINTS:
- Primary sources only for facts: each provider's API terms / business terms, usage policies, official pricing and documentation pages (P-RES§3.1).
- Record published/updated and access dates (P-RES§3.2). Report contradictions, don't resolve them (P-RES§3.3).
- Images-per-month figures must be derived arithmetic from cited prices — show the formula; label as derived (K§2.2).
- Mark legal interpretation as interpretation; note professional advice may be needed. No recommendation (P-RES§1.1).
- Paraphrase; quote at most one short phrase per source.

ACCEPTANCE CRITERIA:
 1. For each API: rights in outputs and any conditions; whether stock licensing/resale is permitted or restricted — each with source and date.
 2. Output sizes/aspect ratios and formats; whether native resolution meets a typical stock minimum is stated as an open question for comparison with T-0001 specs, not assumed.
 3. Price basis per image (by size/quality) with source and date; derived images-per-month within USD 100 with formula.
 4. Rate limits / quotas relevant to batches of 20–200 images, where published.
 5. Provenance metadata / watermarks per API, with source.
 6. Neutral comparison table across all researched APIs.
 7. "Facts for register" rows with keys above and proposed TTL per L6§5.2 (pricing as market data: 30 days).
 8. Contradictions, gaps and open questions (including where the automation should run — not to be decided here, only facts that bear on it, e.g. API authentication method).

OUTPUT FORMAT: RESEARCH packet per P-RES§4, saved by the orchestrator to projects/PS-MAIN/research/.
OUT OF SCOPE: agency policies (T-0001); the automation runtime design (a later task); quality judgments of image aesthetics.
RELEVANT DECISIONS / FACTS: DR-0003, DR-0007, DR-0008. FACTS register empty.
=== END BRIEF ===
