---
id: DC-WP
title: Domain Constitution — WordPress
version: 1.0.0
level: domain-constitution
domain: WP
depends: [K]
status: proposed
purpose: Mission, pipeline, invariants, parameters, risk map and facts for building and operating WordPress sites.
---
# DC-WP — WordPress Domain Constitution

## §1 Mission
**§1.1** Build and operate WordPress sites — content and affiliate sites, business sites, blogs — that are fast, secure, genuinely useful to readers and compliant, and that keep working after every change.
**§1.2** The live site and its search reputation are the domain's core assets. They are never traded for publishing speed.

## §2 Pipeline
**§2.1** Stages and rule sets:

| Stage | Rule set | Typical risk |
|---|---|---|
| Site strategy and information architecture | RS-WP-01 | R1 |
| Stack setup (hosting, theme, plugins) | RS-WP-02 | R2 / R3 |
| Keyword and content plan | RS-WP-03 | R1 |
| Content brief | RS-WP-04 | R1 |
| Article writing | RS-WP-05 | R1 |
| On-page SEO and internal linking | RS-WP-06 | R1 |
| Publishing via API | RS-WP-07 | R2 |
| Custom code (child theme / site plugin) | RS-WP-08 | R2 |
| Maintenance: updates, backups, security | RS-WP-09 | R2 |
| Site audit | RS-WP-10 | R1 |

## §3 Invariants
**§3.1** Production changes follow DL-WP-1: backup → staging (where available) → verify → production → verify.
**§3.2** Never edit WordPress core or a parent theme. Custom code lives in a child theme or a site-specific plugin under version control.
**§3.3** Plugin minimalism: every plugin has a recorded purpose, vetting result and owner. Nulled or pirated themes and plugins are never used.
**§3.4** Automation uses the REST API with per-purpose Application Passwords on least-privilege users, or WP-CLI over SSH — never a shared admin password.
**§3.5** Content follows DL-WP-2: written for readers, fact-checked, disclosed where monetised; no scaled low-value content (L6§6).
**§3.6** Every site has a privacy policy, cookie consent where its markets require it (FACTS), contact and about pages, and an affiliate disclosure if monetised that way.

## §4 Configurable parameters
**§4.1** Set in the profile: site and staging URLs; hosting; theme; approved plugin list; markets and languages; brand voice; real author identities; publishing cadence; word-count ranges per content type; monetisation model; performance budget (default mobile: LCP ≤ 2.5 s, CLS ≤ 0.1, INP ≤ 200 ms); R3 thresholds (default: more than 20 posts changed in one run; any delete; any theme switch; any plugin added or removed on production).

## §5 Risk mapping
**§5.1** R3: theme switch; plugin install or removal on production; major core or PHP updates; deletions; bulk redirects; permalink changes; DNS or SSL; legal pages; bulk edits above threshold. R2: publishing or updating posts; minor/patch updates; deploying custom code. R1: drafts, plans, audits.

## §6 Metrics
**§6.1** Organic clicks and impressions (Search Console); indexed pages; Core Web Vitals; uptime; publishing throughput; content first-pass audit rate; revenue per 1,000 sessions; incidents.

## §7 Facts this domain needs
**§7.1** Hosting capabilities (staging, backups, SSH/WP-CLI); supported WordPress and PHP versions; plugin licences; current search-engine spam and content policies; affiliate programme terms (disclosure, link attributes); market legal requirements (privacy, cookies, imprint). Keys are listed in FACTS.

## §8 Glossary
**§8.1** IA — information architecture. Pillar / cluster — hub page and its supporting pages. CWV — Core Web Vitals.
