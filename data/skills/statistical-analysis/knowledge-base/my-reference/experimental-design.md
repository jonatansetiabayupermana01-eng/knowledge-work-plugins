# Experimental design

Read when planning an experiment, A/B test or data collection, before any data exists.

Summarized from K-Dense `scientific-agent-skills` `experimental-design` (MIT, pinned e4e38c1). No failure has been recorded yet, so this entry is ranked Needs a case.

- **Pick the design from the question:** a few conditions with independent units is completely randomized, or a randomized block design when a nuisance factor (day, batch, site) is known. Units that receive every condition in turn need a crossover or repeated-measures design. When only groups can be assigned (schools, stores), use a cluster-randomized design. Screening five or more factors calls for a fractional factorial or Plackett-Burman design; main effects plus interactions of a few factors call for a full 2^k factorial; finding an optimum with curvature calls for a response-surface design; exploring a simulation calls for a Latin hypercube.
- **Mistakes analysis cannot fix:**
  - Pseudoreplication: the sample size is the unit that was randomized (3 stores with 1,000 receipts each is n = 3 for a store-level change).
  - Confounding: never run all treatment units on one day or batch and all controls on another; randomize or block on each nuisance factor.
  - Convenience assignment instead of a seeded random schedule.
  - No concurrent control group.
  - Ignoring aliasing in a fractional factorial before declaring a factor useless.
  - A two-level design cannot see curvature, so it misses an interior optimum.
