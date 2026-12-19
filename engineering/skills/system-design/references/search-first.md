# Evaluate reuse before building

Describe the exact requirement and one acceptance example. Check existing modules, dependencies and project documentation first. If needed and available, consult official package documentation or a maintained implementation. Record what was checked and any gaps. Discovery does not require installing a package.

Compare reuse, a small adapter and a new implementation on feature fit, supported versions, maintenance, licensing, operational cost and failure modes. For example, test whether the existing HTTP client already exposes timeouts and cancellation before adding a wrapper. Prefer the smallest change that meets the acceptance example. Document the condition that would justify revisiting the choice.
