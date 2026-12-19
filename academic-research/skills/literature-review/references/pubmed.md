# PubMed search

For biomedical literature, combine controlled vocabulary and text terms. Check the [PubMed search guide](https://pubmed.ncbi.nlm.nih.gov/help/) and verify each MeSH heading. Example query for a review of record data quality:

```text
("Electronic Health Records"[mh] OR "electronic health record"[tiab]
 OR "electronic health records"[tiab]) AND "data quality"[tiab]
```

Inspect the translated query and any active filters. Log the actual query, date, result count and exported PMIDs. Retain the text alternative to catch recent records awaiting indexing.

For an authorized API workflow, check the [NCBI E-utilities guide](https://www.ncbi.nlm.nih.gov/books/NBK25501/) for access and batching. Use ESearch to obtain identifiers and EFetch to retrieve records. Reconcile returned IDs against the search, check correction or retraction notices, and link DOIs to other databases. Separate abstract metadata from full-text evidence.
