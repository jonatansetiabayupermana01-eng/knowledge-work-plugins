---
name: accessibility-review
description: Run an accessibility review for WCAG 2.1 or 2.2 AA on a design or page, or inspect native mobile interactions. Trigger with "audit accessibility", "check a11y", "is this accessible?", or when reviewing a design for color contrast, keyboard navigation, touch target size, or screen reader behavior before handoff.
argument-hint: "<Figma URL, URL, or description>"
---

# /accessibility-review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Use the requested standard and platform. For a web review with no specified target, retain WCAG 2.1 AA as the default and state that assumption. Identify which checks can be observed from the provided artifact. A mockup alone cannot establish runtime behavior or conformance.

## Usage

```
/accessibility-review $ARGUMENTS
```

Audit for accessibility: @$1

## WCAG 2.1 AA Quick Reference

### Perceivable
- **1.1.1** Non-text content has alt text
- **1.3.1** Info and structure conveyed semantically
- **1.4.3** Contrast ratio >= 4.5:1 (normal text), >= 3:1 (large text)
- **1.4.11** Non-text contrast >= 3:1 (UI components, graphics)

### Operable
- **2.1.1** All functionality available via keyboard
- **2.4.3** Logical focus order
- **2.4.7** Visible focus indicator
- **2.5.5** The enhanced target of 44 by 44 CSS pixels is an AAA criterion with exceptions. Report it separately from AA findings.

### Understandable
- **3.2.1** Predictable on focus (no unexpected changes)
- **3.3.1** Error identification (describe the error)
- **3.3.2** Labels or instructions for inputs

### Robust
- **4.1.2** Name, role, value for all UI components

## Additional checks for WCAG 2.2 AA

Consult the [W3C changes and exceptions](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/) for the full criteria. Include applicable Level A checks. These are focused prompts for the review.

- **2.4.11** Tab past sticky panels. Check that authored overlays do not completely hide the focused component.
- **2.5.7** Verify a single-pointer alternative to dragging where required.
- **2.5.8** Check a minimum of 24 by 24 CSS pixels or a valid exception such as sufficient spacing. Record why any exception applies.
- **3.2.6** Compare the relative order of recurring help options across pages.
- **3.3.7** Check whether previously supplied data can be reused in the same process.
- **3.3.8** Test password manager support, paste and alternative authentication methods. Check exceptions before classifying a failure.

For native apps, use [WCAG2ICT](https://www.w3.org/TR/wcag2ict-22/) as informative guidance. Test accessible names, roles, state changes and non-gesture alternatives with VoiceOver on iOS or TalkBack on Android. Record device and platform units. Avoid applying CSS pixel measurements directly to native controls. Mark untested behavior as unverified.

## Common Issues

1. Insufficient color contrast
2. Missing form labels
3. No keyboard access to interactive elements
4. Missing alt text on meaningful images
5. Focus traps in modals
6. Missing ARIA landmarks
7. Auto-playing media without controls
8. Time limits without extension options

## Testing Approach

1. Automated scan where available, followed by manual checks
2. Keyboard-only navigation
3. Screen reader testing (VoiceOver, NVDA)
4. Color contrast verification
5. Zoom to 200% — does layout break?

For a screenshot-only review, report observable issues and list runtime checks separately. A visible focus ring in one frame cannot establish tab order. Treat examples in the template as placeholders, omit untested results from issue counts and include an explicit "Unverified" list.

## Output

```markdown
## Accessibility Audit: [Design/Page Name]
**Standard:** [Version and level or platform guidance] | **Date:** [Date]

### Summary
**Issues found:** [X] | **Critical:** [X] | **Major:** [X] | **Minor:** [X]

### Findings

#### Perceivable
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | [Issue] | [1.4.3 Contrast] | 🔴 Critical | [Fix] |

#### Operable
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | [Issue] | [2.1.1 Keyboard] | 🟡 Major | [Fix] |

#### Understandable
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | [Issue] | [3.3.2 Labels] | 🟢 Minor | [Fix] |

#### Robust
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | [Issue] | [4.1.2 Name, Role, Value] | 🟡 Major | [Fix] |

### Color Contrast Check
| Element | Foreground | Background | Ratio | Required | Pass? |
|---------|-----------|------------|-------|----------|-------|
| [Body text] | [color] | [color] | [X]:1 | 4.5:1 | ✅/❌ |

### Keyboard Navigation
| Element | Tab Order | Enter/Space | Escape | Arrow Keys |
|---------|-----------|-------------|--------|------------|
| [Element] | [Order] | [Behavior] | [Behavior] | [Behavior] |

### Screen Reader
| Element | Announced As | Issue |
|---------|-------------|-------|
| [Element] | [What SR says] | [Problem if any] |

### Priority Fixes
1. **[Critical fix]** — Affects [who] and blocks [what]
2. **[Major fix]** — Improves [what] for [who]
3. **[Minor fix]** — Nice to have
```

## If Connectors Available

If **~~design tool** is connected:
- Inspect color values, font sizes, and touch targets directly from Figma
- Check component ARIA roles and keyboard behavior in the design spec

If **~~project tracker** is connected:
- Draft findings with severity and criterion. Create or link tracker items only when requested.

## Tips

1. **Start with contrast and keyboard** — These catch the most common and impactful issues.
2. **Test with real assistive technology** — My audit is a great start, but manual testing with VoiceOver/NVDA catches things I can't.
3. **Prioritize by impact** — Fix issues that block users first, polish later.
