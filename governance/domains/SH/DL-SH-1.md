---
id: DL-SH-1
title: Store Operations & Catalog Integrity
version: 1.0.0
level: domain-law
domain: SH
depends: [L5]
status: ratified
purpose: Catalog data standard, safe bulk changes, price and inventory controls, theme workflow and app vetting.
---
# DL-SH-1 — Store Operations & Catalog Integrity

## §1 Scope
**§1.1** Catalog, theme, apps, settings, inventory and prices.

## §2 Catalog data standard
**§2.1** Product: clear title without keyword stuffing; structured description (specs, materials, dimensions, care, what's included); product type; vendor; tags per the profile taxonomy; SEO title and meta; handle (stable once live).
**§2.2** Variants: options consistent within a product type; SKU unique storewide; barcode if available; price; compare-at price only per DL-SH-2§2.2; weight; inventory tracking policy.
**§2.3** Media: real or accurately representative images with alt text and consistent aspect ratio. AI-generated lifestyle imagery is allowed only if the product itself is depicted accurately (DL-SH-2§2.1).

## §3 Changes
**§3.1** Bulk changes: export first → manifest → canary of 5 products → verify in admin and storefront → remainder → verify.
**§3.2** Handles of live products never change without redirects in the same manifest.
**§3.3** Product deletion is R3; prefer setting status to draft or archived.

## §4 Prices and inventory
**§4.1** Every price change states old price, new price, margin after change and reason. Changes above the profile threshold are R3.
**§4.2** No price below the profile margin floor without a Principal decision.
**§4.3** Inventory reflects real stock or supplier data; stock levels are never faked.

## §5 Theme
**§5.1** Work on a duplicate theme, versioned through the GitHub integration or theme exports. Before publishing: preview on mobile and desktop; check speed and the accessibility baseline (L6§8); test product → cart → checkout start.
**§5.2** Document Liquid and JS changes. Remove leftover app code after uninstalling an app.

## §6 Apps
**§6.1** Before installing: purpose, native alternative, pricing, scopes and data access, reputation, performance impact, uninstall cleanliness — recorded in the app register.
**§6.2** Review apps monthly; remove those that no longer earn their cost.
