=== BRIEF PS-MAIN-T-0002 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: — (Deep Research per P-RES)
stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0
model: Claude Opus with web research   audit plan: self-check + A1; P1 facts cross-checked by OpenAI before VERIFIED (P-RES§5)
tools allowed: web search, web fetch   deadline / budget: one session

GOAL (why): The Principal generates images with ChatGPT Plus (DR-0003). A generation tool may be used only if its licence permits the intended commercial use — licensing images through stock agencies — verified as a FACT (L6§3.3, DC-PS§3.7). Output specs and provenance markers also decide post-processing and AI labelling.

DELIVERABLE (what, one sentence): A RESEARCH report establishing the facts behind FACTS keys PS-TOOL-LIC-chatgpt (rights and permitted commercial use of images generated in ChatGPT, including resale/licensing via stock agencies), PS-TOOL-SPEC-chatgpt (output resolutions, aspect ratios, file format, usage limits on the Plus plan) and PS-TOOL-PROV-chatgpt (embedded provenance metadata or watermarks, e.g. C2PA, and whether they survive editing), plus whether automated generation requires the separately billed API and on what price basis.

INPUTS:
- Principal's plan: ChatGPT Plus (consumer subscription).
- Profile: projects/PS-MAIN/profile.md (AI tools budget USD 100/month).

CONSTRAINTS:
- Primary sources only: OpenAI's terms of use, usage policies, service terms, help centre and official announcements (P-RES§3.1). Third-party articles may be listed only as leads, never as the source of a fact.
- Record published/updated date and access date for every source (P-RES§3.2).
- Distinguish what the terms say from interpretation (P-RES§3.3). Mark legal interpretation as interpretation and note that professional advice may be needed.
- No recommendation on whether to use the tool — options and implications only (P-RES§1.1).
- Paraphrase; quote at most one short phrase per source.

ACCEPTANCE CRITERIA:
 1. Ownership / rights in outputs and any conditions attached, with source and date.
 2. Whether the terms restrict selling or licensing outputs (stock agencies specifically, if addressed), and any usage-policy limits relevant to stock content (people, brands, likeness).
 3. Output specs on the Plus plan: available sizes/aspect ratios, format, any limits — each with source, or "not found" with pages checked.
 4. Provenance: whether outputs carry C2PA or other metadata/watermarks; implications for agency AI labelling recorded as implications, not rules.
 5. Automation: whether a ChatGPT Plus subscription includes API access; API image-generation pricing basis with source and date.
 6. "Facts for register" rows with keys above and proposed TTL per L6§5.2.
 7. Contradictions, gaps and open questions listed.

OUTPUT FORMAT: RESEARCH packet per P-RES§4, saved by the orchestrator to projects/PS-MAIN/research/.
OUT OF SCOPE: comparisons with other generators; agency policies (task PS-MAIN-T-0001).
RELEVANT DECISIONS / FACTS: DR-0003. FACTS register is empty.
=== END BRIEF ===
