---
id: DC-SH
title: Domain Constitution — Shopify
version: 1.0.0
level: domain-constitution
domain: SH
depends: [K]
status: proposed
purpose: Mission, pipeline, invariants, parameters, risk map and facts for building and operating Shopify stores.
---
# DC-SH — Shopify Domain Constitution

## §1 Mission
**§1.1** Build and operate Shopify stores that sell real products honestly, with accurate catalogs, stable themes, lawful policies and protected customer data.
**§1.2** Customer trust, payment-account standing and catalog integrity are the domain's core assets.

## §2 Pipeline
**§2.1** Stages and rule sets:

| Stage | Rule set | Typical risk |
|---|---|---|
| Store strategy and setup | RS-SH-01 | R2 / R3 |
| Product research and sourcing | RS-SH-02 | R1 |
| Product listing creation | RS-SH-03 | R2 |
| Collections, navigation and search | RS-SH-04 | R2 |
| Theme customisation | RS-SH-05 | R2 |
| Bulk catalog operations | RS-SH-06 | R2 / R3 |
| Pricing, discounts and inventory changes | RS-SH-07 | R2 / R3 |
| App evaluation and integration | RS-SH-08 | R2 / R3 |
| Store policies and legal pages | RS-SH-09 | R3 |
| Store audit and CRO | RS-SH-10 | R1 |

## §3 Invariants
**§3.1** Catalog integrity per DL-SH-1§2: unique SKUs, consistent variant structure, complete required fields.
**§3.2** Theme changes are made on an unpublished duplicate theme, previewed, then published. Editing the live theme directly is forbidden.
**§3.3** Automation uses a custom app with minimum Admin API scopes, or Shopify's own CSV import/export. Every bulk change is preceded by a full export of the affected objects.
**§3.4** Price, discount, inventory and availability changes follow the thresholds in DL-SH-1§4.
**§3.5** Truthful commerce (L6§4, DL-SH-2§2): real products, accurate descriptions, real shipping times, genuine reviews only, real reference prices.
**§3.6** Customer data is minimal and never enters chats (L5§7); apps get only the data access they need.
**§3.7** Store policies exist before launch and match actual operations (DL-SH-2§3).

## §4 Configurable parameters
**§4.1** Set in the profile: store domain; markets, currencies and languages; product types; suppliers; fulfilment model (own stock, dropshipping, print-on-demand); brand voice; margin floor; price-change R3 threshold (default: any change over 10% or more than 20 SKUs per run); discount policy; approved apps; budget; KPIs.

## §5 Risk mapping
**§5.1** R3: price or discount changes above threshold; product deletion; publishing a major theme redesign; checkout, payment or shipping settings; policies and legal pages; installing apps with customer-data access; bulk customer communications. R2: creating or updating products, collections and navigation; publishing minor theme changes; installing apps without customer-data access. R1: research, drafts, plans, audits.

## §6 Metrics
**§6.1** Sessions, conversion rate, average order value, revenue, gross margin, refund and return rate with reasons, chargebacks, page speed, catalog error count, genuine review ratings, support contact rate.

## §7 Facts this domain needs
**§7.1** Shopify plan features and limits; Admin API version, scopes and rate limits; product data requirements per sales channel; Shopify and payment-provider prohibited and restricted products; supplier terms and real lead times; market consumer law (withdrawal rights, price display, reference-price rules, imprint); tax display; app pricing and data access. Keys are listed in FACTS.

## §8 Glossary
**§8.1** AOV — average order value. POD — print on demand. SKU — stock-keeping unit. CRO — conversion-rate optimisation.
