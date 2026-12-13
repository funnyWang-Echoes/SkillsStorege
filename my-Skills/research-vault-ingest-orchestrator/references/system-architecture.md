# ResearchVault production architecture

```text
Zotero parent item (zotero_key)
  + PDF attachment (pdf_key)
        |
        v
论文全文/<collection>/<zotero_key>.md
  - original-language MinerU archive
  - image assets and reciprocal note link
        |
        v
论文笔记/<collection>/<paper>.md
  - Chinese structured single-paper Analytical Note
  - Zotero identity and fulltext_path
        |
        v
知识库/
  - Chinese human-facing derived synthesis
知识库/.meta/
  - claims, gaps, indexes and machine traceability
```

`知识库` is a navigation and synthesis layer, not primary scientific evidence. Evidence must remain traceable as Knowledge → Analytical Note → Fulltext → optional original PDF.

| Layer | Responsibility | Stable identity |
| --- | --- | --- |
| Zotero | Parent metadata and attached source PDF | `zotero_key`, `pdf_key` |
| `论文全文` | Verbatim source archive and images | `zotero_key`, `pdf_key` |
| `论文笔记` | Structured single-paper interpretation | `zotero_key` |
| `知识库` | Cross-paper Chinese synthesis and navigation | source Note links |
| `知识库/.meta` | Claims, gaps and machine-only traceability | claim/gap IDs plus Note-derived identity |
