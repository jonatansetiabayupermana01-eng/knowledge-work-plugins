---
name: taste-minimalist
description: Minimalist visual taste for dashboards, pages, slides and posters. Whitespace over decoration, no lines above elements, restrained color, real typography. Load with anti-slop-design.
version: 1.0.0
platforms: [linux]
metadata:
  hermes:
    tags: [design, minimalism, taste, layout, typography]
    category: creative
    related_skills: [anti-slop-design, use-jonatan-design-systems]
---

# Taste: minimalist

Default look for anything Jonatan will see: quiet, editorial, uncluttered. Less elements, more space. If a house design system (`use-jonatan-design-systems`) is chosen, its tokens, fonts and colors win; the rules below about structure, lines, whitespace and restraint still apply on top.

## Hard rule: no lines above things (Jonatan's explicit order)
- NO horizontal rules, borders or stripes ABOVE anything: no accent bar on top of a card, panel, slide, header, table or chart; no `border-top`, no thick colored top edge, no decorative line over or under a title, no divider line above a section heading, no top gradient strip.
- No stacked "line, title, line" frames. No lines used as decoration at all.
- Separate things with whitespace and size/weight contrast first. If a separator is truly needed (rows of a list or table), use one hairline between rows (`rgba(0,0,0,.06)`), never above the first item and never colored.
- Cards: no border on top, no colored left or top edge. Prefer a flat tint (`#F7F6F3`) with no border over a bordered box. At most a 1px hairline all around in a very light gray, only if the card must be distinct.
- Charts: no top/right axes, no frame, no heavy gridlines (see anti-slop-design).

## Minimalism rules
- Fewer things: if an element does not carry information, delete it. Aim for max 5 distinct blocks per screen/slide. One focal point.
- Whitespace is the structure: big vertical spacing between sections (64-96px), generous padding inside (24-40px). Keep text column to ~60-75 characters.
- Color is scarce: warm monochrome (background `#FFFFFF` or `#F7F6F3`, text `#111111` / `#2F3437`, secondary `#787774`) plus ONE accent used only for the thing the title talks about. Soft pastels (`#FDEBEC`, `#E1F3FE`, `#EDF3EC`, `#FBF3DB`) only for small tags.
- Typography carries the design: one serif for headings (Newsreader / Instrument Serif / Playfair, tight tracking -0.02em, line-height 1.1) + one clean sans for body (Geist / Helvetica Neue / system) + mono for numbers/metadata. 3-4 sizes only. Body never pure black, line-height 1.6.
- Radius small and consistent (4-8px). No pill shapes on big elements. No shadows (or ultra-diffuse under 5% opacity).
- Banned: gradients, glassmorphism, neon, glow, emoji, stock photos with saturated color, Inter/Roboto/Open Sans as the only face, thin generic icon packs. Icons only if they add meaning; one consistent set.
- Motion: almost none. Optional fade-in of 400ms; no parallax, no ambient animations, no hover jumping. Animate only opacity/transform.
- Copy: plain, specific, Indonesian by default. No marketing words (seamless, powerful, next-gen, unleash). Titles state the finding.
- Realistic content only; no "John Doe", "Acme", lorem ipsum.

## Checklist before saying done (look at the render)
1. Any line, stripe or border at the top of something? Remove it.
2. Can I delete one more element without losing meaning? Delete it.
3. Is there empty space around the focal point? If crowded, cut content, not font size.
4. At most one accent color, and does it mark the key message?
5. Would it still read in grayscale?
