# OpenAlex discovery

Use the [OpenAlex catalog](https://openalex.org/) for cross-disciplinary discovery. For programmatic use verify authentication, request limits and fields against the [API documentation](https://developers.openalex.org/) before retrieval. Keep credentials outside documents and logs.

1. Start with a concept query such as `document retrieval`. Apply the protocol's date bounds. Repeat with equivalent terminology and log each search.
2. For a known work, look up its DOI and verify the title, authors, year and venue. Keep the OpenAlex ID, DOI, publication type, landing page, accessible full-text link and retrieval date.
3. Follow citations and references as additional discovery paths. Record which seed led to each result. Citation counts change with time and cannot establish methodological quality.
4. Resolve discrepancies against the primary publication. Mark missing abstracts and inaccessible full texts explicitly. Save the raw IDs and any pagination stopping point.
